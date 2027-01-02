# One metric and three candidate ways to weight its Histories

**Working derivation · Study 33.** The pieces can be connected more tightly than a set of individually passed checks. The central object here is the weight of a *complete observable History* in a source experiment, with intermediate cuts retained. All equalities are scoped to the variables, domain and measure specified below. No numerical physical constants are chosen.

## 1. What is already reversible

Old MK Ultra pp. 350, 426–428 and 436–438 distinguish projection, propagation, and physical quantization. Equation (46.1) asks whether evolution and projection commute. R19 §2.13 (2.46–47), §12.7 (12.14), and GR QMO lines 63185–63272 implement a strong part of this program. Given a microscopic History $N$, write

$$
q_*=\mathcal R_C[\delta C_m+\mathcal F_g(q_*)],\quad
P(N)=(\bar g+\Pi_T(q_*),\Phi_N,b_N),\quad
I(N)=L_D P(N),\quad \rho_D I(N)=P(N).
$$

The packet holds matter, units, gauge and boundary data. Every supported finite tensor expression translates. Even an off-shell packet translates. The independent residual $G+\Lambda g-\kappa T$, its conservation test and the extra branch correction must vanish to claim the matched equations. Never infer the stress tensor from this equality to certify the test. Many microscopic Histories may give the same packet.

Here is the stricter quantum question. If two mathematical descriptions give the same packet, do they assign it the same amplitude after every unresolved History leading to it is included? A reversible packet alone leaves that question undecided. Start from a specified quantization of GR to calculate the target. Work independently from native dynamics to test it.

## 2. Four resolved channels

Work on a fixed smooth sector of r19 §§2.7, 2.24, equations (2.16–19) and (2.75–79). Coordinates, phase gradient, chromatic contribution, gain $A=\mathrm{AdjGain}\ne0$ and invertible four-column covector matrix $\Xi$ are fixed under variation. Keep their actual reference contributions. Write

$$
F(W)=g_*+\mathcal J(W-W_*),\qquad \mathcal J X=A\Xi X\Xi^T.
$$

The inverse is $W_*+A^{-1}\Xi^{-1}(g-g_*)\Xi^{-T}$. Require admissibility, Lorentz signature, entrywise nonnegative symmetric $W$, and an open patch where ten entries of the local field are independent. This need not be true of a constant graph, a linked orbit or a boundary face. A two-sided differentiable perturbation has zero derivative in every saturated entry. In the axis-aligned diagonal example of figure 2.13, fixing the other channels, the off-diagonal cross mode along the third spatial axis is unavailable in that tangent space even where the array is invertible.

With independent entries of a symmetric 4 by 4 matrix as coordinates,

$$
\boxed{J_W=|\det_{\mathrm{Sym}_4}\mathcal J|=|A|^{10}|\det\Xi|^5.}
$$

Orthogonal congruences have determinant of magnitude one in the Frobenius metric. For singular values $s_i$ the ten scales are $s_i^2$ and $s_i s_j$ for $i<j$. Each $s_i$ occurs five times. The off-diagonal normalization changes both bases by the same factor. Products over regulator cells follow for pointwise maps. A reduced gauge slice generally has a different determinant.

## 3. An independent Jacobian from ER200

Use the conditional ER200 reconstruction. Take $C>0$ the measured three-dimensional cone matrix, $\beta$ the contravariant shift, $s=\log(\mu_f/\mu_v)$ the log density ratio and $D_v=\det\gamma_v>0$. Fix the calibrated comparison of reference, coordinates, units, orientation and clock. Use the historical shell coefficient $\alpha$ only if that law measures the **same** spatial metric. Put $\ell=N^2$ for squared lapse in this section. Then

$$
\ell=(D_v e^{-2\alpha s}\det C)^{1/3},\quad
\gamma=\ell C^{-1},\qquad
g=\begin{pmatrix}-\ell+\beta^T\gamma\beta&\beta^T\gamma\\ \gamma\beta&\gamma\end{pmatrix}.
$$

