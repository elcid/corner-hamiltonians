# OpenRouter batch draft pass (Theorem A + Theorem B')

model: openai/gpt-6.3-astra-20261211
batch: batch-1797258408-64tAx7Soc88sab2h3Hhx

## Draft

```latex
\section{Identification with the planar Ising corner and the massive Majorana wedge}
\label{sec:ising_majorana_wedge}

The distinction in Theorems~\ref{thm:main} and~\ref{thm:car_corner}
between a positive boundary semigroup and a signed modular generator
is essential for making a geometric identification.  Neither an Ising
corner identification nor a Bisognano--Wichmann identification is a
consequence of abstract modular equivalence.  In this section we go
beyond the ``neither assumed nor concluded'' qualification of the
abstract, for a specified diagonal cut of the isotropic planar Ising
model and its massive Majorana scaling limit.  We specify the boundary
coordinates, the polarization, and the embeddings into the continuum
one-particle space.  In particular, the geometric identification below
does not follow merely from equality of corner energy spectra.

\paragraph{Covariance and modular conventions.}
All complex Hilbert space inner products are linear in the second
variable.  We use linear self-dual CAR generators, with
\[
 B(f)^*=B(cf),\qquad
 \{B(f)^*,B(g)\}=\langle f,g\rangle 1,\qquad
 \omega(B(f)^*B(g))=\langle f,Sg\rangle ,
\]
where $c$ is a conjugation and $cSc=1-S$.  In a polarized vacuum
representation on the antisymmetric Fock space over $P\cH$ our
convention is
\begin{equation}
 B(f)=a^*(Pf)+a(Pcf),\qquad S=P,\qquad cPc=1-P.
 \label{eq:ising_selfdual_convention}
\end{equation}
We write $\Gamma_{\mathrm a}$ for fermionic multiplicative second
quantisation when it is useful to emphasize the underlying Fock
representation.  If $G$ is a signed self-adjoint one-particle
operator with $cGc=-G$, the convention used in this section is
\begin{equation}
 S=(1+e^{-G})^{-1},\qquad
 2S-1=\tanh(G/2),\qquad
 \delta^{it}=e^{-itG}.
 \label{eq:ising_signed_convention}
\end{equation}
The last formula is in the one-particle standard representation
specified below.  In particular, on the negative spectral subspace of
$G$, the annihilation modes have occupation covariance
$(1+e^{|G|})^{-1}$.  This is the convention for $C_\beta$ in
Theorem~\ref{thm:car_corner}.  Replacing $S$ by $1-S$ without
simultaneously reversing the signed generator in the modular formula
would give the wrong modular flow.

\paragraph{Verification hypotheses and scope of the identification.}
For clarity we single out four model-dependent steps, which must be
verified and cannot be inferred from
Theorems~\ref{thm:main}, \ref{thm:car_corner},
\ref{thm:scaling}, or~\ref{thm:constructive}:
\begin{enumerate}
\item[(I)] the coefficient match between the physical diagonal-row
polarization and the signed corner difference operator;
\item[(II)] the exact compressed-polarization identity for that
difference operator, including its complementary-half-line matrix
elements;
\item[(III)] joint strong-resolvent scaling of the full-row Dirac
operator and the signed corner operator in the same spatial
coordinates;
\item[(IV)] convergence of the modular conjugations in the physical
vacuum representations, including their phases.
\end{enumerate}
These are verification hypotheses for applying the identification to
any proposed corner realization.  We give their verification below
for the explicitly specified diagonal-row realization.  There is a
further, separate \emph{coefficient-matching hypothesis} if one wishes
to identify a previously constructed family $A_h$ with this
particular physical corner: a boundary Bogoliubov identification must
carry its dimensionless positive generator $\beta A_h$ to
$4K(k')|W_k|$ and its physical covariance to the compression specified
below, with the same choice of cut and spatial embedding.  We do not
assume that an arbitrary realization of
Theorem~\ref{thm:main} has this property.  In particular,
\eqref{eq:key_relation} alone is not such a coefficient match.

\subsection{The face-centred planar Ising corner}
\label{subsec:physical_ising_corner}

Put
\[
 0<\kappa<\kappa_c,\qquad
 \sh(2\kappa_c)=1,\qquad
 k=\sh^2(2\kappa),\qquad k'=(1-k^2)^{1/2},
\]
and use the modulus, not the parameter, convention for the elliptic
integral:
\begin{equation}
 K(r)=\int_0^{\pi/2}
       \frac{d\theta}{\sqrt{1-r^2\sin^2\theta}},
 \qquad
 \epsilon(k)=\frac{\pi K(k')}{K(k)}.
 \label{eq:ising_elliptic_convention}
\end{equation}
The spins of a diagonal row are indexed by $j\in\Z$, with the cut
between $0$ and $1$.  Thus the centre of the cut is the centre of a
face, and the right boundary sites have coordinates $j-\tfrac12$,
$j\geq1$.  The two half-plane partition functions, with their common
diagonal-row spins left open, give the bra and ket of the row state.
Tracing over the left half-row gives the four-corner boundary state.
Equivalently, this prescription is obtained by gluing the four
quadrants about the face centre, leaving the two banks of the right
cut open.  We use free outer boundary conditions and take the
thermodynamic limit on local boundary observables.  No trace-class
assertion about an individual infinite quadrant is implicit in this
definition.

Write
\[
 \cH_{\mathrm{lat}}=\ell^2(\Z;\C^2),\qquad
 \cH_{\mathrm{lat},R}=\ell^2(\{1,2,\ldots\};\C^2),
\]
let $\iota_R$ denote extension by zero, and let $c$ be componentwise
conjugation.  On the scalar row space put
\[
 (Tf)_j=f_{j-1},\qquad (Qf)_j=(j-\tfrac12)f_j,\qquad
 w_k=1-kT .
\]
The full-row operators of interest are
\begin{equation}
 H_k=\begin{pmatrix}0&-iw_k\\ iw_k^*&0\end{pmatrix},
 \qquad
 P_k=1_{(0,\infty)}(H_k),\qquad
 L_k=\tfrac12(QH_k+H_kQ).
 \label{eq:ising_full_row_operators}
\end{equation}
Here and below $Q$ acts identically on the two components.
Initially the anticommutator is taken on finitely supported vectors.
Its closure reduces the two half-rows, and its right restriction is
\begin{equation}
 L_{R,k}=\begin{pmatrix}0&-iW_k\\ iW_k^*&0\end{pmatrix},
 \qquad
 (W_kf)_j=(j-\tfrac12)f_j-k(j-1)f_{j-1},\quad j\geq1 .
 \label{eq:ising_signed_corner}
\end{equation}
The coefficient of $f_0$ is zero.  In particular there is no free
boundary parameter at the apex.  We shall prove that the physical
signed covariance is
\[
 D_{R,k}=2\iota_R^*P_k\iota_R-1 .
\]

\begin{theorem}[Planar Ising corner]
\label{thm:physical_ising_corner}
For the isotropic zero-field square-lattice Ising model and the
face-centred diagonal cut just specified, the thermodynamic
four-corner state, after the Jordan--Wigner transformation from the
apex, is the even quasifree state with covariance
\begin{equation}
 S_{R,k}=\iota_R^*P_k\iota_R
        =(1+e^{-4K(k')L_{R,k}})^{-1}.
 \label{eq:ising_compressed_covariance}
\end{equation}
In particular its physical covariance test is
\begin{equation}
 \boxed{\quad D_{R,k}=\tanh\bigl(2K(k')L_{R,k}\bigr).\quad}
 \label{eq:ising_physical_covariance_test}
\end{equation}
The operator $W_k$ is closed on
$\operatorname{Dom}Q|_{\ell^2(\{1,2,\ldots\})}$, is invertible
with compact inverse, and has a real orthogonal polar factor
$U_k=W_k|W_k|^{-1}$.  The real Bogoliubov transformation
$\operatorname{diag}(U_k,1)$, followed by pairing the two real
components into complex fermions, gives a gauge-invariant Gibbs
state with
\begin{equation}
 \beta A_{\mathrm{Ising}}=4K(k')|W_k|,
 \qquad
 \operatorname{spec}(\beta A_{\mathrm{Ising}})
     =\{(2n+1)\epsilon(k):n=0,1,\ldots\},
 \label{eq:ising_positive_generator}
\end{equation}
each eigenvalue being simple.  Thus, in this boundary
polarization, the density operator is
\begin{equation}
 \rho_{R,k}=
 \frac{\Gamma(e^{-4K(k')|W_k|})}
      {\tr\Gamma(e^{-4K(k')|W_k|})}.
 \label{eq:ising_boundary_density}
\end{equation}
The theorem concerns the product of the four corners, not an
identification of each individual quadrant with a modular operator.
\end{theorem}

We separate the physical transfer calculation from the spectral
and compression calculations.  This distinction is important: the
elliptic corner spectrum alone would not prove
\eqref{eq:ising_physical_covariance_test}.  The diagonal-transfer and
corner descriptions of the planar Ising model provide the background
for the calculation; see
\cite{Baxter82,Palmer07,PeschelTruong90}.

\begin{lemma}[Diagonal-row coefficient match: verification of (I)]
\label{lem:ising_diagonal_row}
Use Pauli matrices $X_j,Y_j,Z_j$ in the row spin basis, with $Z_j$
diagonal, and Majoranas
\[
 \gamma_{1,j}=\Bigl(\prod_{\ell<j}X_\ell\Bigr)Z_j,\qquad
 \gamma_{2,j}=\Bigl(\prod_{\ell<j}X_\ell\Bigr)Y_j .
\]
On a finite row the product starts at its left endpoint; on the
infinite row the formula initially specifies even local products.
The infinite diagonal-row state on these products is quasifree with
polarization $P_k$ of \eqref{eq:ising_full_row_operators}.  In
particular the coefficient in its off-diagonal symbol is
$k=\sh^2(2\kappa)$, not $\sh(2\kappa)$.
\end{lemma}

\begin{proof}
We give the transfer calculation, including the staggering of the
two rows.  On a cylinder of even circumference $M$, let $s_j,t_j$
be successive diagonal-row spins, with values in $\{-1,1\}$.
Up to an irrelevant scalar, the one-step transfer kernel is
\begin{equation}
 {\cal T}_b(t,s)=
 \exp\left\{\kappa\sum_{j=1}^M t_js_j+
       \kappa\sum_{j=1}^{M-1}t_js_{j+1}
       +b\kappa t_Ms_1\right\},\qquad b=\pm1 .
 \label{eq:ising_diagonal_transfer_kernel}
\end{equation}
The reverse step in aligned coordinates is the transpose.  One
can also use the translated one-step transfer: the two descriptions
have the same positive translation-invariant row vector.
Let ${\cal X}=\prod_jX_j$, $\Pi_\pm=(1\pm{\cal X})/2$, and set
\[
 {\cal T}={\cal T}_+\Pi_++{\cal T}_-\Pi_- .
\]
Both transfer kernels commute with ${\cal X}$.  The use of the
second seam in ${\cal T}$ is only a device to perform the Majorana
calculation in one antiperiodic sector; on the even spin-flip sector
the physical kernel is ${\cal T}_+$.

Write $A_j=\gamma_{1,j}$, $F_j=\gamma_{2,j}$, and
$d=\sh(2\kappa)$.  Directly from
\eqref{eq:ising_diagonal_transfer_kernel} one obtains
\begin{align}
 {\cal T}(A_j+iF_j)&=d(A_j+iF_{j-1}){\cal T},
 \label{eq:ising_transfer_intertwiner_one}\\
 (A_j-iF_j){\cal T}&=d{\cal T}(A_{j+1}-iF_j).
 \label{eq:ising_transfer_intertwiner_two}
\end{align}
The indices on the right and left of the seam are antiperiodic.
For completeness, denote a flip of the spins strictly before $j$
by a superscript $<j$, and a flip through $j$ by $\leq j$.
Away from the seam, put $F={\cal T}_+(t^{<j},s)$.  The kernels of
${\cal T}_+A_j$ and ${\cal T}_+F_j$ are respectively
\[
 s_je^{2\kappa t_{j-1}s_j}F,\qquad
 is_je^{-2\kappa t_js_j}F .
\]
Their indicated combination is $d(t_{j-1}+t_j)F$, which is the
kernel on the right of
\eqref{eq:ising_transfer_intertwiner_one}.
Likewise, relative to ${\cal T}_+(t,s^{\leq j})$, the two terms
in $(A_j-iF_j){\cal T}_+$ combine to
\[
 t_j\bigl(e^{2\kappa t_js_j}
                -e^{-2\kappa t_js_{j+1}}\bigr)
       =d(s_j+s_{j+1}).
\]
This gives \eqref{eq:ising_transfer_intertwiner_two}.
For the seam calculation the string changes the sign of the seam
bond on passing through it.  More explicitly, for
${\cal T}_b$ on the left of a Majorana the kernel on its right is
${\cal T}_{-b}$.  In the first identity at $j=1$ the missing
$t_{j-1}$ term is $bt_M$; in the second identity at $j=M$ the
missing $s_{j+1}$ term is $-bs_1$ before moving the complete
spin flip through the string.  Acting on a vector of parity $p$,
the extension factor in both identities is $bp$.  Here the
intertwiner changes parity, so that $b=-p$.  This gives
$F_0=-F_M$ and $A_{M+1}=-A_1$, as asserted.

For the coefficient-vector Fourier convention $f_j=e^{iqj}v$,
write $z=e^{iq}$, where $z^M=-1$.  The Majorana transformation
matrix $M(q)$ determined by the two identities satisfies
\[
 M(q)\binom{1}{i}=d\binom{1}{iz},\qquad
 M(q)\binom{1}{-iz}=\frac{z}{d}\binom{1}{-i}.
\]
Since $M$ is even, $z=-1$ is not an allowed Fourier point.
Solving these two equations gives
\begin{equation}
 M(q)=\frac{e^{iq/2}}{2d\cos(q/2)}
       \left\{(1+k)1-
       \begin{pmatrix}
        0&-i(1-ke^{-iq})\\
        i(1-ke^{iq})&0
       \end{pmatrix}\right\},\qquad k=d^2 .
 \label{eq:ising_transfer_symbol}
\end{equation}
In particular the matrix in braces is expressed in terms of the
Fourier symbol of $H_k$, with precisely the orientation of
\eqref{eq:ising_full_row_operators}.

Here are details justifying the use of the transformation matrix.
For $B(f)=2^{-1/2}\sum_{\alpha,j}f_{\alpha,j}\gamma_{\alpha,j}$
the intertwiners give
${\cal T}B(f)=B(Mf){\cal T}$.
The matrix in \eqref{eq:ising_transfer_symbol} is invertible at
every allowed Fourier point, since
\[
 (1+k)^2-|1-ke^{-iq}|^2=4k\cos^2(q/2)>0.
\]
The kernel of ${\cal T}$ is invariant under all the Majoranas;
irreducibility of the finite Clifford representation and
${\cal T}\ne0$ imply invertibility of ${\cal T}$.  Preservation of
the CAR bilinear form gives $cMc=(M^*)^{-1}$.  Taking adjoints of
the intertwining relation consequently shows that the
transformation matrix of ${\cal T}^*{\cal T}$ is $M^*M$.

At a Fourier point let $E=|1-ke^{-iq}|$.  The eigenvalues of
$M^*M$ on the positive and negative eigenspaces of $H_k(q)$ are
respectively
\[
 \frac{1+k-E}{1+k+E},\qquad
 \frac{1+k+E}{1+k-E}.
\]
The first is less than one and the second greater than one.
The maximal eigenvector of ${\cal T}^*{\cal T}$ is thus annihilated
by $B(f)$ for $f$ in the negative spectral subspace of $H_k$:
indeed any nonzero such eigenmode applied to a maximal eigenvector
would increase its eigenvalue.  These annihilation relations
determine a unique vacuum ray and, by the CAR, its covariance is
$1_{(0,\infty)}(H_k)$.  The ray is even under ${\cal X}$, as can
be seen by continuous deformation to $k=0$, where the vacuum is
the product vector with $X_j=1$ for every $j$.  The spectral gap
of $H_k$ does not close during this deformation.  On the even
sector ${\cal T}^*{\cal T}$ agrees with
${\cal T}_+^*{\cal T}_+$.  Positivity and uniqueness of the
Perron vector of the latter give the physical row vacuum.  This
also proves quasifreeness, without an assumption about the
eigenvectors of the corner transfer matrix.

As $M\to\infty$, the finite Fourier sums for the covariance
converge on each finite set of sites to the Fourier integrals for
$P_k$; the symbol is continuous since $k<1$.  Wick's rule gives
the same convergence for all finite Majorana products.  The
subcritical zero-field Ising Gibbs state is unique, so the
infinite-cylinder and free-outer-boundary limits agree.  Here we
use the usual subcritical uniqueness result for the planar Ising
model, as in the thermodynamic transfer-matrix construction
\cite{Baxter82,Palmer07}; the vanishing of the spontaneous
magnetization in this regime is also consistent with
\cite{Yang52}.  To see that the row \emph{matrix elements}, not
only diagonal spin correlations, have this limit, a finite
product of row spin flips in a matrix element changes only the
finitely many incident bonds in one bank of the cut.  Its
matrix element is therefore an expectation of a bounded local
function of the spins on the row and its adjacent row, obtained
by dividing the modified bond weights by the original positive
weights.  Uniqueness applies to these expectations as well.

Finally, restricting to the right half-row changes the starting
point of the Jordan--Wigner strings.  In an even product the
common string to the left of the cut cancels.  Odd products have
zero expectation by spin-flip symmetry.  Thus the Jordan--Wigner
algebra with strings starting at the apex has exactly the
restriction of the row covariance to the right half-row.
\end{proof}

\begin{lemma}[Domains and oscillator spectrum of the signed corner]
\label{lem:ising_corner_spectrum}
The operators $L_k$ and $L_{R,k}$ are essentially self-adjoint
on their finitely supported domains.  The latter has compact
resolvent, no zero mode, and simple spectrum
\begin{equation}
 \operatorname{spec}(L_{R,k})
   =\left\{\frac{(2n+1)\pi}{4K(k)}:n\in\Z\right\}.
 \label{eq:ising_signed_spectrum}
\end{equation}
\end{lemma}

\begin{proof}
On the scalar right half-row let $Q_R$ be multiplication by
$j-\tfrac12$ and let $T_R$ be the unilateral right shift.  Then
\[
 W_k=(1-kT_RD_0)Q_R,\qquad
 (D_0f)_j=\frac{j}{j-\tfrac12}f_j .
\]
The norm of $(T_RD_0)^r$ is bounded by a constant times
$(r+1)^{1/2}$, by taking the product of the $r$ consecutive
weights, whose maximum is attained starting at $j=1$.
Consequently $1-kT_RD_0$ has a bounded inverse given by its
norm-convergent Neumann series.  It follows that $W_k$ on
$\operatorname{Dom}Q_R$ is closed and has a compact bounded
inverse.  The adjoint has the same domain: explicitly
\[
 (W_k^*f)_j=(j-\tfrac12)f_j-kj f_{j+1}.
\]
For example, the adjoint-domain assertion follows by writing this
expression as a boundedly invertible weighted backward-shift
factor times $Q_R$; the weights of that shift are
$j/(j+\tfrac12)$, of norm at most one.  Thus the block operator
in \eqref{eq:ising_signed_corner} is self-adjoint on
$\operatorname{Dom}W_k^*\oplus\operatorname{Dom}W_k$ and has
compact inverse.  The graph norms of both scalar operators are
equivalent to the graph norm of $Q_R$, so finite sequences are a
core.  The full-row expression has no bond across the cut and
its left half is unitarily equivalent, up to a sign, to the right
half by reflection and interchange of components.  This proves
the stated full-row assertion as well.

We calculate the eigenvalues to fix the elliptic normalization.
Identify the scalar right half-row with the Hardy space of the
unit disc by
\[
 f\longmapsto F(z)=\sum_{j\geq1}f_jz^{j-1},\qquad |z|<1.
\]
Writing $D=z\,d/dz+\tfrac12$, the two differential expressions are
\[
 W_k=(1-kz)D-\tfrac12kz,\qquad
 W_k^*=(1-k/z)D+\frac{k}{2z}.
\]
The apparent singularity of the second expression cancels on
holomorphic functions.  Introduce, initially for $k<z<1/k$,
\begin{equation}
 u(z)=\int_k^z\frac{d\zeta}
             {\sqrt{\zeta(\zeta-k)(1-k\zeta)}} ,
 \label{eq:ising_uniformizing_variable}
\end{equation}
with the positive square root on that interval.  For a real
spectral parameter $\lambda$ the eigenvalue equations are solved
by
\begin{equation}
 F_{\lambda,1}(z)=\frac{-i\sh(\lambda u(z))}{\sqrt{z-k}},
 \qquad
 F_{\lambda,2}(z)=
       \frac{\ch(\lambda u(z))}{\sqrt{z(1-kz)}} .
 \label{eq:ising_corner_eigenfunctions}
\end{equation}
Indeed, putting
$F_1=(z-k)^{-1/2}v_1(u)$ and
$F_2=(z(1-kz))^{-1/2}v_2(u)$ reduces the eigenvalue equation to
\[
 v_1'=-i\lambda v_2,\qquad
 v_2'=i\lambda v_1 .
\]
Holomorphy at $z=k$ requires $v_1(0)=0$.  This fixes the solution
up to a scalar, including when $\lambda=0$.

Continuation to $z=0$ on the two sides of the cut gives
$u(0)=\pm2iK(k)$, since
\[
 \int_0^k\frac{d\zeta}
        {\sqrt{\zeta(k-\zeta)(1-k\zeta)}}=2K(k).
\]
The necessary and sufficient remaining holomorphy condition is
$\cos(2\lambda K(k))=0$.  In fact near $0$ the variable
$u-u(0)$ is an odd analytic function of $\sqrt z$ with nonzero
linear coefficient.  The condition makes the numerator of
$F_{\lambda,2}$ odd in this variable and that of
$F_{\lambda,1}$ even, removing both branch singularities.
The analogous parity at $k$ was imposed above.  The resulting
functions extend holomorphically across the closed unit disc,
since the next finite singularity is $1/k$.  They therefore
belong to the operator domain.  Conversely every eigenvector
must satisfy these two holomorphy conditions.  Compactness of the
resolvent and the one-dimensional solution space at $k$ now
give \eqref{eq:ising_signed_spectrum}, with simplicity.
\end{proof}

The following compression calculation is the step that relates
the integrable row to the corner.  We retain its off-diagonal
part because it will fix the phase of the modular conjugation.

\begin{lemma}[Exact lattice covariance: verification of (II)]
\label{lem:ising_exact_covariance}
Define the real unitary reflection and component interchange
\[
 (\mathcal R_{\mathrm{lat}}f)_j=f_{1-j},\qquad
 T_{\mathrm{lat}}=\sigma_x\mathcal R_{\mathrm{lat}},
 \qquad
 \iota_L=T_{\mathrm{lat}}\iota_R .
\]
Thus $\iota_L$ identifies another copy of the right half-row
with the left half-row.  With $b_k=2K(k')$ and
$D_k=2P_k-1$, one has
\begin{align}
 \iota_R^*D_k\iota_R&=\tanh(b_kL_{R,k}),
 \label{eq:ising_D_RR}\\
 \iota_L^*D_k\iota_R&=-i\,\bigl(\ch(b_kL_{R,k})\bigr)^{-1}.
 \label{eq:ising_D_LR}
\end{align}
In particular the right-right compression is a function of the
signed corner operator, not of its absolute value.
\end{lemma}

\begin{proof}
Use the bilateral version of the generating-function transform,
with the same powers $z^{j-1}$ as in
Lemma~\ref{lem:ising_corner_spectrum}.  The right and left
half-rows correspond respectively to nonnegative and negative
powers on $|z|=1$.  Since $H_k^2$ has scalar symbol
$(1-kz)(1-k/z)$, the multiplier of $D_k$ is
\begin{equation}
 D_k(z)=
 \begin{pmatrix}
  0&-i\sqrt{(1-kz)/(1-k/z)}\\
  i\sqrt{(1-k/z)/(1-kz)}&0
 \end{pmatrix}.
 \label{eq:ising_flattened_symbol}
\end{equation}
The square roots are obtained by continuation from $z=1$,
where both are positive.  This prescription is single-valued on
an annulus containing the unit circle.

Put $T_0=u(1)$.  The substitution
$\zeta=k/(1-k'^2\sin^2\theta)$ gives
\[
 \int_k^{1/k}\frac{d\zeta}
       {\sqrt{\zeta(\zeta-k)(1-k\zeta)}}=2K(k').
\]
Inversion $\zeta\mapsto1/\zeta$ interchanges the two parts of
this integral separated by $1$.  It follows that
\begin{equation}
 T_0=K(k'),\qquad u(1/z)=2T_0-u(z)
 \label{eq:ising_inversion_uniformization}
\end{equation}
on continuation from a neighbourhood of $1$.  These identities
are used with consistently continued square roots; the final
functions below are single-valued.

For any signed eigenvalue in
\eqref{eq:ising_signed_spectrum}, multiply
\eqref{eq:ising_corner_eigenfunctions} by
\eqref{eq:ising_flattened_symbol}.  The result is
\[
 D_k(z)F_\lambda(z)=
 \binom{-i\ch(\lambda u(z))/\sqrt{z-k}}
       {\sh(\lambda u(z))/\sqrt{z(1-kz)}} .
\]
The hyperbolic addition formulas and
\eqref{eq:ising_inversion_uniformization} give the exact
decomposition
\begin{equation}
 D_k(z)F_\lambda(z)
   =\tanh(2T_0\lambda)F_\lambda(z)
     -\frac{i}{\ch(2T_0\lambda)}
                    z^{-1}\sigma_xF_\lambda(1/z).
 \label{eq:ising_hardy_splitting}
\end{equation}
For example, the first numerator after subtraction of the
right-hand analytic term is
\[
 -\frac{i}{\ch(2T_0\lambda)}
           \ch\bigl(\lambda(u(z)-2T_0)\bigr),
\]
and the second is
$\sh(\lambda(u(z)-2T_0))/\ch(2T_0\lambda)$.
This verifies both the sign and the factor $2$ in the argument.

The first term of \eqref{eq:ising_hardy_splitting} has only
nonnegative powers and the second only negative powers.
Furthermore $z^{-1}\sigma_xF(1/z)$ is precisely the bilateral
transform of $T_{\mathrm{lat}}\iota_R f$.  Applying the two Hardy
projections proves \eqref{eq:ising_D_RR} and
\eqref{eq:ising_D_LR} on every eigenvector.  The eigenvectors
are complete by Lemma~\ref{lem:ising_corner_spectrum}; all the
operators in the asserted identities are bounded, which proves
the identities on the entire half-row space.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:physical_ising_corner}]
The gluing definition of the four-corner state is the row partial
trace, so Lemma~\ref{lem:ising_diagonal_row} identifies its
covariance with the compression of $P_k$.
Lemma~\ref{lem:ising_exact_covariance} and the scalar identity
$(1+\tanh x)/2=(1+e^{-2x})^{-1}$ prove
\eqref{eq:ising_compressed_covariance} and
\eqref{eq:ising_physical_covariance_test}.  This is the
signed version of the covariance criterion
\eqref{eq:physical_corner_test}.

For the diagonalisation, $W_k$ and its inverse are real and
$W_k$ is bijective by Lemma~\ref{lem:ising_corner_spectrum}.
Its polar factor is therefore real orthogonal.  With
$O_k=\operatorname{diag}(U_k,1)$ one has
\begin{equation}
 O_k^*L_{R,k}O_k=
 \begin{pmatrix}0&-i|W_k|\\i|W_k|&0\end{pmatrix}
       =\sigma_y|W_k|.
 \label{eq:ising_real_bogoliubov}
\end{equation}
For a real orthonormal eigenbasis $e_n$ of $|W_k|$, define
\[
 a_n=B\left(O_k\frac{1}{\sqrt2}
                         \binom{e_n}{-ie_n}\right),
 \qquad
 a_n^*=B\left(O_k\frac{1}{\sqrt2}
                         \binom{e_n}{ie_n}\right).
\]
These are the annihilation and creation modes, respectively.
Their occupation and anomalous covariances are
\[
 \omega(a_n^*a_\ell)
   =\frac{\delta_{n\ell}}{1+\exp(4K(k')\lambda_n)},
 \qquad
 \omega(a_na_\ell)=0,\qquad
 \lambda_n=\frac{(2n+1)\pi}{4K(k)},\quad n\geq0 .
\]
This proves gauge invariance in the indicated polarization and
the spectrum in \eqref{eq:ising_positive_generator}.  Notice
that the annihilation modes were chosen from the \emph{negative}
signed spectral subspace in
\eqref{eq:ising_real_bogoliubov}.

Finally,
\[
 \tr\Gamma(e^{-4K(k')|W_k|})
   =\prod_{n\geq0}(1+e^{-(2n+1)\epsilon(k)})<\infty .
\]
The finite-mode Gibbs formulas, followed by the convergent
product limit, give \eqref{eq:ising_boundary_density}.  This is
also the Fock diagonalisation of
Corollary~\ref{cor:aw_exact}.  The real change of polarization is
an identification of CAR algebras; no implementation in an
arbitrarily preassigned infinite-volume boundary vacuum has been
used.
\end{proof}

\begin{remark}[Critical non-normality]
\label{rem:ising_critical_non_normality}
The preceding trace formula is strictly subcritical.  At $k=1$
the infinite-volume four-corner state is not a trace-class Gibbs
density on an ordinary boundary Fock vacuum.  In particular one
cannot put $k=1$ in the product formula and use a vanishing
level spacing as a discrete Gibbs spectrum.

There is also a direct covariance obstruction, independent of
that formal substitution.  In the critical full-row state the
flattened symbol \eqref{eq:ising_flattened_symbol} has a jump at
$z=1$.  Indeed for $z=e^{i\theta}$, $0<\theta<2\pi$,
\[
 \frac{1-e^{i\theta}}{|1-e^{i\theta}|}
       =-i e^{i\theta/2}.
\]
Its Fourier coefficients have absolute values
$1/(\pi|n-\tfrac12|)$, up to the harmless choice of Fourier
orientation.  Hence the off-diagonal compression of the
critical row projection between the two half-rows is not
Hilbert--Schmidt: at separation $r$ there are $r$ pairs across
the cut and the squared coefficients are of order $r^{-2}$.
For $S=\iota_R^*P_1\iota_R$ this gives
\[
 \tr S(1-S)
   =\bigl\|(1-\iota_R\iota_R^*)P_1\iota_R\bigr\|_2^2
   =\infty .
\]
For comparison, normality of an even quasifree state in any
ordinary pure Fock polarization implies
$\tr S(1-S)<\infty$.  To see the necessary condition directly,
choose the annihilation modes of that polarization.  If $N_E$
is the number operator of a finite set $E$ of modes, Wick's rule
and $0\leq S\leq1$ give
\[
 \omega(N_E^2)\leq\omega(N_E)^2+2\omega(N_E).
\]
Indeed the normal covariance contributes a nonpositive
off-diagonal square to the variance, and the sum of the squared
anomalous covariances is bounded by the sum of the occupations,
by $S^2\leq S$.  Thus
\[
 \omega(1_{\{N_E>0\}})
       \geq\frac{\omega(N_E)}{\omega(N_E)+2}
\]
whenever the numerator is nonzero.  In a normal Fock state the
probability of any occupation outside an increasing sequence of
finite mode sets tends to zero, since the corresponding
finite-mode Fock projections increase strongly to $1$.  The
inequality forces summability of all the mode occupations.
In the doubled basis the diagonal entries of $S(1-S)$ are
bounded by these occupations on the annihilation subspace and
by their conjugates on the creation subspace, proving the
necessary trace condition.  The critical compression violates
it.  This argument concerns the infinite-volume state; finite
critical corner matrices are of course finite-dimensional.
\end{remark}

\subsection{The massive Majorana wedge}
\label{subsec:massive_majorana_wedge}

We now retain the signed operators and their physical spatial
coordinates.  In particular we do not scale the ordered list of
positive eigenvalues in \eqref{eq:ising_positive_generator}.
Let
\[
 \cH=L^2(\R;\C^2),\qquad
 \cH_R=L^2(\R_+;\C^2),\qquad
 (\mathcal R f)(x)=f(-x),\qquad T_0^{\mathrm{ref}}=\sigma_x\mathcal R,
\]
and again use $\iota_R$ for extension by zero when the spaces
are continuum spaces.  Let $c$ be componentwise conjugation,
$X$ multiplication by $x$, and $p=-i\,d/dx$ on $H^1(\R;\C^2)$.
For $m>0$ put
\begin{align}
 H_D&=\sigma_xp+m\sigma_y,\qquad
 P=1_{(0,\infty)}(H_D),\qquad \cH_+=P\cH,
 \label{eq:majorana_dirac_polarization}\\
 K&=\tfrac12(XH_D+H_DX)
    =-i\sigma_x\left(x\frac{d}{dx}+\tfrac12\right)
          +mx\sigma_y .
 \label{eq:majorana_boost_generator}
\end{align}
The second line initially denotes the differential expression on
smooth compactly supported functions.  Its closures and restrictions
will be specified in the proof.  We write $K_R$ for its right
half-line realization and $K_+$ for its restriction to $\cH_+$.
Our boost convention is
\[
 \Lambda(s)(t,x)=(t\ch s+x\sh s,\;x\ch s+t\sh s),\qquad
 U_1(\Lambda(s))=e^{isK_+}.
\]
The right wedge is $W_R=\{(t,x):x>|t|\}$.

For $a>0$ set $k(a)=e^{-ma}$.  The physical cell embedding is
the isometry
\begin{equation}
 (E_af)(x)=a^{-1/2}f_j,\qquad
             (j-1)a\leq x<ja,\quad j\in\Z .
 \label{eq:majorana_cell_embedding}
\end{equation}
Its right restriction is denoted by $E_{R,a}$.  Cell centres
are $x_j=a(j-\tfrac12)$, so the reflection $j\mapsto1-j$ is
exactly $x\mapsto-x$ under this embedding.  We set
\begin{equation}
 H_{D,a}=a^{-1}H_{k(a)},\qquad
 K_a=L_{k(a)},\qquad K_{R,a}=L_{R,k(a)},\qquad
 g_a=4K(k(a)').
 \label{eq:majorana_scaling_family}
\end{equation}
This is a near-critical mass scaling of the diagonal-row
coefficients; it is not an inference of a Dirac mass from the
scalar $\Delta_h$ in \eqref{eq:key_relation}.  The velocity in
\eqref{eq:majorana_scaling_family} is one.

\begin{theorem}[Massive Majorana corner and geometric wedge]
\label{thm:massive_majorana_wedge}
With the conventions just specified, the following assertions hold.
\begin{enumerate}
\item[(a)] The signed lattice corners are self-adjoint on the
weighted domains of Lemma~\ref{lem:ising_corner_spectrum}.
The continuum expression \eqref{eq:majorana_boost_generator} is
essentially self-adjoint on
$C_c^\infty(\R\setminus\{0\};\C^2)$ and its right restriction
is essentially self-adjoint on $C_c^\infty(\R_+;\C^2)$.
There is no boundary condition at the apex.  The closure $K$
reduces $P$.
\item[(b)] In the common cell embeddings,
\begin{equation}
 H_{D,a}\longrightarrow H_D,\qquad
 K_a\longrightarrow K,\qquad K_{R,a}\longrightarrow K_R
 \label{eq:majorana_joint_resolvent}
\end{equation}
in the strong-resolvent sense, and
$E_aP_{k(a)}E_a^*\to P$ strongly.  In particular the signed
dimensionless corner generator satisfies
$g_aK_{R,a}\to2\pi K_R$ in the same sense.
\item[(c)] The compressed vacuum covariance is
\begin{equation}
 \boxed{\quad S_R=\iota_R^*P\iota_R
                      =(1+e^{-2\pi K_R})^{-1}.\quad}
 \label{eq:majorana_wedge_covariance}
\end{equation}
\item[(d)] In the vacuum representation
\eqref{eq:ising_selfdual_convention}, the right half-line field
algebra is the right-wedge field algebra, and the vacuum is cyclic
and separating for it.  Its modular data are
\begin{align}
 \Delta_{W_R}^{it}
   &=\Gamma_{\mathrm a}(e^{-2\pi itK_+})
     =U(\Lambda(-2\pi t)),
 \label{eq:majorana_geometric_modular_group}\\
 J_R&=Z\Theta,\qquad
 \Theta=\Gamma_{\mathrm a}
             \bigl(\sigma_x\mathcal R c|_{\cH_+}\bigr),
 \qquad
 Z=\frac{1+i(-1)^N}{1+i}.
 \label{eq:majorana_geometric_conjugation}
\end{align}
Here $N$ is the Fock number operator and $\Theta$ is
antiunitary second quantisation.  The factor $Z$ is the Klein
twist for the field algebra.
\item[(e)] Let $\Delta_{R,a},J_{R,a}$ be the modular objects of
the right lattice half-row algebra in the full-row polarized
vacuum representation.  With the Fock embeddings induced by
\eqref{eq:majorana_cell_embedding} on the polarized subspaces,
\begin{equation}
 \Delta_{R,a}^{it}\longrightarrow\Delta_{W_R}^{it},
 \qquad J_{R,a}\longrightarrow J_R
 \label{eq:majorana_modular_data_limit}
\end{equation}
strongly, the first convergence being locally uniform in $t$.
The precise interpretation on a common Fock space is given below.
\end{enumerate}
\end{theorem}

The geometric statement in part~(d) has the normalization of
the Bisognano--Wichmann theorem
\cite{BisognanoWichmann75}.  We prove the covariance formula twice:
first by the integrable lattice calculation, and then by a
positive-energy rapidity calculation which does not use the
elliptic solution.

\begin{lemma}[Domains and joint scaling: verification of (III)]
\label{lem:majorana_joint_scaling}
Assertions \textup{(a)} and \textup{(b)} of
Theorem~\ref{thm:massive_majorana_wedge} hold.  Moreover $K_a$
reduces $P_{k(a)}$, and $K$ reduces $P$.
\end{lemma}

\begin{proof}
The domain of $H_D$ is $H^1(\R;\C^2)$; its self-adjointness
follows by Fourier transformation, and
$H_D^2=p^2+m^2$.  For the right half-line use the unitary
logarithmic-coordinate transformation
\[
 (Vf)(y)=e^{y/2}f(e^y),\qquad -\infty<y<\infty .
\]
It carries the expression $K_R$ on $C_c^\infty(\R_+;\C^2)$ to
\begin{equation}
 -i\sigma_x\frac{d}{dy}+me^y\sigma_y
       \quad\hbox{on } C_c^\infty(\R;\C^2).
 \label{eq:majorana_logarithmic_dirac}
\end{equation}
We give the essential self-adjointness argument to make explicit
the status of the endpoint $x=0$.  A deficiency vector $v$ for
\eqref{eq:majorana_logarithmic_dirac} is locally absolutely
continuous by the distributional first-order equation.  Choose
real cutoffs $\chi_r$ equal to one on $[-r,r]$, supported in
$[-2r,2r]$, with $|\chi_r'|\leq C/r$.  Integration by parts in
the deficiency equation with spectral parameter $\pm i$ gives
\[
 2\|\chi_rv\|^2
       \leq 2\|\chi_r'\|_\infty\|v\|^2 .
\]
The Hermitian potential cancels from the imaginary part.  Letting
$r\to\infty$ proves $v=0$ for both signs.  Thus the closure has
the maximal first-order domain, namely locally absolutely
continuous functions for which the differential expression
belongs to $L^2$, in logarithmic coordinates.  The same proof
applies on the left half-line.  Their direct sum is the closure
of the expression on $C_c^\infty(\R\setminus\{0\};\C^2)$.
The point $x=0$ is at infinite logarithmic distance and supplies
no extension parameter.  The expression on $C_c^\infty(\R;\C^2)$
has the same closure, by symmetry and the inclusion of the
previous core.

For the scaling calculation put $Q_a=E_aE_a^*$.
These cell-average projections converge strongly to $1$.
To interpret the strong-resolvent assertions on fixed spaces,
extend $E_aH_{D,a}E_a^*$ and $E_aK_aE_a^*$ by zero on
$(1-Q_a)\cH$, and use the analogous convention on the right.
Equivalently one may use the embedded resolvents, since the
resolvent of the complementary zero summand tends strongly to
zero after multiplication by $1-Q_a$.

For a smooth compactly supported scalar function $f$, the
backward and forward cell differences, with the factor
$k(a)=1-ma+O(a^2)$, give
\begin{align*}
 E_a a^{-1}(1-k(a)T)E_a^*f&\longrightarrow f'+mf,\\
 E_a a^{-1}(1-k(a)T^*)E_a^*f&\longrightarrow -f'+mf .
\end{align*}
The limits are in $L^2$.  For example the cell averages of a
smooth function differ from its values at the cell centres by
$O(a^2)$ uniformly on their common compact support; Taylor's
formula for the translated averages then gives these limits.
Consequently the block matrix limit is
$\sigma_xp+m\sigma_y$, with the displayed signs.

For the corner note the exact lattice identity
\[
 K_a=\tfrac12\{aQ,H_{D,a}\}.
\]
In the upper off-diagonal entry the scalar difference is
\[
 (j-\tfrac12)f_j-k(a)(j-1)f_{j-1}
   =\frac{x_j}{a}(f_j-k(a)f_{j-1})
        +\tfrac12 k(a)f_{j-1}.
\]
The corresponding lower entry before multiplication by $i$ is
\[
 (j-\tfrac12)f_j-k(a)j f_{j+1}
   =\frac{x_j}{a}(f_j-k(a)f_{j+1})
        -\tfrac12 k(a)f_{j+1}.
\]
The same Taylor calculation yields respectively
$xf'+mxf+\tfrac12 f$ and
$-xf'+mxf-\tfrac12f$.  Multiplication by $-i$ and $i$
gives exactly \eqref{eq:majorana_boost_generator}.
On $C_c^\infty(\R\setminus\{0\};\C^2)$ this argument applies
independently to each half-line; in particular it applies on
the right core.  All the approximating vectors are the cell
averages of the \emph{same} test vector.  The self-adjoint
core criterion for strong-resolvent convergence
\cite{ReedSimon1} proves \eqref{eq:majorana_joint_resolvent}.
Here ``joint'' means convergence in the specified common
identification, not existence of a joint spectral measure for
$H_D$ and $K$.

Since $0$ is in the resolvent set of $H_D$, spectral-projection
convergence gives $E_aP_{k(a)}E_a^*\to P$ strongly; the
complementary zero summand makes no contribution to the open
positive spectral projection.  Also $k(a)'\to0$ and
$4K(k(a)')\to4K(0)=2\pi$.  The strong-resolvent assertion for
$g_aK_{R,a}$ follows either from the same core calculation or by
rescaling the resolvents.

We record the reduction assertion directly.  In the full-row
Fourier transform with $f_j$ proportional to $e^{iqj}$, the
operator $Q$ is $i\,d/dq-\tfrac12$ if the origin of the Fourier
series is at $j=0$.  Thus the anticommutator with a smooth
Hermitian multiplier $H(q)$ acts as
\[
 iH(q)\frac{d}{dq}+\frac{i}{2}H'(q)-\tfrac12H(q).
\]
For $H=H_k$ write $H=E D$, where $E>0$ is scalar and
$D^2=1$.  Differentiating $D^2=1$ gives $DD'+D'D=0$.
It follows that
\[
 H D'+\tfrac12[H',D]=0,
\]
which proves commutation of the differential expression with
$D=2P_k-1$.  The smooth multiplier preserves a smooth core, and
bounded commutation there extends to the closed operator.
The continuum momentum calculation is identical, without the
last scalar-origin term, with
$H(p)=p\sigma_x+m\sigma_y$ and $E(p)=\sqrt{p^2+m^2}$.
Alternatively the reduction in the continuum follows by taking
the strong limits of the commuting lattice resolvents and
projections.  This proves all the assertions.
\end{proof}

\begin{proof}[First proof of \eqref{eq:majorana_wedge_covariance}:
the integrable lattice limit]
The cell embeddings commute with extension by zero:
$E_a\iota_R=\iota_RE_{R,a}$, with the spaces understood from
context.  Therefore Lemma~\ref{lem:majorana_joint_scaling} gives
\[
 E_{R,a}S_{R,k(a)}E_{R,a}^*
       \longrightarrow \iota_R^*P\iota_R
\]
strongly.  On the other hand,
Lemmas~\ref{lem:ising_diagonal_row} and
\ref{lem:ising_exact_covariance} give the exact identity
\[
 S_{R,k(a)}=\tfrac12\left(1+
                        \tanh\bigl(g_aK_{R,a}/2\bigr)\right).
\]
The bounded continuous functional calculus for strong-resolvent
convergence, with the complementary cell projections removed,
shows that its embedded limit is
$\tfrac12(1+\tanh(\pi K_R))$.  This is
\eqref{eq:majorana_wedge_covariance}.  Both the sign and the
factor $2\pi$ have thus been obtained from the physical full-row
polarization and the signed eigenfunction splitting, rather than
from the positive corner spectrum alone.
\end{proof}

\begin{lemma}[Positive-energy mass shell]
\label{lem:majorana_mass_shell}
Use the Fourier transform
$\widehat f(p)=(2\pi)^{-1/2}\int e^{-ipx}f(x)\,dx$ and the
rapidity parametrization
\[
 p=m\sh\theta,\qquad E=m\ch\theta .
\]
Put
\begin{equation}
 w(\theta)=\sqrt{\frac m2}
  \binom{\ch(\theta/2)+i\sh(\theta/2)}
        {\sh(\theta/2)+i\ch(\theta/2)} .
 \label{eq:majorana_rapidity_spinor}
\end{equation}
The map
\[
 {\cal V}f(\theta)=w(\theta)^*\widehat f(m\sh\theta)
\]
is a coisometry $\cH\to L^2(\R,d\theta)$ with
${\cal V}^*{\cal V}=P$ and a unitary on $\cH_+$.
In this representation
\begin{equation}
 H_D|_{\cH_+}=m\ch\theta,\qquad
 p|_{\cH_+}=m\sh\theta,\qquad
 K_+=i\,\frac{d}{d\theta}
 \label{eq:majorana_rapidity_generators}
\end{equation}
with the usual multiplication domains and the $H^1$ domain for
the last operator.  Moreover
\begin{equation}
 {\cal V}(\sigma_x\mathcal R c) {\cal V}^*h
       =-i\overline h .
 \label{eq:majorana_rapidity_pct_phase}
\end{equation}
\end{lemma}

\begin{proof}
Direct multiplication gives
\[
 (p\sigma_x+m\sigma_y)w(\theta)=Ew(\theta),\quad
 w(\theta)^*w(\theta)=E,\quad
 w'(\theta)=\tfrac12\sigma_xw(\theta).
\]
Since $dp=E\,d\theta$, the first two identities prove the
coisometry and the translation-generator assertions.  In
momentum space the boost is
\[
 iH_D(p)\frac{d}{dp}+\frac i2\sigma_x .
\]
Differentiating $w(\theta)^*\widehat f(m\sh\theta)$ and using
the third identity gives
${\cal V}Kf=i({\cal V}f)'$.  The identity holds on a smooth
core and the two self-adjoint closures agree: one can, for
example, use the images of smooth compactly supported
positive-energy momentum spinors, which include
$C_c^\infty(\R,d\theta)$ in rapidity coordinates.  Such spinors
are in the domain of the full boost by its momentum expression,
or by cutting off their inverse Fourier transforms in position
space and using the graph norm.  Thus the boost unitary is the
rapidity translation $h(\theta)\mapsto h(\theta-s)$.
Finally, $\widehat{\mathcal R cf}(p)=\overline{\widehat f(p)}$
and $w(\theta)^*\sigma_x=-iw(\theta)^T$.  This proves
\eqref{eq:majorana_rapidity_pct_phase}.
\end{proof}

\begin{proof}[Second proof of \eqref{eq:majorana_wedge_covariance}:
continuum rapidity and strip analyticity]
This proof uses neither the lattice compression nor the corner
eigenvalues.  Write $A=P\iota_R:\cH_R\to\cH_+$.  Reduction of
$K$ on the two spatial half-lines and on $\cH_+$ gives the
unitary intertwining relation
\begin{equation}
 e^{isK_+}A=Ae^{isK_R},\qquad s\in\R .
 \label{eq:majorana_halfline_intertwining}
\end{equation}
In particular $S_R=A^*A$ commutes with the spectral projections
of $K_R$, and $cS_Rc=1-S_R$.

Take $f\in C_c^\infty(\R_+;\C^2)$ and abbreviate
$\widehat{\iota_Rf}$ to $\widehat f$.  The positive-energy
wavefunction $h={\cal V}\iota_R f$ has the analytic continuation
\[
 h(\zeta)=w^\sharp(\zeta)\widehat f(m\sh\zeta),\qquad
 w^\sharp(\zeta)=\overline{w(\overline\zeta)}^{\,T},
       \qquad -\pi<\operatorname{Im}\zeta<0.
\]
The lower strip, rather than the upper one, is forced by the
Fourier sign $e^{-ipx}$ and support in $x>0$:
\[
 \operatorname{Im}(m\sh(\theta-i\eta))
       =-m\ch\theta\sin\eta\leq0,\qquad0\leq\eta\leq\pi .
\]
If $\operatorname{supp}f\subset[\eta_0,\eta_1]\subset(0,\infty)$,
integration by parts in $x$ bounds the transform by
$C_n(1+|p|)^{-n}e^{\eta_0\operatorname{Im}p}$ for
$\operatorname{Im}p\leq0$, with an adjusted constant on bounded
sets.  Together with the growth of the spinor this gives
uniform $L^2$ bounds on the closed strip and $L^2$ boundary
values.  Fourier transformation in $\theta$, or the
Cauchy--Riemann equations on horizontal lines, shows that the
lower boundary value is
$e^{-\pi K_+}Af$ in the representation
\eqref{eq:majorana_rapidity_generators}.  Explicitly the
Fourier multiplier of $i\,d/d\theta$ is $-\xi$, and the shift
$\theta\mapsto\theta-i\pi$ has multiplier $e^{\pi\xi}$.
This also proves $Af\in\operatorname{Dom}e^{-\pi K_+}$.

The half-period of the spinor is crucial:
\[
 w^\sharp(\theta-i\pi)
       =-i w(\theta)^*\sigma_x=-w(\theta)^T,\qquad
 m\sh(\theta-i\pi)=-m\sh\theta .
\]
It follows that, with ordinary scalar conjugation in rapidity
space,
\begin{equation}
 {\cal V}e^{-\pi K_+}Af
      =-\,\overline{{\cal V}A(cf)} .
 \label{eq:majorana_lower_strip_value}
\end{equation}
In particular,
\begin{equation}
 \|e^{-\pi K_+}Af\|^2
      =\|A(cf)\|^2
      =\langle f,(1-S_R)f\rangle .
 \label{eq:majorana_strip_norm}
\end{equation}
This is the independent sign check.

For the domain issue in passing from this equality to the
covariance formula, the right side of
\eqref{eq:majorana_strip_norm} is bounded by $\|f\|^2$.
Since $A$ is bounded and $e^{-\pi K_+}$ closed, density of the
test functions proves that $e^{-\pi K_+}A$ is defined on all of
$\cH_R$ and bounded there.  By
\eqref{eq:majorana_halfline_intertwining}, the spectral measure
of $Af$ for $K_+$ is the spectral measure of $f$ for $K_R$
weighted by the commuting operator $S_R$.  Hence polarization
of \eqref{eq:majorana_strip_norm} gives, as an identity of
bounded forms,
\[
 S_R^{1/2}e^{-2\pi K_R}S_R^{1/2}=1-S_R .
\]
Equivalently, first on each bounded spectral interval of $K_R$,
\[
 (1+e^{-2\pi K_R})S_R=1 .
\]
Increasing those intervals to $\R$ proves
$S_R=(1+e^{-2\pi K_R})^{-1}$ on the entire half-line space.
Thus the lower-strip width $\pi$ produces the inverse
temperature $2\pi$, independently of any CTM convention.
\end{proof}

We next give the standard-representation argument in a form
which keeps track of the antiunitary.  This will also be used
at nonzero lattice spacing.  The one-particle formula is the
self-dual CAR form of the quasifree construction of
\cite{ArakiWyss64}; for the general modular background see
\cite{Takesaki70,Longo78}.

\begin{lemma}[Polarized compression and twisted Tomita conjugation]
\label{lem:majorana_polarized_tomita}
Let $\cH_0$ carry a conjugation $c$ and a projection $P_0$
with $cP_0c=1-P_0$.  Let $\iota:\cH_1\to\cH_0$ be a real
isometry, and set
\[
 A_0=P_0\iota,\qquad S_0=A_0^*A_0 .
\]
Assume that $A_0$ has dense range in $P_0\cH_0$ and that
$\ker S_0=\ker(1-S_0)=0$.  Write
\[
 G_0=\log\bigl(S_0(1-S_0)^{-1}\bigr),\qquad
 A_0=V_0S_0^{1/2}
\]
with the logarithm defined by spectral calculus.  Then $V_0$
is unitary from $\cH_1$ onto $P_0\cH_0$.  The vacuum is cyclic
and separating for the algebra generated by $B(\iota f)$.
Its one-particle Tomita operator $s_0$ and modular objects are
\begin{align}
 s_0A_0f&=A_0cf,\qquad
 s_0=j_0\delta_0^{1/2},\qquad
 j_0=V_0cV_0^*,\qquad
 \delta_0=V_0e^{-G_0}V_0^* ,
 \label{eq:majorana_one_particle_tomita}\\
 \Delta^{it}&=\Gamma_{\mathrm a}(\delta_0^{it}),\qquad
 J|_{\wedge^n(P_0\cH_0)}
       =(-1)^{n(n-1)/2}j_0^{\wedge n}.
 \label{eq:majorana_fock_tomita}
\end{align}
The domain of $s_0$ is $V_0\operatorname{Dom}e^{-G_0/2}$.
If $j_0=-i\tau$ for an antiunitary involution $\tau$, the last
formula is equivalently
\[
 J=\frac{1+i(-1)^N}{1+i}\,\Gamma_{\mathrm a}(\tau).
\]
\end{lemma}

\begin{proof}
The polar-decomposition assertion follows from the two density
conditions on $A_0$ and its adjoint.  Since $cS_0c=1-S_0$,
$cG_0c=-G_0$.  On $\operatorname{Ran}A_0$ the antilinear
operator sending $A_0f$ to $A_0cf$ is consequently
\[
 V_0c e^{-G_0/2}V_0^* .
\]
Indeed $e^{-G_0/2}S_0^{1/2}=(1-S_0)^{1/2}$ by spectral
calculus.  Its closed domain is exactly
$V_0\operatorname{Ran}S_0^{1/2}
 =V_0\operatorname{Dom}e^{-G_0/2}$, because
$1+e^{-G_0}=S_0^{-1}$.  The hypotheses exclude both endpoint
eigenspaces and give the asserted polar decomposition.

For completeness, the vacuum one-particle vectors are
$B(\iota f)\Omega=A_0f$, and their adjoints create $A_0cf$.
Normal ordering products of these fields by the CAR gives the
antisymmetric products of the $A_0f$ as vacuum vectors, after
subtraction of lower contractions.  Their span is dense on
each finite-particle sector, proving cyclicity.  The adjoint of
such a Wick-ordered product reverses the factors and conjugates
their test vectors.  This follows inductively from the CAR,
since every subtracted contraction is conjugated with its two
arguments interchanged.  Hence the antilinear adjoint map on
the resulting $n$-particle vectors is
\[
 \xi_1\wedge\cdots\wedge\xi_n
       \longmapsto s_0\xi_n\wedge\cdots\wedge s_0\xi_1 .
\]
Its closure on Fock space is the direct sum of the closed
antilinear operators so obtained: finite wedges of vectors in
$\operatorname{Dom}s_0$ are a core, as follows by cutting off
the spectral variables of $\delta_0$ on compact subintervals
of $(0,\infty)$ and then using algebraic tensor density.
The resulting adjoint map is a densely defined closed
involution, and agrees on the polynomial algebra with
$A\Omega\mapsto A^*\Omega$.

One may see separation directly by using the symplectic
complement on the one-particle space, or by the following
closure argument.  If a bounded algebra element annihilates
$\Omega$, approximate it strongly together with its adjoint by
uniformly bounded polynomials in the fields, using the
strong-$*$ density theorem.  Closedness of the adjoint map
implies that its adjoint also annihilates $\Omega$.  Applying
the same statement to products with polynomial operators shows
that it annihilates the dense cyclic subspace and is zero.
The same approximation identifies the closed adjoint map with
the Tomita operator of the von Neumann algebra.

Reversal of $n$ factors gives the sign
$(-1)^{n(n-1)/2}$.  Taking the polar decomposition sector by
sector proves \eqref{eq:majorana_fock_tomita}.  Finally
\[
 (-1)^{n(n-1)/2}(-i)^n
      =\begin{cases}1,&n\ \hbox{even},\\-i,&n\ \hbox{odd},
        \end{cases}
\]
which is the eigenvalue of the stated Klein twist on the
$n$-particle sector.
\end{proof}

\begin{lemma}[Standardness of the two half-spaces]
\label{lem:majorana_standardness}
Both $P_k\iota_R$ on the lattice and $P\iota_R$ in the continuum
have dense range in the corresponding positive-energy space.
Their compressed covariances and their complementary
covariances have zero kernel.
\end{lemma}

\begin{proof}
The zero-kernel statements on the right follow immediately
from \eqref{eq:ising_compressed_covariance} and
\eqref{eq:majorana_wedge_covariance}: both scalar Fermi
functions take values strictly between zero and one at every
finite real argument.  The statement concerns eigenvectors,
not a gap from $0$ or $1$ in the spectrum.

In either realization let $T_{\mathrm{ref}}$ denote the spatial
reflection followed by $\sigma_x$.  Directly from the
coefficients,
\[
 T_{\mathrm{ref}}H T_{\mathrm{ref}}=-H,\qquad
 T_{\mathrm{ref}}P_0T_{\mathrm{ref}}=1-P_0,
\]
with $(H,P_0)=(H_k,P_k)$ or $(H_D,P)$.  Thus the left
compression, in the reflected coordinates, is $1-S_0$.
A positive-energy vector orthogonal to
$\operatorname{Ran}(P_0\iota_R)$ is supported on the left.
Writing it as $T_{\mathrm{ref}}\iota_R f$, its being in the
range of $P_0$ implies $(1-S_0)f=f$, hence $S_0f=0$ and
$f=0$.  This proves dense range in both cases.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:massive_majorana_wedge},
part \textup{(d)}: the modular group and conjugation]
Let
\[
 \cM_R=\{B(\iota_Rf):f\in\cH_R\}'' .
\]
By Lemmas~\ref{lem:majorana_standardness} and
\ref{lem:majorana_polarized_tomita}, the vacuum is cyclic and
separating for $\cM_R$.  The polar unitary $V_R$ of
$A=P\iota_R$ intertwines $K_R$ and $K_+$ by
\eqref{eq:majorana_halfline_intertwining} and the commutation
of $S_R$ with $K_R$.  Equation
\eqref{eq:majorana_wedge_covariance} gives $G_0=2\pi K_R$
in Lemma~\ref{lem:majorana_polarized_tomita}.  In particular
\[
 \delta_R=V_Re^{-2\pi K_R}V_R^*=e^{-2\pi K_+}.
\]
Its square-root domain is
$\operatorname{Dom}e^{-\pi K_+}$; this is not in general all
of $\cH_+$.  Second quantisation proves the first equality in
\eqref{eq:majorana_geometric_modular_group}.

To compute the antiunitary, put
$\tau=\sigma_x\mathcal R c|_{\cH_+}$.
The relations $cH_Dc=-H_D$ and
$\sigma_x\mathcal R H_D\mathcal R\sigma_x=-H_D$ show that
$\tau$ preserves the positive-energy space.  It is an
antiunitary involution.  By
\eqref{eq:majorana_rapidity_pct_phase}, the antiunitary
$-i\tau$ is minus scalar conjugation in rapidity space.
Consequently \eqref{eq:majorana_lower_strip_value} says
\[
 (-i\tau)e^{-\pi K_+}Af=A(cf).
\]
The identity extends from test functions to all $f\in\cH_R$
by the boundedness established in the strip argument.
The vectors $Af$ constitute the one-particle Tomita domain
by Lemma~\ref{lem:majorana_polarized_tomita}.  Uniqueness of
polar decomposition therefore gives $j_R=-i\tau$.
The last formula in that lemma yields precisely
\eqref{eq:majorana_geometric_conjugation}.  In particular
omitting the one-particle phase before antisymmetric second
quantisation would not give the displayed Klein twist.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:massive_majorana_wedge},
part \textup{(d)}: geometric identification and time slice]
We specify the spacetime field in the vacuum representation,
rather than identifying an abstract modular group with a boost
by its spectrum.  For
$F\in C_c^\infty(\R^{1+1};\C^2)$ define its time-zero data and
field by
\begin{equation}
 {\cal E}F=\int_{\R}e^{itH_D}F(t,\cdot)\,dt,\qquad
 \Psi(F)=B({\cal E}F).
 \label{eq:majorana_spacetime_field}
\end{equation}
The integral is a Hilbert-space integral; $c$ commutes with
$e^{itH_D}$ as an antilinear operator.  This is the free real
Dirac, or two-component Majorana, field with the time evolution
appropriate to linear CAR generators.  Its spacetime
translations on the positive-energy space are
\[
 U_1(t,y)=e^{itH_D-iyp}|_{\cH_+}.
\]
The positive mass shell and the boost transformation follow
from Lemma~\ref{lem:majorana_mass_shell}.  More explicitly,
in rapidity space the translations multiply by
$e^{im(t\ch\theta-y\sh\theta)}$, and the boost shifts
$\theta$ to $\theta-s$.  These satisfy
\[
 U_1(\Lambda(s))U_1(t,y)U_1(\Lambda(s))^*
                  =U_1(\Lambda(s)(t,y)).
\]
The spinor transformation can also be read off without a
spectral identification of the representation:
$w(\theta-s)=e^{-s\sigma_x/2}w(\theta)$.
Substitution into the Fourier integral in
\eqref{eq:majorana_spacetime_field} shows that the transformed
test spinor is
\[
 F_s(t,x)=e^{-s\sigma_x/2}
                    F(\Lambda(-s)(t,x)).
\]
Indeed the mass-shell pairing of $F_s$ with $w(\theta)^*$
is that of $F$ with $w(\theta-s)^*$.  The same identity on
the conjugate component follows by reality.  Consequently
$U(\Lambda(s))=\Gamma_{\mathrm a}(e^{isK_+})$ acts
geometrically on the field algebra.  Similarly
$\sigma_x\mathcal R c$ on time-zero data gives the
antiunitary spacetime reflection with test-spinor action
$F(t,x)\mapsto\sigma_x\overline{F(-t,-x)}$.
This identifies $\Theta$ in
\eqref{eq:majorana_geometric_conjugation} as the PCT
antiunitary in the present spinor convention.

Let $\cM(W_R)$ be the von Neumann algebra generated by the
fields \eqref{eq:majorana_spacetime_field} with support in
$W_R$.  The Dirac evolution has propagation speed at most one.
For example the local norm conservation equation for the
first-order evolution has flux bounded in absolute value by
the local norm density, since $\|\sigma_x\|=1$; integrating
over a truncated light cone proves the support assertion for
smooth data, and density gives the Hilbert-space version.
Thus for $F$ supported in $W_R$, every term in the integral
defining ${\cal E}F$ has support in the positive half-line at
time zero.  Hence $\cM(W_R)\subset\cM_R$.

Conversely let $f\in C_c^\infty(\R_+;\C^2)$ and choose a real
smooth function $\chi$ of integral one, supported in $(-1,1)$.
For sufficiently small $\eta>0$,
\[
 F_\eta(t,x)=\eta^{-1}\chi(t/\eta)f(x)
\]
has support in $W_R$.  Strong continuity of the Dirac evolution
gives ${\cal E}F_\eta\to\iota_Rf$ in $\cH$.  The CAR norm bound
$\|B(g)\|\leq\|g\|$ and density of the test functions imply
$\cM_R\subset\cM(W_R)$.  We have proved the time-slice equality
\begin{equation}
 \cM(W_R)=\cM_R .
 \label{eq:majorana_wedge_time_slice}
\end{equation}
Together with the preceding modular calculation this proves the
second equality of
\eqref{eq:majorana_geometric_modular_group} and completes the
geometric identification.  The Klein twist is appropriate to
the graded-local \emph{field} algebra, not to a replacement of
it by its even observable subalgebra.
\end{proof}

It remains to prove that the physical antiunitaries, rather than
only the positive powers of their modular operators, converge.
This requires the complementary-block information in
Lemma~\ref{lem:ising_exact_covariance}.

\begin{lemma}[Physical lattice modular conjugation]
\label{lem:majorana_lattice_conjugation}
In the lattice vacuum representation on the antisymmetric Fock
space over $P_k\cH_{\mathrm{lat}}$, put
$K_{k,+}=L_k|_{P_k\cH_{\mathrm{lat}}}$ and
$\tau_k=T_{\mathrm{lat}}c|_{P_k\cH_{\mathrm{lat}}}$.
The modular objects of the right half-row algebra are
\begin{align}
 \Delta_{R,k}^{it}
     &=\Gamma_{\mathrm a}(e^{-4itK(k')K_{k,+}}),
 \label{eq:majorana_lattice_modular_group}\\
 J_{R,k}&=\frac{1+i(-1)^N}{1+i}\,
                       \Gamma_{\mathrm a}(\tau_k).
 \label{eq:majorana_lattice_modular_conjugation}
\end{align}
\end{lemma}

\begin{proof}
Write $A_k=P_k\iota_R$, $S_k=A_k^*A_k$ and
$b_k=2K(k')$.  Lemma~\ref{lem:majorana_standardness} applies.
The reduction of $P_k$ by $L_k$ and the absence of a bond
across the cut give
\[
 e^{isK_{k,+}}A_k=A_ke^{isL_{R,k}}.
\]
The polar unitary of $A_k$ therefore intertwines the two
self-adjoint generators.  By
\eqref{eq:ising_compressed_covariance} the signed logarithm of
$S_k(1-S_k)^{-1}$ is $2b_kL_{R,k}$.  This proves
\eqref{eq:majorana_lattice_modular_group} by
Lemma~\ref{lem:majorana_polarized_tomita}.

For the conjugation, $T_{\mathrm{lat}}P_kT_{\mathrm{lat}}=1-P_k$
and $cP_kc=1-P_k$, so $\tau_k$ is an antiunitary involution on
the positive-energy space.  From
\eqref{eq:ising_D_LR} and its adjoint,
\begin{equation}
 A_k^*P_kT_{\mathrm{lat}}\iota_R
        =\frac{i}{2}\bigl(\ch(b_kL_{R,k})\bigr)^{-1}.
 \label{eq:majorana_lattice_phase_block}
\end{equation}
The bounded scalar identity
\[
 (1+e^{-2x})^{-1}e^{-x}=(2\ch x)^{-1}
\]
shows, first on bounded spectral subspaces of $L_{R,k}$, that
\[
 P_kT_{\mathrm{lat}}\iota_R
                =i A_ke^{-b_kL_{R,k}} .
\]
Indeed the two sides have the same image under $A_k^*$ by
\eqref{eq:majorana_lattice_phase_block}, and $A_k^*$ is
injective.  The product on the right has a bounded extension
to all of the half-row space, since
$e^{-2b_kL_{R,k}}S_k=1-S_k$ as spectral forms.
For a vector $f$ in a bounded spectral subspace, using
$cL_{R,k}c=-L_{R,k}$ now gives
\begin{align*}
 (-i\tau_k)e^{-b_kK_{k,+}}A_kf
   &=-iP_kT_{\mathrm{lat}}\iota_R
                    e^{b_kL_{R,k}}cf\\
   &=A_kcf .
\end{align*}
Both sides extend boundedly as functions of $f$, by the same
spectral-form identity.  This is the defining Tomita relation
on $\operatorname{Ran}A_k$.  Thus the one-particle modular
conjugation is $-i\tau_k$, and
Lemma~\ref{lem:majorana_polarized_tomita} gives
\eqref{eq:majorana_lattice_modular_conjugation}.  In particular
the phase is fixed by the off-diagonal row polarization; it
would not be determined by the right-right Gibbs eigenvalues.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:massive_majorana_wedge},
part \textup{(e)}: verification of (IV)]
We give a precise common-space formulation.  Regard the
polarized lattice Fock spaces and the continuum polarized Fock
space as subspaces of the antisymmetric Fock space over $\cH$,
using the one-particle isometries
\[
 I_a=E_a|_{P_{k(a)}\cH_{\mathrm{lat}}},\qquad
 I:\cH_+\hookrightarrow\cH .
\]
Let $\mathbb I_a=\Gamma_{\mathrm a}(I_a)$ and
$\mathbb I=\Gamma_{\mathrm a}(I)$.  The assertion
\eqref{eq:majorana_modular_data_limit} means
\begin{align}
 \mathbb I_a\Delta_{R,a}^{it}\mathbb I_a^*
      &\longrightarrow
           \mathbb I\Delta_{W_R}^{it}\mathbb I^*,
 \label{eq:majorana_embedded_modular_group}\\
 \mathbb I_aJ_{R,a}\mathbb I_a^*
      &\longrightarrow \mathbb I J_R\mathbb I^* .
 \label{eq:majorana_embedded_modular_conjugation}
\end{align}
These are embedded operators, zero on the orthogonal
complements of the corresponding Fock subspaces; the second
line consists of bounded antilinear operators.  On the vacuum
sector the embeddings preserve the vacuum.  This formulation
does not require a noncanonical choice of unitaries between the
varying positive-energy subspaces.

For the modular group, strong-resolvent convergence in
Lemma~\ref{lem:majorana_joint_scaling} implies strong
convergence of the unitary groups, uniformly for the group
parameter in compact sets \cite{ReedSimon1}.  Together with
$g_a\to2\pi$ and the commuting polarization projections it gives
\[
 E_ae^{-itg_aK_a}P_{k(a)}E_a^*
             \longrightarrow e^{-2\pi itK}P
\]
strongly, locally uniformly in $t$.  On the initial and final
polarized spaces these are exactly the embedded one-particle
modular unitaries of
\eqref{eq:majorana_lattice_modular_group} and
\eqref{eq:majorana_geometric_modular_group}.
Taking finite antisymmetric tensor powers preserves this
convergence by the telescoping tensor-product identity and
the uniform norm bound one.  Finite-particle vectors are dense,
so a particle-number cutoff proves
\eqref{eq:majorana_embedded_modular_group} with the claimed
local uniformity.

For the antiunitaries the cell geometry gives the exact
identity
\[
 E_aT_{\mathrm{lat}}c
         =\sigma_x\mathcal R c\,E_a .
\]
Consequently the embedded one-particle antiunitaries, with
their initial projections included, satisfy
\begin{equation}
 I_a\tau_{k(a)}I_a^*
       =\sigma_x\mathcal R c\,E_aP_{k(a)}E_a^*
       \longrightarrow \sigma_x\mathcal R c\,P
       =I\tau I^*
 \label{eq:majorana_one_particle_J_limit}
\end{equation}
strongly.  This is a convergence of the actual reflected
polarizations, not a consequence of strong-resolvent convergence
of the logarithms alone.  On a simple antisymmetric tensor the
antilinear tensor power applies the antiunitary to every factor;
the same telescoping norm estimate applies.  Passing first to
each finite-particle sector and then using the uniform norm
bound gives convergence of the antiunitary second
quantisations with their support projections.  The Klein
operator $Z$ is the same bounded function of particle parity
in every embedded space and commutes with the embeddings.
Equations \eqref{eq:majorana_lattice_modular_conjugation} and
\eqref{eq:majorana_geometric_conjugation} now prove
\eqref{eq:majorana_embedded_modular_conjugation}.  This completes
the proof of the theorem.
\end{proof}

\begin{remark}[What has and has not been identified]
\label{rem:ising_majorana_identification_scope}
The positive operator in
\eqref{eq:ising_positive_generator} determines the normal
subcritical boundary Gibbs density.  The signed operator in
\eqref{eq:ising_signed_corner}, together with the full-row
polarization, determines the scaling limit of the standard
modular data.  The distinction is substantive: replacing the
signed operator by its absolute value before scaling would
discard the two-sided boost spectrum, and specifying only its
positive eigenvalues would discard the phase information in
\eqref{eq:ising_D_LR}.  The geometric wedge statement further
uses the positive-energy mass shell, the actual action of
spacetime transformations, and the time-slice equality
\eqref{eq:majorana_wedge_time_slice}.  Abstract equivalence of
standard forms, or a quasifree scaling limit without these
additional identifications, supplies none of these geometric
facts.

For another corner network, including a realization obtained
by a Hamiltonian limit as in
Theorems~\ref{thm:ctm_exists} and~\ref{thm:agreement}, the
coefficient-matching hypothesis stated at the beginning of
this section remains to be verified for that network.  No
equality of its microscopic weights with the isotropic Ising
weights is asserted here.  Likewise the scaling
$k(a)=e^{-ma}$ fixes the mass by the diagonal-row Dirac
coefficients; relating it to a different bare lattice mass
convention, such as \eqref{eq:mass_lat}, requires the
corresponding length and velocity calibration.

There is no assertion of critical infinite-volume Gibbs
normality; Remark~\ref{rem:ising_critical_non_normality} gives
the contrary obstruction.  Nor have we reconstructed all
Euclidean Schwinger functions from quadrant partition
functions, established a full Osterwalder--Schrader
reconstruction \cite{OS73} for a family of lattice spin
observables, or identified scaling limits of Ising order and
disorder fields.  The spacetime algebra used here is the
explicit free Majorana field algebra
\eqref{eq:majorana_spacetime_field}.  The results concern its
quasifree vacuum, its right wedge, and the specified
face-centred fermionic boundary state.
\end{remark}
```
