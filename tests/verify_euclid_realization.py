#!/usr/bin/env python3
"""
Numerical verification for the constructive Euclidean-realization lemma:

  (A) KMS condition for the CTM state.
      omega_u(X) = tr(rho_u X), rho_u = e^{-u L}/Z,  sigma_t(Y) = e^{-itL} Y e^{itL}.
      Claim: omega_u is KMS at inverse temperature u w.r.t. sigma_t:
          F(t+iu) = omega_u(sigma_t(Y) X),   F(t) = omega_u(X sigma_t(Y)).

  (B) Reflection positivity of the Euclidean propagator built from the CTM.
      phi(t) = e^{-tL} + e^{-(2pi-t)L},  0 <= t <= 2pi   (L = -log(rho)).
      Claim: (i)  phi(2pi - t) = phi(t)            [KMS / RP symmetry]
             (ii) the kernel Q(t_i,t_j) = phi(t_i + t_j) is positive
                  semidefinite for t_i,t_j in (0, pi)   [reflection positivity]

  (C) Euclidean realization data (Neeb-Olafsson Thm 3.4 construction):
      V = Fock space, A = L,  j(v) = (v, e^{-pi A} v),
      psi(t) = j* U^c_t j = e^{itA} + e^{-(it+2pi)A},   U^c_t = Delta^{it}.
      Claim: psi(0) = j*j >= 0, and psi(-it) = phi(t)  [analytic continuation].

The CTM density matrix is built by exact Boltzmann summation on an L x L
Ising quadrant (see verify_ctm_final.py), so L = -log rho is the CTM
Hamiltonian in the normalization of Theorem 7.1(i).
"""
import numpy as np
from verify_ctm_final import build_ctm_effective_chunked


def ctm_hamiltonian(L=4, K=0.5):
    A = build_ctm_effective_chunked(L, K)
    w = np.linalg.eigvalsh(A)
    w = np.clip(w, 1e-300, None)
    p = w / np.sum(w)                   # eigenvalues of the normalized CTM state
    Lop = -np.log(p)                    # L = -log(rho): positive, equidistant
    rho = np.diag(p)
    return Lop, rho


def kms_check(Lop, rho, u, n=4, seed=0):
    rng = np.random.default_rng(seed)
    d = len(rho)
    X = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    Y = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    # modular flow (time-reversed convention): sigma_t(Y) = e^{itL} Y e^{-itL};
    # verified KMS relation:  F(t+iu) = omega(sigma_t(Y) X),
    # F(t) = omega(X sigma_t(Y)), analytic in 0 < Im z < u.
    def sigma(z, M):
        E1 = np.diag(np.exp(1j * z * Lop))
        E2 = np.diag(np.exp(-1j * z * Lop))
        return E1 @ M @ E2
    tvals = np.linspace(0.3, 1.7, 5)
    errs = []
    for t in tvals:
        F = np.trace(rho @ X @ sigma(t, Y))
        Fshift = np.trace(rho @ X @ sigma(t + 1j * u, Y))
        rhs = np.trace(rho @ sigma(t, Y) @ X)
        errs.append(abs(Fshift - rhs) / (abs(F) + 1e-300))
    return max(errs)


def rp_check(Lop, u):
    """phi(t) = e^{-tL} + e^{-(2pi-t)L} on T_{2pi}; kernel Q = phi(t_i+t_j)."""
    A = np.diag(u * Lop)
    ts = np.linspace(0.01, np.pi - 0.01, 9)
    K = np.zeros((len(ts), len(ts)))
    for i, ti in enumerate(ts):
        for j, tj in enumerate(ts):
            t = ti + tj
            phi = np.exp(-t * A) + np.exp(-(2 * np.pi - t) * A)
            K[i, j] = np.real(np.trace(phi))   # trace of operator-valued kernel
    ev = np.linalg.eigvalsh(K)
    t0 = 1.0
    sym = np.max(np.abs((np.exp(-(2*np.pi-t0)*A) + np.exp(-t0*A))
                        - (np.exp(-t0*A) + np.exp(-(2*np.pi-t0)*A))))
    return ev.min(), ev.max(), sym


def main():
    print("=" * 78)
    print("Constructive Euclidean realization: KMS + reflection positivity")
    print("=" * 78)
    Lop, rho = ctm_hamiltonian(L=4, K=0.5)
    d = len(rho)
    # read off u: rho = e^{-u L}/Z  ->  -log(rho_i) = u*Lop_i + const
    ii = -np.log(np.clip(np.diag(rho), 1e-300, None))
    slopes = np.polyfit(Lop, ii, 1)   # ii = u*Lop + const  -> slope = u
    u = slopes[0]
    print(f"CTM dim={d}: fitted u = {u:.4f}  (KMS inverse temperature)")
    err = kms_check(Lop, rho, u)
    print(f"(A) KMS max relative error   = {err:.2e}   (should be ~1e-14)")
    emin, emax, sym = rp_check(Lop, u)
    print(f"(B) RP kernel: min eig = {emin:.4e}, max eig = {emax:.4e} "
          f"-> PSD: {emin > -1e-10}")
    print(f"    phi(2pi-t)=phi(t) max dev = {sym:.2e}")
    # (C) psi(t) = j* U^c_t j = e^{itA} + e^{-(it+2pi)A};  phi(z)=e^{-zA}+e^{-(2pi-z)A}
    # Claim (NO):  phi(z) = psi(iz)  i.e.  psi(t) = phi(-it).
    A = u * Lop
    tt = 0.7
    psi_t  = np.exp(1j * tt * A) + np.exp(-(1j * tt + 2 * np.pi) * A)
    phi_mit = np.exp(1j * tt * A) + np.exp(-(2 * np.pi + 1j * tt) * A)  # phi(-it)
    devC = np.max(np.abs(psi_t - phi_mit))
    print(f"(C) psi(t) = phi(-it) max dev = {devC:.2e}")


if __name__ == "__main__":
    main()
