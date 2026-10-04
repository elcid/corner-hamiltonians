#!/usr/bin/env python3
"""
Verification of the exact equidistant spectrum of the Ising CTM Hamiltonian,
from Truong-Peschel, "The Corner Transfer Matrix of Some Free-Fermion
Systems and Meixner's Polynomials" (IJMP B 4 (1990) 895), eq. (6) and (13).

The CTM of the Ising model is  A = exp(-u H_N), where H_N is the
inhomogeneous transverse-field chain whose single-fermion sector is the
tridiagonal eigenvalue problem (isotropic lambda=1 case, eq. (6)):

    (n-1) v_{n-1} + n v_{n+1} + h (2n-1) v_n = eps v_n ,   n = 1..N

with v_0 = v_{N+1} = 0.  For h > 1 (massive regime, T < T_c) the low-lying
levels are EQUIDISTANT:

    eps_l = (2l+1) sqrt(h^2 - 1) ,   l = 0,1,2,...        (their eq. (13))

which is the Araki-Woods oscillator spectrum (equally spaced odd multiples
of sqrt(h^2-1)); at h = 1 (critical point) the spectrum becomes quadratic
(conformal limit).  We verify eq. (13) to machine precision at large N.
"""
import numpy as np


def tridiag_eigs(N, h):
    """Eigenvalues of the CTM single-fermion matrix, eq. (6)."""
    n = np.arange(1, N + 1)
    diag = h * (2 * n - 1)
    sub = np.arange(1, N)          # coefficient (n-1) on v_{n-1}, n=2..N
    sup = np.arange(1, N)          # coefficient n on v_{n+1}
    A = np.diag(diag) + np.diag(sub, -1) + np.diag(sup, 1)
    return np.linalg.eigvalsh(A)


def main():
    print("=" * 84)
    print("Ising CTM single-fermion spectrum (Truong-Peschel eq. 6, 13)")
    print("eps_l = (2l+1) sqrt(h^2-1)  (equidistant, massive regime h>1)")
    print("=" * 84)
    for h in (1.5, 2.0, 3.0):
        print(f"\n### h = {h}  (massive regime, sqrt(h^2-1) = "
              f"{np.sqrt(h**2 - 1):.6f}) ###")
        print(f"{'N':>6} {'eps_0':>12} {'eps_1/eps_0':>11} {'eps_2/eps_0':>11} "
              f"{'eps_3/eps_0':>11} {'dev (low-lying)':>16}")
        for N in (50, 200, 1000, 4000):
            ev = np.sort(tridiag_eigs(N, h))
            ev = ev[ev > 0]          # positive single-fermion levels
            D = np.sqrt(h**2 - 1)
            # predicted low-lying: (2l+1) D for l = 0,1,2,3
            pred = np.array([(2 * l + 1) * D for l in range(4)])
            obs = ev[:4] if len(ev) >= 4 else ev
            ratios = obs / obs[0] if obs[0] > 0 else np.zeros(len(obs))
            dev = np.max(np.abs(obs - pred) / D)
            print(f"{N:>6} {obs[0]:>12.6f} {ratios[1]:>11.5f} {ratios[2]:>11.5f} "
                  f"{ratios[3]:>11.5f} {dev:>16.2e}")
    # critical point h = 1: quadratic spectrum (conformal limit)
    print("\n### h = 1 (critical): spectrum -> quadratic in l (conformal) ###")
    for N in (100, 500, 2000):
        ev = np.sort(tridiag_eigs(N, 1.0))
        ev = ev[ev > 1e-9]
        if len(ev) >= 4:
            print(f"N={N:>5}: first 4 eps = {np.array2string(ev[:4], precision=4)}"
                  f"  (ratios -> {np.array2string(ev[1:4]/ev[0], precision=3)})")


if __name__ == "__main__":
    main()
