#!/usr/bin/env python3
"""Ask Astra (OpenRouter batch, half price) to ATTACK the Rindler-wedge half of
the paper's main claim: whether the Bisognano-Wichmann modular data of a
massive relativistic Rindler wedge (modular group e^{-2 pi i t K} with K the
Lorentz boost, cyclic/separating vacuum, PCT conjugation) is closable from the
manuscript's lattice corner constructions, and whether it is "similarly
closable" to the planar-Ising half already attacked (docs/openrouter_attack.md,
Theorem B). stdlib-only; API key from OPENROUTER_API_KEY at call time.

Usage:
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_attack_wedge.py \
      [--model openai/gpt-6.3-astra] [--effort high] [--dry-run]
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_attack_wedge.py --batch-id <id>
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from openrouter_batch_review import (  # noqa: E402
    BASE, DEFAULT_MODEL, download_lines, extract_content, extract_inline,
    http, poll_batch, submit_batch,
)

DEFAULT_OUT = "docs/openrouter_attack_wedge.md"

SYSTEM = (
    "You are a research mathematician in algebraic quantum field theory, "
    "modular (Tomita-Takesaki) theory and the mathematics of lattice-to-"
    "continuum limits. You are asked to ATTACK one half of a paper's main "
    "claim, not to review the paper: determine whether the Bisognano-Wichmann "
    "modular data of a massive relativistic Rindler wedge is closable from the "
    "manuscript's lattice corner constructions. For every route give: (i) a "
    "feasibility verdict (provable with current tools / plausible but needs a "
    "named input / likely false as stated); (ii) the step-by-step attack, "
    "rigorous where possible; (iii) the exact obstruction or missing input; "
    "(iv) 3-6 specific papers and their precise role. Mark heuristic steps as "
    "heuristic. Be explicit about signs, the 2pi normalization, self-"
    "adjointness domains, and the difference between abstract modular "
    "equivalence and geometric wedge identification."
)


def build_request(model, effort):
    user = (
        "MANUSCRIPT (\"Free-Fermion Corner Hamiltonians and Modular Theory\"). "
        "Proved cleanly: (i) thm:main separates the positive boundary "
        "semigroup B_h(u)=Gamma(e^{-uA_h})=e^{-u dGamma(A_h)}, A_h>=0, "
        "inf spec A_h=Delta_h>0, from the signed standard modular generator of "
        "the Gibbs state omega_beta on the CAR Fock space; (ii) thm:car_corner "
        "realizes omega_beta on a doubled self-dual CAR algebra M(q) with "
        "one-particle modular operator delta_beta=e^{-beta A_h} oplus "
        "e^{+beta Abar_h} and Gibbs covariance C_beta=(1+e^{beta A_h})^{-1}; "
        "(iii) thm:scaling/thm:constructive give two quasifree scaling limits "
        "-- a discrete-spectrum Laguerre operator in an apex coordinate, and "
        "multiplication by mu Y in a physical coordinate -- with strong "
        "convergence of the standard modular groups on a common doubled Fock "
        "space; (iv) thm:ctm_exists/thm:agreement give a covariance criterion "
        "eq:physical_corner_test and a nonnegative-weight XX Hamiltonian-limit "
        "network realizing it.\n\n"
        "THE TARGET CLAIM (the abstract states it is neither assumed nor "
        "concluded): identification with \"the vacuum modular data of a "
        "relativistic Rindler wedge\" -- i.e. modular group Delta^{it}="
        "U(Lambda(-2 pi t)) for K the Lorentz boost, cyclic and separating "
        "vacuum, and PCT modular conjugation J, on the right-wedge field "
        "algebra of a massive relativistic free field.\n\n"
        "PREVIOUS ATTACK (docs/openrouter_attack.md, Theorem B) claimed a "
        "near-critical route: set k(a)=e^{-ma} (m>0) in the planar Ising "
        "modulus, scale x=a(j-1/2), retain the SIGNED two-component Majorana "
        "corner operator L_{R,k(a)} and the full-row polarization P_{k(a)}; "
        "then strong-resolvent convergence H_D=-i sigma_x d_x + m sigma_y and "
        "K_R=-i sigma_x (x d_x + 1/2) + m x sigma_y; covariance "
        "S_R=(1+e^{-2 pi K_R})^{-1}; vacuum = massive free Majorana field rep; "
        "right-half-line CAR algebra = right-wedge field algebra; "
        "Delta^{it}=U(Lambda(-2 pi t)), J=Z Theta (Klein-twisted PCT). Scope "
        "restriction noted: equal-time Majorana only, not full Euclidean "
        "Schwinger reconstruction.\n\n"
        "YOUR ATTACK TASK. Determine whether the Rindler-wedge modular data "
        "is SIMILARLY CLOSABLE (as clean and provable as the planar-Ising "
        "half), and give the rigorous route or the precise obstruction:\n\n"
        "(1) Rigorous gap-check of Theorem B. Is the strong-resolvent "
        "convergence of the signed corner operator to K_R valid (domains, "
        "self-adjointness, the 1/2 shift, the mx sigma_y potential)? Does the "
        "half-line covariance S_R=(1+e^{-2 pi K_R})^{-1} imply the stated "
        "modular data, or is a positive-energy condition, wedge locality, or "
        "an additional reconstruction step missing?\n\n"
        "(2) Can the XX Hamiltonian-limit network (thm:ctm_exists/"
        "thm:agreement) OR the physical-coordinate limit (multiplication by "
        "mu Y) produce the SAME wedge modular data, or are they obstructed by "
        "the lack of a relativistic dispersion / positive-energy mass shell? "
        "State whether the obstruction is spectral (no-go) or spatial "
        "(localization), and prove which.\n\n"
        "(3) What is the MINIMAL additional structure required: relativistic "
        "dispersion, wedge locality (duality), positive energy, or the full "
        "Osterwalder-Schrader Euclidean reconstruction? Which single theorem "
        "must the manuscript add to legitimately claim the wedge modular "
        "data?\n\n"
        "(4) Give the exact statement of a candidate theorem (call it "
        "Theorem B', or a strengthened Theorem B) that the manuscript could "
        "prove, with hypotheses explicit, and say which steps are genuinely "
        "new work vs standard.\n\n"
        "SOURCES TO DRAW ON: Bisognano-Wichmann; Hislop-Longo (wedge modular "
        "structure of the free massless/massive field); Brunetti-Guido-Longo "
        "(wedge standard subspaces from positive-energy Wigner reps); "
        "Baumgartel-Jurke-Lledo (twisted CAR duality); Araki-Wyss / "
        "Araki-Woods (quasifree modular structure); Glimm-Jaffe / "
        "Guerra-Rosen-Simon (constructive QFT); Osterwalder-Schrader "
        "(Euclidean reconstruction).\n\n"
        "Deliver: (i) a feasibility verdict relative to 'similarly closable'; "
        "(ii) the rigorous attack step by step; (iii) the precise obstruction "
        "or missing input; (iv) the candidate theorem statement with which "
        "steps are new; (v) the specific papers and their exact role. End "
        "with a one-paragraph verdict on whether the wedge half is as "
        "closable as the Ising-corner half."
    )
    return [{
        "custom_id": "attack_wedge",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def estimate_chars(chars):
    return int(chars * 0.35), 30000


def main():
    ap = argparse.ArgumentParser(
        description="Ask Astra to attack the Rindler-wedge half of the claim.")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default="high",
                    choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--batch-id", default=None,
                    help="re-attach to an existing batch (skip model/effort)")
    ap.add_argument("--dry-run", action="store_true",
                    help="print a cost estimate only")
    args = ap.parse_args()

    if not args.batch_id:
        requests = build_request(args.model, args.effort)
        user_chars = len(requests[0]["body"]["messages"][1]["content"])
        p_tok, c_tok = estimate_chars(user_chars)
        print("prompt chars:", user_chars)
        print("est prompt tokens: %d  completion: %d" % (p_tok, c_tok))
        print("est cost @ batch ($4/M in, $20/M out): $%.3f"
              % (p_tok / 1e6 * 4 + c_tok / 1e6 * 20))
        if args.dry_run:
            return

    key = os.environ.get("OPENROUTER_API_KEY")
    if not key:
        raise SystemExit("OPENROUTER_API_KEY is not set")

    if args.batch_id:
        batch_id = args.batch_id
    else:
        batch_id = submit_batch(key, args.model, requests)
        print("batch:", batch_id)

    done = poll_batch(key, batch_id)
    counts = done.get("request_counts", {})
    if done.get("status") != "completed" or counts.get("failed", 0):
        raise SystemExit("batch did not complete cleanly: %s"
                         % json.dumps(done)[:600])

    output_file_id = done.get("output_file_id")

    if done.get("results"):
        reasoning, content = extract_inline(done["results"][0])
    elif output_file_id:
        lines = download_lines(key, output_file_id)
        if len(lines) != 1:
            sys.stderr.write("unexpected output line count: %d\n" % len(lines))
        reasoning, content = extract_content(lines[0])
    else:
        raise SystemExit("completed batch has neither inline results nor "
                         "an output_file_id:\n%s" % json.dumps(done, indent=2))

    if content is None:
        raise SystemExit(reasoning)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("# OpenRouter batch attack pass (Rindler wedge)\n\n")
        fh.write("model: %s\n" % done.get("model", args.model))
        fh.write("batch: %s\n\n" % batch_id)
        if reasoning:
            fh.write("## Reasoning trace\n\n```\n%s\n```\n\n" % reasoning)
        fh.write("## Attack\n\n%s\n" % content)
    print("wrote %s (%d chars)" % (args.out, len(content)))


if __name__ == "__main__":
    main()