For $\alpha\ne0$, the inverse uses the spatial block, $\beta=\gamma^{-1}g_{\cdot0}$ (spatial indices), $\ell=-g_{00}+\beta^T\gamma\beta$, $C=\ell\gamma^{-1}$ and $s=-\log(\det\gamma/D_v)/(2\alpha)$. Use the ten independent input entries $(C,s,\beta)$ and ten independent covariant metric entries. The derivative splits into three triangular changes.

1. At fixed $C$, $|\partial_s\ell|=2|\alpha|\ell/3$.
2. At fixed $\ell$, $\delta\gamma=-\ell C^{-1}\delta C C^{-1}$. The six-entry determinant is $\ell^6/(\det C)^4$ by the same congruence proof.
3. At fixed $\gamma$, $(\ell,\beta)\mapsto(g_{00},g_{\cdot0})$ has absolute determinant $\det\gamma=\ell^3/\det C$.

Consequently

$$
\boxed{J_C=\left|\frac{\partial g}{\partial(C,s,\beta)}\right|
=\frac{2|\alpha|}{3}\frac{\ell^{10}}{(\det C)^5},\qquad
\left|\frac{\partial W}{\partial(C,s,\beta)}\right|=\frac{J_C}{J_W}.}
$$

To use the raw ratio as coordinate, divide the displayed cone Jacobian by $e^s$. The power ten, power five and factor two thirds are consequences of dimension and the shell law. They are not response parameters. At $\alpha=0$ the density coordinate is redundant. At zero determinant or a constrained image the ten-dimensional formula does not apply. If the physical coordinates are correlated by the native rules one must use the induced measure on that support.

In an orthonormal spatial frame at the comparison point, the first variation of $\gamma$ has anisotropic part from $-\gamma\,\delta C\,\gamma/\ell$ alone. Multiplying on both sides by $\gamma^{-1/2}$ and applying the transverse trace-free projector removes the density term. This gives an immediate independently testable equality with the **same frame** projection of $\mathcal J\delta W$ including any realized variations of other channels. Density alone cannot supply the two components.

**Important incompatibility.** ER200 §3 proves rank at most one for a particular connected periodic scalar network with fixed physical displacements, fixed clock, fixed support and coefficient, both metric and weights affine in the same parameters, and exact cone agreement throughout an open patch. The argument uses concavity of the minimized scalar cell energy and the second derivative of $\ell\gamma^{-1}$. This forbids realizing the ten-dimensional joint chart there. It even forbids rank two there. The chart calculation supplies a target for a richer realization. It does not bypass the rank theorem.

## 4. Quantization and observables on the matched domain

Fix a finite regulator, a domain $D$ within the common image, and a well-defined metric measure $d\nu_{\rm GR}=m(g,\Phi,b)\,dg\,d\Phi$ including the action, state or boundary wavefunctions, gauge fixing, determinants, matter, and any regularization. For a real-time experiment use the corresponding two-branch measure when appropriate. Products below run over all independent regulated cells and branches. Treat gauge constraints by transforming them too, or work in independent reduced coordinates and recompute the determinant. Suppose the change of variables is legitimate for the integration prescription. With a source $J$ for the matched metric and all unchanged fields implicit,

$$
\begin{aligned}
Z_D[J]&=\int_D m(g)e^{i\langle J,g\rangle/\hbar}\,dg\\
&=\int_{F^{-1}D}m(F(W)) e^{i\langle J,F(W)\rangle/\hbar}\prod J_W\,dW\\
&=\int_{G^{-1}D}m(G(C,s,\beta)) e^{i\langle J,G(C,s,\beta)\rangle/\hbar}
\prod J_C\,dC\,ds\,d\beta .
\end{aligned}
$$

Here $G$ denotes the ER200 chart in §3. A target GR effective action may include higher operators. Their data must be carried through. No explicit native action term may be silently deleted. The equality is exact at this regulator, for the same supplied quantum model restricted to this domain. It transports all defined source correlators including interacting ones. Extending the integration outside the common patch or removing the regulator is a new question.

The same result is visible in the kinetic and source terms. On an invertible gauge-fixed or physical block with appropriate Green boundary conditions,

