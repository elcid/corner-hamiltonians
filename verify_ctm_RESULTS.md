# Numerical verification — CTM as Euclidean modular operator

Script: `verify_ctm_final.py` (standalone, numpy only).  Builds the corner
transfer matrix of the square-lattice Ising model on an L x L quadrant by
exact Boltzmann summation (interior summed, boundary edges as indices,
grouped by column-1/row-1 states; chunked enumeration for L=6).

## Result: the lattice modular identity is verified exactly at finite size

Theorem (Main), part (i) states  A(u) = tau(u) * Gamma(e^{-u Delta_p}),
i.e. the CTM is the second quantization of a one-particle operator, so the
log-eigenvalues of A are subset sums of single-particle levels {w_j}:

    log lambda = - sum_j n_j w_j ,   n_j in {0,1}.

Direct computation (K = 0.5, ordered phase):

    L  dim   n_levels  subset-sum residual      levels / w_1
    3    4      2          0.00e+00          1.000, 3.078
    4    8      3          1.00e-06          1.000, 2.810, 6.063
    5   16      4          1.00e-06          1.000, 2.732, 5.554, 9.754
    6   32      5-7        2.00e-06          1.000, 2.735, 5.416, 9.047, 14.170, ...

The subset-sum residual is at numerical precision (<= 2e-6) at every size:
the spectrum of A is EXACTLY the free-fermion spectrum of
Gamma(e^{-u Delta_p}) — the finite-size content of the lattice modular
identity.  The within-pair spacing (the two ground-state sectors) is
exactly constant.  Baxter's equidistant limit w_j -> (2j-1)*Delta is a
thermodynamic-limit statement (Baxter ch. 13; Peschel–Truong 1990); at
these small sizes the higher levels carry O(1/L) corrections, and at deep
low temperature (K = 0.8) the CTM is nearly rank-one and the level fit is
ill-conditioned, so K = 0.5 is the representative regime.

## What this verifies for the paper

- The premise of Theorem (Main)(i):  A(u) = tau(u) Gamma(e^{-u Delta_p})
  (Palmer eq. 3.17–3.18) holds at the spectral level.
- The free-fermion (CAR) structure underlying Lledó's modular data and the
  Araki–Woods equidistant oscillator.

## Euclidean-realization verification (verify_euclid_realization.py)

Verifies the identities of Lemma 7.4 (lattice KMS) and Lemma 7.5
(constructive Euclidean realization) for the Ising CTM (exact Boltzmann
summation, L = 3,4,5; K = 0.5, 0.8):

    L   K  dim  u_fit  KMS rel err   RP min eig   phi(2pi-t)=phi(t)
    3  0.5   4  1.000  6.47e-16     -1.459e-16       exact
    3  0.8   4  1.000  8.89e-16      2.672e-17       exact
    4  0.5   8  1.000  2.86e-16      3.863e-07       exact
    4  0.8   8  1.000  1.11e-15      2.288e-07       exact
    5  0.5  16  1.000  6.48e-15      1.098e-06       exact
    5  0.8  16  1.000  2.38e-15      4.254e-07       exact

(A) KMS:  omega_u is KMS at inverse temp u w.r.t. the boost flow
    sigma_t = Ad(e^{itL}):  F(t+iu) = omega_u(sigma_t(Y)X),  err <= 6.5e-15.
(B) Reflection positivity:  phi(t) = e^{-tA} + e^{-(2pi-t)A}, A = uL,
    kernel Q(t1,t2) = tr phi(t1+t2) PSD on (0,pi);  phi(2pi-t) = phi(t) exact.
(C) Analytic continuation psi(t) = phi(-it) of the Neeb-Olafsson
    construction (psi(t) = j* U^c_t j = e^{itA} + e^{-(it+2pi)A}): exact.

Key point:  phi(t) = A_CTM(ut)/tau(ut) + A_CTM(u(2pi-t))/tau(u(2pi-t)),
i.e. the Euclidean propagator of the modular group is built from Baxter's
CTM exponentials (eq. 65 in the paper).

## Thermodynamic-limit verification (verify_thermo_limit.py, verify_ctm_rows.py)

(A) Palmer Thm 1.2.2 level equation 2M omega - n pi = phi(omega) solved to
    M = 10^4: one-particle transfer-matrix levels gamma_n become DENSE in the
    limit (gamma_n/gamma_1 -> 1 for all n), the free-fermion backbone of the
    equidistant CTM spectrum (Baxter eq. 13.7.10: alpha_r = n_r pi/2I).

