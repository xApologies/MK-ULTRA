# When nine variations suffice for the sourced Einstein equation

**Roadmap page 5 · New conditional result using r19 and the QMO.** Fix the density measurement while comparing nearby configurations. This can leave one component of the field equation untested by metric variation. Conservation determines it if the surface to which the density belongs bends in a suitable way. A static spherical patch even works in a spacetime where the spatial slices have zero extrinsic curvature.

The calculation uses the **matched action** and a specified local variation space. The recovered repository does not yet supply a physical reason why History admits that space or why the explicit ER variation passes the test below. No numerical coefficient is fitted. P1 plays no role.

## 1. Precisely which metric variations are required

Use the common calibrated chart of ER200. Write $n=N^2>0$, $\gamma>0$, $C=n\gamma^{-1}$ and $ds^2=-n\,dt^2+\gamma_{ij}(dx^i+\beta^i dt)(dx^j+\beta^jdt)$. Suppose the historical law (4.25) measures one specified spatial determinant. Let $U$ be a fixed rank-$d$ matrix of spatial tangent columns, $d=2$ for a fixed-time patch or $U=I_3$ for the entire spatial block. The density ratio $r$ and reference determinant $D_v$ give

$$
D=D_v r^{-2\alpha_s}=\det(U^T\gamma U),\qquad
n=\left[\frac{D}{\det(U^TC^{-1}U)}\right]^{1/d},\qquad \gamma=n C^{-1}.
$$

This preserves ER200's cube root in three dimensions and the distinct patch square root in two. The coefficient $\alpha_s$ is the shell coefficient. Hold $D$ fixed **under the variations**. It can change with position and time. Hold the foliation, patch and coordinate identification fixed as well.

Extend $U$ by a zero time row to obtain $e$ and write

$$P^{\mu\nu}=[e(e^Tge)^{-1}e^T]^{\mu\nu},\qquad
P^\mu{}_\nu=P^{\mu\rho}g_{\rho\nu}.$$

The mixed tensor is an orthogonal projector. Differentiating the logarithmic determinant gives $P^{\mu\nu}\delta g_{\mu\nu}=0$. Conversely, every compactly supported metric variation with this one restriction is obtained from independent variations of the six entries of $C$ and the three entries of $\beta$ at fixed $D$. Indeed the inverse map on this level surface reads $\gamma=g_{ij}$, $\beta=\gamma^{-1} g_{i0}$, $n=-g_{00}+\beta^T\gamma\beta$ and $C=n\gamma^{-1}$. Both maps are smooth local inverses, including for nonzero shift. This establishes rank nine **in measurement coordinates**. It does not identify nine independent native controls.

The operative hypothesis is that the actual first variation can lift every such local test at fixed matter fields, with boundary terms controlled. A choice of nine global constants on a graph is insufficient. At fixed covectors $\Xi$, fixed non-ER context and nonzero gain $\lambda$, the open four-channel resolved-field branch (2.75–79) has the explicit lift

$$\delta W=\lambda^{-1}\Xi^{-1}\delta g\,\Xi^{-T}.$$

It is available when the weights really are local fields, $\Xi$ is invertible and the requisite two-sided variations are admissible. A zero weight or an imposed relation among weights can invalidate it. For variable context, apply the full differential, including the covector and gain terms.

## 2. Test the explicit ER derivative before applying conservation

Use $c=1$, $\kappa=8\pi G_N$, and constants $\kappa,\Lambda$. Let $T$ be the complete independently varied Hilbert stress, including retained interactions once. Define $\mathcal E^{\mu\nu}=G^{\mu\nu}+\Lambda g^{\mu\nu}-\kappa T^{\mu\nu}$. The covariant metric derivative of (2.91–93) is $-\sqrt{-g}\mathcal E^{\mu\nu}/(2\kappa)$. Equation (2.233) also has an explicit weight derivative at fixed $g$.

For the invertible lift just displayed, let $B_W$ denote that explicit variational derivative **density** in symmetric Frobenius pairing, after integration by parts. Define

$$
Z=\lambda^{-1}\Xi^{-T}B_W\Xi^{-1},\qquad
Z_{\rm tan}=Z-\frac{g_{\mu\nu}Z^{\mu\nu}}{d}P.
$$

