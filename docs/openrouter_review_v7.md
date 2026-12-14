# OpenRouter batch referee pass

model: openai/gpt-6.3-astra
effort: high
paper: CTM_Modular_Paper.tex

## Review

# Referee report — current revision

**Recommendation: minor revision. No remaining major mathematical blocker identified.**

I have reviewed the supplied revision as a standalone manuscript, without relying on the conclusions of earlier referee passes. The central operator-theoretic arguments now withstand scrutiny. In particular, the distinction between the positive boundary Hamiltonian and the signed modular generator is maintained, the unbounded-operator conjugacy is justified on an appropriate invariant domain, and the two scaling limits are mathematically distinct and supported by appropriate convergence arguments.

I find **16 numbered mathematical claims: 15 PROVED and 1 WEAK as stated, with the latter admitting an immediate type-(A) repair.** Several additional minor issues occur in unnumbered assertions, proof details, and conventions.

The most important remaining corrections concern:

1. The distinction between eigenvalues of finite sections and eigenvalues of their zero extensions.
2. The precise meaning of a common representation in the quasifree scaling limit.
3. The sign of the boost KMS convention.
4. The operator-domain justification of the half-line disorder-line factorization.
5. The precise finite-dimensional fermionic identification required by the physical covariance criterion.

None requires changing the principal spectral formulas, scaling limits, or modular constructions.

This is a mathematical and source-level review. I have not independently compiled the LaTeX or verified every bibliographic record against external databases. Consequently, bibliographic accuracy and historical priority are not certified by the mathematical verdict below.

---

# 1. Complete numbered-claim audit

The numbering below follows the shared theorem counter in the supplied source, including the intervening definitions and remarks.

| No. | Label | Claim | Status |
|---|---|---|---|
| 4.1 | `thm:car_corner` | Thermal CAR localization | **PROVED** |
| 6.1 | `thm:main` | Boundary semigroup and standard modular data | **PROVED** |
| 6.4 | `lem:kms` | KMS condition for a finite boundary Gibbs state | **PROVED** |
| 7.1 | `lem:su11_dom` | Domains and core | **PROVED** |
| 7.2 | `lem:su11_rep` | Lowest-weight representation and Jacobi expression | **PROVED** |
| 7.3 | `thm:su11` | Exact diagonalisation | **PROVED** |
| 7.4 | `cor:pt13` | Isotropic spectrum and Meixner eigenfunctions | **PROVED** |
| 7.6 | `cor:disorder` | Disorder-line spectrum and zero mode | **PROVED** |
| 7.8 | `cor:aw_exact` | Exact fermionic diagonalisation | **PROVED** |
| 8.1 | `thm:scaling` | Apex scaling and Laguerre limit | **PROVED** |
| 8.3 | `cor:rindler` | Exact energy–mean-position relation | **PROVED** |
| 8.4 | `cor:densify` | One-particle counting measures | **PROVED** |
| 8.5 | `thm:constructive` | Physical-coordinate quasifree scaling limit | **PROVED** |
| 8.7 | `prop:kernels` | Functional calculus and heat kernels | **PROVED** |
| 9.2 | `thm:ctm_exists` | Boundary semigroup and fermionic Gibbs state | **PROVED** |
| 9.3 | `thm:agreement` | Physical boundary criterion and XX Hamiltonian limit | **WEAK** — finite-section wording; repairable |

Here **PROVED** means the claim follows from the supplied argument and standard results legitimately invoked there. It does not mean that every sentence is optimally formulated.

No numbered claim remains **ASSUMED** or has an unresolved **GAP**. The model-dependent hypotheses explicitly placed in the statements are legitimate conditional hypotheses, not concealed conclusions.

---

# 2. Sections 1–3: Introduction, modular theory and CTM background

## 2.1. Introduction and abstract

The principal claims accurately reflect the subsequent results. In particular, the following sentence is now appropriately restrictive:

```latex
Identification with a planar Ising
Boltzmann corner or with the vacuum modular data of a relativistic
Rindler wedge is neither assumed nor concluded.
```

**Status: correct.**

The manuscript no longer attempts to deduce a physical corner identification merely from spectral similarities or from the existence of a positive Hamiltonian semigroup.

There is, however, a minor representational imprecision.

### Issue A1 — “Common doubled Fock representation”

**Location:** Abstract and Introduction; compare `thm:constructive`.

```latex
in a common
doubled Fock representation.
```

and

```latex
in a common representation.
```

The scaling theorem realizes all the quasifree representations on the same Hilbert space, with the same vacuum and modular conjugation. It does **not** assert that all states are represented by one fixed CAR representation map.

Indeed, the represented creation operators depend on \(a\):

\[
b_a^*(f)=
a^*((1-C_a)^{1/2}f\oplus0)
+a(0\oplus\overline{C_a^{1/2}f}).
\]

This distinction matters because a common Hilbert-space realization does not establish quasi-equivalence of all the representations.

The zero-extension sector also carries an infinite-dimensional tracial covariance \(\frac12\mathbf1\), so one should not unintentionally imply equivalence with the original fixed-\(h\) type-I Gibbs representation.

**Classification:** Minor claim-wording correction. Theorem 8.5 itself need not change.

### Type-(A) repair

Replace the abstract phrase by

```latex
on a common doubled Fock space, with the CAR
representation determined separately by each covariance.
```

Replace the corresponding Introduction sentence by

```latex
In the latter scaling we prove convergence of the
associated quasifree modular implementing unitaries
on a common doubled Fock space.
```

A useful additional strengthening of the proof is given in Section 7.4 of this report.

---

## 2.2. Section 2: Modular theory

The Tomita operator, polar decomposition, modular automorphisms and lower-strip KMS convention are internally correct.

In particular,

```latex
F_{AB}(t-i) \;=\;
\langle\Omega,\sigma_t(B)A\Omega\rangle .
```

is consistent with

\[
\sigma_t(A)=\Delta^{it}A\Delta^{-it}.
\]

No sign correction is needed here.

### Issue A2 — Boost KMS direction

**Location:** Immediately after `eq:bw_ham`.

```latex
The vacuum restricted to the wedge algebra
satisfies the boost KMS condition at inverse temperature
$2\pi$.
```

The manuscript chooses

\[
U(\Lambda(s))=e^{is\mathbf K},
\qquad
\Delta^{it}=e^{-2\pi it\mathbf K}.
\]

Thus the increasing-rapidity flow and the lower-strip modular flow have opposite orientations.

Writing

\[
\alpha_s=\operatorname{Ad}(e^{is\mathbf K}),
\]

one has

\[
\sigma_t=\alpha_{-2\pi t}.
\]

Consequently, the increasing-rapidity boost flow satisfies the positive-temperature KMS condition in the **upper-strip** convention. The lower-strip convention used elsewhere in the paper applies to the reversed boost flow.

The existing sentence is standard in the physics literature, but it is insufficiently precise given the explicit convention adopted in Section 2.1.

**Classification:** Minor convention correction. No formula or theorem changes.

### Type-(A) repair

Replace the quoted sentence by

```latex
For the increasing-rapidity boost flow
$\alpha_s=\Ad(e^{is\bK})$ one has
$\sigma_t=\alpha_{-2\pi t}$.
Thus the restricted vacuum satisfies the KMS condition
at inverse temperature $2\pi$ for $\alpha_s$ in the
upper-strip convention, or equivalently for
$\alpha_{-s}$ in the lower-strip convention used here.
```

This eliminates the only substantive sign ambiguity I find in the manuscript.

---

## 2.3. Section 3: Baxter's CTM

### Finite contractions

The distinction between entrywise nonnegativity and Hilbert-space positivity is correct and important.

The reflection-symmetric contraction \(XX^*\) is a valid sufficient condition for positivity, with nonzero trace required for normalization.

### Exponential form

The manuscript correctly presents

```latex
A(u) \;=\; \tau(u)\,\exp(-u\,\bL)
```

as a specialized form rather than a theorem for arbitrary corner matrices.

The qualification concerning arithmetic lattices, missing levels and multiplicities is mathematically sound.

### Infinite-volume constructions

The text correctly distinguishes:

- a conditional polarized transfer-family factorization;
- the independently defined family \(\Gamma(e^{-uA_h})\);
- model-dependent vertex-operator trace identities.

