# OpenRouter batch referee pass

model: openai/gpt-6.3-astra
effort: high
paper: CTM_Modular_Paper_v6.tex

## Review

# Referee report on the revised manuscript

**Recommendation: major revision. The manuscript is not yet publishable in its present form.**

The three previous type-(A) repairs have substantially improved the mathematics. In particular, the revised `thm:main`, `thm:scaling`, `thm:constructive`, `def:ctm`, `thm:ctm_exists`, and `thm:agreement` now support a coherent and defensible paper about an inhomogeneous free-fermion boundary Hamiltonian, its thermal modular representation, and two distinct scaling limits.

However, these repairs have not been propagated through the rest of the manuscript. Several earlier claims remain mathematically incompatible with the repaired results. There are also independent errors in the representation-theoretic arguments, including a false invariant-domain assertion and a sign error in the general diagonalisation theorem.

**The good news is that the central mathematical results can be retained.** The manuscript does not require a new scaling limit, a new physical identification theorem, or a new modular construction. It requires removal of the obsolete physical identifications, correction of several exact statements, and replacement of the analytic-continuation and reflection-positivity argument.

I give a concrete replacement for the latter below.

---

# 1. Status of every numbered mathematical claim

I use the following classifications:

- **PROVED:** The stated result follows from the supplied argument, including standard cited results where appropriate.
- **ASSUMED:** The result is imported or explicitly conditional; it is not independently established by the manuscript.
- **GAP:** A substantive assertion is false as stated, or the proof does not establish it.
- **WEAK:** The mathematical core is correct, but the formulation, scope, provenance, or proof requires a local correction.

The numbering below follows the supplied source, whose theorem, lemma, corollary, definition, and remark environments share a counter.

## Summary table

| Number | LaTeX label | Status | Principal finding |
|---|---|---|---|
| Theorem 4.1 | `thm:car_corner` | **PROVED** | Correct thermal CAR localization and reciprocal modular spectrum. |
| Theorem 5.1 | Unlabelled, `sec:refl_pos` | **ASSUMED** | Imported realization theorem; surrounding definitions and application are defective. |
| Theorem 6.1 | `thm:main` | **PROVED** | Correct separation of boundary semigroup and standard modular group. |
| Lemma 6.4 | `lem:kms` | **PROVED** | Correct finite-dimensional lower-strip KMS calculation; surrounding interpretation is false. |
| Lemma 6.5 | `lem:er` | **GAP** | Wrong standard Hilbert space and modular group; zero-mode cyclicity failure. |
| Lemma 6.8 | `lem:equidist` | **GAP** | Periodicity does not establish the claimed simple, gapless enumeration of levels. |
| Lemma 7.1 | `lem:su11_dom` | **GAP** | False claim that the exponential of the generator preserves finite support. |
| Lemma 7.2 | `lem:su11_rep` | **WEAK** | Algebraic identities correct; representation terminology and finite-chain normalization need qualification. |
| Theorem 7.3 | `thm:su11` | **GAP** | Incorrect for negative \(A\); original domain argument invalid. Both defects are locally repairable. |
| Corollary 7.4 | `cor:pt13` | **GAP** | Spectrum correct, but universal staggering and decay-length claims are false. |
| Corollary 7.6 | `cor:disorder` | **WEAK** | Correct in the intended parameter range; state \(|h|<1\) explicitly. |
| Corollary 7.8 | `cor:aw_exact` | **WEAK** | Second-quantisation identity correct; CTM and Araki–Woods interpretation overclaimed. |
| Theorem 8.1 | `thm:scaling` | **PROVED** | Correct generalized norm-resolvent Laguerre limit, including endpoint treatment. |
| Corollary 8.3 | `cor:rindler` | **PROVED** | Correct energy–mean-position relation and uniform bounded-energy estimate. |
| Corollary 8.4 | `cor:densify` | **PROVED** | Correct vague convergence of counting measures. |
| Theorem 8.5 | `thm:constructive` | **PROVED** | Correct strong-resolvent and quasifree modular scaling limit. |
| Proposition 8.7 | `prop:kernels` | **PROVED** | Correct strong functional calculus and trace-norm heat convergence. |
| Theorem 9.2 | `thm:ctm_exists` | **PROVED** | Correct conditional boundary semigroup and Gibbs partition-function argument. |
| Theorem 9.3 | `thm:agreement` | **PROVED** | Correct covariance criterion and Hamiltonian-limit construction, within stated scope. |

**Totals:** 19 numbered mathematical claims: **10 PROVED, 1 ASSUMED, 5 GAP, 3 WEAK**.

The status of the individual results is explained next. Important false claims outside numbered environments are addressed separately.

---

# 2. Detailed review of the numbered claims

## 2.1 Theorem 4.1 — Thermal CAR localization

**Label:** `\label{thm:car_corner}`

**Status: PROVED.**

The construction

```latex
Vx=R^{1/2}x\oplus\overline{R^{1/2}jx},
\qquad q=Vp,\qquad Q=VV^*.
```

is mathematically sound.

In particular, the identities

\[
jRj=1-R,\qquad \ker R=\ker(1-R)=0
\]

give the required isometry and generic-position properties.

The graph formula

```latex
\operatorname{gra}\delta_\beta
 =\{(Rx,(1-R)x):x\in p\}.
```

correctly gives the positive, potentially unbounded operator

\[
\delta_\beta=(1-R)R^{-1}
=e^{-\beta A}\oplus e^{\beta\bar A}.
\]

The corresponding fermionic modular generator

```latex
-\log\Delta_\beta
 =d\Gamma(\beta A\oplus-\beta\bar A).
```

is consistent with `thm:main`.

The quasifree covariance calculation and the trace-class Gibbs equivalence are also correct.

### Minor improvements

1. Spell out the self-dual field convention defining \(M(q)\).
2. Give a precise theorem or proposition locator for the cited CAR graph theorem.
3. State explicitly the extension of the one-particle Tomita conjugation to the fermionic Fock space:

\[
J(\xi_1\wedge\cdots\wedge\xi_n)
=j\xi_n\wedge\cdots\wedge j\xi_1.
\]

This last formula is used in `thm:constructive`.

None of these constitutes a substantive blocker.

The scope restriction in `rem:localization_scope` is correct and should remain.

---

## 2.2 Theorem 5.1 — Realization Theorem

**Source:** `\label{sec:refl_pos}`, unlabelled theorem beginning

```latex
\begin{theorem}[Realization Theorem,
  {\cite[Thm.~3.4]{NeebOlafsson14}}]
```

**Status: ASSUMED.**

The anti-unitary criterion is an imported result, not a theorem proved in this manuscript. Its intended use is reasonable, but the surrounding definitions do not accurately establish the framework in which it applies.

The first problem occurs in

```latex
$\theta$ a unitary or anti-unitary involution
```

together with

```latex
$\langle\theta u,v\rangle$ is positive semidefinite on $E_+$.
```

On a complex Hilbert space, if \(\theta\) is anti-unitary, the displayed pairing is bilinear or conjugate-bilinear rather than a positive Hermitian sesquilinear form. For example, multiplication of \(v\) by \(i\) changes the sign of the purported diagonal quadratic form.

For the standard complex reflection-positive Hilbert-space construction used here, the reflection should be a **unitary linear involution**.

The second problem is

```latex
$\pi(h)E_+=E_+$ for $h$ in the identity component
```

Since the circle is connected, this would impose invariance under the entire circle, not the usual positive semicircle construction.

Most importantly, the existence theorem does not identify the resulting Euclidean realization with the manuscript's CTM semigroup.

The replacement in Section 4 of this report avoids the need to invoke the realization theorem at all.

---

## 2.3 Theorem 6.1 — Boundary semigroup and standard modular data

**Label:** `\label{thm:main}`

**Status: PROVED.**

This is a successful repair.

The standard representation

```latex
\mathcal H_\beta=\operatorname{HS}(\mathcal F)
 \simeq\mathcal F\otimes\overline{\mathcal F}
```

and modular data

```latex
\Delta_\beta
 =\rho_\beta\otimes\overline{\rho_\beta}^{\,-1},
 \qquad J_\beta Y=Y^*
```

are correct.

The matrix-unit argument establishes

\[
\Delta_\beta E_{jk}
=\frac{p_j}{p_k}E_{jk},
\qquad
K_\beta E_{jk}
=\beta(E_j-E_k)E_{jk}.
\]

The finite matrix-unit span is a core for the weighted Tomita operator: truncating both indices provides graph-norm approximation.

The norm-holomorphy and strong boundary-value assertions are correct. Crucially,

```latex
\boxed{\Delta_\beta^{it}
 =V_\beta(t)\otimes\overline{V_\beta(t)}.}
```

is the correct replacement for the original one-sided Wick-rotation identity.

Retain all six labelled equations of this theorem unchanged:

- `eq:norm_conv`
- `eq:two_sided_def`
- `eq:ctm_from_delta`
- `eq:thm_flow`
- `eq:thm_wick`
- `eq:wick_master`

No further type-(A) change is required here.

---

## 2.4 Lemma 6.4 — KMS condition for the CTM state

**Label:** `\label{lem:kms}`

**Status: PROVED**, with an important convention and interpretation correction.

For the stated evolution

\[
\sigma_t=\operatorname{Ad}(e^{-it\bL}),
\]

the calculation

```latex
F_{XY}(t - iu)
  \;=\; \omega_u\bigl(\sigma_t(Y)\,X\bigr)
```

is correct.