The condition $Z_{\rm tan}=0$ is necessary and sufficient for this explicit term to pair to zero on all nine lifts. The subtracted multiple uses $g:P=d$. It need not be an orthogonal projection with respect to a Euclidean norm. If the condition fails, stationarity instead implies $\mathcal E=(2\kappa/\sqrt{-g})Z+pP$. Conservation of the source alone then gives no general reason for $\mathcal E$ to vanish. On a different lift, test the explicit derivative on that actual lift. The test never authorizes deleting an unknown $S_{ER}$.

**Application to a proposed shortcut.** If the only explicit dependence is through $L=\operatorname{diag}(W{\bf1})-W$, then $(B_W)_{ii}=0$ because diagonal weights cancel. Passing the test requires $B_W$ proportional to $\Xi^TP\Xi$, a nonzero positive semidefinite matrix with at least one nonzero diagonal entry. Consequently $B_W=0$ is necessary in this case. For the fixed-graph modal action (2.5) alone, the derivative at fixed real amplitudes with respect to an independent edge $i<j$ is $-s^2\sum_n(f_i[n]-f_j[n])^2/2$. With $s\ne0$ this vanishes only for equal endpoint values at all sampled steps. Thus treating that term alone as a local explicit weight action with freely varied entries would obstruct this route for a nonuniform mode on a connected graph. The source itself distinguishes that discrete amplitude action from the full native gravitational action. Its original finite graph does not supply the local variations.

## 3. Proof that the remaining component vanishes

Assume the nine lifts exist, the explicit term passes, and the action is stationary on them. Pointwise duality with compactly supported tests gives $\mathcal E^{\mu\nu}=pP^{\mu\nu}$. The coefficient $p$ is a residual in curvature units. It is distinct from physical matter pressure.

Assume independently that $\nabla_\mu T^{\mu\nu}=0$ on this branch. For example, use all matter equations and the invariant matter action as in (2.178), retaining any nondynamical-background terms. Contracted Bianchi gives

$$
0=P^{\mu\nu}\partial_\mu p+p\,\nabla_\mu P^{\mu\nu}.
$$

Write $H=(I-P)\operatorname{div}P$, using the mixed projector for the vector projection. The normal part is $pH=0$. On any differentiable curve with tangent $v$ in the planes, the tangential part gives

$$\frac{dp}{ds}=-p\,g(v,\operatorname{div}P).$$

Uniqueness of the scalar linear equation propagates a zero along every such curve. Therefore $H\ne0$ at one point of every connected smooth leaf suffices for the full sourced Einstein equation on those leaves. A verified zero residual at one boundary point per leaf also suffices with continuous extension. For a smooth distribution tangent to submanifolds, $H$ is the trace of their second fundamental form. In a tangent orthonormal frame the normal projection removes the frame-divergence terms, leaving the sum of the normal components of $\nabla_{e_a}e_a$. Use the nonzero **vector**, since a nonzero normal can be null. For a two-dimensional patch, the assumptions require an actual smooth family of such planes through the region and local tests throughout it. Data on one isolated surface do not imply a bulk equation.

**Spatial block.** For $d=3$, let $u$ be the future unit normal, $K=-\nabla_\mu u^\mu$ in the r19 convention. Then $P^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu$, and $\nabla_\mu P^{\mu\nu}=-Ku^\nu+a^\nu$ with $a_i=D_i\log N$. Indeed $u_\mu=-N\partial_\mu t$ gives this acceleration by differentiating and projecting. The equations reduce to

$$Kp=0,\qquad D_i(Np)=0,\qquad
NK=D_i\beta^i-\partial_t\log\sqrt{D_v}+\alpha_s\partial_t\log r.$$

The final identity follows from (2.124). A nonzero value of this measured combination somewhere on each slice suffices. One can extend by continuity to isolated exceptional slices.

For an error estimate write $\mathcal E=F+pP$, with the spatial trace of $F$ removed to define $p$. Set $Q^\nu=\nabla_\mu F^{\mu\nu}+\kappa\nabla_\mu T^{\mu\nu}$. At a point $x_0$ with $K\ne0$, $Kp=-u_\nu Q^\nu$. Along a spatial path $\Gamma$ from $x_0$ to $x$, $D_i(Np)=-N Q_i$. Hence

