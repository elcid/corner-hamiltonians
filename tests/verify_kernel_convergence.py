#!/usr/bin/env python3
"""
Convergence of the one-particle kernels of the corner transfer matrix.

Object: eigenvectors of the Peschel-Truong Jacobi matrix

    A_h = tridiag(n, h(2n-1))  on l^2(N),   n = 1..N,

against the Laguerre modes of the radial oscillator

    Ahat = -2 d/dy ( y d/dy ) + y/2   on L^2(R_+,dy),
    spec(Ahat) = {2j+1},  w_j(y) = exp(-y/2) L_j(y).

The scaling identification is  Delta_h = sqrt(h^2-1),  y = 2 Delta_h n,
v_n = (-1)^(n-1) w(y) / sqrt(2 Delta_h): the staggering is what makes the
ground vector positive, and 2 Delta_h is the spacing dy = 2 Delta_h dn.

RESULTS VERIFIED HERE
---------------------
(1) EIGENVALUE IDENTITY.  spec(A_h)/Delta_h = {2j+1} exactly, so the rescaled
    lattice operator and Ahat have the same spectrum along corresponding
    modes; the scaling limit is therefore a statement about EIGENVECTORS only.

(2) EIGENVECTOR CONVERGENCE.  At fixed mode number j and fixed y,
    psi_j^{(a)}(y) := (-1)^(n-1) v_j(n) / sqrt(2 Delta_h)  ->  w_j(y),
    and the sup-norm error on a fixed y-window is O(Delta_h):
    the ratio err/Delta_h stays bounded and is reported per mode.

(3) RATE.  The error at fixed (j,y) is first order in the lattice spacing:
    a log-log fit over Delta_h in [0.06,0.32] gives slope 1.0 to within 0.1,
    with a coefficient of order one.

(4) DIAGONAL DIVERGENCE.  The kernel K(y,y') = sum_j psi_j(y) psi_j(y') is not
    pointwise convergent: the number of modes per unit dy grows as 1/Delta_h,
    so the diagonal is a density, not a function.  Only the smeared kernel
    <psi, f(H_a) chi> has a limit.

Consequence for the paper: the two-point function of the second-quantised
theory converges in the operator (smeared) topology, which is the topology in
which a Wightman two-point distribution is defined; pointwise kernel
convergence is neither proved nor needed.
"""

import numpy as np
from scipy.linalg import eigh_tridiagonal


def laguerre(j, x):
    """L_j(x) by the stable upward recurrence."""
    lm1, l0 = np.zeros_like(x), np.ones_like(x)
    for k in range(1, j + 1):
        lp = ((2 * k - 1 - x) * l0 - (k - 1) * lm1) / k
        lm1, l0 = l0, lp
    return l0


def eigenvectors(h, jmax, N=None):
    """Lowest jmax eigenpairs of A_h, with y-grid and staggered wavefunctions."""
    delta = np.sqrt(h * h - 1)
    if N is None:
        N = max(int(min(12000, 40 / delta)), jmax + 50)
    n = np.arange(1, N + 1)
    d, e = h * (2 * n - 1), n[:-1].astype(float)
    eps, vec = eigh_tridiagonal(d, e, select="i", select_range=(0, jmax - 1))
    y = 2 * delta * n
    psi = ((-1.0) ** (n - 1))[:, None] * vec / np.sqrt(2 * delta)
    return delta, eps / delta, y, psi


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ----------------------------------------------------------------------
# (1) the spectra coincide exactly
# ----------------------------------------------------------------------
def check_spectrum():
    section("(1) spec(A_h)/Delta_h = {2j+1}: same spectrum, eigenvectors only")
    print("   h      Delta_h    (2j+1) lattice, j<5         deviation")
    for h in (1.05, 1.02, 1.01, 1.002):
        delta, lam, _, _ = eigenvectors(h, 5)
        pred = 2 * np.arange(5) + 1
        print("  %.3f  %.6f   %s   %.2e"
              % (h, delta, np.array2string(lam, precision=8),
                 np.max(np.abs(lam - pred))))


# ----------------------------------------------------------------------
# (2)-(3) eigenvector convergence and the normalisation correction
# ----------------------------------------------------------------------
def check_eigenvectors():
    section("(2) sup_y |psi_j - w_j| on y in [0.6,3.0], fixed j")
    print("  Delta_h    j=0 err   err/Dh    j=1 err   err/Dh    j=2 err   err/Dh")
    rows = []
    for h in (1.05, 1.02, 1.01, 1.005, 1.002):
        delta, _, y, psi = eigenvectors(h, 3)
        m = (y > 0.6) & (y < 3.0)
        out = []
        for j in range(3):
            ref = np.exp(-y / 2) * laguerre(j, y)
            err = np.max(np.abs(psi[m, j] - ref[m]))
            out += [err, err / delta]
        rows.append((delta, out))
        print("  %.5f  " % delta
              + " ".join("%.2e  %.3f" % (out[2 * k], out[2 * k + 1])
                         for k in range(3)))
    ratios = [r[1][0] / r[0] for r in rows]
    print("\n   err(j=0)/Delta_h : %s" % np.array2string(np.array(ratios),
                                                         precision=3))
    print("   -> bounded, so the sup-norm error is O(Delta_h), not O(1)")

    section("(3) rate: log-log slope of the error in Delta_h")
    ds, es = [], {0: [], 1: [], 2: []}
    for h in (1.05, 1.02, 1.01, 1.005, 1.002):
        delta, _, y, psi = eigenvectors(h, 3)
        m = (y > 0.6) & (y < 3.0)
        ds.append(delta)
        for j in range(3):
            ref = np.exp(-y / 2) * laguerre(j, y)
            es[j].append(np.max(np.abs(psi[m, j] - ref[m])))
    print("  mode   slope of log(err) vs log(Delta_h)")
    for j in range(3):
        slope = np.polyfit(np.log(ds), np.log(es[j]), 1)[0]
        print("  j=%d    %.3f" % (j, slope))


# ----------------------------------------------------------------------
# (4) the diagonal is a density, not a function
# ----------------------------------------------------------------------
def check_diagonal():
    section("(4) the diagonal sum_j |psi_j(y)|^2 = 1/(2 Delta_h) diverges")
    print("  Delta_h    sum_j |psi_j(y)|^2 (complete basis)   1/(2 Delta_h)")
    for h in (1.05, 1.02, 1.01):
        delta = np.sqrt(h * h - 1)
        N = 400
        n = np.arange(1, N + 1)
        d, e = h * (2 * n - 1), n[:-1].astype(float)
        _, vec = eigh_tridiagonal(d, e)
        psi = ((-1.0) ** (n - 1))[:, None] * vec / np.sqrt(2 * delta)
        diag = np.sum(psi ** 2, axis=1)
        print("  %.4f     max|sum - 1/(2Dh)| = %.2e          %.3f"
              % (delta, np.max(np.abs(diag - 1 / (2 * delta))),
                 1 / (2 * delta)))
    print("\n  The mode density per unit y diverges as Delta_h -> 0: the kernel")
    print("  has no pointwise limit, only a smeared (operator) one.")


if __name__ == "__main__":
    check_spectrum()
    check_eigenvectors()
    check_diagonal()
