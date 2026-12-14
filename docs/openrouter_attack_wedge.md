# OpenRouter batch attack pass (Rindler wedge)

model: openai/gpt-6.3-astra-20261211
batch: batch-1797256266-CHij1zo7V4omtqYvSHOC

## Reasoning trace

```
**Crafting a rigorous solution**

I'm thinking about how to create a thorough approach related to lattice signs and projections. I need to ensure that I properly check the details as I parse through the information.
```

## Attack

# Verdict

**The Rindler-wedge claim is closable, but on the signed near-critical Ising–Majorana route, not as a consequence of the positive-corner theorems already in the manuscript.** There is a fairly short rigorous route in \(1+1\) dimensions which does not require Osterwalder–Schrader reconstruction. It requires keeping the full-row vacuum polarization, identifying its continuum limit, and proving that the limiting half-row CAR algebra is the geometric wedge algebra.

In fact, the signed route admits two substantially independent proofs of the crucial covariance identity:

1. An **integrable lattice proof**, using the full-row polarization and the signed corner eigenfunctions, followed by strong-resolvent convergence.
2. A **continuum proof**, using the positive-energy massive Majorana representation and analytic continuation in rapidity.

The second proof is particularly valuable because it checks the sign and the \(2\pi\) normalization independently of the corner-transfer-matrix conventions.

There is one qualification concerning what can be certified from the supplied material: the actual matrix entries of \(L_{R,k}\) and the Fourier symbol of \(P_k\) in `docs/openrouter_attack.md` have not been supplied. I therefore give below an explicit coefficient-level version of the theorem, including a proof of the lattice covariance identity in that convention. Checking that the manuscript's operators are precisely these, or related to them by a specified unitary and scalar normalization, remains necessary.

## Feasibility table

| Route | Verdict | Decisive issue |
|---|---|---|
| Signed near-critical Ising corner and full-row polarization | **Provable with current tools** | Verify the lattice symbol, corner coefficients and normalization. |
| Continuum Majorana reconstruction from equal-time Cauchy data | **Provable with current tools** | Establish the positive-energy polarization and the time-slice identification. |
| Physical-coordinate multiplication limit, as abstract modular data | **Provable with current tools**, subject to spectral multiplicity | A signed multiplication operator can be unitarily equivalent to the boost generator. |
| Physical-coordinate multiplication limit, with \(Y\) interpreted as physical position | **False as stated** | Its covariance is ultralocal, whereas the relativistic vacuum covariance is not. |
| Existing gapped/discrete XX corner construction | **False as a direct geometric identification** | The proved criterion supplies neither a relativistic vacuum polarization nor geometric localization. In the discrete case there is also a spectral obstruction. |
| Modified critical/dimerized XX construction | **Plausible, and potentially provable**, with a new scaling theorem | Must construct the appropriate relativistic polarization and identify the field content. |
| Full Euclidean reconstruction | **Unnecessary for this target** | Needed for a stronger claim about the Euclidean model and its Schwinger functions, not for this equal-time free-field theorem. |

---

# 1. Fix the target and its conventions first

The following conventions remove a potentially consequential ambiguity in Theorem B.

Work in \(1+1\)-dimensional Minkowski space, in units \(c=\hbar=1\), with

\[
W_R=\{(t,x):x>|t|\}.
\]

Let

\[
\mathcal H=L^2(\mathbb R,dx;\mathbb C^2),
\qquad
\mathcal H_R=L^2(\mathbb R_+,dx;\mathbb C^2),
\]

and let \(c\) denote componentwise complex conjugation. Put

\[
p=-i\partial_x,\qquad
H_D=\sigma_xp+m\sigma_y,\qquad m>0.
\]

The vacuum polarization will be

\[
P=\mathbf 1_{(0,\infty)}(H_D).
\]

In particular,

\[
cH_Dc=-H_D,\qquad cPc=1-P.
\]

Use **linear** self-dual CAR generators satisfying

\[
B(f)^*=B(cf),
\qquad
\{B(f)^*,B(g)\}=\langle f,g\rangle,
\]

with vacuum two-point function

\[
\omega_0(B(f)^*B(g))=\langle f,Pg\rangle.
\]

Define the full one-particle boost generator by

\[
K=\frac12(XH_D+H_DX)
 =-i\sigma_x\left(x\partial_x+\frac12\right)
   +mx\sigma_y.
\]

The boost convention is

\[
\Lambda(s)(t,x)
=(t\cosh s+x\sinh s,\,
  x\cosh s+t\sinh s),
\]

and on the positive-energy one-particle space

\[
U_1(\Lambda(s))=e^{isK_+},
\qquad K_+=K|_{P\mathcal H}.
\]

Then the target is

\[
\boxed{
\Delta_{W_R}^{it}
 =
 \Gamma_{\!a}(e^{-2\pi itK_+})
 =
 U(\Lambda(-2\pi t)).
}
\]

Here \(\Gamma_{\!a}\) denotes fermionic second quantization.

Writing \(\iota_R:\mathcal H_R\to\mathcal H\) for extension by zero, the corresponding half-line covariance is

\[
\boxed{
S_R=\iota_R^*P\iota_R
   =(1+e^{-2\pi K_R})^{-1}.
}
\]

These two boxed formulas have consistent signs. Indeed, with the covariance convention just chosen,

\[
\delta_R=(1-S_R)S_R^{-1}
         =e^{-2\pi K_R}.
\]

If the manuscript instead calls the **occupation-number covariance** \(S_R\), the sign in the Fermi function can be reversed. One must change the modular formula accordingly, not merely change the sign in one equation.

This is especially important when comparing to the manuscript's

\[
C_\beta=(1+e^{\beta A_h})^{-1}.
\]

The signed Majorana covariance is not the same one-particle object as the occupation covariance of the positive corner modes.

---

# 2. Route I: the signed Ising corner — rigorous gap-check

**Verdict: provable with current tools.**

The strong-resolvent assertion in Theorem B is mathematically sound for the standard midpoint-weighted Ising–Majorana discretization. The \(1/2\) term is forced by symmetry, and there is no missing boundary condition at the apex.

The more delicate issue is the relation between the full-row polarization and the corner. That relation must be retained; the signed corner spectrum alone is insufficient.

## 2.1 A coefficient-level lattice model

Here is a concrete convention in which the entire argument can be carried out.

Let

\[
\mathcal H_a=\ell^2(\mathbb Z;\mathbb C^2),
\qquad
x_j=a(j-\tfrac12),
\qquad
k=e^{-ma}.
\]

Let \(T_\pm f_j=f_{j\pm1}\), and define

\[
D_a=\frac{1-kT_-}{a},
\qquad
H_a=
\begin{pmatrix}
0&-iD_a\\
iD_a^*&0
\end{pmatrix}.
\]

The full-row polarization is

\[
P_a=\mathbf 1_{(0,\infty)}(H_a).
\]

This is equivalent to using the same polarization for the dimensionless matrix \(aH_a\).

The dispersion relation is

\[
E_a(p)
 =
\frac{\sqrt{1+k^2-2k\cos(ap)}}{a}
 =
\sqrt{
\left(\frac{1-k}{a}\right)^2
+
\frac{4k}{a^2}\sin^2\left(\frac{ap}{2}\right)
}.
\]

Consequently,

\[
E_a(p)\longrightarrow \sqrt{p^2+m^2}.
\]

There is just one low-energy minimum in this Brillouin zone. In particular, this discretization does not introduce an unwanted second continuum species.

Define the signed full corner by

\[
L_a=\frac12(X_aH_a+H_aX_a).
\]

Writing \(f_j=(u_j,v_j)\), its entries are

\[
\begin{aligned}
(L_af)_{j,1}
 &=-i\left[
 (j-\tfrac12)v_j-k(j-1)v_{j-1}
 \right],\\
(L_af)_{j,2}
 &=i\left[
 (j-\tfrac12)u_j-kj u_{j+1}
 \right].
\end{aligned}
\tag{2.1}
\]

The bond crossing the origin has coefficient zero. Thus

\[
L_a=L_{L,a}\oplus L_{R,a}
\]

for the decomposition into \(j\leq0\) and \(j\geq1\).