No illegitimate implication between these constructions remains.

### Lattice boost commutator

The warning following `eq:grb` is correct:

```latex
In particular,
(\ref{eq:grb}) is not assumed for the normalized boundary
semigroup (\ref{eq:ctm_from_cliff}), whose elements commute
with their generator.
```

Indeed, for \(B(u)=e^{-uH}\),

\[
[H,B(u)]=0,\qquad B'(u)=-HB(u),
\]

and identifying these expressions would generally be impossible.

### Factor type

The discussion in `sec:trace_type` correctly avoids drawing a factor-type conclusion from a one-particle counting measure or the spectrum of one modular operator.

**Section 3 verdict: no mathematical repair required.**

---

# 3. Section 4: Ising structure and thermal CAR modular theory

## 3.1. Polarization and transfer-matrix preliminaries

The Clifford normalization is consistent:

\[
F_Q(v)F_Q(w)+F_Q(w)F_Q(v)=(v,w)\mathbf1.
\]

The finite-dimensional spectral polarization argument is correct. For a positive, self-adjoint, bilinear-form-preserving transformation,

\[
\mathfrak c T_M\mathfrak c=T_M^{-1},
\]

so the conjugation exchanges the contracting and expanding spectral subspaces.

The elliptic-curve calculation is also correct. From `eq:sch` one obtains

\[
s_2z(\lambda+\lambda^{-1})
=2c_1c_2z-s_1(z^2+1),
\]

and hence the quartic equation in `eq:uni_ising`.

The four-distinct-roots hypothesis is sufficient for the genus-one conclusion. No problematic identification with modular time is made.

### Issue A3 — Normalized transfer implementer

**Location:** Section 4.2, following the spectral polarization construction.

```latex
When the induced action on creation operators is by the
contracting sector, the corresponding positive transfer
implementer, normalized to fix the Fock vacuum, is the
second quantisation of that contraction.
```

**Status:** Correct, but the uniqueness argument is implicit.

The conclusion follows immediately by applying the implementer to products of creation operators on the vacuum.

**Classification:** Minor proof supplementation only.

### Type-(A) repair

Insert immediately after the quoted sentence:

```latex
Indeed, writing $T_+=T_M|_{W_M^+}$ and denoting the
normalized implementer by $\mathcal T$, the relations
$\mathcal T a^*(f)\mathcal T^{-1}=a^*(T_+f)$ and
$\mathcal T|0\rangle=|0\rangle$ give
\[
 \mathcal T(f_1\wedge\cdots\wedge f_k)
 =T_+f_1\wedge\cdots\wedge T_+f_k.
\]
These vectors span the finite-dimensional Fock space,
so $\mathcal T=\Gamma(T_+)$.
```

This makes explicit which implementer convention is being used.

---

## 3.2. Theorem 4.1 — `thm:car_corner`

**Status: PROVED.**

This is one of the more technically delicate claims. I checked the construction, the one-particle graph, the Fock-space Tomita core, the conjugation phase and the identification of the Gibbs covariance separately.

### (a) Isometry and localization

The source defines

```latex
Vx=R^{1/2}x\oplus\overline{R^{1/2}jx},
\qquad q=Vp,\qquad Q=VV^*.
```

Since \(jRj=1-R\),

\[
\|Vx\|^2
=\langle x,Rx\rangle+\langle x,(1-R)x\rangle
=\|x\|^2.
\]

The conjugation invariance and the compression

\[
PQP|_p=R
\]

follow directly.

Both generic-position assertions are valid even when \(R\) and \(1-R\) fail to have bounded inverses. Only injectivity is used.

### (b) Cyclicity and separation

The proof correctly distinguishes density of \(Pq\) and density of \(Pq^\perp\).

The use of twisted complementary fields is necessary and correctly implemented:

```latex
then $\Pi F(\eta)$ commutes with $M(q)$ for $\eta\in q^\perp$.
```

Indeed, both \(\Pi\) and \(F(\eta)\) anticommute with each generating field in the appropriate sense, giving ordinary commutation for their product.

No unproved locality or twisted-duality theorem is needed for this particular separating-vector argument.

### (c) One-particle Tomita graph

The key formula is

```latex
sR^{1/2}x=R^{1/2}jx=j(1-R)^{1/2}x.
```

The square-root domain is correctly identified:

\[
\operatorname{Dom}\delta_\beta^{1/2}
=\operatorname{Ran}R^{1/2}.
\]

Moreover,

\[
\operatorname{Dom}\delta_\beta=\operatorname{Ran}R,
\]

because

\[
1+\left(\frac{1-r}{r}\right)^2
\asymp \frac1{r^2},
\qquad 0<r<1.
\]

Thus the graph identity in the proof is legitimate, not merely formal.

Substitution of the thermal covariance gives the reciprocal operators in the correct order:

\[
\delta_\beta
=e^{-\beta A}\oplus e^{\beta\bar A}.
\]

### (d) Fock-space Tomita operator and conjugation

The reversal in

```latex
J_\beta(\xi_1\wedge\cdots\wedge\xi_n)
=j\xi_n\wedge\cdots\wedge j\xi_1.
```

is essential and correct.

Equivalently, on the \(n\)-particle sector the conjugation is the exterior-power conjugation multiplied by

\[
(-1)^{n(n-1)/2}.
\]

The normal-ordering argument gives the required reversal. The use of spectral truncations to establish a sector core, followed by particle-number truncation to establish a direct-sum core, is sufficient.

The strong-\(*\) approximation argument for the polynomial Tomita core is also standard and valid.

### (e) Thermal covariance and Gibbs equivalence

The displayed creation operator gives

\[
\langle\Omega,b_\beta^*(f)b_\beta(g)\Omega\rangle
=\langle g,C_\beta f\rangle,
\]

in accordance with the manuscript's inner-product convention.

The Gibbs representation equivalence follows from equality of quasifree covariances, irreducibility of the ordinary Fock CAR representation and normality of the Gibbs representation.

### Issue A4 — Make the trace-class diagonalization step explicit

**Location:** Proof of `thm:car_corner`.

```latex
In the trace-class case, diagonalising $A$ gives
independent fermionic occupation probabilities
```

This is correct, but \(A\) was initially allowed to have arbitrary spectrum. The transition to an eigenbasis can be justified in one sentence by restriction to the one-particle sector.

**Classification:** Proof supplementation only.

### Type-(A) repair

Replace the quoted fragment by

```latex
In the trace-class case, restriction of
$e^{-\beta d\Gamma(A)}$ to the one-particle sector shows
that $e^{-\beta A}$ is trace class. Since it is injective,
its compact spectral decomposition gives an orthonormal
eigenbasis of $A$. In this basis the Gibbs state has
independent fermionic occupation probabilities
```

No change to the theorem is necessary.

### Issue A5 — Missing primary Araki–Wyss reference

**Location:** `rem:localization_scope`.

```latex
The doubled fermionic construction is of Araki--Wyss type;
it is distinct from the bosonic Araki--Woods construction
```

The distinction is correct, but the bibliography supplies only the Araki–Woods reference.

**Classification:** Minor attribution repair.

Replace the first clause by

```latex
The doubled fermionic construction is of
Araki--Wyss type~\cite{ArakiWyss64};
```

and add the primary reference:

```latex
\bibitem{ArakiWyss64}
H.\ Araki and W.\ Wyss,
\emph{Representations of canonical anticommutation relations},
Helv.\ Phys.\ Acta~37 (1964) 136--159.
```

---

# 4. Section 5: Analytic continuation and reflection positivity

## 4.1. Holomorphic boundary semigroup

**Status: PROVED as an unnumbered construction, with its principal assertion repeated in Theorem 6.1.**

The identity

\[
\Delta_\beta^{it}
=V_\beta(t)\otimes\overline{V_\beta(t)}
\]

has the correct conjugate-Hilbert-space convention.

In particular,

\[
\overline{e^{-i\beta tH_\partial}}
=e^{i\beta t\overline{H_\partial}},
\]

which gives the required signed generator.

The distinction between norm holomorphy in the open right half-plane and strong convergence at its boundary is correctly maintained.

The assertion

```latex
$\|e^{-\epsilon H_\partial}-\mathbf1\|=1$
```

