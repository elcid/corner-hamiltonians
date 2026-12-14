#!/usr/bin/env python3
"""Ask Astra (OpenRouter batch, half price) to ATTACK the open problem stated
in the abstract of CTM_Modular_Paper.tex:

    "Identification with a planar Ising Boltzmann corner or with the vacuum
     modular data of a relativistic Rindler wedge is neither assumed nor
     concluded."

The task is not to review the manuscript but to try to close (or rigorously
obstruct) the identification: (a) the planar Ising corner transfer matrix
boundary state vs the free-fermion corner Gibbs state; (b) the Rindler-wedge
modular data vs the lattice scaling limit. stdlib-only; the API key is read
from OPENROUTER_API_KEY at call time and never written anywhere.

Usage:
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_attack.py \
      [--model openai/gpt-6.3-astra] [--effort high] [--dry-run]
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_attack.py --batch-id <id>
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

DEFAULT_OUT = "docs/openrouter_attack.md"

SYSTEM = (
    "You are a research mathematician in operator algebras, exactly solvable "
    "lattice models and constructive/statistical field theory. You are asked "
    "to ATTACK a specific open identification problem, not to review a paper. "
    "Your job is to try to prove the identification, or to prove it cannot "
    "hold without a named additional input, or to pinpoint the precise "
    "obstruction. For each route give: (i) a feasibility verdict (provable "
    "with current tools / plausible but needs a specific named input / likely "
    "false as stated); (ii) the step-by-step attack; (iii) the exact "
    "obstruction or missing input; (iv) 3-6 specific papers with their precise "
    "role. Mark every heuristic step as heuristic. Be rigorous and explicit "
    "about signs, temperatures, normalizations and representations."
)


def build_request(model, effort):
    user = (
        "The manuscript \"Free-Fermion Corner Hamiltonians and Modular "
        "Theory\" (CTM_Modular_Paper.tex) proves the following, all clean: "
        "(i) thm:main separates the positive boundary semigroup "
        "B_h(u)=Gamma(e^{-uA_h})=e^{-u dGamma(A_h)}, A_h>=0, inf spec A_h="
        "Delta_h>0, from the signed standard modular generator of the Gibbs "
        "state omega_beta=e^{-beta dGamma(A_h)}/Z on the CAR Fock space; "
        "(ii) thm:car_corner realizes omega_beta on a doubled self-dual CAR "
        "algebra M(q) with one-particle modular operator "
        "delta_beta=e^{-beta A_h} oplus e^{+beta Abar_h} and Gibbs covariance "
        "C_beta=(1+e^{beta A_h})^{-1}; (iii) thm:scaling/thm:constructive give "
        "two quasifree scaling limits -- a discrete-spectrum Laguerre operator "
        "in an apex coordinate, and multiplication by mu Y in a physical "
        "coordinate -- with strong convergence of the standard modular groups "
        "on a common doubled Fock space; (iv) thm:ctm_exists/thm:agreement give "
        "a covariance criterion eq:physical_corner_test and a nonnegative-"
        "weight XX Hamiltonian-limit network whose boundary state realizes "
        "the criterion.\n\n"
        "THE OPEN PROBLEM (the abstract states it is neither assumed nor "
        "concluded): \"Identification with a planar Ising Boltzmann corner or "
        "with the vacuum modular data of a relativistic Rindler wedge.\"\n\n"
        "ATTACK TASK. Try to close, or rigorously obstruct, BOTH halves:\n\n"
        "(1) Planar Ising Boltzmann corner. Can the free-fermion corner Gibbs "
        "state omega_beta (covariance (1+e^{beta A_h})^{-1} with the doubled "
        "CAR realization of thm:car_corner) be identified with the boundary "
        "state of the planar Ising model corner transfer matrix (Baxter CTM) "
        "at finite lattice spacing, for some A_h and beta? The known inputs: "
        "the Onsager/Baxter star-triangle and elliptic parametrization of the "
        "critical Ising CTM, the Peschel-Truong free-fermion diagonalization, "
        "and Palmer's planar Ising Clifford/Fock realization. Either exhibit "
        "the covariance and the identification, or prove that the Ising corner "
        "is NOT quasifree (or not with a covariant A_h of the required form), "
        "and state what weaker identification survives.\n\n"
        "(2) Rindler wedge. Can the scaling limit of (1), or of the XX "
        "Hamiltonian-limit network, reproduce the Bisognano-Wichmann modular "
        "data of a massive relativistic Rindler wedge -- modular group "
        "e^{-2 pi i t K}, K the Lorentz boost, cyclic/separating vacuum, PCT "
        "conjugation? The known obstruction: the physical-coordinate limit is "
        "multiplication by mu Y (a non-relativistic, non-self-adjoint-"
        "covariant limit), while a wedge modular operator requires a "
        "relativistic one-particle mass shell. Either bridge this via Wightman "
        "reconstruction of the wedge algebra from the scaling limit, or prove "
        "that no massive relativistic wedge algebra is produced by this limit, "
        "and state precisely what additional structure (massive continuum "
        "limit, relativistic dispersion, wedge locality) is required.\n\n"
        "SOURCES TO DRAW ON: Baxter's corner transfer matrices and the "
        "star-triangle relations; Palmer, \"Planar Ising Correlations\"; "
        "Peschel-Truong and the free-fermion corner; Onsager's solution; "
        "Bisognano-Wichmann; Hislop-Longo and the wedge modular theory; "
        "Araki-Wyss / Araki-Woods; constructive QFT (Glimm-Jaffe, "
        "Guerra-Rosen-Simon).\n\n"
        "Deliver: for EACH half, (i) a feasibility verdict, (ii) the attack "
        "step by step, (iii) the precise obstruction or the closed proof, "
        "(iv) the specific papers and their exact role. End with a one-"
        "paragraph verdict: what, if anything, the manuscript could now "
        "legitimately claim beyond 'neither assumed nor concluded'."
    )
    return [{
        "custom_id": "attack",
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
        description="Ask Astra to attack the abstract's identification problem.")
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
        fh.write("# OpenRouter batch attack pass\n\n")
        fh.write("model: %s\n" % done.get("model", args.model))
        fh.write("batch: %s\n\n" % batch_id)
        if reasoning:
            fh.write("## Reasoning trace\n\n```\n%s\n```\n\n" % reasoning)
        fh.write("## Attack\n\n%s\n" % content)
    print("wrote %s (%d chars)" % (args.out, len(content)))


if __name__ == "__main__":
    main()
