# OpenRouter batch referee pass

model: openai/gpt-6.3-astra
effort: high
paper: CTM_Modular_Paper.tex

## Review

# Referee report — current revision

**Recommendation: revise before acceptance.** The new Section 10 is mathematically substantive. Its principal operator-theoretic conclusions survive scrutiny, including the signed covariance, the elliptic normalization, the two independent routes to the continuum covariance, and the phase of the fermionic modular conjugation.

There is, however, an actual error in the displayed finite-cylinder transfer calculation in Lemma `lem:ising_diagonal_row`. The calculation uses the wrong seam kernel when moving a Jordan–Wigner string through the transfer matrix. This is important because that lemma is the only bridge from the independently specified planar Boltzmann model to the subsequent operator calculation. I give a direct repair below. The repair preserves the stated physical theorem.

The other conspicuous defect is editorial but substantive: **the abstract, introduction, and conclusion still explicitly deny results now asserted and established in Section 10.** These passages must be rewritten, not merely supplemented by the new section.

I do **not** find a remaining major mathematical blocker to the two new theorems in their stated, appropriately delimited scope, once the repairs below are made. In particular, I do not find a missing identification of the XX Jacobi operator with the Ising operator to be a blocker: Section 10 expressly excludes that identification. It would become a blocker if the manuscript were to claim it.

This report is based on inspection of the supplied source and mathematical verification, not on a TeX compilation or an independent bibliographic database audit.

---

# 1. Status register for every numbered mathematical claim

I use the following classifications:

- **PROVED:** the supplied argument establishes the claim, allowing standard results of the indicated kind.
- **ASSUMED:** a genuinely external mathematical or physical input, not established in the manuscript.
- **GAP:** an incorrect or missing inference in the supplied proof. A GAP need not be a major blocker if a local repair establishes the same claim.
- **WEAK:** the result is credible and the argument essentially sufficient, but some domain, convention, scope, or justification should be made explicit.

Statuses in this register concern the manuscript **as submitted**, before my proposed changes.

## 1.1 Sections 1–6

There are no numbered lemmas, propositions, corollaries, or theorems in Sections 1–3 or 5.

| Number and label | Status | Finding |
|---|---|---|
| Theorem 4.1 `thm:car_corner` | **PROVED** | The localization isometry, generic position, one-particle Tomita graph, fermionic reversal conjugation, and Gibbs equivalence are correctly derived. |
| Theorem 6.1 `thm:main` | **PROVED** | The Hilbert–Schmidt realization gives the correct tensor-product modular operator and signed generator. The imaginary-axis convergence is correctly strong, not norm convergence. |
| Lemma 6.4 `lem:kms` | **PROVED** | The lower-strip KMS sign and the factor \(u\) are correct. |

These results are compatible with the new self-dual CAR convention. Section 10 uses a different one-particle coordinate system, not a different modular convention.

## 1.2 Section 7

| Number and label | Status | Finding |
|---|---|---|
| Lemma 7.1 `lem:su11_dom` | **PROVED** | Weighted-shift domains, Carleman essential self-adjointness, Hardy realization and invariant holomorphic domain are valid. |
| Lemma 7.2 `lem:su11_rep` | **PROVED** | The commutators, Casimir and isotropic Jacobi coefficients agree with the finite-chain calculation in Theorem 9.3. |
| Theorem 7.3 `thm:su11` | **PROVED** | Both conjugation signs are correct. Equality on the finite-support core suffices for equality of the self-adjoint closures. |
| Corollary 7.4 `cor:pt13` | **PROVED** | The Meixner coefficients, normalization, alternating phases, decay lengths and position expectation follow from the Hardy formula. |
| Corollary 7.6 `cor:disorder` | **PROVED** | The affine shift, zero mode and spectrum are correct. The preceding modulus argument is also valid for \(|h|<1\). |
| Corollary 7.8 `cor:aw_exact` | **PROVED** | The number-preserving Fock diagonalization and the modular consequence are valid for the specified \(A_h\). A later cross-reference in Section 10 overstates its applicability to the Ising operator. |

The notation \(K_+\) acquired a second meaning in Section 10. That does not invalidate Section 7, but it should be explicitly localized.

## 1.3 Section 8

| Number and label | Status | Finding |
|---|---|---|
| Theorem 8.1 `thm:scaling` | **PROVED** | The Friedrichs endpoint treatment, fixed-mode convergence and generalized norm-resolvent argument are correct. |
| Corollary 8.3 `cor:rindler` | **PROVED** | This is an exact energy–mean-position identity, not a continuum boost identification. Its existing qualification is essential. |
| Corollary 8.4 `cor:densify` | **PROVED** | Midpoint Riemann-sum convergence and fixed-window counting are correct. |
| Theorem 8.5 `thm:constructive` | **PROVED** | The graph approximation, strong-resolvent limit, covariance convergence and common doubled-Fock modular convergence are valid. |
| Proposition 8.7 `prop:kernels` | **PROVED** | The trace-norm argument and local uniform heat-kernel bound are sufficient. |

The insertion of Section 10 makes the distinction between the two previously constructed limits and the new Majorana limit even more important. Section 8 is not a relativistic scaling theorem.

## 1.4 Section 9

| Number and label | Status | Finding |
|---|---|---|
| Theorem 9.2 `thm:ctm_exists` | **PROVED** | The scalar-normalized semigroup statement and convergent fermionic partition product are correct. |
| Theorem 9.3 `thm:agreement` | **PROVED** | All three parts are established. In particular, the fixed-index eigenvalue convergence is supported by a genuine compactness/min–max argument, not incorrectly inferred from strong-resolvent convergence alone. |

The condition that the physical state be faithful, gauge-invariant and quasifree in part (i) is a **hypothesis**, not something proved for arbitrary Boltzmann networks. That is correctly stated.

## 1.5 New Section 10

| Number and label | Status | Finding |
|---|---|---|
| Theorem 10.1 `thm:physical_ising_corner` | **GAP** | The operator and spectral portions are proved. The physical identification inherits the finite-cylinder kernel error in Lemma 10.2. Repairable without changing the theorem's substantive conclusion. |
| Lemma 10.2 `lem:ising_diagonal_row` | **GAP** | The displayed kernel calculation incorrectly retains \({\cal T}_+\) after moving a string through the seam. The final intertwiners and Fourier symbol are nevertheless correct. Explicit repair in §3 below. |
| Lemma 10.3 `lem:ising_corner_spectrum` | **WEAK** | The spectrum and self-adjointness are correct. The adjoint-domain argument should explicitly rule out a larger maximal domain. The description of left-half reflection should also be corrected. |
| Lemma 10.4 `lem:ising_exact_covariance` | **PROVED** | The Hardy decomposition, including the crucial \(-i\operatorname{sech}\) complementary block, is correct. |
| Theorem 10.6 `thm:massive_majorana_wedge` | **PROVED** | Parts (a)–(e) follow for the specified polarized lattice family. Attribution to the physical Ising model depends on repairing Lemma 10.2. |
| Lemma 10.7 `lem:majorana_joint_scaling` | **PROVED** | The logarithmic Dirac domain, common-coordinate strong-resolvent convergence, polarization convergence and reduction assertions are valid. |
| Lemma 10.8 `lem:majorana_mass_shell` | **PROVED** | The spinor normalization, coisometry, rapidity generator and antiunitary phase all check. |
| Lemma 10.9 `lem:majorana_polarized_tomita` | **PROVED** | The one-particle polar decomposition and Fock reversal are correct. The separation argument can be sharpened by one sentence. |
| Lemma 10.10 `lem:majorana_standardness` | **PROVED** | The complementary compression argument correctly proves dense range. |
| Lemma 10.11 `lem:majorana_lattice_conjugation` | **PROVED** | The off-diagonal block determines the phase \(-i\tau_k\), and the Klein twist is correctly recovered. |

**Count:** 26 numbered mathematical claims: 23 PROVED, 1 WEAK, 2 GAP, and no numbered claim that is merely ASSUMED. External inputs are identified separately below.

---

# 2. Section 10: verification hypotheses (I)–(IV)

The manuscript is right to isolate these four steps. They are not automatic consequences of equidistant corner spectra or generic quasifree modular theory.

The actual logical dependencies are:

\[
\begin{array}{ccccc}
\text{Boltzmann kernel}
&\xrightarrow{\mathrm{(I)}}&
P_k
&\xrightarrow{\mathrm{(II)}}&
S_{R,k}=(1+e^{-4K(k')L_{R,k}})^{-1}
\\[2mm]
&&\downarrow\mathrm{(III)}
&&\downarrow\mathrm{(III)}
\\[2mm]
&&P
&\longrightarrow&
S_R=(1+e^{-2\pi K_R})^{-1}.
\end{array}
\]

The complementary block in (II), together with the standardness and Tomita lemmas, is needed for (IV).

| Verification step | Assigned result | Actual status |
|---|---|---|
| (I) Physical coefficient and polarization | Lemma 10.2 | **GAP**, locally repairable |
| (II) Exact compression, including complementary block | Lemma 10.4, using Lemma 10.3 | **PROVED**, subject to a minor domain clarification in Lemma 10.3 |
| (III) Joint spatial scaling | Lemma 10.7 | **PROVED** |
| (IV) Physical antiunitaries and phases | Lemmas 10.9–10.11 and final proof of Theorem 10.6(e) | **PROVED** |

One distinction should be made more explicitly. Verification (I) establishes the physical **row polarization**. The identification of the weighted difference operator as the **signed logarithm of the compressed row state** is completed only by (II). There is no independent derivation here of an individual corner transfer matrix as an exponential family.

That is consistent with Theorem 10.1, which concerns the product of the four corners.

---

# 3. The main proof defect: the finite-cylinder intertwiner calculation

## 3.1 Lemma `lem:ising_diagonal_row` — erroneous intermediate kernel

The offending passage is:

```latex
Away from the seam, put $F={\cal T}_+(t^{<j},s)$.  The kernels of
${\cal T}_+A_j$ and ${\cal T}_+F_j$ are respectively
\[
 s_je^{2\kappa t_{j-1}s_j}F,\qquad
 is_je^{-2\kappa t_js_j}F .
\]
```

This is false for the stated periodic kernel.

Even if \(j\) is not adjacent to the seam, the string running from site 1 through site \(j-1\) flips \(s_1\). Moving this string from the input to the output changes the sign of the seam interaction \(b\kappa t_Ms_1\).

For \(2\leq j\leq M\), the correct identity is

\[
 {\cal T}_b(t,s^{<j})
 =
 e^{2\kappa t_{j-1}s_j}
 {\cal T}_{-b}(t^{<j},s),
\]

not the corresponding identity with \({\cal T}_b\) on both sides.

Indeed, comparing the exponents shows that the omitted factor in the submitted calculation is

\[
 \exp(-2b\kappa t_Ms_1).
\]

It is not an irrelevant scalar.

The subsequent sentence

```latex
Likewise, relative to ${\cal T}_+(t,s^{\leq j})$, the two terms
in $(A_j-iF_j){\cal T}_+$ combine to
```

has the same defect.

### Judgment

**Only the proof must change.** The final sector-combined intertwiner identities are correct. The manuscript has already introduced precisely the two-seam construction needed to prove them; it simply fails to use that construction consistently in the displayed verification.

## 3.2 Type-(A) repair: exact replacement calculation

Replace the passage beginning

```latex
For completeness, denote a flip of the spins strictly before $j$
```

and ending

```latex
$F_0=-F_M$ and $A_{M+1}=-A_1$, as asserted.
```

by:

```latex
For completeness, denote a flip of the spins strictly before
$j$ by a superscript $<j$, and a flip through $j$ by
$\leq j$.  Work first on an input vector of spin-flip
parity $p\in\{+1,-1\}$.  Since $A_j$ and $F_j$ change
parity, the transfer kernel to their left is
${\cal T}_{-p}$ and the one to their right is
${\cal T}_p$.

For $2\leq j\leq M$, direct comparison of the exponents
in \eqref{eq:ising_diagonal_transfer_kernel} gives
\begin{align*}
 {\cal T}_{-p}(t,s^{<j})
 &=e^{2\kappa t_{j-1}s_j}
       {\cal T}_p(t^{<j},s),\\
 {\cal T}_{-p}(t,s^{\leq j})
 &=e^{-2\kappa t_js_j}
       {\cal T}_p(t^{<j},s).
\end{align*}
The change of seam sign is essential, since the input
string flips $s_1$.  Using
$Y_j|s\rangle=i s_j|s^{\{j\}}\rangle$ gives
\begin{align*}
 &[{\cal T}_{-p}(A_j+iF_j)](t,s)\\
 &\quad=s_j\left(e^{2\kappa t_{j-1}s_j}
              -e^{-2\kappa t_js_j}\right)
                   {\cal T}_p(t^{<j},s)\\
 &\quad=d(t_{j-1}+t_j){\cal T}_p(t^{<j},s)\\
 &\quad=[d(A_j+iF_{j-1}){\cal T}_p](t,s).
\end{align*}
Similarly, for $1\leq j<M$,
\begin{align*}
 &[(A_j-iF_j){\cal T}_p](t,s)\\
 &\quad=t_j\left(e^{2\kappa t_js_j}
                -e^{-2\kappa t_js_{j+1}}\right)
                    {\cal T}_{-p}(t,s^{\leq j})\\
 &\quad=d(s_j+s_{j+1})
                    {\cal T}_{-p}(t,s^{\leq j})\\
 &\quad=[d{\cal T}_{-p}(A_{j+1}-iF_j)](t,s).
\end{align*}

At the two exceptional indices the direct kernel
calculations are
\begin{align*}
 [{\cal T}_{-p}(A_1+iF_1)](t,s)
     &=d(t_1-p t_M){\cal T}_p(t,s),\\
 [(A_M-iF_M){\cal T}_p](t,s)
     &=d(s_M+p s_1){\cal T}_{-p}(t,-s).
\end{align*}
On an input vector $\varphi$ with
$\varphi(-s)=p\varphi(s)$, the first expression acts
as $d(A_1-iF_M){\cal T}_p$, and the second acts as
$d{\cal T}_{-p}(-A_1-iF_M)$.  In the latter calculation
one uses the change of summation variable $s\mapsto-s$
in the term containing $s_1$.
Thus the endpoint rules are
$F_0=-F_M$ and $A_{M+1}=-A_1$.
Combining the two input parities gives
\eqref{eq:ising_transfer_intertwiner_one} and
\eqref{eq:ising_transfer_intertwiner_two}.
```

This supplies the missing finite-volume algebra rather than assuming the desired polarization.

---

# 4. The remainder of the physical Ising calculation

## 4.1 Fourier symbol: correct

The two Fourier equations in Lemma 10.2 are

```latex
M(q)\binom{1}{i}=d\binom{1}{iz},\qquad
M(q)\binom{1}{-iz}=\frac{z}{d}\binom{1}{-i}.
```

With \(z=e^{iq}\), the resulting matrix is

\[
 M(q)=\frac{z}{d(1+z)}
 \begin{pmatrix}
 1+k&i(1-kz^{-1})\\
 -i(1-kz)&1+k
 \end{pmatrix},
 \qquad k=d^2.
\]

This is exactly `eq:ising_transfer_symbol`, since

\[
 \frac{z}{1+z}=\frac{e^{iq/2}}{2\cos(q/2)}.
\]

Both equations check by direct multiplication. The exclusion of \(z=-1\) is valid for even \(M\) and antiperiodic momenta.

In particular,

\[
 k=\sinh^2(2\kappa)
\]

is correctly obtained. Replacing it by \(\sinh(2\kappa)\) would change the physical identification.

The identity

\[
 (1+k)^2-|1-ke^{-iq}|^2=4k\cos^2(q/2)
\]

is also correct, and leads to the claimed contraction and expansion eigenvalues of \(M^*M\).

### Terminological defect

The lemma states:

```latex
exhibit the diagonal transfer matrix as a Bogoliubov automorphism of the
Majorana algebra
```

The positive transfer matrix is not unitary. Its conjugation preserves the complex Clifford bilinear relations, but is not in general a \(C^*\)-algebra \(*\)-automorphism.

**The descriptive claim must change; the operator calculation does not.**

Replace the quoted phrase by:

```latex
exhibit the diagonal transfer matrix as an invertible
implementer of a complex orthogonal transformation of the
Majorana generators.  This is an algebraic Clifford
automorphism, not in general a $*$-automorphism of the CAR
$C^*$-algebra.
```

The following sentence should then begin:

```latex
The corresponding positive two-step transfer operator has
a quasifree maximal eigenvector.
```

This is the correct consequence of the subsequent \(M^*M\) argument.

## 4.2 Positive row eigenvector and quasifreeness

The passage

```latex
The maximal eigenvector of ${\cal T}^*{\cal T}$ is thus annihilated
by $B(f)$ for $f$ in the negative spectral subspace of $H_k$
```

is correct.

If \(M^*Mf=\lambda f\), \(\lambda>1\), and \(\Omega_M\) is a maximal eigenvector of \({\cal T}^*{\cal T}\), then a nonzero \(B(f)\Omega_M\) would have strictly larger eigenvalue. The negative spectral subspace supplies exactly \(M\) independent annihilation relations, hence determines the pure quasifree vacuum ray.

The parity deformation to \(k=0\) is also sound. Although the transfer-symbol formula becomes singular at \(d=0\), the polarization \(1_{(0,\infty)}(H_k)\) itself has a nonsingular continuation to \(k=0\). That is the object being deformed.

**Optional proof clarification:**

```latex
Here the deformation is of the spectral polarization of
$H_k$, not of the formula for $M(q)$ containing $d^{-1}$.
The finite-dimensional vacuum projection varies continuously
along this deformation.
```

## 4.3 Thermodynamic limit: external input must be identified accurately

The proof says:

```latex
The subcritical zero-field Ising Gibbs state is unique, so the
infinite-cylinder and free-outer-boundary limits agree.
```

The conclusion is standard and appropriate. It is, however, an external result.

**External status: ASSUMED**, in the ordinary sense of applying a known theorem. It is not a missing model-dependent quasifree argument.

The subsequent treatment of off-diagonal row matrix elements is an important strength. Merely citing uniqueness of diagonal Ising correlations would have been insufficient. The local bond-weight-ratio argument addresses precisely this issue.

I recommend making the relevant limit argument explicit and adding a rigorous statistical-mechanics reference.

Insert after the local bond-weight-ratio paragraph:

```latex
More precisely, for any fixed finite set of row sites the
modified-to-unmodified Boltzmann-weight ratio is a bounded
local function independent of the outer volume once its
support lies in the interior.  Any subsequential limit of
the corresponding cylindrical or free-boundary Gibbs
measures satisfies the infinite-volume DLR equations.
Uniqueness for $\kappa<\kappa_c$ therefore identifies all
such limits.  We use here the standard uniqueness theorem
for the zero-field nearest-neighbour planar Ising model
\cite{FriedliVelenik}.
```

Add:

```latex
\bibitem{FriedliVelenik}
S.\ Friedli and Y.\ Velenik,
\emph{Statistical Mechanics of Lattice Systems:
A Concrete Mathematical Introduction},
Cambridge University Press (2017).
```

The theorem need not be weakened to a cylinder-only assertion.

## 4.4 Four-corner gluing

The definition of the state as a partial trace of the diagonal-row state is legitimate for the diagonal geometry. There are no nearest-neighbour bonds joining two spins along that diagonal row.

The current text is somewhat compressed:

```latex
Tracing over the left half-row gives the four-corner boundary state.
Equivalently, this prescription is obtained by gluing the four
quadrants about the face centre
```

A short finite-volume formula would eliminate any ambiguity about whether an extra row-bond weight or an apex spin has been inserted.

**Only the proof/definition exposition must change.**

Insert:

```latex
In a finite reflection-symmetric region let
$\Phi_N(s_L,s_R)$ be the half-plane partition amplitude.
There are no nearest-neighbour interactions lying along
the diagonal row.  Thus the normalized four-corner
matrix on the right bank is
\[
 \rho_{R,N}(s_R,s_R')
 =
 \frac{\displaystyle\sum_{s_L}
       \Phi_N(s_L,s_R)\overline{\Phi_N(s_L,s_R')}}
      {\displaystyle\sum_{s_L,s_R}|\Phi_N(s_L,s_R)|^2}.
\]
The face-centred cut has no shared apex spin.  This formula
is the finite-volume partial trace used below.
```

This supports the intended state-level interpretation without asserting any individual-quadrant exponential formula.

---

# 5. Lattice self-adjointness and elliptic spectrum

## 5.1 Lemma `lem:ising_corner_spectrum`: factorization and inverse

The factorization

\[
 W_k=(1-kT_RD_0)Q_R,\qquad
 (D_0f)_j=\frac{j}{j-\frac12}f_j
\]

is correct.

For \(r\geq1\),

\[
 \|(T_RD_0)^r\|
 =
 \prod_{j=1}^r\frac{j}{j-\frac12}
 =
 \frac{\Gamma(r+1)\Gamma(1/2)}
      {\Gamma(r+1/2)}
 =O(\sqrt{r+1}).
\]

Consequently the Neumann series converges in operator norm for \(k<1\), even though \(\|kT_RD_0\|\) need not be less than one.

Since \(Q_R^{-1}\) is compact,

\[
 W_k^{-1}=Q_R^{-1}(1-kT_RD_0)^{-1}
\]

is compact.

This establishes closedness, bijectivity and compact inverse on the proposed domain.

## 5.2 Adjoint domain: minor gap

The offending passage is:

```latex
For example, the adjoint-domain assertion follows by writing this
expression as a boundedly invertible weighted backward-shift
factor times $Q_R$; the weights of that shift are
$j/(j+\tfrac12)$, of norm at most one.
```

Exhibiting a formula on \(\operatorname{Dom}Q_R\) does not by itself prove that the adjoint has no additional domain vectors.

The natural repair uses surjectivity of the candidate restriction and injectivity of the actual adjoint.

**Only the proof must change.**

Replace the quoted passage by:

```latex
Define the bounded weighted backward shift
\[
 (B_Rg)_j=\frac{j}{j+\tfrac12}g_{j+1}.
\]
Then $\|B_R\|\leq1$, and the operator
\[
 C_R=(1-kB_R)Q_R,\qquad
 \operatorname{Dom}C_R=\operatorname{Dom}Q_R,
\]
is bijective with bounded inverse.  Summation on finite
sequences, followed by graph-core approximation for $W_k$,
shows that $C_R\subset W_k^*$.  Since $W_k$ is surjective,
$\ker W_k^*=0$.  For $f\in\operatorname{Dom}W_k^*$ choose
$g\in\operatorname{Dom}C_R$ with $C_Rg=W_k^*f$.
Then $W_k^*(f-g)=0$, so $f=g$.
Consequently $W_k^*=C_R$ and
$\operatorname{Dom}W_k^*=\operatorname{Dom}Q_R$.
```

This is a complete domain proof.

## 5.3 Reflection sign

The proof says:

```latex
its left half is unitarily equivalent, up to a sign, to the right
half by reflection and interchange of components.
```

With the specific reflection introduced in Lemma 10.4, the correct relation is more precise:

\[
 T_{\mathrm{lat}}QT_{\mathrm{lat}}=-Q,\qquad
 T_{\mathrm{lat}}H_kT_{\mathrm{lat}}=-H_k,
\]

and therefore

\[
 \boxed{T_{\mathrm{lat}}L_kT_{\mathrm{lat}}=L_k.}
\]

The two signs cancel.

**Only the proof wording must change.**

Replace the quoted sentence by:

```latex
With $T_{\mathrm{lat}}=\sigma_x\mathcal R_{\mathrm{lat}}$,
where $(\mathcal R_{\mathrm{lat}}f)_j=f_{1-j}$, one has
\[
 T_{\mathrm{lat}}QT_{\mathrm{lat}}=-Q,\qquad
 T_{\mathrm{lat}}H_kT_{\mathrm{lat}}=-H_k,
 \qquad
 T_{\mathrm{lat}}L_kT_{\mathrm{lat}}=L_k.
\]
Hence the left and right restrictions of $L_k$ are
unitarily equivalent under this identification.
```

This also makes the later complementary-polarization calculation easier to follow.

## 5.4 Elliptic eigenvalue calculation

I checked the differential reduction and both singular endpoints.

The Hardy expressions are

\[
 W_k=(1-kz)\left(z\partial_z+\frac12\right)-\frac{kz}{2},
\]
\[
 W_k^*=(z-k)\partial_z+\frac12.
\]

In particular the apparent \(z^{-1}\) singularity in the manuscript's expression for \(W_k^*\) cancels.

With

\[
 F_1=(z-k)^{-1/2}v_1(u),\qquad
 F_2=[z(1-kz)]^{-1/2}v_2(u),
\]

the reduction to

\[
 v_1'=-i\lambda v_2,\qquad v_2'=i\lambda v_1
\]

is correct.

At \(z=k\), holomorphy removes one solution. The remaining solution has the stated hyperbolic numerators. At \(z=0\), the condition is precisely

\[
 \cos(2\lambda K(k))=0.
\]

This produces

\[
 \lambda=\frac{(2n+1)\pi}{4K(k)},\qquad n\in\mathbb Z.
\]

No missing zero mode, factor of two or extra degeneracy was found.

The assertion that these solutions belong to the operator domain is justified by holomorphic extension through both interior branch points and beyond the closed unit disk.

**Status after the adjoint-domain repair: PROVED.**

---

# 6. Exact compression and the physical covariance

## 6.1 Lemma `lem:ising_exact_covariance`

This is the decisive integrable calculation. It is correct.

The apparent difference between the Fourier symbol in `eq:ising_transfer_symbol` and the multiplier in `eq:ising_flattened_symbol` is not a sign error:

- the transfer calculation writes coefficient vectors as \(f_j=e^{iqj}v\);
- the Hardy calculation uses the generating series \(\sum_j f_jz^{j-1}\).

Thus multiplication by \(z\) in the Hardy convention corresponds to the shift whose plane-wave eigenvalue is \(e^{-iq}\).

For clarity, insert:

```latex
The generating-series variable here has the opposite
Fourier orientation to the plane-wave variable in
\eqref{eq:ising_transfer_symbol}: the shift $T$ is
multiplication by $z$ in the generating-series convention.
```

The elliptic integral normalization is correct:

\[
 \int_k^{1/k}
 \frac{d\zeta}{\sqrt{\zeta(\zeta-k)(1-k\zeta)}}=2K(k').
\]

The claimed inversion identity follows by differentiating the two sides and fixing the additive constant at \(z=1\).

In particular \(T_0=K(k')\), not \(2K(k')\).

## 6.2 Independent check of the complementary-block phase

Put

\[
 a=2K(k')\lambda,\qquad u_\lambda=\lambda u(z).
\]

The first numerator after subtracting the right-analytic contribution is proportional to

\[
 -i\bigl(\cosh u_\lambda-\tanh a\,\sinh u_\lambda\bigr)
 =
 -i\,\frac{\cosh(u_\lambda-a)}{\cosh a}.
\]

The second numerator is proportional to

\[
 \sinh u_\lambda-\tanh a\,\cosh u_\lambda
 =
 \frac{\sinh(u_\lambda-a)}{\cosh a}.
\]

This gives exactly

\[
 D_kF_\lambda
 =
 \tanh(a)F_\lambda
 -
 i\operatorname{sech}(a)\,
 z^{-1}\sigma_xF_\lambda(1/z).
\]

The sign is **minus \(i\)** on the left-right block, as in `eq:ising_D_LR`. Consequently the adjoint/right-left block has **plus \(i\)**. This is later used correctly in `eq:majorana_lattice_phase_block`.

A useful internal consistency check is

\[
 \tanh^2(b_kL_{R,k})+
 \operatorname{sech}^2(b_kL_{R,k})=1,
\]

as required by the involutivity of \(D_k=2P_k-1\).

The proof does not infer the compressed covariance from the eigenvalue list. It proves an actual operator compression. This is a significant improvement over a spectrum-only identification.

## 6.3 Theorem `thm:physical_ising_corner`

Once the transfer calculation is repaired, the covariance identity follows:

\[
 \begin{aligned}
 S_{R,k}
 &=\frac12\left(1+\tanh(2K(k')L_{R,k})\right)\\
 &=(1+e^{-4K(k')L_{R,k}})^{-1}.
 \end{aligned}
\]

The real polar factor \(U_k=W_k|W_k|^{-1}\) is unitary because \(W_k\) is bijective. Reality follows because \(W_k\), \(W_k^*W_k\), and their real functional calculus commute with componentwise conjugation.

The diagonalization

\[
 O_k^*L_{R,k}O_k=\sigma_y|W_k|
\]

is correct.

The negative \(\sigma_y\)-eigenvector is

\[
 \frac1{\sqrt2}\binom{1}{-i},
\]

so the annihilation modes have covariance

\[
 \omega(a_n^*a_\ell)
 =
 \frac{\delta_{n\ell}}
 {1+\exp(4K(k')\lambda_n)}.
\]

Positive dimensionless occupation energies therefore are

\[
 4K(k')\lambda_n
 =
 (2n+1)\frac{\pi K(k')}{K(k)}
 =
 (2n+1)\epsilon(k).
\]

Everything here is consistent.

### Incorrect cross-reference to the XX diagonalization

The proof then says:

```latex
This is
also the Fock diagonalisation of
Corollary~\ref{cor:aw_exact}.
```

This is not established as written. Corollary 7.8 concerns \(A_h\), its explicit Meixner transformation \(V_h\), and a number-preserving second quantization. The present calculation uses the polar factor of a different operator and a different polarization.

**The claim must change.**

Replace by:

```latex
This uses the same fermionic occupation-number and
second-quantisation principle as
Corollary~\ref{cor:aw_exact}, but for the distinct positive
one-particle operator $4K(k')|W_k|$.  No identification
with the operator $A_h$ or its Meixner eigenbasis is
implied.
```

This is not cosmetic. Without this correction, the proof suggests an identification that the scope paragraph explicitly withholds.

---

# 7. Critical non-normality

Remark `rem:ising_critical_non_normality` is not a numbered theorem, but it contains a genuine mathematical assertion and deserves review.

The argument is essentially correct.

At criticality, the phase multiplier has a jump, and its coefficients have magnitude of order \(1/|n|\). Consequently

\[
 \|(1-\iota_R\iota_R^*)P_1\iota_R\|_2^2
 \asymp\sum_{r\geq1}r\,r^{-2}
 =\infty.
\]

The identity

\[
 S(1-S)=
 \iota_R^*P_1(1-\iota_R\iota_R^*)P_1\iota_R
\]

then gives the claimed trace obstruction.

The quasifree normality argument is also sound. In particular, the manuscript does not make the incorrect general assertion that every normal Fock state has finite particle-number expectation. It uses the additional quasifree variance bound to derive that conclusion in this particular setting.

### Missing physical identification at \(k=1\)

The phrase

```latex
In the critical full-row state the
flattened symbol \eqref{eq:ising_flattened_symbol} has a jump
```

implicitly extends the physical transfer calculation to the endpoint \(k=1\). The theorem itself was stated only for \(k<1\).

**Only the proof of the remark must change.**

Insert before that sentence:

```latex
At $k=1$ the finite-cylinder argument for the polarization
still applies: the antiperiodic Fourier points exclude
$q=0$, and the finite-volume spectral polarization continues
to $k=1$.  The bounded polarization symbols converge in
their Fourier coefficients to the critical symbol, whose
single discontinuity is immaterial for these integrals.
The critical zero-field planar Ising Gibbs measure is
unique; applying the same local bond-weight-ratio argument
as in Lemma~\ref{lem:ising_diagonal_row} identifies this
compression with the physical critical boundary state.
```

The critical uniqueness input is **ASSUMED as a known external theorem**. It should be cited explicitly, for example:

```latex
\bibitem{DuminilCopinSidoraviciusTassion17}
H.\ Duminil-Copin, V.\ Sidoravicius and V.\ Tassion,
\emph{Continuity of the phase transition for planar
random-cluster and Potts models with $1\leq q\leq4$},
Comm.\ Math.\ Phys.\ 349 (2017), 47--107.
```

Attach that citation to the critical uniqueness sentence.

---

# 8. Majorana self-adjointness and common-coordinate scaling

## 8.1 Lemma `lem:majorana_joint_scaling`: continuum domains

The continuum Hamiltonian

\[
 H_D=\sigma_xp+m\sigma_y
\]

is self-adjoint on \(H^1(\mathbb R;\mathbb C^2)\), since its Fourier multiplier is Hermitian and squares to \(p^2+m^2\).

The symmetrized boost is correctly computed:

\[
 \frac12(XH_D+H_DX)
 =
 -i\sigma_x\left(x\partial_x+\frac12\right)
 +mx\sigma_y.
\]

The logarithmic-coordinate unitary sends the right restriction to

\[
 -i\sigma_x\partial_y+me^y\sigma_y.
\]

This is an appropriate route to essential self-adjointness. The deficiency-vector estimate

\[
 2\|\chi_rv\|^2\leq 2\|\chi_r'\|_\infty\|v\|^2
\]

is correct: the Hermitian potential cancels in the imaginary part of the localized deficiency equation.

It follows that there is no extension parameter at \(x=0\).

One potentially important distinction is already respected in the proof:

- \(C_c^\infty(\mathbb R)\) is a core for the full free Dirac Hamiltonian;
- \(C_c^\infty(\mathbb R\setminus\{0\})\) is a core for the boost, because the boost degenerates at the origin.

The latter is **not** an interchangeable core for the former. I recommend stating this explicitly.

Insert:

```latex
The core for the full Dirac Hamiltonian in this argument
is $C_c^\infty(\R;\C^2)$, without removal of the origin.
The punctured core is used for the boost expression only;
no decoupling of the two half-lines is asserted for $H_D$.
```

## 8.2 Strong-resolvent scaling

The coefficient calculation is correct.

For the full-row Hamiltonian,

\[
 a^{-1}(1-e^{-ma}T)\longrightarrow \partial_x+m,
\]

while

\[
 a^{-1}(1-e^{-ma}T^*)\longrightarrow-\partial_x+m.
\]

With the stated factors of \(-i\) and \(i\), this gives exactly \(\sigma_xp+m\sigma_y\).

For the signed corner, the coefficient identity

\[
 (j-\tfrac12)f_j-k(j-1)f_{j-1}
 =
 \frac{x_j}{a}(f_j-kf_{j-1})
 +\frac{k}{2}f_{j-1}
\]

produces the required \(\frac12\) term in the limiting boost.

No spurious inverse power of \(a\) remains. This is correct because

\[
 K_a=\frac12\{aQ,H_{D,a}\}.
\]

The zero extension onto the complementary cell space is also treated correctly. It gives genuine self-adjoint operators on a fixed Hilbert space, while the zero-mode complementary projections disappear strongly in the limit.

The adjective “joint” is properly qualified in the manuscript: this is convergence in a common identification, not strong commutation of \(H_D\) and \(K\).

## 8.3 Reduction of the positive-energy polarization

The manuscript writes:

```latex
H D'+\tfrac12[H',D]=0,
```

with \(H=ED\) and \(D^2=1\). This identity is correct:

\[
 \begin{aligned}
 HD'+\frac12[H',D]
 &=EDD'+\frac{E}{2}[D',D]\\
 &=EDD'+\frac E2(-2DD')\\
 &=0.
 \end{aligned}
\]

Thus the differential expression commutes with the flattened symbol, and bounded commutation extends to its closure.

For the continuum operator the same identity holds. Alternatively, as the manuscript notes, reduction follows from commuting lattice resolvents and the jointly convergent projections.

This verifies (III).

---

# 9. The two proofs of `eq:majorana_wedge_covariance`

Both proofs work. They use genuinely different information.

## 9.1 First proof: integrable lattice limit

The input is

\[
 S_{R,k(a)}
 =
 \frac12\left(1+\tanh(g_aK_{R,a}/2)\right),
 \qquad
 g_a=4K(k(a)').
\]

Since \(k(a)=e^{-ma}\),

\[
 k(a)'\longrightarrow0,\qquad
 K(k(a)')\longrightarrow\frac{\pi}{2},
\]

and therefore

\[
 g_a\longrightarrow2\pi.
\]

By bounded continuous functional calculus and the common-coordinate strong-resolvent convergence,

\[
 E_{R,a}S_{R,k(a)}E_{R,a}^*
 \longrightarrow
 \frac12\bigl(1+\tanh(\pi K_R)\bigr).
\]

On the other hand,

\[
 E_aP_{k(a)}E_a^*\longrightarrow P
\]

implies convergence of the compressions to \(\iota_R^*P\iota_R\).

Consequently,

\[
 \boxed{\iota_R^*P\iota_R=(1+e^{-2\pi K_R})^{-1}.}
\]

The factor \(2\pi\) is correct.

### Minor common-space clarification

The text says:

```latex
with the complementary cell projections removed
```

This is correct but unnecessarily implicit.

Let \(Q_{R,a}=E_{R,a}E_{R,a}^*\), and let \(\widetilde K_{R,a}\) denote the zero extension of the embedded operator. Insert:

```latex
More explicitly, with $Q_{R,a}=E_{R,a}E_{R,a}^*$ and
$\widetilde K_{R,a}$ the complementary-zero extension,
\[
 E_{R,a}S_{R,k(a)}E_{R,a}^*
 =
 (1+e^{-g_a\widetilde K_{R,a}})^{-1}
 -\tfrac12(1-Q_{R,a}).
\]
The last term converges strongly to zero.
```

There is no need to invoke convergence of unbounded exponentials.

## 9.2 Second proof: positive-energy rapidity analyticity

This is the more important independent check because it would survive even if the elliptic solution were removed.

### Mass-shell normalization

For

\[
 w(\theta)=\sqrt{\frac m2}
 \binom{\cosh(\theta/2)+i\sinh(\theta/2)}
 {\sinh(\theta/2)+i\cosh(\theta/2)},
\]

the following identities are all correct:

\[
 H_D(p)w=Ew,\qquad
 w^*w=E,\qquad
 w'=\frac12\sigma_xw.
\]

Hence

\[
 {\cal V}K=i\partial_\theta{\cal V},
\]

and the boost unitary acts as \(h(\theta)\mapsto h(\theta-s)\).

The self-adjoint generator is \(+i\partial_\theta\), not \(-i\partial_\theta\), with this active boost convention.

### Analyticity strip

Because the Fourier kernel is \(e^{-ipx}\) and \(f\) is supported at positive \(x\),

\[
 \Im(m\sinh(\theta-i\eta))
 =
 -m\cosh\theta\sin\eta\leq0
\]

is the correct analyticity region.

The compact support away from zero supplies the exponential damping, and repeated integration by parts supplies uniform decay at the two horizontal boundaries. The stated estimates do imply the required \(L^2\) strip control.

The lower shift \(-i\pi\) corresponds to

\[
 e^{-\pi K_+}
\]

because the Fourier multiplier of \(i\partial_\theta\) is \(-\xi\).

### Spinor half-period

The crucial identity

```latex
w^\sharp(\theta-i\pi)
       =-i w(\theta)^*\sigma_x=-w(\theta)^T
```

is correct.

It gives

\[
 {\cal V}e^{-\pi K_+}Af
 =
 -\overline{{\cal V}A(cf)}.
\]

Taking norms yields

\[
 \|e^{-\pi K_+}Af\|^2
 =
 \langle f,(1-S_R)f\rangle.
\]

This is the independent sign check promised by the manuscript.

### Domain issue

The extension from test functions to all of \(\mathcal H_R\) is valid. The norm identity makes the initially defined map \(e^{-\pi K_+}A\) bounded on a dense domain, and closedness of \(e^{-\pi K_+}\), combined with boundedness of \(A\), identifies its extension with the actual composition on all of \(\mathcal H_R\).

The final step is mathematically correct but I recommend avoiding a potentially misleading unbounded operator product.

The manuscript writes:

```latex
S_R^{1/2}e^{-2\pi K_R}S_R^{1/2}=1-S_R .
```

It calls this an identity of bounded forms, which saves it. Nevertheless, a reader could mistake it for an everywhere-defined composition of three operators before the covariance has been identified.

**Only the proof presentation must change.**

Replace from

```latex
Hence polarization
of \eqref{eq:majorana_strip_norm} gives, as an identity of
bounded forms,
```

through the statement about increasing spectral intervals by:

```latex
Let $E_n=\mathbf1_{[-n,n]}(K_R)$.  Since $S_R$ commutes
with the spectral projections of $K_R$, the intertwining
relation and \eqref{eq:majorana_strip_norm}, polarized on
$E_n\cH_R$, give the bounded-operator identity
\[
 E_n e^{-2\pi K_R}S_RE_n
       =E_n(1-S_R)E_n .
\]
On this spectral subspace all exponential factors are
bounded.  Hence
\[
 S_RE_n=(1+e^{-2\pi K_R})^{-1}E_n .
\]
Letting $n\to\infty$ and using $E_n\to1$ strongly proves
the claimed identity on $\cH_R$.
```

This is cleaner and avoids any ambiguity about maximal operator domains.

### Independence

The continuum proof needs:

1. the continuum differential operator and its self-adjoint realization;
2. reduction of the positive-energy projection;
3. the mass-shell calculation;
4. positive-half-line support and analytic continuation.

It does not need:

- the Ising transfer kernel;
- elliptic uniformization;
- the corner spectrum;
- the compression formula of Lemma 10.4;
- an application of the Bisognano–Wichmann theorem.

The two proofs are therefore genuinely independent at the mathematical level claimed.

---

# 10. Sign and \(2\pi\) convention audit

This is consistent throughout the revision, provided the distinction between the self-dual covariance and the annihilation-mode covariance is maintained.

## 10.1 Earlier thermal convention

Theorem 4.1 uses

\[
 C_\beta=(1+e^{\beta A})^{-1},
\]

and defines

\[
 R=(1-C_\beta)\oplus\overline{C_\beta}.
\]

If

\[
 G=\beta A\oplus(-\beta\bar A),
\]

then

\[
 R=(1+e^{-G})^{-1}.
\]

Moreover,

\[
 (1-R)R^{-1}=e^{-G}.
\]

Thus precisely the self-dual signed convention introduced in Section 10 is already present in Theorem 4.1.

## 10.2 Comparison table

| Object | Correct formula |
|---|---|
| Positive occupation Hamiltonian | \(A\geq0\) |
| Occupation covariance | \(C_\beta=(1+e^{\beta A})^{-1}\) |
| Signed one-particle logarithm | \(G=\log(S(1-S)^{-1})\) |
| Self-dual covariance | \(S=(1+e^{-G})^{-1}\) |
| Signed covariance | \(2S-1=\tanh(G/2)\) |
| One-particle modular operator | \(\delta=e^{-G}\) |
| One-particle modular group | \(\delta^{it}=e^{-itG}\) |
| Ising signed logarithm | \(G_k=4K(k')L_{R,k}\) |
| Majorana signed logarithm | \(G_R=2\pi K_R\) |
| Positive-energy modular group | \(e^{-2\pi itK_+}\) |
| Geometrical boost parameter | \(-2\pi t\) |

There is no sign inconsistency between `eq:corner_covariance`, `eq:ising_compressed_covariance`, and `eq:majorana_wedge_covariance`.

The apparent change from \(+\,\beta A\) to \(-G\) results from evaluating the latter on the negative signed spectral subspace.

I recommend inserting the direct dictionary following `eq:ising_signed_convention`:

```latex
Indeed, in the notation of
Theorem~\ref{thm:car_corner}, taking
$G=\beta A\oplus(-\beta\bar A)$ gives
\[
 (1+e^{-G})^{-1}
 =(1-C_\beta)\oplus\overline{C_\beta}=R,
 \qquad
 (1-R)R^{-1}=e^{-G}.
\]
Thus $S$ is the self-dual covariance, whereas $C_\beta$
is the occupation covariance on the annihilation modes.
```

This is perhaps the most useful short explanatory addition to the new section.

## 10.3 Compatibility with the KMS convention

The manuscript earlier uses

\[
 \sigma_t(X)=\Delta^{it}X\Delta^{-it}
\]

and the lower modular strip \(-1\leq\Im z\leq0\).

The geometrical convention is

\[
 U(\Lambda(s))=e^{is\bK}.
\]

The new result gives

\[
 \sigma_t=\operatorname{Ad}U(\Lambda(-2\pi t)).
\]

This is exactly `eq:bw`, not its inverse.

There is no need to change the KMS lemma, reverse the wedge, change the Fourier orientation, or replace \(S\) by \(1-S\).

Doing any one of those changes in isolation would introduce an error.

---

# 11. Tomita theory, standardness and the fermionic phase

## 11.1 Lemma `lem:majorana_polarized_tomita`

The abstract lemma is correct.

With \(A_0=V_0S_0^{1/2}\),

\[
 cS_0c=1-S_0
\]

implies

\[
 cG_0c=-G_0.
\]

Further,

\[
 e^{-G_0/2}S_0^{1/2}=(1-S_0)^{1/2}.
\]

Thus

\[
 V_0ce^{-G_0/2}V_0^*A_0f
 =
 A_0cf,
\]

and

\[
 \operatorname{Dom}e^{-G_0/2}
 =
 \operatorname{Ran}S_0^{1/2}
\]

follows from

\[
 1+e^{-G_0}=S_0^{-1}.
\]

The finite-wedge core calculation is the appropriate route to the full Fock Tomita operator.

### Separation argument

The proof reads:

```latex
Applying
the same statement to products with polynomial operators shows
that it annihilates the dense cyclic subspace and is zero.
```

The direction of multiplication matters. The argument works, but should be written explicitly.

Replace by:

```latex
If $X\Omega=0$, the preceding closedness argument gives
$X^*\Omega=0$.  For every field polynomial $Y$ we then
have $YX^*\Omega=0$.  Applying the same implication to
$YX^*$ gives $XY^*\Omega=0$.  Since the vectors
$Y^*\Omega$ are dense by cyclicity, $X=0$.
```

**Only the proof must change.**

The phrase

```latex
Its closed domain is exactly
```

should also be replaced by

```latex
Its domain as a closed antilinear operator is exactly
```

because the domain need not be a closed Hilbert subspace in the original norm.

## 11.2 Lemma `lem:majorana_standardness`

The proof correctly distinguishes zero kernel from bounded invertibility.

Although the Fermi functions approach zero and one at spectral infinity, neither endpoint occurs as an eigenvalue. Therefore

\[
 \ker S_R=\ker(1-S_R)=0.
\]

The reflection argument

\[
 T_{\mathrm{ref}}P_0T_{\mathrm{ref}}=1-P_0
\]

shows that the left compression is \(1-S_R\).

A positive-energy vector orthogonal to \(P_0\iota_R\mathcal H_R\) must be left-supported. Its left compression then forces it to vanish.

This supplies precisely the dense-range hypothesis of the polarized Tomita lemma. No Reeh–Schlieder theorem is being silently invoked.

## 11.3 Continuum modular conjugation

In rapidity space,

\[
 {\cal V}\tau{\cal V}^*h=-i\bar h,
 \qquad
 \tau=\sigma_x\mathcal Rc|_{\mathcal H_+}.
\]

Hence

\[
 {\cal V}(-i\tau){\cal V}^*h=-\bar h.
\]

Together with the independently obtained lower-strip identity, this gives

\[
 (-i\tau)e^{-\pi K_+}Af=A(cf).
\]

Therefore the one-particle modular conjugation is

\[
 j_R=-i\tau.
\]

On the \(n\)-particle sector, reversing the wedge order contributes \((-1)^{n(n-1)/2}\). Thus

\[
 (-1)^{n(n-1)/2}(-i)^n
 =
 \begin{cases}
 1,&n\ \text{even},\\
 -i,&n\ \text{odd}.
 \end{cases}
\]

This is exactly the spectrum of

\[
 Z=\frac{1+i(-1)^N}{1+i}.
\]

The manuscript's conclusion

\[
 \boxed{J_R=Z\Theta}
\]

is correct for its field-algebra and spinor convention.

In particular, \(J_R^2=1\), since antiunitarity conjugates the scalar phases of \(Z\).

## 11.4 Lattice modular conjugation

In Lemma `lem:majorana_lattice_conjugation`, the equation

```latex
A_k^*P_kT_{\mathrm{lat}}\iota_R
        =\frac{i}{2}\bigl(\ch(b_kL_{R,k})\bigr)^{-1}
```

has the correct sign: it uses the adjoint of `eq:ising_D_LR`.

Then

\[
 S_ke^{-b_kL_{R,k}}
 =
 \frac1{2\cosh(b_kL_{R,k})}
\]

on the appropriate spectral domain. Consequently

\[
 P_kT_{\mathrm{lat}}\iota_R
 =
 iA_ke^{-b_kL_{R,k}}
\]

holds first on bounded spectral subspaces and then in the sense of the indicated bounded extension.

The conclusion

\[
 (-i\tau_k)e^{-b_kK_{k,+}}A_kf=A_kcf
\]

is correct. The manuscript has genuinely fixed the physical antiunitary phase; it has not chosen one based merely on symmetry of the spectrum.

This is a successful verification of the nontrivial part of (IV).

---

# 12. Geometric field identification and modular convergence

## 12.1 Time-slice equality

The proof defining

\[
 {\cal E}F=\int e^{itH_D}F(t,\cdot)\,dt
\]

is compatible with linear self-dual CAR generators.

The antiunitary relation \(cH_Dc=-H_D\) implies

\[
 ce^{itH_D}c=e^{itH_D},
\]

as required.

The spinor transformation

\[
 F_s(t,x)=e^{-s\sigma_x/2}F(\Lambda(-s)(t,x))
\]

is consistent with the rapidity translation, because

\[
 w(\theta-s)=e^{-s\sigma_x/2}w(\theta).
\]

The finite-propagation argument gives one inclusion of the wedge and time-zero algebras. The approximate-delta construction gives the reverse inclusion in norm on the bounded CAR generators.

This establishes

\[
 \mathcal M(W_R)=\mathcal M_R.
\]

The use of the **field algebra**, rather than the even observables, is properly acknowledged. This is important to the Klein twist.

### Small completeness improvement: graded locality

The manuscript calls the constructed field algebra graded-local without writing the relevant anticommutator calculation. It is immediate from its own support argument.

Insert after the finite-propagation paragraph:

```latex
The same propagation estimate gives graded locality.
For spacelike separated supports of $F$ and $G$, unitarity
and finite propagation imply
\[
 \langle c{\cal E}F,{\cal E}G\rangle=0.
\]
The self-dual CAR therefore give
$\{\Psi(F),\Psi(G)\}=0$.
```

This is sufficient for the claimed free-field interpretation.

## 12.2 Convergence of the embedded modular groups

The formulation in `eq:majorana_embedded_modular_group` is correct.

The embedded one-particle operators converge as

\[
 E_ae^{-itg_aK_a}P_{k(a)}E_a^*
 \longrightarrow e^{-2\pi itK}P.
\]

The convergence is locally uniform in \(t\) because:

1. strong-resolvent convergence gives locally uniform strong convergence of self-adjoint unitary groups;
2. \(g_a\to2\pi\);
3. the polarization projections converge strongly;
4. their operator norms are uniformly bounded.

The finite antisymmetric tensor powers inherit that convergence by telescoping, and the particle-number truncation argument is valid.

A particularly important strength is that the manuscript does **not** claim the zero-extended operators are unitaries on the whole ambient Fock space. They are embedded operators with the indicated support projections.

## 12.3 Convergence of modular conjugations

The identity

\[
 E_aT_{\mathrm{lat}}c
 =
 \sigma_x\mathcal Rc\,E_a
\]

is exact almost everywhere with the chosen cells. The cut lies between lattice sites and maps to the physical origin.

Therefore

\[
 I_a\tau_{k(a)}I_a^*
 \longrightarrow I\tau I^*
\]

strongly as bounded antilinear operators.

The Fock passage and the common Klein twist are correct.

This proves the stated topology of convergence of the actual modular conjugations, which is strictly more information than convergence of the modular logarithms.

### One misleading sentence

The manuscript writes:

```latex
It remains to prove that the physical antiunitaries, rather than
only the positive powers of their modular operators, converge.
```

No convergence of positive, generally unbounded powers has been established or is needed.

**The descriptive claim must change.**

Replace by:

```latex
It remains to prove convergence of the physical modular
conjugations in addition to convergence of the modular
unitary groups.  No convergence of unbounded positive
powers of the modular operators is asserted.
```

---

# 13. What the new section does not prove about the XX model

This is the most important scope issue in the revised paper.

The XX operator has positive one-particle energies

\[
 E_n^{XX}=(2n+1)\sqrt{h^2-1}.
\]

The Ising four-corner state has dimensionless positive energies

\[
 E_n^{\mathrm{Ising}}=(2n+1)\epsilon(k).
\]

At the level of an abstract unitary identification of the positive spectral problems, a necessary and sufficient spectral condition is

\[
 \boxed{\beta\sqrt{h^2-1}=\epsilon(k).}
\]

It is sufficient for an abstract eigenbasis identification because the spectra are simple and complete.

It is **not** sufficient for identification of:

- the physical Jordan–Wigner variables;
- the microscopic Boltzmann weights;
- the spatially embedded signed operators;
- the complementary compression;
- the modular-conjugation phase;
- the finite-parameter quadrant families.

The manuscript's coefficient-matching qualification correctly recognizes this.

There is an additional fact worth stating: the two proposed physical scalings do not even match their dimensionless spectral spacings at fixed \(\beta\).

Indeed, with \(k=e^{-ma}\),

\[
 k'^2=2ma+O(a^2),
\]

and the standard elliptic asymptotics give

\[
 K(k)=\log(4/k')+o(1),\qquad K(k')\to\frac{\pi}{2}.
\]

Consequently

\[
 \epsilon(e^{-ma})
 \sim\frac{\pi^2}{\log(8/(ma))}.
\]

By contrast, under `eq:key_relation`,

\[
 \beta\sqrt{h(a)^2-1}\sim\beta\sqrt{\mu a}.
\]

Their ratio tends to zero at fixed \(\beta\).

This reinforces that the two limits are distinct constructions, not two derivations of the same continuum operator.

### Recommended scope insertion

After the coefficient-matching hypothesis at the beginning of Section 10, insert:

```latex
At the level of the simple positive one-particle spectra
alone, such a unitary identification would require
\[
 \beta\sqrt{h^2-1}=\epsilon(k).
\]
This condition is sufficient for an abstract eigenbasis
identification but not for identification of the spatial
embeddings or of the physical signed covariances.
In fact, at fixed $\beta$, under
\eqref{eq:key_relation} and $k=e^{-ma}$ the two sides
have different asymptotic orders:
\[
 \beta\sqrt{h^2-1}\sim\beta\sqrt{\mu a},\qquad
 \epsilon(e^{-ma})\sim\frac{\pi^2}{\log(8/(ma))}.
\]
Here we used $K(k)\sim\log(4/k')$ and
$K(k')\to\pi/2$.  The scaling limits constructed in
Sections~\ref{sec:scaling} and
\ref{sec:ising_majorana_wedge} are therefore distinct.
```

This is a useful negative conclusion, not a defect in the two stated theorems.

---

# 14. Re-review of Sections 1–9 in light of Section 10

## 14.1 Sections 2–3: modular and CTM conventions

The earlier modular formulas are compatible with Section 10.

In particular:

```latex
\Delta \;=\; e^{-2\pi\bK}
```

and

```latex
H_\Delta \;=\; -\log\Delta \;=\; 2\pi\bK
```

agree with Theorem 10.6.

The earlier distinction between a positive boundary generator and a signed modular Liouvillean must remain. Section 10 does not abolish that distinction; it uses it.

However, the following sentence in Section 2 is now overly broad:

```latex
Equations
(\ref{eq:bw}) and (\ref{eq:bw_ham}) provide a point of
comparison, not a conclusion of the lattice construction
below.
```

Replace by:

```latex
Equations (\ref{eq:bw}) and (\ref{eq:bw_ham}) provide
a point of comparison for the XX construction of
Sections~\ref{sec:su11}--\ref{sec:ctm_def}.
A separate signed-Majorana construction in
Section~\ref{sec:ising_majorana_wedge} establishes the
corresponding geometric modular statement for its
specified free-field scaling limit.
```

The following Section 3 sentence remains correct:

```latex
No identification of $A_h$ with an induced planar Ising
transfer operator is made.
```

Keep it.

## 14.2 Section 4: thermal CAR construction

I find no mathematical inconsistency after the new insertion.

The one-particle localization result may be compared directly with Lemma 10.9 by setting

\[
 \mathcal H_0=\mathfrak h,\quad
 \mathcal H_1=p,\quad
 \iota=V,\quad
 P_0=P.
\]

Then

\[
 A_0=PV=R^{1/2},\qquad S_0=R,
\]

and the polar unitary is the identity in the natural identification. Lemma 10.9 specializes to the earlier construction.

That comparison is worth adding to the new lemma:

```latex
Theorem~\ref{thm:car_corner} is the special localization
realization $A_0=R^{1/2}$ of this calculation, with
$S_0=R$ and the natural polar unitary.
```

The earlier remark `rem:localization_scope` says:

```latex
It is not identified here with the geometric
quadrant subspace of a planar Ising transfer-matrix
representation.
```

This remains valid because it refers to the specifically constructed thermal \(q\), not the independently calculated physical \(P_k\). For complete clarity, add:

```latex
The independent physical compression calculated in
Section~\ref{sec:ising_majorana_wedge} does not identify
this particular abstract dilation with a microscopic
quadrant subspace.
```

## 14.3 Section 5: analytic continuation and reflection positivity

No mathematical repair is needed.

The reflection-positive decomposition correctly treats the zero-energy-difference subspace separately. The circle reconstruction gives the signed modular group, not the original positive boundary semigroup.

The new Section 10 does not identify the Section 5 circle kernel with an actual Ising Euclidean kernel. The existing disclaimer must remain.

## 14.4 Sections 6–7: semigroup and \(\mathfrak{su}(1,1)\)

No new sign or domain defect was found.

The factorization

\[
 \Delta_\beta^{it}
 =
 V_\beta(t)\otimes\overline{V_\beta(t)}
\]

is consistent with the signed standard modular interpretation in Section 10, notwithstanding the distinct physical realizations.

The earlier use of \(K_+\) for a raising operator and \(K_0\) for a Cartan generator becomes potentially confusing when Section 10 introduces \(K_+\) as the positive-energy boost restriction.

This is a notation issue, not a contradiction.

## 14.5 Section 8: the two original scaling limits

The existing results stand.

In particular the physical-coordinate staggered operator converges to multiplication by \(\mu Y\), not a first-order Dirac boost.

The Taylor expansion is

\[
 -n[f(Y_n+a)-f(Y_n)]
 +(n-1)[f(Y_n)-f(Y_n-a)]
 =
 -a(f'+Y_nf'')+O(a^2)
\]

uniformly on the indicated compact supports.

The difference terms vanish under the stated scaling. This precludes reinterpreting Theorem 8.5 itself as the new Majorana scaling result.

The last sentence of the scope remark,

```latex
No relativistic spacetime net or vacuum
wedge algebra is identified by this construction.
```

is still correct because it says “by this construction.” I would nevertheless append:

```latex
The separate signed scaling in
Section~\ref{sec:ising_majorana_wedge} uses different
microscopic coefficients and does identify a free-field
wedge algebra.
```

## 14.6 Section 9: physical criterion and XX Hamiltonian limit

Theorem 9.3 remains correct.

Its finite-dimensional covariance criterion applies to a preselected gauge-invariant quasifree polarization. Section 10 starts instead with an even self-dual quasifree state and derives the gauge-invariant polarization through a real orthogonal transformation. There is no circularity.

The XX product-limit construction is not a derivation of the isotropic Ising weights.

The final remark states:

```latex
Equality with a separately specified Baxter corner at
finite spectral parameter, or with a physical planar
Ising corner, is not asserted.
```

This sentence has become ambiguous at the whole-paper level.

Replace by:

```latex
For this XX Hamiltonian-limit network, equality with a
separately specified Baxter corner at finite spectral
parameter or with the planar Ising corner of
Section~\ref{sec:ising_majorana_wedge} is not asserted.
```

---

# 15. Editorial contradictions introduced by Section 10

These changes are mandatory. They concern the manuscript's declared results and scope.

## 15.1 Abstract

The abstract ends:

```latex
Identification with a planar Ising
Boltzmann corner or with the vacuum modular data of a relativistic
Rindler wedge is neither assumed nor concluded.
```

This directly contradicts both new theorems.

The earlier sentence

```latex
Two scaling limits are distinguished.
```

is also now overbroad unless restricted to the XX model.

**The abstract's statement of results must change.**

Replace:

```latex
Two scaling limits are distinguished.
```

by:

```latex
For this isotropic XX operator, two scaling limits are
distinguished.
```

Replace the entire final paragraph of the abstract by:

```latex
We also give a covariance criterion for identifying a faithful
gauge-invariant quasifree four-corner boundary state with a
specified fermionic Gibbs state and construct a nonnegative-weight
XX Hamiltonian-limit network.

In a separate calculation for the subcritical isotropic planar
Ising model, we identify the face-centred diagonal four-corner
state with a quasifree Gibbs state through an exact compression
of the diagonal-row polarization.  Its dimensionless positive
one-particle energies are $(2n+1)\pi K(k')/K(k)$, with
$k=\sinh^2(2\kappa)$.  Under the signed-Majorana scaling
$k=e^{-ma}$, we establish convergence of the physical modular
groups and conjugations to those of the massive free Majorana
right wedge.  The limiting modular group is the boost group
of rapidity $-2\pi t$, with the fermionic Klein twist in the
modular conjugation.  No microscopic identification of the
XX Hamiltonian-limit network with the planar Ising corner is
asserted.
```

## 15.2 Introduction

The offending sentence is:

```latex
Identification with a planar Ising
Boltzmann corner or with the modular data of a relativistic
vacuum wedge is not asserted.
```

Replace the entire final introductory paragraph by:

```latex
We further formulate a covariance criterion for identifying
a physically specified quasifree corner state with a fermionic
Gibbs state and construct a nonnegative-weight XX
Hamiltonian-limit network.

Section~\ref{sec:ising_majorana_wedge} then treats a distinct
microscopic realization: the face-centred diagonal cut of
the isotropic planar Ising model.  We derive its diagonal-row
polarization from the Boltzmann kernel, calculate its exact
half-row compression, and identify the resulting four-corner
Gibbs state.  A common-coordinate scaling of the signed
Majorana operators establishes the geometric modular group
and twisted modular conjugation of the massive free Majorana
right wedge.  These conclusions do not identify the preceding
XX Hamiltonian-limit network with the planar Ising model.
```

## 15.3 Opening of Section 10

The current wording is:

```latex
In this section we go
beyond the ``neither assumed nor concluded'' qualification of the
abstract
```

A research paper should not contain a description of what its preceding revision used to say.

Replace the sentence by:

```latex
In this section we establish both identifications for a
specified diagonal cut of the isotropic planar Ising model
and its signed massive-Majorana scaling limit.
```

The surrounding scope qualifications should remain.

## 15.4 Conclusion

The offending paragraph begins:

```latex
We have not identified a planar Ising Boltzmann corner or
the vacuum modular data of a relativistic Rindler wedge.
Instead we provide a covariance criterion
```

This is the direct negation of Theorems 10.1 and 10.6.

Replace the paragraph by:

```latex
For the XX construction we provide a covariance criterion
for identifying a faithful gauge-invariant quasifree
four-corner boundary state with a specified fermionic Gibbs
state and construct a nonnegative-weight Hamiltonian-limit
network (Theorem~\ref{thm:agreement}).

For the independently specified face-centred planar Ising
cut, Theorem~\ref{thm:physical_ising_corner} establishes the
exact compressed-polarization identity and the normal
subcritical four-corner Gibbs density.  The proof uses the
physical diagonal-row transfer kernel and the signed
corner eigenfunctions, not only the corner spectrum.

Theorem~\ref{thm:massive_majorana_wedge} establishes the
signed near-critical scaling to the massive Majorana
right wedge, including the geometric modular group
$\Delta_{W_R}^{it}=U(\Lambda(-2\pi t))$ and the twisted
modular conjugation $J_R=Z\Theta$.  These results concern
the specified fermionic boundary state and its free-field
scaling limit.  They do not identify individual quadrant
transfer families or identify the XX Hamiltonian-limit
network with the microscopic Ising model.
```

Also replace the earlier conclusion sentence

```latex
Two scaling limits are distinguished.
```

by

```latex
For the XX Jacobi operator two scaling limits are
distinguished.
```

## 15.5 Lattice Bisognano–Wichmann programme

The present text states:

```latex
It does not derive the entanglement Hamiltonian
of an independently specified homogeneous vacuum.
```

For Section 10, this is no longer true. The translation-invariant row polarization is independently derived, and its half-row logarithm is explicitly calculated.

Replace the paragraph containing that statement by:

```latex
The XX construction determines the modular data of a
specified inhomogeneous fermionic Gibbs state and establishes
their convergence under explicit scaling embeddings.  The
planar Ising calculation in
Section~\ref{sec:ising_majorana_wedge} addresses the
complementary identification problem: it derives the
half-row entanglement generator from an independently
specified translation-invariant quasifree row vacuum.
In the finite gauge-invariant quasifree setting the general
state-level identification criterion is
\eqref{eq:physical_corner_test}.
```

## 15.6 Remaining questions

The current opening:

```latex
The present results apply to specified quadratic fermionic
boundary Hamiltonians and to the XX Hamiltonian-limit
network constructed here. Identifying the resulting Gibbs
state with the boundary state of a particular independently
specified planar Boltzmann model requires a separate
calculation.
```

is now incomplete.

Replace by:

```latex
The present results cover the specified XX boundary
Hamiltonian, its Hamiltonian-limit network, and the
independently derived face-centred planar Ising boundary
state and massive Majorana scaling limit.  Whether the XX
network itself admits a microscopic identification with
a particular planar Boltzmann corner remains a separate
question.  For interacting boundary states a quasifree
covariance criterion is generally unavailable.
```

---

# 16. Labels, section numbering, notation and LaTeX

## 16.1 Label collisions

I find no duplicate `\label{...}` keys in the supplied source.

In particular, the new keys such as

```latex
sec:ising_majorana_wedge
thm:physical_ising_corner
thm:massive_majorana_wedge
eq:majorana_wedge_covariance
eq:majorana_geometric_modular_group
eq:majorana_geometric_conjugation
```

are distinct from the earlier `sec:ising`, `eq:bw`, `cor:rindler`, and CAR localization labels.

I also find no evident unresolved internal reference introduced by Section 10.

This is a source-level finding, not a substitute for examining a compilation log.

## 16.2 Section numbering

The section structure is now:

| Section | Title |
|---|---|
| 1 | Introduction |
| 2 | Modular theory and the Rindler wedge |
| 3 | Baxter's corner transfer matrix |
| 4 | The Ising model and thermal CAR modular data |
| 5 | Analytic continuation and reflection positivity |
| 6 | The boundary semigroup and its standard modular group |
| 7 | Exact one-particle structure |
| 8 | The constructive scaling limit |
| 9 | Boundary Hamiltonian data and the physical corner criterion |
| 10 | Identification with the planar Ising corner and the massive Majorana wedge |
| 11 | Conclusion |

The new Section 10 is correctly inserted. The conclusion becomes Section 11 automatically. The unnumbered acknowledgments remain unnumbered.

Because all theorem-like environments share the same counter, the intervening critical remark is 10.5 and the massive Majorana theorem is **10.6**, not 10.2.

The source uses label-based references, so no hard-coded theorem renumbering repair is required.

I recommend adding a missing conclusion label:

```latex
\section{Conclusion}
\label{sec:conclusion}
```

## 16.3 Notation collisions

The following reuse is mathematically legitimate but unnecessarily difficult for readers.

| Symbol | Earlier use | Section 10 use |
|---|---|---|
| \(K_+\) | \(\mathfrak{su}(1,1)\) raising operator | Positive-energy restriction of boost |
| \(K\) | Various generators, subscripts and couplings | Complete elliptic integral \(K(r)\) and boost \(K\) |
| \(T_0\) | Local scalar notation | Elliptic value \(u(1)\), alongside \(T_0^{\mathrm{ref}}\) |
| \(Q\) | Localization projection in Section 4 | Unbounded lattice coordinate |
| \(P\) | First-summand projection in abstract localization | Physical positive-energy projection |
| \(S\) | Tomita operator in Section 2 | Self-dual covariance |
| \(a\) | Annihilation operator notation | Spatial lattice spacing |
| \(N\) | Chain length | Fock particle-number operator |

None of these creates a false identity as presently used. The most serious is \(K_+\).

A minimal repair is to add, before Section 10's physical definitions:

```latex
All one-particle symbols in this section are local to the
specified Ising and Majorana realizations.  In particular,
$P$ denotes a physical polarization, $S$ a self-dual
covariance, and $Q$ the lattice coordinate.  The notation
$K(r)$ denotes the complete elliptic integral, while the
unadorned operator $K$ denotes the continuum boost.
The restriction $K_+=K|_{\cH_+}$ below is unrelated to
the raising operator $K_+$ of Section~\ref{sec:su11}.
```

I would further replace the awkward notation

```latex
k(a)'
```

by a defined complementary modulus:

```latex
k_a=k(a)=e^{-ma},\qquad
k_a'=\sqrt{1-k_a^2}.
```

Then use:

```latex
g_a=4K(k_a').
```

This avoids suggesting differentiation with respect to \(a\).

## 16.4 Scope remark: wrong theorem associated with the network

Remark `rem:ising_majorana_identification_scope` contains:

```latex
whether a
Hamiltonian-limit realization of Theorem~\ref{thm:ctm_exists} carries
the isotropic Ising microscopic weights is an open identification
```

Theorem 9.2 provides abstract boundary-semigroup data, not the Hamiltonian-limit network. The latter is constructed in Theorem 9.3(iii).

Replace the sentence by:

```latex
In particular, whether the XX Hamiltonian-limit network
of Theorem~\ref{thm:agreement}\textup{(iii)} admits an
identification with the microscopic isotropic Ising
weights is a separate question, not a consequence of
\eqref{eq:key_relation} or of spectral agreement.
```

## 16.5 Long theorem and proof headings

Several new `amsthm` proof headings are sufficiently long to risk overfull boxes, especially at the stated margins. For instance:

```latex
\begin{proof}[Proof of Theorem~\ref{thm:massive_majorana_wedge},
part \textup{(d)}: geometric identification and time slice]
```

A safer pattern is:

```latex
\paragraph{Geometric identification and time slice.}
\begin{proof}[Proof of Theorem~\ref{thm:massive_majorana_wedge}
\textup{(d)}, continued]
```

Apply similarly to the two covariance proofs if the log reports overfull headings.

No mathematical conclusion depends on this.

---

# 17. External inputs and their status

The following are applications of existing results, not evidence that the new theorems are merely conditional assertions.

| Input | Status | Assessment |
|---|---|---|
| Tomita–Takesaki theory | ASSUMED | Appropriate standard input. |
| Carleman criterion for Jacobi matrices | ASSUMED | Appropriate; adding a dedicated reference would improve documentation. |
| Strong-resolvent functional calculus and spectral-projection convergence | ASSUMED | Correctly used; existing Reed–Simon reference is appropriate. |
| Strong-\(*\) approximation/Kaplansky density | ASSUMED | Correctly used in the CAR Tomita arguments. |
| Subcritical planar Ising uniqueness | ASSUMED | Appropriate, but should receive a precise statistical-mechanics citation. |
| Critical planar Ising uniqueness | ASSUMED | Needed for the physical interpretation of the critical non-normality remark; should be explicitly introduced and cited. |
| Abstract Bogoliubov equivalence of arbitrary physical corners | Not assumed or proved | Correctly excluded. |
| Bisognano–Wichmann theorem as a proof of the new covariance | Not assumed | Correct: the manuscript independently derives the covariance and geometric implementation. |
| Identification \(A_h\leftrightarrow |W_k|\) with physical coordinates | Not proved | Correctly excluded, apart from the misleading cross-reference identified above. |

The new Section 10 is not circular. Its continuum calculation does not assume the wedge modular formula that it claims to establish.

---

# 18. Final ranked lists

## (1) Minor issues resolved — ranked by importance, with exact LaTeX changes

All of the following admit type-(A) repairs. The longer replacement blocks are given in full in the indicated sections of this report.

1. **Incorrect finite-cylinder seam kernel — proof must change.**  
   `lem:ising_diagonal_row`.

   ```diff
   - Away from the seam, put $F={\cal T}_+(t^{<j},s)$.
   + On an input vector of parity $p$, use
   + $F={\cal T}_p(t^{<j},s)$ for the kernel obtained
   + from ${\cal T}_{-p}A_j$ and ${\cal T}_{-p}F_j$.
   ```

   Replace the complete intervening kernel calculation with the exact sectorwise derivation in §3.2. This proves both antiperiodic intertwiner identities and restores Theorem 10.1.

2. **Abstract and conclusion directly contradict Section 10 — claims must change.**  
   Abstract, introduction, Section 2 and Section 11.

   ```diff
   - Identification with a planar Ising Boltzmann corner or
   - with the vacuum modular data of a relativistic Rindler
   - wedge is neither assumed nor concluded.
   + For a separately specified face-centred planar Ising
   + cut we identify the four-corner Gibbs state and establish
   + the signed massive-Majorana right-wedge modular limit.
   + No microscopic identification with the XX network is
   + asserted.
   ```

   Apply the complete replacement paragraphs in §15 and the Section 2 restriction in §14.1.

3. **Unproved identification with the earlier XX diagonalization — claim must change.**  
   Proof of `thm:physical_ising_corner`.

   ```diff
   - This is also the Fock diagonalisation of
   - Corollary~\ref{cor:aw_exact}.
   + This uses the same fermionic second-quantisation principle
   + as Corollary~\ref{cor:aw_exact}, for the distinct operator
   + $4K(k')|W_k|$.  No identification with $A_h$ is implied.
   ```

4. **Adjoint-domain completeness — proof must change.**  
   `lem:ising_corner_spectrum`.

   Add the surjective candidate restriction and injectivity argument in §5.2, specifically:

   ```latex
   C_R=(1-kB_R)Q_R,\qquad
   (B_Rg)_j=\frac{j}{j+\tfrac12}g_{j+1}.
   ```

   Prove \(C_R\subset W_k^*\), \(\operatorname{Ran}C_R=\ell^2\), and \(\ker W_k^*=0\), hence equality and the claimed domain.

5. **Nonunitary transfer described as a Bogoliubov automorphism — descriptive claim must change.**  
   `lem:ising_diagonal_row`.

   ```diff
   - a Bogoliubov automorphism of the Majorana algebra
   + an invertible implementer of a complex orthogonal
   + transformation of the Majorana generators, inducing
   + an algebraic Clifford automorphism, not in general
   + a $*$-automorphism of the CAR $C^*$-algebra
   ```

6. **Thermodynamic and critical physical identification — proofs must be supplemented.**  
   `lem:ising_diagonal_row`, `rem:ising_critical_non_normality`.

   Add the DLR/local-ratio paragraph in §4.3 and the critical endpoint argument in §7, together with:

   ```latex
   \cite{FriedliVelenik}
   \cite{DuminilCopinSidoraviciusTassion17}
   ```

   The external uniqueness results then have explicit attribution.

7. **Four-corner partial trace insufficiently explicit — definition/proof must be supplemented.**  
   `subsec:physical_ising_corner`.

   Insert the finite-volume density formula of §4.4:

   ```latex
   \rho_{R,N}(s_R,s_R')
   =
   \frac{\sum_{s_L}\Phi_N(s_L,s_R)
         \overline{\Phi_N(s_L,s_R')}}
        {\sum_{s_L,s_R}|\Phi_N(s_L,s_R)|^2}.
   ```

8. **Left-half reflection sign — proof wording must change.**  
   `lem:ising_corner_spectrum`.

   ```diff
   - unitarily equivalent, up to a sign, to the right half
   + unitarily equivalent to the right half, since
   + $T_{\mathrm{lat}}L_kT_{\mathrm{lat}}=L_k$
   ```

   Include the two sign-changing relations for \(Q\) and \(H_k\) in §5.3.

9. **Potentially misleading unbounded form product — proof presentation must change.**  
   Second proof of `eq:majorana_wedge_covariance`.

   Replace the unrestricted product step by:

   ```latex
   E_n e^{-2\pi K_R}S_RE_n=E_n(1-S_R)E_n,
   \qquad E_n=\mathbf1_{[-n,n]}(K_R),
   ```

   followed by bounded inversion on \(E_n\mathcal H_R\), as in §9.2.

10. **Unsupported reference to convergence of positive modular powers — descriptive claim must change.**

   ```diff
   - only the positive powers of their modular operators
   + the modular unitary groups
   ```

   Add:

   ```latex
   No convergence of unbounded positive powers of the
   modular operators is asserted.
   ```

11. **Thermal/self-dual convention dictionary — exposition must be supplemented.**  
   Following `eq:ising_signed_convention`, add:

   ```latex
   \[
    G=\beta A\oplus(-\beta\bar A),\qquad
    (1+e^{-G})^{-1}
    =(1-C_\beta)\oplus\overline{C_\beta}=R,
    \qquad (1-R)R^{-1}=e^{-G}.
   \]
   ```

   This establishes explicitly that the two covariance conventions agree.

12. **Separation argument and closed-operator terminology — proof must be sharpened.**  
   `lem:majorana_polarized_tomita`.

   ```diff
   - Its closed domain is exactly
   + Its domain as a closed antilinear operator is exactly
   ```

   Add:

   ```latex
   If $X\Omega=0$, then $X^*\Omega=0$ by closedness.
   Applying the same implication to $YX^*$ gives
   $XY^*\Omega=0$ for every field polynomial $Y$.
   Cyclicity implies $X=0$.
   ```

13. **Common-space and core qualifications — proofs must be supplemented.**  
   `lem:majorana_joint_scaling` and first covariance proof.

   ```latex
   The full Dirac Hamiltonian uses the unpunctured core
   $C_c^\infty(\R;\C^2)$; the punctured core is used
   only for the boost.
   ```

   Also insert:

   ```latex
   \[
   E_{R,a}S_{R,k(a)}E_{R,a}^*
   =(1+e^{-g_a\widetilde K_{R,a}})^{-1}
     -\tfrac12(1-Q_{R,a}).
   \]
   ```

14. **Incorrect theorem associated with the XX network — cross-reference must change.**  
   `rem:ising_majorana_identification_scope`.

   ```diff
   - Hamiltonian-limit realization of Theorem~\ref{thm:ctm_exists}
   + XX Hamiltonian-limit network of
   + Theorem~\ref{thm:agreement}\textup{(iii)}
   ```

15. **Notation collisions and ambiguous complementary modulus — exposition must change.**  
   Insert the local-notation paragraph of §16.3 and replace:

   ```diff
   - g_a=4K(k(a)').
   + k_a=k(a),\qquad k_a'=\sqrt{1-k_a^2},
   + \qquad g_a=4K(k_a').
   ```

16. **Stale scope statements and revision-history language — editorial claims must change.**  
   Restrict the negative Ising-identification statements in Sections 8–9 to the XX construction. Delete:

   ```latex
   beyond the ``neither assumed nor concluded'' qualification
   of the abstract
   ```

   Apply the revised scope wording in §§14–15. Add:

   ```latex
   \label{sec:conclusion}
   ```

17. **Optional but strongly recommended separation of scaling regimes.**  
   Insert the spectral compatibility condition

   ```latex
   \beta\sqrt{h^2-1}=\epsilon(k)
   ```

   and the asymptotic comparison from §13. This explicitly rules out an unintended fixed-\(\beta\) identification under the two stated tunings.

## (2) Remaining major blockers — ranked

**None remaining for the numbered mathematical claims in their stated scope, conditional on incorporation of the explicit type-(A) repairs above.**

The following are substantive limitations, not minor gaps to disguise as established results:

1. **Microscopic identification of the XX Hamiltonian-limit network with the planar Ising Boltzmann corner remains unproved.** If the intended main conclusion is that these are the same physical corner, this is a major blocker. Spectral agreement alone cannot establish it, and their stated fixed-temperature scaling regimes have different asymptotic level spacings.

2. **An individual Ising quadrant transfer family has not been identified with the exponential of the derived boundary generator.** Theorem 10.1 establishes the normalized four-corner boundary state. Promoting this to an identification of individual finite-parameter CTMs would require a substantial additional argument.

3. **A full scaling limit of the planar Ising spin-field theory has not been established.** Theorem 10.6 establishes the geometric modular data of the specified polarized Majorana scaling construction. It does not prove convergence of order/disorder fields, a full Euclidean reconstruction, or convergence of arbitrary lattice spin observables to a relativistic net.

All three limitations are compatible with the appropriately restricted claims already present in Section 10. They must remain explicit.

**Final assessment:** the new section contains a valid and worthwhile operator-theoretic identification, not merely a formal spectral analogy. Its central physical transfer proof needs the explicit seam correction; its exposition needs substantial reconciliation with the rest of the manuscript. Once those changes are made, I see no reason to downgrade either new principal theorem to a conditional theorem or to reverse the stated modular signs.