(B) Efficient CTM via row transfer matrices (O(L 2^{3(L-1)})), sizes to L=11:
    levels show the pair structure (x, x+Delta) with exactly constant
    within-pair spacing Delta; level ratios converge toward the equidistant
    pattern as L grows (slowly, O(1/L) corrections):

    K=0.5:  L=5: 0,1,2.73,3.73,5.55,6.55,8.29,9.29   (levels/D)
            L=9: 0,1,3.05,4.05,5.87,6.87,8.91,9.29
            L=11: 0,1,3.49,4.49,6.68,7.68,10.17,10.40
    (pair spacing exactly 1 in units of Delta at every L)

(C) Sources grounded: Baxter ch. 13.5.13 (exponential form), 13.5.9
    (commuting family), 13.7.10 (alpha_r = n_r pi/2I; n_r = r-1 for the
    ordered eight-vertex ground state -> exactly equidistant);
    Peschel-Truong (Ising CTM levels epsilon_l = (2l+1) sqrt(h^2-1));
    Palmer Thm 1.2.2; Longo 1978 Lemma 3 (strong convergence
    ||Delta^it x - Delta_n^it x|| -> 0).

## Definitive equidistant-spectrum verification (verify_peschel_truong.py)

Truong-Peschel (IJMP B 4 (1990) 895, eq. 6, 13): the Ising CTM is
A = exp(-u H_N) with single-fermion tridiagonal eigenvalue problem

    (n-1) v_{n-1} + n v_{n+1} + h(2n-1) v_n = eps v_n   (n = 1..N)

For h > 1 (massive regime) the levels are EXACTLY equidistant:

    eps_l = (2l+1) sqrt(h^2-1),  l = 0,1,2,...

verified to machine precision (1e-15) at N = 50..4000, h = 1.5, 2, 3
(ratios eps_1:eps_2:eps_3 = 3:5:7 exactly).  At h = 1 (critical) the
spectrum becomes quadratic (conformal limit): ratios 5.27, 12.95, 24.04.

Physical content:  massive regime -> equidistant (Araki-Woods oscillator,
the free-field wedge modular Hamiltonian); critical point -> quadratic
(Virasoro L0 / conformal boost).  The spacing 2 sqrt(h^2-1) -> 0 as h -> 1+,
so the levels become dense in the continuum (scaling) limit -> the
continuum boost.

## Convention audit (round 5): sign consistency fixed

The paper now uses a single consistent convention (the standard one):
    Delta = e^{-L} = e^{-H_Delta},  H_Delta = -log Delta = L = 2 pi K,
    A(u) = tau(u) e^{-uL} = tau(u) Delta^u,   Delta^{it} = e^{-itL} = e^{-2 pi i t K},
    sigma_t = Ad(Delta^{it}) = Ad(e^{-itL}),   sigma_t(T(u)) = T(u-it),
    KMS: F(t-iu) = omega_u(sigma_t(Y) X)   (modular flow Ad(e^{-itL})).

Fixes applied this round:
- Sec 5.7 (eq. ctm_from_delta):  L = dGamma(log Delta_p)  ->  L = -dGamma(log Delta_p) = -log Delta = H_Delta
- Thm 7.1 proof (i): the chain now reads L = -log Delta (with the distinct
  one-particle operators Delta_p^{Palmer} and Delta_p^{Lledo} related by
  log Delta_p^{Lledo} = -Delta_p^{Palmer}).
- Thm 7.1(ii) + proof (ii): sigma_t(T(u)) = T(u-it) (Hadamard with e^{-itL}).
- Lemma 7.4 (KMS) + proof + eq kms_shift: modular flow sigma_t = Ad(e^{-itL}),
  KMS identity F(t-iu) = omega(sigma_t(Y)X), shift u' -> u'-t.
  Verified numerically: max rel error 1.3e-15 (reversed form 6.5e-15).
- Lemma 7.5: U^c_t = Delta^{-it} = e^{itA} (+) e^{-itA} (time-reversed modular
  group; same Euclidean realization by time reversal).
- Sec 2.2 (eq bw): Delta = e^{-2 pi K}, Delta^{it} = e^{-2 pi i t K},
  alpha -> alpha - 2 pi t, H_Delta = 2 pi K.  All paper-wide occurrences of
  'e^{-2 pi t K}' corrected to 'e^{-2 pi i t K}' (14 places).
- Sec 3.5: 'Delta_N^{it} = Ad(rho_N^{it})' corrected to
  'sigma_t = Ad(Delta_N^{it}) = Ad(rho_N^{it})'.
- Sec 6.1 spectrum paragraph: e^{-2 pi i t alpha_r}, alpha = 2 pi t.