$$
K_W=\mathcal J^*K_g\mathcal J,\quad
K_W^{-1}=\mathcal J^{-1}K_g^{-1}\mathcal J^{-*},\qquad
\langle\mathcal J^*J,K_W^{-1}\mathcal J^*J\rangle=\langle J,K_g^{-1}J\rangle .
$$

Use the actual restricted map on reduced variables. All higher action derivatives compose with one $\mathcal J$ per leg for the affine map. The nonlinear cone map adds chain-rule terms off shell. The physical two-helicity pole and source residue are retained wherever the input theory has them and the mapped sources have that overlap.

With a genuine equal-time point transformation the cotangent lift $p_W=\mathcal J^*p_g$ preserves the canonical one-form, hence the symplectic form. For flat positive configuration measures the unitary transformation is $(T\psi)(W)=(\prod J_W)^{1/2}\psi(F(W))$, by substitution in the norm. For other positive measures use the appropriate measure derivative. Conjugation transports dynamics if domains and boundary conditions are mapped and the subspace is invariant. This statement requires an actual physical Hilbert space and legitimate independent variables. It does not interpret ten spacetime components as ten physical oscillators.

### Normalization check

In $c=1$ units, with the Einstein–Hilbert coefficient $1/(16\pi G_N)$ from old p. 461, the quadratic flat TT action is $\int(\dot h_{ij}\dot h_{ij}-\partial_k h_{ij}\partial_k h_{ij})/(64\pi G_N)$. This follows by retaining $K_{ij}^{(1)}=\dot h_{ij}/2$, $K^{(1)}=0$, and the integrated spatial curvature term $-\|\nabla h\|^2/4$ up to boundary terms. The canonical tensor is $q=h/\sqrt{32\pi G_N}$. In unit Frobenius polarization tensors its two coefficients are the usual plus and cross strains divided by $\sqrt{16\pi G_N}$. The linear matter variation $\frac12 h:T$ then fixes the vertex magnitude $\sqrt{32\pi G_N}/2$ and the outward plane-wave flux $\sum_A\langle\dot q_A^2\rangle$, consistent with r19 (1.169–70). A reversed perturbation convention reverses the vertex sign. This is conditional normalization by the same action, distinct from $8\pi G_N$ in the field equation. It does not calibrate the native action unit, derive a soft theorem or prove universality.

## 5. A necessary and sufficient test for the observable sector

Independently obtain the microscopic weight $d\nu_N$ and map $P$ on **whole Histories**. For finite complex measures in the same finite real coordinates, with nonzero total weights, equality of all normalized source generating functions is equivalent to

$$
\boxed{P_*\nu_N=c\,\nu_{\rm GR,D},\qquad c=\nu_N(1)/\nu_{\rm GR,D}(1).}
$$

Indeed subtract the two normalized measures. All Fourier characters integrate to zero precisely when the difference measure vanishes, by uniqueness of the Fourier transform (or integrate against inverse transforms of smooth test functions). The statement concerns the chosen observable algebra. If only TT sources are tested it concerns only that projection. Include matter and physical sources, and both time branches when testing a full response. Formal continuum path integrals do not automatically satisfy the finite-measure hypotheses.

For finitely many microscopic alternatives per packet $p$, the condition reads $\sum_{N:P(N)=p}a_N=c\,b_p$. Equal multiplicities are unnecessary. Phases may cancel. An exact falsifier needs no fitted constant. Find packets with $b_p,b_q\ne0$ for which $b_q\sum_{P(N)=p}a_N-b_p\sum_{P(N)=q}a_N\ne0$, or unmatched support. In continuous charts compare densities in a common coordinate measure with the Jacobians above. A genuine different quantum completion may depart from exact GR outside the claimed matching regime.

If native states are a finite set of sharp packets and the target distribution has a nonzero continuous part, exact equality for **all** such sources is impossible. Even a finite-dimensional system with a single sharp Hermitian readout has a finite atomic spectral measure at a cut. A smooth field description may still be an effective limit, or selected moments may match exactly. This is compatible with the QMO finite-bandwidth theorem and the finite two-time construction in [the response note](qmo_note.md). Do not assume a finite Hilbert space makes arbitrary generalized measurements discrete.

