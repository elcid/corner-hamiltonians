# OpenRouter batch referee pass

model: openai/gpt-6.3-astra-20261211 (from batch batch-1797194671-6r0WQxWhI6ZHYqiZNB0j)
effort: (not recorded on resume)
paper: (see batch id batch-1797194671-6r0WQxWhI6ZHYqiZNB0j)

## Review

All three fatal objections are mathematically sound. I would resolve them by **three repairs of type (A)**, rather than by attempting to rebut the referee.

The important point is that the repairs can preserve a substantial modular-theoretic result, not merely a paper about orthogonal polynomials. In particular, one can construct explicitly the standard CAR representation associated with the corner Hamiltonian, compute its modular operator and conjugation, and prove a genuine scaling theorem for those modular data. What cannot be preserved is their identification with the physical Ising wedge without additional input.

| Blocker | Resolution | Does the claim change? | Result retained |
|---|---|---|---|
| F1 | Separate the boundary Hamiltonian from the standard modular Liouvillean | **Yes** | Exact CTM-semigroup/modular-group relation in standard form |
| F2 | Construct the doubled CAR localization space explicitly and prove a finite-corner identification criterion | **Yes** | Explicit CAR modular data, a physical four-corner criterion, and an XX Hamiltonian-limit construction |
| F3 | Construct the actual continuum limits in both the apex and physical coordinates | **Yes** | Laguerre scaling, quasifree covariance convergence, and convergence of signed modular implementers; not BW convergence |

The three replacements below are designed to be compatible with one another.

---

# F1 — Positive CTM Hamiltonian versus full modular Hamiltonian

**Resolution: (A). The claim must change, not merely the proof.**

**Affected labels:**
`eq:mod_ham_geom`, `eq:ctm_from_delta`, `eq:wick_master`, `eq:norm_conv`, `eq:two_sided_def`, `eq:rapidity_norm`, `thm:main`, `def:rot`, `eq:rot_group`, `def:ctm`, `thm:ctm_exists`, `eq:density`, `eq:two_sided`, `eq:mod_rot`, `lem:er`.

## F1.1. Why the present claim cannot be retained

The obstruction is stronger than the spectral symmetry of a modular operator.

Suppose that \((M,\mathcal H,\Omega)\) is standard and that
\[
U(t)=e^{-itL},\qquad L\geq0,
\]
normalizes \(M\) and fixes \(\Omega\). Then, on \(M\Omega\),
\[
SU(t)X\Omega
=U(t)X^*\Omega
=U(t)SX\Omega.
\]
Applying the same argument to \(U(-t)\) gives equality for the closed Tomita operator. Its polar decomposition therefore gives
\[
JU(t)J=U(t).
\]
Since \(J\) is antiunitary,
\[
e^{itJLJ}=e^{-itL},
\]
and consequently
\[
JLJ=-L.
\]
Positivity implies \(L=0\).

Thus even replacing the assertion \(L=-\log\Delta\) by the weaker assertion that \(L\) generates a vacuum-preserving automorphism group does not solve the problem.

The repair must move the positive generator **off the standard GNS Hilbert space**.

## F1.2. Corrected principal claim

Let \(\mathcal F\) be the boundary Hilbert space, and let
\[
H_{\partial}\geq0,\qquad
\inf\operatorname{spec}H_{\partial}=0.
\]
Suppose
\[
Z_\beta=\operatorname{Tr}_{\mathcal F}e^{-\beta H_{\partial}}<\infty,
\qquad \beta>0.
\]

Define the normalized boundary semigroup and the Gibbs density by
\[
B(u)=e^{-uH_{\partial}},\qquad
\rho_\beta=Z_\beta^{-1}B(\beta).
\]

The standard representation of the boundary Gibbs state is
\[
\mathcal H_\beta
=\operatorname{HS}(\mathcal F)
\simeq\mathcal F\otimes\overline{\mathcal F},
\qquad
\Omega_\beta=\rho_\beta^{1/2}.
\]

The corrected correspondence is
\[
\boxed{
\begin{aligned}
H_{\partial}&\geq0,\\
K_\beta:=-\log\Delta_\beta
&=\beta\left(
H_{\partial}\otimes1-
1\otimes\overline{H_{\partial}}
\right),\\
\Delta_\beta^{it}
&=e^{-i\beta tH_{\partial}}
 \otimes e^{i\beta t\overline{H_{\partial}}},\\
\sigma_t^\beta(X)
&=e^{-i\beta tH_{\partial}}X
  e^{i\beta tH_{\partial}}.
\end{aligned}}
\]

The positive boundary Hamiltonian generates the modular automorphism **by conjugation on the boundary algebra**. The standard implementing group has a signed generator.

This is an exact result, including for the infinite-dimensional boundary Fock space when the Gibbs operator is trace class.

## F1.3. Complete proof sketch

Let \(\{e_j\}\) diagonalize \(\rho_\beta\), with eigenvalues \(p_j>0\), and write
\[
E_{jk}=|e_j\rangle\langle e_k|.
\]
The matrix units form an orthonormal basis of \(\operatorname{HS}(\mathcal F)\).

The vector \(\rho_\beta^{1/2}\) is separating because \(\rho_\beta\) has dense range. It is cyclic because
\[
E_{jk}\rho_\beta^{1/2}
=\sqrt{p_k}\,E_{jk}.
\]
The Tomita operator therefore satisfies
\[
SE_{jk}
=\sqrt{\frac{p_j}{p_k}}\,E_{kj}.
\]
Its polar decomposition is
\[
JX=X^*,\qquad
\Delta_\beta E_{jk}=\frac{p_j}{p_k}E_{jk}.
\]
These formulas determine the closed operators; the finite matrix units are a core for the diagonal modular operator and its square root.

Writing \(H_{\partial}e_j=E_je_j\), one obtains
\[
\frac{p_j}{p_k}
=e^{-\beta(E_j-E_k)}.
\]
All the displayed modular formulas follow.

The analytic continuation is also immediate, but must be formulated as a **strong boundary value**:
\[
\operatorname*{s-lim}_{\epsilon\downarrow0}
B(\epsilon+i\beta t)
=e^{-i\beta tH_{\partial}}.
\]
Indeed, for each \(\xi\in\mathcal F\),
\[
\left\|
[B(\epsilon+i\beta t)-e^{-i\beta tH_{\partial}}]\xi
\right\|^2
=
\int_0^\infty |e^{-\epsilon x}-1|^2\,d\mu_\xi(x)
\longrightarrow0.
\]
Taking the tensor product of this boundary value with its conjugate gives the standard modular group.

No analyticity across the imaginary axis, elliptic periodicity, boost commutator, or thermodynamic convergence assumption is needed.

## F1.4. Exact LaTeX replacement for `thm:main`

Replace the normalization discussion preceding `thm:main`, Table `tab:dictionary`, and the entire theorem and proof by the following.

