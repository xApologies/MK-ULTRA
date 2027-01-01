# One local variation that detects two gravitational profiles and a matter source

**Roadmap pages 4–5 · A second exact test of the same matched phase action.** This example carries a null matter flux and two arbitrary gravitational wave profiles in one metric. Its special structure lets us replace the nine tests in gravity.md by a single family of compactly supported variations. The choice of direction matters. Varying only the metric component used to write the solution misses the field equation completely.

## Inputs and scope

Use precisely the sector in gravity.md §4, with $c=1$, $\kappa=8\pi G_N$, positive PhaseKin $b$, zero potentials, $\Lambda=0$, constant positive chromatic kinetic matrix, $\chi=0$, and no additional stresses in this matched test. Use a smooth local real lift $\tau(u)$ of the phase. Gravitational profiles will be independent boundary data. The assumptions here concern resolved fields and an adopted action. No extra microscopic update is posited.

Set $u=(t-z)/\sqrt2$ and $v=(t+z)/\sqrt2$. Use the flat reference with zero phase gradient, unchanged chromatic metric term and fixed covector columns $\Xi=(dt,dz,dx,dy)$ in those coordinates. Write $c_\pm=(1,\pm1,0,0)^T/\sqrt2$ so that $\Xi c_-=du$, $\Xi c_+=dv$. In the open local four-channel interpretation of (2.17), consider

