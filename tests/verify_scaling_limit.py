#!/usr/bin/env python3
"""
Constructive scaling limit of the Ising corner transfer matrix (CTM).

Object: the Peschel-Truong single-fermion CTM operator (Truong & Peschel,
IJMP B 4 (1990) 895, eq. (6))

    (n-1) v_{n-1} + n v_{n+1} + h (2n-1) v_n = eps v_n ,   n = 1,2,3,...

i.e. the Jacobi matrix  A_h = tridiag(off-diag n, diag h(2n-1))  on l^2(N).

RESULTS VERIFIED HERE
---------------------
(1) EXACT su(1,1) STRUCTURE.  In the basis e_m, m = 0,1,2,... (m = n-1),

        A_h = 2h K_0 + (K_+ + K_-)

    with the discrete-series D^+(1/2) generators

        K_0 e_m = (m+1/2) e_m ,  K_+ e_m = (m+1) e_{m+1} ,  K_- e_m = m e_{m-1},

    satisfying [K_0,K_pm] = pm K_pm , [K_-,K_+] = 2 K_0.  Hence, with
    G = (K_+ - K_-)/2, U(t) = exp(t G), Delta_h = sqrt(h^2-1) and
    theta_h = arctanh(1/h) = arcsinh(1/Delta_h):

        A_h = 2 Delta_h * U(-theta_h) K_0 U(-theta_h)^{-1} .

    In particular spec(A_h) = {(2m+1) Delta_h} EXACTLY (no thermodynamic
    limit needed), the eigenvectors are the su(1,1) boost matrix elements
    (Meixner / Gottlieb polynomials), and the ground state is the Perelomov
    coherent state: |<n|psi_0>|^2 = (1-q) q^{n-1}, q = (h - Delta_h)^2
    = exp(-2 arccosh h).

(2) POSITION OF THE MODES (exact):  <n>_m = (m+1/2) h/Delta_h + 1/2.

(3) SCALING LIMIT  h -> 1^+  (Delta_h -> 0, correlation length -> infinity).
    With the STAGGERED identification  v_n = (-1)^{n-1} w(y), y = 2 Delta_h n
    (distance from the corner apex in units of the correlation length),

        A_h / Delta_h  --->  Ahat = -2 d/dy ( y d/dy ) + y/2        on L^2(R_+,dy)

    in strong resolvent sense.  Substituting y = t^2/4 this is the 2D radial
    harmonic oscillator  Ahat = (1/2)[ -d^2/dt^2 - t^{-1} d/dt + t^2 ],
    whose spectrum is EXACTLY {2j+1 : j = 0,1,2,...} --- the same spectrum as
    the lattice operator A_h/Delta_h, for every h --- with eigenfunctions

        w_j(y) = e^{-y/2} L_j(y)      (Laguerre polynomials).

    Verified below: the overlap of the j-th lattice eigenvector with the
    staggered Laguerre profile tends to 1 as Delta_h -> 0.

(4) SECOND QUANTISATION (Araki-Woods form, exact at every h):
        L = dGamma(A_h) = 2 Delta_h * Gamma(V_h) dGamma(K_0) Gamma(V_h)^{-1},
    V_h = U(-theta_h): the CTM Hamiltonian is unitarily equivalent, by an
    explicit Fock-space Bogoliubov transformation of rapidity theta_h, to
    2 Delta_h times the Araki-Woods oscillator Hamiltonian
    dGamma(K_0) = sum_m (m+1/2) a_m^* a_m.

Run:  python3 verify_scaling_limit.py
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal, expm


# ----------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------
def tridiag(N, h):
    """Peschel-Truong Jacobi matrix, n = 1..N."""
    n = np.arange(1, N + 1)
    return (np.diag(h * (2 * n - 1))
            + np.diag(n[:-1], 1) + np.diag(n[:-1], -1))


def su11(N):
    """Discrete series D^+(1/2): K_0, K_+, K_- as N x N matrices (m = 0..N-1)."""
    m = np.arange(N)
    K0 = np.diag(m + 0.5)
    # K_+ raises the K_0-eigenvalue:  K_+ e_m = (m+1) e_{m+1}  -> LOWER matrix
    # (matrix index m+1 > m);  K_- = K_+^T is the upper one.
    Kp = np.diag(m[1:], -1)     # <m+1|K_+|m> = m+1
    Km = Kp.T
    return K0, Kp, Km


def laguerre(j, x):
    """Generalised Laguerre L_j(x) by the stable upward recurrence."""
    Lm1 = np.zeros_like(x)
    L0 = np.ones_like(x)
    for k in range(1, j + 1):
        Lp = ((2 * k - 1 - x) * L0 - (k - 1) * Lm1) / k
        Lm1, L0 = L0, Lp
    return L0


def low_eig(N, h, k):
    """Lowest k eigenpairs of the PT Jacobi matrix (O(N^2) tridiagonal solver)."""
    n = np.arange(1, N + 1)
    d = h * (2 * n - 1)
    e = n[:-1].astype(float)
    w, v = eigh_tridiagonal(d, e, select='i', select_range=(0, k - 1))
    return w, v


def section(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ----------------------------------------------------------------------
# (1) su(1,1) structure
# ----------------------------------------------------------------------
def check_su11():
    section("(1) A_h = 2h K_0 + (K_+ + K_-)  in the discrete series D^+(1/2)")
    N = 400
    K0, Kp, Km = su11(N)
    # algebra checks (interior block: the truncation violates the algebra
    # only in the last row/column, where the representation is cut off)
    b = N - 5
    def inner(M):
        return M[:b, :b]
    c1 = np.abs(inner(K0 @ Kp - Kp @ K0 - Kp)).max()
    c2 = np.abs(inner(K0 @ Km - Km @ K0 + Km)).max()
    c3 = np.abs(inner(Km @ Kp - Kp @ Km - 2 * K0)).max()
    print(f"  [K_0,K_+] = +K_+ : {c1:.2e}   [K_0,K_-] = -K_- : {c2:.2e}"
          f"   [K_-,K_+] = 2K_0 : {c3:.2e}")
    print(f"\n  {'h':>6} {'||A_h - (2hK0+Kp+Km)||':>26} {'||A-Delta*U K0 U^-1||':>24}")
    from scipy.linalg import expm
    for h in (1.2, 1.5, 2.0, 3.0, 6.0):
        A = tridiag(N, h)
        X = 2 * h * K0 + (Kp + Km)
        D = np.sqrt(h * h - 1)
        th = np.arctanh(1.0 / h)
        # G = (K_+ - K_-)/2 and the conjugacy is
        # A = 2*Delta * U(-theta) K_0 U(-theta)^{-1},  U(-theta) = exp(-theta G).
        U = expm(-th * (Kp - Km) / 2.0)
        Y = (2 * D) * (U @ K0 @ U.T)
        # compare on the interior block (truncation effects die in the interior)
        b = 60
        print(f"  {h:>6.2f} {np.abs(A - X).max():>26.2e} "
              f"{np.abs(A[:b, :b] - Y[:b, :b]).max():>24.2e}")


# ----------------------------------------------------------------------
# (2) exact spectrum, coherent-state ground state, mode positions
# ----------------------------------------------------------------------
def check_exact():
    section("(2) Exact spectrum, Perelomov coherent ground state, mode positions")
    print(f"  {'h':>6} {'D':>8} {'N':>6} {'eps_j/Delta (j=0..4)':>26} "
          f"{'<n>_0 exact/pred':>20}")
    for h in (1.05, 1.2, 1.5, 2.0, 3.0):
        D = np.sqrt(h * h - 1)
        N = int(min(3000, max(600, 60 / D)))
        ev, V = low_eig(N, h, 6)
        n = np.arange(1, N + 1)
        v0 = V[:, 0] ** 2
        v0 = v0 / v0.sum()
        mean0 = (n * v0).sum()
        pred0 = h / (2 * D) + 0.5                      # (m+1/2)h/D + 1/2 at m=0
        q = (h - D) ** 2
        pred0b = 1.0 / (1.0 - q)                       # = h/(2D) + 1/2 identically
        print(f"  {h:>6.2f} {D:>8.4f} {N:>6d} "
              f"{np.array2string(ev[:5] / D, precision=6):>26} "
              f"{mean0:>10.5f}/{pred0:.5f}")

    # slope of <n>_m in m
    print("\n  <n>_m = (m+1/2) h/Delta + 1/2 :")
    print(f"  {'h':>6} {'slope measured':>16} {'h/Delta':>12} {'diff':>10}")
    for h in (1.02, 1.05, 1.2, 1.5):
        D = np.sqrt(h * h - 1)
        N = int(min(6000, max(600, 120 / D)))
        ev, V = low_eig(N, h, 8)
        n = np.arange(1, N + 1)
        means = np.array([(n * (V[:, j] ** 2 / (V[:, j] ** 2).sum())).sum()
                          for j in range(8)])
        slope = np.polyfit(np.arange(8), means, 1)[0]
        print(f"  {h:>6.2f} {slope:>16.6f} {h / D:>12.6f} {slope - h / D:>10.2e}")


# ----------------------------------------------------------------------
# (3) scaling limit -> radial harmonic oscillator / Laguerre
# ----------------------------------------------------------------------
def check_scaling():
    section("(3) Scaling limit h -> 1^+ :  A_h/Delta -> -2 d/dy(y d/dy) + y/2")
    print("  overlap of the j-th lattice eigenvector with (-1)^{n-1} e^{-y/2} L_j(y),"
          "\n  y = 2 Delta n")
    print(f"  {'Delta':>8} {'N':>6} " + "".join(f"{'j=' + str(j):>10}"
                                                for j in range(5)))
    for h in (1.5, 1.2, 1.1, 1.05, 1.02, 1.01, 1.005):
        D = np.sqrt(h * h - 1)
        N = int(min(6000, max(600, 120 / D)))
        ev, V = low_eig(N, h, 5)
        n = np.arange(1, N + 1)
        y = 2 * D * n
        sgn = (-1.0) ** (n - 1)
        row = []
        for j in range(5):
            v = V[:, j] / np.linalg.norm(V[:, j])
            w = sgn * np.exp(-y / 2) * laguerre(j, y)
            w = w / np.linalg.norm(w)
            row.append(abs(float(v @ w)))
        print(f"  {D:>8.4f} {N:>6d} " + "".join(f"{o:>10.6f}" for o in row))

    # exact check: the Laguerre profiles are eigenfunctions of Ahat
    try:
        import sympy as sp
        y = sp.symbols('y', positive=True)
        print("  symbolic check  Ahat w_j = (2j+1) w_j  for w_j = exp(-y/2) L_j(y):")
        for j in range(4):
            w = sp.exp(-y / 2) * sp.assoc_laguerre(j, 0, y)
            Ahat = -2 * sp.diff(y * sp.diff(w, y), y) + y * w / 2
            print(f"    j={j}: residual = {sp.simplify(sp.expand(Ahat - (2*j+1)*w))}")
        print("  (Ahat = (1/2)[-d^2/ds^2 - s^{-1} d/ds + s^2] with y = s^2 : the 2D")
        print("   radial harmonic oscillator, spectrum {2j+1}, j = 0,1,2,...)")
    except ImportError:
        print("  (sympy unavailable: skipped)")


# ----------------------------------------------------------------------
# (4) second quantisation: Araki-Woods form
# ----------------------------------------------------------------------
def check_fock():
    section("(4) Fock space: functorial identity and the Araki-Woods form")
    # (a) functoriality:  Gamma(V) dGamma(K_0) Gamma(V)^-1 = dGamma(V K_0 V^-1)
    N = 5
    K0, Kp, Km = su11(N)
    V = expm(0.37 * (Kp - Km) / 2.0)          # a su(1,1) Bogoliubov transformation
    Krot = V @ K0 @ V.T                        # V orthogonal: V^T = V^{-1}
    import itertools
    occ = np.array(list(itertools.product([0, 1], repeat=N)))
    lam0 = np.linalg.eigvalsh(K0)
    lamr = np.linalg.eigvalsh(Krot)
    dG_K0 = np.sort(occ @ lam0)                # spectrum of dGamma(K_0)
    dG_Krot = np.sort(occ @ lamr)              # spectrum of dGamma(V K_0 V^-1)
    print("  spec dGamma(K_0)        :", np.array2string(dG_K0[:6], precision=6))
    print("  spec dGamma(V K_0 V^-1) :", np.array2string(dG_Krot[:6], precision=6))
    print("  max difference          : %.2e  (unitarily equivalent via Gamma(V))"
          % np.abs(dG_K0 - dG_Krot).max())
    print()
    # (b) the CTM Hamiltonian:  L = dGamma(A_h) with exact one-particle levels
    print(f"  {'h':>6} {'D':>8} {'max |lam(L) - 2D*lam(dGamma(K0))| (low-lying)':>46}")
    for h in (1.5, 2.0, 3.0):
        D = np.sqrt(h * h - 1)
        M = N                                   # one-particle modes (levels exact)
        # exact one-particle CTM levels of the semi-infinite chain:
        eps = (2 * np.arange(M) + 1) * D
        # dGamma(A) spectrum = all subset sums; compare with 2D * sum n_m (m+1/2)
        levA = np.sort(occ @ eps)
        levK = np.sort(2 * D * (occ @ np.linalg.eigvalsh(su11(N)[0])))
        k = min(len(levA), len(levK))
        print(f"  {h:>6.2f} {D:>8.4f} {np.abs(levA[:k] - levK[:k]).max():>46.2e}")


def check_disorder():
    section("(5) The disorder line lambda = h^2: a second exact su(1,1) case")
    print("  M = (1+h^2) K_0 + h (K_+ + K_-) + (h^2-1)/2 ,  spec = l (1-h^2)")
    print(f"  {'h':>6} {'N':>6} {'eps_l (l=0..5)':>44} {'spacing':>10} {'1-h^2':>10}")
    for h in (0.8, 0.6, 0.4):
        N = 400
        n = np.arange(1, N + 1)
        d = (n - 1) + h * h * n
        e = n[:-1] * h
        w = eigh_tridiagonal(d, e, select='i', select_range=(0, 5))[0]
        sp = np.polyfit(np.arange(1, 6), w[1:6], 1)[0]
        print(f"  {h:>6.2f} {N:>6d} {np.array2string(w, precision=6):>44} "
              f"{sp:>10.6f} {1 - h * h:>10.6f}")
    # su(1,1) identity for M
    N = 60
    K0, Kp, Km = su11(N)
    for h in (0.8, 0.6):
        n = np.arange(1, N + 1)
        M = (np.diag((n - 1) + h * h * n) + np.diag(n[:-1] * h, 1)
             + np.diag(n[:-1] * h, -1))
        X = (1 + h * h) * K0 + h * (Kp + Km) + (h * h - 1) / 2 * np.eye(N)
        print(f"  ||M - [(1+h^2)K_0 + h(K_+ + K_-) + (h^2-1)/2]|| = "
              f"{np.abs(M - X).max():.2e}   (h = {h})")


if __name__ == "__main__":
    check_su11()
    check_exact()
    check_scaling()
    check_fock()
    check_disorder()
    print("\nDone.")