```latex
\section{The boundary semigroup and its standard modular group}
\label{sec:main}

We distinguish the positive boundary Hamiltonian $H_\partial$
from the generally signed standard modular Hamiltonian $K_\beta$.
The symbol $\Delta_\beta$ will always denote a Tomita--Takesaki
modular operator, never an unnormalised density matrix.

\begin{theorem}[Boundary semigroup and standard modular data]
\label{thm:main}
Let $H_\partial\geq0$ be self-adjoint on a separable
Hilbert space $\mathcal F$, with
$\inf\operatorname{spec}H_\partial=0$, and suppose that
\[
 Z_\beta=\tr_{\mathcal F}e^{-\beta H_\partial}<\infty
\]
for some $\beta>0$. Set
\begin{equation}\label{eq:norm_conv}
 B(z)=e^{-zH_\partial},\qquad
 \rho_\beta=Z_\beta^{-1}B(\beta).
\end{equation}
Let $\omega_\beta(X)=\tr_{\mathcal F}(\rho_\beta X)$ on
$B(\mathcal F)$.

\begin{enumerate}
\item The standard representation is
\[
 \mathcal H_\beta=\operatorname{HS}(\mathcal F)
 \simeq\mathcal F\otimes\overline{\mathcal F},
 \qquad
 \pi_\beta(X)Y=XY,\qquad
 \Omega_\beta=\rho_\beta^{1/2}.
\]
Its modular data are
\begin{equation}\label{eq:two_sided_def}
 \Delta_\beta
 =\rho_\beta\otimes\overline{\rho_\beta}^{\,-1},
 \qquad J_\beta Y=Y^*,
\end{equation}
where the tensor product is understood by spectral calculus.
In particular,
\begin{equation}\label{eq:ctm_from_delta}
 K_\beta:=-\log\Delta_\beta
 =\beta\bigl(H_\partial\otimes\mathbf1
 -\mathbf1\otimes\overline{H_\partial}\bigr).
\end{equation}

\item The modular automorphism group of the boundary state is
\begin{equation}\label{eq:thm_flow}
 \sigma_t^\beta(X)
 =e^{-i\beta tH_\partial}X e^{i\beta tH_\partial}.
\end{equation}
In particular, $\sigma_t^\beta(B(u))=B(u)$ for $u\geq0$.

\item The map $z\mapsto B(z)$ is bounded and norm-holomorphic
on $\Re z>0$, and its strong boundary values satisfy
\begin{equation}\label{eq:thm_wick}
 V_\beta(t):=
 \operatorname*{s-lim}_{\epsilon\downarrow0}
 B(\epsilon+i\beta t)=e^{-i\beta tH_\partial}.
\end{equation}
The standard modular group is
\begin{equation}\label{eq:wick_master}
 \boxed{\Delta_\beta^{it}
 =V_\beta(t)\otimes\overline{V_\beta(t)}.}
\end{equation}
\end{enumerate}
\end{theorem}

\begin{proof}
Choose an eigenbasis $(e_j)$ of the faithful trace-class
operator $\rho_\beta$, with eigenvalues $p_j>0$.
Writing $E_{jk}=|e_j\rangle\langle e_k|$, we have
$E_{jk}\rho_\beta^{1/2}=\sqrt{p_k}E_{jk}$.
Thus $\Omega_\beta$ is cyclic and separating, and the
Tomita operator satisfies
\[
 SE_{jk}=\sqrt{p_j/p_k}\,E_{kj}.
\]
The finite matrix units form a core for the corresponding
weighted permutation operator. Its polar decomposition gives
$J_\beta Y=Y^*$ and
$\Delta_\beta E_{jk}=(p_j/p_k)E_{jk}$.
Since $p_j=Z_\beta^{-1}e^{-\beta E_j}$,
where $H_\partial e_j=E_je_j$, this proves
(\ref{eq:two_sided_def})--(\ref{eq:ctm_from_delta}).
Conjugating left multiplication by $\Delta_\beta^{it}$
gives (\ref{eq:thm_flow}).

Norm-holomorphy on the open right half-plane follows from
the spectral theorem and the bounds
$\sup_{x\geq0}x^k e^{-\epsilon x}<\infty$ for
$\epsilon>0$. For $\xi\in\mathcal F$,
\[
 \|(B(\epsilon+i\beta t)-e^{-i\beta tH_\partial})\xi\|^2
 =\int_0^\infty |e^{-\epsilon x}-1|^2\,d\mu_\xi(x)
 \longrightarrow0
\]
by dominated convergence. The tensor-product formula follows
from (\ref{eq:ctm_from_delta}).
\end{proof}

\begin{remark}
The positive operator $H_\partial$ is not $K_\beta$.
Indeed $J_\beta K_\beta J_\beta=-K_\beta$.
The identification of a particular Boltzmann corner with
$B(u)$, and the identification of a scaling limit with
a relativistic wedge, are separate problems.
\end{remark}
```

The conjugate-space notation in `eq:wick_master` matters:
\[
\overline{V_\beta(t)}
=e^{+i\beta t\overline{H_{\partial}}}.
\]
One should not replace it indiscriminately by the inverse of an operator acting on the original boundary Hilbert space.

## F1.5. Exact replacement of (C2) and `thm:ctm_exists`

Delete `def:rot`, `eq:rot_group`, and `def:ctm` in their present form. The proposed continuous geometric rotation is not constructed by the manuscript.

Replace those definitions and `thm:ctm_exists` with:

```latex
\begin{definition}[Boundary Hamiltonian data]\label{def:ctm}
Boundary Hamiltonian data consist of a Hilbert space
$\mathcal F$, a self-adjoint operator $H_\partial\geq0$
with $\inf\operatorname{spec}H_\partial=0$, and a scalar
function $\tau:[0,\infty)\to(0,\infty)$ with $\tau(0)=1$.
The associated boundary family is
\begin{equation}\label{eq:ctm_def}
 A_H(u)=\tau(u)e^{-uH_\partial},\qquad u\geq0.
\end{equation}
Whether $A_H$ is a Boltzmann corner transfer matrix is an
additional model-dependent assertion.
\end{definition}

\begin{theorem}[Boundary semigroup and fermionic Gibbs state]
\label{thm:ctm_exists}
For the data of Definition~\ref{def:ctm},
$\|A_H(u)\|=\tau(u)$ and
\begin{equation}\label{eq:semigroup}
 A_H(u)A_H(v)
 =\frac{\tau(u)\tau(v)}{\tau(u+v)}A_H(u+v).
\end{equation}
If $Z_\beta=\tr e^{-\beta H_\partial}<\infty$, the associated
Gibbs density is
\begin{equation}\label{eq:density}
 \rho_\beta
 =\frac{A_H(\beta)}{\tr A_H(\beta)}
 =\frac{e^{-\beta H_\partial}}{Z_\beta},
\end{equation}
and its standard modular group is that of
Theorem~\ref{thm:main}.

For the fermionic Hamiltonian
$H_\partial=d\Gamma(A_h)$, $h>1$, of
Corollary~\ref{cor:aw_exact}, put $\Delta_h=\sqrt{h^2-1}$.
Then
\begin{equation}\label{eq:fermionic_partition}
 Z_\beta
 =\prod_{j=0}^\infty
 \left(1+e^{-\beta(2j+1)\Delta_h}\right)<\infty.
\end{equation}
\end{theorem}

\begin{proof}
The norm and semigroup assertions follow from spectral
calculus. The density and modular formulas follow from
Theorem~\ref{thm:main}. For the last assertion, diagonalise
$A_h$ and use the occupation numbers $n_j\in\{0,1\}$.
Monotone convergence of the finite-mode partition functions
gives the product, which converges since
\[
 \log Z_\beta\leq
 \sum_{j\geq0}e^{-\beta(2j+1)\Delta_h}
 =\frac{e^{-\beta\Delta_h}}{1-e^{-2\beta\Delta_h}}.
\]
\end{proof}
```

This also corrects the statistics error. The example at \(\Delta_h=0.4583,\ \beta=1\) should read \(Z_\beta\simeq2.40658\), not \(4.34\).

### Necessary consequential edits

- In `eq:mod_ham_geom`, replace the left-hand side \(H_\Delta\) by \(K_R^{\rm formal}\) and describe the integral as the formal right-wedge contribution, not the full vacuum modular generator. Keep `eq:bw_ham` as a statement about the signed global boost.
- Delete `eq:rapidity_norm` as a claimed convergence theorem.
- Replace the KMS strip in §2.1 by
  ```latex
  -1<\Im z<0,\qquad
  F_{AB}(t-i)=\langle\Omega,\sigma_t(B)A\Omega\rangle.
  ```
- Delete the spectral-shift conclusion following `lem:kms`.
- Replace `lem:er` by a lemma asserting only positivity of the reflected kernel in `eq:rp_ineq`, retaining its elementary sum-of-squares proof. Its direct sum is not the Gibbs GNS space.
- In `sec:refl_pos`, require a **unitary** reflection in the definition of the complex reflection-positive space. The antiunitary involution in the realization criterion is a different operator.
- Replace the claims of bounded-operator continuation across the imaginary axis in `sec:analyticity` by `eq:thm_wick`.
- Remove the claimed persistence of the tensor-product formula in a general type III limit from `sec:trace_type`.

**What F1 establishes:** the Euclidean boundary semigroup determines an exact standard modular group after doubling. It does not establish the geometric origin of that semigroup. That is F2.

---

# F2 — Identification of the physical corner and its CAR modular data

**Resolution: (A). The claim must change, not merely the proof.**

**Affected labels:**
`eq:tp_restriction`, `eq:ctm_from_cliff`, `eq:polarization`, `tab:palmer_modular`, `eq:generic`, `eq:delta_p`, hypothesis (H) in `thm:main`, `eq:pt_ham`, `eq:pt_tridiag`, `cor:aw_exact`, `thm:agreement`.

There are two logically independent identifications in the original manuscript:

1. The identification of a physical Boltzmann corner with a positive fermionic semigroup.
2. The identification of the Gibbs state of that semigroup with CAR modular data.

The second identification can be constructed completely. The first can be established for a specified Hamiltonian-limit network and tested by an exact criterion for a given physical corner. It cannot presently be asserted for Palmer's Ising transfer matrix.

## F2.1. Construct the missing localization projection explicitly

Here is a concrete replacement for hypothesis (H). It gives actual projections \(P,Q\), an actual localized CAR algebra, the vacuum covariance, and its modular operator.

Let
\[
\mathcal K=\ell^2(\mathbb N_0),\qquad A=A_h,\qquad h>1,
\]
and fix \(\beta>0\).

The boundary Gibbs state of
\[
H_\partial=d\Gamma(A)
\]
is gauge-invariant quasifree, with covariance
\[
\boxed{C_\beta=(1+e^{\beta A})^{-1}.}
\]

This follows directly by diagonalizing the occupation numbers:
\[
\omega_\beta(a_j^*a_k)
=\delta_{jk}\frac{1}{1+e^{\beta\varepsilon_j}}.
\]

Now introduce the **doubled one-particle space**
\[
p=\mathcal K\oplus\overline{\mathcal K}
\]
and the antiunitary involution
\[
j(f\oplus\bar g)=g\oplus\bar f.
\]

Define
\[
R=(1-C_\beta)\oplus\overline{C_\beta}.
\]
Then
\[
0\leq R\leq1,\qquad
\ker R=\ker(1-R)=0,\qquad
jRj=1-R.
\]