for nonnegative unbounded \(H_\partial\) is correct by spectral calculus.

## 4.2. KMS strip

The strip convention agrees with the modular representation in Section 6.

The manuscript correctly notes that a KMS boundary relation is not ordinary periodicity of an unsymmetrized correlation function.

No repair required.

---

## 4.3. Reflection-positive circle realization

**Status: PROVED.**

This subsection contains a genuine mathematical construction even though it is not presented as a numbered proposition. I checked all its essential steps.

### Spectral decomposition

The linear map

\[
WE_{jk}=E_{kj},\qquad E_j>E_k,
\]

is a unitary identification of the positive and negative spectral spaces. It is correctly distinguished from the antilinear modular conjugation.

### Positive definiteness

The Fourier coefficient calculation gives

\[
\int_0^1
(e^{-s\lambda}+e^{-(1-s)\lambda})
e^{-2\pi ins}\,ds
=
\frac{2\lambda(1-e^{-\lambda})}
{\lambda^2+4\pi^2n^2}.
\]

The coefficient is nonnegative for every \(\lambda>0\), including \(n=0\). The spectral theorem legitimately passes this positivity to the operator-valued function.

### Reflection positivity

The three-square decomposition in `eq:rp_standard` is correct.

### Density of the OS range

For two distinct times \(s,t\), the determinant of the displayed matrix is

\[
2e^{-\lambda/2}\sinh((t-s)\lambda),
\]

which is nonzero for \(\lambda>0\).

The restriction to \([\epsilon,L]\), followed by spectral exhaustion, is exactly what is needed. No spectral gap at zero is being silently assumed.

### Analytic continuation

The vector-valued continuation

\[
e^{-rK_\beta}\mathcal W_sc
\]

is defined on the strip

\[
-s<\Re r<\frac12-s.
\]

Both positive and negative spectral components are exponentially damped there. Substitution \(r=it\) gives the asserted unitary continuation.

The separate zero-mode block is also correctly included.

**No mathematical correction is required.**

An optional editorial improvement would be to package this subsection as a proposition, since it is advertised as a result in the abstract. That would change subsequent automatic theorem numbering but not the mathematics.

---

# 5. Section 6: Standard Gibbs modular theory

## 5.1. Theorem 6.1 — `thm:main`

**Status: PROVED.**

The matrix-unit formula

```latex
SE_{jk}=\sqrt{p_j/p_k}\,E_{kj}.
```

is correct. To check explicitly,

\[
E_{jk}\rho_\beta^{1/2}=\sqrt{p_k}E_{jk},
\]

and hence

\[
S(\sqrt{p_k}E_{jk})
=\sqrt{p_j}E_{kj}.
\]

The resulting modular operator satisfies

\[
\Delta_\beta E_{jk}=\frac{p_j}{p_k}E_{jk}.
\]

It follows that

\[
-\log\Delta_\beta\,E_{jk}
=\beta(E_j-E_k)E_{jk}.
\]

The joint spectral-calculus formulation avoids the potentially incorrect identification of the maximal signed-difference domain with the intersection of the individual positive-generator domains.

The finite matrix-unit graph-core argument is adequate.

The strong boundary-value argument is valid by dominated convergence and is independent of \(t\) at the level of the norm of the difference on each fixed vector.

**No repair to Theorem 6.1 is required.**

---

## 5.2. Remark 6.3 — `rem:numeric`

### Issue A6 — Exceptional modular times

The remark ends with

```latex
The two eigenvalues equal to one arise
from diagonal matrix units, independently of the value of
the positive excitation energy.
```

At times satisfying

\[
\beta tE\in2\pi\mathbb Z,
\]

all four eigenvalues are equal to one.

The intended statement is that the two diagonal matrix units always contribute eigenvalues equal to one, not that the unit eigenvalue always has multiplicity two.

**Classification:** Minor claim-wording correction.

### Type-(A) repair

Replace the quoted sentence by

```latex
The two diagonal matrix units contribute eigenvalues
equal to one for every $t$. At the exceptional times
$\beta tE\in2\pi\Z$, the two off-diagonal eigenvalues
also equal one.
```

---

## 5.3. Lemma 6.4 — `lem:kms`

**Status: PROVED.**

The potentially delicate sign is correct:

\[
e^{-i(t-iu)\mathbf L}
=e^{-it\mathbf L}e^{-u\mathbf L}.
\]

The cyclic trace manipulation gives

\[
F_{XY}(t-iu)=\omega_u(\alpha_t(Y)X).
\]

Boundedness on the closed strip follows from finite dimensionality and unitarity in the real direction.

The rescaling to width one is also correct.

**No repair required.**

---

# 6. Section 7: Exact one-particle diagonalisation

## 6.1. Lemma 7.1 — `lem:su11_dom`

**Status: PROVED.**

### Weighted shifts and Jacobi domains

The maximal weighted shifts have the stated common domain, since the weights \(m\) and \(m+1\) define equivalent graph norms after inclusion of the original Hilbert norm.

The finite-support truncation argument establishes the core property.

Carleman's criterion applies to both Jacobi families because

\[
\sum_{m\geq0}\frac1{m+1}=\infty.
\]

The phase transformation for \(iG\) is legitimate.

### Hardy realization

The weighted Möbius composition operator has the correct multiplier:

\[
d_t(z)=\frac{\sqrt{1-r_t^2}}{1-r_tz}.
\]

On the boundary,

\[
|d_t(z)|^2=|\varphi_t'(z)|.
\]

The change of variables establishes unitarity, the hyperbolic addition formula establishes the group law, and differentiation at zero gives

\[
G=\frac12\left((z^2-1)\frac d{dz}+z\right).
\]

The explicit acknowledgement that finite-support vectors are not invariant under \(U(t)\) is crucial.

The larger invariant holomorphic domain is sufficient for the subsequent conjugation argument.

**No mathematical repair required.**

---

## 6.2. Lemma 7.2 — `lem:su11_rep`

**Status: PROVED.**

The commutators and Casimir are correctly computed:

\[
[K_-,K_+]=2K_0,\qquad C=-\frac14\mathbf1.
\]

The lowest-weight representation is correctly described as the limiting lowest-weight case at \(k_0=\frac12\), rather than being unqualifiedly identified with a square-integrable discrete-series representation.

The Jacobi coefficients agree with the finite XX calculation in Theorem 9.3 away from the moving right boundary.

There is no circularity: the spin-to-fermion calculation in Theorem 9.3(ii) does not require the spectral assertions of Section 7.

**No repair required.**

---

## 6.3. Theorem 7.3 — `thm:su11`

**Status: PROVED.**

The conjugation sign is correct.

With

\[
K_x=\frac12(K_++K_-),
\]

one has

\[
[G,K_0]=-K_x,\qquad [G,K_x]=-K_0.
\]

Therefore

\[
U(t)K_0U(-t)=K_0\cosh t-K_x\sinh t.
\]

Taking \(t=-\theta\) yields

\[
\kappa U(-\theta)K_0U(\theta)
=AK_0+B(K_++K_-).
\]

The essential self-adjointness argument is now sufficient to promote the expression identity on the core to equality of self-adjoint operators.

The ground-mode coefficients have the correct sign:

\[
U(-\theta)e_0
=\sqrt{1-r^2}\sum_{m\geq0}(-r)^me_m.
\]

The moment argument is valid because the holomorphic invariant domain contains all the transformed basis vectors needed for the calculation.

The mean position is consequently

\[
\langle n\rangle_m
=\left(m+\frac12\right)\frac A\kappa+\frac12.
\]

The treatment of \(B=0\), including the degenerate geometric distribution, is correct.

**No repair required.**

---

## 6.4. Corollary 7.4 — `cor:pt13`

**Status: PROVED.**

The Meixner normalization and phase can be checked directly from the generating function.

The coefficient of \(z^m\) in

\[
\sqrt{1-r^2}\frac{(r-z)^l}{(1-rz)^{l+1}}
\]

is

\[
\sqrt{1-r^2}\,r^{m+l}
\sum_{k=0}^l
\binom lk\binom mk(1-r^{-2})^k.
\]

This agrees with the manuscript's definition of \(M_l(m;1,q)\), with \(q=r^2\).

The stated orthogonality relation