**This is the first manuscript check.** If its \(L_{R,k}\) is twice (2.1), then its limiting generator is \(2K_R\), and the inverse-temperature coefficient multiplying it must be divided by two. If its convention interchanges the two components or reverses the spatial orientation, the corresponding fixed unitary should be displayed.

The choice \(k=e^{-ma}\) by itself does not determine these factors.

---

## 2.2 Self-adjointness on the lattice

For each fixed \(0<k<1\), the operator in (2.1) is essentially self-adjoint on finitely supported sequences.

There are several ways to establish this. A particularly useful one for the covariance calculation is to Fourier transform the full-row operator.

The dimensionless symbol of \(aH_a\) is

\[
h_k(\theta)=
\begin{pmatrix}
0&-i(1-ke^{-i\theta})\\
i(1-ke^{i\theta})&0
\end{pmatrix},
\]

with

\[
h_k(\theta)^2=E_k(\theta)^2\,1,
\qquad
E_k(\theta)\geq1-k>0.
\]

In the Fourier convention associated with \(x_j=a(j-\tfrac12)\), the corner becomes a symmetric first-order operator on the circle with principal coefficient \(h_k\).

Because that coefficient is invertible everywhere for \(k<1\), it is an elliptic symmetric first-order system on the compact circle. Its closure has domain \(H^1\) in the corresponding periodic trivialization, and trigonometric polynomials are a core.

It follows that:

- \(L_a\) is essentially self-adjoint on finite sequences;
- its two half-row restrictions are essentially self-adjoint;
- each half-row restriction has compact resolvent at fixed \(k<1\).

The last point is useful below, but it must not be confused with the spectral character of the continuum limit.

The ellipticity bound degenerates as \(k\uparrow1\). That is not a problem for the strong-resolvent proof because we will use a common continuum core, rather than a uniform lattice ellipticity estimate.

---

## 2.3 The continuum operator and the apex

On \(C_c^\infty(\mathbb R_+;\mathbb C^2)\), define

\[
K_R^{(0)}
 =
-i\sigma_x\left(x\partial_x+\frac12\right)
 +mx\sigma_y.
\]

The transformation

\[
(Wf)(y)=e^{y/2}f(e^y)
\]

is unitary from \(L^2(\mathbb R_+,dx;\mathbb C^2)\) to
\(L^2(\mathbb R,dy;\mathbb C^2)\), and gives

\[
WK_R^{(0)}W^{-1}
 =
-i\sigma_x\partial_y+me^y\sigma_y.
\tag{2.2}
\]

One can introduce a reference length in \(x=\ell e^y\) without changing the argument.

The operator on the right is essentially self-adjoint on compactly supported smooth spinors. Here is a direct deficiency-index argument.

Suppose

\[
\left(-i\sigma_x\partial_y+me^y\sigma_y\right)^*\psi
 =\pm i\psi.
\]

Local regularity gives \(\psi\in H^1_{\rm loc}\). Choose real cutoffs \(\chi_n\) converging pointwise to one, with compact support and

\[
\|\chi_n'\|_\infty\longrightarrow0.
\]

Symmetry of the differential expression on \(\chi_n\psi\), together with the deficiency equation, gives

\[
\|\chi_n\psi\|
\leq
\|\chi_n'\psi\|.
\]

The right-hand side tends to zero. Hence \(\psi=0\).

Therefore the closure \(K_R\) is self-adjoint, with domain

\[
D(K_R)
 =
W^{-1}
\left\{
g\in L^2:
g\in H^1_{\rm loc},\
-i\sigma_xg'+me^y\sigma_yg\in L^2
\right\}.
\]

**There is no adjustable self-adjoint boundary condition at \(x=0\).** Under the logarithmic transformation, the apex is at \(y=-\infty\), not a regular finite endpoint.

This settles one of the most important domain gaps in the proposed Theorem B.

The same argument works on the left half-line. On the full line the closure of the boost expression on

\[
C_c^\infty(\mathbb R\setminus\{0\};\mathbb C^2)
\]

is the direct sum \(K_L\oplus K_R\).

---

## 2.4 Strong-resolvent convergence and the \(1/2\) shift

Embed the lattice Hilbert spaces into the common continuum space by normalized piecewise constant interpolation,

\[
(J_af)(x)=a^{-1/2}f_j,
\qquad
a(j-1)<x<aj.
\]

Then

\[
J_aJ_a^*\longrightarrow1
\quad\text{strongly}.
\]

For a continuum test spinor \(f\), use sampled vectors

\[
f_j^{(a)}=a^{1/2}f(x_j).
\]

For \(f\in C_c^\infty(\mathbb R;\mathbb C^2)\),

\[
J_af^{(a)}\to f,
\qquad
J_aH_af^{(a)}\to H_Df.
\]

The first-order expansions are

\[
\frac{1-ke^{-a\partial_x}}a
 \to m+\partial_x,
\qquad
\frac{1-ke^{a\partial_x}}a
 \to m-\partial_x.
\]

For the right corner, take \(f\in C_c^\infty(\mathbb R_+;\mathbb C^2)\), and write \(x=x_j\). Its upper off-diagonal expression becomes

\[
\begin{aligned}
&(j-\tfrac12)v(x_j)-k(j-1)v(x_j-a)\\
&\qquad =
\frac xa v(x)
 -
e^{-ma}\left(\frac xa-\frac12\right)v(x-a)\\
&\qquad =
xv'(x)+mxv(x)+\frac12v(x)+O(a).
\end{aligned}
\]

Similarly,

\[
(j-\tfrac12)u(x_j)-kju(x_j+a)
 =
-xu'(x)+mxu(x)-\frac12u(x)+O(a).
\]

The estimates are uniform on compact supports.

Thus

\[
J_aL_{R,a}f^{(a)}
 \longrightarrow
\left[
-i\sigma_x\left(x\partial_x+\frac12\right)
 +mx\sigma_y
\right]f.
\]

Because the limiting test domains are cores, the standard graph-core criterion for strong-resolvent convergence gives

\[
\boxed{
H_a\xrightarrow{\rm s.r.}H_D,\qquad
L_{R,a}\xrightarrow{\rm s.r.}K_R.
}
\tag{2.3}
\]

Here and below the convergence is understood through the interpolation maps; equivalently, one can extend the embedded operators self-adjointly by zero on the orthogonal complements.

The \(1/2\) shift is not an adjustable renormalization. It also follows from the formal adjoint identity

\[
(x\partial_x)^*=-x\partial_x-1.
\]

The operator \(x\partial_x+\tfrac12\) is the skew-symmetric dilation generator on \(L^2(dx)\).

**Conclusion:** the strong-resolvent part of Theorem B is valid in this normalization.

---

## 2.5 Convergence of the vacuum polarization

Since \(H_D\) has spectrum

\[
(-\infty,-m]\cup[m,\infty),
\]

zero is not an eigenvalue or even a spectral point.

Strong-resolvent convergence therefore implies convergence of the positive spectral projections:

\[
J_aP_aJ_a^*\longrightarrow P
\quad\text{strongly}.
\tag{2.4}
\]

The half-row projections converge to the half-line projection, and for the chosen aligned cells they are compatible with the embeddings.

Consequently,

\[
\boxed{
S_{R,a}:=\iota_{R,a}^*P_a\iota_{R,a}
\ \longrightarrow\
S_R:=\iota_R^*P\iota_R
}
\tag{2.5}
\]

strongly in the embedded sense.

This is already a much stronger statement than convergence of corner eigenvalues: it identifies the **actual limiting quasifree state on localized test functions**.

The next question is whether this covariance is the required Fermi function of the signed boost.

---

# 3. The decisive lattice calculation: determine the Fermi function, not just commutation

**Verdict: provable for (2.1). This is the most useful new lemma to add if the paper wants an independent corner-based derivation of Bisognano–Wichmann.**

The identity

\[
[S_{R,a},L_{R,a}]=0
\]

is not sufficient. It determines a simultaneous eigenbasis but not the function relating the two operators.

For the normalization (2.1), the stronger exact identity is

