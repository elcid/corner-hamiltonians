# Free-Fermion Corner Hamiltonians and Modular Theory

![LaTeX](https://img.shields.io/badge/LaTeX-pdflatex-008080)
![Pages](https://img.shields.io/badge/pages-38-3178c6)
![Status](https://img.shields.io/badge/status-preprint-orange)

Studies the corner transfer matrix of a semi-infinite inhomogeneous isotropic XY chain as a modular object: it separates the positive boundary Hamiltonian from the signed Liouvillean that implements the Tomita–Takesaki modular group of the boundary Gibbs state, and proves the correspondence in two scaling limits.

## Key results

- **Exact one-particle structure.** The Jacobi operator `A_h = 2hK_0 + K_+ + K_−` diagonalises through an explicit `su(1,1)` conjugacy, giving the spectrum `(2j+1)√(h²−1)`, Meixner eigenfunctions, and an exact energy–mean-position identity.
- **Modular data.** At `h > 1` the fermionic Gibbs density is trace class; the doubled CAR representation, localization projection, reciprocal one-particle modular operator, and a reflection-positive circle realization of the modular group are all constructed explicitly.
- **Two scaling limits.** In the apex coordinate `y = 2√(h²−1) n` the rescaled operator converges to the radial harmonic oscillator with Laguerre modes; in the physical coordinate `Y = an` under `h²−1 = μa(1+O(a))` it converges to multiplication by `μY`, with the quasifree covariances and standard modular groups converging in a common doubled Fock representation.
- **Boundary-state criterion.** A covariance criterion matches a faithful gauge-invariant quasifree four-corner state to a specified fermionic Gibbs state, and a nonnegative-weight XX Hamiltonian-limit network is constructed.

**Scope.** Identification with a planar Ising Boltzmann corner or with the vacuum modular data of a relativistic Rindler wedge is neither assumed nor concluded.

## Build

Requires TeX Live (`pdflatex`).

```bash
latexmk -pdf -interaction=nonstopmode CTM_Modular_Paper.tex
```

`CTM_Modular_Paper.pdf` is tracked and rebuilt automatically by the pre-commit hook whenever the source changes.

## Verify

The numerical claims are checked by print-only scripts against system numpy/scipy (no test framework):

```bash
/usr/bin/python3 tests/verify_scaling_limit.py
```

## Author

Dr. J.R. Reyes Martinez
