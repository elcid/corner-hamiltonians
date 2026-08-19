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