$$
|p(x)|\le \frac{N(x_0)|u\cdot Q(x_0)|/|K(x_0)|+\int_\Gamma N|Q_\parallel|_\gamma\,ds}{N(x)} .
$$

A small residual in the nine measured components alone gives no such bound without derivative control.

**Sharp limitation.** In the static product $-dt^2+a^2d\Omega_3^2$ with vacuum and $\Lambda=3/a^2$, direct curvature gives $\mathcal E^{\mu\nu}=2P^{\mu\nu}/a^2$. Every fixed-spatial-volume test vanishes, the source is conserved and $K=0$, yet the full equation fails. This is an exact counterexample to promoting the unrestricted rank-nine claim.

## 4. A nonzero static source and tensor directions in the same example

This check uses the matched Einstein action and the existing phase–chromatic action (2.27) with $W_\tau=U=0$, a positive constant chromatic metric and $\chi=0$. Write $b>0$ for PhaseKin. Take a local phase lift $\tau=\omega t$ with $\omega\ne0$ and set $\Lambda=0$. The derivative mixing can be retained. Both $\chi$ and its derivatives vanish, so equations (2.29–31) reduce to $\Box_g\tau=0$ and seven zero residuals. The scalar equation holds for any static diagonal metric of the displayed form below. This is a test of the specified source sector without extra stresses, not a claim that the native ER stress vanishes.

Use an annulus away from zero radius, in an angular chart away from the poles. Consider the static spherical family

$$ ds^2=-F(R)dt^2+A\,dR^2+R^2d\Omega_2^2,\quad F>0,\quad A>0\ \text{constant}.$$

The constant radial coefficient is a restriction of the example. The phase stress from (2.28) gives $\rho=p_m=b\omega^2/(2F)$ in the static orthonormal frame. The source is independently conserved by (2.33).

At the level of the resolved decoder (2.17), one possible chart uses $\Xi=(dt,dR,Rd\theta,R\sin\theta\,d\varphi)$ as columns, flat reference in the same angular coordinates, zero reference phase gradient and unchanged chromatic metric term. At the spherical configuration write $W-W_{\rm ref}=\operatorname{diag}(w_t(R),w_R,0,0)$. Then $F=1-\alpha_\tau\omega^2-\lambda w_t$, $A=1+\lambda w_R$. This only relates representations on an open admissible weight domain. The required variations are those of the full local theory before imposing spherical symmetry. The two diagonal entries alone do not furnish the nine tests.

Use the two-dimensional angular plane as the hypothesized fixed-area reading. Its determinant is $R^4\sin^2\theta$ and $H^R=-2/(AR)\ne0$, obtained from the two angular Christoffel coefficients. Holding the area fixed still permits independent $tt$ and $RR$ tests. Direct curvature and these two equations give

