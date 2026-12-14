# OpenRouter batch attack pass

model: openai/gpt-6.3-astra-20261211
batch: batch-1797252503-p9AM41fClKxA83tIGb9p

## Attack

There is a fairly promising way to close **both** identifications, provided one makes two important choices that are not implicit in the stated manuscript:

* For the Ising model, use a **face-centred corner in the disordered phase**, with its boundary along a lattice diagonal. The centre and the choice of phase matter.
* For the relativistic limit, use the **near-critical scaling of the Ising Majorana operator**, retaining its two-component, signed one-particle operator before diagonalizing it into positive corner energies.

The second choice is particularly important. Diagonalizing a corner Hamiltonian and then taking a scaling limit in the resulting spectral coordinates need not preserve the spatial information needed to recognize a relativistic wedge.

I give below a constructive attack on these two choices. It includes a derivation of the corner covariance, a spectral calculation of its logarithm, and a candidate rigorous massive scaling-limit theorem. I also distinguish these results from what can be inferred from the manuscript's existing physical-coordinate limit alone.

One qualification about scope: the actual `.tex` file is not attached here. I therefore use the hypotheses on \(A_h\) in the question, and distinguish an identification for **some** \(A_h\) from an identification with any particular Jacobi matrix that might be fixed elsewhere in the manuscript.

---

# 1. Planar Ising Boltzmann corner

## 1.1. Feasibility verdict

**Provable with current tools, for a suitably specified corner and a suitable \(A_h\).**

The Ising corner is not obstructed by non-quasifreeness. On the contrary, in the appropriate boundary fermions its quasifreeness is exactly what one should exploit.

The main qualifications are:

1. The physical density operator is a normalized **product of four CTMs**, not generally a single CTM.
2. One must specify the location of the apex, the spin sector, and the boundary fermionization.
3. At criticality in infinite volume one should not expect a trace-class Gibbs density on an ordinary boundary vacuum Fock space.
4. Equality of CTM eigenvalues is weaker than equality of states in specified physical boundary coordinates.

I will address the fourth issue directly, rather than relying only on the known CTM spectrum.

---

## 1.2. The precise identification to aim for

Let the isotropic, zero-field, ferromagnetic square-lattice Ising model have dimensionless coupling

\[
\kappa=\frac{J}{k_{\rm B}T_{\rm Ising}},
\]

and suppose

\[
0<\kappa<\kappa_c,
\qquad
\sinh(2\kappa_c)=1.
\]

Define the elliptic modulus

\[
k=\sinh^2(2\kappa)\in(0,1),
\qquad
k'=\sqrt{1-k^2}.
\]

I use the modulus convention

\[
\mathbf K(k)
=
\int_0^{\pi/2}
\frac{d\theta}{\sqrt{1-k^2\sin^2\theta}}.
\]

The target positive corner Hamiltonian has one-particle energies