\[
(1-q)\sum_{m\geq0}q^mM_l(m;1,q)M_k(m;1,q)
=q^{-l}\delta_{lk}
\]

follows from unitarity.

The probability and amplitude decay lengths differ by the correct factor of two.

The spectral measure at \(e_0\) in Remark 7.5 is also correct.

**No repair required.**

---

## 6.5. Disorder-line derivation preceding Corollary 7.6

The finite-dimensional factorization requires careful examination because the problem is anisotropic and the identification with a positive Jacobi operator is not automatic.

### Majorana signs

The manuscript uses

\[
x_n=c_n^*+c_n,\qquad
y_n=i(c_n^*-c_n).
\]

With the specified Jordan–Wigner string,

\[
\sigma_n^z=ix_ny_n.
\]

The two exchange terms have the displayed signs, and expanding

\[
-\frac i2(y_n+hy_{n+1})(hx_n+x_{n+1})
\]

reproduces the disorder-line bond contribution.

### Finite-dimensional singular values

The identities

\[
L^*L=R^*R
\]

and

\[
LD_bR^*=\mathcal U RD_bR^*
\]

with the appropriate partial isometry \(\mathcal U\) establish equality of the moduli.

The zero mode is preserved, including at finite size.

### Issue A7 — Half-line factorization and domains

**Location:** Immediately before `cor:disorder`.

```latex
For $|h|<1$ the bond maps are
bounded below, and the same factorization with the
nonnegative self-adjoint realization of $R D_bR^*$
holds on the half-line: the latter can be defined by the
closed form $\|D_b^{1/2}R^*w\|^2$ and agrees on finite
support with the essentially self-adjoint Jacobi
expression.
```

The conclusion is correct, but the text compresses three separate unbounded-operator steps:

1. Identifying the domain of \(RD_bR^*\).
2. Showing that this realization is self-adjoint.
3. Establishing that it is the modulus of the Majorana coefficient operator.

This is a minor proof gap in the unnumbered supporting argument, not a defect in the diagonalisation of the independently specified Jacobi expression.

**Classification:** Only the proof must change.

### Type-(A) repair

Let \(\mathcal U\) denote the isometry from \(\operatorname{Ran}R\) onto \(\operatorname{Ran}L\), extended by zero on the orthogonal complement of its initial space.

For \(|h|<1\),

\[
\|Rv\|,\|Lv\|\geq(1-|h|)\|v\|.
\]

In particular, \(R^*\) is surjective and has a bounded right inverse. Consequently, adjoint-domain calculations for \(D_b^{1/2}R^*\) are valid without any hidden range assumption.

Replace the quoted passage by:

```latex
For $|h|<1$, both bond maps are bounded below by
$1-|h|$. Their ranges are closed. Let $\mathcal U$ be
the partial isometry mapping $Rv$ to $Lv$ and vanishing
on $(\operatorname{Ran}R)^\perp$.
Put
\[
 Q_b=D_b^{1/2}R^*,\qquad
 \operatorname{Dom}Q_b
 =\{w:R^*w\in\operatorname{Dom}D_b^{1/2}\}.
\]
This is a closed densely defined operator. Since $R^*$
is surjective with a bounded right inverse, the adjoint
is $Q_b^*=RD_b^{1/2}$ on
$\operatorname{Dom}D_b^{1/2}$.
Consequently
\[
 M=Q_b^*Q_b=RD_bR^*,\qquad
 \operatorname{Dom}M
 =\{w:R^*w\in\operatorname{Dom}D_b\}
\]
is nonnegative and self-adjoint.
It agrees on finite support with the essentially
self-adjoint Jacobi expression
(\ref{eq:pt_disorder}), and hence equals its closure.
On the same domain,
\[
 LD_bR^*=\mathcal U M.
\]
Since $\operatorname{Ran}M\subset\operatorname{Ran}R$,
this factorization gives
$|LD_bR^*|=M$.
This establishes the half-line modulus identity as
well as the normalization of the auxiliary spectral
problem.
```

For maximum explicitness, the adjoint step can be justified by the observation that the bounded right inverse permits arbitrary testing against vectors in \(\operatorname{Dom}D_b^{1/2}\), with the required norm estimate.

This is a local repair; it does not introduce a new physical assumption.

---

## 6.6. Corollary 7.6 — `cor:disorder`

**Status: PROVED.**

The affine decomposition is correct:

\[
M_h=(1+h^2)K_0+h(K_++K_-)
+\frac{h^2-1}{2}\mathbf1.
\]

For \(|h|<1\),

\[
\kappa=1-h^2,
\]

and therefore

\[
\varepsilon_l
=(1-h^2)\left(l+\frac12\right)
-\frac{1-h^2}{2}
=l(1-h^2).
\]

The normalized zero mode satisfies

\[
w_{n+1}=\sqrt{1-h^2}(-h)^n.
\]

The kernel relation \(R^*w=0\) gives an independent check.

The \(h=0\) case is also included correctly.

### Issue A8 — Explicit closure convention

The statement begins

```latex
With $m=n-1$, the matrix (\ref{eq:pt_disorder}) is exactly
```

The expression is unbounded. Lemma 7.1 supplies the necessary essential self-adjointness, but the terminology should match the care taken in `lem:su11_rep`.

**Classification:** Minor statement clarification.

Replace by

```latex
With $m=n-1$, the self-adjoint closure of the Jacobi
expression (\ref{eq:pt_disorder}), initially defined on
$\mathcal D_0$, is
```

No spectral claim changes.

---

## 6.7. Corollary 7.8 — `cor:aw_exact`

**Status: PROVED.**

The second-quantization identity

\[
d\Gamma(VKV^{-1})
=\Gamma(V)d\Gamma(K)\Gamma(V)^{-1}
\]

is valid sector by sector, including the unbounded case.

The occupation-number description of the spectrum is correct.

The examples

\[
2D\notin\operatorname{spec}\mathbf L,
\qquad
8D=D+7D=3D+5D
\]

correctly demonstrate that the many-body spectrum is not a simple equidistant enumeration.

### Issue A9 — Forward justification of thermal existence

The corollary concludes:

```latex
Its standard thermal modular generator is the signed
second-quantised operator of Theorem~\ref{thm:car_corner}.
```

This is correct, but the requisite fermionic trace-class result is proved later in `thm:ctm_exists`.

**Classification:** Minor proof cross-reference only.

Replace the sentence by

```latex
For every $\beta>0$, the trace-class condition established
in Theorem~\ref{thm:ctm_exists} identifies its standard
Gibbs modular generator, in the doubled CAR realization,
with the signed second-quantised operator of
Theorem~\ref{thm:car_corner}.
```

This also makes clear that the statement concerns the doubled representation rather than the original boundary Fock space.

---

# 7. Section 8: Constructive scaling limits

## 7.1. Preliminary dispersion relation

The expansion

\[
\varepsilon(\pi+p)
=2c(h-1)+cp^2+O(p^4)
\]

is correct.

The manuscript properly distinguishes the quadratic lattice band edge from a relativistic mass shell. The scaling prescription

\[
D^2=\mu a(1+O(a))
\]

is introduced as a mathematical tuning, not as an independently derived relativistic mass relation.

**No repair required.**

---

## 7.2. Theorem 8.1 — `thm:scaling`

**Status: PROVED.**

This is a substantial theorem. All four essential components are supported.

### (a) Friedrichs realization at the singular endpoint

The form is

\[
\mathfrak t[f]
=2\int_0^\infty y|f'|^2\,dy
+\frac12\int_0^\infty y|f|^2\,dy.
\]

The closedness argument via local weak derivative identification is valid.

The logarithmic cutoff is particularly important. Its energy is

\[
\int_{\epsilon^2}^{\epsilon}
y|\chi_\epsilon'(y)|^2\,dy
=\frac1{\log(1/\epsilon)}\longrightarrow0.
\]

This establishes that the endpoint does not impose an unintended Dirichlet condition on the bounded form-domain functions.

Truncation of the real and imaginary parts extends the argument to the entire stated form domain.

The cutoff at infinity and interior mollification complete the core argument.

### (b) Eigenfunctions

The Laguerre differential equation gives

\[
\left[-2\frac d{dy}\left(y\frac d{dy}\right)
+\frac y2\right]
e^{-y/2}L_j(y)
=(2j+1)e^{-y/2}L_j(y).
\]