**Comparison with studies 29–32.** The tested transports can agree in recorded H2 outputs while differing in arrival status and ordered ancestry. If they are physically allowed and end in a common observable packet they must be summed with the native amplitudes, subject to the actual resolution and decoherence rules. The count of possible routes gives neither that measure nor a signed or complex amplitude. No equal weighting is assumed.

## 6. A solved two-source experiment in the represented theory

This is a conditional calculation in the flat linearized Einstein branch, performed before any identification of the scalar D2 orbit with a graviton. Use one spatially normalized real standing Fourier mode with $k\ne0$, $\omega=|k|$, $c=1$, and transverse trace-free orthonormal polarizations $E_+,E_\times$ extended by zero temporal components. A spatial stress $T=\sum_A T_A(t)E_A$ times that spatial mode with $T^{0\mu}=0$ is conserved at flat linear order by transversality. It is a test source, not a claim to have generated a physical material. Project both stress and strain in the same unit basis.

Let $h=\delta g^{\rm TT}$, $h_A=E_A:h$ and define $q_A=h_A/\sqrt{32\pi G_N}$. This choice reverses the sign of the canonical field of r19 (3.157) when $\kappa_q$ is positive. On the matched Einstein–Hilbert branch, §4 gives the modal action
$$
\int dt\sum_A\left[\tfrac12\dot q_A^2-\tfrac12\omega^2 q_A^2+
\tfrac12\sqrt{32\pi G_N}\,q_A T_A\right].
$$
The canonical commutator and harmonic vacuum of r19 §3.54 in these units then give the two independent quantities
$$
\boxed{\frac{\delta\langle h_A(t)\rangle}{\delta T_B(t')}=
16\pi G_N\,\delta_{AB}\,\Theta(\Delta t)
\frac{\sin(\omega\Delta t)}{\omega},\qquad
\langle h_A(t)h_B(t')\rangle_0=
\frac{16\pi G_N\hbar}{\omega}\delta_{AB}e^{-i\omega\Delta t}.}
$$
Here $\Delta t=t-t'$. The first equality follows by solving the forced oscillator with retarded data. The second follows from the annihilation part times the creation part in the vacuum. The source couples to $h/2$, so the first expression is $(i/2\hbar)\Theta(\Delta t)\langle[h_A(t),h_B(t')]\rangle$. The response jumps in its first derivative, not in its value. Do not use the discrete D2 one-step jump in its place.

The **required bridge patterns** are explicit. For constant $\Xi,A$ over this mode set
$$
D_A=A_{\rm gain}^{-1}\Xi^{-1}E_A\Xi^{-T},\qquad
\delta W=\sum_{a=+,\times}D_a h_a,\qquad A_{\rm gain}=\mathrm{AdjGain}.
$$
Here the subscript $a$ labels a polarization, independent of the gain. With spatially varying channel maps these equations apply pointwise before taking a Fourier component. In the full open chart the two patterns are linearly independent since $\mathcal J D_a=E_a$. For the bridge response replace $\delta_{AB}$ in the first formula by $D_B$. For the unsymmetrized bridge covariance replace it in the second by $\sum_a D_a\otimes D_a$. This constructs both responses without choosing a relative coupling. At a flat spatial reference with unit lapse and fixed density and shift the same pure TT mode requires $\delta C=-h$ to first order. All three descriptions can therefore be compared **on the very same signal**.

This is linear tangent quantization. Exact unbounded oscillator fluctuations are not confined to an arbitrarily small patch of positive weights. A weak-field calculation cannot establish global support or a finite-site Fock algebra. The independent native test is to evaluate the derivative at GR QMO lines 63262–72 with actual matter-to-source and clock maps, and compute the unordered two-time covariance in the actual state. Neither choosing that derivative from the answer nor defining the vacuum by the requested covariance passes the test. A classical forced response alone does not determine quantum noise.


## Context

For the general role of the measure and sources under field redefinition see [Criado and Pérez-Victoria, 1811.09413](https://arxiv.org/abs/1811.09413). For the low-energy effective-theory interpretation see [Donoghue, gr-qc/9405057](https://arxiv.org/abs/gr-qc/9405057). The two determinant formulas, their comparison and the application to this archive are calculations in this note. The references do not assess aera.