$$
\frac{1/A-1}{R^2}=-\frac{\kappa b\omega^2}{2F},\qquad
\frac{(1+RF'/F)/A-1}{R^2}=\frac{\kappa b\omega^2}{2F}.
$$

The first forces $F\propto R^2$. The sum then gives $A=2$, and substitution fixes $F=\kappa b\omega^2 R^2$. Conservation and the normal-divergence test imply the angular equation. Direct calculation checks it independently. In particular

$$
\rho=p_m=\frac{1}{2\kappa R^2},\qquad
\mathcal R=-\frac1{R^2},\qquad
R_{\hat t\hat\theta\hat t\hat\theta}=\frac1{2R^2}.
$$

**Two diagonal tests suffice in this static family.** A local time-channel self-weight variation probes the first equation and leaves the spatial block fixed. Once it gives $F=B R^2$, the residual is diagonal with equal angular entries. In the fixed angular-area interpretation the second test is the local radial self-weight variation, which gives the second equation directly. If instead the full spatial determinant is fixed, take the local weight variation

$$
\delta W=\frac{f}{\lambda}\operatorname{diag}(0,A,-1/2,-1/2).
$$

In the stated coframe this gives a spatial trace-free metric variation. Its residual contraction divided by the arbitrary test function $f$ is $\mathcal E^R{}_R-\mathcal E^\theta{}_\theta=(2/A-1)/R^2$ because the matter pressure is isotropic. This follows by inserting $F=B R^2$ into the curvature calculation, which gives $G^\theta{}_\theta=1/(AR^2)$. Hence it forces $A=2$ and the first equation fixes $B=\kappa b\omega^2$. Direct substitution recovers every component without requiring nonzero expansion of the spatial slice. The stronger conclusion here uses the particular spherical source and radial ansatz, outside the general fixed-volume counterexample's assumptions about geometry.

Each of these tests leaves $L(W)$ unchanged exactly. Their explicit derivatives therefore vanish for any fixed-metric dependence solely through that Laplacian. They require local, two-sided control of those self-weights. As in mixed.md, imposing an independent fixed graph cone on every varied metric could prevent such control. The source calculation assumes no additional Hilbert stress. The spherical ansatz restricts the configuration being tested, not the admissible variations.

The last component in the displayed curvature result is a nonzero static tidal curvature in a local orthonormal frame. With length-valued $t,R$ and dimensionless phase, $\omega$ has inverse-length units and $\kappa b\omega^2$ has inverse-length-squared units. The source was varied before solving the equations. No measured density or wave cone was inferred as independent evidence. The solution is singular at the excluded center and is not an asymptotically flat Newtonian source.

**Same background, tensor principal part.** Put $B=\kappa b\omega^2$. Both radial covectors $k=(-\Omega,\pm\sqrt{2/B}\,\Omega/R,0,0)$ with $\Omega\ne0$ obey $g^{-1}(k,k)=0$. In the angular orthonormal coframe $e^1=R\,d\theta$, $e^2=R\sin\theta\,d\varphi$, the two tensors
$e^1\otimes e^1-e^2\otimes e^2$ and $e^1\otimes e^2+e^2\otimes e^1$ are transverse, trace free and area preserving. Their angular parts are independent and cannot be pure gauge at principal order because $k$ has no angular component. Freezing the second derivatives in the Einstein variation (2.96) gives (2.99) in a local inertial frame. Both tensors annihilate its principal symbol. The scalar Hilbert stress contains no second derivatives, and the scalar equation contains at most first derivatives of the metric. Thus no off-diagonal second-derivative term changes this calculation. The scalar symbol (2.239a) also has the same cone. These are principal amplitudes on a sourced classical background. This check supplies neither exact finite-frequency radiation nor an independent comparison to the ER wave operator, and the scalar sector remains present.

## 5. Source record and replay

Line references are for the repository snapshot at commit b64366b63976aba49dfb657ad3d87b3bd4ddfe14.

- Canonical QMO, api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md, lines 621–661, 3648–3683, 3787–3796, 4324–4336, 63185–63248 and 66401. The integration layer counts the ER action and stress. The section on the scalar action resolves that particular issue. The historical open-register items must be interpreted alongside later corrections.
- r19 framework/aera/r19/edition/chapters/0002-Gravity.md, lines 38–73, 252–298, 394–467, 1005–1050, 1183–1214, 1227–1263, 1309–1329, 1357–1378, 1556–1605, 2208–2219, 2898–2915, 2971–2988. The local four-channel lift is in §2.24 and the explicit derivative in (2.233).
- Same directory, 0004-DarkMatter.md, lines 374–406. Shell determinant and distinction between the two coefficients. The ER200 conditional metric supplement and the handoff's back_pole.md §5 give the two determinant branches.
- api/gr-qmo/checkpoints/expanded/Genesis_GR_Native_ER_Attachment/DERIVATION.md, lines 309–339. Genesis_GR_Endpoint_Closure_Assessment/DERIVATION.md, lines 244–287. The resolved and constant graph cases are separate.

Run **python -I -B check_gravity.py** with Python 3 and SymPy 1.14. The exact checks in checks.txt include a tilted two-plane within a spatial slice, nonzero shift, an arbitrary lapse function for the static equations, the full Christoffel-to-curvature calculation, the two null roots and the conserved static counterexample. The proof is analytic. These checks provide no microscopic input or experimental validation.
