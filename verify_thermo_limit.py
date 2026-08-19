#!/usr/bin/env python3
"""
Thermodynamic-limit verification: the free-fermion backbone of the
equidistant CTM spectrum (Palmer, "Planar Ising Correlations", Thm 1.2.2).

Palmer's eigenvalue equation for the one-particle transfer-matrix levels:

    2M omega - n pi = phi(omega),   phi = (phi_1 + phi_2)/2,
    phi_i(omega) = arg[ (e^{i omega} - alpha_i)/(1 - alpha_i e^{i omega}) ],
    alpha_1 = th K1 / th K2*,   alpha_2 = 1/(th K1 th K2*),
    sh 2K2* sh 2K2 = 1.

The levels of T_M are  e^{+- gamma_n},  gamma_n = gamma(e^{i omega_n}),
    gamma(omega) = arccosh( c1 c2* - s1 s2* cos omega ).

For M -> infinity the roots omega_n = (n pi + phi)/(2M) -> n pi/(2M), so
gamma_n ~ gamma'(1) * n pi/(2M)  ->  the levels become EQUIDISTANT with
spacing Delta = pi gamma'(1)/(2M)  (-> 0 as M -> infinity, dense spectrum).

This is the lattice statement behind Baxter's equidistant CTM spectrum
(alpha_r = (r-1) pi/2I, Baxter eq. 13.7.10) and the Araki-Woods
oscillator structure of the modular Hamiltonian in the thermodynamic
limit:  L = sum_r (r-1) Delta a^+_r a_r.
"""
import numpy as np


def alpha_pars(K1, K2):
    K2s = 0.5 * np.arcsinh(1.0 / np.sinh(2 * K2))     # sh 2K2* sh 2K2 = 1
    a1 = np.tanh(K1) / np.tanh(K2s)
    a2 = 1.0 / (np.tanh(K1) * np.tanh(K2s))
    return a1, a2


def phi_i(w, a):
    z = np.exp(1j * w)
    return np.angle((z - a) / (1 - a * z))


def gamma_fn(w, K1, K2):
    K2s = 0.5 * np.arcsinh(1.0 / np.sinh(2 * K2))
    c1, s1 = np.cosh(2 * K1), np.sinh(2 * K1)
    c2s, s2s = np.cosh(2 * K2s), np.sinh(2 * K2s)
    return np.arccosh(c1 * c2s - s1 * s2s * np.cos(w))


def solve_levels(M, K1, K2, nmax=None):
    a1, a2 = alpha_pars(K1, K2)
    nmax = nmax or 2 * M

    def F(w, n):
        return 2 * M * w - np.pi * n - 0.5 * (phi_i(w, a1) + phi_i(w, a2))

    ws, gs = [], []
    for n in range(1, nmax + 1):
        # root of F(w)=0 in (0, pi): F increasing (phi decreasing); bisect
        lo, hi = 1e-9, np.pi - 1e-9
        flo = F(lo, n)
        assert flo < 0, (n, flo)
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if F(mid, n) < 0:
                lo = mid
            else:
                hi = mid
        w = 0.5 * (lo + hi)
        ws.append(w)
        gs.append(gamma_fn(w, K1, K2))
    return np.array(ws), np.array(gs)


def main():
    print("=" * 82)
    print("Thermodynamic limit of the one-particle levels (Palmer Thm 1.2.2)")
    print("gamma_n ~ n * Delta,  Delta = pi gamma'(1)/(2M)  (equidistant limit)")
    print("=" * 82)
    for K in (0.5, 0.8):   # isotropic Ising, K = J/kT > Kc ~ 0.4407
        print(f"\n### K = {K} ###")
        print(f"{'M':>6} {'Delta(pred)':>12} {'gamma_1':>10} {'gamma_2/g_1':>10} "
              f"{'gamma_3/g_1':>10} {'gamma_4/g_1':>10} {'gamma_5/g_1':>10} "
              f"{'ratio->(2j-1)':>14}")
        for M in (10, 100, 1000, 10000):
            _, g = solve_levels(M, K, K, nmax=5)
            # predicted Delta from the derivative of gamma at omega=0
            eps = 1e-6
            gp = (gamma_fn(eps, K, K) - gamma_fn(0.0, K, K)) / eps
            Delta_pred = np.pi * gp / (2 * M)
            ratios = g[1:] / g[0] if g[0] > 0 else [np.nan] * 4
            print(f"{M:>6} {Delta_pred:>12.6f} {g[0]:>10.4f} "
                  + " ".join(f"{r:>10.3f}" for r in ratios)
                  + f"  {('1,3,5,7'):>14}")
    print("\nNote: ratios -> 1, 3, 5, 7 as M -> infinity (equidistant levels,")
    print("the free-fermion content of Baxter eq. 13.7.10: alpha_r=(r-1)pi/2I).")


if __name__ == "__main__":
    main()