The form-core argument legitimately promotes the differential identity to an operator-domain identity.

The orthonormality and completeness argument is sufficient.

The transformation \(y=s^2\) produces the stated radial oscillator with measure \(2s\,ds\).

### (c) Fixed-mode convergence

The coefficient normalization is exact:

\[
1-r^2=2Dr,
\qquad
r=e^{-\operatorname{arsinh}D}.
\]

For \(m=\lfloor y/(2D)\rfloor\),

\[
r^{m+j}\to e^{-y/2}
\]

and

\[
\binom mk(1-r^{-2})^k
\to\frac{(-y)^k}{k!}.
\]

The uniform dominating function of polynomial times exponentially decaying form is sufficient for \(L^2\) convergence.

### (d) Generalized norm-resolvent convergence

The proof uses the exact equality of the rescaled eigenvalues, not merely convergence of individual spectral data.

The estimate

\[
\sum_{j=0}^J
\frac{\|P_{j,D}-P_j\|}{2j+2}
+\frac{2}{2J+4}
\]

is valid because both spectral tails are sums of mutually orthogonal projections.

The use of isometric, nonsurjective embeddings is explicitly acknowledged. No false ordinary norm-resolvent assertion is made.

**No repair required.**

---

## 7.3. Corollary 8.3 — `cor:rindler`

**Status: PROVED.**

The relation

\[
\langle Y\rangle_j
=\frac{ah}{2D^2}E_j+\frac a2
\]

is exact.

Solving for the energy gives

\[
E_j=\frac{2D^2}{ah}
\left(\langle Y\rangle_j-\frac a2\right).
\]

Under \(D^2=\mu a\),

\[
E_j=\frac{2\mu}{h}\langle Y\rangle_j
-\frac{\mu a}{h}.
\]

The asymptotic remainder estimate

\[
O(a(1+E_j))
\]

is correct and uniform on bounded energy windows.

### Important consistency check: the factor of two

At first sight the energy–mean-position coefficient \(2\mu\) appears inconsistent with the limiting multiplication operator \(\mu Y\).

It is not.

The lattice eigenstate relation concerns eigenvectors whose spatial profiles vary with \(a\). It does not provide convergence to a fixed normalizable eigenvector of \(M_{\mu Y}\), which has no such eigenvectors.

The source explicitly makes this distinction:

```latex
(\ref{eq:rindler}) is an identity for lattice eigenstates,
not an identification of the limiting multiplication
operator by taking expectations in fixed normalizable
continuum eigenvectors.
```

This is sufficient.

**No correction to either coefficient is warranted.**

---

## 7.4. Corollary 8.4 — `cor:densify`

**Status: PROVED.**

The measures

\[
2D\sum_{j\geq0}\delta_{(2j+1)D}
\]

give precisely the midpoint Riemann sums for Lebesgue measure on the positive half-line.

The counting estimate is elementary and correct.

The claim is appropriately restricted to vague convergence. It does not imply a statement about factor type or multiplicity of a limiting modular operator.

**No repair required.**

---

## 7.5. Theorem 8.5 — `thm:constructive`

**Status: PROVED.**

### (a) Definition of \(T_a\)

The orthogonal decomposition

\[
T_a=
(\mathcal I_a A_{h(a)}\mathcal I_a^*)|_{\operatorname{Ran}P_a}
\oplus0|_{\ker P_a}
\]

defines a self-adjoint operator on the stated domain.

This is a genuine common-Hilbert-space construction. The zero extension is not silently discarded in subsequent functional calculus.

### (b) Graph approximation

The staggered expression is correct:

\[
\begin{aligned}
T_af_a={}&(h-1)(2n-1)f(Y_n)\\
&-n[f(Y_n+a)-f(Y_n)]\\
&+(n-1)[f(Y_n)-f(Y_n-a)].
\end{aligned}
\]

Expanding the difference terms gives

\[
-af'(Y_n)-aY_nf''(Y_n)+O(a^2).
\]

The potential term satisfies

\[
(h-1)(2n-1)=\mu Y_n+O(a).
\]

Uniformity on the common compact support is sufficient to deduce convergence in \(L^2\).

The graph-core-to-resolvent argument is correctly supplied rather than merely cited.

### (c) Functional calculus and quasifree states

Strong resolvent convergence implies strong convergence of bounded continuous spectral functions. Therefore

\[
C_a\to C_\infty
\]

strongly.

The determinant formula for gauge-invariant quasifree polynomial expectations establishes convergence on the polynomial CAR algebra. Norm density then gives weak-\(*\) convergence of the states.

### (d) Standard modular implementing groups

The operators

\[
e^{-i\beta tT_a}\oplus e^{i\beta t\bar T_a}
\]

converge strongly to their limiting counterparts.

The finite exterior-power argument followed by finite-particle approximation establishes strong convergence after second quantization.

No uniform particle-number estimate beyond unitarity is needed.

The modular conjugation is independent of \(a\), owing to the exchange-conjugation structure proved in Theorem 4.1.

### Issue A10 — Make the varying CAR representations explicit

This is the theorem-level clarification corresponding to Issue A1.

Current wording:

```latex
In the common doubled realization of
Theorem~\ref{thm:car_corner}, their standard modular groups
satisfy, for every $t\in\R$,
```

This is defensible, but the manuscript would be stronger if it proved convergence of the represented CAR generators themselves. The proof is immediate and removes ambiguity about the common realization.

**Classification:** Minor clarification and proof strengthening; the existing convergence claim does not change.

### Type-(A) repair

Replace the quoted text by

```latex
Realize the states by the covariance-dependent
representations of Theorem~\ref{thm:car_corner} on the
same doubled Fock space, with common vacuum.
For each $f\in\mathcal K_\infty$, the represented CAR
generators satisfy
\[
 \|b_a^*(f)-b_\infty^*(f)\|\longrightarrow0.
\]
Their standard modular implementing unitaries satisfy,
for every $t\in\R$,
```

Insert in the proof immediately before

```latex
The standard modular groups have the displayed form by
Theorem~\ref{thm:car_corner}.
```

the following argument:

```latex
Since $0\leq C_a\leq\mathbf1$ and $C_a\to C_\infty$
strongly, continuous functional calculus on $[0,1]$
gives strong convergence of $C_a^{1/2}$ and
$(1-C_a)^{1/2}$ to the corresponding limiting
operators. Using (\ref{eq:aw_car_generators}) and
$\|a^\#(g)\|=\|g\|$, we obtain
\[
 \begin{split}
 \|b_a^*(f)-b_\infty^*(f)\|
 &\leq\|((1-C_a)^{1/2}-(1-C_\infty)^{1/2})f\|\\
 &\quad+\|(C_a^{1/2}-C_\infty^{1/2})f\|
 \longrightarrow0.
 \end{split}
\]
Thus the representations are realized on a common
Hilbert space, although their CAR representation maps
depend on the covariance.
```

This gives an additional rigorous convergence statement without making any claim of quasi-equivalence.

---

## 7.6. Remark 8.6 — Scope of the continuum result

The identity

\[
C_a=
\mathcal I_a(1+e^{\beta A_{h(a)}})^{-1}\mathcal I_a^*
+\frac12(1-P_a)
\]

is correct.

The proof that \(e^{-\beta M_{\mu Y}}\) is not trace class is also correct. On any suitable bounded interval, the multiplier is bounded below by a positive constant while the corresponding \(L^2\) subspace is infinite dimensional.

The manuscript appropriately stops short of assigning a factor type to the limiting state.

### Issue A11 — Explicit distinction from the original lattice representation

**Location:** Remark 8.6.

```latex
It is a common-space extension, not an additional physical
lattice sector.
```

This is correct, but it would be useful to state precisely why the extended CAR representation should not be conflated with the original lattice Gibbs representation.

**Classification:** Minor clarification.

Insert after this sentence:

```latex
At fixed $a$, the auxiliary covariance
$\tfrac12\mathbf1$ defines a tracial quasifree state on
$\operatorname{CAR}(\ker P_a)$. Thus the extended
representation is not being identified with the original
type-I lattice Gibbs representation. The restriction to
$\operatorname{CAR}(\operatorname{Ran}P_a)$ has exactly
the embedded lattice covariance.
```

