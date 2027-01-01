# Can the Helicon orientation generate both polarizations?

**Result.** The retained-frame updates leave every relative transport unchanged. That branch cannot produce a time-varying physical polarization from its instantaneous frame-invariant orientation data alone. A more general pair of independent relative rotations does admit an explicit local lift of both components. The distinction can be tested directly on the inputs to a proposed ER update.

## Which rotations are available?

The [QMO angular rule](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63962-L63982) imposes a half-turn symmetry. The [Atlas quotient](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L6459-L6502) permits an actual permutation action on Helicon classes. The [QMO frame construction](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L65794-L65869) separately supplies an $SO(3)$ test branch. [r19 (32.380a–d)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L5026-L5065) retains its restricted fixed-geometry realization. [ER99 pp. 2, 5](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER99/aera_ER99_Space_Clock_and_Cone.pdf) distinguishes these frame changes, the two Riemann-address directions and the phase of the ordered pair. To compare with [r19 (1.127–131)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0001-Graviton.md#L1297-L1334) we must specify how a physical propagation direction selects a common oriented transverse plane. No identification of that plane with an internal frame, a Riemann chart or a phase is assumed below.

### The existing ordered pair supplies a screen frame

There is a constructive alternative to assuming an arbitrary polarization basis. Take the normalized ordered pair $(A,B)$ from [r19 (10.159)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0010-Transduction.md#L3041-L3075). The following new polynomial construction retains the source's sign of the third axis,

$$
n=(2\Re(A\bar B),2\Im(A\bar B),|A|^2-|B|^2),\qquad
m=(B^2-A^2,i(B^2+A^2),2AB),\qquad T=m m^T .
$$

Expanding with $|A|^2+|B|^2=1$ gives $n\cdot n=1$, $n\cdot m=m\cdot m=0$, $m\cdot\bar m=2$. Write $m=p-iq$. Then $p,q$ are orthonormal and $p\times q=n$. Thus $T=e^+-i e^\times$ is transverse and traceless. The real tensor $\Re[Z T]$ has independent coefficients $(\Re Z,\Im Z)$ on this screen. Swapping $A,B$ sends $m$ to $-\operatorname{diag}(1,-1,-1)m$, so the tensor transforms by the same rotation as the source normal.

**The angle is determined.** Rephasing the pair by $e^{i\delta}$ fixes $n$, sends $m$ to $e^{2i\delta}m$, and sends $T$ to $e^{4i\delta}T$. The screen rotates through $2\delta$. The tensor has weight two in the screen angle and **weight four in the Hopf phase**. A half-turn of the screen corresponds to a quarter-turn of that fiber. A change of chart representative requires $Z\mapsto e^{-4i\delta}Z$ for the same physical field.

This also gives a transport test. On the ER99 chart $(A,B)=e^{i\psi}(u+iv,1)/\sqrt{1+u^2+v^2}$, differentiation gives

$$
\frac{\mathrm{tr}(T^\dagger dT)}{4i}=4\alpha,
\qquad \alpha=d\psi+\frac{u\,dv-v\,du}{1+u^2+v^2},
\qquad d(4\alpha)=\frac{8\,du\wedge dv}{(1+u^2+v^2)^2}.
$$

An independently proposed screen transport can be checked against this connection if the inherited pair is claimed to generate it. This determines a basis and its phase law when $n$ is the physical wave direction. It does not generate a varying amplitude $Z$, identify that direction from ER dynamics or identify this connection with the separate Atlas connection.

### A frame change cannot supply a varying endpoint observable

A site re-expression acts by $\rho'_v=h_v\rho_v$ and $G'_{uv}=h_vG_{uv}h_u^{-1}$. For each edge define

$$D_{uv}=\rho_v^{-1}G_{uv}\rho_u.$$

Direct cancellation gives $D'_{uv}=D_{uv}$, including on curved connections. These matrices completely distinguish orbits under the full independent frame action on endpoint data. If two sets have equal $D$, the choices $h_v=\rho'_v\rho_v^{-1}$ relate them. The actual allowed moves can be a smaller set, but each still fixes $D$. The synchronized branch has $D_{uv}=I$ on every edge. A readout from $D$ and fixed context cannot oscillate along these moves. History still grows. An independent History-dependent response is outside this conclusion.

### A stronger obstruction even if relative rotations can change

Let a common physical rotation $S_\psi$ about the wave axis act on a finite list of relative rotations by simultaneous conjugation, holding edge labels fixed. This specifies a test of the physical identification. A differentiable covariant polarization $z=h_+ + i h_\times$ transforms actively as $e^{2i\psi}z$ and passively with the opposite sign.

At an isotropic background each $D_e^0$ commutes with every $S_\psi$. The tangent $\delta D_e(D_e^0)^{-1}$ is skew and transforms as an axial vector. Its longitudinal component has weight zero and its transverse pair weight one. For any equivariant differential into $z$, the longitudinal image must be fixed by every doubled rotation, hence zero. A half-turn negates the transverse input and fixes the output, so linearity kills that image too. Consequently **every differentiable equivariant polarization built only from these rotations vanishes to first order at such a background**. This covers the synchronized branch. A physical rotation also acting on spatial directions, on nontrivial class labels or on other tensor data has a different tangent space.

## An explicit second harmonic and a local inverse

The following construction is new. In a common screen frame let $t_\theta=(\cos\theta,\sin\theta,0)^T$. Probe the relative transport by $f_D(\theta)=t_\theta^T D t_\theta$. This is half-turn invariant with only a constant and the second harmonic,

$$
2f_D=D_{11}+D_{22}+\Re[z(D)e^{-2i\theta}],
\qquad z(D)=D_{11}-D_{22}+i(D_{12}+D_{21}).
$$

Indices here start at one. The symmetric traceless screen part of $D$ has plus and cross coefficients $\Re z/2,\Im z/2$. Direct substitution gives $z(S_\psi D S_\psi^T)=e^{2i\psi}z(D)$ and $z(D^{-1})=z(D)$. For a rotation by $\gamma$ around the unit axis $a$, Rodrigues' formula gives

$$z(D)=(1-\cos\gamma)(a_1+i a_2)^2.$$

This explains why a small tilt at identity produces a quadratic signal. An axial rotation alone gives zero at every angle.

Define $D(\phi,\gamma)$ by the in-plane axis $a=(\cos\phi,\sin\phi,0)$. Take two independent transports

$$D_1=D(t,\pi/2+r),\qquad D_2=D(\pi/2-t,\pi/2-r).$$

Their summed screen trace is fixed at two, while

$$S=z(D_1)+z(D_2)=2\sin r\cos(2t)+2i\sin(2t).$$

The corresponding coefficient in $\Re[Z T]$ is $Z=S/2$. At $r=t=0$ the Jacobian into $(\Re S,\Im S)$ is $\operatorname{diag}(2,4)$. For any $|S|<2$ choose $2t=\arcsin(\Im S/2)$ and $r=\arcsin[\Re S/(2\cos(2t))]$. This realizes both target coefficients exactly. The background has **zero net screen shear but two distinguished axes**. Its ordered microscopic pair is anisotropic. This is why the inverse is consistent with the obstruction. The source would have to realize independent changes of these transports and the proposed quadratic probe from a common local state. A fitted inverse alone only demonstrates that the representation is possible.

## Two further tests on a realization

**Class count and gap.** For an even $N$-cycle of equally spaced labels, the samples of $\cos 2\theta$ and $\sin 2\theta$ span two real dimensions exactly when $N$ does not divide four. The [illustrated four-cycle quotient in r19](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L5647-L5653) retains only one such dimension if successive labels are quarter-turns. A six-cycle with opposite labels identified can retain both. Discrete samples still alias harmonics differing by $N$. For a reversible circulant step with probabilities $p_j$, its $I-P$ eigenvalue on this sector is

$$\lambda_2=\sum_j p_j[1-\cos(4\pi j/N)].$$

It vanishes only for jumps supported on zero and the half-turn. An irreducible fixed six-cycle therefore gaps this doublet if added with positive coefficient to the spatial kinetic operator. The nearest-neighbor example gives $3/2$. This restriction concerns an additive angular term. The source does not require that choice.

**Transport instead of an additive angular term.** Suppose actual edges preserve oriented screens with vector phases $a_{uv}$ of unit modulus and $a_{vu}=a_{uv}^{-1}$. The induced spin-two connection transports $z$ by $a_{uv}^2$. On a connected finite graph with positive edge weights the associated energy $\sum_{uv} w_{uv}|z_v-a_{uv}^2 z_u|^2$ has real nullity two precisely when every loop has $\prod a_{uv}=\pm1$. Otherwise the nullity is zero. Indeed each edge square must vanish, transport fixes all values from a root and path independence is equivalent to the loop test. Thus a half-turn around a loop preserves the pair, while a quarter-turn destroys this exact zero mode. An exact finite zero mode alone does not prove a propagating massless continuum.

**What to extract next.** For a claimed physical example, retain $\rho,G$ and the ordered History before and after each step, the independent screen map and the admitted class action. Compute $D$, the rank of the two measured harmonic responses and the cycle phases. A nonzero result from unchanged $D$ must identify the extra changing datum that produced it. This test leaves the gravitational tensor condition of [r19 (1.81–83)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0001-Graviton.md#L848-L874) intact.

The companion `orientation_check.py` verifies the Hopf frame, phase law, induced connection, transformation, linear obstruction, inverse Jacobian, cycle ranks, example eigenvalues and triangle tests exactly with SymPy. The six-cycle and two-rotation examples are explicit mathematical controls.
