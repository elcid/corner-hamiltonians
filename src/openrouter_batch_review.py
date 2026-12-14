#!/usr/bin/env python3
"""Submit the CTM--modular manuscript to OpenRouter's batch endpoint for a
cold referee pass, at half the synchronous price.

The object under review is the LaTeX manuscript CTM_Modular_Paper_v5.tex
("The Corner Transfer Matrix as a Modular Operator").  The referee prompt
asks the model to do a logical, claim-by-claim review rather than a
copy-edit, and to record the status of the paper's known open items:

  1. cor:rindler -- the exact lattice prefactor E_j = (2mu/h) <Y>_j + O(a).
  2. lem:su11_dom -- the su(1,1) domain/core lemma (Jacobi/Carleman).
  3. thm:scaling -- the Kato form-domain identification left unproved.
  4. (C2) -- the modular-rotation existence claim.
  5. A(it) -- the analytic continuation at every site.
  6. The Connes invariant / type III_1 direction.
  7. The nuclearity figure prod (1 - e^{-u(2l+1)Delta_h})^{-1}.

The script is stdlib-only, carries no type hints, and never writes the API
key anywhere: it is read from OPENROUTER_API_KEY at call time.

Usage:
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_batch_review.py \
      [--model openai/gpt-6.3-astra] [--effort high] [--dry-run]

Exit status 0 on a completed batch whose single request succeeded; non-zero
on any API error or on a failed/expired/cancelled batch.
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE = "https://openrouter.ai/api/v1"
DEFAULT_MODEL = "openai/gpt-6.3-astra"
DEFAULT_PAPER = "CTM_Modular_Paper.tex"
DEFAULT_OUT = "docs/openrouter_review_v8.md"

REFEREE_SYSTEM = (
    "You are a cold referee for a research manuscript in mathematical "
    "physics. Review the LaTeX source line by line. For every numbered "
    "claim (lemma, theorem, corollary, proposition) report its status as "
    "one of: PROVED (the proof is complete), ASSUMED (stated but not "
    "proved), GAP (the proof has a hole), or WEAK (true only under an "
    "unstated or stronger hypothesis). Quote the offending LaTeX with its "
    "label or line. Do not copy-edit typography unless it changes the "
    "mathematics. Finish with a ranked list of blockers, and state which "
    "of the paper's explicit open items below remain open."
)

RESOLVE_SYSTEM = (
    "You are a mathematical physicist resolving referee objections on a "
    "research manuscript in modular theory. Work through the three fatal "
    "objections in the order they are ranked. For each one, do exactly one "
    "of: (A) construct a concrete repair -- a precise restatement of the "
    "affected claim, a complete proof sketch, and the exact LaTeX-level "
    "change the manuscript needs; or (B) demonstrate that the objection "
    "rests on a mathematical error, with a counter-argument to the "
    "referee's specific step. Distinguish 'the claim must change' from "
    "'only the proof must change'. Label the resolutions F1, F2, F3."
)


V6_REVIEW_SYSTEM = (
    "You are a cold referee for a *revised* research manuscript in "
    "mathematical physics. A previous pass already repaired three fatal "
    "objections (the boundary-semigroup/modular-generator separation, the "
    "boundary-Hamiltonian-data formulation, and the constructive scaling "
    "limit). Re-review the revised LaTeX line by line. Do two things. "
    "(1) Report every REMAINING blocker: for each numbered claim (lemma, "
    "theorem, corollary, proposition) give its status as PROVED, ASSUMED, "
    "GAP, or WEAK, quoting the offending LaTeX with its \\label or line "
    "number. (2) Resolve the residual analytic-continuation problem: "
    "Section 5 'Analytic continuation and reflection positivity' (roughly "
    "lines 665-842) still asserts the retracted identity "
    "\\Delta^{it}=e^{-2\\pi i t K}, \\bL=2\\pi K, which now contradicts the "
    "repaired Theorem thm:main in Section 6. Produce a concrete type-(A) "
    "repair for that section: either a precise rewrite with exact LaTeX, "
    "or a justified excision, stating exactly which labelled equations are "
    "removed, which survive unchanged, and what replaces the retracted "
    "boxed equation. Finish with a ranked list of remaining blockers."
)


V7_REVIEW_SYSTEM = (
    "You are a cold referee for the current revision of a research "
    "manuscript in mathematical physics. Review the LaTeX line by line. "
    "For every numbered claim (lemma, theorem, corollary, proposition) "
    "report its status as PROVED, ASSUMED, GAP, or WEAK, quoting the "
    "offending LaTeX with its label or line number. Then RESOLVE every "
    "minor gap or inconsistency you can: give a concrete type-(A) repair "
    "-- a precise restatement of the affected claim, a proof sketch, and "
    "the exact LaTeX-level change. Distinguish 'the claim must change' "
    "from 'only the proof must change'. Anything you judge MAJOR (a "
    "genuinely false claim, an unprovable assertion, a missing substantial "
    "argument) must not be papered over: rank it as a blocker. Finish "
    "with two ranked lists: (1) minor issues resolved, each with its "
    "exact LaTeX change; (2) remaining major blockers."
)


def load_paper(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def build_resolve_request(paper, review, model, effort):
    user = (
        "Previous referee report on this manuscript:\n\n"
        + review
        + "\n\n=== END OF REPORT ===\n\n"
        "Manuscript LaTeX source:\n\n"
        + paper
        + "\n\nResolve the three FATAL blockers from the report's ranked "
        "list, in order. Be specific to the manuscript's \\label names, and "
        "state for each resolution whether the claim or only the proof "
        "changes."
    )
    return [{
        "custom_id": "resolve-fatal",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": RESOLVE_SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def build_v6_request(paper, model, effort):
    user = (
        "Manuscript under review (complete revised LaTeX source follows "
        "the double newline). The three type-(A) repairs are already "
        "applied: thm:main now separates the boundary semigroup "
        "B(z)=e^{-zH_\\partial} from the signed modular generator K_beta; "
        "def:ctm/thm:ctm_exists/thm:agreement give the boundary-"
        "Hamiltonian-data formulation; thm:scaling/thm:constructive give "
        "the repaired constructive scaling limit. The known residual "
        "problem to resolve is Section 5, which still carries the retracted "
        "identity \\Delta^{it}=e^{-2\\pi i t K}, \\bL=2\\pi K. Re-review the "
        "whole source for any remaining blockers, and resolve the Section 5 "
        "analytic-continuation contradiction with a concrete type-(A) "
        "repair.\n\n\n\n" + paper
    )
    return [{
        "custom_id": "referee-v6",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": V6_REVIEW_SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def build_v7_request(paper, model, effort):
    user = (
        "Manuscript under review (complete LaTeX source follows the "
        "double newline). This is the current revision; earlier referee "
        "passes already repaired the fatal objections. Re-review the whole "
        "source for any remaining gaps or inconsistencies, and resolve "
        "every minor one directly with a concrete type-(A) repair "
        "(precise restatement, proof sketch, and exact LaTeX-level "
        "change). Flag anything major as a ranked blocker instead of "
        "papering over it.\n\n\n\n" + paper
    )
    return [{
        "custom_id": "referee-v7",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": V7_REVIEW_SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def build_v8_request(paper, model, effort):
    user = (
        "Manuscript under review (complete LaTeX source follows the "
        "double newline). This revision ADDS a new Section 10, "
        "\"Identification with the planar Ising corner and the massive "
        "Majorana wedge\" (sec:ising_majorana_wedge), containing two new "
        "theorems and their lemmas: thm:physical_ising_corner (the "
        "face-centred planar Ising four-corner state as a quasifree "
        "Gibbs state with covariance S_{R,k}=iota_R^*P_k iota_R = "
        "(1+e^{-4K(k')L_{R,k}})^{-1}, tanh identity, one-particle energies "
        "(2n+1)eps(k)) and thm:massive_majorana_wedge (near-critical "
        "signed-Majorana scaling to the massive Rindler wedge, covariance "
        "(1+e^{-2pi K_R})^{-1}, Delta^{it}=U(Lambda(-2pi t)), J=Z Theta). "
        "Scrutinize this new section line by line: (1) the four "
        "verification hypotheses (I)-(IV) and whether each lemma actually "
        "proves its assigned piece; (2) the two independent proofs of "
        "eq:majorana_wedge_covariance; (3) the sign and 2pi conventions "
        "against the manuscript's C_beta=(1+e^{beta A_h})^{-1}; (4) "
        "self-adjointness and domain claims; (5) whether the insertion "
        "breaks or contradicts any earlier section (label collisions, "
        "inconsistent notation, section renumbering). Also re-review the "
        "pre-existing sections for anything the new section's notation "
        "or claims disturb. Resolve every minor gap with a concrete "
        "type-(A) repair; rank anything major as a blocker.\n\n\n\n"
        + paper
    )
    return [{
        "custom_id": "referee-v8",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": V7_REVIEW_SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def build_v9_request(paper, model, effort):
    user = (
        "Manuscript under review (complete LaTeX source follows the "
        "double newline). This is a TARGETED re-review of Section 10 "
        "\"Identification with the planar Ising corner and the massive "
        "Majorana wedge\" (sec:ising_majorana_wedge) only. The previous "
        "referee pass found exactly one real error and one weak claim "
        "there, and both have now been repaired. Scrutinize ONLY the "
        "following two repairs, quoting the offending LaTeX with its "
        "label, and give a verdict on each as CORRECT, STILL GAP, or "
        "STILL WEAK:\n\n"
        "(1) SEAM KERNEL (lem:ising_diagonal_row). The diagonal-row "
        "transfer kernel is now treated sectorwise: T = T_+ Pi_+ + "
        "T_- Pi_-, with T_+ and T_- the parity-splitting kernels, and "
        "the exceptional endpoint rules F_0 = -F_M and A_{M+1} = -A_1 "
        "at the cut. Check that the sectorwise formula, the endpoint "
        "rules, and the resulting quasifreeness argument are now "
        "mathematically consistent and do not silently retain the "
        "previously flagged single-kernel expression T_+.\n\n"
        "(2) SPECTRUM REPAIR (lem:ising_corner_spectrum). The adjoint "
        "domain is now proved: with (B_R g)_j = j/(j+1/2) g_{j+1} and "
        "C_R = (1-k B_R) Q_R on Dom C_R = Dom Q_R, the proof shows "
        "C_R subset W_k^*, ker W_k^* = 0, hence W_k^* = C_R and "
        "Dom W_k^* = Dom Q_R, so the block operator is self-adjoint. "
        "Check that this domain argument and the elliptic eigenvalue "
        "calculation ((2n+1)pi/4K(k)) are correct and complete.\n\n"
        "Report ONLY these two verdicts plus any remaining blocker or "
        "residual gap in Section 10, each with its exact LaTeX-level "
        "type-(A) repair if needed.\n\n\n\n"
        + paper
    )
    return [{
        "custom_id": "referee-v9",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": V7_REVIEW_SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def build_requests(paper, model, effort):
    user = (
        "Manuscript under review (complete LaTeX source follows the "
        "double newline). The paper's own open items, which the author "
        "wants checked independently, are:\n"
        " 1. cor:rindler: the exact lattice prefactor "
        "E_j = (2mu/h)<Y>_j + O(a), with the factor 2 from "
        "Delta_h^2 = mu a and the clean E = 2mu<Y> recovered only in the "
        "Delta_h -> 0 limit.\n"
        " 2. lem:su11_dom: the su(1,1) common invariant core and the "
        "essential self-adjointness of K_0 and G.\n"
        " 3. thm:scaling: the Kato/Mosco form-domain identification left "
        "unproved.\n"
        " 4. (C2): the modular-rotation existence claim.\n"
        " 5. A(it): the analytic continuation of the modular flow at "
        "every site.\n"
        " 6. sec:trace_type: the Connes invariant and the type III_1 "
        "direction.\n"
        " 7. The nuclearity figure prod_{l>=0} "
        "(1 - e^{-u(2l+1)Delta_h})^{-1} quoted as ~4.34.\n\n"
        "\n\n" + paper
    )
    return [{
        "custom_id": "referee-1",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": REFEREE_SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def http(method, url, key, payload=None, headers=None, retries=8):
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
    delay = 5
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, method=method)
        req.add_header("Authorization", "Bearer " + key)
        if data is not None:
            req.add_header("Content-Type", "application/json")
        for name, value in (headers or {}).items():
            req.add_header(name, value)
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as exc:
            body = exc.read().decode()
            if method == "GET" and exc.code in (429, 500, 503) \
                    and attempt < retries:
                sys.stderr.write("HTTP %s (retrying in %ds)\n"
                                 % (exc.code, delay))
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise SystemExit("HTTP %s %s\n%s" % (exc.code, url, body))


def submit_batch(key, model, requests):
    payload = {
        "endpoint": "/v1/chat/completions",
        "model": model,
        "requests": requests,
    }
    out = http("POST", BASE + "/batches", key, payload)
    if "id" not in out:
        raise SystemExit("no batch id in response: %s" % json.dumps(out))
    return out["id"]


def poll_batch(key, batch_id, poll_seconds=30):
    while True:
        out = http("GET", BASE + "/batches/" + batch_id, key)
        status = out.get("status")
        counts = out.get("request_counts", {})
        sys.stderr.write(
            "status=%s  total=%s completed=%s failed=%s\n"
            % (status, counts.get("total"), counts.get("completed"),
               counts.get("failed"))
        )
        if status in ("completed", "failed", "expired", "cancelled"):
            return out
        time.sleep(poll_seconds)


def download_lines(key, file_id):
    url = BASE + "/files/" + file_id + "/content"
    req = urllib.request.Request(url, method="GET")
    req.add_header("Authorization", "Bearer " + key)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode().splitlines()


def extract_inline(result):
    body = result.get("response", {}).get("body", {})
    choices = body.get("choices") or []
    if not choices:
        return None, "NO CHOICES: %s" % json.dumps(result)[:400]
    msg = choices[0].get("message", {})
    return msg.get("reasoning") or "", msg.get("content") or None


def extract_content(line):
    obj = json.loads(line)
    if obj.get("error"):
        return None, "ERROR: %s" % json.dumps(obj["error"])
    body = obj.get("response", {}).get("body", {})
    choices = body.get("choices") or []
    if not choices:
        return None, "NO CHOICES: %s" % json.dumps(obj)[:400]
    msg = choices[0].get("message", {})
    content = msg.get("content") or ""
    reasoning = msg.get("reasoning") or ""
    return (reasoning, content)


def estimate_chars(chars):
    prompt_tokens = int(chars * 0.35)
    completion_tokens = 30000 if chars > 150000 else 12000
    return prompt_tokens, completion_tokens


def main():
    ap = argparse.ArgumentParser(
        description="Batch referee+resolve pass on v6.")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default="high",
                    choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--paper", default=DEFAULT_PAPER)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--resolve", action="store_true",
                    help="resolve the previous review's fatal blockers "
                         "instead of running a fresh cold review")
    ap.add_argument("--targeted", action="store_true",
                    help="targeted re-review of the two Section 10 "
                         "repairs (seam kernel + spectrum/adjoint domain)")
    ap.add_argument("--review", default="docs/openrouter_review.md",
                    help="previous review to resolve (with --resolve)")
    ap.add_argument("--batch-id", default=None,
                    help="re-attach to an existing batch instead of "
                         "submitting a new one (skip paper/model/effort)")
    ap.add_argument("--dry-run", action="store_true",
                    help="build the request and print a cost estimate only")
    args = ap.parse_args()

    if args.resolve and args.out == DEFAULT_OUT:
        args.out = "docs/openrouter_resolution.md"
    if args.targeted and args.out == DEFAULT_OUT:
        args.out = "docs/openrouter_review_v9.md"

    if not args.batch_id:
        paper = load_paper(args.paper)
        if args.resolve:
            with open(args.review, encoding="utf-8") as fh:
                review = fh.read()
            requests = build_resolve_request(paper, review, args.model,
                                             args.effort)
            chars = len(paper) + len(review)
        elif args.targeted:
            requests = build_v9_request(paper, args.model, args.effort)
            chars = len(paper)
        else:
            requests = build_v8_request(paper, args.model, args.effort)
            chars = len(paper)
        pt, ct = estimate_chars(chars)
        sys.stderr.write(
            "paper=%s  chars=%d  est prompt=%.0f tokens  est completion=%d\n"
            % (args.paper, chars, pt, ct)
        )
        sys.stderr.write(
            "batch estimate ~$%.3f (prompt $4/M, completion $20/M)\n"
            % (pt * 4e-6 + ct * 20e-6)
        )
    else:
        requests = None

    if args.dry_run:
        if args.batch_id:
            raise SystemExit("--dry-run and --batch-id are mutually "
                             "exclusive")
        sys.stderr.write("dry run: request built, not submitted\n")
        return

    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise SystemExit("OPENROUTER_API_KEY is not set")

    if args.batch_id:
        batch_id = args.batch_id
        sys.stderr.write("re-attaching to batch %s\n" % batch_id)
    else:
        batch_id = submit_batch(key, args.model, requests)
        sys.stderr.write("batch %s submitted\n" % batch_id)
    done = poll_batch(key, batch_id)
    status = done.get("status")
    if status != "completed":
        raise SystemExit("batch ended with status %s\n%s"
                         % (status, json.dumps(done, indent=2)))

    output_file_id = done.get("output_file_id")

    if done.get("results"):
        reasoning, content = extract_inline(done["results"][0])
    elif output_file_id:
        lines = download_lines(key, output_file_id)
        reasoning, content = extract_content(lines[0])
    else:
        raise SystemExit("completed batch has neither inline results nor "
                         "an output_file_id:\n%s"
                         % json.dumps(done, indent=2))

    if content is None:
        raise SystemExit("no successful review in output")
    if args.batch_id:
        model_line = "model: %s (from batch %s)" % (
            done.get("model", args.model), batch_id)
        effort_line = "effort: (not recorded on resume)"
        paper_line = "paper: (see batch id %s)" % batch_id
    else:
        model_line = "model: %s" % args.model
        effort_line = "effort: %s" % args.effort
        if args.resolve:
            paper_line = "paper: %s (resolving %s)" % (args.paper, args.review)
        else:
            paper_line = "paper: %s" % args.paper
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("# OpenRouter batch referee pass\n\n")
        fh.write("%s\n%s\n%s\n\n" % (model_line, effort_line, paper_line))
        if reasoning:
            fh.write("## Reasoning trace\n\n```\n%s\n```\n\n" % reasoning)
        fh.write("## Review\n\n%s\n" % content)
    sys.stderr.write("review written to %s\n" % args.out)


if __name__ == "__main__":
    main()
