# OpenRouter revision pass (v6.1 -> v7)

model: openai/gpt-6.3-astra-20261211
batch: batch-1797242826-QBxIL0fjDDXE8FsKBk8Y

## Raw reply

```latex
\documentclass[12pt,a4paper]{article}

\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{mathtools}
\usepackage{braket}
\usepackage{xcolor}
\usepackage{tikz}
\usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\usepackage{geometry}
\geometry{margin=3cm}

% ---- custom commands ----
\newcommand{\cM}{\mathcal{M}}
\newcommand{\cA}{\mathcal{A}}
\newcommand{\cH}{\mathcal{H}}
\newcommand{\cR}{\mathcal{R}}
\newcommand{\cL}{\mathcal{L}}
\newcommand{\bL}{\mathbf{L}}
\newcommand{\bK}{\mathbf{K}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\C}{\mathbb{C}}
\newcommand{\Z}{\mathbb{Z}}
\newcommand{\N}{\mathbb{N}}
\newcommand{\tr}{\operatorname{Tr}}
\newcommand{\Ad}{\operatorname{Ad}}
\newcommand{\Alt}{\operatorname{Alt}}
\newcommand{\Cl}{\operatorname{Cliff}}
\newcommand{\Ncal}{\mathcal{N}}
\newcommand{\Fock}{\operatorname{Fock}}
\newcommand{\sh}{\operatorname{sh}}
\newcommand{\ch}{\operatorname{ch}}

\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{remark}[theorem]{Remark}

\title{\textbf{Free-Fermion Corner Hamiltonians and Modular Theory}\\[6pt]
\large Exact $\mathfrak{su}(1,1)$ Diagonalisation,
Thermal CAR Representations and Scaling Limits}

\author{Dr.~J.R.~Reyes Martinez}
\date{\today}

\begin{document}

\maketitle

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
The fermionic Gibbs density is trace class at fixed $h>1$.
We construct its doubled CAR representation, localization
projection and reciprocal one-particle modular operator
explicitly. We also give a reflection-positive circle
realization of the standard Gibbs modular group.

Two scaling limits are distinguished. In the apex coordinate
$y=2\sqrt{h^2-1}\,n$, the rescaled one-particle operator
converges in generalized norm-resolvent sense to the radial
harmonic oscillator with Laguerre eigenfunctions.
In the physical coordinate $Y=an$, under the tuning
$h^2-1=\mu a(1+O(a))$, the unrescaled operator converges
in strong resolvent sense to multiplication by $\mu Y$.
For the latter limit we prove convergence of the corresponding
quasifree covariances and standard modular groups in a common
doubled Fock representation.

We also give a covariance criterion for identifying a faithful
gauge-invariant quasifree four-corner boundary state with a
specified fermionic Gibbs state and construct a nonnegative-weight
XX Hamiltonian-limit network. Identification with a planar Ising
Boltzmann corner or with the vacuum modular data of a relativistic
Rindler wedge is neither assumed nor concluded.
\end{abstract}

\tableofcontents

\section{Introduction}

The corner transfer matrix (CTM), introduced by
Baxter~\cite{Baxter82} in the theory of solvable two-dimensional
lattice models, describes a Euclidean statistical-mechanical
system on a quadrant. The Tomita--Takesaki modular
operator~\cite{Takesaki70}, by contrast, is associated with a
von Neumann algebra and a cyclic and separating vector.
The two constructions meet when a boundary transfer operator
determines a faithful thermal state. The resulting modular
operator, however, is not in general the original transfer
operator or its normalized density matrix.

A broader motivation comes from the Bisognano--Wichmann
theorem~\cite{BisognanoWichmann75} and its applications to
entanglement theory~\cite{CasiniHuertaMyers11,CHM09}.
In $1+1$ dimensions the formal right-sided contribution to the
vacuum modular Hamiltonian of a half-space is
\begin{equation}\label{eq:mod_ham_geom}
  H_{\mathrm{right}} \;\sim\;
  2\pi\int_{x^1>0}x^1\,T_{00}(0,x^1)\,dx^1 ,
\end{equation}
where $T_{00}$ is the energy density. The full standard modular
generator is a signed quantity involving the complementary
wedge as well. In particular, the formal expression
(\ref{eq:mod_ham_geom}) does not presuppose the existence of a
trace-class reduced density matrix in a relativistic continuum
theory.

The structural parallel with corner Hamiltonians is the
appearance of a spatially weighted energy density. In certain
integrable lattice models a suitably normalized corner family
has an exponential dependence on the spectral parameter.
When its generator is positive and the corresponding Gibbs
operator is trace class, the boundary semigroup has strong
imaginary-axis boundary values that furnish one unitary factor
of the standard modular implementation. The second factor,
acting on the conjugate Hilbert space, is indispensable.

The relation between corner transfer matrices, lattice boost
operators and rapidity variables has been explored by
Thacker~\cite{Thacker86,Thacker94}, G\'omez and
Hern\'andez~\cite{GomezHernandez07}, and G\'omez, Ruiz-Altaba
and Sierra~\cite{GomezRuizAltabaSierra96}.
Angular quantization in a relativistic free-fermion setting
was studied by Khoroshkin, LeClair and
Pakuliak~\cite{KhoroshkinLeClairPakuliak00}.
Truong and Peschel~\cite{PeschelTruong90} investigated
inhomogeneous free-fermion corner Hamiltonians and their
orthogonal-polynomial descriptions. Palmer~\cite{Palmer07}
developed a rigorous Clifford-algebra and Fock-space treatment
of planar Ising transfer matrices and correlations. These
constructions motivate the present analysis but do not, by
themselves, identify their respective transfer operators,
thermal states or modular groups.

The purpose of this paper is to establish a precise
operator-theoretic relation between a positive boundary
Hamiltonian, its thermal state, and the associated standard
modular group. The boundary semigroup provides one unitary
factor of the standard modular implementation through strong
boundary values of its holomorphic extension. The full modular
generator is a signed Liouvillean.

We apply this framework to an inhomogeneous isotropic
free-fermion chain. An explicit $\mathfrak{su}(1,1)$
diagonalisation yields the one-particle spectrum, Meixner
eigenfunctions and an energy--mean-position identity.
We construct two distinct scaling limits: a discrete-spectrum
Laguerre operator in an apex coordinate, and a multiplication
operator in a physical coordinate. In the latter scaling we
prove convergence of the associated quasifree modular groups
in a common representation.

Finally, we formulate a covariance criterion for identifying
a physically specified quasifree corner state with the fermionic
Gibbs state and construct a nonnegative-weight XX
Hamiltonian-limit network. Identification with a planar Ising
Boltzmann corner or with the modular data of a relativistic
vacuum wedge is not asserted.

\section{Modular theory and the Rindler wedge}
\label{sec:tt}

\subsection{Modular theory}

Throughout, Hilbert-space inner products are linear in the
second argument. Let $\cM$ be a von Neumann algebra acting on
a Hilbert space $\cH$ and let $\Omega\in\cH$ be a
\textbf{cyclic and separating vector} for $\cM$.
The conjugate-linear operator initially defined by
\begin{equation}
  S_0\,A\Omega \;=\; A^{*}\Omega,\qquad A\in\cM ,
\end{equation}
is closable. Its closure $S$ is the \textbf{Tomita operator},
whose polar decomposition
\begin{equation}
  S \;=\; J\,\Delta^{1/2}
\end{equation}
produces the \textbf{modular operator} $\Delta=S^{*}S$
(positive, self-adjoint and injective) and the
\textbf{modular conjugation} $J$ (an anti-unitary involution).
The Tomita--Takesaki theorem gives the
\textbf{modular automorphism group}
\begin{equation}
  \sigma_t(A) \;=\; \Delta^{it}A\Delta^{-it},\qquad t\in\R,
\end{equation}
with $\sigma_t(\cM)=\cM$ and $J\cM J=\cM'$.

The \textbf{KMS condition} states that for $A,B\in\cM$ the
function
$F_{AB}(t)=\langle\Omega,A\sigma_t(B)\Omega\rangle$
admits a bounded continuous extension to the closed strip
$-1\le\Im z\le0$, holomorphic in its interior, with
\begin{equation}
  F_{AB}(t-i) \;=\; \langle\Omega,\sigma_t(B)A\Omega\rangle .
\end{equation}
This is the modular KMS condition in the sign convention used
throughout this paper. The vector state
$\langle\Omega,\,\cdot\,\Omega\rangle$ is thus a KMS state at
inverse temperature one for the modular evolution, with the
lower-strip convention. See Takesaki~\cite{Takesaki70} and,
for a proof of Tomita's theorem, Sorce~\cite{Sorce24}.

\subsection{The Bisognano--Wichmann theorem}

Consider a relativistic quantum field theory satisfying the
hypotheses of the Bisognano--Wichmann theorem, for example
the Hermitian scalar-field setting of
\cite{BisognanoWichmann75}. Let $\cM_{\cR}$ be the algebra of
observables localized in the \textbf{right Rindler wedge}
\begin{equation}
  W_{\cR} \;=\; \{\,x\in\R^{1,1}\mid x^1>|x^0|\,\}.
\end{equation}
The vacuum $\Omega$ is cyclic and separating for this wedge
algebra. In hyperbolic coordinates
\begin{equation}
  x^0=r\sh\alpha,\qquad x^1=r\ch\alpha,\qquad
  r>0,\ \alpha\in\R,
\end{equation}
Lorentz boosts act geometrically by translations of
$\alpha$. Choose the sign of the self-adjoint boost generator
$\bK$ so that the implementing boost representation is
$U(\Lambda(s))=e^{is\bK}$ and $\Lambda(s)$ increases rapidity
by $s$. The Bisognano--Wichmann theorem identifies
\begin{equation}\label{eq:bw}
  \Delta \;=\; e^{-2\pi\bK},\qquad
  \Delta^{it}\;=\;e^{-2\pi i t\bK},
\end{equation}
so that the modular automorphism acts geometrically by a
boost of rapidity $-2\pi t$, with modular Hamiltonian
\begin{equation}\label{eq:bw_ham}
  H_\Delta \;=\; -\log\Delta \;=\; 2\pi\bK .
\end{equation}
The modular conjugation implements the corresponding wedge
reflection, with the appropriate PCT and internal-symmetry
conventions. The vacuum restricted to the wedge algebra
satisfies the boost KMS condition at inverse temperature
$2\pi$.

Where a stress-energy representation is available, the
formal expression for the full boost generator involves the
signed integral over the entire Cauchy surface,
\[
 \bK\sim\int_{\R}x^1T_{00}(0,x^1)\,dx^1.
\]
Equation~(\ref{eq:mod_ham_geom}) represents only its
right-sided contribution after multiplication by $2\pi$.
In particular, the relativistic statement does not require a
tensor-product decomposition into right- and left-wedge
Hilbert spaces with a reduced Gibbs density. Equations
(\ref{eq:bw}) and (\ref{eq:bw_ham}) provide a point of
comparison, not a conclusion of the lattice construction
below.

\section{Baxter's corner transfer matrix}
\label{sec:ctm}

\subsection{Definition and partition function}

For a finite square-lattice interaction-round-a-face model,
the corner transfer matrix $A$ is the Boltzmann sum over a
quadrant, with configurations $\mathbf a,\mathbf b$ prescribed
on its two radial boundaries and appropriate conditions on its
outer boundary~\cite{Baxter82}:
\begin{equation}
  (A)_{\mathbf a,\mathbf b}
  \;=\;\sum_{\text{interior spins}} e^{-E/(k_BT)} .
\end{equation}
Here the energy includes the chosen allocation of boundary
interactions. With compatible boundary indices and conventions
for the apex spin, contraction of the four quadrants gives
$Z=\tr(ABCD)$, where $A,B,C,D$ are the four corner transfer
matrices. An observable of the apex spin can then be inserted
as
\begin{equation}
  \langle\sigma_1\rangle \;=\;
  \frac{\tr(S\,ABCD)}{\tr(ABCD)},
  \qquad S=\operatorname{diag}(\sigma_1).
\end{equation}
A positive boundary density follows, for example, when the
four-corner contraction has the reflection-symmetric form
$XX^*$. Entrywise nonnegativity of individual Boltzmann
matrices alone does not imply positivity as Hilbert-space
operators.

\subsection{Exponential form and equidistant spectrum}

An important feature of Baxter's analysis of certain
integrable models is the emergence, after suitable
normalizations and in appropriate infinite-lattice regimes,
of corner eigenvalues with exponential spectral-parameter
dependence~\cite{Baxter82}. The operator form relevant to
this paper is
\begin{equation}\label{eq:ctm_exp}
  A(u) \;=\; \tau(u)\,\exp(-u\,\bL),
\end{equation}
where $\bL$ is a nonnegative self-adjoint operator and
$\tau(u)>0$. If $\bL$ has a complete orthonormal eigenbasis
with eigenvalues $\alpha_r$, then in this basis
\begin{equation}\label{eq:ctm_diag}
  \bigl[A_d(u)\bigr]_{r,r}
  \;=\; \tau(u)\,\exp(-\alpha_r u),\qquad \alpha_r\geq0.
\end{equation}
If the lowest eigenvalue exists, it can be shifted to zero by
adjusting the scalar factor.

Neither (\ref{eq:ctm_exp}) nor a specific enumeration of the
$\alpha_r$ is assumed for general Boltzmann corners.
Even when periodicity of analytically continued eigenvalue
ratios implies that the exponents belong to a common
arithmetic lattice, it does not determine multiplicities or
exclude missing levels. Moreover, an equally spaced
one-particle spectrum need not yield a simple equally spaced
many-body spectrum.

In Section~\ref{sec:ctm_def} we take (\ref{eq:ctm_exp}) as
the definition of a boundary family associated with specified
Hamiltonian data. Its interpretation as a particular
Boltzmann corner requires additional information.

\subsection{Rigorous infinite-volume constructions}

The passage from finite corner matrices to infinite-volume
operators requires control of the underlying Hilbert spaces,
the limiting topology, positivity and, where needed,
trace-class properties. We recall two sources of
operator-theoretic motivation.

\paragraph{Palmer's Clifford/Fock construction (Ising model).}
Palmer~\cite{Palmer07} analyzes planar Ising transfer matrices
through induced transformations of a one-particle space and
the associated Clifford representations. The spectral
polarization of an induced transformation can be used to
construct a Fock representation in which the transfer
operator has a particularly simple form. This mechanism is
recalled in Section~\ref{sec:ising}.

For a general free-fermion transfer family, a possible
additional hypothesis is that its induced action preserves a
fixed polarization and on one of the polarized subspaces has
the form
\begin{equation}\label{eq:tp_restriction}
  T_u\big|_{W_+}=e^{-u\Delta_p},\qquad
  \Delta_p=\sum_r\alpha_r\,|e_r\rangle\langle e_r|,
  \qquad \alpha_r\geq0,
\end{equation}
with the sum interpreted spectrally. Such a factorization,
when valid, must be established for the particular transfer
family under consideration. It is not inferred here for a
physical corner from the analysis of a row transfer matrix.

Independently, for the one-particle operator $A_h$ studied in
Section~\ref{sec:su11}, we define the normalized fermionic
boundary family by
\begin{equation}\label{eq:ctm_from_cliff}
  B_h(u):=\Gamma(e^{-uA_h})
  =e^{-u\,d\Gamma(A_h)},\qquad u\geq0,\quad h>1.
\end{equation}
The equality is the fermionic second-quantisation identity.
No identification of $A_h$ with an induced planar Ising
transfer operator is made.

\paragraph{The Kyoto school: vertex operators.}
The vertex-operator approach to solvable lattice
models~\cite{JimboMiwa95,DFJMN93} uses infinite-dimensional
representations of quantum affine algebras, their gradings
and suitable traces to describe lattice observables.
For example, the elementary graded-trace identity for a
space $V=\bigoplus_{n\geq0}V_n$ with finite-dimensional
graded components and grading operator $D|_{V_n}=n$ is
\begin{equation}\label{eq:ctm_voa}
  \tr_V(q^D)=\sum_{n\geq0}(\dim V_n)q^n,
  \qquad 0<q<1,
\end{equation}
whenever the series converges. In particular, trace-classness
depends on the growth of the graded multiplicities, not just
on the fact that the eigenvalues decrease. The precise
operators and trace identities in the vertex-operator
formalism are model-dependent. We do not use a general
vertex-operator formula for a corner matrix in the arguments
below.

\subsection{CTM as boost generator}

The interpretation of the spectral parameter as a rapidity
or a Euclidean rotation parameter motivates the term
\emph{lattice boost} for certain weighted Hamiltonians
arising in integrable systems~\cite{Thacker86,Thacker94,
GomezHernandez07,GomezRuizAltabaSierra96}.
For comparison, in a continuum rapidity representation with
$E=m\cosh u$, $P=m\sinh u$ and $N=\partial_u$ one has,
on smooth compactly supported functions,
\begin{equation}\label{eq:ctm_algebra}
  [N,P]=E,\qquad [N,E]=P,\qquad [E,P]=0.
\end{equation}
Here $N$ is the differential generator in a convention
without the factor of $i$ required for a self-adjoint
momentum operator.

A model-dependent lattice analogue, in suitable spectral
parameter and generator conventions, is a relation of the
form
\begin{equation}\label{eq:grb}
  \bigl[\bL,\,T(u)\bigr] \;=\; \frac{dT}{du}(u).
\end{equation}
Such a commutator relation requires an independent derivation
for the specified transfer family and a common domain on which
the expressions are defined. It does not follow from the
commutativity of transfer matrices alone. In particular,
(\ref{eq:grb}) is not assumed for the normalized boundary
semigroup (\ref{eq:ctm_from_cliff}), whose elements commute
with their generator. The standard modular implementation
established in Section~\ref{sec:main} does not use a lattice
boost commutator.

\subsection{The trace inner product and the type of the limit algebra}
\label{sec:trace_type}

Suppose a finite four-corner contraction gives a positive
operator $R_N$ of nonzero trace on a boundary Hilbert space
$\cH_N$. Then the normalized boundary functional is
\begin{equation}
  \omega_N(X)=
  \frac{\tr_{\cH_N}(X R_N)}{\tr_{\cH_N}(R_N)}.
\end{equation}
If the density is faithful, its standard representation can
be realized on the Hilbert--Schmidt operators with inner
product $(X,Y)=\tr(X^*Y)$, cyclic vector
$(R_N/\tr R_N)^{1/2}$ and the action by left multiplication.

In particular, a self-adjoint finite-dimensional boundary
Hamiltonian $\bL_N$ defines the faithful Gibbs state
\begin{equation}\label{eq:ctm_state_N}
  \omega_N(X) \;=\;
  \frac{\tr(X\,e^{-u\bL_N})}{\tr(e^{-u\bL_N})},
  \qquad u>0.
\end{equation}
The von Neumann algebra generated by a limiting state depends
on the representation and on the limiting correlations.
Neither the finite-volume density-matrix spectrum nor the
densification of one-particle energies determines its factor
type. In particular, the spectrum of a single modular
operator does not by itself determine the state-independent
invariants used in the classification of type~III
factors~\cite{Connes73}.

At fixed $h>1$ the Gibbs system constructed here has a
type-I standard representation. In
Section~\ref{sec:scaling} we construct a separate
common-space quasifree scaling limit and prove strong
convergence of its standard modular groups. No classification
of the limiting von Neumann algebra is required for that
result.

\section{The Ising model and thermal CAR modular data}
\label{sec:ising}

We first recall structural features of the Clifford/Fock
description of planar Ising transfer matrices
\cite{Palmer07}. We then construct explicit modular data for
a specified thermal CAR state. The two constructions are
compared at the level of their algebraic structures, without
identifying their one-particle spaces or their physical
states.

\subsection{Transfer matrix in a spin representation}

In the Clifford-algebra formulation of the planar Ising
model, a transfer matrix, up to normalization and with
appropriate boundary and sector conventions, acts through a
spin representation of an orthogonal transformation.
Let $W$ be a complex Hilbert space with conjugation
$\mathfrak c$ and bilinear form
$(x,y)=\langle\mathfrak c x,y\rangle$.
A compatible \textbf{polarization} is a decomposition
\begin{equation}\label{eq:polarization}
  W \;=\; W_+ \oplus W_-,
  \qquad W_-=\mathfrak c W_+,
\end{equation}
where $W_\pm$ are mutually orthogonal in the Hermitian inner
product and isotropic for the bilinear form. The Clifford
algebra $\Cl(W)$ is generated by $W$ subject to
$vw+wv=(v,w)\mathbf1$.
The polarization gives a Fock representation on
$\Alt(W_+)=\C\oplus\Alt^1(W_+)\oplus\cdots$ through
\begin{equation}
  F_Q(w) \;=\; a^*(w_+) + a(\mathfrak c w_-),
  \qquad w=w_++w_-.
\end{equation}
Here $Q$ is the orthogonal projection onto $W_+$,
$a^*$ is linear and $a$ is conjugate-linear in its argument.
The vacuum $|0\rangle=1\oplus0\oplus\cdots$ is annihilated
by every $a(f)$, $f\in W_+$.

\subsection{Polarization from the transfer matrix spectrum}

The mechanism underlying a transfer-matrix polarization can
be described in finite dimensions as follows. Suppose that
an induced transformation $T_M$ is positive self-adjoint,
preserves the bilinear form, and has no eigenvalue equal to
one. Define
\begin{align}
  W_M^+ &=
  \operatorname{span}\{\text{eigenvectors of }T_M
                          \text{ with eigenvalue }<1\},\\
  W_M^- &=
  \operatorname{span}\{\text{eigenvectors of }T_M
                          \text{ with eigenvalue }>1\}.
\end{align}
Isotropy follows from
$(u,v)=(T_Mu,T_Mv)=\alpha\beta(u,v)$ for eigenvectors with
eigenvalues $\alpha,\beta$ in the same sector.
Hermitian orthogonality follows from self-adjointness, and
bilinear orthogonality of the transformation implies
$\mathfrak c T_M\mathfrak c=T_M^{-1}$.
Thus the two spectral subspaces are exchanged by
$\mathfrak c$.

When the induced action on creation operators is by the
contracting sector, the corresponding positive transfer
implementer, normalized to fix the Fock vacuum, is the
second quantisation of that contraction. The vacuum then
has maximal eigenvalue. The particular spectral assumptions
and boundary sectors in the Ising transfer problem are
discussed in \cite{Palmer07}; no uniform infinite-volume
spectral gap is inferred here from the finite-dimensional
construction.

\subsection{Modular interpretation of the polarization}

The reciprocal eigenvalues in the two polarized sectors
are structurally reminiscent of the reciprocal one-particle
modular operators of a thermal CAR representation.
The constructions nevertheless start from different data:
an induced transfer transformation in the first case, and
a state covariance in the second.

In particular, an invariant Fock vacuum is a zero-particle
vector and need not correspond to a zero-energy
one-particle mode. Fixed vectors of a standard Gibbs modular
group also arise from zero energy differences. These
distinctions are important for the Jacobi operator below,
whose one-particle spectrum is bounded away from zero at
fixed $h>1$.

\subsection{Spectral curve and elliptic uniformization}

An additional feature of planar Ising transfer-matrix
analysis is the appearance of an elliptic spectral curve
\cite{Palmer07}. We record the elementary geometry of the
relevant type of dispersion relation to distinguish the
spectral parameter of this construction from modular time.

For a two-dimensional Fourier block $T_z$ the characteristic
curve is of the form
\begin{equation}\label{eq:spec_curve_ising}
  M \;=\; \{\,(z,\lambda)\in(\C^\times)^2
      \mid \det(\lambda I-T_z)=0\,\}.
\end{equation}
Consider the Ising dispersion relation written in the
normalization
\begin{equation}\label{eq:sch}
  s_1\frac{z+z^{-1}}{2}
  +s_2\frac{\lambda+\lambda^{-1}}{2}
  \;=\; c_1c_2 ,
\end{equation}
where $s_i=\sinh(2K_i)$, $c_i=\cosh(2K_i)$ and $K_i>0$.
Equivalently, this is the characteristic equation of a
determinant-one block with trace
$(2c_1c_2-s_1(z+z^{-1}))/s_2$.
Putting $w=s_2z(\lambda-\lambda^{-1})$ yields
\begin{equation}\label{eq:uni_ising}
  w^2=\bigl(2c_1c_2z-s_1(z^2+1)\bigr)^2-4s_2^2z^2,
  \qquad du=\frac{dz}{w}.
\end{equation}
When the polynomial on the right has four distinct roots,
the smooth compactification of this double cover of
$\mathbb P^1$ has genus one by the Riemann--Hurwitz formula.
The integral of $dz/w$ gives an elliptic uniformization
coordinate modulo its period lattice. Degenerate parameters
require separate treatment.

The existence of this elliptic coordinate supplies neither
a modular KMS strip nor a Tomita conjugation. In particular,
the coordinate in (\ref{eq:uni_ising}) is not identified with
the time parameter of a boundary semigroup in the subsequent
sections.

\subsection{Magnetization}

The Clifford and spectral-curve constructions also enter
the analysis of planar Ising correlations and spontaneous
magnetization~\cite{Palmer07,Yang52}.
These results provide historical context for the use of
fermionic representations in lattice statistical mechanics.
No magnetization or determinant formula is used to identify
a corner covariance in this paper.

\subsection{Explicit CAR modular data for the boundary Gibbs state}
\label{sec:ising_car}

We write $\mathcal F_-(\mathcal K)$ for the antisymmetric
Fock space over $\mathcal K$, $\Gamma$ for multiplicative
fermionic second quantisation and $d\Gamma$ for additive
second quantisation. For positive unbounded operators,
second quantisation is understood sector by sector by
spectral calculus.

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
project onto the first summand, identified with $p$. Define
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
On $\mathcal F_-(p)$ define the self-dual fields and their
von Neumann algebra by
\[
 F(\xi)=a^*(P\xi)+a(P\mathfrak c\xi),
 \qquad M(q)=\{F(\xi):\xi\in q\}''.
\]
The vacuum $\Omega$ is cyclic and separating for $M(q)$.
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
The modular conjugation fixes $\Omega$ and acts by
\[
 J_\beta(\xi_1\wedge\cdots\wedge\xi_n)
 =j\xi_n\wedge\cdots\wedge j\xi_1.
\]
The represented CAR creation operators are
\begin{equation}\label{eq:aw_car_generators}
 b_\beta^*(f)=
 a^*((1-C_\beta)^{1/2}f\oplus0)
 +a(0\oplus\overline{C_\beta^{1/2}f}).
\end{equation}
The vacuum state is gauge-invariant quasifree with covariance
$C_\beta$. If $\tr_{\mathcal F_-(\mathcal K)}
e^{-\beta d\Gamma(A)}<\infty$, its cyclic CAR representation
is unitarily equivalent to the GNS representation of the
restriction of the boundary Gibbs state of
Theorem~\ref{thm:main} to the CAR algebra. The equivalence
extends to the generated von Neumann algebras.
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
If $Vx\in p$, then $R^{1/2}jx=0$, whence $x=0$.
If $y\in p\cap q^\perp$, then
$R^{1/2}y=V^*y=0$, whence $y=0$. This proves
(\ref{eq:generic}).

We give the modular graph calculation, in the
self-dual CAR framework discussed in~\cite{Lledo09}.
The subspace $Pq=\operatorname{Ran}R^{1/2}$ is dense in
$p$. Products of the fields, after subtracting their vacuum
contractions, yield all finite wedges of vectors in $Pq$
when applied to $\Omega$. Thus $\Omega$ is cyclic for $M(q)$.
Similarly, $Pq^\perp$ is dense in $p$, since its orthogonal
complement in $p$ is $p\cap q$. As $q^\perp$ is
$\mathfrak c$-invariant, its fields anticommute with those
of $q$. If $\Pi=(-1)^{d\Gamma(\mathbf1)}$ is Fock parity,
then $\Pi F(\eta)$ commutes with $M(q)$ for $\eta\in q^\perp$.
Products of these twisted fields applied to $\Omega$ have
dense linear span by the same finite-wedge argument.
Consequently $\Omega$ is separating for $M(q)$.

The one-particle Tomita map on $Pq$ satisfies
\[
 sR^{1/2}x=R^{1/2}jx=j(1-R)^{1/2}x.
\]
The positive operator with square root
$(1-R)^{1/2}R^{-1/2}$ has square-root domain
$\operatorname{Ran}R^{1/2}$, as follows from
$1+(1-r)/r=1/r$ in the spectral calculus of $R$.
Thus $s=j\delta_\beta^{1/2}$ is closed, and
\[
 \operatorname{gra}\delta_\beta
 =\{(Rx,(1-R)x):x\in p\}.
\]
Substitution of (\ref{eq:corner_covariance}) gives
(\ref{eq:delta_p}).

For completeness, the extension to Fock space follows by
vacuum normal ordering. A normally ordered product of
$F(Vx_1),\ldots,F(Vx_n)$ applied to $\Omega$ gives
$R^{1/2}x_1\wedge\cdots\wedge R^{1/2}x_n$.
Taking the adjoint of the normally ordered product reverses
the order and replaces each $x_i$ by $jx_i$. Hence the
Tomita map on these vectors is
\[
 \xi_1\wedge\cdots\wedge\xi_n
 \longmapsto s\xi_n\wedge\cdots\wedge s\xi_1,
 \qquad \xi_i\in\operatorname{Dom}s.
\]
The algebraic finite wedges of $\operatorname{Dom}s$ are a
core for the resulting direct sum of closed sector operators:
one may first truncate particle number and then truncate the
one-particle spectral variables of $\delta_\beta$ to compact
subintervals of $(0,\infty)$. On the other hand, field
polynomials applied to $\Omega$ form a Tomita core by
strong-$*$ approximation of the unit ball of the generated
von Neumann algebra. Normal ordering does not change their
linear span. The polar decomposition therefore gives the
stated reversal conjugation and
$\Delta_\beta=\Gamma(\delta_\beta)$. Taking logarithms on
each particle sector proves (\ref{eq:car_modular_group}).

Finally, $F(V(f\oplus0))$ is the operator in
(\ref{eq:aw_car_generators}); the fields obtained from
$V(0\oplus\bar f)$ are its adjoints. The CAR give
\[
 \langle\Omega,b_\beta^*(f)b_\beta(g)\Omega\rangle
 =\langle g,C_\beta f\rangle,\qquad
 \langle\Omega,b_\beta(f)b_\beta(g)\Omega\rangle=0.
\]
The state is gauge-invariant quasifree by the vacuum Wick
rule. In the trace-class case, diagonalising $A$ gives
independent fermionic occupation probabilities
$(1+e^{\beta\varepsilon_j})^{-1}$ in the Gibbs state.
The covariances, and hence all CAR correlation functions,
coincide. Uniqueness of the cyclic GNS representation gives
the equivalence. The ordinary Fock representation of the
CAR is irreducible, so its von Neumann closure is the full
algebra of bounded operators. The Gibbs representation is
normal on that algebra, and its cyclic subspace generated by
the CAR is the full standard Hilbert space by strong
approximation. This proves the last assertion.
\end{proof}

\begin{remark}\label{rem:localization_scope}
The subspace $q$ above is constructed from the thermal
covariance. It is not identified here with the geometric
quadrant subspace of a planar Ising transfer-matrix
representation. Such an identification requires an
independent calculation of the physical corner covariance.
The doubled fermionic construction is of Araki--Wyss type;
it is distinct from the bosonic Araki--Woods construction
for the canonical commutation relations~\cite{ArakiWoods63}.
\end{remark}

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
for some $\beta>0$. We may shift the infimum of its spectrum
to zero without changing the normalized Gibbs state. Put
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
 -\mathbf1\otimes\overline{H_\partial}\bigr),
\end{equation}
where the difference is understood by joint spectral
calculus. If $H_\partial e_j=E_je_j$, its eigenvalues on
the matrix units $E_{jk}=|e_j\rangle\langle e_k|$ are
$\beta(E_j-E_k)$. The boundary energies and the standard
modular energies therefore have different spectral
interpretations.

The continuation in (\ref{eq:boundary_bridge}) does not
require a bounded-operator holomorphic extension through
the imaginary axis. In general such an extension does not
exist for unbounded $H_\partial$: in that case
$\|e^{-\epsilon H_\partial}-\mathbf1\|=1$ for every
$\epsilon>0$.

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
Euclidean realization of the Gibbs modular dynamics, not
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

The trace-class hypothesis provides an energy eigenbasis
of $H_\partial$. Define the linear unitary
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
For each fixed $\lambda$ these Fourier coefficients are
summable, so the scalar periodic kernel is positive
definite. The spectral theorem and the constant zero-mode
block therefore give a positive-definite operator-valued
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
$s\mapsto-s$ on $\mathbb T_1$. More explicitly, on the
Hilbert space generated by the kernel
$\Phi(t-s)$, reflection sends the kernel vector at $s$
with coefficient $c$ to the one at $-s$ with the same
coefficient. Evenness of $\Phi$ makes this a linear
unitary involution, and (\ref{eq:rp_standard}) is the
positivity of its reflected form on the positive semicircle.

For completeness, the corresponding Osterwalder--Schrader
(OS) Hilbert space~\cite{OS73} can be identified explicitly
with the standard modular Hilbert space. On the formal
positive-time kernel vectors define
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
kernel vectors. For fixed $s$ the right-hand side is
vector-valued holomorphic for
$-s<\Re r<1/2-s$, by the two exponentially damped
spectral components of $\mathcal W_sc$. Its unitary
continuation to $r=it$ is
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
kernel (\ref{eq:rp_circle_kernel}) has not been identified
with a physical CTM. Identifying such a kernel with an
independently specified Euclidean lattice system requires
further model-dependent information.

\section{The boundary semigroup and its standard modular group}
\label{sec:main}

We distinguish the positive boundary Hamiltonian $H_\partial$
from the generally signed standard modular Hamiltonian $K_\beta$.
The symbol $\Delta_\beta$ denotes the Tomita--Takesaki
modular operator of the thermal state, never its
unnormalized density matrix.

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
The matrix units have dense span in the Hilbert--Schmidt
space, and $\rho_\beta^{1/2}$ has dense range in $\mathcal F$.
Thus $\Omega_\beta$ is cyclic and separating, and the
Tomita operator satisfies
\[
 SE_{jk}=\sqrt{p_j/p_k}\,E_{kj}.
\]
The finite matrix units form a core for the corresponding
weighted conjugate-linear permutation operator, as is seen
by truncating both indices in its graph norm. On every
$X\rho_\beta^{1/2}$ this operator acts as
$X^*\rho_\beta^{1/2}$, so it is exactly the closed Tomita
operator. Its polar decomposition gives
$J_\beta Y=Y^*$ and
$\Delta_\beta E_{jk}=(p_j/p_k)E_{jk}$.
Since $p_j=Z_\beta^{-1}e^{-\beta E_j}$,
where $H_\partial e_j=E_je_j$, this proves
(\ref{eq:two_sided_def})--(\ref{eq:ctm_from_delta}).
The difference in (\ref{eq:ctm_from_delta}) is the
self-adjoint operator defined by joint spectral calculus.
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
by dominated convergence, where $\mu_\xi$ is the spectral
measure of $H_\partial$ in $\xi$. The tensor-product formula
follows from (\ref{eq:ctm_from_delta}).
\end{proof}

\begin{remark}
The positive operator $H_\partial$ is not in general
$K_\beta$. Indeed $J_\beta K_\beta J_\beta=-K_\beta$.
The identification of a particular Boltzmann corner with
$B(u)$, and the identification of a scaling limit with
a relativistic wedge, are separate problems.
\end{remark}

\begin{remark}[A finite-dimensional illustration]\label{rem:numeric}
For $H_\partial=\operatorname{diag}(0,E)$ with $E>0$, the
boundary unitary has eigenvalues $1,e^{-i\beta tE}$.
On the four-dimensional standard Hilbert space the modular
unitary has eigenvalues, with multiplicity,
\[
 1,\quad 1,\quad e^{-i\beta tE},\quad e^{i\beta tE}.
\]
Thus even in the smallest nontrivial Gibbs system a
one-sided continuation cannot replace the standard
implementation. The two eigenvalues equal to one arise
from diagonal matrix units, independently of the value of
the positive excitation energy.
\end{remark}

\subsection{The lattice KMS condition}

The Gibbs density constructed from a finite-dimensional
boundary Hamiltonian satisfies a finite-temperature KMS
condition. We record the direct trace calculation to fix the
time and sign conventions. No identification of the boundary
dynamics with a Lorentz boost is required.

\begin{lemma}[KMS condition for a finite boundary Gibbs state]
\label{lem:kms}
Let $\bL$ be self-adjoint on a finite-dimensional Hilbert
space, let $M_N$ denote its full matrix algebra, and let
$u>0$. Put $\rho_u=e^{-u\bL}/Z_u$ and
$\omega_u(X)=\tr(\rho_u X)$, where $Z_u=\tr(e^{-u\bL})$.
With respect to the boundary flow
$\alpha_t=\Ad(e^{-it\bL})$, the state $\omega_u$ satisfies
the KMS condition at inverse temperature $u$; its modular
group is $\sigma_t^u=\alpha_{ut}$.
For all $X,Y\in M_N$ the function
$F_{XY}(z)=\omega_u(X\,\alpha_z(Y))$, where
$\alpha_z(Y)=e^{-iz\bL}Ye^{iz\bL}$, is entire and satisfies
\begin{equation}\label{eq:kms_ctm}
  F_{XY}(t - iu) \;=\; \omega_u\bigl(\alpha_t(Y)\,X\bigr),
  \qquad t\in\R .
\end{equation}
It is bounded on the closed strip $-u\leq\Im z\leq0$.
The rescaled function $F_{XY}(uz)$ satisfies the modular
KMS condition on the strip of width one.
\end{lemma}

\begin{proof}
Since $M_N$ is finite-dimensional, $\rho_u$ is invertible
and $F_{XY}$ is entire. The boundedness on the indicated
strip follows from the bounded imaginary-time exponentials
and unitarity of the real-time evolution. Using cyclicity of
the trace and commutativity of the exponentials in $\bL$,
\begin{align}
  F_{XY}(t - iu)
  &= Z_u^{-1}\,\tr\!\Bigl(e^{-u\bL}\,X\,
      e^{-i(t-iu)\bL}\,Y\,e^{i(t-iu)\bL}\Bigr) \nonumber\\
  &= Z_u^{-1}\,\tr\!\Bigl(e^{-u\bL}\,X\,
      e^{-it\bL}e^{-u\bL}\,Y\,e^{it\bL}e^{u\bL}\Bigr) \nonumber\\
  &= Z_u^{-1}\,\tr\!\Bigl(e^{-u\bL}\,e^{-it\bL}\,Y\,e^{it\bL}\,X\Bigr)
   \;=\; \omega_u\bigl(\alpha_t(Y)\,X\bigr).
\end{align}
The assertion about the modular group follows from
Theorem~\ref{thm:main}, after an irrelevant scalar shift of
$\bL$ if necessary.
\end{proof}

The modular flow is the rescaled boundary flow
$\sigma_t^\beta=\alpha_{\beta t}$.
In particular, every bounded spectral function of
$H_\partial$, including $B(u)$, is fixed by this flow.
The KMS condition concerns the analytic continuation of
correlation functions and the interchange of operator
orderings. It does not imply translation of a separate
lattice spectral parameter.

\subsection{The spectral problem for the chosen boundary Hamiltonian}

The preceding modular statements require no equidistance
hypothesis. For the particular isotropic free-fermion
boundary Hamiltonian studied below, an equally spaced
one-particle spectrum follows from an explicit
$\mathfrak{su}(1,1)$ conjugacy.

The many-body boundary spectrum consists of fermionic
occupation-number sums, while the standard modular generator
has energy differences as its eigenvalues, with the
appropriate factor of $\beta$. These three spectral
problems must be distinguished.

\section{The exact one-particle structure: affine $\mathfrak{su}(1,1)$}
\label{sec:su11}

For the isotropic inhomogeneous free-fermion chain at $h>1$,
the single-fermion operator lies in a lowest-weight
representation of $\mathfrak{su}(1,1)$ and admits an explicit
unitary diagonalisation. We establish this structure and its
consequences, together with a related affine Jacobi problem
on the disorder line. The next section uses the isotropic
eigenvectors to construct the continuum limits.

\subsection{The corner Hamiltonian and its provenance}

Following the inhomogeneous $XY$ problem studied by Truong
and Peschel~\cite{PeschelTruong90}, we consider
\begin{equation}\label{eq:pt_ham}
 \begin{split}
  H_N &= \sum_{n=1}^{N-1} n\,H_{n,n+1},\\
  H_{n,n+1} &=
    \sigma^x_n\sigma^x_{n+1}
   +\lambda\,\sigma^y_n\sigma^y_{n+1}
   +h\bigl(\sigma^z_n+\sigma^z_{n+1}\bigr).
 \end{split}
\end{equation}
Weighted Hamiltonians of this type occur in Hamiltonian-limit
constructions of corner transfer matrices. A first-order
expansion of local weights determines an infinitesimal
generator; it does not by itself identify a finite-parameter
corner with its exponential. For the isotropic chain an
explicit nonnegative-weight product-limit construction is
given in Theorem~\ref{thm:agreement}.

The parameter $\lambda=0$ gives an inhomogeneous transverse
Ising spin Hamiltonian, whereas $\lambda=1$ gives a
number-conserving XX Hamiltonian after the Jordan--Wigner
transformation. For general anisotropy the fermionic
Hamiltonian also contains pairing terms, and its
single-particle excitation problem is not in general the
number-conserving Jacobi problem treated here.
Our principal result concerns $\lambda=1$, $h>1$. We also
analyze the related tridiagonal expression on the line
$\lambda=h^2$ in Corollary~\ref{cor:disorder}. None of
these spin-Hamiltonian identifications asserts equality
with an independently specified finite-parameter planar
Boltzmann corner.

\subsection{The $\mathfrak{su}(1,1)$ structure}

Let $W=\ell^2(\N_0)$ with orthonormal basis $e_m$,
$m=0,1,2,\dots$, and let
\begin{equation}\label{eq:su11_gen}
  K_0e_m = (m+\tfrac12)e_m,\qquad
  K_+e_m = (m+1)e_{m+1},\qquad
  K_-e_m = m\,e_{m-1},
\end{equation}
where $K_-e_0=0$. When using site labels $n\geq1$, we
write $|n\rangle=e_{n-1}$ and $v_n=\langle n|v\rangle$.

\begin{lemma}[Domains and core]\label{lem:su11_dom}
Let $\mathcal D_0=\operatorname{span}\{e_m:m\in\N_0\}$,
the finitely supported vectors. The operators $K_0$, $K_\pm$
and $G=\tfrac12(K_+-K_-)$ map $\mathcal D_0$ into itself,
and $\mathcal D_0$ is a common core for their closures.
The closures of $K_+$ and $K_-$ are mutual adjoints.
The operators $K_0$, $iG$ and the real Jacobi expressions
$A K_0+B(K_++K_-)$, $A,B\in\R$, are essentially
self-adjoint on $\mathcal D_0$.
In particular, the closure of $G$ is skew-adjoint, and
$U(t)=e^{tG}$ is a strongly continuous one-parameter group
of unitaries on $W$.

Under the Hardy-space identification $e_m\mapsto z^m$,
\[
 (U(t)f)(z)=
 \frac{\sqrt{1-r_t^2}}{1-r_tz}
 f\left(\frac{z-r_t}{1-r_tz}\right),
 \qquad r_t=\tanh(t/2).
\]
The finitely supported vectors are not invariant under
$U(t)$ for $t\ne0$. The space of functions holomorphic on
a neighbourhood of the closed unit disk is a dense
invariant domain for $U(t)$ and the differential
expressions representing $K_0,K_\pm$ and $G$.
\end{lemma}

\begin{proof}
The finite-support assertions follow directly from
(\ref{eq:su11_gen}). The maximal weighted shifts corresponding
to $K_\pm$ have common domain
\[
 \operatorname{Dom}K_0=
 \left\{v\in W:\sum_{m\geq0}m^2|\langle e_m,v\rangle|^2
 <\infty\right\}.
\]
The formulas for their matrix elements show that the maximal
shifts are mutual adjoints. Truncating the coefficient
sequence proves graph-norm density of $\mathcal D_0$ for
both shifts and for the diagonal operator $K_0$.

The operator $iG$ is a Hermitian Jacobi matrix with
off-diagonal entries of modulus $(m+1)/2$. A diagonal
change of phases makes its off-diagonal entries real and
positive. Similarly, when $B\ne0$ the real Jacobi
expression in the statement has off-diagonal entries of
modulus $|B|(m+1)$. Carleman's criterion for Jacobi
matrices applies in both cases because the sum of the
reciprocals of these moduli diverges. The case $B=0$ is
diagonal. Thus the indicated operators are essentially
self-adjoint on $\mathcal D_0$. We use the same symbols for
their closures when no confusion can arise.

We now verify the Hardy-space formula. On polynomials,
\[
 K_0=z\frac{d}{dz}+\frac12,\qquad
 K_+=z^2\frac{d}{dz}+z,\qquad K_-=\frac{d}{dz},
\]
and therefore
\[
 G=\frac12\left((z^2-1)\frac{d}{dz}+z\right).
\]
Write $\varphi_t(z)=(z-r_t)/(1-r_tz)$ and
$d_t(z)=\sqrt{1-r_t^2}/(1-r_tz)$.
The map $\varphi_t$ is an automorphism of the unit disk,
and on the unit circle
$|\varphi_t'(z)|=|d_t(z)|^2$.
The boundary change of variables proves that
$f\mapsto d_t(f\circ\varphi_t)$ is isometric on the Hardy
space. The addition formula for $\tanh$ gives the group
law, including the multiplicative factor $d_t$, and the
inverse is obtained by replacing $t$ by $-t$.
Strong continuity follows first on polynomials and then by
density and unitarity. Differentiating at zero on polynomials
gives the displayed expression for $G$. Essential
skew-adjointness on $\mathcal D_0$ identifies this unitary
group with $e^{tG}$.

For $t\ne0$ one has
\[
 U(t)e_0=\sqrt{1-r_t^2}\sum_{m\geq0}r_t^m e_m,
\]
which is not finitely supported. On the other hand,
functions holomorphic on a neighbourhood of the closed disk
remain of this class under the displayed weighted
composition and under the differential expressions.
Their Taylor coefficients decay exponentially, so they
belong to the domains of all the finite products of the
generators used below. For $t$ near any fixed real value,
the weighted composition formula and its derivatives are
holomorphic on a common slightly larger disk for each such
function. This also justifies differentiation of the
conjugated differential operators on this invariant domain.
\end{proof}

\begin{lemma}\label{lem:su11_rep}
The operators (\ref{eq:su11_gen}) satisfy
$[K_0,K_\pm]=\pm K_\pm$ and $[K_-,K_+]=2K_0$ on their
common invariant domain. They realize the lowest-weight
representation $D^+(k_0)$ of $\mathfrak{su}(1,1)$ with
$k_0=\tfrac12$, the limiting lowest-weight case in the
square-integrable discrete-series terminology, and Casimir
$C=K_0^2-\tfrac12(K_+K_-+K_-K_+)=-\tfrac14\mathbf1$.
Moreover, after the scalar shift and factor of $\tfrac12$
in (\ref{eq:xx_boundary_correction}), the semi-infinite
one-particle expression associated with
(\ref{eq:pt_ham}) at $\lambda=1$ is
\begin{equation}\label{eq:pt_tridiag}
  (n-1)v_{n-1}+n\,v_{n+1}+h(2n-1)v_n
  \;=\;\varepsilon v_n,\qquad n\geq1,
\end{equation}
where the term with $v_0$ is omitted. The finite-chain
endpoint is treated separately in
Theorem~\ref{thm:agreement}. With $m=n-1$ and
$u_m=v_{m+1}$ the Jacobi expression is
\begin{equation}
  (A_hu)_m=(m+1)u_{m+1}+m\,u_{m-1}+h(2m+1)u_m,
\end{equation}
and hence
\begin{equation}\label{eq:iso_su11}
  A_h \;=\; 2h\,K_0 \;+\; (K_+ + K_-),
\end{equation}
where the right-hand side denotes the self-adjoint closure
of its restriction to $\mathcal D_0$.
\end{lemma}

\begin{proof}
On the basis vectors,
\[
 [K_0,K_+]e_m=(m+1)e_{m+1},\qquad
 [K_0,K_-]e_m=-m e_{m-1}.
\]
Also $K_-K_+e_m=(m+1)^2e_m$ and
$K_+K_-e_m=m^2e_m$, so
$[K_-,K_+]e_m=(2m+1)e_m=2K_0e_m$.
The Casimir follows from
\[
 Ce_m=\left[(m+\tfrac12)^2
       -\tfrac12\bigl(m^2+(m+1)^2\bigr)\right]e_m
       =-\tfrac14e_m.
\]
The vector $e_0$ is a lowest-weight vector and its iterated
images under $K_+$ span $\mathcal D_0$. These are the
lowest-weight representation formulas at $k_0=\tfrac12$.
The differential expressions of
Lemma~\ref{lem:su11_dom} extend the identities to the
invariant holomorphic domain.

The finite-chain calculation in
Theorem~\ref{thm:agreement} gives the coefficients of
(\ref{eq:pt_tridiag}) away from the moving right endpoint.
The diagonal of the right-hand side of
(\ref{eq:iso_su11}) is $2h(m+\tfrac12)=h(2m+1)$ and its
off-diagonal element $(m,m+1)$ is $m+1$. These are exactly
the required entries.
\end{proof}

\begin{theorem}[Exact diagonalisation]\label{thm:su11}
Let $A,B\in\R$ with $A>2|B|$, and set
\begin{equation}
 \begin{split}
  X&=A K_0+B(K_++K_-),\\
  \kappa&=\sqrt{A^2-4B^2},\qquad
  \theta=\operatorname{arctanh}\left(\frac{2B}{A}\right),
 \end{split}
\end{equation}
where $X$ denotes the self-adjoint closure on
$\mathcal D_0$. With $U(t)=\exp(tG)$ and
$G=\tfrac12(K_+-K_-)$ as in Lemma~\ref{lem:su11_dom},
one has
\begin{equation}\label{eq:su11_conj}
  X \;=\; \kappa\; U(-\theta)\,K_0\,U(-\theta)^{-1}.
\end{equation}
Consequently:
\begin{enumerate}
  \item $\operatorname{spec}X=
  \{\kappa(m+\tfrac12):m=0,1,2,\dots\}$ is simple and
  purely discrete, with normalized eigenvectors
  $\psi_m=U(-\theta)e_m$;
  \item $\psi_0$ is a Perelomov $\mathfrak{su}(1,1)$
  coherent state:
  $|\langle n|\psi_0\rangle|^2=(1-q)q^{n-1}$, $n\geq1$,
  with
    \begin{equation}\label{eq:q_coherent}
      q \;=\; \tanh^2(\theta/2)
    \end{equation}
  and with the geometric distribution interpreted as
  concentrated at $n=1$ if $q=0$;
  \item all positive integer moments of the site position
  are finite and can be evaluated by the conjugated
  position operator. In particular,
    \begin{equation}\label{eq:mean_pos}
      \langle n\rangle_m
      \;=\;\langle\psi_m,(K_0+\tfrac12)\psi_m\rangle
      \;=\;(m+\tfrac12)\,\frac{A}{\kappa}+\tfrac12 .
    \end{equation}
\end{enumerate}
\end{theorem}

\begin{proof}
Put $K_x=\tfrac12(K_++K_-)$.
On the invariant holomorphic domain of
Lemma~\ref{lem:su11_dom}, let
$f(t)=U(t)K_0U(-t)$ and $g(t)=U(t)K_xU(-t)$.
The commutators $[G,K_0]=-K_x$ and $[G,K_x]=-K_0$
give $f'=-g$, $g'=-f$, and therefore $f''=f$ on this
domain. With $f(0)=K_0$, $f'(0)=-K_x$, one obtains
\[
  U(t)K_0U(-t)=K_0\cosh t-K_x\sinh t.
\]
Taking $t=-\theta$ and multiplying by $\kappa$ gives
\[
 \kappa U(-\theta)K_0U(\theta)
 =\kappa\cosh\theta\,K_0+\kappa\sinh\theta\,K_x
 =A K_0+2B K_x,
\]
since $\kappa\cosh\theta=A$ and
$\kappa\sinh\theta=2B$ for $A>2|B|$.
The self-adjoint conjugated operator thus agrees with the
Jacobi expression on $\mathcal D_0$. Essential
self-adjointness there proves (\ref{eq:su11_conj}) as an
identity of self-adjoint operators. The spectral assertion
follows from the simple spectrum of $K_0$.

For the ground mode, write $r=\tanh(\theta/2)$.
The Hardy-space formula gives
\[
 U(-\theta)e_0
 =\sqrt{1-r^2}\sum_{m\geq0}(-r)^m e_m.
\]
This is the normalized lowest-weight coherent state with
parameter $-r$, and its site probabilities give
(\ref{eq:q_coherent}).
For (\ref{eq:iso_su11}) with $h>1$, put
$\Delta_h=\sqrt{h^2-1}$ and
$\theta_h=\operatorname{arctanh}(1/h)$.
Here $\Delta_h$ denotes a scalar energy scale, not a modular
operator. Since $\sinh\theta_h=1/\Delta_h$ and
$\cosh\theta_h=h/\Delta_h$,
\[
 \tanh(\theta_h/2)=\frac{1}{h+\Delta_h}
 =h-\Delta_h=e^{-\operatorname{arccosh}h}.
\]

Finally, the site position operator is
$K_0+\tfrac12\mathbf1$. Its $k$-th moment in $\psi_m$ is
\[
 \left\langle e_m,
 \left(K_0\cosh\theta-K_x\sinh\theta+
                  \tfrac12\mathbf1\right)^k e_m\right\rangle.
\]
The expression is finite and involves only finitely many
basis vectors for each fixed $k$. For $k=1$ the
off-diagonal expectation vanishes and
$\cosh\theta=A/\kappa$, giving (\ref{eq:mean_pos}).
\end{proof}

\begin{corollary}\label{cor:pt13}
For the isotropic chain $\lambda=1$ with $h>1$ one has
$A=2h$, $B=1$, $\tanh\theta_h=1/h$. Put
$D=\Delta_h=\sqrt{h^2-1}$, $r=h-D$ and $q=r^2$.
The common one-particle level spacing is $2D$, and
\begin{equation}\label{eq:pt13}
  \varepsilon_l \;=\; 2\sqrt{h^2-1}\,(l+\tfrac12)
  \;=\; (2l+1)\sqrt{h^2-1},
  \qquad l=0,1,2,\dots.
\end{equation}
This gives the isotropic spectral formula studied
in~\cite{PeschelTruong90}, with an explicit unitary
eigenbasis. In particular:
\begin{enumerate}
  \item the matrix elements of $U(-\theta_h)$ are
  geometrically weighted Meixner polynomials. With
  $\psi_{l,D}=U(-\theta_h)e_l$ and $m=n-1$,
  \[
   (-1)^m(\psi_{l,D})_{m+1}
     =\sqrt{1-q}\,r^{m+l}M_l(m;1,q),
  \]
  where
  \[
   M_l(m;1,q)=\sum_{k=0}^l
       \binom lk\binom mk(1-q^{-1})^k;
  \]
  \item the ground mode has alternating amplitudes
  $(\psi_{0,D})_n=\sqrt{1-q}\,(-\sqrt q)^{n-1}$,
  geometric probabilities with ratio $q$, mean position
  $1/(1-q)$, and probability decay length $-1/\log q$.
  Its amplitude decay length is $-2/\log q$.
  Higher modes carry the same alternating factor multiplied
  by a polynomial with additional sign changes;
  \item the mean position of the $l$-th mode is
  $\langle n\rangle_l=(l+\tfrac12)h/D+\tfrac12$.
\end{enumerate}
\end{corollary}

\begin{proof}
The spectrum and mean position follow from
Theorem~\ref{thm:su11}. The Hardy-space formula gives
\[
 \sum_{m\geq0}(-1)^m(\psi_{l,D})_{m+1}z^m
 =\sqrt{1-r^2}\,\frac{(r-z)^l}{(1-rz)^{l+1}}.
\]
Writing
$r-z=r(1-rz)+(r^2-1)z$ and expanding the numerator
yields the stated coefficients.
Unitarity gives the orthogonality relation
\[
 (1-q)\sum_{m\geq0}q^m
 M_l(m;1,q)M_k(m;1,q)=q^{-l}\delta_{lk}.
\]
In particular, for $l>0$ the polynomial factor is
orthogonal to the constant polynomial for a positive
measure, so it cannot have a fixed sign on the support.
The ground-mode mean and decay lengths follow directly
from its geometric probability distribution.
\end{proof}

\begin{remark}[Spectral measure]
The spectral measure of $A_h$ at $e_0$ is
\[
 \sum_{l\geq0}(1-q)q^l\,\delta_{(2l+1)D},
\]
since $|\langle e_0,\psi_{l,D}\rangle|^2=(1-q)q^l$.
The symmetry of the polynomial expression in $m$ and $l$
relates this geometric spectral weight to the geometric
weight in the site-space orthogonality relation. Neither
weight alone is an unweighted matrix element of the
diagonalising unitary.
\end{remark}

\subsection{The disorder line: a second exact case}

The disorder line $\lambda=h^2$ considered in
\cite{PeschelTruong90} leads to the tridiagonal expression
\begin{equation}\label{eq:pt_disorder}
  (n-1)h\,w_{n-1}+nh\,w_{n+1}
  +\bigl[(n-1)+h^2n\bigr]w_n
  \;=\;\varepsilon\,w_n .
\end{equation}
We describe its relation to the anisotropic single-particle
problem and then diagonalise it as an affine
$\mathfrak{su}(1,1)$ element.

For the Jordan--Wigner convention of
Theorem~\ref{thm:agreement}, let
$x_n=c_n^*+c_n$ and $y_n=i(c_n^*-c_n)$ be Majorana
operators. The bond contribution to $H_N/2$ at
$\lambda=h^2$ can be written as
\[
 -\frac{i}{2}(y_n+h y_{n+1})(h x_n+x_{n+1}).
\]
Indeed $\sigma_n^z=i x_n y_n$, and the two exchange
terms are $-i y_nx_{n+1}$ and $i x_ny_{n+1}$,
respectively, before multiplication by their couplings.
On the one-particle site space, define the bounded maps
from the bond space by
\[
 L|n\rangle=|n\rangle+h|n+1\rangle,\qquad
 R|n\rangle=h|n\rangle+|n+1\rangle,
\]
and let $D_b|n\rangle=n|n\rangle$ on the bond space.
The Majorana coefficient matrix is $L D_b R^*$.
Since $L^*L=R^*R$, the map $R v\mapsto L v$ extends to
an isometry between the closures of their ranges. At finite
size the corresponding identity holds with $N-1$ bonds
and $N$ sites. Thus the singular values of the coefficient
matrix agree with the eigenvalues of the positive matrix
$R D_b R^*$, including the finite-dimensional zero mode.
Its semi-infinite Jacobi expression is
(\ref{eq:pt_disorder}). For $|h|<1$ the bond maps are
bounded below, and the same factorization with the
nonnegative self-adjoint realization of $R D_bR^*$
holds on the half-line: the latter can be defined by the
closed form $\|D_b^{1/2}R^*w\|^2$ and agrees on finite
support with the essentially self-adjoint Jacobi
expression. This explains the normalization of the
auxiliary spectral problem.

\begin{corollary}[Disorder line]\label{cor:disorder}
With $m=n-1$, the matrix (\ref{eq:pt_disorder}) is exactly
\begin{equation}\label{eq:dis_su11}
  M_h \;=\; (1+h^2)\,K_0
  + h\,(K_+ + K_-)
  + \frac{h^2-1}{2}\,\mathbf{1}.
\end{equation}
For $|h|<1$, with $A=1+h^2$, $B=h$,
$\kappa=\sqrt{A^2-4B^2}=1-h^2$ and
$\tanh\theta=2h/(1+h^2)$, its spectrum is
\begin{equation}\label{eq:dis_spec}
  \varepsilon_l \;=\; (1-h^2)(l+\tfrac12)
  -\frac{1-h^2}{2}
  \;=\; l(1-h^2),\qquad l=0,1,2,\dots.
\end{equation}
In particular, $\varepsilon_0=0$ is a simple eigenvalue
with normalized localized eigenvector
$w_{n+1}=\sqrt{1-h^2}\,(-h)^n$, $n\geq0$.
\end{corollary}

\begin{proof}
The diagonal in (\ref{eq:dis_su11}) is
$(1+h^2)m+h^2$, and the off-diagonal element $(m,m+1)$
is $h(m+1)$, as required. For $|h|<1$ one has
$1+h^2>2|h|$, so Theorem~\ref{thm:su11} applies to the
nonconstant part of $M_h$. The affine shift gives
(\ref{eq:dis_spec}). Since $\tanh(\theta/2)=h$, the ground
mode follows from the Hardy-space formula.
\end{proof}

\begin{remark}[Origin of the zero mode]
The affine shift $(h^2-1)/2$ cancels the lowest eigenvalue
$(1-h^2)/2$ of the nonconstant part of $M_h$. Equivalently,
the displayed zero mode lies in $\ker R^*$, since its site
coefficients satisfy $w_{n+1}+h w_n=0$. The restriction
$|h|<1$ is essential for this vector to be square summable.
\end{remark}

\subsection{Exact fermionic Fock-space diagonalisation}

\begin{corollary}[Exact fermionic diagonalisation, $h>1$]
\label{cor:aw_exact}
Let $V_h=U(-\theta_h)$ be the one-particle unitary of
Theorem~\ref{thm:su11} and $\Gamma$ the fermionic second
quantisation. Define the boundary Hamiltonian
$\bL=H_\partial=d\Gamma(A_h)$. Then
\begin{equation}\label{eq:aw_exact}
 \begin{split}
  \bL&=d\Gamma(A_h)
  =2\Delta_h\,\Gamma(V_h)d\Gamma(K_0)\Gamma(V_h)^{-1},\\
  d\Gamma(K_0)&=\sum_{m\geq0}(m+\tfrac12)\,a_m^*a_m,
 \end{split}
\end{equation}
where $a_m=a(e_m)$.
Thus the positive fermionic boundary Hamiltonian is
unitarily equivalent to the diagonal occupation-number
Hamiltonian
\[
 2\Delta_h\sum_{m\geq0}(m+\tfrac12)a_m^*a_m
\]
by the explicit number-preserving Fock-space transformation
$\Gamma(V_h)$ with $\theta_h=\operatorname{arctanh}(1/h)$.
Its standard thermal modular generator is the signed
second-quantised operator of Theorem~\ref{thm:car_corner}.
\end{corollary}

\begin{proof}
The identity
$d\Gamma(VKV^{-1})=\Gamma(V)d\Gamma(K)\Gamma(V)^{-1}$
for a one-particle unitary $V$ follows sector by sector
from the definition of additive second quantisation.
Insert (\ref{eq:su11_conj}) with $A=2h$, $B=1$.
The occupation-number sum is understood as its
self-adjoint diagonal realization on the occupation basis.
The same sector decomposition gives
$\Gamma(e^{-uA_h})=\exp(-u\,d\Gamma(A_h))$, as used in
(\ref{eq:ctm_from_cliff}).
\end{proof}

The boundary many-body spectrum consists of the values
\[
 D\sum_{j\geq0}(2j+1)n_j,\qquad
 n_j\in\{0,1\},\quad \sum_j n_j<\infty.
\]
There are only finitely many configurations below any
fixed energy, so this set is closed and has finite
multiplicities when counted with its occupation basis.
For example, $2D$ is absent, whereas $8D$ is obtained
both as $D+7D$ and as $3D+5D$. Thus the simple
one-particle level spacing of (\ref{eq:pt13}) is not a
simple enumeration of the many-body energies. The
standard Gibbs modular generator instead involves
differences of such energies.

\section{The constructive scaling limit}
\label{sec:scaling}

We now pass from the lattice to two continuum
one-particle problems. The $\mathfrak{su}(1,1)$ form
makes the first limit explicit through the
Meixner--Laguerre transition. The second limit uses a
different spatial embedding and does not rescale the
one-particle energies.

\subsection{The continuum coupling of the lattice spacing}

For comparison, the translation-invariant one-particle
operator with nearest-neighbour hopping $c>0$ and onsite
term $2ch$ has dispersion
$\varepsilon(k)=2c(h+\cos k)$. Its band-edge expansion is
\begin{equation}\label{eq:mass_lat}
 \varepsilon(\pi+p)=2c(h-1)+cp^2+O(p^4).
\end{equation}
Thus $2c(h-1)$ is the band gap above zero for $h>1$,
and the critical dispersion is quadratic. We do not
identify this gap with an inverse spatial correlation
length or a relativistic mass.

In the following we set $c=1$ and impose the mathematical
scaling prescription
\begin{equation}\label{eq:key_relation}
 D:=\Delta_h=\sqrt{h^2-1},\qquad
 D^2=\mu a(1+O(a)),\qquad \mu>0,\qquad h>1.
\end{equation}
Two different embeddings will be used: the apex coordinate
$y=2Dn$, and the physical coordinate $Y=an$. Their operator
limits are different.

\subsection{The scaling limit of the one-particle operator}

Using the site convention $v_n=\langle e_{n-1},v\rangle$,
define
\begin{equation}\label{eq:scaling_id}
 (I_Dv)(y)=(2D)^{-1/2}(-1)^{n-1}v_n,
 \qquad 2D(n-1)\leq y<2Dn.
\end{equation}
Here $I_D$ is an isometry into $L^2(\R_+,dy)$, not a
surjective unitary. Its adjoint integrates over each cell
with the corresponding normalization and staggering.

\begin{theorem}[Apex scaling and Laguerre limit]
\label{thm:scaling}
Let $D=\sqrt{h^2-1}\downarrow0$ with $h>1$.
The Friedrichs realization $\widehat A$ of the differential
expression initially defined on $C_c^\infty(0,\infty)$ by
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
Its complete orthonormal eigenfunctions and eigenvalues are
\begin{equation}\label{eq:scaling_spec}
 w_j(y)=e^{-y/2}L_j(y),\qquad
 \widehat A w_j=(2j+1)w_j,\qquad j\geq0,
\end{equation}
where $L_j$ are the ordinary Laguerre polynomials.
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

\begin{proof}
\textbf{The limiting form and endpoint.}
Consider
\[
 \mathfrak t[f]=2\int_0^\infty y|f'|^2\,dy
              +\frac12\int_0^\infty y|f|^2\,dy
\]
on the domain in the statement. This is a closed form:
a Cauchy sequence for its form norm converges in $L^2$
and in the weighted derivative and potential norms, and
on every compact subinterval of $(0,\infty)$ the derivative
limit is the weak derivative of the $L^2$ limit.
We verify that $C_c^\infty(0,\infty)$ is a form core.

For the logarithmic cutoff
\[
  \chi_\epsilon(y)=
  \begin{cases}
    0,&y\le\epsilon^2,\\
    \log(y/\epsilon^2)/\log(1/\epsilon),&\epsilon^2<y<\epsilon,\\
    1,&y\ge\epsilon,
  \end{cases}
\]
one has
\[
 \int_0^\infty y|\chi_\epsilon'|^2\,dy
 =\frac1{\log(1/\epsilon)}\longrightarrow0.
\]
For bounded form-domain functions this proves cutoff
convergence at zero in the form norm, using absolute
continuity of the remaining integrals. General functions
are first truncated in their real and imaginary parts;
the truncations converge in the form norm by dominated
convergence. A cutoff equal to one on $(0,R)$ and zero
on $(2R,\infty)$, with derivative bounded by $C/R$,
removes the tail at infinity in the same norm.
Mollification away from the endpoints then proves the
core assertion. The resulting operator is the Friedrichs
realization.

The Laguerre differential equation
\[
 yL_j''+(1-y)L_j'+jL_j=0
\]
gives the differential identity in
(\ref{eq:scaling_spec}). Each $w_j$ belongs to the form
domain. Integration by parts against compactly supported
test functions, followed by the form-core approximation,
shows that $w_j$ belongs to the operator domain and has
the claimed eigenvalue. The ordinary Laguerre polynomials
are orthonormal for $e^{-y}dy$, and their span is dense
in that weighted $L^2$ space. For example, orthogonality
to all polynomials forces the Laplace transform of the
corresponding weighted function to vanish near zero, by
Cauchy--Schwarz and power-series expansion, and then to
vanish identically by uniqueness of the Laplace transform.
This proves completeness of the $w_j$.
Under $y=s^2$ the differential expression becomes
\[
 -\frac12\left(\frac{d^2}{ds^2}
          +\frac1s\frac{d}{ds}\right)+\frac{s^2}{2}
\]
in $L^2(\R_+,2s\,ds)$, the radial oscillator realization.

\textbf{Fixed-mode convergence.}
By Corollary~\ref{cor:pt13}, the normalized eigenfunction
of energy $(2j+1)D$ has the generating function stated in
the theorem and exact coefficients
\[
  (-1)^m(\psi_{j,D})_{m+1}
  =\sqrt{1-r^2}\;r^{m+j}
        \sum_{k=0}^j\binom jk\binom mk(1-r^{-2})^k .
\]
As $D\downarrow0$, $r=e^{-\operatorname{arsinh}D}$ and
$1-r^2=2Dr$. For fixed $y>0$ the cell index is
$m=\lfloor y/(2D)\rfloor$, so for each fixed $k$,
\[
  r^{m+j}\longrightarrow e^{-y/2},\qquad
  \binom mk(1-r^{-2})^k\longrightarrow\frac{(-y)^k}{k!}.
\]
Hence
\[
  I_D\psi_{j,D}(y)\longrightarrow
  e^{-y/2}\sum_{k=0}^j\binom jk\frac{(-y)^k}{k!}
  =e^{-y/2}L_j(y).
\]
For $D$ small, $\operatorname{arsinh}D\geq D/2$ and
$|1-r^{-2}|\leq C D$. Together with $m\leq y/(2D)$
and $\binom mk\leq m^k/k!$, these inequalities give
\[
 |I_D\psi_{j,D}(y)|\leq C_j(1+y^j)e^{-cy}
\]
for some $c>0$ independent of sufficiently small $D$.
Dominated convergence yields $I_D\psi_{j,D}\to w_j$
in $L^2(0,\infty)$.

\textbf{Generalized norm-resolvent convergence.}
Put
$P_{j,D}=|I_D\psi_{j,D}\rangle\langle I_D\psi_{j,D}|$
and $P_j=|w_j\rangle\langle w_j|$.
Then $\|P_{j,D}-P_j\|\to0$ for every fixed $j$.
The two resolvents have the spectral expansions
\[
  I_D(A_h/D+1)^{-1}I_D^*
     =\sum_{j\geq0}\frac{P_{j,D}}{2j+2},
  \qquad
  (\widehat A+1)^{-1}
     =\sum_{j\geq0}\frac{P_j}{2j+2}.
\]
Each family of projections is mutually orthogonal, so for
every $J$,
\[
 \begin{split}
 &\|I_D(A_h/D+1)^{-1}I_D^*-(\widehat A+1)^{-1}\|\\
 &\qquad\leq\sum_{j=0}^J
       \frac{\|P_{j,D}-P_j\|}{2j+2}+\frac{2}{2J+4}.
 \end{split}
\]
The finite sum tends to zero and the tail bound is
independent of $D$. Letting $J\to\infty$ proves
(\ref{eq:scaling_conv}).
\end{proof}

\begin{remark}[The two length scales]
For a fixed mode $j$, (\ref{eq:mean_pos}) gives
$2D\langle n\rangle_j=(2j+1)h+D\to2j+1$.
This agrees with the Laguerre expectation
$\int_0^\infty y|w_j(y)|^2\,dy=2j+1$, obtained from the
three-term recurrence of the Laguerre polynomials.
Under (\ref{eq:key_relation}) the physical mean position
$a\langle n\rangle_j$ instead tends to zero. Thus fixed
apex modes probe a shrinking physical neighbourhood of the
boundary.
\end{remark}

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
Its domain is
$\mathcal I_a\operatorname{Dom}(A_{h(a)})\oplus\ker P_a$.
The projections $P_a$ are cell-averaging projections and
converge strongly to the identity, as follows first for
continuous compactly supported functions and then by
density.

\begin{corollary}[Exact energy--mean-position relation]
\label{cor:rindler}
Let $Y=an$ denote the lattice site position,
$D=\sqrt{h^2-1}$ and $E_j=(2j+1)D$. Then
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
$D^2/a=\mu(1+O(a))$ and
$\langle Y\rangle_j=O(E_j+a)$ uniformly in $j$ for
sufficiently small $a$.
\end{proof}

Here the expectation is for the right-endpoint site
coordinate $an$. The expectation of multiplication by $Y$
in the corresponding piecewise constant embedded vector
equals $\langle Y\rangle_j-a/2$. In particular,
(\ref{eq:rindler}) is an identity for lattice eigenstates,
not an identification of the limiting multiplication
operator by taking expectations in fixed normalizable
continuum eigenvectors.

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
Let $f\in C_c^\infty(0,\infty)$, extended by zero near
and to the left of zero, set
$v_{a,n}=(-1)^{n-1}\sqrt a\,f(an)$ and
$f_a=\mathcal I_av_a$. Then $f_a\to f$ in $L^2$.
Writing $Y_n=an$, the staggered finite-difference
expression on the $n$-th cell is
\begin{align*}
 T_af_a={}&(h-1)(2n-1)f(Y_n)\\
 &-n[f(Y_n+a)-f(Y_n)]\\
 &+(n-1)[f(Y_n)-f(Y_n-a)].
\end{align*}
Uniformly on compact intervals, since
$h-1=D^2/(h+1)=\mu a/2+O(a^2)$,
\[
 (h-1)(2n-1)=\mu Y_n+O(a),
\]
and Taylor expansion gives for the difference terms
\[
 -a(f'(Y_n)+Y_nf''(Y_n))+O(a^2).
\]
All these functions are supported in a common compact
interval for sufficiently small $a$. Thus
$T_af_a\to M_{\mu Y}f$ in $L^2$.
Since $C_c^\infty(0,\infty)$ is an operator core for
$M_{\mu Y}$, the graph approximation proves
(\ref{eq:phys_window}). Explicitly, for $z\notin\R$ and
$g=(M_{\mu Y}-z)f$,
\[
 \|(T_a-z)^{-1}g-f_a\|
 \leq |\Im z|^{-1}\|g-(T_a-z)f_a\|\longrightarrow0.
\]
Such $g$ form a dense set, and the uniform resolvent bound
extends convergence to the whole space.

Bounded continuous functional calculus for strong
resolvent convergence~\cite{ReedSimon1} gives
$C_a\to C_\infty$ strongly. Quasifree polynomial
expectations are finite linear combinations of determinants
of covariance matrix elements, which proves convergence
on CAR polynomials. Norm density and the uniform norm-one
bound on states give weak$^*$ convergence.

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
Indeed,
\[
 C_a=\mathcal I_a(1+e^{\beta A_{h(a)}})^{-1}\mathcal I_a^*
      +\tfrac12(\mathbf1-P_a).
\]
It is a common-space extension, not an additional physical
lattice sector. Since $P_a\to\mathbf1$ strongly, it does
not affect the limiting smeared lattice correlations.

The limiting modular group is the standard modular group
of the quasifree state (\ref{eq:limit_covariance}).
The limiting one-particle Gibbs operator
$e^{-\beta M_{\mu Y}}$ is not trace class on
$L^2(\R_+,dY)$: its restriction to an interval of positive
finite length is bounded below by a positive constant on
an infinite-dimensional subspace. The limiting state is
therefore described here by its CAR covariance, not by a
trace-class Gibbs density in the ordinary vacuum Fock
representation. No relativistic spacetime net or vacuum
wedge algebra is identified by this construction.
\end{remark}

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
For the representatives determined by the cell embedding
(\ref{eq:scaling_id}) and the Laguerre spectral expansion,
the corresponding heat kernels also converge locally
uniformly on $[0,\infty)^2$ at fixed $s>0$.
\end{proposition}

\begin{proof}
Write $P_{j,D}$ and $P_j$ for the rank-one eigenprojections
of the embedded lattice modes and the Laguerre modes.
By Theorem~\ref{thm:scaling},
$\|P_{j,D}-P_j\|_1\to0$ for fixed $j$, since for unit
vectors $v,w$,
\[
 \bigl\||v\rangle\langle v|-|w\rangle\langle w|\bigr\|_1
 \leq2\|v-w\|.
\]
For bounded $f$, let $F_D=I_Df(A_h/D)I_D^*$.
Then $F_D I_D\psi_{j,D}=f(2j+1)I_D\psi_{j,D}$ and
$\|F_D\|\leq\|f\|_\infty$. Hence convergence follows first
on each $w_j$ by approximating it with $I_D\psi_{j,D}$,
then on finite linear combinations, and finally by density.
For the heat operators use
\[
 \|I_De^{-sA_h/D}I_D^*-e^{-s\widehat A}\|_1
 \leq\sum_{j\geq0}e^{-s(2j+1)}
 \|P_{j,D}-P_j\|_1
\]
and dominated convergence, since each projection
difference has trace norm at most two.

For local uniform convergence, put
$u_{j,D}=I_D\psi_{j,D}$. The coefficient formula of
Corollary~\ref{cor:pt13} gives, for $0\leq y\leq R$ and
$m=\lfloor y/(2D)\rfloor$,
\[
 |u_{j,D}(y)|
 \leq\sum_{k=0}^j\frac{(C_Rj)^k}{(k!)^2}
 \leq e^{2\sqrt{C_Rj}}
\]
with $C_R$ independent of sufficiently small $D$. Indeed
$\sqrt{(1-r^2)/(2D)}=\sqrt r\leq1$,
$r^{m+j}\leq1$, and
$m|1-r^{-2}|\leq C_R$.
The last inequality follows by bounding the sum of squares
of $(\sqrt{C_Rj})^k/k!$ by the square of their sum.
For each fixed $j$, the coefficient limit in the proof of
Theorem~\ref{thm:scaling} is uniform on $[0,R]$:
$2Dm$ differs from $y$ by at most $2D$, and the finitely
many falling factorials multiplied by $D^k$ converge
uniformly to $(y/2)^k$. Thus $u_{j,D}\to w_j$ uniformly
there, and the same bound holds for $w_j$.
The kernels
\[
 \sum_{j\geq0}e^{-s(2j+1)}
 u_{j,D}(y)\overline{u_{j,D}(y')}
 \quad\text{and}\quad
 \sum_{j\geq0}e^{-s(2j+1)}w_j(y)\overline{w_j(y')}
\]
are consequently dominated on $[0,R]^2$ by a common
summable sequence of bounds
$e^{-s(2j+1)+4\sqrt{C_Rj}}$. Termwise uniform convergence
proves the last assertion.
\end{proof}

\begin{remark}[What the kernel convergence does not give]
\label{rem:kernel_scope}
Strong operator convergence alone does not imply pointwise
convergence of integral kernels. In particular, the
cellwise representative of the embedded identity
$I_DI_D^*$ has diagonal $1/(2D)$, so uniform pointwise
control cannot hold for all bounded spectral multipliers.
The heat-kernel assertion of
Proposition~\ref{prop:kernels} uses the additional
exponential spectral decay at positive heat time and the
explicit eigenfunction bound. It gives no general
pointwise assertion for unitary spectral multipliers.
\end{remark}

\section{Boundary Hamiltonian data and the physical corner criterion}
\label{sec:ctm_def}

Finite Boltzmann corner matrices can be defined without
integrability, but their infinite-volume limits and any
exponential spectral-parameter dependence require separate
analysis. We abstract the minimal Hamiltonian data needed
for the modular construction of Section~\ref{sec:main}: a
positive boundary Hamiltonian and a scalar normalization.
Whether such data describe a particular Boltzmann corner is
a model-dependent assertion, for which
Theorem~\ref{thm:agreement} provides a state-level covariance
criterion in the gauge-invariant quasifree case.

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
 =\frac{\tau(u)\tau(v)}{\tau(u+v)}A_H(u+v),
 \qquad u,v\geq0.
\end{equation}
If $Z_\beta=\tr e^{-\beta H_\partial}<\infty$ for some
$\beta>0$, the associated Gibbs density is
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
Then for every $\beta>0$,
\begin{equation}\label{eq:fermionic_partition}
 Z_\beta
 =\prod_{j=0}^\infty
 \left(1+e^{-\beta(2j+1)\Delta_h}\right)<\infty.
\end{equation}
\end{theorem}

\begin{proof}
The norm and semigroup assertions follow from spectral
calculus and the condition
$\inf\operatorname{spec}H_\partial=0$.
If the Gibbs operator is trace class, its injectivity also
implies separability of the Hilbert space, since a
positive compact operator with trivial kernel has a
countable orthonormal eigenbasis. The density and modular
formulas therefore follow from Theorem~\ref{thm:main}.

For the last assertion, diagonalise $A_h$ and use the
occupation numbers $n_j\in\{0,1\}$. The Fock vacuum has
energy zero, and all one-particle energies are positive.
Monotone convergence of the finite-mode partition functions
gives the product, which converges since
\[
 \log Z_\beta\leq
 \sum_{j\geq0}e^{-\beta(2j+1)\Delta_h}
 =\frac{e^{-\beta\Delta_h}}{1-e^{-\beta 2\Delta_h}}.
\]
\end{proof}

\begin{theorem}[Physical boundary criterion and XX Hamiltonian limit]
\label{thm:agreement}
\begin{enumerate}
\item Let $X_N\ne0$ be the two-quadrant amplitude of a
finite reflection-symmetric Boltzmann network for which
reflection and contraction give the boundary density
\[
 \rho_N^{\rm phys}
 =\frac{X_NX_N^*}{\tr(X_NX_N^*)}.
\]
Suppose that, in a specified fermionic identification, this
state is faithful and gauge-invariant quasifree, with
covariance $C_N^{\rm phys}$. Let $B_N$ be a self-adjoint
operator on the corresponding finite-dimensional
one-particle space and $\beta>0$. Then
\begin{equation}\label{eq:physical_corner_test}
 \rho_N^{\rm phys}
 =\frac{e^{-\beta d\Gamma(B_N)}}
        {\tr e^{-\beta d\Gamma(B_N)}}
 \quad\Longleftrightarrow\quad
 C_N^{\rm phys}=(1+e^{\beta B_N})^{-1}.
\end{equation}

\item For the Hamiltonian (\ref{eq:pt_ham}) at $\lambda=1$,
use the Jordan--Wigner convention
$\sigma_n^z=2c_n^*c_n-1$ with string
$\prod_{k<n}(-\sigma_k^z)$. On the $N$-site one-particle
space set
\[
 \begin{split}
 b_n={}&h(|n\rangle\langle n|+|n+1\rangle\langle n+1|)\\
      &+|n\rangle\langle n+1|+|n+1\rangle\langle n|,\\
 B_N={}&\sum_{n=1}^{N-1}n b_n.
 \end{split}
\]
Then
\begin{equation}\label{eq:xx_boundary_correction}
 \frac12\left(H_N+2h\sum_{n=1}^{N-1}n\,\mathbf1\right)
 =d\Gamma(B_N).
\end{equation}
In particular, $(B_N)_{NN}=h(N-1)$, whereas
$(B_N)_{nn}=h(2n-1)$ for $1\leq n<N$.

\item Let $S_N|n\rangle=(-1)^{n-1}|n\rangle$ and
$R_n(s)=\Gamma(e^{-sS_N b_n S_N})$, $s\geq0$. Define
\[
 T_N(s)=\prod_{k=1}^{N-1}\prod_{n=k}^{N-1}R_n(s),
\]
with each product taken in increasing index order.
These are transfer layers with nonnegative local
occupation-basis weights, and for $u\geq0$
\begin{equation}\label{eq:xx_trotter}
 \lim_{M\to\infty}T_N(u/M)^M
 =e^{-u\,d\Gamma(S_NB_NS_N)}
\end{equation}
in norm at fixed $N$. The unstaggered $B_N$, embedded by zero
outside the first $N$ sites, converge to $A_h$ in strong
resolvent sense as $N\to\infty$. For $h>1$ they are
nonnegative, and their fixed-index one-particle eigenvalues
converge to the corresponding values in
(\ref{eq:pt13}).
\end{enumerate}
\end{theorem}

\begin{proof}
For (i), reflection and contraction along the common boundary
give
$(X_NX_N^*)_{aa'}=\sum_b(X_N)_{ab}\overline{(X_N)_{a'b}}$.
A faithful gauge-invariant quasifree state is determined by
its covariance. Diagonalising that covariance gives
occupation probabilities $c_j\in(0,1)$ and one-particle
entanglement energies $\log((1-c_j)/c_j)$.
Conversely, diagonalising $B_N$ shows that the Gibbs
density on the left of (\ref{eq:physical_corner_test})
is gauge-invariant quasifree with covariance
$(1+e^{\beta B_N})^{-1}$. Equality of the covariances is
therefore necessary and sufficient for equality of the
states, and hence of their finite-dimensional density
matrices.

For (ii), the Jordan--Wigner image of
$\sigma_n^x\sigma_{n+1}^x+\sigma_n^y\sigma_{n+1}^y$
is $2(c_n^*c_{n+1}+c_{n+1}^*c_n)$.
The field term is
$2h(c_n^*c_n+c_{n+1}^*c_{n+1}-\mathbf1)$.
Substitution proves (\ref{eq:xx_boundary_correction}).
The diagonal entry at the right endpoint receives a
contribution only from bond $N-1$, whereas an interior
site receives contributions from the two adjacent bonds.

For (iii), the nontrivial two-site one-particle block is
\[
 e^{-sh}
 \begin{pmatrix}\cosh s&\sinh s\\
                 \sinh s&\cosh s\end{pmatrix}.
\]
Its exterior powers have nonnegative matrix entries, the
zero-particle block being one and the two-particle block
being $e^{-2sh}$. Since the sites are adjacent, the
occupation-basis action on the remaining sites introduces
no additional hopping sign. Bond $n$ occurs $n$ times in
the triangular layer, so at fixed $N$
\[
 T_N(s)=\mathbf1-s\,d\Gamma(S_NB_NS_N)+O_N(s^2).
\]
The finite-dimensional product formula proves
(\ref{eq:xx_trotter}). On every finitely supported vector
the zero-extended $B_N$ agrees eventually with $A_h$.
Since these vectors form an operator core for $A_h$,
the strong resolvent assertion follows by the same
core-resolvent argument as in
Theorem~\ref{thm:constructive}.

We prove the fixed-index eigenvalue assertion separately,
since strong resolvent convergence alone would not imply
it. For $h>1$, $N\geq2$ and $v$ supported on the first
$N$ sites, the two-site lower bound $b_n\geq
(h-1)(|n\rangle\langle n|+|n+1\rangle\langle n+1|)$
gives
\[
 \begin{split}
 \langle v,B_Nv\rangle
 &\geq(h-1)\left(\sum_{n=1}^{N-1}(2n-1)|v_n|^2
                  +(N-1)|v_N|^2\right)\\
 &\geq\frac{h-1}{2}\sum_{n=1}^N n|v_n|^2.
 \end{split}
\]
In particular, the finite matrices are nonnegative.
Let $\lambda_{j,N}$ be their eigenvalues in nondecreasing
order, starting at $j=0$, before zero extension.
The min--max principle, applied to finite-support
approximations of the first $j+1$ eigenvectors of $A_h$,
gives $\limsup_N\lambda_{j,N}\leq(2j+1)D$.
Such approximations exist by the operator-core property,
and on any fixed finite-support subspace the matrix
elements eventually coincide.

For the reverse bound, pass to a subsequence realizing
the lower limit for $\lambda_{j,N}$. The first $j+1$
orthonormal eigenvectors, extended by zero, have uniformly
bounded weighted norms by the preceding inequality.
Their squared tails beyond site $L$ are therefore bounded
by a constant times $L^{-1}$. By finite-dimensional
compactness and a further subsequence they converge
strongly to $j+1$ orthonormal vectors, and their
eigenvalues converge as well. Testing the eigenvalue
equations against finite-support vectors shows that the
limits are eigenvectors of $A_h$, using essential
self-adjointness on that core. Thus $A_h$ has at least
$j+1$ eigenvalues counted with multiplicity below or
equal to $\liminf_N\lambda_{j,N}$. The lower bound and
hence convergence follow.
\end{proof}

\begin{remark}
The product limit specifies a nonnegative-weight
Hamiltonian-limit network. For example, at fixed $N$ take
$X_{N,M}=T_N(\beta/(2M))^M$ and reflect the network to
form $X_{N,M}X_{N,M}^*$. Equation~(\ref{eq:xx_trotter})
gives the normalized Gibbs density of
$d\Gamma(S_NB_NS_N)$ in the limit $M\to\infty$.
Conjugation by $\Gamma(S_N)$ removes the staggering.
This is a state-level realization of the prescribed
finite boundary Hamiltonian. The product limit and the
subsequent limit $N\to\infty$ are distinct operations.

Equality with a separately specified Baxter corner at
finite spectral parameter, or with a physical planar
Ising corner, is not asserted. For an independently
specified network satisfying the hypotheses of part~(i),
the required state-level test is
(\ref{eq:physical_corner_test}). Agreement of a normalized
four-corner state alone does not determine its individual
corner factors or their spectral-parameter dependence.
\end{remark}

\section{Conclusion}

We have separated the positive boundary Hamiltonian
$H_\partial$ of an inhomogeneous free-fermion corner from the
signed Liouvillean $K_\beta$ implementing the modular group in
the standard representation of the boundary Gibbs state.
The normalized boundary semigroup supplies one unitary
factor of that implementation through its strong
imaginary-axis boundary values. A separate
reflection-positive circle kernel constructed from the
signed modular spectrum realizes the standard modular
dynamics.

For the one-particle Jacobi operator
$A_h=2hK_0+K_++K_-$, $h>1$, an explicit
$\mathfrak{su}(1,1)$ conjugacy yields the equidistant
spectrum $(2j+1)\sqrt{h^2-1}$, the Meixner eigenfunctions
and the exact energy--mean-position identity
(Corollary~\ref{cor:rindler}). The fermionic Gibbs density
is trace class at fixed $h>1$, and its doubled CAR
representation, localization projection and reciprocal
one-particle modular operator are constructed explicitly
(Theorem~\ref{thm:car_corner}).

Two scaling limits are distinguished. In the apex coordinate
$y=2\sqrt{h^2-1}\,n$ the rescaled one-particle operator
converges in generalized norm-resolvent sense to the radial
harmonic oscillator with Laguerre eigenfunctions
(Theorem~\ref{thm:scaling}). In the physical coordinate
$Y=an$, under $h^2-1=\mu a(1+O(a))$, the unrescaled
operator converges in strong resolvent sense to
multiplication by $\mu Y$, and the corresponding quasifree
covariances and standard modular groups converge in a
common doubled Fock representation
(Theorem~\ref{thm:constructive}).

We have not identified a planar Ising Boltzmann corner or
the vacuum modular data of a relativistic Rindler wedge.
Instead we provide a covariance criterion for identifying
a faithful gauge-invariant quasifree four-corner boundary
state with a specified fermionic Gibbs state, and construct
a nonnegative-weight XX Hamiltonian-limit network
(Theorem~\ref{thm:agreement}). The criterion concerns the
boundary state, not an equality of separately specified
corner transfer families.

\subsection{Relation to the lattice Bisognano--Wichmann programme}
\label{sec:lbw}

A parallel programme in condensed-matter physics asks how
accurately spatially weighted lattice Hamiltonians describe
entanglement Hamiltonians of independently specified quantum
states. Giudici, Mendes-Santos, Calabrese and
Dalmonte~\cite{GiudiciEtAl18} investigate lattice
Bisognano--Wichmann ans\"atze in one- and two-dimensional
models. Zhang, Calabrese, Dalmonte and
Rajabpour~\cite{ZhangEtAl20} compare reduced density
matrices and lattice modular Hamiltonians in critical spin
chains, illustrating the importance of the topology in
which such approximations are assessed. Numerical tests
in two dimensions are also discussed by Yang, Ding and
Yan~\cite{YangEtAl25}. Free-fermion examples in
nonrelativistic and inhomogeneous settings are studied by
Eisler~\cite{Eisler24} and Bonsignori and
Eisler~\cite{BonsignoriEisler24}.

The present construction addresses a different part of the
lattice Bisognano--Wichmann problem. It determines the modular
data of a specified inhomogeneous fermionic Gibbs state and
establishes their convergence under explicit scaling
embeddings. It does not derive the entanglement Hamiltonian
of an independently specified homogeneous vacuum.
In the finite gauge-invariant quasifree setting the
physical identification problem is expressed by the
covariance criterion (\ref{eq:physical_corner_test}).

\subsection{Remaining questions}

The present results apply to specified quadratic fermionic
boundary Hamiltonians and to the XX Hamiltonian-limit
network constructed here. Identifying the resulting Gibbs
state with the boundary state of a particular independently
specified planar Boltzmann model requires a separate
calculation. For interacting boundary states, a quasifree
covariance criterion is generally unavailable.

\begin{enumerate}
  \item \textbf{Interacting quantum field theories.}
  The abstract standard Gibbs construction does not require
  a quadratic Hamiltonian, but the explicit one-particle
  localization and diagonalisation used here do.
  It would be useful to determine which parts of the
  boundary-state and scaling analysis admit analogues for
  interacting integrable theories. Angular quantization
  at the free-fermion point of the sine-Gordon model
  \cite{KhoroshkinLeClairPakuliak00} provides a related
  setting, without supplying such a general extension.

  \item \textbf{Higher dimensions.}
  The quadrant transfer matrix used here is a planar
  construction, whereas modular theory applies in any
  spatial dimension. An extension would require a
  specified higher-dimensional boundary geometry, a
  positive boundary state and control of its
  thermodynamic and scaling limits. The one-dimensional
  Jacobi reduction is not automatically available in
  that setting.

  \item \textbf{Non-integrable models.}
  Definition~\ref{def:ctm} and the general semigroup
  assertion of Theorem~\ref{thm:ctm_exists} do not use
  integrability. At a single finite volume any faithful
  density matrix has a self-adjoint logarithm, up to a
  scalar shift. The substantive question is whether
  physically specified corner families admit a common
  positive generator with the required parameter
  dependence, locality properties and controlled
  infinite-volume limit. Gauge-invariant quasifreeness
  is not necessary for such a representation; it is a
  specialized hypothesis that makes the state comparison
  in (\ref{eq:physical_corner_test}) possible. For
  independently specified corners, both the generator
  and its spectral structure must be established from
  the model.

  \item \textbf{Pointwise kernels.}
  Proposition~\ref{prop:kernels} proves strong convergence
  for bounded continuous spectral multipliers and
  trace-norm as well as local uniform kernel convergence
  for the apex heat semigroups at positive time.
  Further questions concern estimates uniform as the heat
  time tends to zero and distributional boundary values
  for oscillatory multipliers. Relating any such kernels
  to physical field correlations would also require an
  independent identification of the observables and
  states.
\end{enumerate}

\section*{Acknowledgments}

We thank the participants of the discussion for their insights.

\begin{thebibliography}{99}

\bibitem{Baxter82}
R.J.\ Baxter, \emph{Exactly Solved Models in Statistical Mechanics},
Academic Press (1982).  [Ch.\ 13: Corner Transfer Matrices.]

\bibitem{Thacker86}
H.B.\ Thacker, \emph{Corner transfer matrices and Lorentz invariance on a
lattice}, Physica~18D (1986) 348.

\bibitem{Thacker94}
H.B.\ Thacker, \emph{Spin Chains and Chiral Lattice Fermions},
hep-lat/9412019 (1994).

\bibitem{GomezHernandez07}
C.\ G\'omez and R.\ Hern\'andez, \emph{Quantum deformed magnon kinematics},
hep-th/0701200v2 (2007).

\bibitem{GomezRuizAltabaSierra96}
C.\ G\'omez, M.\ Ruiz-Altaba, and G.\ Sierra,
\emph{Quantum Groups in Two-Dimensional Physics},
Cambridge Monographs on Mathematical Physics,
Cambridge University Press (1996).  [Ch.\ 5.5: Corner Transfer Matrix.]

\bibitem{CasiniHuertaMyers11}
H.\ Casini, M.\ Huerta, and R.C.\ Myers,
\emph{Towards a derivation of holographic entanglement entropy},
JHEP 05 (2011) 036, arXiv:1102.0440.

\bibitem{CHM09}
H.\ Casini and M.\ Huerta,
\emph{Entanglement entropy in free quantum field theory},
J.\ Phys.\ A: Math.\ Theor.\ 42 (2009) 504007, arXiv:0905.2562.

\bibitem{KhoroshkinLeClairPakuliak00}
S.\ Khoroshkin, A.\ LeClair, S.\ Pakuliak, \emph{Angular Quantization of the
Sine-Gordon Model at the Free Fermion Point}, hep-th/9904082v3 (2000).

\bibitem{PeschelTruong90}
T.T.\ Truong and I.\ Peschel, \emph{The Corner Transfer Matrix of Some Free-Fermion
Systems and Meixner's Polynomials}, Int.\ J.\ Mod.\ Phys.\ B~4 (1990) 895.

\bibitem{Palmer07}
J.\ Palmer, \emph{Planar Ising Correlations}, Progress in Mathematical Physics~49,
Birkh\"auser (2007).

\bibitem{BisognanoWichmann75}
J.J.\ Bisognano and E.H.\ Wichmann, \emph{On the duality condition for a Hermitian
scalar field}, J.\ Math.\ Phys.\ 16 (1975) 985.

\bibitem{Takesaki70}
M.\ Takesaki, \emph{Tomita's Theory of Modular Hilbert Algebras and its
Applications}, Springer LNM~128 (1970).

\bibitem{Sorce24}
J.\ Sorce, \emph{A short proof of Tomita's theorem},
arXiv:2309.16762v3 (2024), MIT Preprint MIT-CTP/5621.

\bibitem{ArakiWoods63}
H.\ Araki and J.\ Woods, \emph{Representations of the canonical commutation
relations describing a nonrelativistic infinite free Bose gas},
J.\ Math.\ Phys.\ 4 (1963) 637.

\bibitem{Yang52}
C.N.\ Yang, \emph{The spontaneous magnetization of a two-dimensional Ising
model}, Phys.\ Rev.\ 85 (1952) 808--816.

\bibitem{JimboMiwa95}
M.\ Jimbo and T.\ Miwa, \emph{Algebraic Analysis of Solvable Lattice Models},
CBMS Regional Conf.\ Series~85 (1995).

\bibitem{DFJMN93}
B.\ Davies, O.\ Foda, M.\ Jimbo, T.\ Miwa, and A.\ Nakayashiki,
\emph{Diagonalization of the XXZ Hamiltonian by Vertex Operators},
Commun.\ Math.\ Phys.\ 151 (1993) 89--153.

\bibitem{NeebOlafsson14}
K.-H.\ Neeb and G.\ \'Olafsson,
\emph{Reflection positivity for the circle group},
arXiv:1411.2439v1 (2014).

\bibitem{Lledo09}
F.\ Lled\'o,
\emph{Modular theory by example},
in: \emph{Aspects of Operator Algebras and Applications},
Contemp.\ Math.\ 534, Amer.\ Math.\ Soc., Providence, RI, 2011, pp.~73--96;
arXiv:0901.1004.

\bibitem{Longo78}
R.\ Longo,
\emph{A simple proof of the existence of modular automorphisms in
approximately finite dimensional von Neumann algebras},
Pacific J.\ Math.\ 75 (1978) 199--205.

\bibitem{Connes73}
A.\ Connes, \emph{Une classification des facteurs de type III},
Ann.\ Sci.\ \'Ecole Norm.\ Sup.\ 6 (1973) 133--252.

\bibitem{Witten18}
E.\ Witten,
\emph{Notes on some entanglement properties of quantum field theory},
arXiv:1803.04993v6 (2018).

\bibitem{OS73}
K.\ Osterwalder and R.\ Schrader,
\emph{Axioms for Euclidean Green's functions. {I}},
Comm.\ Math.\ Phys.\ 31 (1973) 83--112.

\bibitem{Halmos69}
P.R.\ Halmos,
\emph{Two subspaces},
Trans.\ Amer.\ Math.\ Soc.\ 144 (1969) 381--389.

\bibitem{ReedSimon1}
M.\ Reed and B.\ Simon,
\emph{Methods of Modern Mathematical Physics {I}: Functional Analysis},
Academic Press, New York, 1980.

\bibitem{GiudiciEtAl18}
G.\ Giudici, T.\ Mendes-Santos, P.\ Calabrese, and M.\ Dalmonte,
\emph{Entanglement Hamiltonians of lattice models via the Bisognano-Wichmann
theorem}, Phys.\ Rev.\ B 98 (2018) 134403, arXiv:1807.01322.

\bibitem{ZhangEtAl20}
J.\ Zhang, P.\ Calabrese, M.\ Dalmonte, and M.A.\ Rajabpour,
\emph{Lattice Bisognano-Wichmann modular Hamiltonian in critical quantum spin
chains}, SciPost Phys.\ Core 3 (2020) 007, arXiv:2003.00315.

\bibitem{YangEtAl25}
S.\ Yang, Y.-M.\ Ding, and Z.\ Yan,
\emph{Exploring the limit of the Lattice-Bisognano-Wichmann form describing the
entanglement Hamiltonian: a quantum Monte Carlo study}, arXiv:2511.00950 (2025).

\bibitem{Eisler24}
V.\ Eisler,
\emph{On the Bisognano-Wichmann entanglement Hamiltonian of nonrelativistic
fermions}, arXiv:2410.16433 (2024).

\bibitem{BonsignoriEisler24}
R.\ Bonsignori and V.\ Eisler,
\emph{Entanglement Hamiltonian for inhomogeneous free fermions},
arXiv:2403.14766 (2024).

\end{thebibliography}

\end{document}
```