$$
W-W_{\rm ref}=w(u,x,y)c_-c_-^T,\qquad
H=\alpha_\tau(\tau')^2+\lambda w,\qquad
ds^2=-2du\,dv+dx^2+dy^2+Hdu^2 .
$$

Here $\lambda$ is the nonzero metric gain, and $\alpha_\tau$ the phase coefficient. Restrict to a patch where all entries remain strictly positive. In particular $|w|<2\min(W_{{\rm ref},tt},W_{{\rm ref},zz},W_{{\rm ref},tz})$ suffices given an interior background in this coframe. The condition is local. It provides no lift through an enforced zero-weight white state. A change of reference, a varying coframe or extra restrictions would require an independent check.

## What the equations actually test

In the null chart the metric determinant is $-1$, and $g^{uu}=0$, $g^{uv}=-1$, $g^{vv}=-H$. Therefore $\partial\tau$ is null and $\Box_g\tau=-\partial_v\tau'=0$. Equations (2.28–33) give

$$T=b(\tau')^2du^2,\qquad \nabla_\mu T^{\mu\nu}=0.$$

The only potentially nonzero Christoffel entries, up to lower-index symmetry, are $\Gamma^v_{uu}=-H_u/2$, $\Gamma^v_{ui}=-H_i/2$, $\Gamma^i_{uu}=-H_i/2$ for $i=x,y$. Direct substitution in the curvature definition gives

$$
R_{uiuj}=-\tfrac12 H_{ij},\qquad
G_{uu}=-\tfrac12 (H_{xx}+H_{yy}),\quad \mathcal R=0.
$$

All other Einstein components vanish. Thus $\mathcal E_{\mu\nu}=G_{\mu\nu}-\kappa T_{\mu\nu}$ has at most one nonzero component, $\mathcal E_{uu}$. After raising indices only $\mathcal E^{vv}=\mathcal E_{uu}$ can be nonzero.

**Blind direction.** The test $\delta W=f c_-c_-^T$ produces $\delta g=\lambda f\,du^2$. Hence $\mathcal E^{\mu\nu}\delta g_{\mu\nu}=0$ for every $H$, including $w=0$ at nonzero flux. The pure phase metric increment $\alpha_\tau(\tau')^2du^2$ has zero transverse Hessian and cannot by itself account for the nonzero phase stress. Restricting the action to this ansatz before varying would hide the failure.

**Detecting direction.** At that same configuration allow $\delta W=f c_+c_+^T$ for an arbitrary smooth compactly supported $f(u,v,x,y)$, at fixed phase and coframe. This tests $\delta g=\lambda f\,dv^2$, with $\mathcal E^{\mu\nu}\delta g_{\mu\nu}=\lambda f\,\mathcal E_{uu}$. The family of variations leaves the transverse area fixed and departs from the trial ansatz. Equation (2.233) requires the explicit weight derivative on this direction as well. If its density is $B_W$, stationarity implies

$$
\mathcal E_{uu}=\frac{2\kappa}{\lambda}c_+^TB_Wc_+.
$$

This gives an especially small test of the missing explicit action. When that projection vanishes, local stationarity forces the entire Einstein equation in this family. The matched calculation has no explicit weight action. An actual native action must pass the stated test with its own source included. If both null weight directions are admitted, the blind direction separately requires $c_-^TB_Wc_-=0$. For explicit dependence solely through a graph Laplacian the two projections are opposite because the diagonal weight derivatives vanish. In that special case the first stationarity condition eliminates the second explicit projection automatically. No inference to a general $S_{ER}$ follows.

**A self-weight test that preserves both determinant branches.** There is an even simpler option in this aligned four-channel chart. Write $e_t=(1,0,0,0)^T$ for the channel whose covector is $dt$. Take only $\delta W=f e_t e_t^T$, so $\delta g=\lambda f\,dt^2$. This leaves the full spatial metric and every induced fixed-time patch unchanged. Since $dt=(du+dv)/\sqrt2$,

$$
\mathcal E^{\mu\nu}\delta g_{\mu\nu}=\frac{\lambda f}{2}\mathcal E_{uu},
\qquad
\mathcal E_{uu}=\frac{4\kappa}{\lambda}(B_W)_{tt}
$$

at stationarity on every such test. For explicit dependence at fixed metric and fields only through $L(W)=\operatorname{diag}(W{\bf1})-W$, the identity $L(W+f e_t e_t^T)=L(W)$ makes $(B_W)_{tt}=0$ exactly. **One independent local self-weight variation then suffices to recover the entire sourced equation on this family**, even with an explicit Laplacian action. No claim about stationarity on other tests follows. A graph action entering the metric variation can also contribute to $T$. The exact solution below uses the specified phase source alone.

This illustrates a physical distinction. A self-weight variation can test the lapse of the resolved metric while leaving a fixed-clock graph wave operator unchanged. The cone of the varied metric changes. If equality to that graph cone is required for all off-shell configurations, this independent variation is unavailable unless other ingredients also change. Equality only on physical solutions has a different implication. No source rule is assumed to choose one interpretation. A single constant time weight on a finite graph would test only an integrated residual.

## Exact solution and independent readout

The matched equation for the weight is $\lambda\Delta_\perp w=-2\kappa b(\tau')^2$. Retain the quadratic transverse family. A particular solution and two homogeneous solutions give

$$
\lambda w=-\frac{\kappa b(\tau')^2}{2}(x^2+y^2)
        +a_+(u)(x^2-y^2)+2a_\times(u)xy .
$$

The source coefficient follows from $\Delta_\perp(x^2+y^2)=4$. The last two polynomials have zero transverse Laplacian. They parametrize independent admissible smooth profiles in this differential equation. Other harmonic terms may be allowed by different boundary data. In particular the construction does not predict the profiles. In length coordinates $a_+$, $a_\times$ and $\kappa b(\tau')^2$ all have inverse-length-squared units.

In the transverse basis the curvature matrix is

$$
\mathcal T_{ij}=R_{uiuj}=
\frac{\kappa b(\tau')^2}{2}I_2-
\begin{pmatrix}a_+&a_\times\\a_\times&-a_+\end{pmatrix}.
$$

The trace gives the matter term, $(\mathcal T_{yy}-\mathcal T_{xx})/2=a_+$ and $-\mathcal T_{xy}=a_\times$. A transverse frame rotation conjugates the trace-free matrix, giving the double-angle transformation. This is an exact finite-amplitude curvature identity with the stated null-coordinate normalization. A timelike detector with no transverse velocity at the event measures this screen curvature times $(du/ds)^2$ in proper time $s$. No geometric-optics expansion was needed. A single complex scalar amplitude at a fixed full Fourier covector would still be insufficient. Here two independent transverse spatial profiles supply two entries of the Hessian. No microscopic generator or quantum normalization follows.

## Compatibility with the conditional metric

In the original $(t,z,x,y)$ chart, wherever $H>-2$,

$$
\gamma=\operatorname{diag}(1+H/2,1,1),\qquad
N^2=\frac{2}{2+H},\qquad \beta^z=-\frac{H}{2+H}.
$$

For the fixed $(x,y)$ patch, the area determinant stays one, and the transverse block of $C=N^2\gamma^{-1}$ is $N^2I_2$. The patch square root therefore returns $N^2$. In contrast the full spatial determinant is $1+H/2$. In the three-dimensional ER200 interpretation with unit reference determinant and $\alpha_s\ne0$, consistency would require $r=(1+H/2)^{-1/(2\alpha_s)}$. The two density hypotheses differ. The $dv^2$ test generally changes the full spatial volume, while the $dt^2$ test preserves it. The cone here was computed from the displayed metric, so this is a consistency check only.

Together with the distinct static annulus in gravity.md this establishes two sourced tests of a common readable action and the same calibrated decoder formula. It leaves open whether an evolving native History supplies the coframe, both weight variations, source, boundary data and wave dynamics of either case. The null flux here is not a static source.

**Sources and replay.** See the pinned source table in gravity.md §5, especially r19 (2.17), (2.27–33), (2.75–79), (2.93) and (2.233). Run **python -I -B check_mixed.py** in the same directory as check_gravity.py and compare mixed_checks.txt. The symbolic check starts with arbitrary $H$ and differentiates the metric independently of the proposed solution.
