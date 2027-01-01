# Where the two amplitudes live

*New calculations for the pinned network. The graph topology and two marks come from ER98 and [ER99](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER99/winding_check.py#L14-L74). The use of the same undirected unit weights for the QMO wave rule is a controlled hypothesis. The angular construction in §4 is a second, conditional realization of that rule.*

## 1. The strength of the doublet at rest

Use $U,G,W,L,Y$ from back_er.md, $P=UG^{-1}U^T$ and $p=U(a,b)^T$. Extend the shear reading to an arbitrary site perturbation $f$ by

$$
 F f=\mathrm{TF}\left(G^{-1/2}U^T
 \frac{\operatorname{diag}(f)W+W\operatorname{diag}(f)}2 UG^{-1/2}\right),
$$

where TF removes the two-dimensional trace. At equal memory this is the common derivative of every differentiable symmetric idempotent endpoint rule. Minimum and maximum have no two-sided derivative in general. Their *centered difference quotient* at equal memory does give the same mean slope, since $\max(x,y)+\min(x,y)=x+y$. This centered test alone cannot justify linear response for a one-sided physical update.

On the doublet the trace is already zero. Its determinant from back_er.md gives

$$
 \|Fp\|_F^2=\frac{a^2+ab+b^2}{24}=\frac{\|p\|^2}{384}.
$$

Polarization of this identity and equality of dimensions give $FPF^*=I_2/384$. Thus $\sqrt{384}F$ restricted to this eigenspace is isometric. This scale follows from the two declared norms. No gravitational coupling follows from it. Indeed

$$
 F(L-zI)^{-1}F^*=\frac{I_2}{384(3-z)}+\text{regular at }3,
 \qquad Y^TPY=\frac18\begin{pmatrix}2&1\\1&2\end{pmatrix}.
$$

Both inputs reach the doubly weighted pole. All three bridge differences annihilate it. The normalized constant eigenvector has zero $F$ response. This is a spectral pole in the graph variable $z$, distinct from a physical massless propagator and its normalization. The QMO formula $4\sin^2(\omega/2)=c_A^2\lambda$ gives a nonzero update frequency at $\lambda=3$ on the admissible positive-speed branch.

## 2. An exact multiplicity theorem at nonzero return phases

Retain the sign convention of replay/bands.py. Assign the three marked bridge phases $(1,e^{ix},e^{iy})$ in $Z_p$. This is a Fourier analysis of copies of the cell indexed by the two return counts. An off-diagonal entry from the tail to the head is minus its phase and the reverse is the conjugate. Diagonal degrees are unchanged.

Let $u,v$ be the two bead amplitudes, $L_b$ the isolated bead Laplacian, $E$ the 12-by-3 selector of sites $0,2,4$, $M$ the first twelve rows of $U$, and $w=E^Tv-Z_pE^Tu$. The equations at eigenvalue 3 are

$$
 (L_b-3I)u-EZ_p^*w=0,\qquad (L_b-3I)v+Ew=0.
$$

Direct elimination gives $\ker(L_b-3I)=\operatorname{im}M$. The rows of $R=E^TM$ are $(-1,-1),(1,0),(0,1)$, so $\operatorname{im}R=\mathbf1^\perp$. Multiply both equations by $M^T$. Both $w$ and $Z_p^*w$ must be multiples of $\mathbf1$. Unless both phases are trivial, this forces $w=0$. Therefore $u=Ma,\ v=Mb$ and $Rb=Z_pRa$. The two distinct planes $\operatorname{im}R$ and $Z_p\operatorname{im}R$ in complex three-space meet in one line. Since $R$ is injective, **the multiplicity is exactly one at every nontrivial phase**. At zero phase it is two, as verified independently from the characteristic polynomial.

## 3. The branch that moves

Set the two phases to $(tx,ty)$ for a fixed real direction. Write $L(t)=L+itJ+t^2K_2+O(t^3)$, with $J_{ij}=-\theta_e=-J_{ji}$, $(K_2)_{ij}=(K_2)_{ji}=\theta_e^2/2$ on the two marked bonds for $\theta_e=x,y$, and zero elsewhere. Then $U^TJU=0$. Define $S=(L-3I+P)^{-1}-P$. The first-order component orthogonal to $U$ for initial vector $Uq$ is $-iSJUq$. Substitution into the second-order equation gives the generalized eigenproblem

$$
 U^T(K_2+JSJ)U q=\eta G q,\qquad
 U^T(K_2+JSJ)U=\frac3{13}\begin{pmatrix}x^2&xy\\xy&y^2\end{pmatrix}.
$$

The inverse on the isolated complement is regular near zero, so the reduced expansion gives the two quadratic shifts. The generalized determinant vanishes and the trace after multiplication by $G^{-1}$ is $(x^2-xy+y^2)/52$. One eigenvalue is exactly 3. The other is

$$
 \lambda_2(t)=3+\frac{t^2}{52}(x^2-xy+y^2)+o(t^2).
$$

All other eigenvalues at the origin are simple. By continuity there is an open set of simple spectra near the origin. Repetition over any open patch of both phases would make the characteristic discriminant, a trigonometric polynomial, identically zero. This is impossible. Even adding a third independent mark cannot restore exact degeneracy on a full open patch of three phases for this scalar model, since setting that third phase to zero recovers the contradiction.

More decisively for long wavelengths, the only eigenvalue approaching zero for this finite connected scalar cell is the constant branch. Its coefficient is

$$
 \lambda_0(t)=\frac{t^2}{24}(x,y)Z^{-1}(x,y)^T+o(t^2)
 =\frac{t^2(73x^2-73xy+65y^2)}{4964}+o(t^2).
$$

This agrees with the independent resistance calculation in return_metric.md. Taking signed gradients alone cannot add a second nonzero branch. The positive spectra of $D^*D$ and $DD^*$ coincide including multiplicities, since $D/\sqrt\lambda$ and $D^*/\sqrt\lambda$ are inverse isometries there. This argument need not apply to an independent one-form dynamics with additional terms.

The [ER–Time Shell checkpoint, §7](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L236-L297) also gives changing-weight candidates. Linearize D2 at a spatially constant stationary amplitude and fixed $r_e=r_{e,*}$. The weight variation multiplies a zero gradient. The edge equation reduces to $I_e\Delta_n^2\delta r_e+2\nu_e r_{e,*}^2\delta r_e=0$, with no spatial coupling. D4 supplies one collective oscillator. Neither linearization adds the second moving acoustic channel here. Other backgrounds, dynamical marks and other operators require their own tests.

## 4. Work backward from the two physical components

The [Helicon angular symmetry](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63962-L63982) and [the directional moment of r19](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0034-C19.md#L42822-L42838) suggest a sharper question. What angular signal is needed for a given trace-free screen tensor? Fix a nonzero propagation direction and a physical transverse orthonormal screen. Assume a local scalar profile $f_i(\theta)$ on unoriented lines at each site, with measure $d\theta/\pi$ on $[0,\pi)$. Write $n=(\cos\theta,\sin\theta)^T$, $D(\theta)=nn^T-I/2$ and use the normalized moment

$$
 Sf=2\langle f D\rangle,\qquad (S^*H)(\theta)=2 n^TH n
$$

for symmetric trace-free $H$. The second formula follows by the Frobenius inner product. With $H=\left(\begin{smallmatrix}a&b\\b&-a\end{smallmatrix}\right)/\sqrt2$, its preimage is $\sqrt2(a\cos2\theta+b\sin2\theta)$. Direct integration gives $SS^*=I$, $S^*S=P_{|m|=2}$. The preimage shown has minimum norm because every other one differs by an orthogonal kernel vector. The factor 2 is fixed by isometry in these norms. A discrete angular measure or different kinetic inner product needs a new Gram calculation.

Physical rotations translating the angle by $\psi$ rotate the two coefficients by $2\psi$. In fact any linear equivariant map from scalar profiles to this screen annihilates every Fourier mode except $m=\pm2$, by comparing the rotation phases for every angle. The half-turn condition alone permits all even harmonics. It supplies neither the physical axis nor independent sine and cosine data. On three equally spaced unoriented lines the fourth harmonic aliases the second with reversed sign of its sine component. Three colors alone cannot select that spin.

**Conditional propagation theorem.** Suppose the two second-harmonic initial profiles are independently admitted, the angular coordinate transforms by the physical screen rotation, the QMO recurrence acts with the same weights at each angle, and the actual radiative projection equals the indicated moment in matched normalization. The moment then commutes with every spatial update because it acts only on the angular variable. Every scalar eigenfunction $v_k$ on the cell lifts to $v_k\sqrt2\cos2\theta$ and $v_k\sqrt2\sin2\theta$. On a unit-norm acoustic eigenfunction the paired spectral numerator in the projected screen is $I_2$ after restriction to that spatial mode. The two amplitudes travel on the *same* acoustic branch, with the same speed and zero-frequency limit, and transforming to circular combinations gives weights $\pm2$. The result holds mode by mode. It does not construct a global choice of transverse screen across all directions or a nonlinear constraint theory.

**If frames vary.** For unitary angular transport $T_{ij}$ on the harmonic pair the zero-phase energy is $\sum w_{ij}\|f_j-T_{ij}f_i\|^2$. Its kernel consists of parallel sections. On a connected graph these correspond exactly to values at one vertex fixed by every loop transport. Transport along a tree constructs the section and the remaining edges impose the loop tests. Two independent zero modes require identity holonomy on this pair. With a parallel frame the operator becomes two copies of the scalar operator, including marked phases. The [source frame convention](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L65739-L65779) telescopes along closed loops if $G_{uv}=\rho_v\rho_u^{-1}$ and the pair carries a representation of that transport. The source labels its configuration correspondence as proposed. It does not identify this representation on the radiative sector.

## 5. The decisive comparison

Compute the angular profile and the physical metric on the **same** two allowed perturbations of one History. Compute $S$ on the independent angular outputs and the normalized transverse part of $D\Pi_T(I-A_0)^{-1}B_0$ on the corresponding native inputs. Compare them after fixed frame, units and phase choices. Both columns must agree, the pole must survive the actual source and detector maps, and the other modes must obey the constraints. ER200's common-witness requirement forbids combining a successful projection from one realization with a successful transport from another. This is a way to test the candidate without choosing weights to reproduce the desired tensor.

Run `python -B bands.py` for the finite graph and `python -B angular.py` for the continuous projection. The latter establishes the conditional algebra. No angular data were imputed to ER98.

## 6. Test the angular assumption on the actual corrected returns

Use the 33 row vectors $r_e$ and the unit cell $Z$ from return_metric.md. Take $s_e=r_e Z^{1/2}$ so $\sum_e s_e^Ts_e=I$. All 33 are nonzero. The energy weights $p_e=\|s_e\|^2/2$ form a probability distribution. This is the angular sampling obtained from the **whitened cone energy**, introduced as a diagnostic. It is not an assumption about the real distribution of physical orientations.

For the unoriented line angle $\theta_e$ of each $s_e$, put $v_e=(\cos2\theta_e,\sin2\theta_e)^T$. Feeding the two angular coefficients through the point samples of §4 and back through the raw discrete moment gives

$$
 M_2=2\sum_e p_e v_e v_e^T,\qquad
 \operatorname{spec}(M_2)=\{1-\rho,1+\rho\},\qquad
 \rho=\left|\sum_e p_e e^{4i\theta_e}\right|.
$$

The eigenvalues follow by expanding the double angles and taking the two eigenvalues of a trace-free two-by-two matrix. Only dot products of the $s_e$ are needed to evaluate $\rho^2$, using $\cos4x=8\cos^4x-8\cos^2x+1$. The exact result is

$$
 \rho^2=\frac{50025584896}{3154158240025},\qquad
 1-\rho\simeq0.874063,\qquad 1+\rho\simeq1.125937 .
$$

The two harmonic coefficients can be recovered by applying $M_2^{-1}$ to this moment for a pure second harmonic. A single common gain cannot make the raw fixed-sample map an isometry. This recovery does not establish angular band limitation or the physical operation of the inverse.

**A stricter test.** Can one common function of direction alone supply the arithmetic changes from the two memory amplitudes? The corrected vectors on $0\to1$ and $1\to2$ coincide. So do those on $2\to3$ and $3\to4$. Subtracting the corresponding pair of changes in strengths gives

$$
 \begin{pmatrix}-1&-1/2\\1/2&-1/2\end{pmatrix}
 \begin{pmatrix}a\\ b\end{pmatrix}.
$$

Both differences must vanish for a shared direction-only law. The determinant is $3/4$, so the sole solution is zero. The two memory changes observed on this control therefore require additional site or edge information at the bond level. This does not forbid a site-dependent angular field or equality of a projected aggregate. Run `python -B directions.py` for both exact tests.