\[
\boxed{
\beta A_{\rm Ising}e_n
=
(2n+1)\epsilon(k)e_n,
\qquad
\epsilon(k)=
\pi\frac{\mathbf K(k')}{\mathbf K(k)},
\quad n=0,1,\ldots .
}
\]

Here \(\beta\) is the Gibbs parameter of the manuscript, **not** the physical inverse temperature of the planar Ising model. Only the product \(\beta A_{\rm Ising}\) is fixed by the corner state.

The identification sought is

\[
\boxed{
\rho_{\rm corner}
=
\frac{\Gamma(e^{-\beta A_{\rm Ising}})}
{\det(1+e^{-\beta A_{\rm Ising}})}.
}
\]

Equivalently, in the appropriate complex boundary fermions,

\[
\omega_{\rm corner}(b_n^*b_m)
=
\delta_{nm}
\frac{1}{1+e^{(2n+1)\epsilon(k)}},
\]

with vanishing anomalous covariance.

The important task is to construct the \(b_n\) from the physical Ising boundary spins.

---

# 1.3. Step 1 — Relate four genuine Boltzmann corners to a half-row state

Choose the apex at the centre of a square face. Draw the two lattice diagonals through that centre.

This divides the square lattice into four quadrants. The rays pass through boundary spin sites, but there is **no shared central spin**.

Take finite, reflection-symmetric quadrant approximants with free outer boundary conditions. Let \(Q_N\) be their Boltzmann corner matrix, with the spins on the two rays ordered from the apex outward.

Every matrix element of \(Q_N\) is a sum of nonnegative nearest-neighbour Ising Boltzmann weights.

By reflection symmetry and the gluing of quadrants,

\[
Z_N=\operatorname{Tr}Q_N^4.
\]

Cutting open one of the rays gives the normalized boundary density matrix

\[
\boxed{
\rho_{R,N}=
\frac{Q_N^4}{\operatorname{Tr}Q_N^4}.
}
\]

There is another useful expression for exactly the same matrix.

Let \(\Psi_N(s_L,s_R)\) be the upper-half-plane partition function with the spins on its diagonal boundary prescribed. Regard it as a vector in the finite spin-chain Hilbert space

\[
\mathcal H_{L,N}\otimes\mathcal H_{R,N}.
\]

Gluing the two upper quadrants gives \(\Psi_N\), while gluing their reflected lower quadrants gives its adjoint. Hence

\[
\rho_{R,N}
=
\operatorname{Tr}_{L}
\frac{|\Psi_N\rangle\langle\Psi_N|}
{\langle\Psi_N,\Psi_N\rangle}.
\]

This is an exact finite-volume identity.

Consequently the planar CTM identification reduces to two problems:

1. Find the infinite-volume diagonal-row state.
2. Compute its restriction to the right half-row.

No analytic continuation of Boltzmann weights is needed for this step.

---

# 1.4. Step 2 — Compute the diagonal-row Majorana covariance

Introduce Jordan–Wigner Majoranas along the diagonal row:

\[
p_j=\left(\prod_{\ell<j}X_\ell\right)Z_j,
\qquad
q_j=\left(\prod_{\ell<j}X_\ell\right)Y_j.
\]

The conventions are

\[
p_j^*=p_j,\qquad q_j^*=q_j,
\]

\[
\{p_j,p_\ell\}
=
\{q_j,q_\ell\}
=
2\delta_{j\ell},
\qquad
\{p_j,q_\ell\}=0.
\]

In particular,

\[
ip_jq_j=X_j,
\qquad
iq_jp_{j+1}=Z_jZ_{j+1}.
\]

For a real Majorana covariance define

\[
\Gamma_{ab}
=
\frac{i}{2}\omega([c_a,c_b]),
\qquad
D=-i\Gamma.
\]

Thus

\[
\omega(c_a c_b)=\delta_{ab}+D_{ab}.
\]

The operator \(D\) is Hermitian, and for a pure quasifree state \(D^2=1\).

The diagonal-row covariance that we need is

\[
\boxed{
D_k(z)=
\begin{pmatrix}
0&-i g_k(z)\\
i\overline{g_k(z)}&0
\end{pmatrix},
\qquad
g_k(z)=
\frac{1-kz^{-1}}{|1-kz^{-1}|},
\quad |z|=1.
}
\]

This is the familiar symbol of the disordered quantum Ising ground state. But it is important here to obtain it from the **planar Boltzmann model**, rather than simply postulate a quantum Ising chain.

## A transfer-matrix derivation

The following derivation gives a way of doing that while avoiding a singularity of the isotropic diagonal transfer matrix.

Temporarily use two positive couplings \(L<K\), and form the diagonal-row transfer matrix

\[
M_{t,s}
=
\exp\left(
K\sum_jt_js_j+
L\sum_jt_js_{j+1}
\right).
\]

For an open finite row, this factorizes, up to a scalar, as an ordered product of

\[
e^{K^*X_j},
\qquad
e^{LZ_jZ_{j+1}},
\]

where

\[
\tanh K^*=e^{-2K},
\qquad
\sinh(2K^*)\sinh(2K)=1.
\]

Each factor is an exponential of a Majorana bilinear. Therefore the positive symmetric transfer matrix \(M^\top M\) is a Clifford Gaussian operator.

Write

\[
C=\cosh(2K^*),\quad S=\sinh(2K^*),
\qquad
c=\cosh(2L),\quad s=\sinh(2L).
\]

The bulk one-particle Clifford transformation of the ordered product is

\[
R(z)=
\frac{1}{1+sSz^{-1}}
\begin{pmatrix}
cC&-i(S-sz^{-1})\\
i(S-sz)&cC
\end{pmatrix}.
\]

This formula follows directly by multiplying the successive two-Majorana transformations. For example, writing the intermediate variables as \(r,u\), the recursions are

\[
\begin{aligned}
r_j&=cp_j+is u_{j-1},\\
p'_j&=Cr_j-iS q_j,\\
u_j&=iSr_j+Cq_j,\\
q'_j&=cu_j-is p_{j+1}.
\end{aligned}
\]

Fourier transformation and elimination of \(r,u\) give the displayed \(R(z)\).

The relevant symmetric transfer matrix has one-particle transformation \(R(z)^*R(z)\). Since

\[
(cC)^2-|S-sz^{-1}|^2
=
|1+sSz^{-1}|^2,
\]

its two eigenvalues are positive and reciprocal. The positive-energy polarization of its Perron vector is

\[
\operatorname{sgn}\log(R^*R)
=
\begin{pmatrix}
0&
-i\displaystyle\frac{1-\frac{s}{S}z^{-1}}
{|1-\frac{s}{S}z^{-1}|}\\[3mm]
i\displaystyle\frac{1-\frac{s}{S}z}
{|1-\frac{s}{S}z^{-1}|}&0
\end{pmatrix}.
\]

The sign is fixed, for example, by the \(L=0\) limit: the Perron vector has \(X_j=+1\) at every site.

Now

\[
\frac{s}{S}=\sinh(2L)\sinh(2K).
\]

Taking \(L\uparrow K=\kappa\) produces precisely \(D_k\) above.

### Why the anisotropic regularization is legitimate

There are two technical points worth making explicit.

* For \(L<K\), the recursion has \(sS<1\). The corresponding finite-row geometric recursions are uniformly bounded and converge in the bulk, as do their adjoints. This permits passage to the infinite-row polarization by spectral calculus. The bulk polarization is gapped when \(s/S<1\).
* The alternating \(M,M^\top\) construction used in this calculation need not be identified with a homogeneous anisotropic Ising model. It is an auxiliary positive Boltzmann lattice whose couplings all tend to the prescribed isotropic coupling. In the disordered phase, uniqueness of the infinite-volume Ising Gibbs measure gives the isotropic limit.

The latter argument applies to off-diagonal spin-chain matrix elements too: an insertion of a finite-support spin flip can be written as a classical local observable times a ratio of the finitely many Boltzmann factors modified by the flip. Thus this is not merely a derivation of diagonal \(Z\)-spin probabilities.

This supplies a direct route from genuine isotropic planar Boltzmann corners to the indicated quasifree row state.

---

# 1.5. Step 3 — Restrict to the physical half-row

Let

\[
\mathcal E=\ell^2(\mathbb Z;\mathbb C^2),
\qquad
\mathcal E_R=\ell^2(\mathbb N;\mathbb C^2),
\]

where the right half-row consists of \(j\geq1\). Let \(I_R:\mathcal E_R\to\mathcal E\) be the inclusion.

The restricted covariance is

\[
\boxed{
D_{R,k}=I_R^*D_k I_R.
}
\]

There is a familiar Jordan–Wigner subtlety here: the full-row fermions contain strings extending through the left half-row, whereas physical right-half fermions should start at the cut.

For even products of right Majoranas the common left string cancels. Odd products vanish by spin-flip symmetry. Consequently the physical half-row spin state, under the Jordan–Wigner transformation starting at the apex, is exactly the quasifree state with the compressed covariance \(D_{R,k}\).

This addresses a potential obstruction to the manuscript's covariance criterion: the physical state really is quasifree in a specified boundary CAR representation.

It remains to identify the logarithm of the compression.

---

# 1.6. Step 4 — An explicit logarithm of the compressed covariance

This is the most useful calculation in the attack. It gives both the Ising identification and a possible bridge to the wedge.

Define the bounded full-line Majorana Hamiltonian

\[
H_k(z)=
\begin{pmatrix}
0&-i(1-kz^{-1})\\
i(1-kz)&0
\end{pmatrix}.
\]

Then

\[
H_k^2=E_k^2,
\qquad
E_k(z)=|1-kz^{-1}|,
\]

and

\[
D_k=\operatorname{sgn}H_k.
\]

Let the position operator be

\[
(Xf)_j=(j-\tfrac12)f_j,
\]

and introduce the symmetrized weighted Hamiltonian

\[
L_k=\frac12(XH_k+H_kX).
\]

The midpoint shift \(1/2\) is essential: it makes the coefficient of the bond crossing the cut vanish.

Thus

\[
L_k=L_{L,k}\oplus L_{R,k}.
\]

On the right half-row,

\[
L_{R,k}
=
\begin{pmatrix}
0&-iW_k\\
iW_k^*&0
\end{pmatrix},
\]

where

\[
\boxed{
(W_k f)_j=
(j-\tfrac12)f_j-k(j-1)f_{j-1},
\qquad j\geq1.
}
\]

The claim is the operator identity

\[
\boxed{
D_{R,k}
=
\tanh\!\left(2\mathbf K(k')L_{R,k}\right).
}
\tag{1}
\]

It is stronger than the usual statement about equally spaced CTM energies.

## Proof of the spectral identity

Use the Fourier convention

\[
\widehat f(\theta)=\sum_j f_j e^{-ij\theta},
\qquad z=e^{i\theta}.
\]

Then

\[
X=i\partial_\theta-\tfrac12.
\]

Write \(g=g_k\), \(E=E_k\), and define

\[
U(\theta)=
\begin{pmatrix}
g^{1/2}&0\\
0&g^{-1/2}
\end{pmatrix}.
\]

Since \(k<1\), \(g\) has index zero and the square root can be chosen periodically.

We have

\[
H_k=UE\sigma_yU^*,
\qquad
D_k=U\sigma_yU^*.
\]

Introduce the elliptic coordinate

\[
u(\theta)=\int_0^\theta\frac{d\vartheta}{E_k(\vartheta)}.
\]

Its period is

\[
T_k=\int_0^{2\pi}\frac{d\theta}{E_k(\theta)}
=4\mathbf K(k).
\]

Under the unitary substitution

\[
\widehat f(\theta)
=
e^{-i\theta/2}E(\theta)^{-1/2}
U(\theta)\chi(u(\theta)),
\]

the operator \(L_k\) becomes

\[
i\sigma_y\partial_u.
\]

The connection term cancels because the logarithmic derivative of \(U\) anticommutes with \(\sigma_y\). The factor \(e^{-i\theta/2}\) imposes antiperiodic boundary conditions on \(\chi\).

In particular,

\[
[L_k,D_k]=0
\]

in the strong spectral sense, and

\[
\operatorname{spec}(L_k)
=
\left\{
\frac{(2n+1)\pi}{4\mathbf K(k)}
:n\in\mathbb Z
\right\},
\]

with multiplicity two on the full line.

The cut makes \(L_k\) the direct sum of two reflection-equivalent half-line operators. Each eigenvalue on a half-line is simple, by the irreducible first-order Jacobi recurrence. Therefore \(D_{R,k}\), which commutes with \(L_{R,k}\), is a scalar function of \(L_{R,k}\).

We now compute that scalar.

A full-line eigenfunction of \(L_k\) with eigenvalue \(\lambda\) takes the form

\[
\widehat f(\theta)
=
\frac{e^{-i\theta/2}}{\sqrt E}
\begin{pmatrix}
g^{1/2}
\left(ae^{-i\lambda u}+be^{i\lambda u}\right)\\
ig^{-1/2}
\left(ae^{-i\lambda u}-be^{i\lambda u}\right)
\end{pmatrix}.
\]

The two terms are respectively the \(+1\) and \(-1\) polarization components of \(D_k\).

For support on \(j\geq1\), the Fourier series must be holomorphic on the exterior of the unit circle. But

\[
E^{-1/2}g^{1/2}
=
(1-kz)^{-1/2}.
\]

At the exterior branch point \(z=1/k\), equivalently \(\theta=-i\log(1/k)\), the numerator of the upper component must vanish.

At that branch point,

\[
u=-iI_k,
\]

where

\[
I_k=
\int_0^{\log(1/k)}
\frac{dt}{\sqrt{(1-ke^t)(1-ke^{-t})}}
=
\mathbf K(k').
\]

The last equality is the elementary complementary elliptic-integral substitution.

Consequently

\[
ae^{-\lambda I_k}
+
be^{\lambda I_k}
=0,
\]

so

\[
\frac{b}{a}=-e^{-2\lambda I_k}.
\]

The expectation of \(D_k\) in this right-supported eigenvector is therefore

\[
\frac{|a|^2-|b|^2}{|a|^2+|b|^2}
=
\tanh(2I_k\lambda).
\]

Since the right-half-line eigenspaces are simple and complete, this proves (1).

This calculation uses the actual spatial representation of the corner, not merely its partition function.

---

# 1.7. Step 5 — Put the result in the manuscript's CAR Gibbs form

Take a real singular-value decomposition of \(W_k\),

\[
W_k=U_k\Lambda_kV_k^*.
\]

The positive singular values are

\[
\lambda_n
=
\frac{(2n+1)\pi}{4\mathbf K(k)},
\qquad n\geq0.
\]

Rotate the right-boundary Majoranas separately by \(U_k,V_k\), writing the resulting paired Majoranas as \(\widetilde p_n,\widetilde q_n\).

By (1),

\[
\omega(i\widetilde p_n\widetilde q_m)
=
\delta_{nm}\tanh(2\mathbf K(k')\lambda_n).
\]

Define the physical corner Bogoliubov modes by

\[
b_n=\frac{\widetilde p_n-i\widetilde q_n}{2}.
\]

The sign here matters. In these conventions,

\[
b_n^*b_n=
\frac{1-i\widetilde p_n\widetilde q_n}{2}.
\]

Hence

\[
\begin{aligned}
\omega(b_n^*b_m)
&=
\delta_{nm}
\frac{1-\tanh(2\mathbf K(k')\lambda_n)}{2}\\
&=
\delta_{nm}
\frac{1}{1+e^{4\mathbf K(k')\lambda_n}}.
\end{aligned}
\]

Moreover,

\[
\omega(b_nb_m)=0.
\]

Thus the desired identification is

\[
\boxed{
\beta A_{\rm Ising}
=
4\mathbf K(k')|W_k|.
}
\tag{2}
\]

Here \(|W_k|\) may be represented either in its original one-particle space or in its singular-vector basis.

Its spectrum is

\[
\boxed{
\operatorname{spec}(\beta A_{\rm Ising})
=
\{(2n+1)\epsilon(k):n\geq0\}.
}
\]

In particular,

\[
\inf\operatorname{spec} A_{\rm Ising}
=
\frac{\epsilon(k)}{\beta}>0.
\]

The trace-class requirement follows immediately:

\[
\operatorname{Tr}e^{-\beta A_{\rm Ising}}
=
\sum_{n\geq0}e^{-(2n+1)\epsilon(k)}
=
\frac{e^{-\epsilon(k)}}{1-e^{-2\epsilon(k)}}<\infty.
\]

Therefore

\[
Z_{\rm corner}
=
\prod_{n=0}^\infty
\left(1+e^{-(2n+1)\epsilon(k)}\right)<\infty.
\]

The boundary state has precisely the normal Gibbs realization

\[
\boxed{
\rho_{\rm corner}
=
\frac{e^{-\beta d\Gamma(A_{\rm Ising})}}
{\operatorname{Tr}e^{-\beta d\Gamma(A_{\rm Ising})}}.
}
\tag{3}
\]

This is equality of the infinite-volume boundary state on the CAR algebra, represented in the Fock representation selected by the corner Bogoliubov modes. It is not a claim of norm convergence of finite CTM matrices under an unspecified identification of finite-volume Hilbert spaces.

---

# 1.8. Step 6 — The manuscript's doubled modular realization follows

Once (3) holds, the remaining identification is operator-algebraic rather than statistical mechanical.

The one-particle standard modular operator is

\[
\boxed{
\delta_{\rm corner}
=
e^{-\beta A_{\rm Ising}}
\oplus
e^{+\beta\overline{A_{\rm Ising}}}.
}
\]

The standard modular unitary group is

\[
\Delta_{\rm corner}^{it}
=
\Gamma\!\left(
e^{-it\beta A_{\rm Ising}}
\oplus
e^{+it\beta\overline{A_{\rm Ising}}}
\right).
\]

In particular,

\[
-\log\Delta_{\rm corner}
=
d\Gamma\!\left(
\beta A_{\rm Ising}\oplus
(-\beta\overline{A_{\rm Ising}})
\right).
\]

This is exactly the separation between positive corner evolution and signed modular evolution asserted in the manuscript.

For an isotropic CTM whose four normalized factors are identified symmetrically, the individual positive fourth root of the Gibbs weight is proportional to

\[
e^{-\frac{\beta}{4}d\Gamma(A_{\rm Ising})}.
\]

One should be slightly careful with the converse assertion: a positive-entry matrix \(Q\) is not automatically a positive operator. The four-corner density identification does not, by itself, establish \(Q\geq0\) or identify the polar part of a particular CTM convention.

The state and modular identification require only the normalized four-corner product.

---

## 1.9. Exact limitations of this result

### A. The critical infinite-volume CTM is not such a normal Gibbs density

At \(k\uparrow1\),

\[
\mathbf K(k)\longrightarrow\infty,
\qquad
\mathbf K(k')\longrightarrow\frac{\pi}{2},
\]

and therefore

\[
\epsilon(k)\longrightarrow0.
\]

The corner gap collapses.

There is also a direct covariance obstruction at criticality. The symbol

\[
g_1(z)=\frac{1-z^{-1}}{|1-z^{-1}|}
\]

has a jump discontinuity. Its Fourier coefficients have order \(1/n\). Consequently the off-diagonal compression across the spatial cut is not Hilbert–Schmidt:

\[
\|P_LD_1P_R\|_{\rm HS}^2
\asymp
\sum_{n\geq1}n\frac1{n^2}
=\infty.
\]

Since \(D_1^2=1\),

\[
1-D_{R,1}^2
=
I_R^*D_1P_LD_1I_R,
\]

so

\[
\operatorname{Tr}(1-D_{R,1}^2)=\infty.
\]

For the manuscript's normal Gibbs state with \(\operatorname{Tr}e^{-\beta A}<\infty\), that trace would be finite.

Thus the **critical boundary remains quasifree but is not the claimed trace-class, positive-gap Gibbs realization**.

This is a genuine no-go result.

### B. Other apex conventions require separate arguments

A vertex-centred CTM with a fixed central spin, a sum over central-spin sectors, and a face-centred CTM need not give identical CAR states.

Likewise, in the ordered phase one encounters the even CTM energy ladder and, depending on sector, a zero mode or a degeneracy associated with symmetry breaking.

A zero mode is incompatible with the manuscript's strict condition

\[
\inf\operatorname{spec}A_h>0
\]

unless the corresponding sector is removed or separately represented.

### C. A particular pre-existing \(A_h\) may not match

For the disordered face-centred corner above, a necessary spectral condition is

\[
\operatorname{spec}(\beta A_h)
=
\{(2n+1)\epsilon(k):n\geq0\},
\]

with the indicated multiplicities.

If the manuscript fixes a different spectrum, there is no unitary equivalence of the corresponding one-particle Gibbs covariances.

If the spectra do match, one obtains an abstract Bogoliubov identification. For an identification in prescribed physical coordinates, the stronger test is the operator equation

\[
D_{R,k}=\tanh(2\mathbf K(k')L_{R,k})
\]

together with the singular-vector transformation above.

That is the concrete test I would add to the manuscript.

---

## 1.10. Specific sources and their roles

| Source | Precise role |
|---|---|
| B. Kaufman, **“Crystal Statistics. II. Partition Function Evaluated by Spinor Analysis,”** *Phys. Rev.* **76** (1949), 1232–1243. | Clifford implementation of Ising transfer matrices; the underlying reason the transfer-matrix calculation produces a quasifree state. |
| R. J. Baxter, **“Corner transfer matrices in statistical mechanics”** (2006), arXiv:cond-mat/0611167; also *Exactly Solved Models in Statistical Mechanics* (1982). | Physical CTM geometry, gluing, spectral-parameter normalization and elliptic CTM spectrum. |
| T. T. Truong and I. Peschel, **“Diagonalisation of finite-size corner transfer matrices and related spin chains,”** *Z. Phys. B* **75** (1989), 119–125. | Free-fermion corner Hamiltonians and the connection with position-weighted spin-chain operators. |
| I. Peschel, M. Kaulke and Ö. Legeza, **“Density-matrix spectra for integrable models,”** *Ann. Physik* **8** (1999), 153–164. | CTM products as reduced density matrices and the odd/even free-fermion energy ladders. |
| V. Beffara and H. Duminil-Copin, **“The self-dual point of the two-dimensional random-cluster model is critical for \(q\geq1\),”** *Probab. Theory Relat. Fields* **153** (2012), 511–542. | A rigorous route to the subcritical uniqueness input used in passing from positive finite Boltzmann approximants to the isotropic row state. |
| J. Palmer, *Planar Ising Correlations* (Birkhäuser, 2007). | Rigorous planar Ising Clifford/Fock framework, including the care needed with boundary sectors and choices of polarization. |

The spectral calculation above is intended to supply the missing operator-level connection between these ingredients, not just to quote the CTM eigenvalues.

---

# 2. Massive relativistic Rindler wedge

## 2.1. Feasibility verdict

There are two materially different questions.

| Route | Verdict |
|---|---|
| Near-critical spatial scaling of the Ising corner constructed above | **Provable with current free-field tools**, yielding the massive \(1+1\)-dimensional Majorana wedge. |
| Identification of the manuscript's existing multiplication-by-\(\mu Y\) limit as a physical-coordinate relativistic wedge | **Not established and, with the given spatial localization preserved, false.** An abstract modular equivalence may nevertheless exist. |
| Deriving relativistic QFT from the XX network merely from convergence of corner modular groups | **Needs additional input:** a local spacetime scaling limit with the correct relativistic translation representation and vacuum polarization. |

The first route works because \(A_{\rm Ising}\) is the absolute-value part of a signed weighted **Dirac** operator. The continuum limit must retain that operator.

---

# 2.2. Step 1 — Keep the full signed Ising one-particle operator

Recall the two operators

\[
H_k(z)=
\begin{pmatrix}
0&-i(1-kz^{-1})\\
i(1-kz)&0
\end{pmatrix},
\qquad
L_k=\frac12\{X,H_k\}.
\]

The first is translation invariant in the bulk. The second is the weighted corner operator.

The exact finite-spacing equal-time state is specified by

\[
P_k=\frac{1+\operatorname{sgn}H_k}{2}.
\]

This is an orthogonal projection on the complexified Majorana space, satisfying

\[
\overline{P_k}=1-P_k.
\]

It gives a pure self-dual CAR state on the full row.

Its restriction to the right half-row satisfies

\[
S_{R,k}
:=
I_R^*P_kI_R
=
\frac{1+\tanh(2\mathbf K(k')L_{R,k})}{2}.
\]

Consequently,

\[
\boxed{
(1-S_{R,k})S_{R,k}^{-1}
=
e^{-4\mathbf K(k')L_{R,k}}.
}
\tag{4}
\]

This is already a lattice analogue of the one-particle Bisognano–Wichmann formula.

Notice that the exponent in (4) is signed. It is not the positive \(A_{\rm Ising}\) acting on the undoubled corner Fock space.

---

# 2.3. Step 2 — Tune to a massive relativistic scaling limit

Introduce a diagonal-row lattice spacing \(a>0\). Keep a physical mass \(m>0\) fixed and take

\[
k(a)=e^{-ma}.
\]

Equivalently,

\[
1-k(a)=ma+O(a^2).
\]

This approaches the Ising critical point from the disordered side.

Embed the lattice one-particle spaces into

\[
\mathcal E_{\rm cont}=L^2(\mathbb R,dx;\mathbb C^2)
\]

by normalized piecewise-constant interpolation, with lattice site \(j\) corresponding to the cell centred at

\[
x_j=a(j-\tfrac12).
\]

For smooth compactly supported test spinors,

\[
\frac{1-k(a)T_-}{a}
\longrightarrow
\partial_x+m,
\]

where \(T_-f_j=f_{j-1}\).

It follows that

\[
\frac{H_{k(a)}}{a}
\longrightarrow
H_D
=
\begin{pmatrix}
0&-i(\partial_x+m)\\
i(-\partial_x+m)&0
\end{pmatrix}.
\]

Equivalently,

\[
\boxed{
H_D=-i\sigma_x\partial_x+m\sigma_y.
}
\tag{5}
\]

The convergence is strong resolvent convergence, using the usual core approximation by sampled test spinors.

In Fourier space,

\[
H_D(p)=p\sigma_x+m\sigma_y,
\]

and hence

\[
H_D(p)^2=(p^2+m^2)1.
\]

We have obtained the actual relativistic dispersion relation

\[
\boxed{
E(p)=\sqrt{p^2+m^2}.
}
\]

This is exactly the input absent from a mere multiplication-by-position scaling limit.

Because the limiting operator has a gap at zero, functional calculus also gives

\[
P_{k(a)}
\longrightarrow
P=
\frac{1+\operatorname{sgn}H_D}{2}
\]

strongly under the spatial embeddings.

Thus the full-row Ising quasifree states converge, on smeared equal-time fields, to the massive Majorana vacuum covariance.

Wick's rule gives convergence of all finite field correlation functions.

---

# 2.4. Step 3 — Scale the signed corner operator, not its positive diagonalization

Using \(x_j=a(j-\tfrac12)\), we have the exact lattice relation

\[
L_{k(a)}
=
\frac12
\left\{
aX,\frac{H_{k(a)}}a
\right\}.
\]

The expected continuum operator is therefore

\[
K=
\frac12\{x,H_D\}.
\]

Explicitly,

\[
\boxed{
K=
-i\sigma_x
\left(x\partial_x+\frac12\right)
+
mx\sigma_y.
}
\tag{6}
\]

On the right half-line,

\[
K_R=
\begin{pmatrix}
0&-i(x\partial_x+\tfrac12+mx)\\
i(-x\partial_x-\tfrac12+mx)&0
\end{pmatrix}.
\]

Here the signs and the \(1/2\) term are necessary for self-adjointness in \(L^2(dx)\).

Indeed, the discrete operator entering (2) satisfies

\[
\begin{aligned}
(W_{k(a)}f)_j
&=
(j-\tfrac12)f_j
-k(a)(j-1)f_{j-1}\\
&\longrightarrow
\left(x\partial_x+\frac12+mx\right)f(x).
\end{aligned}
\]

There is no divergent prefactor in this limit: the weight \(j\sim x/a\) cancels the small finite difference.

### Self-adjointness and convergence

Under the logarithmic coordinate transformation

\[
(Vf)(r)=e^{r/2}f(e^r),
\qquad x=e^r,
\]

the right-half-line operator becomes

\[
VK_RV^{-1}
=
-i\sigma_x\partial_r+me^r\sigma_y.
\]

This is a one-dimensional Dirac operator on the whole real line, essentially self-adjoint on compactly supported smooth spinors. Equivalently, one may establish essential self-adjointness by the complete first-order propagation metric.

Sampling compactly supported core vectors away from the apex therefore gives

\[
L_{R,k(a)}
\xrightarrow{\rm s.r.}
K_R.
\]

The same argument applies to the full-line operator, which decomposes as

\[
K=K_L\oplus K_R.
\]

Finally,

\[
4\mathbf K(k(a)')
\longrightarrow
4\mathbf K(0)
=
2\pi.
\]

Applying bounded continuous functional calculus to (4) gives

\[
\boxed{
S_{R,k(a)}
\longrightarrow
S_R=
\frac{1+\tanh(\pi K_R)}{2}.
}
\tag{7}
\]

In particular,

\[
\boxed{
(1-S_R)S_R^{-1}
=
e^{-2\pi K_R}.
}
\tag{8}
\]

The factor \(2\pi\) appears from the complementary complete elliptic integral. It is not inserted by hand as an Unruh-temperature convention.

The unitary modular groups consequently satisfy

\[
\boxed{
e^{-4it\mathbf K(k(a)')L_{R,k(a)}}
\longrightarrow
e^{-2\pi itK_R}
}
\]

strongly, locally uniformly in \(t\), in the spatially embedded one-particle spaces.

This is the main constructive bridge.

---

# 2.5. Step 4 — Identify \(K\) as the Lorentz boost

It is not sufficient that (6) resembles a boost generator. One must identify a relativistic representation.

Let

\[
P_{\rm sp}=-i\partial_x
\]

be spatial momentum.

On a common invariant core,

\[
[K,H_D]=iP_{\rm sp},
\qquad
[K,P_{\rm sp}]=iH_D.
\]

For example,

\[
[K,H_D]
=
\frac12\{[x,H_D],H_D\}
=
\frac{i}{2}\{\sigma_x,H_D\}
=
iP_{\rm sp}.
\]

Both \(K\) and \(P_{\rm sp}\) preserve the positive-energy polarization \(P\).

The physical one-particle Hilbert space is

\[
\mathcal H_1=P\mathcal E_{\rm cont}.
\]

On it the time-translation generator is positive:

\[
H_D|_{\mathcal H_1}
=
\sqrt{P_{\rm sp}^2+m^2}.
\]

Parameterize the mass shell by

\[
p=m\sinh\theta,
\qquad
E=m\cosh\theta.
\]

A positive-energy spinor can be chosen as

\[
u(\theta)
=
\frac{e^{\theta\sigma_x/2}u_0}{\sqrt{\cosh\theta}},
\qquad
u_0=\frac1{\sqrt2}\binom{1}{i}.
\]

The mass-shell unitary is

\[
(\mathcal V f)(\theta)
=
\sqrt m\,
u_0^*e^{\theta\sigma_x/2}
\widehat f(m\sinh\theta),
\qquad f\in\mathcal H_1.
\]

In this representation,

\[
\mathcal V H_D\mathcal V^{-1}
=
m\cosh\theta,
\]

\[
\mathcal V P_{\rm sp}\mathcal V^{-1}
=
m\sinh\theta,
\]

and

\[
\boxed{
\mathcal V K\mathcal V^{-1}
=
i\partial_\theta.
}
\]

With the convention

\[
U(\Lambda(s))=e^{isK},
\]

we obtain

\[
(U(\Lambda(s))\psi)(\theta)
=
\psi(\theta-s).
\]

Therefore (6) is exactly the self-adjoint Lorentz-boost generator of the massive positive-energy \(1+1\)-dimensional representation.

---

# 2.6. Step 5 — Construct the local Majorana field and wedge algebra

This step is essential. Without it, matching modular spectra would not identify a QFT wedge.

Let

\[
\mathcal F=\mathcal F_-(\mathcal H_1)
\]

with Fock vacuum \(\Omega\).

For real spinor-valued Cauchy data \(f\), define the Majorana field

\[
\mathsf c(f)
=
a^*(\sqrt2Pf)+a(\sqrt2Pf).
\]

Then

\[
\{\mathsf c(f),\mathsf c(g)\}
=
2\langle f,g\rangle_{\mathbb R},
\]

and

\[
\langle\Omega,\mathsf c(f)\mathsf c(g)\Omega\rangle
=
2\langle f,Pg\rangle.
\]

The time evolution is generated by the positive physical Hamiltonian:

\[
\mathsf c_t(f)
=
e^{itd\Gamma(H_D|_{\mathcal H_1})}
\mathsf c(f)
e^{-itd\Gamma(H_D|_{\mathcal H_1})}.
\]

In Cauchy-data notation,

\[
\mathsf c_t(f)=\mathsf c(e^{itH_D}f).
\]

The operator \(e^{itH_D}\) preserves real Cauchy data, and the Dirac equation has finite propagation speed one. This gives graded locality.

Let

\[
W_R=\{(t,x):x>|t|\}
\]

be the right Rindler wedge.

The corresponding field algebra is

\[
\mathfrak F(W_R)
=
\left\{
\mathsf c(f):
f\in C_c^\infty((0,\infty);\mathbb R^2)
\right\}''.
\]

The equality between this time-zero algebra and the spacetime wedge algebra follows from finite propagation and the free-field time-slice property.

This is a genuine relativistic wedge algebra, not merely an algebra with a designated modular group.

The field is fermionic, so its commutant is related to the opposite wedge by **twisted duality**. If one wants ordinary Einstein locality, one passes to the even observable subnet in its vacuum representation.

---

# 2.7. Step 6 — Prove cyclicity, separation and the modular formula

The direct modular argument is particularly clean.

Define the closed real one-particle subspace

\[
\mathcal R(W_R)
=
\overline{
\left\{
\sqrt2 P I_R f:
f\in\mathcal E_R,\ \bar f=f
\right\}
}^{\,\mathbb R}.
\]

Here, in the continuum,

\[
\mathcal E_R=L^2(\mathbb R_+;\mathbb C^2).
\]

Set

\[
B=P I_R.
\]

Then

\[
B^*B=S_R.
\]

From (7),

\[
S_R=(1+e^{-2\pi K_R})^{-1}.
\]

Both \(S_R\) and \(1-S_R\) are injective.

Moreover, \(B\) has dense range in \(\mathcal H_1\). One way to see this is that a vector orthogonal to its range would be a positive-energy spinor supported entirely in the left half-line. The analogous left compression has no eigenvalue \(1\), excluding such a vector. Equivalently, this is the free-field positive-energy anti-locality that underlies Reeh–Schlieder.

Thus the polar decomposition

\[
B=U_RS_R^{1/2}
\]

has a unitary polar factor

\[
U_R:\mathcal E_R\longrightarrow\mathcal H_1.
\]

Let \(C\) denote ordinary complex conjugation on the Cauchy-data space. The self-dual relation gives

\[
CS_RC=1-S_R.
\]

The one-particle Tomita operator for \(\mathcal R(W_R)\) is

\[
s_R
=
U_RS_R^{1/2}CS_R^{-1/2}U_R^*.
\]

Taking its polar decomposition gives

\[
j_R=U_RCU_R^*
\]

and

\[
\delta_R
=
U_R(1-S_R)S_R^{-1}U_R^*.
\]

Using (8),

\[
\delta_R=U_Re^{-2\pi K_R}U_R^*.
\]

Because the full boost preserves both the polarization and right-half-line Cauchy support,

\[
U_RK_RU_R^*
=
K|_{\mathcal H_1}.
\]

Consequently,

\[
\boxed{
\delta_{W_R}=e^{-2\pi K|_{\mathcal H_1}}.
}
\]

The real subspace is standard, and its CAR second quantization has cyclic and separating vacuum.

Finally,

\[
\boxed{
\Delta_{W_R}^{it}
=
\Gamma(e^{-2\pi itK|_{\mathcal H_1}})
=
U_{\rm Fock}(\Lambda(-2\pi t)).
}
\tag{9}
\]

This is the Bisognano–Wichmann modular group with the requested sign.

The calculation gives the modular operator from the limiting covariance itself; invoking the abstract BW theorem is an independent check, not the sole justification.

---

# 2.8. Step 7 — Modular conjugation and PCT

Matching only \(\Delta^{it}\) would leave half of the identification unresolved.

In the rapidity representation adopted above,

\[
K=i\partial_\theta,
\]

and hence

\[
(\delta^{1/2}\psi)(\theta)
=
\psi(\theta-i\pi)
\]

on the appropriate Hardy-strip domain.

For a right-supported Cauchy test spinor \(f\), its positive-energy Fourier wave function has the strip analyticity required for this continuation. Using

\[
\sinh(\theta-i\pi)=-\sinh\theta
\]

and

\[
e^{-i\pi\sigma_x/2}=-i\sigma_x,
\]

one obtains

\[
(\mathcal VPI_Rf)(\theta-i\pi)
=
-\overline{(\mathcal VPI_R\bar f)(\theta)}.
\]

Therefore, in these spinor phase conventions,

\[
\boxed{
(j_{W_R}\psi)(\theta)
=
-\overline{\psi(\theta)}.
}
\]

Indeed,

\[
j_{W_R}\delta_{W_R}^{1/2}
\mathcal VPI_Rf
=
\mathcal VPI_R\bar f.
\]

This is precisely the one-particle Tomita relation.

Let \(\mathscr R\) be spatial reflection,

\[
(\mathscr R f)(x)=f(-x).
\]

A compatible one-particle PCT antiunitary is

\[
\Theta_1=\sigma_x\mathscr R C.
\]

It preserves the positive-energy polarization, exchanges the two wedges, and satisfies

\[
j_{W_R}=-i\Theta_1
\]

in the chosen convention.

For CAR second quantization, modular conjugation includes the fermion reversal sign:

\[
J_{W_R}|_{\wedge^n\mathcal H_1}
=
(-1)^{n(n-1)/2}j_{W_R}^{\wedge n}.
\]

Writing

\[
F=(-1)^N,
\qquad
Z=\frac{1+iF}{1+i},
\]

and \(\Theta=\Gamma(\Theta_1)\), this becomes

\[
\boxed{
J_{W_R}=Z\Theta.
}
\tag{10}
\]

Thus the correct fermionic statement is PCT **with the Klein twist**.

An unqualified assertion that the modular conjugation of the Majorana field algebra is ordinary untwisted PCT would miss this distinction.

---

# 2.9. Step 8 — Can one also obtain convergence of the modular conjugations?

Yes, in this construction there is a reasonable direct proof.

At lattice spacing \(a\), let

\[
B_a=P_{k(a)}I_R,
\qquad
S_a=B_a^*B_a,
\]

and take its polar decomposition

\[
B_a=U_aS_a^{1/2}.
\]

The same polarization argument as above makes \(U_a\) unitary from the lattice right-half-line complexified Majorana space onto the lattice positive-energy space.

Under the spatial embeddings,

\[
B_a\longrightarrow B,
\qquad
S_a^{1/2}\longrightarrow S_R^{1/2}
\]

strongly.

Although there is no uniform lower bound on \(S_a\), it is unnecessary to estimate \(S_a^{-1/2}\) directly.

For \(f=S_R^{1/2}g\), use

\[
U_aS_a^{1/2}g=B_ag.
\]

It follows from the uniform boundedness of the polar factors that

\[
U_af\longrightarrow U_Rf
\]

on the dense range of \(S_R^{1/2}\), and hence strongly everywhere, with the understood lattice projections. The analogous argument gives convergence of the adjoints on the limiting positive-energy space.

Therefore

\[
j_a=U_aCU_a^*
\longrightarrow
j_{W_R}.
\]

Second quantization and the fixed fermion reversal sign give convergence of the Fock modular conjugations on finite-particle vectors, hence strongly under the corresponding Fock embeddings.

This provides a route to convergence of **both** members of the standard modular pair, not just the unitary modular groups.

One must still state carefully the varying-space embeddings in a formal theorem, especially if the manuscript insists on an initially fixed doubled Fock space. But there is no missing physical hypothesis at this point.

---

# 3. Why the manuscript's existing physical-coordinate limit is insufficient

The preceding construction is not a relabelling of the manuscript's multiplication-by-\(\mu Y\) theorem. It is a different spatial scaling limit that retains a relativistic polarization.

Suppose the existing positive physical-coordinate limit is

\[
A_{\rm phys}=\mu Y,
\qquad
(Yf)(y)=yf(y)
\]

on \(L^2(\mathbb R_+,dy)\).

Assume \(\mu>0\). Then the doubled signed modular generator is

\[
D_{\rm phys}
=
\beta\mu Y\oplus(-\beta\mu\overline Y).
\]

There are three distinct conclusions.

---

## 3.1. There is no spectral no-go theorem

The massive \(1+1\)-dimensional boost on the positive-energy one-particle space is

\[
K=i\partial_\theta
\]

on \(L^2(\mathbb R,d\theta)\).

After Fourier transformation in rapidity it is multiplication by a real spectral variable \(\xi\), with multiplicity one.

But

\[
Y\oplus(-Y)
\]

also has absolutely continuous spectrum \(\mathbb R\), with multiplicity one.

Indeed, putting

\[
q=\frac{\beta\mu}{2\pi},
\]

one obtains a unitary identification of the two half-lines with the full spectral line by

\[
(\mathcal Uf)(\xi)
=
\begin{cases}
q^{-1/2}f_+(\xi/q),&\xi>0,\\[1mm]
q^{-1/2}f_-(-\xi/q),&\xi<0.
\end{cases}
\]

Then

\[
\mathcal U D_{\rm phys}\mathcal U^*
=
2\pi M_\xi.
\]

After inverse rapidity Fourier transformation,

\[
D_{\rm phys}\simeq2\pi K.
\]

With the appropriate phase choice, the exchange conjugation of the doubled representation can likewise be matched to the rapidity modular conjugation.

**Therefore one cannot prove that the existing limit is not abstractly a wedge standard modular pair merely because its generator is multiplication by position.**

In fact, under the usual multiplicity and conjugation assumptions, it can be abstractly equivalent to the massive free Majorana wedge pair.

This is an important correction to the proposed obstruction in the question.

However, the unitary identification just constructed is nonlocal with respect to the original physical-coordinate variable \(y\).

---

## 3.2. There is a genuine spatial-localization obstruction

The actual massive boost in equal-time Cauchy coordinates is

\[
K_R
=
-i\sigma_x(x\partial_x+\tfrac12)
+
mx\sigma_y.
\]

For a smooth compactly supported scalar multiplication operator \(M_f\),

\[
[K_R,M_f]
=
-i\sigma_x xM_{f'}.
\]

For general \(f\), this is nonzero.

In contrast,

\[
[Y,M_f]=0
\]

for every bounded scalar multiplication operator.

Thus there cannot exist a unitary identification preserving the physical spatial multiplication algebra and intertwining these two generators.

More precisely, suppose \(V\) is a spatial-coordinate identification such that

\[
V\mathcal D_{\rm phys}V^*
=
\mathcal D_{\rm Cauchy},
\]

where the \(\mathcal D\)'s are the scalar multiplication algebras encoding position localization. Since \(D_{\rm phys}\) commutes with \(\mathcal D_{\rm phys}\), its conjugate would have to commute with \(\mathcal D_{\rm Cauchy}\).

But the massive boost does not.

Hence

\[
\boxed{
\text{The multiplication limit is not the relativistic boost
in the same equal-time spatial localization.}
}
\]

This is a rigorous no-go statement, with an explicit named preservation requirement.

There is an associated covariance obstruction. A pointwise multiplication covariance has no correlations between disjoint spatial supports in those coordinates. The massive vacuum polarization

\[
P(p)=
\frac12
\left(
1+
\frac{p\sigma_x+m\sigma_y}
{\sqrt{p^2+m^2}}
\right)
\]

is spatially nonlocal.

Its integral kernel has nontrivial correlations between separated intervals. The same coordinate-preserving identification therefore fails already at the two-point-function level.

---

## 3.3. The apex discrete-spectrum limit has a stronger obstruction

If the apex Laguerre operator has pure point spectrum as described, then the doubled logarithmic modular generator is also pure point at the one-particle level.

The massive free wedge boost, by contrast, has purely absolutely continuous one-particle spectrum.

Consequently those one-particle modular operators cannot be unitarily equivalent.

The obstruction also survives at the level of the full Fock modular groups: a pure-point one-particle generator yields a pure-point Fock generator, whereas the massive wedge Fock modular generator has a nonvacuum absolutely continuous spectral contribution.

So the apex discrete-spectrum limit is not itself the massive vacuum wedge standard modular representation.

It could still be an intermediate approximation before another continuum or gap-closing limit.

---

# 4. What the XX Hamiltonian-limit network would additionally need

## Feasibility verdict

**Plausible only with a specific additional input: a relativistic local scaling-limit theorem for the underlying bulk network.**

The existing corner covariance theorem, by itself, cannot provide this.

For a relativistic identification one needs, at minimum:

### 1. A full-line bulk polarization

One needs bulk CAR spaces and projections \(P_a\) whose half-line compressions yield the corner states:

\[
C_{R,a}
\quad\text{or its self-dual version}\quad
S_{R,a}=I_R^*P_aI_R.
\]

A doubled abstract purification is not a substitute unless its two components are identified with physical spacetime localization.

### 2. A massive mass-shell scaling theorem

For suitable embeddings and renormalizations, one needs a limiting translation representation with

\[
H_{\rm cont}^2-P_{\rm cont}^2=m^2,
\qquad
H_{\rm cont}\geq0.
\]

For a free lattice fermion this means identifying Fermi points, tuning a gap, retaining the appropriate spinor components and proving convergence to a Dirac or Majorana operator.

An ordinary homogeneous XX chain at a regular Fermi point naturally produces a massless theory under linearization. At a band edge its natural scaling may instead be nonrelativistic. Neither automatically provides a massive relativistic vacuum.

A staggered or otherwise suitably gapped model could change that conclusion, but it would require a separate theorem.

### 3. Localization and finite propagation

One must identify the surviving local fields and show their limiting spacetime dynamics is local or graded local.

For free fermions this can be done directly from the limiting Dirac equation, as above.

For a more general Boltzmann network, a Euclidean route would require convergence of Schwinger functions together with reflection positivity, Euclidean covariance and the other reconstruction hypotheses.

### 4. Vacuum standardness

The limit must yield a vacuum vector cyclic and separating for the wedge algebra. This requires standardness of the limiting real subspace or a Reeh–Schlieder argument.

Strong convergence of modular unitaries alone does not imply this standardness of a proposed limiting local algebra.

### 5. Geometric covariance of modular evolution

A basic additional test is the boost–translation relation

\[
\Delta^{it}U(a)\Delta^{-it}
=
U(\Lambda(-2\pi t)a).
\]

For wedge-preserving lightlike translations, its half-sided modular versions are especially useful.

The manuscript's present modular groups cannot be tested against this relation until a physical translation representation is supplied.

---

# 5. Specific sources for the wedge route

| Source | Precise role |
|---|---|
| H. Araki and W. Wyss, **“Representations of canonical anticommutation relations,”** *Helv. Phys. Acta* **37** (1964), 136–159. | Doubled representation of mixed quasifree CAR states; connection between the corner Gibbs realization and a standard vacuum representation. |
| H. Araki, **“On quasifree states of CAR and Bogoliubov automorphisms,”** *Publ. RIMS* **6** (1970/71), 385–442. | Self-dual covariance calculus, polarization, and quasifree representation theory used in passing from the lattice compression to modular operators. |
| J. J. Bisognano and E. H. Wichmann, **“On the duality condition for quantum fields,”** *J. Math. Phys.* **17** (1976), 303–321. | The geometric modular theorem, boost factor \(2\pi\), PCT and the treatment of fields with spin. |
| R. Brunetti, D. Guido and R. Longo, **“Modular localization and Wigner particles,”** *Rev. Math. Phys.* **14** (2002), 759–785. | Reconstruction of wedge standard subspaces from positive-energy Wigner representations. This is the natural one-particle framework for the bridge. |
| H. Baumgärtel, M. Jurke and F. Lledó, **“Twisted duality of the CAR-algebra,”** *J. Math. Phys.* **43** (2002), 4158–4179. | Fermionic modular conjugation, the reversal sign and twisted wedge duality. |
| K. Osterwalder and R. Schrader, **“Axioms for Euclidean Green's functions,”** *Commun. Math. Phys.* **31** (1973), 83–112, together with Part II **42** (1975), 281–305. | The alternative constructive route if the objective is reconstruction directly from a planar statistical-mechanical scaling limit rather than from its equal-time free-fermion polarization. |

Hislop–Longo's modular analysis of the free massless scalar field is valuable as a model of explicit geometric modular identification, especially for conformal localization. It is not by itself the missing massive Ising scaling theorem.

Likewise, the Glimm–Jaffe and Guerra–Rosen–Simon constructive machinery would become important if one insisted on reconstructing an interacting continuum model from Euclidean measures. It is not necessary for the free Majorana wedge constructed through the one-particle polarization above.

---

# 6. The two proposed new theorems

I would formulate the additions to the manuscript approximately as follows.

## Theorem A — Planar Ising realization of a corner Gibbs state

Let \(0<\kappa<\kappa_c\) and \(k=\sinh^2(2\kappa)\). Consider the thermodynamic boundary state obtained from the normalized four-corner product of the isotropic, zero-field, face-centred square-lattice Ising model, with free outer boundary conditions.

Under the Jordan–Wigner identification starting at the apex and an explicitly specified real Bogoliubov transformation, this state is the gauge-invariant quasifree Gibbs state with

\[
\beta A_{\rm Ising}
=
4\mathbf K(\sqrt{1-k^2})|W_k|,
\]

where

\[
(W_kf)_j=(j-\tfrac12)f_j-k(j-1)f_{j-1}.
\]

Its one-particle energies are

\[
(2n+1)\pi
\frac{\mathbf K(\sqrt{1-k^2})}{\mathbf K(k)},
\qquad n\geq0.
\]

It is normal and faithful in the associated boundary Fock representation, and its standard modular data are those of the manuscript's doubled CAR construction.

## Theorem B — Massive near-critical Majorana wedge limit

Let \(k(a)=e^{-ma}\), \(m>0\), and scale the spatial diagonal-row coordinate by \(x=a(j-\tfrac12)\).

Retain the signed Majorana corner operator \(L_{R,k(a)}\) and the full-row polarization \(P_{k(a)}\).

Then the full-line one-particle Hamiltonians and signed corner operators converge in strong resolvent sense to

\[
H_D=-i\sigma_x\partial_x+m\sigma_y
\]

and

\[
K_R=
-i\sigma_x(x\partial_x+\tfrac12)+mx\sigma_y,
\]

respectively.

The limiting half-line covariance satisfies

\[
S_R=(1+e^{-2\pi K_R})^{-1}.
\]

The corresponding vacuum representation is the massive free Majorana field representation, and the right-half-line CAR algebra is the right-wedge field algebra. Its standard modular data satisfy

\[
\Delta^{it}
=
U(\Lambda(-2\pi t)),
\qquad
J=Z\Theta.
\]

The lattice modular unitary groups converge strongly to this wedge modular group under the spatial embeddings.

The important scope restriction is that Theorem B reconstructs the massive Majorana wedge from the **equal-time Ising fermionic state and its near-critical signed spatial scaling**. A stronger assertion that the entire family of two-dimensional Euclidean Ising spin Schwinger functions, including order and disorder fields, has been reconstructed would require additional work and is not needed for this theorem.

---

## Final verdict

The manuscript could legitimately go beyond “neither assumed nor concluded” in two stages. **First**, it can identify an explicit family of its positive corner Gibbs states with genuine finite-lattice-spacing planar Ising four-CTM boundary states in the disordered, face-centred convention, with the stronger operator identity \(D_{R,k}=\tanh(2\mathbf K(k')L_{R,k})\) supplying the physical covariance test. **Second**, by adding a distinct near-critical scaling theorem that retains the two-component signed Ising Majorana operator, it can obtain the massive \(1+1\)-dimensional free Majorana Rindler wedge, including the canonical \(2\pi\) boost normalization, cyclic and separating vacuum, and Klein-twisted PCT conjugation. Neither conclusion follows merely from the existing XX realization or from the multiplication-by-\(\mu Y\) scaling theorem. The latter admits a possible abstract modular equivalence to a wedge, but not a relativistic identification preserving its asserted physical-coordinate localization. The decisive missing ingredient in the current manuscript is therefore not quasifreeness or modular doubling: it is the **retention and scaling of the physical bulk polarization and its signed, spatially weighted relativistic one-particle generator**.