\[
\boxed{
S_{R,a}
 =
\left(1+\exp[-4\mathbf K(k')L_{R,a}]\right)^{-1},
\qquad
k'=\sqrt{1-k^2},
}
\tag{3.1}
\]

where

\[
\mathbf K(q)=
\int_0^{\pi/2}\frac{d\alpha}
{\sqrt{1-q^2\sin^2\alpha}}
\]

is the complete elliptic integral.

In particular,

\[
4\mathbf K(k')\longrightarrow 2\pi
\quad (k\uparrow1).
\]

Below is a direct derivation for the displayed lattice convention. It avoids having to translate a many-body CTM spectrum into a signed one-particle covariance by inspection.

## 3.1 Prove strong commutation with the full-row polarization

Put

\[
s_k(\theta)=\frac{h_k(\theta)}{E_k(\theta)},
\qquad
P_k(\theta)=\frac{1+s_k(\theta)}2.
\]

In Fourier space, suppressing the scalar coordinate-offset term, the signed corner has the form

\[
L_a=ih_k\partial_\theta+\frac i2h_k'
       +\text{a scalar multiple of }h_k.
\]

The omitted term commutes with \(s_k\). The remaining commutator is

\[
[L_a,s_k]
 =
 ih_ks_k'+\frac i2[h_k',s_k].
\]

Since

\[
h_k=E_ks_k,\qquad s_k^2=1,
\]

one obtains

\[
[h_k',s_k]
 =
-2E_ks_ks_k',
\]

and hence

\[
[L_a,s_k]=0.
\]

The smooth multiplier \(s_k\) preserves the Fourier \(H^1\) domain, so this is an operator commutation relation, not merely a formal matrix identity.

It follows that \(P_a\) commutes with the resolvent of \(L_a\). Because the half-row projection reduces \(L_a\),

\[
S_{R,a}=\iota_{R,a}^*P_a\iota_{R,a}
\]

commutes with the resolvent of \(L_{R,a}\).

## 3.2 Compute the polarization of a corner eigenvector

Let \(f=(u_j,v_j)_{j\geq1}\) be an eigenvector of \(L_{R,a}\) with eigenvalue \(\lambda\).

Introduce the Hardy-space generating functions

\[
u(z)=\sum_{j\geq1}u_jz^{j-1},
\qquad
v(z)=\sum_{j\geq1}v_jz^{j-1}.
\]

The two eigenvalue equations become

\[
-i\sqrt{z(1-kz)}
 \,\partial_z\!\left(\sqrt{z(1-kz)}\,v\right)
 =\lambda u,
\]

\[
i\sqrt{z-k}
 \,\partial_z\!\left(\sqrt{z-k}\,u\right)
 =\lambda v.
\]

Set

\[
A(z)=\sqrt{z-k}\,u(z),
\qquad
B(z)=\sqrt{z(1-kz)}\,v(z),
\]

and introduce the elliptic coordinate

\[
w(z)=\int_k^z
\frac{dt}{\sqrt{(t-k)t(1-kt)}}.
\]

The equations reduce locally to the constant-coefficient system

\[
\frac{dA}{dw}=-i\lambda B,
\qquad
\frac{dB}{dw}=i\lambda A.
\]

Holomorphy of \(u\) at \(z=k\) requires \(A(k)=0\). Thus, up to a common constant,

\[
A=\sinh(\lambda w),\qquad
B=i\cosh(\lambda w).
\tag{3.2}
\]

This initial-value argument also shows that each corner eigenspace is at most one-dimensional.

On the unit circle, the transformed spinor \((A,B)\) has the same fiberwise norm as \((u,v)\) up to a common positive scalar factor. In the same transformed frame, the sign of the full-row Hamiltonian becomes \(\sigma_y\). This follows directly from

\[
E_k(z)^2=\frac{(z-k)(1-kz)}{z},
\qquad |z|=1.
\]

The positive and negative polarization components are therefore proportional to

\[
A-iB=e^{\lambda w},
\qquad
A+iB=-e^{-\lambda w}.
\]

On the unit circle,

\[
\operatorname{Re} w(z)=\mathbf K(k').
\]

For completeness, the differential \(dw\) is purely imaginary along the circle, and the constant real part can be evaluated at \(z=1\):

\[
\begin{aligned}
\operatorname{Re} w(1)
&=
\int_k^1\frac{dt}{\sqrt{(t-k)t(1-kt)}}\\
&=
\frac12\int_k^{1/k}
 \frac{dt}{\sqrt{(t-k)t(1-kt)}}\\
&=\mathbf K(k').
\end{aligned}
\]

The middle equality follows from \(t\mapsto1/t\).

We conclude that the polarization weights satisfy

\[
\frac{\|P_a\iota_{R,a}f\|^2}
     {\|(1-P_a)\iota_{R,a}f\|^2}
 =
e^{4\mathbf K(k')\lambda}.
\]

Because \(S_{R,a}\) commutes with \(L_{R,a}\), whose eigenspaces are simple,

\[
S_{R,a}f
 =
\frac{1}{1+e^{-4\mathbf K(k')\lambda}}f.
\]

The compact-resolvent eigenbasis establishes (3.1).

The elliptic-coordinate calculation requires consistent local choices of the square roots. The norm ratio is unchanged by their simultaneous continuation, so no global single-valued choice of \(w\) on the disk is being assumed.

## 3.3 Take the limit

Let

\[
b_a=4\mathbf K(\sqrt{1-e^{-2ma}}).
\]

Then \(b_a\to2\pi\), and (2.3) implies

\[
b_aL_{R,a}\xrightarrow{\rm s.r.}2\pi K_R.
\]

Bounded continuous functional calculus gives

\[
(1+e^{-b_aL_{R,a}})^{-1}
 \longrightarrow
(1+e^{-2\pi K_R})^{-1}
\]

strongly.

Combining this with the independently obtained polarization limit (2.5) yields

\[
\boxed{
\iota_R^*P\iota_R
 =
(1+e^{-2\pi K_R})^{-1}.
}
\tag{3.3}
\]

This proves the covariance assertion of Theorem B without invoking the continuum Bisognano–Wichmann theorem.

### What this establishes, and what it does not

It establishes that the limiting localized Gaussian state has exactly the required Fermi function of the differential boost generator.

It does **not yet**, solely by being a Fermi function, identify an ambient relativistic vacuum representation, a spacetime wedge algebra, or geometric PCT. Those require the next step.

### Relevant papers for the lattice route

1. **E. Lieb, T. Schultz, D. Mattis, “Two soluble models of an antiferromagnetic chain,” Annals of Physics 16 (1961).**  
   The underlying Jordan–Wigner and free-fermion diagonalization framework; useful for verifying the full-row symbol and the actual field multiplicity.

2. **I. Peschel, M. Kaulke, Ö. Legeza, “Density-matrix spectra for integrable models,” Annalen der Physik 8 (1999).**  
   Establishes the CTM/reduced-density-matrix spectral connection in integrable chains. A normalization and spectrum cross-check, not by itself a proof of localized covariance convergence.

3. **V. Eisler, G. Di Giulio, E. Tonni, I. Peschel, “Entanglement Hamiltonians for non-critical quantum chains,” Journal of Statistical Mechanics (2020).**  
   Particularly relevant for the half-chain corner Hamiltonians, their elliptic coefficients, and the comparison between lattice entanglement generators and continuum forms.

4. **H. Araki, “On quasifree states of CAR and Bogoliubov automorphisms,” Publications of the Research Institute for Mathematical Sciences 6 (1970/71).**  
   The correct framework for translating the signed covariance into quasifree representation and modular statements.

The direct generating-function argument above is meant to discharge the operator-identity issue rather than rely on the literature merely for eigenvalue formulas.

---

# 4. Route II: identify the continuum limit with the geometric Majorana wedge

**Verdict: provable with standard free-field tools. No full Euclidean reconstruction is needed.**

The most efficient way to complete Theorem B is to build the continuum field directly from \(H_D\) and \(P\).

This also provides an independent check of (3.3).

## 4.1 Positive-energy vacuum representation

Let

\[
\mathfrak h=P\mathcal H,
\qquad
\mathcal F=\mathcal F_a(\mathfrak h),
\]

with Fock vacuum \(\Omega\).

The self-dual Majorana representation is

\[
B(f)=a^*(Pf)+a(Pcf).
\]

Its vacuum two-point function is precisely

\[
\langle\Omega,B(f)^*B(g)\Omega\rangle
 =
\langle f,Pg\rangle.
\]

The translation representation is obtained from

\[
U_1(t,x)
 =
\left.e^{i(tH_D-xp)}\right|_{\mathfrak h}.
\]

On the positive-energy subspace,

\[
H_D=\sqrt{p^2+m^2},
\]

so the joint spectrum is the positive mass shell

\[
p^0=\sqrt{(p^1)^2+m^2}.
\]

Second quantization gives the spectrum condition and the relativistic Fock vacuum.

This is a crucial distinction:

> The spectrum condition belongs to the spacetime translation representation. It is not a positivity condition on the boost generator.

The boost generator necessarily has both signs.

## 4.2 Confirm that \(K\) is the Lorentz boost

On a common test domain,

\[
[K,H_D]=ip,
\qquad
[K,p]=iH_D.
\]

The first relation uses

\[
H_D^2=p^2+m^2.
\]

These relations agree with the boost convention fixed above.

Rather than deducing integration of the Lie algebra from formal commutators, one can explicitly write the action on solutions of the Majorana equation. For a solution \(\psi\),

\[
(U_1(\Lambda(s))\psi)(t,x)
 =
e^{s\sigma_x/2}
\psi(\Lambda(-s)(t,x)).
\]

At \(t=0\), differentiation in \(s\) yields

\[
\left.\frac{d}{ds}\right|_{s=0}
 U_1(\Lambda(s))f
 =
\frac12\sigma_x f+ixH_Df
 =
iKf.
\]

The spinor and coordinate transformations together produce the half-density term.

Thus this is the geometric boost, not simply an abstract generator with the same spectrum.

Moreover,

\[
[K,P]=0
\]

in the strong sense, and the boost group preserves the right and left Cauchy-data half-lines.

---

## 4.3 Prove right-half-line CAR = right-wedge field algebra

Define the equal-time algebra

\[
\mathcal M_R=
\{B(f):f\in C_c^\infty(\mathbb R_+;\mathbb C^2)\}''.
\]

Let \(\mathcal F(W_R)\) denote the spacetime field algebra generated by Majorana fields smeared with test spinors supported inside \(W_R\).

Then

\[
\boxed{\mathcal M_R=\mathcal F(W_R).}
\tag{4.1}
\]

This is a free-field time-slice statement, and it should be included explicitly in the manuscript.

**First inclusion.** For a spacetime test function supported in a compact subset of \(W_R\), finite propagation speed of the Dirac equation implies that its induced Cauchy datum at \(t=0\) is supported in \(x>0\). Indeed, the causal shadow of a point \((t,x)\in W_R\) on \(t=0\) lies in

\[
[x-|t|,x+|t|]\subset(0,\infty).
\]

Hence \(\mathcal F(W_R)\subset\mathcal M_R\).

**Reverse inclusion.** For a smooth compactly supported right-half-line datum, evolve it for a sufficiently small time interval. Its causal development over that interval remains inside \(W_R\). The standard time-cutoff construction for the Dirac equation produces a compactly supported spacetime source in that interval with the prescribed Cauchy datum. Equivalently, one can approximate the equal-time field by spacetime smearing concentrated near \(t=0\).

Thus \(\mathcal M_R\subset\mathcal F(W_R)\).

This identifies a spacetime wedge algebra, not merely a half-line algebra carrying a one-parameter automorphism group.

Graded locality follows from the CAR and causal propagation. Ordinary locality holds for the even observable subalgebra; the field algebra itself has twisted locality.

---

## 4.4 Cyclicity and separation directly from the covariance

Write

\[
T=P\iota_R:\mathcal H_R\to\mathfrak h.
\]

Then

\[
T^*T=S_R.
\]

From (3.3),

\[
\ker S_R=\ker(1-S_R)=\{0\}.
\]

This is the correct faithfulness condition. Neither \(S_R\) nor \(1-S_R\) is required to have a bounded inverse.

To see that \(T\) has dense range, introduce spatial reflection

\[
(Rf)(x)=f(-x),
\qquad
Q=\sigma_xR.
\]

It satisfies

\[
QH_DQ=-H_D,\qquad QPQ=1-P.
\]

It exchanges the right and left half-lines. Thus the left compression of \(P\) is unitarily equivalent to \(1-S_R\), and has no eigenvector at eigenvalue one.

If \(h\in P\mathcal H\) is orthogonal to \(P\iota_R\mathcal H_R\), then \(h\) is supported on the left. But \(Ph=h\), contradicting that absence of an eigenvector at one unless \(h=0\).

Therefore \(\overline{\operatorname{ran}T}=\mathfrak h\).

The polar decomposition

\[
T=VS_R^{1/2}
\tag{4.2}
\]

has a **unitary** polar part

\[
V:\mathcal H_R\longrightarrow\mathfrak h.
\]

Consider the real one-particle subspace

\[
\mathfrak k_R=
\overline{\{P\iota_R f:cf=f\}}^{\,\mathbb R}.
\]

The density just proved establishes

\[
\overline{\mathfrak k_R+i\mathfrak k_R}=\mathfrak h.
\]

For real \(f\), self-duality gives

\[
\|Tf\|^2=\frac12\|f\|^2.
\]

Thus the real range is closed. The absence of kernels of the two covariance operators gives

\[
\mathfrak k_R\cap i\mathfrak k_R=\{0\}.
\]

Consequently \(\mathfrak k_R\) is standard.

The standard-subspace CAR construction implies that \(\Omega\) is cyclic and separating for \(\mathcal M_R\).

This direct proof has an advantage over simply invoking Reeh–Schlieder: it also identifies the polar unitary needed to compare the manuscript's doubled quasifree realization with the physical Fock realization.

---

## 4.5 Compute the modular operator, including its domain

The one-particle Tomita operator is the closure of

\[
s_R(Tf)=Tcf.
\]

Because

\[
cS_Rc=1-S_R,
\]

the polar decomposition (4.2) yields

\[
j_R=VcV^*,
\]

and

\[
\delta_R
 =
V(1-S_R)S_R^{-1}V^*.
\tag{4.3}
\]

These are unbounded-operator identities obtained from spectral calculus.

For example,

\[
D(\delta_R^{1/2})
 =
V D\!\left(
 \left(\frac{1-S_R}{S_R}\right)^{1/2}
 \right).
\]

The Fermi-function identity gives

\[
\delta_R=Ve^{-2\pi K_R}V^*.
\]

The geometric boost intertwines the restriction map:

\[
e^{isK_+}T=Te^{isK_R}.
\]

Since \(S_R\) is a function of \(K_R\), the polar decomposition implies

\[
e^{isK_+}V=Ve^{isK_R}.
\]

It follows that

\[
\boxed{\delta_R=e^{-2\pi K_+}.}
\]

The one-particle logarithm is

\[
\log\delta_R=-2\pi K_+,
\qquad
D(\log\delta_R)=D(K_+).
\]

On fermionic Fock space,

\[
\boxed{
\Delta_{W_R}
 =
\Gamma_{\!a}(e^{-2\pi K_+}),
\qquad
\log\Delta_{W_R}
 =
-2\pi\,d\Gamma(K_+).
}
\]

The second-quantized generator is understood with its natural self-adjoint direct-sum domain, not merely on formal finite-particle expressions. The algebraic finite-particle space built from a one-particle core is a core.

Therefore

\[
\boxed{
\Delta_{W_R}^{it}
 =
U(\Lambda(-2\pi t)).
}
\]

This is exactly the desired modular-group assertion.

---

# 5. The modular conjugation: prove geometric PCT, not merely abstract conjugacy

The previous calculation established \(j_R=VcV^*\). But that formula by itself does not identify \(j_R\) as the physical wedge reflection.

There is a short explicit rapidity proof, which also checks the normalization independently of the lattice.

## 5.1 Rapidity representation

Write

\[
p=m\sinh\theta,\qquad
E=m\cosh\theta,
\]

and take

\[
u_0=\frac1{\sqrt2}
\begin{pmatrix}1\\i\end{pmatrix},
\qquad
\sigma_yu_0=u_0.
\]

With unitary Fourier-transform normalization, the map

\[
(\mathcal W Pf)(\theta)
 =
\sqrt m\,u_0^*e^{\theta\sigma_x/2}
 \widehat f(m\sinh\theta)
\tag{5.1}
\]

identifies \(P\mathcal H\) unitarily with \(L^2(\mathbb R,d\theta)\).

In this representation,

\[
\mathcal W K_+\mathcal W^{-1}=i\partial_\theta,
\]

so

\[
(\mathcal W e^{isK_+}\mathcal W^{-1}g)(\theta)
 =
g(\theta-s).
\]

The self-adjoint domain of \(K_+\) in this representation is \(H^1(\mathbb R,d\theta)\).

In particular, its spectrum is

\[
\sigma(K_+)=\mathbb R,
\]

purely absolutely continuous, of multiplicity one.

This fact will be decisive when comparing the other manuscript limits.

## 5.2 Half-line support supplies the analytic strip

For \(f\in C_c^\infty(\mathbb R_+;\mathbb C^2)\), the function in (5.1) continues analytically to

\[
-\pi<\operatorname{Im}\theta<0.
\]

Indeed, for \(0<\eta<\pi\),

\[
\operatorname{Im}\bigl(m\sinh(\theta-i\eta)\bigr)
 =
-m\cosh\theta\sin\eta<0,
\]

which is the damping direction for the Fourier transform of a right-supported datum.

The compact-support estimates, or the equivalent Hardy-strip characterization of \(e^{-\pi K_+}\), give

\[
P f\in D(e^{-\pi K_+}).
\]

At the lower boundary,

\[
\sinh(\theta-i\pi)=-\sinh\theta,
\qquad
e^{-i\pi\sigma_x/2}=-i\sigma_x.
\]

Hence

\[
\boxed{
e^{-\pi K_+}P f
 =
-iP\sigma_xRf,
\qquad
\operatorname{supp}f\subset\mathbb R_+.
}
\tag{5.2}
\]

The equality first holds for smooth compactly supported data and extends by closedness, since the right-hand side is bounded in the Cauchy-data norm.

This is the fundamental analytic-continuation identity. It explains why the modular **half-power** carries \(\pi\), and hence why the modular operator carries \(2\pi\).

## 5.3 Independent continuum proof of the covariance identity

Equation (5.2) immediately gives

\[
\|e^{-\pi K_+}Tf\|^2
 =
\langle f,(1-S_R)f\rangle.
\]

On the other hand, boost intertwining gives, in the sense of spectral measures,

\[
\|e^{-\pi K_+}Tf\|^2
 =
\int_{\mathbb R}e^{-2\pi\lambda}
\,d\langle f,S_RE_{K_R}(\lambda)f\rangle.
\]

Therefore

\[
e^{-2\pi K_R}S_R=1-S_R
\]

as a positive-operator form identity, equivalently

\[
\boxed{S_R=(1+e^{-2\pi K_R})^{-1}.}
\]

This is a second route to (3.3).

It is useful strategically:

- To prove a lattice corner origin of the exact Bisognano–Wichmann covariance, include the lattice calculation in Section 3.
- To prove only that the scaling limit is the relativistic vacuum wedge, the continuum argument suffices once the full-row polarization and geometric Cauchy dynamics have been identified.

There is no need to assume the desired covariance identity under either approach.

## 5.4 Identify \(J\) and the Klein twist

Define on the one-particle positive-energy space

\[
\theta_{\rm PCT}
 =
\sigma_xRc\big|_{P\mathcal H}.
\]

This is an antiunitary involution. Indeed, both \(c\) and \(\sigma_xR\) exchange the positive and negative polarization sectors, so their product preserves the positive-energy sector.

It implements spacetime inversion on the Majorana solution space, with the selected spinor convention.

From (5.2),

\[
(-i\theta_{\rm PCT})e^{-\pi K_+}Pf
 =
Pcf
\]

for right-supported \(f\). Comparison with the one-particle Tomita operator gives

\[
\boxed{j_R=-i\theta_{\rm PCT}.}
\]

At Fock level, fermionic Tomita conjugation reverses the order of the factors. Thus on the \(n\)-particle sector,

\[
J_{W_R}\big|_{\wedge^n\mathfrak h}
 =
(-1)^{n(n-1)/2}j_R^{\wedge n}.
\]

Let

\[
\Theta=\Gamma_{\!a}(\theta_{\rm PCT}),
\qquad
\Pi=(-1)^N,
\qquad
Z=\frac{1+i\Pi}{1+i}.
\]

Since

\[
(-1)^{n(n-1)/2}(-i)^n
 =
\begin{cases}
1,&n\text{ even},\\
-i,&n\text{ odd},
\end{cases}
\]

one obtains

\[
\boxed{J_{W_R}=Z\Theta.}
\]

With this convention,

\[
\mathcal F(W_R)'
 =
Z\mathcal F(W_L)Z^*.
\]

The alternative convention for the Klein transformation and corresponding PCT phase changes the displayed phases, not the geometric content.

This is why the target should say **Klein-twisted PCT on the field algebra**, rather than ordinary PCT without qualification.

### Relevant papers for the geometric route

1. **J. J. Bisognano, E. H. Wichmann, “On the duality condition for quantum fields,” Journal of Mathematical Physics 17 (1976).**  
   The foundational field-theoretic modular covariance and PCT result. It supplies the geometric precedent and normalization; the explicit rapidity argument above avoids any ambiguity about applying a particular axiomatic formulation to the \(1+1\)-dimensional Majorana case.

2. **R. Brunetti, D. Guido, R. Longo, “Modular localization and Wigner particles,” Reviews in Mathematical Physics 14 (2002).**  
   Provides the representation-theoretic construction of wedge standard subspaces from positive-energy Wigner representations. It explains why the boost and reflection determine the standard wedge subspace once the ambient relativistic representation has been identified.

3. **H. Baumgärtel, M. Jurke, F. Lledó, “Twisted duality of the CAR-Algebra,” Journal of Mathematical Physics 43 (2002).**  
   The relevant CAR standard-subspace and twisted-duality machinery. In particular, this is the right source for the field-algebra commutant and fermionic twist.

4. **H. Araki, “On quasifree states of CAR and Bogoliubov automorphisms” (1970/71).**  
   Supplies the self-dual polarization and quasifree machinery underlying the compression, standardness and modular calculations.

5. **P. D. Hislop, R. Longo, “Modular structure of the local algebras associated with the free massless scalar field theory,” Communications in Mathematical Physics 84 (1982).**  
   A useful comparison for explicit geometric modular structure, but **not** a direct proof of the massive Majorana wedge statement. The manuscript should not use it as though it were such a theorem.

---

# 6. Does strong convergence extend to the actual modular data?

There is a further strengthening available beyond convergence of the signed corner operators.

**Verdict: provable, provided the same full-row polarizations and aligned embeddings are used.**

The manuscript already has strong modular-group convergence in a common doubled Fock realization. The signed route can give the corresponding convergence in the physical vacuum realization, including modular conjugations.

For the lattice define

\[
T_a=P_a\iota_{R,a},
\qquad
T_a=V_aS_{R,a}^{1/2}.
\]

The exact lattice Fermi function implies

\[
\ker S_{R,a}=\ker(1-S_{R,a})=\{0\}.
\]

The lattice analogue of the reflection argument above gives density of the range of \(T_a\). Thus

\[
V_a:\mathcal H_{R,a}\to P_a\mathcal H_a
\]

is unitary.

After embedding the variable spaces into the common continuum space, \(V_a\) is regarded as a partial isometry, zero on the orthogonal complement of its initial space.

We know

\[
T_a\to T,\qquad S_{R,a}^{1/2}\to S_R^{1/2}
\]

strongly.

For vectors in the dense range of \(S_R^{1/2}\),

\[
\begin{aligned}
\|(V_a-V)S_R^{1/2}f\|
&\leq
\|S_R^{1/2}f-S_{R,a}^{1/2}f\|
+
\|T_af-Tf\|.
\end{aligned}
\]

The embedded initial projections are implicit here and converge strongly to the identity on the right half-line.

Hence

\[
V_a\to V
\]

strongly. Convergence of the initial and final projections also gives strong convergence of the adjoints.

The one-particle modular objects are

\[
\delta_a^{it}
 =
V_ae^{-itb_aL_{R,a}}V_a^*,
\qquad
j_a=V_acV_a^*.
\]

Therefore

\[
\delta_a^{it}\to e^{-2\pi itK_+},
\qquad
j_a\to j_R
\]

strongly in the embedded sense, with the first convergence locally uniform in \(t\).

Fermionic second quantization then yields convergence on finite-particle vectors and by uniform boundedness on the Fock spaces, using the induced embeddings.

This establishes a genuinely stronger statement:

> The modular group and modular conjugation of the localized lattice vacuum states converge to the geometric wedge modular objects.

It does not assert norm convergence of modular generators, nor strong convergence of the unbounded modular operators \(\Delta_a\) on every vector. Neither is necessary, and the latter would be an inappropriate formulation.

---

# 7. Route III: can the physical-coordinate multiplication limit give the same wedge?

This needs a two-part answer. A blanket spectral no-go would be incorrect.

## 7.1 As abstract modular data: yes, potentially exactly

**Verdict: provable with current tools, assuming the simple Lebesgue spectral multiplicity of the stated multiplication limit.**

Suppose that the manuscript's physical-coordinate limit is

\[
A_{\rm phys}=\mu Y
\quad\text{on}\quad
L^2(\mathbb R_+,dY),
\qquad \mu>0.
\]

Its doubled one-particle modular operator is

\[
\delta_{\rm phys}
 =
e^{-\beta\mu Y}\oplus e^{+\beta\mu Y}.
\]

Define

\[
G_{\rm phys}
 =
-\frac1{2\pi}\log\delta_{\rm phys}
 =
\frac{\beta\mu}{2\pi}
 \bigl(Y\oplus(-Y)\bigr).
\]

Then \(G_{\rm phys}\) has simple absolutely continuous spectrum on the whole real line.

But, by the rapidity calculation,

\[
K_+\simeq i\partial_\theta
\]

and a Fourier transform in rapidity makes \(K_+\) multiplication by a real spectral parameter.

Therefore

\[
\boxed{G_{\rm phys}\simeq K_+.}
\]

The equivalence can also be arranged simultaneously with the one-particle modular conjugations. Both conjugations exchange the positive and negative parts of the signed spectrum and square to one. Choose an intertwiner on the positive spectral subspace and extend it to the negative subspace by conjugation.

After fermionic second quantization, one gets an equivalence of standard quasifree modular pairs, including the cyclic vector.

Thus, subject to the stated multiplicity assumption, the physical-coordinate limit does not merely resemble the wedge modular spectrum. It can reproduce the entire **abstract** quasifree modular datum up to unitary equivalence.

This is an important positive result. It also explains why spectral coincidence is inadequate as a geometric test.

In particular, all positive masses in this \(1+1\)-dimensional single-species Majorana family have equivalent boost representations. The mass is encoded in the translation representation and localization structure, not in the boost spectrum alone.

## 7.2 As a geometric identification preserving physical position: no

**Verdict: false as stated; there is a rigorous spatial obstruction.**

Suppose \(Y\) is supposed to be the physical half-line position, and the identification is to preserve the localization of CAR test functions in subintervals.

The limiting modular generator commutes with every spatial multiplication projection:

\[
[G_{\rm phys},M_{\mathbf 1_I}]=0
\]

for every measurable interval \(I\subset\mathbb R_+\).

The same is true of the covariance. In particular, for disjointly supported test functions,

\[
\langle f,S_{\rm phys}g\rangle=0.
\tag{7.1}
\]

This remains true after arbitrary pointwise changes of the doubled spinor basis, and after a change of spatial coordinate preserving disjointness of supports.

The continuum Majorana wedge has neither property.

For a compactly supported smooth multiplier \(\chi\),

\[
[K_R,M_\chi]
 =
-i\sigma_x x\chi'(x).
\tag{7.2}
\]

This is nonzero for nonconstant \(\chi\). Thus the boost group does not preserve every equal-time interval localization.

There is also an independent state-level obstruction. The full-row positive-energy projection is

\[
P=\frac12
\left(
1+\frac{p\sigma_x+m\sigma_y}{\sqrt{p^2+m^2}}
\right).
\]

Its off-diagonal spatial kernel is nonzero. In particular, the mass component away from the diagonal is

\[
P(x,y)\big|_{\sigma_y}
 =
\frac{m}{2\pi}
 K_0(m|x-y|)\sigma_y,
\qquad x\neq y,
\tag{7.3}
\]

where \(K_0\) is the modified Bessel function.

The wedge compression retains this nonzero kernel for \(x,y>0\).

Consequently, one can choose disjointly supported right-half-line test spinors with

\[
\langle f,S_Rg\rangle\ne0,
\]

contradicting (7.1).

This proves a no-go for any localization-preserving identification of the corresponding quasifree Cauchy-data systems.

### What exactly is ruled out?

| Proposed identification | Result |
|---|---|
| Unitary equivalence of the signed one-particle modular generators | Possible |
| Equivalence of abstract quasifree modular pairs | Possible |
| Transport of an externally supplied relativistic net through a nonlocal unitary | Possible |
| Identification of the manuscript's \(Y\)-localized CAR generators with physical position-localized Majorana data | Impossible |
| Derivation of the mass and translation dynamics from the multiplication modular generator alone | Impossible |

A nonlocal spectral transform can turn multiplication in \(Y\) into the differential boost generator in \(x\). But then \(Y\) is a **boost spectral coordinate**, not the continuum physical position.

The manuscript should make this distinction explicit if it wants to extract any positive wedge-related conclusion from the multiplication limit.

### Relevant papers for this route

1. **H. Araki, W. Wyss, “Representations of canonical anticommutation relations,” Helvetica Physica Acta 37 (1964).**  
   The doubled quasifree representation and the correct interpretation of its two signed sectors.

2. **H. Araki, “On quasifree states of CAR and Bogoliubov automorphisms” (1970/71).**  
   Equivalence of quasifree structures under the relevant one-particle transformations.

3. **R. Brunetti, D. Guido, R. Longo, “Modular localization and Wigner particles” (2002).**  
   Explains the missing datum: localization in a positive-energy Poincaré representation is stronger than specifying one abstract standard subspace or its modular group.

4. **H.-J. Borchers, “The CPT-theorem in two-dimensional theories of local observables,” Communications in Mathematical Physics 143 (1992).**  
   Illustrates how positive-energy translations and wedge-algebra inclusions provide geometric modular relations. A single signed modular spectrum supplies none of these inclusion data.

The no-go itself follows directly from (7.1)–(7.3), rather than from an appeal to an abstract classification theorem.

---

# 8. Route IV: the XX Hamiltonian-limit network

## 8.1 What the existing theorem establishes

The criterion `eq:physical_corner_test` and its XX realization establish that a particular boundary network has the prescribed covariance or transfer operator.

That is a meaningful physical realization of the manuscript's positive corner.

It does not identify, without new analysis,

1. an ambient infinite-row ground-state polarization;
2. positive-energy translations with a relativistic mass shell;
3. a Cauchy-data localization map;
4. a relativistic wedge algebra;
5. its geometric PCT.

In particular, the adjective *physical* in “physical corner test” should not be read as already establishing the spacetime interpretation needed for Bisognano–Wichmann.

## 8.2 A genuine spectral obstruction in the discrete case

**Verdict: impossible as an abstract modular equivalence whenever the one-particle corner has pure point spectrum.**

Suppose the fixed-corner or Laguerre-limit generator \(A\) has a complete discrete eigenbasis. Then

\[
G=A\oplus(-\overline A)
\]

has pure point spectrum. The corresponding fermionic Fock modular generator

\[
d\Gamma(G)
\]

has a complete occupation-number eigenbasis.

By contrast, the massive Majorana wedge one-particle boost is unitarily equivalent to \(i\partial_\theta\), with purely absolutely continuous spectrum.

On the \(n\)-particle sector, \(n\geq1\), Fourier transformation in each rapidity variable gives a generator of the form

\[
\lambda_1+\cdots+\lambda_n
\]

on the antisymmetric subspace of \(L^2(\mathbb R^n)\).

Every level set

\[
\lambda_1+\cdots+\lambda_n=c
\]

has Lebesgue measure zero. Therefore these sectors have no boost eigenvectors.

In the physical Fock space, the vacuum supplies the only modular eigenvector up to scalar multiples.

Thus the two modular groups cannot be unitarily equivalent.

This proof works even if the additive group generated by the discrete corner eigenvalues is dense in \(\mathbb R\). Dense point spectrum is not absolutely continuous spectrum.

**The discrete Laguerre scaling limit is therefore excluded even at the abstract modular-data level.**

For a general positive \(A_h\) with a gap but without a pure-point assumption, the conclusion must be weaker. The gap already obstructs equivalence of the signed one-particle generators to the gapless boost, but a general many-body spectral no-go does not follow from the gap alone.

## 8.3 Is number conservation itself an obstruction?

No.

A conventional uniform nearest-neighbor XX Hamiltonian has a scalar dispersion of the form

\[
\epsilon(q)=h-2J\cos q.
\]

Around a generic Fermi crossing it has a linear, massless low-energy limit. Around a nondegenerate band edge it has a quadratic, nonrelativistic limit under the usual nontrivial scaling.

Neither is the desired massive relativistic Majorana model.

However, a staggered or dimerized number-conserving chain can have a two-band symbol such as

\[
h_a(q)=
\frac1a
\begin{pmatrix}
0&1-ke^{-iq}\\
1-ke^{iq}&0
\end{pmatrix}.
\]

For \(k=e^{-ma}\), it has exactly the massive relativistic scaling of Section 2 after a constant spinor rotation.

The important distinction is the interpretation of the modes:

- a complex number-conserving realization generally gives a charged Dirac field;
- a self-dual reality condition or an appropriate real-sector selection is necessary to obtain a single Majorana field.

Thus there is no universal theorem forbidding an XX network from having a massive relativistic scaling limit.

What is missing is a **specific construction and scaling theorem for the network in this manuscript**.

### Feasibility of a modified XX route

**Plausible but needs a named input: a local two-band Dirac scaling theorem for the full-row ground-state polarization, together with an exact identification of the boundary covariance as its half-row compression.**

The proposed attack would be:

1. Specify an \(a\)-dependent two-sublattice XX Hamiltonian whose band symbol has the desired Dirac scaling.
2. Prove that the relevant physical row state is its negative- or positive-band Fermi-sea polarization in a consistent CAR convention.
3. Show that the network corner covariance is the compression of that row polarization.
4. Retain the signed boundary generator rather than just its positive normal modes.
5. Establish the strong-resolvent and local covariance limits.
6. Apply the continuum argument of Sections 4–5, with the correct field multiplicity.

**Heuristic only:** a dimerized XX construction may be compatible with the desired nonnegative-weight network after appropriate gauge choices. This must be checked at the level of the actual transfer matrices and boundary conditions. The existence of a suitable two-band Hamiltonian does not prove that the existing network realizes its half-space vacuum covariance.

### Relevant papers for the XX route

1. **Lieb–Schultz–Mattis (1961), “Two soluble models of an antiferromagnetic chain.”**  
   Exact fermionization and the distinction between the XX and Ising-type fermionic symbols.

2. **I. Peschel, “On the reduced density matrix for a chain of free electrons,” Journal of Statistical Mechanics (2004), P06004.**  
   Correlation-matrix determination of reduced Gaussian states and the relation to commuting one-particle operators.

3. **I. Peschel, V. Eisler, “Reduced density matrices and entanglement entropy in free lattice models,” Journal of Physics A 42 (2009), 504003.**  
   The systematic Gaussian reduction framework; especially useful for separating energy dispersion from entanglement dispersion.

4. **V. Eisler, E. Tonni, I. Peschel, “On the continuum limit of the entanglement Hamiltonian,” Journal of Statistical Mechanics (2019).**  
   Shows the importance of the actual spatial kernel and scaling of hopping terms in obtaining geometric continuum generators.

5. **Eisler–Di Giulio–Tonni–Peschel (2020), “Entanglement Hamiltonians for non-critical quantum chains.”**  
   Relevant explicit massive-chain corner formulas and their comparison across different free lattice realizations.

---

# 9. What is the minimal additional structure?

The necessary structure depends on how strong a claim the manuscript wishes to make.

## 9.1 Hierarchy of claims

| Claim | Sufficient input |
|---|---|
| A quasifree modular group has a signed generator | Faithful self-dual covariance with \(cSc=1-S\). |
| The modular group is generated by a differential operator of boost form | Covariance identity with a self-adjoint \(K_R\). |
| The resulting standard pair is abstractly equivalent to a free Majorana wedge pair | Appropriate signed spectral multiplicity and compatible conjugation. |
| The limiting generators are the physical Cauchy-data fields of a massive relativistic vacuum | Full-row positive-energy Majorana polarization and a specified localization map. |
| The limit is the geometric right-wedge algebra with Bisognano–Wichmann modular data | Previous input plus finite propagation/time-slice identification and geometric reflection. |
| The original Euclidean lattice model reconstructs the complete relativistic spacetime theory | A substantially stronger Euclidean scaling and reconstruction theorem. |

## 9.2 Is positive energy enough?

No. Positive energy by itself does not identify the wedge localization or the field algebra.

## 9.3 Is the relativistic dispersion enough?

No. Even an exact mass-shell dispersion does not specify the polarization eigenvectors, the localization of the lattice modes, or their CAR reality structure.

Momentum-dependent nonlocal changes of basis can preserve the dispersion while changing the spatial localization and covariance kernel.

## 9.4 Must wedge duality be assumed?

No, not for the free Majorana theorem proposed here.

The standard real subspace, the geometric reflection, and the CAR twisted-duality theorem give

\[
\mathcal F(W_R)'
 =
Z\mathcal F(W_L)Z^*.
\]

Thus twisted wedge duality is a conclusion.

One should not assume ordinary untwisted duality for the fermionic field algebra.

## 9.5 Is Osterwalder–Schrader reconstruction necessary?

**No.**

The explicit scaling limit

\[
H_a\longrightarrow H_D,\qquad
P_a\longrightarrow \mathbf1_{(0,\infty)}(H_D)
\]

already gives a positive-energy relativistic free-field construction by canonical quantization of Cauchy data.

The time evolution, finite propagation speed, Poincaré representation, vacuum, and spacetime field net can be constructed directly.

Osterwalder–Schrader reconstruction would become relevant if the manuscript wished to prove that:

- the full Euclidean planar-Ising scaling limits exist as Schwinger functions;
- they satisfy reflection positivity and the other reconstruction hypotheses;
- the reconstructed theory is the same as the canonical Majorana theory;
- specific Euclidean lattice observables converge to particular local spacetime fields.

That is a different, stronger theorem.

The foundational references are K. Osterwalder and R. Schrader, **“Axioms for Euclidean Green's functions”** (1973) and **“Axioms for Euclidean Green's functions II”** (1975). The constructive Euclidean methods of Glimm–Jaffe and Guerra–Rosen–Simon are relevant to that broader route, not to the minimal free-field Cauchy-data identification here.

### The minimal new theorem

The manuscript needs one theorem establishing:

> **The signed corner and the compatible full-row vacuum polarization converge jointly, in a localization-preserving scaling, to the Cauchy-data boost and positive-energy polarization of the massive Majorana field, and the resulting half-line CAR representation is the right-wedge field representation.**

Once this has been proved, the modular assertions follow by explicit quasifree calculations or standard free-field modular theory.

The genuinely missing ingredient is therefore not an abstract modular theorem. It is a **joint geometric scaling theorem**.

---

# 10. Candidate manuscript theorem

I would formulate the following as the strengthened Theorem B.

## Theorem B′ — Near-critical Ising–Majorana corner scaling and geometric wedge modular data

Let \(m>0\), \(a\downarrow0\), and

\[
k(a)=e^{-ma}.
\]

Let

\[
\mathcal H_a=\ell^2(\mathbb Z;\mathbb C^2),
\qquad
\mathcal H_{R,a}=\ell^2(\mathbb N;\mathbb C^2)
\]

with componentwise conjugation \(c_a\), and let \(\iota_{R,a}\) be the canonical right-half-row inclusion.

Assume that the full-row self-dual CAR vacuum polarization of the lattice model and its signed right-corner operator are, after a specified localization-preserving spinor identification, given by

\[
P_a=\mathbf1_{(0,\infty)}(H_a),
\]

where

\[
H_a=
\frac1a
\begin{pmatrix}
0&-i(1-k(a)T_-)\\
i(1-k(a)T_+)&0
\end{pmatrix},
\]

and

\[
L_{R,a}
 =
\left.
\frac12(X_aH_a+H_aX_a)
\right|_{\mathcal H_{R,a}},
\qquad
(X_af)_j=a(j-\tfrac12)f_j.
\]

Let

\[
S_{R,a}=\iota_{R,a}^*P_a\iota_{R,a}.
\]

Use normalized piecewise constant embeddings with lattice cells \((a(j-1),aj)\).

Then:

### (a) Self-adjointness and scaling

The signed corner is essentially self-adjoint on finitely supported right-half-row spinors. The differential operator

\[
K_R^{(0)}
 =
-i\sigma_x\left(x\partial_x+\frac12\right)
 +mx\sigma_y
\]

is essentially self-adjoint on

\[
C_c^\infty(\mathbb R_+;\mathbb C^2).
\]

Writing \(K_R\) for its closure and

\[
H_D=-i\sigma_x\partial_x+m\sigma_y,
\qquad
D(H_D)=H^1(\mathbb R;\mathbb C^2),
\]

one has, in the embedded strong-resolvent sense,

\[
H_a\longrightarrow H_D,\qquad
L_{R,a}\longrightarrow K_R.
\]

### (b) Exact corner covariance and its continuum limit

For \(k'= \sqrt{1-k(a)^2}\),

\[
S_{R,a}
 =
\left(1+\exp[-4\mathbf K(k')L_{R,a}]\right)^{-1}.
\]

The full-row polarizations and right-half-row covariances converge strongly:

\[
P_a\longrightarrow
P:=\mathbf1_{(0,\infty)}(H_D),
\]

\[
S_{R,a}\longrightarrow
S_R=\iota_R^*P\iota_R
   =(1+e^{-2\pi K_R})^{-1}.
\]

In particular, the quasifree lattice states converge on compactly supported Cauchy-data CAR polynomials to the restriction of the massive Majorana vacuum.

### (c) Relativistic vacuum and wedge localization

On

\[
\mathcal F_a(P\mathcal H),
\qquad
\mathcal H=L^2(\mathbb R;\mathbb C^2),
\]

let

\[
B(f)=a^*(Pf)+a(Pcf).
\]

The canonical dynamics of \(H_D\) defines the positive-energy massive Majorana field with one-particle mass \(m\).

For

\[
W_R=\{(t,x):x>|t|\},
\]

the limiting half-line von Neumann algebra is the geometric wedge field algebra:

\[
\mathcal M_R
 :=
\{B(f):\operatorname{supp}f\subset\mathbb R_+\}''
 =
\mathcal F(W_R).
\]

The vacuum \(\Omega\) is cyclic and separating for \(\mathcal M_R\).

### (d) Bisognano–Wichmann modular data

Let

\[
K=\overline{\tfrac12(XH_D+H_DX)},
\qquad
K_+=K|_{P\mathcal H},
\]

where the closure may be taken on smooth compactly supported spinors away from the origin.

For boosts normalized by

\[
U_1(\Lambda(s))=e^{isK_+},
\]

the modular objects of \((\mathcal M_R,\Omega)\) satisfy

\[
\boxed{
\Delta_R^{it}
 =
\Gamma_{\!a}(e^{-2\pi itK_+})
 =
U(\Lambda(-2\pi t)),
}
\]

and

\[
\boxed{
J_R=Z\Theta,
}
\]

where

\[
\Theta=\Gamma_{\!a}(\sigma_xRc|_{P\mathcal H}),
\qquad
Z=\frac{1+i(-1)^N}{1+i}.
\]

Consequently,

\[
\mathcal M_R'
 =
Z\mathcal F(W_L)Z^*.
\]

### (e) Convergence of modular data

In the vacuum Fock realizations associated with \(P_a\) and \(P\), using the induced embeddings and the polar identifications of the localized one-particle spaces, the modular unitary groups converge strongly, locally uniformly in modular time:

\[
\Delta_{R,a}^{it}
 \longrightarrow
 \Delta_R^{it}.
\]

The modular conjugations likewise converge strongly in the embedded sense:

\[
J_{R,a}\longrightarrow J_R.
\]

No claim is made here about convergence in norm of the modular generators, nor about full Euclidean Schwinger-function reconstruction.

---

## 10.1 Which parts require genuinely new manuscript work?

| Part | Status | Required manuscript work |
|---|---|---|
| Identification of the manuscript's actual Ising row symbol and signed corner with the displayed operators | **Essential new verification** | Match coefficients, conjugation, spatial orientation and every scalar factor. |
| Self-adjointness of the lattice corner | Standard technique | Fourier ellipticity or an appropriate Jacobi-operator criterion. |
| Essential self-adjointness at the apex | Standard technique | Include the logarithmic-coordinate deficiency argument. |
| Joint strong-resolvent scaling | **New model-specific proof** | Core approximation and the \(m x\), \(1/2\) calculation. |
| Exact signed lattice covariance | **Principal model-specific lemma** | Prove (3.1), or cite an exact operator theorem whose conventions have been checked. |
| Polarization convergence | Standard spectral theory | Use the continuum gap at zero. |
| Positive-energy continuum construction | Standard free-field theory | State the Cauchy-data representation and verify the mass shell. |
| Half-line = geometric wedge | Standard, but indispensable | Prove the time-slice/finite-propagation identification. |
| Standardness and modular formula | Standard quasifree theory | Apply the covariance and polar-decomposition argument. |
| Geometric PCT and twist | Standard machinery with a useful explicit check | Include the rapidity-strip identity and fix the fermionic phase. |
| Strong convergence of \(J_a\) and physical modular groups | **Additional model-specific assembly** | Prove convergence of the polar identifications; this does not follow merely by taking logarithms of covariances. |

The exact lattice covariance lemma can be omitted from a **weaker** B′ if the claim is only that the limiting vacuum state and corner differential operator are those of the geometric Majorana wedge. The continuum rapidity proof then establishes their required relation. I would retain the lemma if the paper's central purpose is to derive the modular structure from the corner construction itself.

---

# 11. The precise scope of the resulting claim

There remains an important field-content distinction.

The theorem identifies the limiting **self-dual Majorana field algebra** and its vacuum modular data. It does not automatically identify:

- the complete scaling limit of the planar-Ising spin algebra;
- the scaling limits of order and disorder fields;
- the local observable net independently of the field construction;
- every Euclidean correlation function of the original lattice system.

Jordan–Wigner fermions, spin observables, even CAR observables, and the graded Majorana field net have different localization questions. The field-algebra conclusion does not settle them all.

A defensible abstract-level addition, once B′ is proved, would be:

> For a separate signed near-critical Ising–Majorana corner family, retaining the compatible full-row vacuum polarization, we establish a localization-preserving scaling limit to the massive \(1+1\)-dimensional Majorana vacuum. The limiting half-line algebra is the right-wedge field algebra, and its modular objects are the Lorentz boosts with Bisognano–Wichmann normalization and Klein-twisted PCT. This identification is not inferred from the positive boundary semigroup or from abstract modular spectral equivalence.

That last sentence protects the existing manuscript's most important conceptual distinction.

---

## Final verdict: is the wedge half similarly closable?

**Yes, on the signed near-critical Ising–Majorana route, the wedge half is comparably closable and arguably requires less new reconstruction machinery than the planar-Ising identification itself.** Once the actual full-row polarization and signed corner coefficients have been matched, the self-adjointness, strong-resolvent limit, positive-energy mass shell, time-slice identification, modular operator, and twisted PCT can all be established by explicit free-field arguments; the elliptic lattice calculation even provides an independent derivation of the \(2\pi\) factor. The unresolved manuscript-specific issue is the coefficient-level identification of that signed construction with the actual lattice model, not a missing general theorem in modular theory. By contrast, the existing positive XX corner and multiplication-coordinate limits do not by themselves close the geometric wedge claim: the discrete limit has a real spectral obstruction, while the continuous doubled multiplication limit can reproduce abstract wedge modular data but fails the physical localization test. The correct addition is therefore one joint signed-corner/full-row geometric scaling theorem of the form B′, with no claim of full Osterwalder–Schrader reconstruction.
