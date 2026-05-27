# Project Instructions

This file provides context for AI assistants working on this project.

## Project Type: Unknown

<!-- Add build/test commands here -->


## Guidelines

- Follow existing code style and patterns
- Write tests for new functionality
- Keep changes focused and atomic
- Document public APIs

## Important Notes

Some relevant work:

Tomita-Takesaki Modulat theory and >Rindler Space:
https://rojefferson.blog/2018/08/20/tomita-takesaki-in-rindler-space/

The Bisognano-Wichmann theorem establishes that in algebraic quantum field theory, the Tomita-Takesaki modular group associated with the von Neumann algebra of observables in a Rindler wedge (and the Minkowski vacuum state) coincides with the Lorentz boost transformations that preserve that wedge. 

Key implications include:

Thermal Nature: The modular group generates a one-parameter automorphism group that satisfies the KMS condition, indicating that the Minkowski vacuum appears as a thermal state (Unruh effect) to a uniformly accelerated observer in the Rindler wedge. 
Modular Conjugation: The modular conjugation operator (from the polar decomposition of the Tomita operator) acts as a PCT symmetry (Parity, Charge conjugation, and Time reversal) operator, mapping the algebra of the right Rindler wedge to the left Rindler wedge. 
Geometric Action: This result provides a rigorous link between the abstract algebraic structure of local observables and the geometric symmetries of spacetime, showing that the vacuum is a KMS state with respect to Lorentz boosts. 

## RTK Integration

Use `rtk <command>` instead of raw shell commands to reduce token waste.
RTK strips boilerplate, progress bars, and noise while preserving errors,
test failures, diffs, and meaningful output.

## Supported commands

| Pattern | What it does |
|---------|-------------|
| `rtk cargo test` | Only failure summaries (~92% saved) |
| `rtk cargo build` | Compact build status |
| `rtk cargo check` | Error/warning summary |
| `rtk cargo clippy` | Lint issues only |
| `rtk cargo fmt --check` | Pass/fail with diffs |
| `rtk git status` | 3-line compact status (~81% saved) |
| `rtk git diff` | Condensed diff (~75% saved) |
| `rtk git log` | Compact log (~80% saved) |
| `rtk git add/commit/push` | Single-line confirmation (~92% saved) |
| `rtk git pull/fetch` | Compact summary |
| `rtk git branch` | Branch list compact |
| `rtk ls <path>` | Compact directory tree (~80% saved) |
| `rtk find <path>` | Filtered results (~78% saved) |
| `rtk grep <pattern>` | Filtered matches (~50% saved) |
| `rtk err <command>` | Errors/warnings only |
| `rtk test <command>` | Test wrapper, failures only (~90% saved) |
| `rtk pip list` / `rtk npm list` | Compact dependency tree |
| `rtk python -m pytest` | Filtered test output |
| `rtk -u <command>` | Ultra-compact mode (ASCII icons, inline) |
| `rtk -v <command>` | Verbose (show filtering details on stderr) |

## How it works

When I run `rtk git status`, RTK filters the raw output before I see it.
The same information reaches my context window in ~20% of the tokens.

## Passthrough

Commands RTK doesn't recognize (e.g. `git rebase`, `git cherry-pick`,
custom scripts) run unmodified — no data loss, no blocking.

## Disable per-command

```bash
RTK_DISABLED=1 git status   # runs raw, no filtering
```

## Genesis

This project uses [rtk (Rust Token Killer)](https://github.com/rtk-ai/rtk)
to keep token usage manageable during long sessions on Hegel's
_Wissenschaft der Logik_ corpus.