Introduce the self-dual CAR reference space
\[
\mathfrak h=p\oplus\bar p,
\qquad
\mathfrak c(x\oplus\bar y)=y\oplus\bar x,
\]
with \(P\) the projection onto its first summand.

Define the map
\[
V:p\longrightarrow\mathfrak h,\qquad
Vx=R^{1/2}x\oplus\overline{R^{1/2}jx},
\]
and set
\[
q=Vp,\qquad Q=VV^*.
\]

This is the missing explicit localization construction for the **thermal boundary model**.

Indeed,
\[
\|Vx\|^2
=\langle x,Rx\rangle+\langle jx,Rjx\rangle
=\|x\|^2,
\]
so \(V\) is an isometry. Moreover,
\[
\mathfrak cV=Vj,
\]
so \(q\) is closed and conjugation invariant.

Most importantly,
\[
\boxed{PQP|_p=R.}
\]

The two generic-position conditions follow immediately:

- If \(Vx\in p\), then \(R^{1/2}jx=0\), hence \(x=0\).
- If \(y\in p\cap q^\perp\), then \(R^{1/2}y=0\), hence \(y=0\).

The CAR graph formula in `eq:delta_p` therefore gives
\[
\begin{aligned}
\delta_\beta
&=(1-R)R^{-1}\\
&=
\left[C_\beta(1-C_\beta)^{-1}\right]
\oplus
\overline{\left[(1-C_\beta)C_\beta^{-1}\right]}\\
&=
\boxed{e^{-\beta A}\oplus e^{+\beta\bar A}}.
\end{aligned}
\]
The graph formula is understood on \(\operatorname{Ran}R\).

Consequently,
\[
\boxed{
\Delta_\beta=\Gamma(\delta_\beta),\qquad
-\log\Delta_\beta
=d\Gamma(\beta A\oplus-\beta\bar A).
}
\]

This has exactly the signed spectrum required by F1.

Notice that the contraction \(e^{-\beta A}\) is now a restriction to the genuine proper summand
\[
\mathcal K\oplus0\subset p,
\]
not a purported further restriction of \(p\) to itself.

## F2.2. Verify that the constructed state is the desired Gibbs state

On \(\mathcal F_-(p)\), define
\[
b_\beta^*(f)
=
a^*((1-C_\beta)^{1/2}f\oplus0)
+
a(0\oplus\overline{C_\beta^{1/2}f}).
\]

The CAR give
\[
\{b_\beta(f),b_\beta^*(g)\}
=\langle f,g\rangle,
\]
and the doubled Fock vacuum satisfies, using the convention that the inner product is linear in its second entry,
\[
\langle\Omega,b_\beta^*(f)b_\beta(g)\Omega\rangle
=\langle g,C_\beta f\rangle.
\]

Because these are linear combinations of Fock creation and annihilation operators, the vacuum state is quasifree. It is therefore precisely the gauge-invariant quasifree state of covariance \(C_\beta\).

On the original boundary Fock space, the Gibbs trace calculation gives the same quasifree state. Equality of the two states on the CAR algebra and uniqueness of the cyclic GNS representation identify the doubled realization with the Hilbert–Schmidt realization from F1.

This is a proof of the representation identification, rather than an inference from equality of spectra.

For the modular conjugation, the one-particle Tomita operator satisfies
\[
s(R^{1/2}x)=R^{1/2}jx
=j(1-R)^{1/2}x.
\]
Hence
\[
s=j\delta_\beta^{1/2}.
\]
In particular, \(j\) really is antiunitary; there is no linearity defect of the kind present in §4.7.

The many-particle conjugation, with the displayed CAR convention, is the reversal extension
\[
J(\xi_1\wedge\cdots\wedge\xi_n)
=j\xi_n\wedge\cdots\wedge j\xi_1,
\qquad J\Omega=\Omega.
\]
This follows by applying the Tomita map to Wick-ordered products and using reversal under the adjoint. Finite wedges of one-particle spectral-cutoff vectors provide the corresponding Tomita core.

## F2.3. Exact LaTeX replacement for `sec:ising_car`

Delete the paragraphs beginning “Palmer's construction in CAR language” through the end of §4.7, including the old `eq:generic`, `eq:delta_p`, and “Explicit modular conjugation.”

Replace them by:

```latex
\subsection{Explicit CAR modular data for the boundary Gibbs state}
\label{sec:ising_car}

\begin{theorem}[Thermal CAR localization]\label{thm:car_corner}
Let $\mathcal K$ be a separable one-particle Hilbert space,
$A\geq0$ self-adjoint, and $\beta>0$. Put
\begin{equation}\label{eq:corner_covariance}
 C_\beta=(1+e^{\beta A})^{-1},
 \qquad p=\mathcal K\oplus\overline{\mathcal K}.
\end{equation}
On $p$ define
\[
 j(f\oplus\bar g)=g\oplus\bar f,\qquad
 R=(1-C_\beta)\oplus\overline{C_\beta}.
\]
Let $\mathfrak h=p\oplus\bar p$ with conjugation
$\mathfrak c(x\oplus\bar y)=y\oplus\bar x$, and let $P$
project onto the first summand. Define
\[
 Vx=R^{1/2}x\oplus\overline{R^{1/2}jx},
 \qquad q=Vp,\qquad Q=VV^*.
\]
Then $V$ is an isometry, $q$ is closed and
$\mathfrak c$-invariant, and
\begin{equation}\label{eq:generic}
 p\cap q=p\cap q^\perp=\{0\},
 \qquad PQP|_p=R.
\end{equation}
The vacuum is cyclic and separating for the associated
self-dual CAR algebra $M(q)$ on $\mathcal F_-(p)$.
Its one-particle modular operator is
\begin{equation}\label{eq:delta_p}
 \delta_\beta=(1-R)R^{-1}
 =e^{-\beta A}\oplus e^{\beta\bar A}.
\end{equation}
The standard modular operator and generator are
\begin{equation}\label{eq:car_modular_group}
 \Delta_\beta=\Gamma(\delta_\beta),\qquad
 -\log\Delta_\beta
 =d\Gamma(\beta A\oplus-\beta\bar A).
\end{equation}
The represented CAR generators are
\begin{equation}\label{eq:aw_car_generators}
 b_\beta^*(f)=
 a^*((1-C_\beta)^{1/2}f\oplus0)
 +a(0\oplus\overline{C_\beta^{1/2}f}).
\end{equation}
The vacuum state is gauge-invariant quasifree with covariance
$C_\beta$. If $\tr_{\mathcal F_-(\mathcal K)}
e^{-\beta d\Gamma(A)}<\infty$, it is unitarily equivalent
in GNS representation to the boundary Gibbs state of
Theorem~\ref{thm:main}.
\end{theorem}

\begin{proof}
Functional calculus gives $jRj=1-R$ and
$\ker R=\ker(1-R)=0$. Thus
\[
 \|Vx\|^2=\langle x,Rx\rangle+
 \langle jx,Rjx\rangle=\|x\|^2,
 \qquad \mathfrak cV=Vj.
\]
Since $PV=R^{1/2}$, one has $PQP|_p=R$.
The injectivity of $R^{1/2}$ proves both intersections
in (\ref{eq:generic}) are trivial.

The CAR modular graph theorem~\cite{Lledo09} now gives
\[
 \operatorname{gra}\delta_\beta
 =\{(Rx,(1-R)x):x\in p\}.
\]
Substitution of (\ref{eq:corner_covariance}) proves
(\ref{eq:delta_p}), and second quantisation gives
(\ref{eq:car_modular_group}). The one-particle Tomita map
satisfies
\[
 sR^{1/2}x=R^{1/2}jx=j(1-R)^{1/2}x,
\]
so its polar conjugation is $j$.

The CAR applied to (\ref{eq:aw_car_generators}) give
\[
 \langle\Omega,b_\beta^*(f)b_\beta(g)\Omega\rangle
 =\langle g,C_\beta f\rangle .
\]
The state is quasifree by the vacuum Wick rule.
In the trace-class case, diagonalising $A$ gives independent
fermionic occupation probabilities
$(1+e^{\beta\varepsilon_j})^{-1}$ in the Gibbs state.
The covariances, and hence all CAR correlation functions,
coincide. Uniqueness of the cyclic GNS representation
establishes the asserted equivalence.
\end{proof}

\begin{remark}\label{rem:localization_scope}
The subspace $q$ above is constructed from the thermal
covariance. It is not identified here with the geometric
quadrant subspace of a planar Ising transfer-matrix
representation. Such an identification requires an
independent calculation of the physical corner covariance.
\end{remark}
```

This replaces (H) by a theorem. It also clarifies something important for F3: the CAR construction itself does not require trace class. Trace class is needed only for its realization as the normal Gibbs density on the original irreducible Fock space.

## F2.4. The physical corner: prove an identification criterion

The preceding construction does not yet identify the thermal state with the physical state of a quadrant. To avoid replacing one assumption with another, the manuscript should provide an exact test involving the actual Boltzmann contraction.