The statement follows immediately from the direct-sum decomposition of \(C_a\).

---

## 7.7. Proposition 8.7 — `prop:kernels`

**Status: PROVED.**

### Strong functional calculus

The fixed-mode argument is correct despite the nonsurjectivity of \(I_D\).

Indeed, for each \(j\),

\[
\begin{aligned}
\|F_Dw_j-f(2j+1)w_j\|
&\leq\|F_D\|\|w_j-I_D\psi_{j,D}\|\\
&\quad+|f(2j+1)|\|I_D\psi_{j,D}-w_j\|.
\end{aligned}
\]

The right-hand side tends to zero.

### Trace-norm heat convergence

The rank-one trace-norm estimate is valid, and the summable exponential weight gives dominated convergence.

### Local uniform heat-kernel convergence

The bound

\[
|u_{j,D}(y)|
\leq\sum_{k=0}^j\frac{(C_Rj)^k}{(k!)^2}
\leq e^{2\sqrt{C_Rj}}
\]

is correct.

Consequently,

\[
e^{-s(2j+1)+4\sqrt{C_Rj}}
\]

is summable for every fixed \(s>0\).

The fixed-\(j\) coefficient convergence is indeed uniform on compact intervals, including at the origin, since

\[
|2Dm-y|\leq2D.
\]

The manuscript's use of specified kernel representatives is important and sufficient.

The following remark correctly explains why the result cannot be extrapolated to arbitrary bounded spectral multipliers.

**No repair required.**

---

# 8. Section 9: Boundary Hamiltonian data and physical corner criterion

## 8.1. Definition 9.1 — `def:ctm`

The definition is sound and appropriately modest.

A positive scalar function \(\tau\) is sufficient for the stated projective semigroup identity. Continuity or analyticity of \(\tau\) is not needed for that identity, and the manuscript does not assert otherwise.

The normalized family, rather than the unnormalized one, is the semigroup used for analytic continuation.

**No repair required.**

---

## 8.2. Theorem 9.2 — `thm:ctm_exists`

**Status: PROVED.**

The norm identity

\[
\|A_H(u)\|=\tau(u)
\]

follows from \(\inf\operatorname{spec}H_\partial=0\), whether or not the infimum is initially assumed to be an eigenvalue.

Under the trace-class hypothesis, injectivity and compactness supply the eigenbasis and separability required by Theorem 6.1.

The fermionic partition function is

\[
Z_\beta
=\prod_{j\geq0}(1+e^{-\beta(2j+1)D}),
\]

and

\[
\log Z_\beta
\leq\frac{e^{-\beta D}}{1-e^{-2\beta D}}<\infty.
\]

The use of monotone convergence over finite-mode occupation spaces is valid.

**No repair required.**

---

## 8.3. Theorem 9.3 — `thm:agreement`

**Status: WEAK as presently worded; PROVED after the following local clarifications.**

The three parts require separate assessment.

---

### Part (i): Physical boundary covariance criterion

The mathematical principle is correct: a finite gauge-invariant quasifree state is determined by its covariance.

However, the finite-dimensional fermionic identification should be stated explicitly.

### Issue A12 — Full Fock-space identification

**Location:** `thm:agreement`, part (i).

```latex
Suppose that, in a specified fermionic identification, this
state is faithful and gauge-invariant quasifree, with
covariance $C_N^{\rm phys}$.
```

The right-hand side of `eq:physical_corner_test` is a density matrix on a full fermionic Fock space.

If the physical algebra were merely represented through a CAR subalgebra with spectator multiplicity, equality of CAR covariances would not determine the physical density matrix on the full boundary Hilbert space.

For example, on

\[
\mathcal F_-(\mathcal K_N)\otimes\mathcal D,
\]

the densities

\[
\rho_{\mathrm{Gibbs}}\otimes \eta_1,\qquad
\rho_{\mathrm{Gibbs}}\otimes \eta_2
\]

have identical covariances on the CAR algebra acting on the first factor, regardless of the distinct spectator densities \(\eta_1,\eta_2\).

The displayed equation in the manuscript implicitly excludes this situation by requiring the two density matrices to act on the same space. The hypothesis should make that exclusion explicit.

**Classification:** Minor hypothesis clarification. The claim remains the same in its intended setting.

### Type-(A) repair

Replace

```latex
Suppose that, in a specified fermionic identification, this
state is faithful and gauge-invariant quasifree, with
covariance $C_N^{\rm phys}$. Let $B_N$ be a self-adjoint
operator on the corresponding finite-dimensional
one-particle space and $\beta>0$.
```

by

```latex
Fix a unitary identification of the full boundary
Hilbert space with $\mathcal F_-(\mathcal K_N)$ for a
finite-dimensional one-particle space $\mathcal K_N$,
and use this identification for all density matrices
below. Suppose that the resulting state on the full
CAR matrix algebra is faithful and gauge-invariant
quasifree, with covariance $C_N^{\rm phys}$.
Let $B_N$ be self-adjoint on $\mathcal K_N$ and let
$\beta>0$.
```

At the end of the proof of part (i), replace

```latex
states, and hence of their finite-dimensional density
matrices.
```

by

```latex
states. Since the finite-dimensional Fock CAR algebra
is $B(\mathcal F_-(\mathcal K_N))$, equality of these
states is equivalent to equality of the displayed
density matrices.
```

This closes the representational ambiguity.

Importantly, the proof does not establish that an arbitrary physical network is quasifree. The hypothesis of quasifreeness remains explicit, as it should.

---

### Part (ii): Finite-chain Jordan–Wigner calculation

**Status: PROVED.**

The transformation yields

\[
\sigma_n^x\sigma_{n+1}^x+
\sigma_n^y\sigma_{n+1}^y
=
2(c_n^*c_{n+1}+c_{n+1}^*c_n).
\]

The field contribution is

\[
2h(c_n^*c_n+c_{n+1}^*c_{n+1}-1).
\]

Therefore

\[
\frac12\left(H_N+2h\sum_{n=1}^{N-1}n\mathbf1\right)
=d\Gamma(B_N).
\]

The endpoint correction

\[
(B_N)_{NN}=h(N-1)
\]

is correct and essential.

There is no remaining mismatch between the finite XX Hamiltonian and the semi-infinite Jacobi operator on fixed finite-support vectors.

---

### Part (iii): Nonnegative weights, product limit and spectral convergence

The construction itself is correct.

The staggered one-particle bond has exponential

\[
e^{-sh}
\begin{pmatrix}
\cosh s&\sinh s\\
\sinh s&\cosh s
\end{pmatrix}.
\]

Its vacuum, one-particle and two-particle blocks have nonnegative occupation-basis entries.

Adjacency removes the possibility of intermediate Jordan–Wigner hopping signs from spectator sites.

The bond count in the triangular product is \(n\), giving the correct generator in the first derivative.

The fixed-\(N\) product formula therefore follows.

### Issue A13 — Finite eigenvalues versus zero-extension eigenvalues

**Location:** `thm:agreement`, part (iii).

```latex
The unstaggered $B_N$, embedded by zero
outside the first $N$ sites, converge to $A_h$ in strong
resolvent sense as $N\to\infty$. For $h>1$ they are
nonnegative, and their fixed-index one-particle eigenvalues
converge to the corresponding values in
(\ref{eq:pt13}).
```

This is the most important remaining statement-level ambiguity.

The zero-extended operator has an infinite-dimensional kernel:

\[
\widetilde B_N=B_N\oplus0,
\qquad
\ker\widetilde B_N\supset\ell^2(\{N+1,N+2,\ldots\}).
\]

Its fixed-index min–max values, counted from the bottom with multiplicity, are therefore zero. They cannot converge to the strictly positive values \((2j+1)D\).

The proof correctly recognizes this distinction:

```latex
Let $\lambda_{j,N}$ be their eigenvalues in nondecreasing
order, starting at $j=0$, before zero extension.
```

Consequently, this is a repairable statement/proof mismatch, not a failed spectral argument.

**Classification:** The wording of the claim must change. The proof is already correct.

### Type-(A) repair

Replace the offending theorem passage by

