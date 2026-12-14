#!/usr/bin/env python3
"""Ask Astra (OpenRouter batch, half price) to DRAFT a new LaTeX section for
CTM_Modular_Paper.tex: Theorem A (planar Ising corner identification) and
Theorem B' (massive near-critical Majorana Rindler wedge), with full proofs,
matching the manuscript's macros, theorem environments and bibliography keys.
Output is raw Markdown containing one ```latex fenced block; the fenced block
is what gets spliced into the manuscript after manual review.

Usage:
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_draft_section.py \
      [--model openai/gpt-6.3-astra] [--effort high] [--dry-run]
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_draft_section.py --batch-id <id>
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

DEFAULT_OUT = "docs/openrouter_draft_section.md"

SYSTEM = (
    "You are a research mathematician writing a rigorous LaTeX section for a "
    "published-quality paper in operator algebras and exactly solvable lattice "
    "models. Produce a COMPLETE, self-contained LaTeX section: statements, "
    "hypotheses, full proofs, references. Match the manuscript's macro, "
    "theorem-environment and bibliography conventions EXACTLY. Mark every "
    "step that is heuristic or unproved. Be explicit about signs, the 2pi "
    "normalization, self-adjointness domains, and the difference between "
    "abstract modular equivalence and geometric wedge identification. Output "
    "EXACTLY ONE ```latex fenced block containing the section (no preamble, "
    "no \\begin{document}); you may add a short Markdown note before and "
    "after the block explaining design choices, but the block itself must be "
    "the complete deliverable."
)


def build_request(model, effort):
    user = (
        "MANUSCRIPT \"Free-Fermion Corner Hamiltonians and Modular Theory\" "
        "(CTM_Modular_Paper.tex). Established results you may \\ref: "
        "thm:main (positive boundary semigroup B_h(u)=Gamma(e^{-uA_h}) "
        "separated from the signed modular generator), thm:car_corner "
        "(doubled self-dual CAR algebra M(q), one-particle modular operator "
        "delta_beta=e^{-beta A_h} oplus e^{+beta Abar_h}, Gibbs covariance "
        "C_beta=(1+e^{beta A_h})^{-1}), thm:scaling and thm:constructive "
        "(apex Laguerre and physical mu Y quasifree scaling limits with "
        "strong convergence of standard modular groups), thm:ctm_exists and "
        "thm:agreement (covariance criterion eq:physical_corner_test and a "
        "nonnegative-weight XX Hamiltonian-limit network), cor:aw_exact "
        "(Fock diagonalisation), eq:key_relation (Delta_h^2 = mu a, c=1), "
        "eq:mass_lat. If unsure of a label, cite it textually instead.\n\n"
        "MACROS (use these, do NOT redefine): \\cM \\cA \\cH \\cR \\cL; "
        "\\bL=\\mathbf{L}, \\bK=\\mathbf{K}; \\R \\C \\Z \\N; "
        "\\tr=\\operatorname{Tr}, \\Ad=\\operatorname{Ad}, "
        "\\Alt, \\Cl, \\Ncal, \\Fock, \\sh, \\ch. Gamma = fermionic "
        "multiplicative second quantisation, dGamma = additive. Theorem "
        "environments share one counter per section: "
        "\\begin{theorem}\\begin{lemma}\\begin{corollary}"
        "\\begin{proposition}\\begin{definition}\\begin{remark} (all take "
        "optional [title]). NOTE: \\Delta_h is the SCALAR energy scale "
        "sqrt(h^2-1), NOT a modular operator -- do not reuse it for the "
        "wedge modular operator (use \\Delta_{W_R} or \\Delta_R).\n\n"
        "BIBLIOGRAPHY KEYS (use ONLY these in \\cite): Baxter82, Thacker86, "
        "Thacker94, GomezHernandez07, GomezRuizAltabaSierra96, "
        "CasiniHuertaMyers11, CHM09, KhoroshkinLeClairPakuliak00, "
        "PeschelTruong90, Palmer07, BisognanoWichmann75, Takesaki70, Sorce24, "
        "ArakiWoods63, ArakiWyss64, Yang52, JimboMiwa95, DFJMN93, "
        "NeebOlafsson14, Lledo09, Longo78, Connes73, Witten18, OS73, "
        "Halmos69, ReedSimon1, GiudiciEtAl18, ZhangEtAl20, YangEtAl25, "
        "Eisler24, BonsignoriEisler24. Do NOT invent new keys.\n\n"
        "THE TWO THEOREMS TO DRAFT (from prior attack passes "
        "docs/openrouter_attack.md and docs/openrouter_attack_wedge.md):\n\n"
        "THEOREM A (planar Ising corner). Isotropic zero-field square-lattice "
        "Ising, 0<kappa<kappa_c with sinh(2 kappa_c)=1; elliptic modulus "
        "k=sinh^2(2 kappa) in (0,1), k'=sqrt(1-k^2), complete elliptic "
        "integral K(k)=int_0^{pi/2} dtheta/sqrt(1-k^2 sin^2 theta). "
        "Face-centred four-corner thermodynamic boundary state, free outer "
        "boundary conditions, Jordan-Wigner from the apex plus an explicit "
        "real Bogoliubov transformation. Then the state is the gauge-invariant "
        "quasifree Gibbs state with beta A_Ising = 4 K(k') |W_k|, "
        "(W_k f)_j = (j-1/2) f_j - k(j-1) f_{j-1}; one-particle energies "
        "(2n+1) epsilon(k), epsilon(k)=pi K(k')/K(k); and the physical "
        "covariance test takes the form D_{R,k} = tanh(2 K(k') L_{R,k}) where "
        "L_{R,k} is the signed corner operator and D_{R,k} the compressed "
        "covariance. Scope: k<1 (subcritical); the CRITICAL infinite-volume "
        "CTM is not a normal trace-class Gibbs density on an ordinary "
        "boundary Fock vacuum -- state this explicitly as a remark.\n\n"
        "THEOREM B' (massive near-critical Majorana Rindler wedge). "
        "Conventions: H=L^2(R;C^2), H_R=L^2(R_+;C^2), c componentwise "
        "conjugation, p=-i d_x, H_D=sigma_x p + m sigma_y (m>0), "
        "P=1_{(0,infty)}(H_D), linear self-dual CAR generators B(f)^*=B(cf), "
        "vacuum omega_0(B(f)^*B(g))=<f,Pg>. Boost K=(1/2)(X H_D + H_D X) "
        "=-i sigma_x (x d_x + 1/2) + m x sigma_y, K_+=K|_{P H}, "
        "U_1(Lambda(s))=e^{is K_+}. Near-critical scaling k(a)=e^{-ma}, "
        "x=a(j-1/2), retaining the SIGNED Majorana corner operator "
        "L_{R,k(a)} and full-row polarization P_{k(a)}. Then: "
        "(a) self-adjointness of the lattice corner + essential self-"
        "adjointness at the apex; (b) joint strong-resolvent convergence "
        "H_D<-..., K_R=-i sigma_x(x d_x+1/2)+m x sigma_y; (c) half-line "
        "covariance S_R=iota_R^* P iota_R=(1+e^{-2 pi K_R})^{-1}; "
        "(d) modular data Delta_{W_R}^{it}=Gamma_a(e^{-2 pi i t K_+})"
        "=U(Lambda(-2 pi t)), J_R=Z Theta with Theta=Gamma_a(sigma_x Rc|"
        "{P H}), Z=(1+i(-1)^N)/(1+i) (Klein twist), and the right-half-line "
        "CAR algebra = right-wedge field algebra; (e) strong convergence "
        "Delta_{R,a}^{it}->Delta_R^{it} and J_{R,a}->J_R locally uniformly in "
        "t. Give the covariance identity its TWO independent proofs: "
        "(1) integrable lattice proof via full-row polarization + signed "
        "corner eigenfunctions + strong-resolvent convergence; (2) continuum "
        "rapidity proof in the positive-energy Majorana representation, "
        "checking the sign and 2pi independently of CTM conventions.\n\n"
        "CRITICAL SIGN CAVEAT to handle explicitly: the signed Majorana "
        "covariance is NOT the same one-particle object as the occupation "
        "covariance C_beta=(1+e^{beta A_h})^{-1}; the Fermi-function sign "
        "reverses with the covariance convention and the modular formula "
        "must change with it -- write the convention clearly at the top and "
        "never change only one sign.\n\n"
        "TASK: write ONE new \\section titled something like "
        "\"Identification with the planar Ising corner and the massive "
        "Majorana wedge\", to be inserted before the bibliography. Include: "
        "a short preamble paragraph tying it to thm:main/thm:car_corner and "
        "stating that it goes beyond the abstract's \"neither assumed nor "
        "concluded\"; a subsection for the planar Ising corner with Theorem A "
        "and its proof (corner covariance, diagonal-row Majorana transfer "
        "matrix, the tanh identity, the K(k')/K(k) spectrum); a subsection "
        "for the wedge with Theorem B' and its proof (self-adjointness, "
        "strong-resolvent scaling, the two proofs of the covariance identity, "
        "positive-energy mass shell, time-slice identification of the "
        "half-line CAR algebra with the wedge algebra, standardness, modular "
        "operator, PCT conjugation and the Klein twist); a closing remark "
        "stating precisely what is NOT claimed (critical infinite-volume "
        "Gibbs normality, full Euclidean/Schwinger reconstruction, order/"
        "disorder fields). Mark the four genuinely-new pieces (coefficient "
        "match of L_{R,k}/P_k, joint strong-resolvent scaling, exact lattice "
        "covariance lemma, convergence of J_a) and the coefficient-matching "
        "hypothesis as assumptions to verify. Cite Baxter82, Palmer07, "
        "PeschelTruong90, BisognanoWichmann75, ArakiWyss64, Longo78, OS73, "
        "ReedSimon1 at their natural places."
    )
    return [{
        "custom_id": "draft_section",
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
    return int(chars * 0.35), 60000


def main():
    ap = argparse.ArgumentParser(
        description="Ask Astra to draft Theorem A + Theorem B' as a LaTeX section.")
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
        fh.write("# OpenRouter batch draft pass (Theorem A + Theorem B')\n\n")
        fh.write("model: %s\n" % done.get("model", args.model))
        fh.write("batch: %s\n\n" % batch_id)
        if reasoning:
            fh.write("## Reasoning trace\n\n```\n%s\n```\n\n" % reasoning)
        fh.write("## Draft\n\n%s\n" % content)
    print("wrote %s (%d chars)" % (args.out, len(content)))


if __name__ == "__main__":
    main()