Let \(X_N\) be the finite half-plane amplitude obtained by contracting two adjacent quadrants with fixed external boundary conditions. Reflection of the lower half-plane gives the four-corner boundary operator
\[
D_N=X_NX_N^*.
\]

The normalized reduced density is
\[
\boxed{
\rho_N^{\rm phys}
=\frac{X_NX_N^*}{\operatorname{Tr}(X_NX_N^*)}.
}
\]

This is not a modular assumption: it follows from the contraction of the physical Boltzmann sums. Explicitly, if \(a,a'\) label the open cut and \(b\) the summed boundary,
\[
(D_N)_{aa'}
=\sum_b(X_N)_{ab}\overline{(X_N)_{a'b}}.
\]

In a reflection-symmetric situation with four identical positive corners \(A_N\),
\[
D_N=A_N^4.
\]

Suppose the physical boundary state, in a specified Jordan–Wigner identification, is gauge-invariant quasifree. Compute its actual matrix of correlations,
\[
(C_N^{\rm phys})_{mn}
=\operatorname{Tr}(\rho_N^{\rm phys}c_n^*c_m).
\]
For a faithful state,
\[
0<C_N^{\rm phys}<1.
\]

Then the one-particle entanglement Hamiltonian is exactly
\[
\boxed{
k_N^{\rm phys}
=\log\left[(1-C_N^{\rm phys})(C_N^{\rm phys})^{-1}\right].
}
\]

The precise physical agreement criterion is
\[
\boxed{
\rho_N^{\rm phys}
=\frac{e^{-\beta d\Gamma(A_N)}}
       {\operatorname{Tr}e^{-\beta d\Gamma(A_N)}}
\quad\Longleftrightarrow\quad
C_N^{\rm phys}=(1+e^{\beta A_N})^{-1}.
}
\]

Here quasifreeness and gauge invariance are indispensable. Without them, two-point functions alone do not determine the state.

**Proof.** Diagonalize \(C_N^{\rm phys}\) with eigenvalues \(c_j\in(0,1)\). The quasifree state is the product state with occupation probabilities \(c_j\). Its density in that mode basis is
\[
\bigotimes_j
\begin{pmatrix}
1-c_j&0\\0&c_j
\end{pmatrix}.
\]
Writing
\[
k_j=\log\frac{1-c_j}{c_j}
\]
gives the normalized exponential of \(\sum_jk_jn_j\). This proves both directions.

This is the missing operator-level test. It does not compare only eigenvalues, and it fixes the normalization of the corner parameter through the actual four-corner product.

## F2.5. A nontrivial Hamiltonian-limit agreement theorem for the manuscript's XX model

There is a further result that can be proved without importing an unverified Palmer identification.

Take `eq:pt_ham` at \(\lambda=1\), with the Jordan–Wigner convention
\[
\sigma_n^z=2c_n^*c_n-1.
\]
Then
\[
\sigma_n^x\sigma_{n+1}^x+
\sigma_n^y\sigma_{n+1}^y
=2(c_n^*c_{n+1}+c_{n+1}^*c_n).
\]

Define the two-site one-particle matrix
\[
b_n=h(|n\rangle\langle n|+|n+1\rangle\langle n+1|)
+|n\rangle\langle n+1|+|n+1\rangle\langle n|
\]
and
\[
A_{h,N}^{\rm bond}=\sum_{n=1}^{N-1}n b_n.
\]

Direct substitution gives
\[
\boxed{
H_N=2d\Gamma(A_{h,N}^{\rm bond})
-2h\sum_{n=1}^{N-1}n\,\mathbf1.
}
\]

This fixes both the missing factor of two and the vacuum-energy subtraction.

The matrix entries are
\[
(A_{h,N}^{\rm bond})_{n,n+1}=n,
\]
and
\[
(A_{h,N}^{\rm bond})_{nn}
=\begin{cases}
h(2n-1),&1\leq n<N,\\
h(N-1),&n=N.
\end{cases}
\]

The last entry is exactly the endpoint correction identified by the referee.

Now stagger the one-particle space by
\[
S_N e_n=(-1)^{n-1}e_n.
\]
The local matrix becomes
\[
b^-=\begin{pmatrix}h&-1\\-1&h\end{pmatrix}.
\]
Its exponential is entrywise nonnegative:
\[
e^{-s b^-}
=e^{-sh}
\begin{pmatrix}
\cosh s&\sinh s\\
\sinh s&\cosh s
\end{pmatrix}.
\]

Its fermionic second quantization on the two-site occupation basis is the explicit positive-weight matrix
\[
R(s)=
\begin{pmatrix}
1&0&0&0\\
0&e^{-sh}\cosh s&e^{-sh}\sinh s&0\\
0&e^{-sh}\sinh s&e^{-sh}\cosh s&0\\
0&0&0&e^{-2sh}
\end{pmatrix}.
\]

Let \(R_n(s)\) denote this local operator on bond \(n,n+1\), and define a triangular layer
\[
T_N(s)=\prod_{k=1}^{N-1}\prod_{n=k}^{N-1}R_n(s)
\]
with the indicated fixed ordering. Each bond \(n\) occurs exactly \(n\) times. Hence
\[
T_N(s)
=1-s\,d\Gamma(S_NA_{h,N}^{\rm bond}S_N)+O(s^2)
\]
in norm at fixed \(N\).

The genuine Hamiltonian-limit statement is therefore
\[
\boxed{
\lim_{M\to\infty}T_N(u/M)^M
=e^{-u\,d\Gamma(S_NA_{h,N}^{\rm bond}S_N)}.
}
\]

This follows from the finite-dimensional product formula, not by exponentiating a first derivative without controlling higher orders.

Finally, \(A_{h,N}^{\rm bond}\), extended by zero on the orthogonal complement of the first \(N\) sites, converges to \(A_h\) in strong resolvent sense: on every finitely supported vector the two operators agree eventually, and \(c_{00}\) is an operator core for \(A_h\). Positivity of the finite bond operators for \(h>1\) gives convergence of their bounded heat semigroups as well.

Thus an explicit positive-weight free-fermion transfer network does produce the Jacobi Hamiltonian in the stated Hamiltonian limit. This is substantially stronger than merely postulating the exponential.

It is **not** a proof that this network is Baxter's original finite quadrant at finite spectral parameter, or that it is Palmer's row-transfer construction.

## F2.6. Exact replacement for `thm:agreement`

Replace the existing theorem and its proof by:

```latex
\begin{theorem}[Physical boundary criterion and XX Hamiltonian limit]
\label{thm:agreement}
\begin{enumerate}
\item Let $X_N$ be the two-quadrant amplitude of a finite
reflection-symmetric Boltzmann network. Its boundary density is
\[
 \rho_N^{\rm phys}
 =\frac{X_NX_N^*}{\tr(X_NX_N^*)}.
\]
Suppose that, in a specified fermionic identification, this
state is faithful and gauge-invariant quasifree, with covariance
$C_N^{\rm phys}$. Then
\begin{equation}\label{eq:physical_corner_test}
 \rho_N^{\rm phys}
 =\frac{e^{-\beta d\Gamma(B_N)}}
        {\tr e^{-\beta d\Gamma(B_N)}}
 \quad\Longleftrightarrow\quad
 C_N^{\rm phys}=(1+e^{\beta B_N})^{-1}.
\end{equation}

\item For the Hamiltonian (\ref{eq:pt_ham}) at $\lambda=1$,
use the Jordan--Wigner convention
$\sigma_n^z=2c_n^*c_n-1$. Set
\[
 b_n=h(|n\rangle\langle n|+|n+1\rangle\langle n+1|)
 +|n\rangle\langle n+1|+|n+1\rangle\langle n|,
 \qquad B_N=\sum_{n=1}^{N-1}n b_n.
\]
Then
\begin{equation}\label{eq:xx_boundary_correction}
 \frac12\left(H_N+2h\sum_{n=1}^{N-1}n\,\mathbf1\right)
 =d\Gamma(B_N).
\end{equation}
In particular, $(B_N)_{NN}=h(N-1)$, whereas the interior
diagonal is $h(2n-1)$.

\item Let $S_Ne_n=(-1)^{n-1}e_n$ and
$R_n(s)=\Gamma(e^{-sS_N b_n S_N})$. Define
\[
 T_N(s)=\prod_{k=1}^{N-1}\prod_{n=k}^{N-1}R_n(s).
\]
These are transfer layers with nonnegative local occupation-basis
weights, and
\begin{equation}\label{eq:xx_trotter}
 \lim_{M\to\infty}T_N(u/M)^M
 =e^{-u\,d\Gamma(S_NB_NS_N)}
\end{equation}
in norm at fixed $N$. The unstaggered $B_N$, embedded by zero
outside the first $N$ sites, converge to $A_h$ in strong
resolvent sense as $N\to\infty$.
\end{enumerate}
\end{theorem}

\begin{proof}
For (i), reflection and contraction along the common boundary
give $(X_NX_N^*)_{aa'}=\sum_b(X_N)_{ab}
\overline{(X_N)_{a'b}}$. Diagonalising the covariance of a
faithful gauge-invariant quasifree state gives occupation
probabilities $c_j\in(0,1)$ and one-particle entanglement
energies $\log((1-c_j)/c_j)$. This proves
(\ref{eq:physical_corner_test}).

For (ii), the Jordan--Wigner image of
$\sigma_n^x\sigma_{n+1}^x+\sigma_n^y\sigma_{n+1}^y$
is $2(c_n^*c_{n+1}+c_{n+1}^*c_n)$.
Substitution of the field term proves
(\ref{eq:xx_boundary_correction}).

For (iii), the nontrivial two-site one-particle block is
\[
 e^{-sh}
 \begin{pmatrix}\cosh s&\sinh s\\
                 \sinh s&\cosh s\end{pmatrix}.
\]
Its exterior powers have nonnegative matrix entries, the
two-particle block being $e^{-2sh}$. Bond $n$ occurs $n$
times in the triangular layer, so
\[
 T_N(s)=\mathbf1-s\,d\Gamma(S_NB_NS_N)+O_N(s^2).
\]
The finite-dimensional product formula proves
(\ref{eq:xx_trotter}). Finally, on every finitely supported
vector $B_N$ agrees eventually with $A_h$. Since this is
an operator core for $A_h$, the asserted strong resolvent
convergence follows.
\end{proof}

\begin{remark}
The product limit above specifies a positive-weight
Hamiltonian-limit network. Equality with a separately
specified Baxter corner at finite spectral parameter, or
with the physical planar Ising corner, is not asserted.
For such a network the required state-level identification
is (\ref{eq:physical_corner_test}).
\end{remark}
```

### Necessary consequential edits

1. **Delete** `eq:tp_restriction` as a consequence attributed to Palmer. The manuscript has no calculation of a quadrant-induced transformation establishing it.

2. Replace `eq:ctm_from_cliff` with the purely mathematical identity
   ```latex
   \begin{equation}\label{eq:ctm_from_cliff}
     B_h(u):=\Gamma(e^{-uA_h})
     =e^{-u\,d\Gamma(A_h)}.
   \end{equation}
   ```

3. Delete `tab:palmer_modular`. Its entries are precisely the unproved identifications at issue.

4. Delete the claim that a transfer-matrix spectral gap is equivalent to `eq:generic`. In the explicit thermal construction above, generic position is proved directly, without such an equivalence.

5. Rename the subsection containing `cor:aw_exact`:
   ```latex
   \subsection{Exact fermionic Fock-space diagonalisation}
   ```
   and rename the corollary
   ```latex
   \begin{corollary}[Exact fermionic diagonalisation, $h>1$]
   \label{cor:aw_exact}
   ```
   The actual thermal doubling is now `thm:car_corner`, not `cor:aw_exact`.

6. Remove the specific uniformization and exchange-conjugation argument in `eq:uni_ising` and its subsequent use as evidence for the modular identification. The explicit \(j\) above replaces the need for that argument.

7. Remove the Kyoto agreement remark following `thm:agreement`, including the unsupported operator identity `eq:ctm_voa`.

**What F2 establishes:** an explicit, noncircular CAR modular construction for the boundary Gibbs state; a necessary and sufficient covariance test for physical agreement; and an actual positive-weight XX Hamiltonian-limit realization with correct normalization and boundary term.

**What remains open:** verification of `eq:physical_corner_test` for the independently defined physical Ising corner. The manuscript must not continue to claim that this has been established.

---

# F3 — Relativistic massive wedge scaling limit

**Resolution: (A). The claim must change. The spectral scaling theorem itself can be retained with a replacement proof.**

**Affected labels:**
`eq:mass_lat`, `eq:key_relation`, `eq:scaling_id`, `thm:scaling`, `eq:scaling_conv`, `eq:phys_window`, `cor:rindler`, `cor:densify`, `thm:constructive`, `prop:kernels`, `rem:kernel_scope`.

There is a particularly useful repair here that goes beyond the referee's suggestion. The manuscript has two distinct continuum limits, and both can be calculated. In the physical coordinate, the limiting modular dynamics can also be constructed explicitly.

The result is not relativistic.

## F3.1. Correct the physical scaling premise

The displayed homogeneous dispersion is
\[
\varepsilon(k)=2c(h+\cos k).
\]
Near the minimum,
\[
\varepsilon(\pi+p)
=2c(h-1)+cp^2+O(p^4).
\]

Consequently, the quantity printed in `eq:mass_lat` is an energy gap, not an inverse spatial correlation length. At \(h=1\), the band edge has dynamical exponent \(z=2\).

The positive complex momentum scale is
\[
\kappa=\operatorname{arccosh}h
\sim\sqrt{2(h-1)}.
\]

There is an additional physical check relevant to F2: for the homogeneous number-conserving XX Hamiltonian at \(h>1\), the one-particle dispersion is strictly positive. Its ground state in the indicated Jordan–Wigner convention is the empty Fock vacuum, hence a product state across a spatial cut. Its restricted covariance is zero, not
\[
(1+e^{\beta A_h})^{-1}.
\]
In the particle-hole convention the equivalent statement is a fully occupied product state.

Thus the proposed Gibbs boundary state cannot simply be identified with the reduced ground state of that homogeneous XX chain. This is an independent reason not to interpret the calculation as a lattice BW theorem.

Nevertheless, the tuning
\[
D^2:=h^2-1=\mu a(1+O(a))
\]
is a legitimate mathematical scaling prescription. Hereafter set \(c=1\) as in the manuscript, and interpret \(\mu>0\) as a scaling parameter, not an established relativistic particle mass.

### Exact LaTeX replacement for `eq:mass_lat`–`eq:key_relation`

```latex
The homogeneous dispersion at $\lambda=1$ is
$\varepsilon(k)=2c(h+\cos k)$. Its band-edge expansion is
\begin{equation}\label{eq:mass_lat}
 \varepsilon(\pi+p)=2c(h-1)+cp^2+O(p^4).
\end{equation}
Thus $2c(h-1)$ is an energy gap, and the critical dispersion
is quadratic. We do not identify this gap with an inverse
spatial correlation length or a relativistic mass.

In the following we set $c=1$ and impose the mathematical
scaling prescription
\begin{equation}\label{eq:key_relation}
 D:=\Delta_h=\sqrt{h^2-1},\qquad
 D^2=\mu a(1+O(a)),\qquad \mu>0.
\end{equation}
Two different embeddings will be used: the apex coordinate
$y=2Dn$, and the physical coordinate $Y=an$. Their operator
limits are different.
```

---

## F3.2. Apex-coordinate limit: strengthen `thm:scaling`

The referee's Mosco proof is viable. There is also a shorter proof available in this particular manuscript because the entire eigenbasis is explicit.

It actually yields **generalized norm-resolvent convergence**, stronger than the original strong resolvent claim.

### Preliminary repair of the eigenvectors

For this argument, the domain error in `lem:su11_dom` must be removed.

Use the Hardy-space realization
\[
e_m\longleftrightarrow z^m,\qquad
(U(t)f)(z)=
\frac{\sqrt{1-r_t^2}}{1-r_tz}
f\left(\frac{z-r_t}{1-r_tz}\right),
\qquad r_t=\tanh(t/2).
\]

The boundary change of variable on the circle proves unitarity; Möbius composition proves the group law. Differentiation at zero on polynomials gives the operator \(G\) of `lem:su11_dom`.

Functions holomorphic on a neighborhood of the closed disk form an invariant dense domain. On this domain, direct differentiation gives
\[
U(t)K_0U(-t)
=K_0\cosh t-K_x\sinh t.
\]
Since the differential expressions agree on \(c_{00}\) and the Jacobi operator is essentially self-adjoint there, the self-adjoint closures agree.

Restrict `thm:su11` to \(A>2|B|\), sufficient for the applications, and delete the claimed invariance \(U(t)c_{00}\subset c_{00}\).

For the model of interest put
\[
r=h-D,\qquad 0<r<1.
\]
The normalized eigenfunction of energy \((2j+1)D\) is then represented by
\[
\sqrt{1-r^2}\frac{(z+r)^j}{(1+rz)^{j+1}}.
\]

After staggering, its generating function is
\[
\boxed{
\sum_{m\ge0}(-1)^m(\psi_{j,D})_{m+1}z^m
=\sqrt{1-r^2}\frac{(r-z)^j}{(1-rz)^{j+1}}.
}
\]

This also replaces the incorrect assertion in `cor:pt13` that every excited eigenvector is an alternating absolute value.

### Proof of fixed-mode convergence

Use the isometric embedding
\[
(I_Dv)(y)
=(2D)^{-1/2}(-1)^{n-1}v_n,
\qquad 2D(n-1)\leq y<2Dn.
\]

Expanding the generating function gives the exact coefficients
\[
(-1)^m(\psi_{j,D})_{m+1}
=\sqrt{1-r^2}\,r^{m+j}
\sum_{k=0}^j
\binom jk\binom mk(1-r^{-2})^k.
\]

As \(D\downarrow0\),
\[
r=e^{-\operatorname{arsinh}D},\qquad
1-r^2=2Dr.
\]
For fixed \(y>0\), \(m\sim y/(2D)\), and for each fixed \(k\),
\[
r^{m+j}\longrightarrow e^{-y/2},
\qquad
\binom mk(1-r^{-2})^k
\longrightarrow\frac{(-y)^k}{k!}.
\]

Therefore
\[
I_D\psi_{j,D}(y)
\longrightarrow
e^{-y/2}\sum_{k=0}^j\binom jk\frac{(-y)^k}{k!}
=e^{-y/2}L_j(y).
\]

For fixed \(j\), the finite sum and the geometric factor yield a uniform bound
\[
|I_D\psi_{j,D}(y)|
\leq C_j(1+y^j)e^{-cy}
\]
for all sufficiently small \(D\), with \(c>0\).

Dominated convergence proves
\[
\boxed{
I_D\psi_{j,D}\longrightarrow w_j=e^{-y/2}L_j(y)
\quad\text{in }L^2(0,\infty).
}
\]

### Proof of generalized norm-resolvent convergence

Let
\[
P_{j,D}=|I_D\psi_{j,D}\rangle\langle I_D\psi_{j,D}|,
\qquad
P_j=|w_j\rangle\langle w_j|.
\]
Fixed-mode convergence gives
\[
\|P_{j,D}-P_j\|\longrightarrow0.
\]

The two resolvents have the spectral expansions
\[
I_D(A_h/D+1)^{-1}I_D^*
=\sum_{j\ge0}\frac{P_{j,D}}{2j+2},
\]
and
\[
(\widehat A+1)^{-1}
=\sum_{j\ge0}\frac{P_j}{2j+2}.
\]

For every \(J\),
\[
\begin{aligned}
&\left\|I_D(A_h/D+1)^{-1}I_D^*
-(\widehat A+1)^{-1}\right\|\\
&\quad\leq
\sum_{j=0}^J
\frac{\|P_{j,D}-P_j\|}{2j+2}
+\frac{2}{2J+4}.
\end{aligned}
\]
The finite sum tends to zero, and the tail is independent of \(D\). Letting \(J\to\infty\) proves
\[
\boxed{
\left\|I_D(A_h/D+1)^{-1}I_D^*
-(\widehat A+1)^{-1}\right\|\longrightarrow0.
}
\]

This proof avoids the false uniform comparability of sampled continuum forms.

The limiting operator is the Friedrichs realization of
\[
-2(yf')'+\frac y2f.
\]
Indeed, substitution \(y=s^2\) identifies its form with the radial oscillator form in \(L^2(\mathbb R_+,2s\,ds)\). The functions \(w_j\) are its complete orthonormal eigenbasis.

To settle the endpoint issue explicitly, define
\[
\mathfrak t[f]
=2\int_0^\infty y|f'|^2\,dy
+\frac12\int_0^\infty y|f|^2\,dy.
\]
For the logarithmic cutoff
\[
\chi_\epsilon(y)=
\begin{cases}
0,&y\leq\epsilon^2,\\
\log(y/\epsilon^2)/\log(1/\epsilon),
&\epsilon^2<y<\epsilon,\\
1,&y\geq\epsilon,
\end{cases}
\]
one has
\[
\int y|\chi_\epsilon'|^2dy
=\frac1{\log(1/\epsilon)}\to0.
\]
For bounded form-domain functions, this proves cutoff convergence in the form norm. General functions are first truncated in magnitude, then cut off at zero and infinity, and finally mollified away from the endpoints.

Thus no endpoint-domain hypothesis remains.

### Exact LaTeX replacement for `eq:scaling_id` and `thm:scaling`

```latex
\begin{equation}\label{eq:scaling_id}
 (I_Dv)(y)=(2D)^{-1/2}(-1)^{n-1}v_n,
 \qquad 2D(n-1)\leq y<2Dn.
\end{equation}
Here $I_D$ is an isometry into $L^2(\R_+,dy)$, not a
surjective unitary. Its adjoint is used below.

\begin{theorem}[Apex scaling and Laguerre limit]
\label{thm:scaling}
Let $D=\sqrt{h^2-1}\downarrow0$. The Friedrichs realization
$\widehat A$ of
\[
 -2\frac{d}{dy}\left(y\frac{d}{dy}\right)+\frac y2
\]
has form domain
\[
 \mathcal D(\mathfrak t)=
 \left\{f\in L^2(0,\infty):
 f\in AC_{\rm loc}(0,\infty),\
 \int_0^\infty y(|f'|^2+|f|^2)\,dy<\infty\right\}.
\]
Its eigenfunctions and eigenvalues are
\begin{equation}\label{eq:scaling_spec}
 w_j(y)=e^{-y/2}L_j(y),\qquad
 \widehat A w_j=(2j+1)w_j.
\end{equation}
With the phases specified by
\[
 \sum_{m\geq0}(-1)^m(\psi_{j,D})_{m+1}z^m
 =\sqrt{1-r^2}\frac{(r-z)^j}{(1-rz)^{j+1}},
 \qquad r=h-D,
\]
one has $I_D\psi_{j,D}\to w_j$ in $L^2$ for every fixed $j$.
Moreover,
\begin{equation}\label{eq:scaling_conv}
 \left\|I_D(A_h/D+1)^{-1}I_D^*
 -(\widehat A+1)^{-1}\right\|\longrightarrow0.
\end{equation}
Thus the convergence is generalized norm-resolvent
convergence under the specified embeddings.
\end{theorem}
```

Insert the coefficient, dominated-convergence, rank-one projection, and logarithmic-cutoff arguments above as its proof. In particular, remove the existing Taylor-comparability argument entirely.

One also obtains, for every \(s>0\),
\[
\boxed{
\left\|I_De^{-sA_h/D}I_D^*
-e^{-s\widehat A}\right\|_1\to0.
}
\]
The proof is identical, using the summable tail
\(\sum_j e^{-s(2j+1)}\) and trace-norm convergence of the rank-one eigenprojections.

This is a genuine strengthening of `prop:kernels`.

---

## F3.3. Physical-coordinate limit: calculate the operator that actually emerges

This is the most important new result for resolving F3.

The manuscript's `eq:phys_window` already suggests that in the physical coordinate \(Y=an\), the derivative term disappears as \(a\to0\). One can prove exactly what survives.

Define the physical-coordinate isometry
\[
(\mathcal I_av)(Y)=a^{-1/2}(-1)^{n-1}v_n,
\qquad a(n-1)\leq Y<an.
\]
Let
\[
P_a=\mathcal I_a\mathcal I_a^*,
\]
and define the self-adjoint operator on the common continuum Hilbert space
\[
T_a=
\mathcal I_a A_{h(a)}\mathcal I_a^*
\big|_{\operatorname{Ran}P_a}
\oplus0\big|_{\ker P_a}.
\]

Then
\[
\boxed{
T_a\xrightarrow{\rm s.r.}M_{\mu Y},
}
\]
where \(M_{\mu Y}\) denotes multiplication by \(\mu Y\) on
\(L^2(\mathbb R_+,dY)\).

### Complete proof

Take \(f\in C_c^\infty(0,\infty)\). Define
\[
v_{a,n}=(-1)^{n-1}\sqrt a\,f(an),
\qquad f_a=\mathcal I_av_a.
\]
Then \(f_a\to f\) in \(L^2\).

Writing \(Y_n=an\), the staggered Jacobi expression is
\[
\begin{aligned}
(T_af_a)_n
={}&(h-1)(2n-1)f(Y_n)\\
&-n[f(Y_n+a)-f(Y_n)]\\
&+(n-1)[f(Y_n)-f(Y_n-a)].
\end{aligned}
\]

The scaling prescription gives
\[
h-1=\frac{D^2}{h+1}
=\frac{\mu a}{2}+O(a^2),
\]
and hence
\[
(h-1)(2n-1)=\mu Y_n+O(a)
\]
uniformly on compact intervals.

The difference part satisfies
\[
\begin{aligned}
&-n[f(Y_n+a)-f(Y_n)]
+(n-1)[f(Y_n)-f(Y_n-a)]\\
&\qquad=-a(f'(Y_n)+Y_nf''(Y_n))+O(a^2).
\end{aligned}
\]

Consequently,
\[
T_af_a\longrightarrow \mu Yf
\]
in \(L^2\). All supports remain in a fixed compact interval for sufficiently small \(a\).

Since \(C_c^\infty(0,\infty)\) is an operator core for \(M_{\mu Y}\), it follows that \(T_a\to M_{\mu Y}\) in strong resolvent sense.

For completeness, the resolvent argument is elementary. For
\(g=(M_{\mu Y}+i)f\),
\[
\begin{aligned}
\|(T_a+i)^{-1}g-f\|
&\leq
\|(M_{\mu Y}+i)f-(T_a+i)f_a\|\\
&\quad+\|f_a-f\|
\longrightarrow0,
\end{aligned}
\]
and such \(g\) form a dense set. The uniform resolvent bound extends convergence to all of \(L^2\).

This gives the precise distinction:

| Embedding | Operator being scaled | Limit |
|---|---|---|
| \(y=2Dn\) | \(A_h/D\) | Laguerre radial oscillator |
| \(Y=an\) | \(A_h\) | Multiplication by \(\mu Y\) |

The two results are compatible. They probe different spatial and energy scales.

Neither is an identification with a relativistic boost.

---

## F3.4. A genuine modular scaling theorem now follows

Here the construction in F2 becomes particularly useful.

Fix \(\beta>0\) and define on
\[
\mathcal K_\infty=L^2(\mathbb R_+,dY)
\]
the covariances
\[
C_a=(1+e^{\beta T_a})^{-1},
\qquad
C_\infty=(1+e^{\beta M_{\mu Y}})^{-1}.
\]

Strong resolvent convergence gives
\[
\boxed{
C_a\longrightarrow C_\infty
\quad\text{strongly}.
}
\]

Explicitly,
\[
(C_\infty f)(Y)
=\frac{f(Y)}{1+e^{\beta\mu Y}}.
\]

On the complement of the embedded lattice subspace, the zero extension of \(T_a\) corresponds to covariance \(1/2\). This is a specified auxiliary tracial extension and not an assertion that the original lattice has additional physical modes. Since \(P_a\to1\) strongly, it does not alter the limiting smeared lattice correlations.

The corresponding gauge-invariant quasifree states converge weak-* on the common CAR algebra. Indeed, all polynomial expectations are finite determinants of covariance matrix elements. The uniform bound on states and norm density of the CAR polynomials complete the proof.

Now define
\[
p_\infty=\mathcal K_\infty\oplus\overline{\mathcal K_\infty}
\]
and use the common doubled Fock space
\[
\mathcal H_{\rm AW}=\mathcal F_-(p_\infty).
\]

By F2, the modular groups of these standard quasifree representations are
\[
\Delta_a^{it}
=\Gamma\left(
e^{-i\beta tT_a}\oplus
e^{+i\beta t\bar T_a}
\right).
\]
The limiting standard modular group is
\[
\boxed{
\Delta_\infty^{it}
=\Gamma\left(
e^{-i\beta tM_{\mu Y}}\oplus
e^{+i\beta t\overline{M_{\mu Y}}}
\right).
}
\]

For every \(t\in\mathbb R\),
\[
\boxed{
\Delta_a^{it}\longrightarrow
\Delta_\infty^{it}
\quad\text{strongly on }\mathcal H_{\rm AW}.
}
\]

The proof uses strong convergence of the one-particle unitary groups from strong resolvent convergence, followed by convergence of finite tensor powers and exterior powers. The finite-particle subspace is dense, and the second-quantized operators are unitaries.

There is also an independently justified modular conjugation statement here. In the common doubled realization of F2, the one-particle conjugation
\[
j(f\oplus\bar g)=g\oplus\bar f
\]
does not depend on \(a\). Its reversal extension to fermionic Fock space therefore does not depend on \(a\) either:
\[
J_a=J_\infty.
\]

This conclusion follows from the explicit representation, **not** from a general continuity theorem for modular conjugations.

The limiting modular generator is consequently
\[
\boxed{
K_\infty
=d\Gamma\left(
\beta M_{\mu Y}\oplus
-\beta\overline{M_{\mu Y}}
\right).
}
\]

This is continuous-spectrum, two-sided modular dynamics of a precisely constructed quasifree state.

It is a legitimate modular scaling theorem.

## F3.5. Exact replacement of `eq:phys_window` and `thm:constructive`

Delete the original subsection “Reconstruction of the field,” including `thm:constructive` and its proof. Replace it with the following statement and proof.

```latex
\subsection{Physical-coordinate scaling and thermal modular data}

The physical-coordinate embedding is different from
(\ref{eq:scaling_id}). Define
\[
 (\mathcal I_av)(Y)=a^{-1/2}(-1)^{n-1}v_n,
 \qquad a(n-1)\leq Y<an,
\]
and $P_a=\mathcal I_a\mathcal I_a^*$. On
$\mathcal K_\infty=L^2(\R_+,dY)$ put
\[
 T_a=
 (\mathcal I_a A_{h(a)}\mathcal I_a^*)|_{\operatorname{Ran}P_a}
 \oplus 0|_{\ker P_a}.
\]

\begin{theorem}[Physical-coordinate quasifree scaling limit]
\label{thm:constructive}
Under (\ref{eq:key_relation}), let $M_{\mu Y}$ denote
multiplication by $\mu Y$ on $\mathcal K_\infty$. Then
\begin{equation}\label{eq:phys_window}
 T_a\xrightarrow{\rm s.r.}M_{\mu Y}.
\end{equation}
For every $\beta>0$ the covariances
\[
 C_a=(1+e^{\beta T_a})^{-1}
\]
converge strongly to
\begin{equation}\label{eq:limit_covariance}
 C_\infty=(1+e^{\beta M_{\mu Y}})^{-1}.
\end{equation}
The corresponding gauge-invariant quasifree states converge
weak$^*$ on $\operatorname{CAR}(\mathcal K_\infty)$.

In the common doubled realization of
Theorem~\ref{thm:car_corner}, their standard modular groups
satisfy, for every $t\in\R$,
\begin{equation}\label{eq:modular_scaling}
 \begin{split}
 \Delta_a^{it}
 &=\Gamma(e^{-i\beta tT_a}\oplus
          e^{i\beta t\bar T_a})\\
 &\longrightarrow
 \Gamma(e^{-i\beta tM_{\mu Y}}\oplus
          e^{i\beta t\overline{M_{\mu Y}}})
 =\Delta_\infty^{it}
 \end{split}
\end{equation}
strongly on the doubled fermionic Fock space.
The modular conjugations are the same reversal extension
of the exchange conjugation $j$ for every $a$ and in the limit.
\end{theorem}

\begin{proof}
Let $f\in C_c^\infty(0,\infty)$, set
$v_{a,n}=(-1)^{n-1}\sqrt a\,f(an)$ and
$f_a=\mathcal I_av_a$. Then $f_a\to f$ in $L^2$.
Writing $Y_n=an$, the staggered finite-difference
expression on the $n$-th cell is
\begin{align*}
 T_af_a={}&(h-1)(2n-1)f(Y_n)\\
 &-n[f(Y_n+a)-f(Y_n)]\\
 &+(n-1)[f(Y_n)-f(Y_n-a)].
\end{align*}
Uniformly on compact intervals,
\[
 (h-1)(2n-1)=\mu Y_n+O(a),
\]
and the difference terms are
\[
 -a(f'(Y_n)+Y_nf''(Y_n))+O(a^2).
\]
Thus $T_af_a\to M_{\mu Y}f$ in $L^2$.
Since $C_c^\infty(0,\infty)$ is an operator core for
$M_{\mu Y}$, the graph approximation proves
(\ref{eq:phys_window}).

Bounded continuous functional calculus gives
$C_a\to C_\infty$ strongly. Quasifree polynomial
expectations are finite determinants of covariance
matrix elements, which proves convergence on CAR polynomials.
Norm density and the uniform norm-one bound on states
give weak$^*$ convergence.

The standard modular groups have the displayed form by
Theorem~\ref{thm:car_corner}. Strong resolvent convergence
gives strong convergence of the corresponding one-particle
unitary groups. Their finite exterior powers converge
strongly, and density of finite-particle vectors together
with unitarity yields (\ref{eq:modular_scaling}).
The conjugation $j(f\oplus\bar g)=g\oplus\bar f$
is independent of the covariance; its fermionic reversal
extension is therefore independent of $a$ as well.
\end{proof}

\begin{remark}[Scope of the continuum result]
The zero extension in the definition of $T_a$ gives the
auxiliary covariance $\tfrac12\mathbf1$ on $\ker P_a$.
It is a common-space extension, not an additional physical
lattice sector. Since $P_a\to\mathbf1$ strongly, it does
not affect the limiting smeared lattice correlations.

The limiting modular group is the standard modular group
of the quasifree state (\ref{eq:limit_covariance}).
No relativistic spacetime net or vacuum wedge algebra is
identified by this construction.
\end{remark}
```

This replacement removes the need for `eq:longo_conv` in the constructive scaling theorem. The convergence is proved in a specified common representation, rather than inherited from an unspecified thermodynamic convergence hypothesis.

---

## F3.6. Preserve the exact mean-position result, but remove its relativistic interpretation

The valid content of `cor:rindler` is worth preserving. In fact, it is stronger when stated without the geometric interpretation.

Replace the corollary by:

```latex
\begin{corollary}[Exact energy--mean-position relation]
\label{cor:rindler}
Let $Y=an$, $D=\sqrt{h^2-1}$ and $E_j=(2j+1)D$.
Then
\begin{equation}\label{eq:rindler_mean}
 \langle Y\rangle_j
 =a\left[\left(j+\tfrac12\right)\frac hD+\tfrac12\right]
 =\frac{ah}{2D^2}E_j+\frac a2.
\end{equation}
Equivalently,
\begin{equation}\label{eq:rindler}
 E_j=\frac{2D^2}{ah}
 \left(\langle Y\rangle_j-\frac a2\right).
\end{equation}
Under the exact tuning $D^2=\mu a$ this becomes
\[
 E_j=\frac{2\mu}{h}\langle Y\rangle_j-\frac{\mu a}{h}.
\]
Under the asymptotic tuning (\ref{eq:key_relation}) one has
\[
 E_j=\frac{2\mu}{h}\langle Y\rangle_j
 +O\bigl(a(1+E_j)\bigr),
\]
and hence an $O(a)$ remainder uniformly on each bounded
energy window.
\end{corollary}

\begin{proof}
Substitute $E_j=2D(j+\tfrac12)$ into the exact
mean-position formula (\ref{eq:mean_pos}) and solve for
$E_j$. The asymptotic statement follows from
$D^2/a=\mu(1+O(a))$.
\end{proof}
```

There is no contradiction between the coefficient \(2\mu\) here and the multiplication operator \(\mu Y\) in `eq:phys_window`. The mean-position identity concerns a sequence of normalized discrete eigenvectors with moving labels \(j\sim D^{-1}\). Such vectors do not converge to normalizable eigenvectors of the limiting multiplication operator, which has no point spectrum. Strong resolvent convergence controls fixed continuum test vectors, not this sequence of moving eigenvectors.

That distinction is mathematically important and should be stated in the manuscript.

### Replace `cor:densify`

```latex
\begin{corollary}[One-particle counting measures]
\label{cor:densify}
The rescaled one-particle counting measures
\[
 \nu_D=2D\sum_{j\geq0}\delta_{(2j+1)D}
\]
converge vaguely to Lebesgue measure on $\R_+$. Equivalently,
for $f\in C_c(\R)$,
\begin{equation}\label{eq:densify}
 2D\sum_{j\geq0}f((2j+1)D)
 \longrightarrow\int_0^\infty f(E)\,dE.
\end{equation}
For fixed $E_*>0$,
\[
 \#\{j:E_j\leq E_*\}=\frac{E_*}{2D}+O(1).
\]
\end{corollary}

\begin{proof}
The first assertion is the midpoint Riemann-sum formula.
The second follows by counting the nonnegative integers
satisfying $(2j+1)D\leq E_*$.
\end{proof}
```

Remove every inference from this corollary to the Connes invariant, Fock-space spectral measures, or convergence of modular operators. The latter now follows from the independent operator argument in `thm:constructive`.

### Replace `prop:kernels`

```latex
\begin{proposition}[Functional calculus and heat kernels]
\label{prop:kernels}
For every $f\in C_b(\R)$,
\[
 I_D f(A_h/D)I_D^*\longrightarrow f(\widehat A)
\]
strongly. If additionally $0\leq f\leq1$, these are
convergent smeared covariance operators.
For every $s>0$ one has the stronger conclusion
\[
 \|I_De^{-sA_h/D}I_D^*-e^{-s\widehat A}\|_1
 \longrightarrow0.
\]
\end{proposition}

\begin{proof}
Write $P_{j,D}$ and $P_j$ for the rank-one eigenprojections
of the embedded lattice modes and the Laguerre modes.
By Theorem~\ref{thm:scaling},
$\|P_{j,D}-P_j\|_1\to0$ for fixed $j$.
For bounded $f$, convergence follows first on finite
linear combinations of the $w_j$, and then by density
and the uniform operator bound $\|f\|_\infty$.
For the heat operators use
\[
 \|I_De^{-sA_h/D}I_D^*-e^{-s\widehat A}\|_1
 \leq\sum_{j\geq0}e^{-s(2j+1)}
 \|P_{j,D}-P_j\|_1
\]
and dominated convergence.
\end{proof}
```

Delete `rem:kernel_scope` in its present form. The divergence of the identity kernel does not imply divergence of damped spectral kernels.

---

## F3.7. Why the corrected theorem is not Bisognano–Wichmann

This last distinction must survive into the abstract and conclusion.

The limiting one-particle covariance is
\[
C_\infty(Y)=\frac{1}{1+e^{\beta\mu Y}}.
\]
Its modular group acts by the phases
\[
f(Y)\longmapsto e^{-i\beta t\mu Y}f(Y)
\]
on the first thermal component, with the opposite phase on the second.

This is a concrete quasifree modular system. It does not, by itself, specify:

- a representation of spacetime translations satisfying the relativistic spectrum condition;
- a Majorana or Dirac mass shell;
- a vacuum vector of a relativistic field theory;
- local observable algebras satisfying spacetime locality;
- geometric wedge localization.

In particular, equality of spectral multiplicities with some rapidity-space multiplication representation would still not identify those structures.

A Bisognano–Wichmann identification requires an intertwiner of **standard pairs and their geometric localization**, not merely a unitary equivalence of self-adjoint operators.

The original physical claim must therefore be withdrawn, while the new modular scaling theorem can be asserted without reservation.

---

# Consolidated change to the manuscript's principal claim

The three repairs are mutually compatible, but the present title, abstract and conclusion would contradict them. I recommend the following exact front-matter replacement.

```latex
\title{\textbf{Free-Fermion Corner Hamiltonians and Modular Theory}\\[6pt]
\large Exact $\mathfrak{su}(1,1)$ Diagonalisation,
Thermal CAR Representations and Scaling Limits}
```

Replace the abstract in its entirety with:

```latex
\begin{abstract}
We study a semi-infinite free-fermion corner Hamiltonian
associated with the isotropic inhomogeneous $XY$ chain.
We distinguish its positive boundary Hamiltonian from the
signed Liouvillean implementing the modular group in the
standard representation of the boundary Gibbs state.

For the one-particle Jacobi operator
$A_h=2hK_0+K_++K_-$, $h>1$, an explicit
$\mathfrak{su}(1,1)$ conjugacy gives the spectrum
$(2j+1)\sqrt{h^2-1}$, the associated Meixner eigenfunctions,
and an exact energy--mean-position identity.
The fermionic Gibbs state is trace class at fixed $h>1$.
We construct its doubled CAR representation, localization
projection and reciprocal one-particle modular operator
explicitly.

Two scaling limits are distinguished. In the apex coordinate
$y=2\sqrt{h^2-1}\,n$, the rescaled one-particle operator
converges in generalized norm-resolvent sense to the radial
harmonic oscillator with Laguerre eigenfunctions.
In the physical coordinate $Y=an$, under the tuning
$h^2-1=\mu a(1+O(a))$, the unrescaled operator converges
in strong resolvent sense to multiplication by $\mu Y$.
We prove convergence of the corresponding quasifree
covariances and standard modular groups in a common doubled
Fock representation.

We also give a covariance criterion for identifying a physical
four-corner boundary state with a specified fermionic Gibbs
state and construct a positive-weight XX Hamiltonian-limit
network. The identification with a planar Ising Boltzmann
corner and with the vacuum modular data of a relativistic
Rindler wedge are not assumed or concluded.
\end{abstract}
```

The introduction and conclusion should state the same scope. In particular, replace the paragraph in `sec:lbw` beginning “The present construction closes that gap” by:

```latex
The present construction addresses a different part of the
lattice Bisognano--Wichmann problem. It determines the modular
data of a specified inhomogeneous fermionic Gibbs state and
establishes their convergence under explicit scaling
embeddings. It does not derive the entanglement Hamiltonian
of an independently specified homogeneous vacuum.
The physical identification problem is expressed by the
covariance criterion (\ref{eq:physical_corner_test}).
```

Remove from `sec:trace_type` the presumed type III\(_1\) conclusion and the identification of the thermodynamic limit with the critical scaling limit. Neither is needed for the results proved here.

---

# Final disposition

The three objections can be resolved as publication blockers by changing the principal theorem, rather than introducing further conditional hypotheses.

| Original assertion | Corrected assertion | Mathematical status after repair |
|---|---|---|
| \(H_{\partial}=-\log\Delta\geq0\) | \(-\log\Delta_\beta=\beta(H_{\partial}\otimes1-1\otimes\bar H_{\partial})\) | **Proved** |
| \(e^{-itH_{\partial}}=\Delta^{it}\) | \(\Delta_\beta^{it}=V_\beta(t)\otimes\overline{V_\beta(t)}\) | **Proved** |
| Hypothesis (H) on the original \(W_+\) | Explicit \(P,Q,q\) with \(\delta_\beta=e^{-\beta A_h}\oplus e^{+\beta\bar A_h}\) | **Proved for the thermal boundary state** |
| Palmer/Baxter agreement from exponential form | Physical covariance criterion and explicit XX product limit | **Proved in the specified scope** |
| Strong resolvent Laguerre limit subject to a form-domain assumption | Generalized norm-resolvent Laguerre limit without that assumption | **Proved** |
| Massive relativistic Rindler scaling | Physical-coordinate multiplication-operator limit | **Proved** |
| Modular convergence inferred from counting measures | Modular convergence from strong resolvent and explicit quasifree representations | **Proved** |
| Physical Ising corner identification | Independent covariance calculation required | **Open** |
| Bisognano–Wichmann wedge identification | Relativistic net and standard-pair identification required | **Open** |

The strongest defensible conclusion is therefore not merely that the Jacobi operator is exactly diagonalizable. **The manuscript can establish an explicit correspondence between its fermionic boundary semigroup and a standard CAR modular system, together with a rigorous continuum limit of that modular system.** That is a substantive modular-theoretic result. It is distinct from, and does not require claiming, a construction of the relativistic Ising wedge.