```latex
Let $\widetilde B_N=B_N\oplus0$ denote the extension
of the finite one-particle matrix to the semi-infinite
site space by zero outside the first $N$ sites.
Then $\widetilde B_N\to A_h$ in strong resolvent sense
as $N\to\infty$.
For $h>1$, the finite matrices $B_N$ are nonnegative.
If $\lambda_{j,N}$ denotes the $j$-th eigenvalue of
the finite matrix $B_N$, before zero extension, in
nondecreasing order starting at $j=0$, then for every
fixed $j$,
\[
 \lim_{N\to\infty}\lambda_{j,N}
 =(2j+1)\sqrt{h^2-1}.
\]
```

In the proof, replace

```latex
the zero-extended $B_N$ agrees eventually with $A_h$.
```

by

```latex
$\widetilde B_N$ agrees eventually with $A_h$.
```

The existing proof of eigenvalue convergence can then be retained.

### Verification of the finite-section spectral proof

The lower bound

\[
\langle v,B_Nv\rangle
\geq\frac{h-1}{2}\sum_{n=1}^Nn|v_n|^2
\]

is correct for \(N\geq2\).

For the last site, the required estimate is

\[
N-1\geq N/2.
\]

For all other sites,

\[
2n-1\geq n/2.
\]

The resulting uniform weighted-norm bound implies tightness:

\[
\sum_{n>L}|v_n|^2
\leq\frac1L\sum_n n|v_n|^2.
\]

The upper bound from finite-support approximations and the lower bound from subsequential compactness together establish convergence of each finite-section eigenvalue.

The passage from weak testing against the finite-support core to the domain of the self-adjoint limiting operator is justified by essential self-adjointness.

This is a genuine spectral convergence proof, not an invalid inference from strong resolvent convergence alone.

---

## 8.4. Remark 9.4 — Hamiltonian-limit network

**Status: correct.**

The reflected amplitude construction

\[
X_{N,M}=T_N(\beta/(2M))^M
\]

gives

\[
X_{N,M}X_{N,M}^*
\longrightarrow
e^{-\beta d\Gamma(S_NB_NS_N)}.
\]

Conjugation by \(\Gamma(S_N)\) then removes the staggering.

The distinction between the product limit and the \(N\to\infty\) limit is correctly preserved.

No physical Baxter-corner identification follows merely from this construction, and the manuscript does not claim one.

### Issue A14 — Enumeration style

The theorem uses ordinary LaTeX enumeration:

```latex
\begin{enumerate}
\item ...
```

but the proof refers to

```latex
For (i), ...
For (ii), ...
For (iii), ...
```

and the subsequent remark uses `part~(i)`.

With the default `article` class, the theorem's top-level list ordinarily prints Arabic numerals.

**Classification:** Editorial inconsistency.

At the beginning of the enumeration in `thm:agreement`, use

```latex
\begin{enumerate}
\renewcommand{\labelenumi}{(\roman{enumi})}
```

The change is local to that list and aligns the displayed labels with the proof and remark.

Alternatively, change the four textual references to Arabic numbers.

---

# 9. Section 10: Conclusion and remaining questions

The conclusion accurately summarizes the principal mathematical results, subject to the common-representation clarification already discussed.

In particular, the following disclaimers remain justified:

- no physical planar Ising corner is identified;
- no relativistic vacuum modular data are derived;
- no entanglement Hamiltonian of an independently specified homogeneous ground state is established.

These are legitimate scope restrictions and not missing proofs of advertised theorems.

## Issue A15 — Uniqueness of the logarithm of a faithful density

**Location:** Remaining questions, item 3.

```latex
At a single finite volume any faithful
density matrix has a self-adjoint logarithm, up to a
scalar shift.
```

A faithful finite-dimensional density matrix has a **unique self-adjoint logarithm**.

The scalar ambiguity belongs instead to the Hamiltonian that produces the density after normalization:

\[
\rho=\frac{e^{-\beta H}}{\operatorname{Tr}(e^{-\beta H})}
\quad\Longleftrightarrow\quad
H=-\beta^{-1}\log\rho+c\mathbf1.
\]

**Classification:** Minor mathematical wording correction.

### Type-(A) repair

Replace the quoted text by

```latex
At a single finite volume any faithful density matrix
$\rho$ has a unique self-adjoint logarithm. For fixed
$\beta>0$, the Hamiltonians producing $\rho$ through
Gibbs normalization are precisely
\[
 H=-\beta^{-1}\log\rho+c\mathbf1,\qquad c\in\R.
\]
```

The surrounding discussion can remain unchanged.

---

# 10. Further source-level and bibliographic audit

## 10.1. Cross-references and dependencies

The supplied internal references have corresponding labels, and the later results used earlier in the manuscript do not create a mathematical dependency cycle.

The important dependency structure is:

\[
\begin{array}{c}
\text{Lemma 7.1}\\
\downarrow\\
\text{Lemma 7.2 and Theorem 7.3}\\
\downarrow\\
\text{Corollaries 7.4, 7.6 and 7.8}\\
\downarrow\\
\text{Theorems 8.1, 8.5 and 9.2}.
\end{array}
\]

The finite Jordan–Wigner identity in 9.3(ii) supplies an independent algebraic input to 7.2, while the spectral part of 9.3(iii) legitimately uses the resulting diagonalisation.

The representation theorem 4.1 and Gibbs theorem 6.1 are compatible. The latter does not depend on the former.

## 10.2. Notation

The symbols \(D\), \(R\), \(P\), \(A\), \(B\) and \(\Delta\) are reused locally. In almost all cases their scopes are sufficiently clear.

The explicit sentence distinguishing \(\Delta_h\) as a scalar energy scale rather than a modular operator is useful and should be retained.

There is, however, one small notation issue in the many-body spectral paragraph.

### Issue A16 — Reintroduce \(D\) locally

**Location:** Immediately after `cor:aw_exact`.

```latex
The boundary many-body spectrum consists of the values
\[
 D\sum_{j\geq0}(2j+1)n_j,
```

The notation is recoverable from `cor:pt13`, but the corollary immediately preceding this paragraph uses \(\Delta_h\).

Replace the first sentence by

```latex
Writing $D=\Delta_h=\sqrt{h^2-1}$, the boundary
many-body spectrum consists of the values
```

This is purely editorial.

## 10.3. Bibliography

The source appears to contain unused bibliography entries:

```latex
\bibitem{Longo78}
\bibitem{Witten18}
\bibitem{Halmos69}
```

Either remove these entries or cite them at genuinely relevant points.

The Araki–Wyss primary reference should be added as indicated above.

The manuscript would also benefit from a short comparison with the established representation-theoretic literature relating positive discrete-series \(\mathfrak{su}(1,1)\) matrix elements and Meixner polynomials. The present citation to Truong and Peschel addresses the model, but the precise novelty of the representation-theoretic diagonalisation should not be inferred merely from supplying an explicit derivation.

A safe source-level addition, not dependent on claiming priority, is:

```latex
The appearance of Meixner polynomials is consistent with
the general relation between lowest-weight
$\mathfrak{su}(1,1)$ representations and discrete
orthogonal-polynomial systems. Here we use the explicit
unitary conjugacy to control the operator domains,
position moments and scaling embeddings of the specified
Jacobi operator.
```

Insert this after the opening paragraph of Section 7.

This is an attribution and positioning recommendation, not a mathematical objection.

## 10.4. LaTeX integrity

On static inspection, I find no obvious fatal missing environment, unresolved mathematical macro, duplicated equation label, or malformed theorem declaration.

The source would nevertheless benefit from an actual compilation pass checking:

- overfull displays, particularly the longer modular and covariance identities;
- default enumeration formatting;
- hyperlink warnings arising from mathematical material in section headings;
- unused bibliography entries;
- the final bibliography metadata.

These are production checks rather than mathematical blockers.

---

# 11. What the revision now genuinely establishes

It is important to distinguish the strength of the proved results from the strength of potential physical interpretations.

## Established

