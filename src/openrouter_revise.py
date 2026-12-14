#!/usr/bin/env python3
"""Ask Astra to produce the next manuscript revision (v7) as full LaTeX.

Sends CTM_Modular_Paper_v6.1.tex plus the v6 referee report
(docs/openrouter_review_v6.md, whose changes are already applied) to the
OpenRouter batch endpoint and extracts the complete revised LaTeX source from
the reply. Writes the raw reply to docs/openrouter_revise.md and the extracted
document to CTM_Modular_Paper_v7.tex. stdlib-only; the API key is read from
OPENROUTER_API_KEY.

Usage:
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_revise.py \
      [--paper CTM_Modular_Paper_v6.1.tex] \
      [--review docs/openrouter_review_v6.md] [--dry-run]
  OPENROUTER_API_KEY=sk-... python3 src/openrouter_revise.py --batch-id <id>
"""

import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from openrouter_batch_review import (  # noqa: E402
    DEFAULT_MODEL, download_lines, extract_content, extract_inline,
    poll_batch, submit_batch,
)

DEFAULT_PAPER = "CTM_Modular_Paper_v6.1.tex"
DEFAULT_REVIEW = "docs/openrouter_review_v6.md"
DEFAULT_OUT = "docs/openrouter_revise.md"
DEFAULT_TEX = "CTM_Modular_Paper_v7.tex"

SYSTEM = (
    "You are a research mathematician revising a LaTeX manuscript. Output "
    "ONLY the complete revised LaTeX source of the whole document, inside a "
    "single fenced block:\n\n"
    "```latex\n<entire document>\n```\n\n"
    "No prose, no commentary, nothing before or after the block. Preserve "
    "the preamble, every custom macro, every label, and the "
    "thebibliography environment verbatim unless a change is forced. The "
    "document must compile with pdflatex."
)


def build_request(paper, review, model, effort):
    user = (
        "You are revising a manuscript. The complete LaTeX source of the "
        "current version, CTM_Modular_Paper_v6.1.tex, follows the referee "
        "report below. That report was written against the previous version "
        "v6, and its changes have ALREADY been applied to produce this v6.1. "
        "Your task: (1) cold-re-read v6.1 for any remaining mathematical "
        "errors, unsupported claims, overclaims, or inconsistencies; "
        "(2) apply any further corrections; (3) output the COMPLETE revised "
        "LaTeX source for version v7 as ONE fenced latex block. Do not "
        "restate the report. Keep the document's structure, sectioning, "
        "labels, macros, and bibliography unless a change is forced. Every "
        "change must preserve compilability with pdflatex.\n\n"
        "=== REFEREE REPORT (already applied) ===\n\n" + review +
        "\n\n=== MANUSCRIPT v6.1 ===\n\n" + paper
    )
    return [{
        "custom_id": "revise-v7",
        "body": {
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": user},
            ],
            "reasoning_effort": effort,
        },
    }]


def extract_latex_block(text):
    """Return the first ```latex ... ``` (or bare ```) fenced block content."""
    m = re.search(r"```(?:latex|tex)?\s*\n(.*?)```", text, re.DOTALL)
    if m:
        return m.group(1)
    # fallback: a leading \documentclass through \end{document}
    start = text.find("\\documentclass")
    end = text.find("\\end{document}")
    if start != -1 and end != -1:
        return text[start:end + len("\\end{document}")]
    return None


def main():
    ap = argparse.ArgumentParser(
        description="Ask Astra for the full v7 revision as LaTeX.")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default="high",
                    choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--paper", default=DEFAULT_PAPER)
    ap.add_argument("--review", default=DEFAULT_REVIEW)
    ap.add_argument("--out", default=DEFAULT_OUT)
    ap.add_argument("--tex", default=DEFAULT_TEX)
    ap.add_argument("--batch-id", default=None,
                    help="re-attach to an existing batch (skip model/effort)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not args.batch_id:
        with open(args.paper, encoding="utf-8") as fh:
            paper = fh.read()
        with open(args.review, encoding="utf-8") as fh:
            review = fh.read()
        requests = build_request(paper, review, args.model, args.effort)
        chars = len(paper) + len(review)
        pt = int(chars * 0.35)
        ct = int(len(paper) * 0.45) + 4000
        print("paper=%s (%d chars) review=%s (%d chars)"
              % (args.paper, len(paper), args.review, len(review)))
        print("est prompt tokens: %d  completion: %d" % (pt, ct))
        print("est cost @ batch ($4/M in, $20/M out): $%.3f"
              % (pt / 1e6 * 4 + ct / 1e6 * 20))
        if args.dry_run:
            return
    else:
        requests = None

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

    if done.get("results"):
        reasoning, content = extract_inline(done["results"][0])
    elif done.get("output_file_id"):
        lines = download_lines(key, done["output_file_id"])
        reasoning, content = extract_content(lines[0])
    else:
        raise SystemExit("completed batch has neither inline results nor "
                         "an output_file_id")

    if content is None:
        raise SystemExit(reasoning)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        fh.write("# OpenRouter revision pass (v6.1 -> v7)\n\n")
        fh.write("model: %s\nbatch: %s\n\n" % (done.get("model", args.model),
                                               batch_id))
        if reasoning:
            fh.write("## Reasoning trace\n\n```\n%s\n```\n\n" % reasoning)
        fh.write("## Raw reply\n\n%s\n" % content)
    print("wrote %s (%d chars)" % (args.out, len(content)))

    tex = extract_latex_block(content)
    if tex is None:
        raise SystemExit("no fenced latex block / documentclass found in reply")
    with open(args.tex, "w", encoding="utf-8") as fh:
        fh.write(tex.rstrip() + "\n")
    print("wrote %s (%d chars)" % (args.tex, len(tex)))


if __name__ == "__main__":
    main()