The lower strip is the appropriate strip for the chosen sign of the generator and ordering of the correlation function.

However, Section 2 uses the opposite strip convention, and the paragraph immediately after this lemma states:

```latex
By (\ref{eq:thm_flow}) the flow acts on transfer matrices as
$\sigma_t(T(u'))=T(u'-t)$
```

This does **not** follow from `eq:thm_flow`.

On the contrary, `thm:main` proves that the boundary semigroup itself is fixed:

\[
\sigma_t^\beta(B(u))=B(u).
\]

For a separate transfer family \(T(u')\), a spectral-parameter translation would require an independent commutator theorem, a domain argument, and the correct factors of \(i\) and \(\beta\).

The same paragraph continues:

```latex
the two-point function is periodic in modular time with period $iu$
```

This is false in general. KMS is a boundary-value identity with **reversed operator ordering**, not ordinary periodicity of an unsymmetrized two-point function.

**Disposition:** retain the lemma and `eq:kms_ctm`; replace the introductory and concluding interpretation.

---

## 2.5 Lemma 6.5 — Euclidean realization of a Gibbs modular group

**Label:** `\label{lem:er}`

**Status: GAP — fatal to the current reflection-positivity argument.**

There are four separate errors.

### Error 1: The standard representation is wrong

The lemma asserts:

```latex
In the standard two-sided representation
$\cH=\mathcal{F}\oplus\mathcal{F}$ the modular group of the Gibbs state is
$\Delta_{\mathrm{GNS}}^{it}=e^{-itA}\oplus e^{itA}$.
```

This contradicts Theorem `thm:main`.

The standard representation is

\[
\mathcal F\otimes\overline{\mathcal F},
\]

not \(\mathcal F\oplus\mathcal F\), and the standard modular group is a tensor product, not a direct sum.

For finite-dimensional \(\mathcal F\) of dimension \(d\), the dimensions are respectively \(d^2\) and \(2d\). More fundamentally, their generators have different spectra:

\[
\operatorname{spec}K_\beta
=\{\beta(E_j-E_k):j,k\},
\]

whereas the proposed direct-sum construction gives only

\[
\{uE_j,-uE_j:j\}.
\]

These are not the same data.

### Error 2: The claimed cyclicity fails at zero energy

The proof states:

```latex
$j(\mathcal{F})$ is cyclic because the range of
$e^{-\pi A}$ is dense in $\mathcal{F}$.
```

Density of the range does not imply the asserted cyclicity.

If \(v\in\ker A\), then

\[
j(v)=(v,v),
\qquad
U_t^cj(v)=(v,v).
\]

The vector \((v,-v)\) is orthogonal to the cyclic subspace generated by these zero-energy vectors.

This is directly relevant: the fermionic Fock Hamiltonian in this manuscript has a vacuum zero mode.

### Error 3: The quoted hypothesis no longer exists

```latex
... is hypothesis (H) of Theorem~\ref{thm:main}.
```

There is no hypothesis (H) in the repaired `thm:main`.

### Error 4: The circle normalization is unsupported

The identification of \(A=u\bL\) with a generator on a Euclidean circle of circumference \(2\pi\) is not derived. The natural modular-time KMS strip has width one. A \(2\pi\) normalization requires an explicit rescaling, not an appeal to the Bisognano–Wichmann theorem.

### What remains correct

The elementary kernel identity

```latex
\phi(t)=e^{-tA}+e^{-(2\pi-t)A}
```

and the sum-of-squares positivity formula `eq:rp_ineq` are valid for positive \(A\).

They prove reflection positivity of an auxiliary kernel. They do not prove that its reconstructed Hilbert space is the standard Gibbs representation claimed in the lemma.

**Disposition:** delete this lemma and its dependent remarks. The replacement Section 5 below supplies a correct constructive reflection-positive realization using the actual signed modular generator.

---

## 2.6 Lemma 6.8 — Equidistant spectrum in the thermodynamic limit

**Label:** `\label{lem:equidist}`

**Status: GAP.**

The lemma claims

```latex
\alpha_r \;=\; \frac{n_r\,\pi}{2I},
\qquad n_r\in\Z_{\ge0},
```

and then

```latex
for the ordered eight-vertex ground state $n_r=r-1$
```

There are three logically distinct statements here:

1. Simultaneous diagonalisation of the corner family.
2. Quantization of the exponents by imaginary periodicity.
3. Exact enumeration of all levels, with no missing values or multiplicities.

The first is model-dependent and imported. The second follows conditionally if the **normalized diagonal eigenvalue ratios** have the required periodicity and are single-valued on the relevant continuation domain.

The third does not follow from the first two.

For example, all three sets

\[
\{0,\delta,2\delta,\ldots\},\qquad
\{0,\delta,3\delta,4\delta,\ldots\},\qquad
\{0,\delta,\delta,2\delta,\ldots\}
\]

satisfy integer quantization. Only the first satisfies the claimed enumeration.

The proof's sentence

```latex
which are fixed by the low-temperature limit ...
giving $n_r=r-1$ for the ordered phase
```

does not supply the missing multiplicity or enumeration argument.

There is also a distinction between one-particle spacing and many-body spacing. For the manuscript's own fermionic Hamiltonian,

\[
\operatorname{spec}d\Gamma(A_h)
=
\left\{
D\sum_{j\ge0}(2j+1)n_j:
n_j\in\{0,1\},\ 
\sum_jn_j<\infty
\right\}.
\]

The energy \(2D\) is absent. The energy \(8D\) has at least two realizations, \(D+7D\) and \(3D+5D\).

Thus even the exact model studied subsequently does not have the simple enumeration being suggested here.

**Disposition:** delete this lemma and its dependent oscillator remark. The exact one-particle result of Section 7 is stronger, better justified, and sufficient for the revised paper.

---

## 2.7 Lemma 7.1 — Domains and core

**Label:** `\label{lem:su11_dom}`

**Status: GAP.**

The essential-self-adjointness argument using Carleman's criterion is correct.

The following assertion is false:

```latex
$U(t)D\subset D$
```

The proof gives the invalid justification

```latex
because $GD\subset D$ and the exponential series
truncates on a finitely supported vector.
```

The operator \(G\) is not locally nilpotent. Indeed,

\[
G e_0=\frac12e_1,
\]

and the coefficient of \(e_k\) in \(G^ke_0\) is nonzero for every \(k\).

The manuscript itself supplies an explicit counterexample in the proof of `thm:scaling`. Its Hardy-space representation gives

\[
U(t)e_0
=
\sqrt{1-r_t^2}\sum_{m\ge0}r_t^m e_m,
\qquad
r_t=\tanh(t/2).
\]

For \(t\ne0\), this is not finitely supported.

### Required repair

Move the Hardy-space realization presently located at the start of the proof of `thm:scaling` into this lemma or the beginning of `thm:su11`.

Replace the false invariant-domain assertion by:

```latex
The finitely supported vectors form a common core for the
closures of the Jacobi operators considered here, but are
not invariant under $U(t)$ for $t\ne0$.

Under the Hardy-space identification $e_m\mapsto z^m$,
the unitary group is
\[
 (U(t)f)(z)=
 \frac{\sqrt{1-r_t^2}}{1-r_tz}
 f\left(\frac{z-r_t}{1-r_tz}\right),
 \qquad r_t=\tanh(t/2).
\]
The space of functions holomorphic on a neighbourhood of
the closed unit disk is a dense invariant domain for this
group and for the differential expressions representing
$K_0,K_\pm$ and $G$.
```

The existing change-of-variable, group-law, and differentiation argument in Section 8 then proves the required statement.

### Secondary issue

The paragraph claiming Kato–Rellich does not apply near \(h=1\) is unnecessarily strong.

On the finite-support core,

\[
\|(K_++K_-)v\|
\leq 2\|K_0v\|+\frac12\|v\|.
\]

Consequently the relative bound with respect to \(2hK_0\) can be taken to be \(1/h<1\) when \(h>1\).

Carleman remains the cleaner argument because it treats all \(h\) simultaneously. Delete the inaccurate assertion concerning the impossibility of a Kato–Rellich argument.

---

## 2.8 Lemma 7.2 — The \(\mathfrak{su}(1,1)\) representation

**Label:** `\label{lem:su11_rep}`

**Status: WEAK.**

The commutators, Casimir, and infinite Jacobi expression are correct.

Two qualifications are necessary.

First,

```latex
they generate the discrete series $D^+(k_0)$ ...
with $k_0=\tfrac12$
```

should acknowledge that \(k_0=1/2\) is the limiting lowest-weight case in the conventional square-integrable discrete-series terminology for \(SU(1,1)\).

Second,

```latex
the single-fermion eigenvalue problem of
(\ref{eq:pt_ham}) at $\lambda=1$
```

does not follow literally from the finite Hamiltonian without the factor of \(1/2\), scalar subtraction, and endpoint correction now established in `thm:agreement`.

The corrected formulation is:

```latex
After the scalar shift and factor of $1/2$ in
(\ref{eq:xx_boundary_correction}), the semi-infinite
one-particle expression associated with
(\ref{eq:pt_ham}) at $\lambda=1$ is
(\ref{eq:pt_tridiag}).
The finite-chain endpoint is treated separately in
Theorem~\ref{thm:agreement}.
```

No change to the actual algebraic calculation is required.

---

## 2.9 Theorem 7.3 — Exact diagonalisation

**Label:** `\label{thm:su11}`

**Status: GAP as stated; repairable without changing the physical application.**

### First error: negative \(A\)

The theorem assumes

```latex
Let $A,B\in\R$ with $|A|>2|B|$
```

and concludes

```latex
X \;=\; \kappa\; U(-\theta)\,K_0\,U(-\theta)^{-1}.
```

This cannot hold for negative \(A\).

Take \(A=-2\), \(B=0\). Then

\[
X=-2K_0,
\qquad
\kappa=2,\qquad
\theta=0.
\]

The asserted result becomes \(-2K_0=2K_0\).

The offending proof step is

```latex
$\kappa\cosh\theta=A$
```

since the actual identity is

\[
\cosh\theta=\frac{|A|}{\kappa}.
\]

The simplest repair is:

```latex
Let $A,B\in\R$ with $A>2|B|$.
```

Every application in the paper lies in this range.

Alternatively, to retain the more general theorem, insert \(\operatorname{sgn}(A)\) in the conjugacy and spectral formulas and replace \(A/\kappa\) by \(|A|/\kappa\) in the mean-position identity.

### Second error: differentiation on an invalid invariant domain

The proof differentiates

```latex
f(t)=e^{tG}K_0e^{-tG}
```

using `lem:su11_dom`, whose finite-support invariance statement is false.

The Hardy-space invariant domain already constructed in Section 8 repairs this problem.

### Third error: sign in the mean-position proof

The proof correctly obtains

\[
U(t)K_0U(-t)=K_0\cosh t-K_x\sinh t,
\]

but later writes

```latex
U(\theta)(K_0+\tfrac12)U(-\theta)
...
(K_0\cosh\theta+K_x\sinh\theta)
```

The sign before \(K_x\) must be negative.

The final diagonal expectation is unaffected because

\[
\langle e_m,K_xe_m\rangle=0.
\]

### Assessment

After these corrections the theorem is valid, including the coherent-state probabilities and the energy–mean-position calculation. The specialized \(A=2h\), \(B=1\) result is independently supported by the Hardy-space calculation in `thm:scaling`.

---

## 2.10 Corollary 7.4 — Isotropic-chain spectrum

**Label:** `\label{cor:pt13}`

**Status: GAP.**

The spectrum

```latex
\varepsilon_l=(2l+1)\sqrt{h^2-1}
```

is correct.

The additional claims require correction.

### Incorrect universal staggering

```latex
the eigenvectors are \emph{staggered},
$v_n=(-1)^{n-1}|v_n|$
```

This can hold for the ground mode after fixing its phase. It cannot hold for all excited modes.

After removing the common alternating carrier, the excited eigenfunctions contain Meixner polynomial factors that change sign.

Indeed, the coefficient formula already proved in Section 8 gives, for \(j=1\),

\[
(-1)^m(\psi_{1,D})_{m+1}
=
\sqrt{1-r^2}\,r^{m+1}
\left[1+m(1-r^{-2})\right].
\]

Since \(0<r<1\), the bracket eventually becomes negative.

There is also a direct orthogonality obstruction: two nonzero eigenvectors that are everywhere strictly positive after the same staggering transformation cannot be orthogonal.

### Confusion between amplitudes and probabilities

```latex
the ground mode decays geometrically with ratio $q$
```

The probabilities decay with ratio \(q\); the absolute amplitudes decay with ratio \(\sqrt q\).

### Incorrect interpretation of decay length

```latex
on the decay length $1/(1-q)$
```

The quantity \(1/(1-q)\) is the mean site index of the geometric probability distribution. Its exact exponential decay length is

\[
\xi_{\mathrm{prob}}=-\frac1{\log q},
\]

while the amplitude decay length is

\[
\xi_{\mathrm{amp}}=-\frac2{\log q}.
\]

The further assertion about matching the corner correlation length contradicts the repaired Section 8, which explicitly declines that identification.

### Replacement

```latex
The ground mode has alternating amplitudes
\[
 (\psi_{0,D})_n=\sqrt{1-q}\,(-\sqrt q)^{n-1}.
\]
Its occupation probabilities are geometric with ratio $q$,
its mean position is $1/(1-q)$, and its probability
decay length is $-1/\log q$.
Higher modes have the same alternating carrier multiplied
by a Meixner polynomial, which introduces additional
sign changes.
```

The Meixner polynomials should also be identified as the polynomial factors of the matrix elements after removal of the geometric weight, rather than as the unweighted matrix elements themselves.

---

## 2.11 Corollary 7.6 — Disorder line

**Label:** `\label{cor:disorder}`

**Status: WEAK.**

The affine shift, spectral formula and zero-mode calculation are correct for \(|h|<1\).

The statement currently says only

```latex
so that for $h<1$
```

which does not exclude \(h<-1\), where the formula \(\kappa=1-h^2\) fails and the proposed localized vector is not square summable.

Replace by

```latex
for $|h|<1$
```

or `for $0\le h<1$` if the intended physical convention is nonnegative field.

The result then follows from the corrected `thm:su11`.

---

## 2.12 Corollary 7.8 — Exact fermionic diagonalisation

**Label:** `\label{cor:aw_exact}`

**Status: WEAK.**

The identity

```latex
\bL \;=\; d\Gamma(A_h)
 = 2\Delta_h\;\Gamma(V_h)\,d\Gamma(K_0)\,\Gamma(V_h)^{-1}
```

is mathematically correct **if** \(\bL\) is defined to mean the fermionic boundary Hamiltonian.

The incompatible language is

```latex
i.e. the CTM Hamiltonian is unitarily equivalent ...
to ... the Araki--Woods oscillator Hamiltonian.
```

The proof establishes neither that this is a specified physical Boltzmann CTM nor that the positive one-sided Hamiltonian is the signed modular Liouvillean of an Araki–Woods representation.

Furthermore, the relevant fermionic representation is ordinarily described as the **Araki–Wyss representation**. The cited `ArakiWoods63` is explicitly a CCR/Bose-gas reference.

Replace the conclusion with:

```latex
Thus the positive fermionic boundary Hamiltonian
$H_\partial=d\Gamma(A_h)$ is unitarily equivalent to
the diagonal occupation-number Hamiltonian
\[
 2\Delta_h\sum_{m\ge0}(m+\tfrac12)a_m^*a_m.
\]
Its standard thermal modular generator is the signed
second-quantised operator of
Theorem~\ref{thm:car_corner}.
```

The unitarity argument itself survives unchanged.

---

## 2.13 Theorem 8.1 — Apex scaling and Laguerre limit

**Label:** `\label{thm:scaling}`

**Status: PROVED.**

This is a successful constructive repair.

The following ingredients are now present:

1. A genuine isometric embedding, rather than a falsely asserted surjective unitary.
2. Correct staggered eigenvectors.
3. A Hardy-space realization that independently proves the relevant positive-\(A\) conjugacy.
4. Exact coefficient extraction.
5. Fixed-mode \(L^2\) convergence by dominated convergence.
6. Uniform spectral-tail control.
7. A Friedrichs endpoint argument using logarithmic cutoffs.

The estimate

```latex
\le\sum_{j=0}^J\frac{\|P_{j,D}-P_j\|}{2j+2}
     +\frac{2}{2J+4}
```

is precisely the required argument for generalized norm-resolvent convergence.

The degeneracy at \(y=0\) is handled correctly: the logarithmic cutoff has vanishing weighted derivative energy.

The remaining editorial change is to move the preliminary Hardy-space argument into Section 7 and replace

```latex
\textbf{Preliminary repair of the eigenvectors.}
```

with a reference to the corrected earlier theorem.

The word “repair” should not appear in the final research manuscript.

---

## 2.14 Corollary 8.3 — Energy–mean-position relation

**Label:** `\label{cor:rindler}`

**Status: PROVED.**

The exact relation

\[
E_j=\frac{2D^2}{ah}
\left(\langle Y\rangle_j-\frac a2\right)
\]

and the asymptotic bounded-energy estimate are correct.

In particular, the stated \(O(a)\) remainder is appropriately restricted to bounded energy windows. This resolves the uniformity issue that would arise if \(j\) were allowed to grow without restriction.

The label `cor:rindler` is historically suggestive but harmless, provided the text does not interpret this identity as a derivation of the Rindler boost generator.

---

## 2.15 Corollary 8.4 — One-particle counting measures

**Label:** `\label{cor:densify}`

**Status: PROVED.**

The midpoint Riemann-sum argument and counting estimate are correct.

This result proves the vague convergence of the specified one-particle counting measures. It does not establish the spectral type of a limiting modular operator or the Connes invariant of a limiting von Neumann algebra.

The latter misuse occurs in Section 3, not in the corollary.

---

## 2.16 Theorem 8.5 — Physical-coordinate quasifree scaling limit

**Label:** `\label{thm:constructive}`

**Status: PROVED.**

The finite-difference calculation gives the correct limit.

With \(Y_n=an\),

\[
(h-1)(2n-1)
=\mu Y_n+O(a)
\]

uniformly on compact intervals, while

\[
-n[f(Y_n+a)-f(Y_n)]
+(n-1)[f(Y_n)-f(Y_n-a)]
=
-a(f'+Y_nf'')+O(a^2).
\]

The compactly supported smooth test functions form an operator core for the limiting multiplication operator. The graph approximation therefore establishes strong-resolvent convergence.

The subsequent arguments are also correct:

- bounded continuous functional calculus for the covariances;
- determinant convergence for quasifree correlations;
- weak-* convergence on the CAR algebra;
- strong convergence of the one-particle modular unitary groups;
- convergence of their finite exterior powers;
- strong convergence on the doubled Fock space.

The covariance-independent exchange conjugation and its fermionic reversal extension are consistent with the preceding CAR construction.

The zero extension is properly acknowledged as an auxiliary common-space construction. It should not be described elsewhere as the finite lattice Gibbs representation itself.

The result deliberately does not identify a relativistic wedge or a Minkowski vacuum. This limitation is mathematically appropriate.

---

## 2.17 Proposition 8.7 — Functional calculus and heat kernels

**Label:** `\label{prop:kernels}`

**Status: PROVED.**

The fixed-mode projection convergence implies the strong functional-calculus statement. The summable heat weights give the trace-norm estimate.

For fixed normalized vectors, convergence of the rank-one projections in trace norm follows, for example, from

\[
\bigl\||v\rangle\langle v|-|w\rangle\langle w|\bigr\|_1
\leq 2\|v-w\|.
\]

The resulting dominated-convergence proof is sound.

The subsequent remark `rem:kernel_scope`, however, overstates what follows about pointwise kernels. See Section 3.7 below.

---

## 2.18 Theorem 9.2 — Boundary semigroup and fermionic Gibbs state

**Label:** `\label{thm:ctm_exists}`

**Status: PROVED.**

The semigroup identity is an immediate and correct consequence of the definition.

The partition function

```latex
Z_\beta
 =\prod_{j=0}^\infty
 \left(1+e^{-\beta(2j+1)\Delta_h}\right)<\infty
```

is correctly established by the fermionic occupation-number decomposition and the geometric-series bound.

The theorem appropriately makes physical Boltzmann-corner identification a separate question.

The definition `def:ctm` is also mathematically satisfactory. In particular, \(\tau\) is only a positive scalar function; no analyticity of \(\tau\) is assumed.

That fact is important for the corrected Section 5: the general analytic object is \(B(z)\), not automatically \(A_H(z)\).

---

## 2.19 Theorem 9.3 — Physical boundary criterion and XX Hamiltonian limit

**Label:** `\label{thm:agreement}`

**Status: PROVED.**

Part (i) is the correct finite-dimensional quasifree-state criterion, conditional on the stated fermionic identification and quasifree hypotheses.

Part (ii) correctly incorporates the normalization and field shift:

```latex
\frac12\left(H_N+2h\sum_{n=1}^{N-1}n\,\mathbf1\right)
 =d\Gamma(B_N).
```

The endpoint correction

\[
(B_N)_{NN}=h(N-1)
\]

is essential and is correctly included.

Part (iii) gives the correct local one-particle block,

\[
e^{-sh}
\begin{pmatrix}
\cosh s&\sinh s\\
\sinh s&\cosh s
\end{pmatrix},
\]

and the local second-quantised operator has nonnegative occupation-basis matrix elements for \(s\ge0\).

The triangular product counts bond \(n\) exactly \(n\) times. The fixed-\(N\) product formula and the subsequent core argument for \(B_N\to A_h\) are correct.

### Minor precision

State explicitly that \(B_N\) in part (i) is self-adjoint, that the product parameters satisfy \(s,u\ge0\), and that the local weights are **nonnegative**, not necessarily strictly positive.

No claim about an independently specified planar Ising corner follows from this theorem. The theorem itself respects that restriction.

---

# 3. Remaining blockers outside numbered claims

The revision has substantially stronger numbered results than its surrounding narrative. Several unnumbered assertions are sufficiently serious to prevent publication even if all five GAP-classified claims were corrected.

## 3.1 Introduction still advertises the retracted theorem

The Introduction states:

```latex
This paper shows that they are the same object read on
the two sides of a Wick rotation.
```

Later:

```latex
What has been lacking is a proof that these parallels are identities,
together with a construction of the passage to the continuum.
Both are given here.
```

And:

```latex
The correspondence is stated and proved for the planar Ising model
```

followed by

```latex
an explicit differential operator with Laguerre eigenfunctions
and the Rindler spectrum
```

and

```latex
the CTM itself is defined, for arbitrary lattice models, as
the analytic continuation of the corner rotation
```

All of these contradict the revised abstract, main theorem, scaling theorem, boundary-data definition, and conclusion.

The actual continuum limits established are:

- a discrete-spectrum Friedrichs Laguerre operator in the apex coordinate;
- multiplication by \(\mu Y\) in the physical coordinate.

Neither establishes the Rindler boost spectrum as a relativistic vacuum modular problem.

### Required replacement

The final programmatic paragraph of the Introduction should read approximately:

```latex
The purpose of this paper is to establish a precise
operator-theoretic relation between a positive boundary
Hamiltonian, its thermal state, and the associated standard
modular group. The boundary semigroup provides one
unitary factor of the standard modular implementation
through strong boundary values of its holomorphic extension.
The full modular generator is a signed Liouvillean.

We apply this framework to an inhomogeneous isotropic
free-fermion chain. An explicit $\mathfrak{su}(1,1)$
diagonalisation yields the one-particle spectrum,
Meixner eigenfunctions and an energy--mean-position
identity. We construct two distinct scaling limits and
prove convergence of the associated quasifree modular
groups in a common representation.

Finally, we formulate a covariance criterion for identifying
a physically specified corner state with the fermionic Gibbs
state and construct a nonnegative-weight XX
Hamiltonian-limit network. Identification with a planar
Ising Boltzmann corner or with the modular data of a
relativistic vacuum wedge is not asserted.
```

The abstract already has the correct scope. The Introduction should be brought into agreement with it.

---

## 3.2 Section 2: KMS convention and full versus one-sided boost generators

**Source:** `\label{sec:tt}`.

The manuscript defines

```latex
\sigma_t(A)=\Delta^{it}A\Delta^{-it}
```

and then asserts

```latex
F_{AB}(t+i)
 =\langle\Omega,\sigma_t(B)A\Omega\rangle .
```

For the correlation ordering used in the manuscript and this modular group convention, the matching strip is the **lower strip**, as correctly calculated in `lem:kms`.

Replace with:

```latex
For $A,B\in\cM$, the function
\[
 F_{AB}(t)=\langle\Omega,A\sigma_t(B)\Omega\rangle
\]
admits a bounded continuous extension to the closed strip
$-1\le\Im z\le0$, holomorphic in its interior, with
\[
 F_{AB}(t-i)
 =\langle\Omega,\sigma_t(B)A\Omega\rangle.
\]
This is the modular KMS condition in the sign convention
used throughout this paper.
```

There is also a separate conceptual problem concerning `eq:mod_ham_geom`:

```latex
H_\Delta = 2\pi\int_{x^1>0}x^1T_{00}(x)\,dx^1
```

This is the familiar formal expression associated with the **right-sided** entanglement Hamiltonian. It should not be identified without qualification with the full standard modular Hamiltonian \(-\log\Delta\).

The full boost generator is signed and includes the complementary wedge contribution. Formally, with commensurate conventions, it is represented by the stress-energy integral over the full Cauchy surface,

\[
K_{\mathrm{boost}}\sim
\int_{\mathbb R}x^1T_{00}(0,x^1)\,dx^1.
\]

In a relativistic type-III wedge algebra there need not even be a reduced trace-class density matrix on a right-wedge tensor factor.

**Retain `eq:bw` and `eq:bw_ham` as statements of the relativistic Bisognano–Wichmann theorem under its appropriate hypotheses.** They must not be presented as conclusions of the lattice construction.

---

## 3.3 Section 3: Unsupported physical CTM identification

### A. Palmer transfer matrix is silently converted into the XX corner Hamiltonian

The decisive offending passage is associated with `eq:tp_restriction`:

```latex
T_u(V)\big|_{W_+} = e^{-u\Delta_p}
```

followed by

```latex
in the notation of \S\ref{sec:su11} this is $A_h$
```

This is precisely the physical identification the revised paper says it has not established.

The manuscript's later discussion explicitly states that the isotropic \(\lambda=1\) Jacobi problem differs from the planar Ising \(\lambda=0\) problem.

A row-transfer induced rotation, a physical corner-transfer induced rotation, and the chosen inhomogeneous XX one-particle Hamiltonian cannot be interchanged merely because they all have free-fermion descriptions.

Delete the asserted identification.

The equation

```latex
\begin{equation}\label{eq:ctm_from_cliff}
 B_h(u):=\Gamma(e^{-uA_h})
 =e^{-u\,d\Gamma(A_h)}.
\end{equation}
```

may survive, but explicitly as the definition and second-quantisation identity for the chosen fermionic boundary family.

### B. Unsupported norm convergence

```latex
$T_M\to T$ in norm
```

No common-space embeddings or proof are given. For finite-rank zero extensions, norm convergence to a noncompact infinite-volume transfer operator would be impossible.

A precise source theorem with the operators, embeddings, and topology specified is necessary. Otherwise delete the assertion.

### C. The Kyoto-school formula is not a general CTM theorem

The equation `eq:ctm_voa` states

```latex
A(u)=g(u)\,\tr_{V(\Lambda)}
 \!\bigl(\Phi(u)\,q^{-2\varrho}\bigr).
```

As written, the operator type is unclear: tracing over the proposed CTM Hilbert space normally produces a scalar or an object on remaining auxiliary indices, not automatically a corner operator on \(V(\Lambda)\).

Moreover,

```latex
it acts diagonally with eigenvalues in $(0,1)$ for
$|q|<1$, so the trace converges absolutely
```

is not a valid trace-class criterion. Eigenvalues lying in \((0,1)\) do not imply summability; multiplicities matter. For complex \(q\), the claimed positivity also requires further qualification.

The simplified affine-weight enumeration is likewise not a description of the full weight multiplicities of a general highest-weight module.

This entire subsection should be shortened to a historical discussion unless its operator formulas and convergence results are verified against precise model-specific references.

### D. The commutator relation is not used by the repaired theorem

Following `eq:grb`, the manuscript says:

```latex
Equation (\ref{eq:grb}) will be the engine of part
(ii) of the main theorem.
```

This is obsolete. Part (ii) of the revised theorem follows from the standard Gibbs representation, independently of any Yang–Baxter relation.

Delete this sentence.

---

## 3.4 Section 3.5: The type-III argument is circular and should be removed

**Source:** `\label{sec:trace_type}` and `\label{eq:longo_conv}`.

The manuscript candidly acknowledges:

```latex
we \emph{take} the Connes invariant to be the full half-line
```

and then concludes that the limit is a hyperfinite type-\(\mathrm{III}_1\) factor.

This is not a useful conditional theorem in the revised manuscript. It assumes the decisive classification invariant whose establishment would constitute the result.

There are additional defects:

1. An increasing family of matrix algebras does not determine a unique weak closure independently of the representation and limiting state.
2. The finite-dimensional Gibbs states are not shown to be compatible restrictions of one state.
3. The operators \(\Delta_N^{it}\) and \(\Delta^{it}\) in `eq:longo_conv` are not placed in a specified common representation.
4. Hyperfiniteness alone neither selects a state nor produces a cyclic separating vector for the proposed state.
5. Spectral ratios for one modular operator do not determine the Connes invariant, which is defined through a much stronger state-independent construction.
6. Convergence of normalized counting measures is not a classification theorem.

At fixed \(h>1\), the actual boundary Gibbs system established by `thm:main` and `thm:ctm_exists` is a type-I Gibbs system. The continuous-coordinate quasifree limit is a separate construction, whose factor type the manuscript does not calculate.

### Required disposition

Delete `eq:longo_conv` and the ensuing type-\(\mathrm{III}_1\) argument.

Retain `eq:ctm_state_N` only as a finite-dimensional illustration, followed by:

```latex
The von Neumann algebra generated by a limiting state
depends on the representation and on the limiting
correlations. Neither the finite-volume density-matrix
spectrum nor the densification of one-particle energies
determines its factor type.

In Section~\ref{sec:scaling} we instead construct a
common-space quasifree scaling limit and prove strong
convergence of its standard modular groups. No
classification of the limiting von Neumann algebra is
required for that result.
```

A type-\(\mathrm{III}_1\) classification can be pursued separately, but it is not needed to complete the revised paper.

---

## 3.5 Section 4: The physical Ising and elliptic identifications remain unproved

### A. The polarization table asserts an identification not established by Theorem 4.1

The text preceding `tab:palmer_modular` says

```latex
the spectral decomposition of the \textbf{one-particle modular operator}
```

and the table identifies

```latex
Transfer matrix $V$ &
One-particle modular op.\ $\Delta_p^{\mathrm{mod}}=e^{-\Delta_p}$
```

and

```latex
Largest eigenvalue of $V$ &
$\Delta_p=0$ (fixed point; $\Delta_p^{\mathrm{mod}}=1$)
```

This conflicts with the thermal CAR theorem and its scope remark.

For the XX problem at \(h>1\),

\[
\inf\operatorname{spec}A_h=D>0.
\]

There is no zero-energy one-particle eigenvector. The invariant Fock vacuum is a zero-particle vector. The standard modular operator also has fixed vectors arising from zero **energy differences**, not necessarily from zero one-particle energies.

Furthermore, a positive modular operator with spectrum above one does not “annihilate” the Fock vacuum in the operator-theoretic sense indicated by the table.

Delete `tab:palmer_modular`, or rewrite it explicitly as a comparison of abstract algebraic structures rather than a physical identification.

### B. The elliptic uniformization is internally inconsistent as typed

Compare `eq:sch`,

\[
s_1\frac{z+z^{-1}}2
+s_2\frac{\lambda+\lambda^{-1}}2=c_1c_2,
\]

with `eq:uni_ising`,

```latex
\lambda = k\,\operatorname{sn}^2(u,k),\qquad
z = k\,\operatorname{sn}(u-i\eta)\,
       \operatorname{sn}(u+i\eta).
```

At \(u=0\), for generic nonzero admissible \(\eta\),

\[
\lambda(0)=0,
\qquad
z(0)=k\,\operatorname{sn}(-i\eta)
          \operatorname{sn}(i\eta),
\]

where \(z(0)\) is generically finite and nonzero.

Thus the \(\lambda^{-1}\) term has a pole while the \(z\)-dependent term is finite. The displayed identity cannot hold generically as an identity in \(u\).

The sentence

```latex
Substituting (\ref{eq:uni_ising}) into (\ref{eq:sch}) ...
verifies the identity in $u$.
```

is therefore false for the supplied formulas.

This may be a transcription or convention error, but the manuscript must either supply the correct uniformization or remove the claim.

### C. Exchange symmetry is not modular conjugation

The subsection claims:

```latex
\lambda(u,\eta,k)
 = z(u+K', \eta+K'/2, k).
```

It then infers that this is a half-period involution.

There are several problems:

- The spectral equation `eq:sch` is not invariant under \(z\leftrightarrow\lambda\) at fixed unequal \(s_1,s_2\).
- The proposed shift changes \(\eta\), and therefore is not automatically an automorphism of a fixed spectral curve with fixed weights.
- A real shift by \(K'\) is not generally a half-period of the stated lattice \(2K\mathbb Z+2iK'\mathbb Z\).
- A holomorphic translation does not by itself implement an anti-unitary Tomita conjugation.

Delete the subsection **“Exchange symmetry as modular conjugation.”**

### D. Magnetization and determinants

The magnetization discussion is not required for any subsequent theorem. The precise definition of \(D(s)\), its sector action, and the determinant formula should be verified against the cited source.

A determinant representation is not, by itself, a proof that the corresponding object is the physical thermal CAR boundary state of `thm:car_corner`.

The strongest editorial option is to retain a short historical paragraph and remove the unneeded elliptic and determinant derivations.

---

## 3.6 Section 7: Hamiltonian limit is not equality with the finite-parameter CTM

**Source:** `\label{eq:pt_ham}` and the paragraph immediately following it.

The manuscript says:

```latex
$R_{n,n+1}=\mathbf{1}+u\,H_{n,n+1}+O(u^2)$,
so that $\exp(-uH_N)$ is the CTM at spectral parameter $u$
```

The conclusion does not follow from the premise.

A first-order expansion fixes an infinitesimal generator. It does not establish an exact finite-parameter exponential representation. There is also an unexplained sign change in the displayed comparison.

The repaired `thm:agreement` supplies the correct argument: a product formula in the Hamiltonian limit at fixed \(N\), followed by a distinct operator limit as \(N\to\infty\).

Replace this discussion by:

```latex
The weighted Hamiltonian (\ref{eq:pt_ham}) arises in
Hamiltonian-limit constructions of corner transfer
matrices. A first-order expansion of the local weights
determines an infinitesimal generator; it does not by
itself identify the finite-parameter corner with its
exponential. For the isotropic chain we give an explicit
nonnegative-weight product-limit construction in
Theorem~\ref{thm:agreement}.
```

Likewise remove the claim following `cor:aw_exact` that the full positive Hamiltonian is the Araki–Woods spectrum of `eq:aw_oscillator`.

---

## 3.7 Section 8: The kernel-scope remark makes a false universal inference

**Label:** `\label{rem:kernel_scope}`.

The remark correctly observes that the embedded lattice resolution of the identity has diagonal

\[
\sum_j|\psi_j^{(a)}(y)|^2=\frac1{2D}.
\]

It then concludes:

```latex
so the kernel has no pointwise limit and is a distribution
in two points.
```

This does not follow for general kernels.

The resolution of the identity is not the heat kernel. A spectral multiplier can suppress high modes strongly enough to permit pointwise convergence.

Indeed, the supplied coefficient formula is sufficient to establish local uniform convergence of the heat kernels for fixed positive heat time. For \(y\) in a fixed compact interval, the coefficient estimate gives a bound of the form

\[
|I_D\psi_{j,D}(y)|
\leq \exp(C_R\sqrt j),
\]

uniformly for small \(D\). The factor \(e^{-s(2j+1)}\) then supplies a summable majorant in the heat-kernel expansion.

The proposition itself is sound. The remark should be reduced to the distinction between what is proved and what is not proved.

```latex
Strong operator convergence alone does not imply
pointwise convergence of integral kernels. In particular,
the embedded identity has diagonal $1/(2D)$, so uniform
pointwise control cannot hold for all bounded spectral
multipliers. Additional decay or regularity of the
multiplier can yield stronger kernel convergence.
Proposition~\ref{prop:kernels} establishes the stated
operator and trace-norm topologies.
```

Delete the assertion that this already supplies a Wightman two-point function. No relativistic field net or Wightman reconstruction has been constructed.

---

## 3.8 Numerical claims are not independently reproducible

The manuscript contains several numerical remarks with precise tolerances but without the data, computational protocol, or code needed to reproduce them.

Particularly problematic are:

```latex
At every finite size the CTM spectrum is exactly
the free-fermion spectrum
```

and `rem:numeric`:

```latex
This verifies the second-quantised (Fock) structure,
i.e. the first equality of (\ref{eq:aw_exact})
```

A finite collection of numerical spectra cannot establish an exact operator identity, much less identify the operator with the specific infinite Jacobi model.

The numerical evidence should be separated from proof and should specify:

- precise vertex or face weights;
- boundary conditions and normalization;
- construction of the finite CTM;
- extraction and ordering of single-particle energies;
- treatment of zero eigenvalues and degeneracies;
- error metric and arithmetic precision;
- truncation and finite-size protocols.

The numerical claims are not required for the analytic theorems. They can be removed without weakening those results.

---

## 3.9 Conclusion still contains obsolete assertions

Although the beginning of the Conclusion is now accurate, the “Remaining questions” subsection reintroduces the overclaims.

### Item 1

```latex
The correspondence is exact for free fermions and for the Ising model
```

This contradicts the preceding conclusion and `rem:localization_scope`.

### Item 3

```latex
In the free-fermion case this is settled by
Corollary~\ref{cor:aw_exact} and Theorem~\ref{thm:agreement}
```

It is settled for the explicitly constructed Hamiltonian-limit data, not for an independently specified free-fermion Boltzmann corner.

Furthermore, the general physical boundary-data problem is not equivalent to gauge-invariant quasifreeness. The latter is a specialized criterion for the fermionic quadratic case.

### Item 4

```latex
The one-particle kernels converge as
distributions ... not pointwise
```

This must be qualified as discussed above.

The best replacement for the first two issues is:

```latex
The present results apply to specified quadratic fermionic
boundary Hamiltonians and to the XX Hamiltonian-limit
network constructed here. Identifying the corresponding
Gibbs state with the boundary state of an independently
specified planar Boltzmann model remains open. For
interacting boundary states, a quasifree covariance
criterion is generally unavailable.
```

---

# 4. Concrete type-(A) repair of Section 5

## 4.1 Mathematical diagnosis

**The entire existing Section 5 should be replaced, not patched sentence by sentence.**

The defect is not merely a missing factor of \(\beta\) or \(2\pi\). It is an identification of different operators on different Hilbert spaces.

The section currently asserts:

```latex
\boxed{
  \begin{aligned}
    e^{-u\bL}\big|_{u>0}
    &\;\xrightarrow{\;u=it\;}\;
    e^{-it\bL}\;=\;\Delta^{it}, \\
    \Delta^{it} &= e^{-2\pi i t\bK},
    \qquad \bL = 2\pi\bK,
  \end{aligned}}
```

This is incompatible with `thm:main` even in a two-dimensional example.

Let

\[
H_\partial=
\begin{pmatrix}
0&0\\
0&E
\end{pmatrix},
\qquad E>0.
\]

The boundary unitary has spectrum

\[
\operatorname{spec}e^{-i\beta tH_\partial}
=\{1,e^{-i\beta tE}\}.
\]

The standard modular unitary acts on a four-dimensional Hilbert space and has spectrum, including multiplicity,

\[
\operatorname{spec}\Delta_\beta^{it}
=\{1,1,e^{-i\beta tE},e^{i\beta tE}\}.
\]

No normalization of \(t\) turns the first operator into the second.

The signed spectrum is indispensable:

\[
J_\beta K_\beta J_\beta=-K_\beta.
\]

A nonzero positive \(H_\partial\) cannot satisfy the corresponding relation.

---

## 4.2 Other independent failures in the existing Section 5

Even apart from the boxed equation, the individual arguments do not survive the revision.

### Generator argument

```latex
N = \frac{\partial}{\partial u}
 = -i\,\frac{\partial}{\partial t}
 = -2\pi i\,\frac{\partial}{\partial\alpha}
 = 2\pi\bK
```

A chain rule between scalar parameters does not identify unbounded operators acting in different representations.

In fact, differentiating the boundary family gives

\[
\partial_u B(u)=-H_\partial B(u),
\]

whereas a modular automorphism has a commutator generator and its standard implementation has the signed energy-difference spectrum.

### Spectral argument

```latex
precisely the spectral decomposition of
$\Delta^{it}=e^{-2\pi it\bK}$
```

The boundary phases are single energy phases. Standard modular phases are energy-difference phases.

### Elliptic-period argument

The real and imaginary periods of an elliptic uniformization do not determine a modular KMS strip. Even ordinary KMS boundary values are not simple periodicity of unsymmetrized correlation functions.

### Analyticity argument

```latex
extends analytically to a neighbourhood of the imaginary axis
```

For unbounded \(H_\partial\), this is false as a general bounded-operator statement. The family \(e^{-zH_\partial}\) is bounded and norm-holomorphic on the open right half-plane. Its imaginary-axis values are obtained strongly.

Indeed, if \(H_\partial\) is unbounded above,

\[
\|e^{-\epsilon H_\partial}-\mathbf1\|=1
\]

for every \(\epsilon>0\). Thus even norm continuity at zero fails.

The statement

```latex
the weights are ratios of trigonometric functions analytic in
a strip $|\Im u|<\eta$ ...
the imaginary axis lies within it
```

also contains an elementary geometric error: the entire imaginary axis is not contained in a strip of bounded imaginary part.

Finally, finite particle number and finite energy expectation do not imply exponential spectral moments. They are not sufficient to justify the claimed continuation into the opposite half-plane.

### Reflection-positivity argument

The existence of some Euclidean realization of a unitary group does not identify that realization with a prescribed physical corner family.

A correct constructive realization is nevertheless available. It should use the positive and negative spectral subspaces of the **actual standard modular generator**, rather than an artificial direct sum of two copies of the boundary Fock space.

---

## 4.3 Exact deletion and retention schedule

### Within the current Section 5

| Source item | Action |
|---|---|
| `\label{sec:continuation}` | Retain section label. |
| `\label{eq:wick_bridge}` | **Delete.** The scalar identification \(u\leftrightarrow it\) has the wrong scope and normalization. |
| Unlabelled boxed CTM/modular identity immediately following `eq:wick_bridge` | **Delete in full.** |
| “Generators”, “Exponentials”, “Spectrum” paragraphs | Delete in full. |
| “The double periodicity” subsection | Delete in full. |
| `\label{sec:analyticity}` | Retain subsection label, replace contents. |
| All model-specific continuation paragraphs | Delete. |
| `\label{sec:refl_pos}` | Retain subsection label, replace contents. |
| Unlabelled Realization Theorem | Remove from the revised section; the construction below proves the needed realization directly. |
| Application to the CTM–modular bridge | Delete in full. |

**There is only one explicitly labelled equation in the supplied Section 5: `eq:wick_bridge`. It is removed. No existing labelled equation internal to Section 5 survives unchanged.**

### In the dependent Section 6 material

The following equations survive unchanged:

```latex
\label{eq:norm_conv}
\label{eq:two_sided_def}
\label{eq:ctm_from_delta}
\label{eq:thm_flow}
\label{eq:thm_wick}
\label{eq:wick_master}
\label{eq:kms_ctm}
```

The following are removed with the obsolete Euclidean-realization subsection:

```latex
\label{eq:eucl_prop}
\label{eq:rp_ineq}
\label{eq:er_propagator_ctm}
```

The old sum-of-squares argument is mathematically reusable, but it will appear in the corrected signed-spectrum realization with a new label.

The independent removal of the unsupported equidistance subsection also removes:

```latex
\label{eq:baxter_alpha}
\label{eq:aw_oscillator}
```

That last deletion is not logically necessary for the analytic-continuation repair itself, but it is necessary for the overall manuscript revision.

---

## 4.4 Exact replacement LaTeX for Section 5

The text below can replace the source from

```latex
\section{Analytic continuation and reflection positivity}
```

up to, but not including,

```latex
\section{The boundary semigroup and its standard modular group}
```

It uses only the existing packages and macros.

It retains a nontrivial reflection-positivity construction rather than simply deleting the subject from the paper.

```latex
\section{Analytic continuation and reflection positivity}
\label{sec:continuation}

The analytic continuation relevant to this paper is that
of a positive boundary semigroup. It must be distinguished
from the standard modular implementation of the associated
Gibbs state. The latter acts on a different Hilbert space
and has a generally signed generator.

\subsection{Holomorphic boundary semigroup}
\label{sec:analyticity}

Let $H_\partial\geq0$ be self-adjoint on a separable
Hilbert space $\mathcal F$, and suppose that
\[
 Z_\beta=\tr_{\mathcal F}e^{-\beta H_\partial}<\infty
\]
for some $\beta>0$. Put
\[
 B(z)=e^{-zH_\partial},
 \qquad \Re z>0.
\]
By the spectral theorem, $B$ is a contraction-valued,
norm-holomorphic function on the open right half-plane.
Its boundary values are understood in the strong operator
topology.

With modular time $t\in\R$, the continuation and standard
implementation take the form
\begin{equation}\label{eq:boundary_bridge}
 \boxed{
 \begin{aligned}
 V_\beta(t)
 &:=\operatorname*{s-lim}_{\epsilon\downarrow0}
 B(\epsilon+i\beta t)
 =e^{-i\beta tH_\partial},\\
 \Delta_\beta^{it}
 &=V_\beta(t)\otimes\overline{V_\beta(t)} .
 \end{aligned}}
\end{equation}
The first line acts on $\mathcal F$, while the second
acts on
$\operatorname{HS}(\mathcal F)
 \simeq\mathcal F\otimes\overline{\mathcal F}$.
The standard Gibbs representation and the proof of
(\ref{eq:boundary_bridge}) are given in
Theorem~\ref{thm:main}.

In particular, the signed standard modular generator is
\begin{equation}\label{eq:continuation_generator}
 K_\beta=-\log\Delta_\beta
 =\beta\bigl(H_\partial\otimes\mathbf1
 -\mathbf1\otimes\overline{H_\partial}\bigr).
\end{equation}
If $H_\partial e_j=E_je_j$, its eigenvalues on the
matrix units $E_{jk}=|e_j\rangle\langle e_k|$ are
$\beta(E_j-E_k)$. The boundary energies and the standard
modular energies therefore have different spectral
interpretations.

The continuation in (\ref{eq:boundary_bridge}) does not
require a bounded-operator holomorphic extension through
the imaginary axis. In general such an extension does not
exist for unbounded $H_\partial$.

For a boundary family
$A_H(u)=\tau(u)e^{-uH_\partial}$ as in
Definition~\ref{def:ctm}, the preceding argument applies
to the normalized family $A_H(u)/\tau(u)$. Analyticity of
the scalar normalization $\tau$ is a separate question.
An independent identification is also required before
$A_H$ can be interpreted as a specified physical
Boltzmann corner.

\subsection{Modular time and the KMS strip}

We use the convention
\[
 \sigma_t^\beta(X)
 =e^{-i\beta tH_\partial}X e^{i\beta tH_\partial}.
\]
For the Gibbs state
$\omega_\beta(X)=Z_\beta^{-1}
 \tr(e^{-\beta H_\partial}X)$,
the modular correlation functions have the KMS boundary
values
\begin{equation}\label{eq:continuation_kms}
 \begin{aligned}
 F_{XY}(t)&=\omega_\beta(X\sigma_t^\beta(Y)),\\
 F_{XY}(t-i)&=\omega_\beta(\sigma_t^\beta(Y)X).
 \end{aligned}
\end{equation}
Here $F_{XY}$ is bounded and continuous on the closed
strip $-1\leq\Im z\leq0$ and holomorphic in its interior.
This is the modular KMS condition in the convention of
Section~\ref{sec:tt}; a direct finite-dimensional trace
calculation is given in Lemma~\ref{lem:kms}.

The strip has width one in modular time. For the
unscaled boundary flow
$\alpha_s=\Ad(e^{-isH_\partial})$, the corresponding
strip has width $\beta$. The KMS condition relates
correlation functions with opposite operator orderings;
it is not ordinary periodicity of an arbitrary
unsymmetrized correlation function.

No relation between this strip and the periods of a
lattice spectral curve is assumed. In particular, no
Lorentz-boost normalization is inferred from the
boundary semigroup.

\subsection{A reflection-positive realization of the
standard modular group}
\label{sec:refl_pos}

We give an explicit reflection-positive circle kernel
for the standard modular group. This is an abstract
Euclidean realization of the Gibbs modular data, not
an identification with a physical lattice rotation.
The construction is related to the general circle
reflection-positivity framework of
Neeb and \'Olafsson~\cite{NeebOlafsson14}.

Work on the standard Hilbert space
$\mathcal H_\beta=\operatorname{HS}(\mathcal F)$
with the modular generator $K_\beta$ of
(\ref{eq:continuation_generator}). Let
\[
 \mathcal E_0=\ker K_\beta,\qquad
 \mathcal E_\pm=
 \mathbf1_{\R_\pm\setminus\{0\}}(K_\beta)\mathcal H_\beta,
 \qquad
 D=K_\beta|_{\mathcal E_+}.
\]
Thus $D$ is positive and injective on $\mathcal E_+$.

Choose an energy eigenbasis of $H_\partial$ and define
the linear unitary
$W:\mathcal E_+\to\mathcal E_-$ by
\[
 WE_{jk}=E_{kj}
 \qquad(E_j>E_k).
\]
It satisfies
\[
 K_\beta W=-WD.
\]
The map $W$ is a linear identification of the two
spectral subspaces; it is not the anti-unitary modular
conjugation.

Under the resulting decomposition
$\mathcal H_\beta\simeq
 \mathcal E_0\oplus\mathcal E_+\oplus\mathcal E_+$,
one has
\begin{equation}\label{eq:rp_modular_decomposition}
 K_\beta\simeq0\oplus D\oplus(-D),
 \qquad
 \Delta_\beta^{it}\simeq
 \mathbf1\oplus e^{-itD}\oplus e^{itD}.
\end{equation}

Put $\mathcal E=\mathcal E_0\oplus\mathcal E_+$.
On the circle $\mathbb T_1=\R/\Z$ define the
operator-valued function
\begin{equation}\label{eq:rp_circle_kernel}
 \Phi(s)=
 \mathbf1_{\mathcal E_0}
 \oplus\bigl(e^{-sD}+e^{-(1-s)D}\bigr),
 \qquad 0\leq s\leq1,
\end{equation}
with periodic extension. The function is strongly
continuous and satisfies $\Phi(1-s)=\Phi(s)$.

To verify positive definiteness on the circle, note that
for every $\lambda>0$ and $n\in\Z$,
\[
 \int_0^1
 \bigl(e^{-s\lambda}+e^{-(1-s)\lambda}\bigr)
 e^{-2\pi ins}\,ds
 =
 \frac{2\lambda(1-e^{-\lambda})}
      {\lambda^2+4\pi^2n^2}
 \geq0.
\]
The spectral theorem and the constant zero-mode block
therefore give a positive-definite operator-valued
function on $\mathbb T_1$.

For $0<s_i<1/2$ and
$c_i=c_i^0\oplus c_i^+\in\mathcal E$, one has
\begin{equation}\label{eq:rp_standard}
 \begin{aligned}
 &\sum_{i,j}\langle c_i,\Phi(s_i+s_j)c_j\rangle\\
 &\quad=
 \left\|\sum_i c_i^0\right\|^2
 +\left\|\sum_i e^{-s_iD}c_i^+\right\|^2\\
 &\qquad\quad+
 \left\|\sum_i e^{-(1/2-s_i)D}c_i^+\right\|^2
 \geq0 .
 \end{aligned}
\end{equation}
Thus $\Phi$ is reflection positive with respect to
$s\mapsto-s$ on $\mathbb T_1$.

For completeness, the corresponding OS Hilbert space
can be identified explicitly with the standard modular
Hilbert space. On the formal positive-time kernel vectors
define
\[
 \mathcal W_s(c^0\oplus c^+)
 =
 c^0\oplus e^{-sD}c^+
 \oplus e^{-(1/2-s)D}c^+,
 \qquad 0<s<1/2.
\]
Equation~(\ref{eq:rp_standard}) says exactly that this
map is isometric after quotienting by the null space of
the reflection-positive form.

Its range has dense linear span. Indeed, the zero-mode
block is obtained directly. On the other two blocks,
restrict first to a spectral interval
$[\epsilon,L]\subset(0,\infty)$ of $D$.
For any two distinct $s,t\in(0,1/2)$, the matrix
\[
 \begin{pmatrix}
 e^{-s\lambda} & e^{-t\lambda}\\
 e^{-(1/2-s)\lambda} & e^{-(1/2-t)\lambda}
 \end{pmatrix}
\]
has nonzero determinant for $\lambda>0$.
Its inverse is uniformly bounded on $[\epsilon,L]$.
Functional calculus therefore gives both copies of
$\mathbf1_{[\epsilon,L]}(D)\mathcal E_+$ in the linear
span of the kernel vectors. Letting $\epsilon\downarrow0$
and $L\uparrow\infty$ proves density because $\ker D=0$.

The OS completion is consequently unitarily equivalent
to $\mathcal H_\beta$. Under this identification the
local Euclidean translations satisfy
\[
 \mathcal W_{s+r}c=e^{-rK_\beta}\mathcal W_sc,
 \qquad 0<s,s+r<1/2,
\]
where the exponential is understood on the indicated
kernel vectors. Its unitary continuation is
\begin{equation}\label{eq:rp_continuation}
 e^{-itK_\beta}=\Delta_\beta^{it}.
\end{equation}

The separate zero-mode block is essential: the standard
modular generator generally has a nontrivial kernel,
including every diagonal energy matrix unit.

This construction establishes reflection positivity
for a Euclidean realization of the standard Gibbs modular
group. Its positive spectral operator $D$ consists of
positive modular energy differences. In general it is not
the boundary Hamiltonian $H_\partial$, and the circle
kernel (\ref{eq:rp_circle_kernel}) is not a physical CTM.
Identifying such a kernel with an independently specified
Euclidean lattice system requires further model-dependent
information.
```

### Why this replacement is valid

The construction makes the essential distinction between two continuations.

The first is the bounded boundary-semigroup continuation,

\[
e^{-zH_\partial}
\longrightarrow e^{-i\beta tH_\partial}.
\]

The second uses the signed generator on the correct standard Hilbert space,

\[
e^{-rK_\beta}
\longrightarrow e^{-itK_\beta}.
\]

The latter is defined on the specified positive-time kernel vectors, not claimed to be a globally bounded contraction semigroup.

The reflection-positive kernel is built from the **positive spectral part of the standard modular generator**:

\[
D=\left.K_\beta\right|_{\mathcal E_+}.
\]

This resolves all three failures of the former `lem:er`:

- it uses the correct energy-difference spectrum;
- it reconstructs the correct standard Hilbert space;
- it handles the zero-mode subspace separately and exactly once.

It also establishes the circle positive-definiteness condition, not just the positive-time sum-of-squares condition.

The new result is constructive and does not rely on the false assertion that the physical CTM is the resulting Euclidean propagator.

---

# 5. Mandatory companion edits to Section 6

Replacing Section 5 alone is insufficient because Section 6 currently reintroduces the retracted argument.

## 5.1 Retain Theorem `thm:main` unchanged

No alterations to the theorem statement or proof are necessary.

The boxed equation `eq:wick_master` is the controlling identity for the manuscript.

## 5.2 Replace the introductory paragraph of the KMS subsection

Delete:

```latex
The state defined by the CTM is a thermal state with
respect to the boost already at the level of the finite lattice;
this is the lattice counterpart of the Bisognano--Wichmann
statement ...
```

Replace with:

```latex
The Gibbs density constructed from a finite-dimensional
boundary Hamiltonian satisfies a finite-temperature KMS
condition. We record the direct trace calculation to fix
the time and sign conventions. No identification of the
boundary dynamics with a Lorentz boost is required.
```

In the lemma, rename “corner (boost) flow” to “boundary flow.”

The calculation `eq:kms_ctm` survives.

## 5.3 Replace the paragraph following Lemma `lem:kms`

Delete the paragraph beginning

```latex
By (\ref{eq:thm_flow}) the flow acts on transfer matrices as
```

through

```latex
inverse temperature $2\pi$ with respect to the boost.
```

Replace with:

```latex
The modular flow is the rescaled boundary flow
$\sigma_t^\beta=\alpha_{\beta t}$.
In particular, every bounded spectral function of
$H_\partial$, including $B(u)$, is fixed by this flow.
The KMS condition concerns the analytic continuation
of correlation functions and the interchange of operator
orderings. It does not imply translation of a separate
lattice spectral parameter.
```

## 5.4 Delete the old constructive Euclidean realization subsection

Delete from

```latex
\subsection{Constructive Euclidean realization}
```

up to, but not including,

```latex
\subsection{Equidistant spectrum and the Araki--Woods form}
```

This removes:

- `lem:er`;
- `eq:eucl_prop`;
- `eq:rp_ineq`;
- `eq:er_propagator_ctm`;
- the associated numerical-verification remark.

The replacement Section 5 now contains the correct constructive realization.

## 5.5 Delete the obsolete equidistance subsection

Delete from

```latex
\subsection{Equidistant spectrum and the Araki--Woods form}
```

through the end of Section 6.

This removes:

- `lem:equidist`;
- `eq:baxter_alpha`;
- `rem:aw`;
- `eq:aw_oscillator`;
- its associated numerical remark.

Replace it with a brief transition:

```latex
\subsection{The spectral problem for the chosen boundary
Hamiltonian}

The preceding modular statements require no equidistance
hypothesis. For the particular isotropic free-fermion
boundary Hamiltonian studied below, an equally spaced
one-particle spectrum follows from an explicit
$\mathfrak{su}(1,1)$ conjugacy.

The many-body boundary spectrum consists of fermionic
occupation-number sums, while the standard modular
spectrum is obtained from differences of boundary
energies. These three spectra must be distinguished.
```

The opening paragraph of Section 7 must then be rewritten to remove its reference to `lem:equidist`.

---

# 6. What remains of the paper after these repairs?

The manuscript still has a coherent and substantial mathematical content. It can accurately claim the following chain of results.

### A. Exact one-particle problem

For \(h>1\),

\[
A_h=2hK_0+K_++K_-
\]

has the exact unitary diagonalisation

\[
A_h=2D\,U(-\theta_h)K_0U(\theta_h),
\qquad
D=\sqrt{h^2-1}.
\]

The eigenvalues are \((2j+1)D\), with explicit Meixner-mode eigenfunctions and an exact energy–mean-position relation.

### B. Positive fermionic boundary Hamiltonian

The operator

\[
H_\partial=d\Gamma(A_h)
\]

has a finite Gibbs partition function for every \(\beta>0\).

### C. Exact standard modular data

The boundary Gibbs state has standard modular operator

\[
\Delta_\beta
=\rho_\beta\otimes\overline{\rho_\beta}^{-1},
\]

and signed standard generator

\[
K_\beta
=\beta(H_\partial\otimes1-1\otimes\overline{H_\partial}).
\]

Its equivalent quasifree realization has reciprocal one-particle modular data.

### D. Correct analytic continuation

The normalized positive boundary semigroup gives one unitary factor via its strong imaginary-axis boundary values:

\[
\boxed{
\begin{aligned}
V_\beta(t)
&=\operatorname*{s-lim}_{\epsilon\downarrow0}
e^{-(\epsilon+i\beta t)H_\partial},\\
\Delta_\beta^{it}
&=V_\beta(t)\otimes\overline{V_\beta(t)}.
\end{aligned}}
\]

A separate reflection-positive realization can be constructed from the signed modular spectral decomposition.

### E. Two genuinely distinct scaling limits

In the apex coordinate,

\[
\frac{A_h}{D}
\longrightarrow
-2\frac{d}{dy}\left(y\frac{d}{dy}\right)+\frac y2
\]

in generalized norm-resolvent sense.

In the physical coordinate,

\[
T_a\longrightarrow M_{\mu Y}
\]

in strong-resolvent sense, with convergence of the associated quasifree covariances, states, and standard modular groups.

### F. A physical identification criterion, not a presumed physical identification

A specified finite faithful gauge-invariant quasifree boundary state agrees with the proposed Gibbs state precisely when its covariance agrees with the Fermi–Dirac covariance.

The XX Hamiltonian-limit construction provides an explicit nonnegative-weight network realizing the prescribed boundary dynamics.

This is a coherent paper. None of these mathematical contributions requires an asserted equality between the CTM and a relativistic boost generator.

---

# 7. Ranked list of remaining blockers

The following ranking is by mathematical severity and dependency, rather than manuscript order.

| Rank | Severity | Blocker | Required action |
|---:|---|---|---|
| **1** | **Fatal** | Section 5 still equates the positive boundary Hamiltonian with the signed standard modular generator. | Replace the entire section with the type-(A) repair supplied above. |
| **2** | **Fatal** | `lem:er` reconstructs the wrong Hilbert space and wrong spectrum, and fails cyclicity at zero energy. | Delete the old subsection; use the signed spectral reflection-positive realization. |
| **3** | **Fatal** | The Introduction, Sections 3–4 and parts of the Conclusion still claim a proved planar Ising/CTM/wedge correspondence that the repaired theorems explicitly disclaim. | Remove the physical identifications and consistently restrict claims to the specified boundary Gibbs model. |
| **4** | **Major mathematical error** | `lem:su11_dom` falsely asserts invariance of finite support under \(U(t)\); `thm:su11` relies on that claim and is false for negative \(A\). | Move the existing Hardy-space argument to Section 7, use the invariant analytic domain, restrict to \(A>2|B|\), and correct the conjugation sign. |
| **5** | **Major mathematical error** | `lem:equidist` and `rem:aw` confuse quantized exponents, simple equidistance, fermionic many-body spectra, and standard modular spectra. | Delete the unsupported general lemma and oscillator interpretation; retain the exact XX one-particle calculation. |
| **6** | **Major mathematical error** | Section 4's elliptic uniformization is internally inconsistent as typed, and the half-period argument does not establish modular conjugation. | Correct against the primary source or excise the elliptic and exchange-symmetry argument. |
| **7** | **Major conceptual error** | Section 3.5 assumes the decisive Connes invariant, lacks a defined common representation for modular convergence, and suggests a type-\(\mathrm{III}_1\) result not proved by the scaling limit. | Remove the circular classification discussion and `eq:longo_conv`. |
| **8** | **Major consistency error** | Section 2 uses the wrong KMS strip for its chosen conventions; Section 6 asserts spectral-parameter translation and ordinary thermal periodicity. | Standardize the lower-strip convention; delete the translation and periodicity claims. |
| **9** | **Substantive local error** | `cor:pt13` claims universal alternating signs for excited modes, confuses amplitude and probability decay, and equates mean position with decay length. | Use the explicit Meixner coefficient formula and correct the three interpretations. |
| **10** | **Substantive provenance error** | Sections 3 and 7 infer exact finite-parameter CTM identities from transfer-matrix analogies or first-order Hamiltonian limits. | Retain only the explicit product-limit construction proved in `thm:agreement`; make all independent physical CTM identifications conditional. |
| **11** | **Moderate mathematical error** | `rem:kernel_scope` incorrectly infers nonexistence of pointwise kernel limits from divergence of the identity kernel. | Restrict the claim to the actual convergence topologies proved, or add an explicit heat-kernel convergence argument. |
| **12** | **Moderate scope and terminology** | `cor:aw_exact`, `cor:disorder`, and `lem:su11_rep` require representation terminology, parameter-range, and finite-chain normalization corrections. | Apply the local edits above; distinguish fermionic Araki–Wyss from bosonic Araki–Woods terminology. |
| **13** | **Editorial and reproducibility** | Exact numerical claims, unsupported historical formulas, obsolete internal references, and revision-language remnants remain. | Supply reproducible computational details or remove numerical claims; audit citations and cross-references after excision. |

**Final judgment:** The previous three type-(A) repairs should be retained. The residual Section 5 contradiction has a complete constructive repair that preserves reflection positivity without resurrecting the retracted physical identification. The main obstacle to publication is now that substantial portions of the surrounding manuscript still describe a stronger—and in places demonstrably false—paper than the repaired theorems actually establish. Once those portions and the independent Section 7 errors are corrected, the manuscript will have a mathematically defensible central argument.