1. A self-adjoint, explicitly diagonalizable semi-infinite Jacobi operator.
2. Exact Meixner eigenfunctions with controlled phases and normalization.
3. Exact position moments and the energy–mean-position identity.
4. A distinct affine Jacobi problem on the disorder line with its simple zero mode.
5. A trace-class fermionic Gibbs operator for every fixed \(h>1\) and \(\beta>0\).
6. Explicit standard modular data in both Hilbert–Schmidt and doubled CAR realizations.
7. A reflection-positive circle realization of the standard modular implementing group.
8. A generalized norm-resolvent Laguerre limit in apex coordinates.
9. A strong resolvent multiplication-operator limit in physical coordinates.
10. Convergence of quasifree states and standard modular implementing groups on a common doubled Fock space.
11. Trace-norm heat-semigroup convergence and locally uniform apex heat-kernel convergence.
12. A finite-dimensional covariance criterion for a specified quasifree physical state.
13. A nonnegative-weight XX Hamiltonian-limit construction and finite-section spectral convergence.

## Not established, but no longer claimed

1. Identification with a separately specified Baxter transfer family.
2. Identification with a physical planar Ising four-corner state.
3. Identification of the spectral-curve parameter with modular time.
4. A relativistic continuum dispersion relation.
5. A relativistic vacuum wedge algebra or Bisognano–Wichmann theorem derived from the lattice limit.
6. A classification of the limiting quasifree factor.
7. A general unitary-multiplier kernel convergence theorem.
8. Equality or quasi-equivalence of all the covariance-dependent representations merely because they admit a common Hilbert-space realization.

These exclusions are appropriate. None should be reintroduced without additional independent arguments.

---

# 12. Ranked list I — Minor issues resolved

The following list is ordered by mathematical importance. Each entry specifies the exact change, with longer replacement blocks supplied in the corresponding report subsection above.

## 1. Finite-section eigenvalues versus zero extensions — A13

**Location:** `thm:agreement`, part (iii).

**Change:** Replace

```latex
their fixed-index one-particle eigenvalues
```

with the explicit finite-section assertion

```latex
If $\lambda_{j,N}$ denotes the $j$-th eigenvalue of
the finite matrix $B_N$, before zero extension, in
nondecreasing order starting at $j=0$, then for every
fixed $j$,
\[
 \lim_{N\to\infty}\lambda_{j,N}
 =(2j+1)\sqrt{h^2-1}.
\]
```

Introduce `$\widetilde B_N=B_N\oplus0$` for the resolvent assertion.

**Claim wording changes; proof unchanged.**

## 2. Half-line disorder-line modulus identity — A7

**Location:** Before `cor:disorder`.

**Change:** Replace the compressed closed-form assertion by the domain and partial-isometry proof in Section 6.5, ending with

```latex
Since $\operatorname{Ran}M\subset\operatorname{Ran}R$,
this factorization gives
$|LD_bR^*|=M$.
```

**Only the proof changes.**

## 3. Full boundary Fock identification — A12

**Location:** `thm:agreement`, part (i).

**Change:** Insert

```latex
Fix a unitary identification of the full boundary
Hilbert space with $\mathcal F_-(\mathcal K_N)$ for a
finite-dimensional one-particle space $\mathcal K_N$,
and use this identification for all density matrices
below.
```

Add the full matrix-algebra observation at the end of the proof.

**Hypothesis clarified; intended conclusion unchanged.**

## 4. Common Fock space rather than a fixed CAR representation — A1, A10, A11

**Locations:** Abstract, Introduction, `thm:constructive`, Remark 8.6.

**Change:** Use

```latex
on a common doubled Fock space, with the CAR
representation determined separately by each covariance.
```

Add the generator convergence assertion

```latex
\[
 \|b_a^*(f)-b_\infty^*(f)\|\longrightarrow0.
\]
```

with the continuous-functional-calculus proof in Section 7.5, and identify the auxiliary tracial CAR sector explicitly.

**Wording clarified; existing result retained and slightly strengthened.**

## 5. Boost KMS orientation — A2

**Location:** After `eq:bw_ham`.

**Change:**

```latex
For the increasing-rapidity boost flow
$\alpha_s=\Ad(e^{is\bK})$ one has
$\sigma_t=\alpha_{-2\pi t}$.
Thus the restricted vacuum satisfies the KMS condition
at inverse temperature $2\pi$ for $\alpha_s$ in the
upper-strip convention, or equivalently for
$\alpha_{-s}$ in the lower-strip convention used here.
```

**Convention wording changes; equations unchanged.**

## 6. Trace-class implication for one-particle diagonalisation — A4

**Location:** Proof of `thm:car_corner`.

**Change:**

```latex
In the trace-class case, restriction of
$e^{-\beta d\Gamma(A)}$ to the one-particle sector shows
that $e^{-\beta A}$ is trace class. Since it is injective,
its compact spectral decomposition gives an orthonormal
eigenbasis of $A$.
```

**Only the proof changes.**

## 7. Unique self-adjoint logarithm — A15

**Location:** Remaining questions, item 3.

**Change:**

```latex
At a single finite volume any faithful density matrix
$\rho$ has a unique self-adjoint logarithm. For fixed
$\beta>0$, the Hamiltonians producing $\rho$ through
Gibbs normalization are precisely
\[
 H=-\beta^{-1}\log\rho+c\mathbf1,\qquad c\in\R.
\]
```

**Minor unnumbered mathematical assertion corrected.**

## 8. Exceptional times in the two-level illustration — A6

**Location:** `rem:numeric`.

**Change:**

```latex
The two diagonal matrix units contribute eigenvalues
equal to one for every $t$. At the exceptional times
$\beta tE\in2\pi\Z$, the two off-diagonal eigenvalues
also equal one.
```

**Remark corrected.**

## 9. Self-adjoint closure on the disorder line — A8

**Location:** `cor:disorder`.

**Change:**

```latex
With $m=n-1$, the self-adjoint closure of the Jacobi
expression (\ref{eq:pt_disorder}), initially defined on
$\mathcal D_0$, is
```

**Statement terminology clarified.**

## 10. Transfer-implementer uniqueness — A3

**Location:** Section 4.2.

**Change:** Insert the finite-wedge proof in Section 3.1, including

```latex
\[
 \mathcal T(f_1\wedge\cdots\wedge f_k)
 =T_+f_1\wedge\cdots\wedge T_+f_k.
\]
```

**Only the proof changes.**

## 11. Forward thermal trace-class reference — A9

**Location:** `cor:aw_exact`.

**Change:**

```latex
For every $\beta>0$, the trace-class condition established
in Theorem~\ref{thm:ctm_exists} identifies its standard
Gibbs modular generator, in the doubled CAR realization,
with the signed second-quantised operator of
Theorem~\ref{thm:car_corner}.
```

**Cross-reference and representation clarified.**

## 12. Primary fermionic representation reference — A5

**Location:** `rem:localization_scope` and bibliography.

**Change:**

```latex
Araki--Wyss type~\cite{ArakiWyss64}
```

and add the `ArakiWyss64` bibliography entry supplied in Section 3.2.

**Attribution repaired.**

## 13. Enumeration labels — A14

**Location:** `thm:agreement`.

**Change:**

```latex
\begin{enumerate}
\renewcommand{\labelenumi}{(\roman{enumi})}
```

**Editorial consistency repaired.**

## 14. Local energy-scale notation — A16

**Location:** Following `cor:aw_exact`.

**Change:**

```latex
Writing $D=\Delta_h=\sqrt{h^2-1}$, the boundary
many-body spectrum consists of the values
```

**Editorial clarification.**

---

# 13. Ranked list II — Remaining major blockers

**None identified in the supplied mathematical revision.**

In particular:

- The self-adjoint \(\mathfrak{su}(1,1)\) conjugacy is no longer a merely formal Lie-algebra calculation.
- The CAR modular formula has a sufficiently justified Tomita graph and Fock-space core argument.
- The reflection-positive construction handles both signed spectral sectors and the modular kernel.
- The apex limit has a valid Friedrichs endpoint analysis.
- The physical scaling theorem uses an appropriate strong resolvent argument rather than an inference from eigenvalue densification.
- The finite-section spectral convergence has an independent compactness proof.
- The physical corner criterion is conditional and does not conceal an unproved identification with an Ising or Baxter corner.

The remaining physical identifications would require substantial independent work **if they were claimed**. They are not claimed in this revision and therefore do not constitute blockers.

**Final referee disposition:** suitable for mathematical consideration after the minor corrections above. The remaining assessment of publication merit should concern novelty, positioning relative to the existing free-fermion and representation-theoretic literature, and the significance of the two scaling constructions—not an outstanding fatal error in the stated mathematical arguments.
