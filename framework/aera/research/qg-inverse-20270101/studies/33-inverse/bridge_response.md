# What a quantum bridge can and cannot carry

## 1. An uncertainty relation across consecutive cuts

Use the unforced signed D2 comparison of ER–Time Shell §7.1. Its status is exploratory in the GR QMO, lines 63307–19. Set $q=(H,r)$, $M=\operatorname{diag}(1_{\rm sites},I_e)$ with $I_e>0$, and, on a finite graph,

$$
V=\tfrac12 c_A^2\sum_{e=(i,j)}r_e^2(H_i-H_j)^2+
\tfrac14\sum_e\nu_e(r_e^2-r_{*,e}^2)^2.
$$

Take the unrestricted real coordinate representation with canonical action scale $\eta$ in the units of this discrete action. No value is assigned to it. With one native update as the time step, $U=e^{-ip^TM^{-1}p/(2\eta)}e^{-iV/\eta}$ gives exactly $p'=p-\nabla V$ and $q'=q+M^{-1}p'$ as operators on Schwartz space. See [the two-time note](qmo_note.md) for equivalent mass-normalized coordinates. The step is the quantization of the discrete rule itself. It need not be exact time-one evolution under the sum of these two Hamiltonians.

The following operator identities follow without linearizing the potential. Use $[a,b]=ab-ba$, $\{a,b\}=ab+ba$ and $W_e=r_e^2$.

$$
[r'_{e},r_f]=-i\eta\,\delta_{ef}/I_e,\qquad
\operatorname{Var}(r'_{e})\operatorname{Var}(r_e)\ge\eta^2/(4I_e^2),\qquad
(i/\eta)[W'_e,W_f]=2\delta_{ef}\{r'_e,r_e\}/I_e.
$$

The variance bound follows from Cauchy–Schwarz on centered operators in a state with the indicated moments. Exact equality of both mean signed amplitude and mean square strength to the sharp classical pair $r_{\rm cl},r_{\rm cl}^2$ would require zero variance. It cannot hold on both adjacent cuts. This constraint does not forbid a semiclassical orbit or an identification using different observables. For a metric linear in $W$, the exact commutator includes an unequal-time expectation of the anticommutator. Its fluctuation term is not generally zero. The next test uses the **tangent** system instead.

## 2. A direct metric test on the six moving links

The branch of study 18 has common $I$, strong amplitude $u>0$ and weak amplitude $xu$, $0<x<1$. Edge $j$ joins sites $j,j+1$ modulo 6. On cut $n$ the weak pair satisfies $j=n+1\bmod 3$. Thus $r_{j,n+1}r_{j,n}/u^2$ equals one on $j=n\bmod 3$, and $x$ otherwise. This uses successive amplitudes, not the strength at a single cut.

Test the following specific interpretation of r19 (2.16). Use six channels, one per site, fixed realized real covectors, symmetric off-diagonal entries $W_{j,j+1}=W_{j+1,j}=r_j^2$, fixed other entries, phase gradient and chromatic term, and one common physical screen. The screen is identified at successive cuts. Only the bridge variables are read out. This is a proposed identification, independent of the open four-channel chart in [the metric note](metric_quantum.md). In an orthonormal screen let $\xi_j$ encode the two transverse components of column $j$ as a complex number. Use the unit Frobenius plus and cross basis, i.e. the traceless diagonal and symmetric off-diagonal matrices divided by $\sqrt2$. If $b_j$ is the two-component response to a unit increase of the symmetric pair, ordinary projection gives

$$
z_j=b_j^++i b_j^\times=\sqrt2\,A\xi_j\xi_{j+1},
\qquad \boxed{z_0 z_2 z_4=z_1 z_3 z_5}.
$$

Each product uses all six vertices exactly once. Let $S_s=b_s b_s^T+b_{s+3}b_{s+3}^T$ for $s=0,1,2$. Linearize the full D2 evolution and readout on the positive reference. The impulse of the two-component metric perturbation $\delta h_n=\sum_j2r_{j,n}b_j\delta r_{j,n}$ is the matrix

$$
K_n=\tfrac i\eta[\delta h_{n+1},\delta h_n^T]=\frac{4u^2}{I}M_s,\quad
M_s=x\sum_k S_k+(1-x)S_s,\quad s=n\bmod 3.
$$

The coordinate drift gives the one-step bracket regardless of the mixed Hessian. At longer lags that Hessian matters. Equivalently this is a classical canonical response with a conjugate impulse at the earlier cut.

**Obstruction.** The two equal, independently normalized free channels in the earlier quantum branch have the same positive one-step response for a common nonzero radiative profile, after matching source and readout. Requiring $M_s=mI_2$ at all cuts with any $m>0$ gives $S_s=m I_2/(1+2x)$. For each opposite pair take the even and odd members $e,o$. Isotropy requires $z_e^2+z_o^2=0$. Multiplying these three equations gives $(\prod_{\rm even}z)^2=-(\prod_{\rm odd}z)^2$. This contradicts the product identity since every pair must span the plane. Even with cut-dependent positive normalizations, isotropy at every cut forces each $S_s$ to be isotropic by inversion. This is impossible when all six $z_j$ are nonzero. If one whole opposite pair vanishes the product argument alone no longer decides that variant.

**A bound without fitting a screen.** For any test target $m>0$,

$$
\max_s\frac{\|M_s-mI_2\|_{\rm op}}{m}\ \ge\ \frac{1-x}{2(1+3x)} .
$$

A zero $z_j$ makes at least one $S_s$ singular. Otherwise let $\theta_s=\arg(z_e^2/z_o^2)$ be chosen in $[-\pi,\pi]$. Their sum is zero modulo $2\pi$. At least one has absolute value at most $2\pi/3$, because three angles strictly closer to $\pi$ than $\pi/3$ cannot sum to zero modulo $2\pi$. On that pair

$$
\frac{\lambda_{\max}-\lambda_{\min}}{\operatorname{tr} S_s}
=\frac{|z_e^2+z_o^2|}{|z_e|^2+|z_o|^2}\ge \tfrac12.
$$

Thus $\|S_s-aI_2\|_{\rm op}\ge a/2$ for any $a>0$ (the eigenvalue ratio is at least three). Put $a=m/(1+2x)$ and invert the three-cut system. The absolute row sum of the inverse is $(1+3x)/[(1-x)(1+2x)]$, proving the displayed lower bound. This is a conservative lower bound. It vanishes as the contrast disappears.

## 3. What the recorded phase does supply

As a diagnostic, take the transverse directions to be exactly the recorded phases $e^{i\pi Z_{nj}/3}$ with $Z_{nj}=-n-2j\bmod6$. No screen is fitted. This is the additional hypothesis of treating a phase as a physical orientation. All columns rotate together. The link vectors rotate together by twice that angle, so transporting both ends back to cut zero leaves the same singular values. Let $B=|z_j|$ be their common magnitude. The opposite directions in each pair of **links** coincide in the tensor plane, and the three distinct directions are $120^\circ$ apart. Consequently $\sum S_s=3B^2 I_2$,

$$
\operatorname{spec}(M_s)=B^2\{2+x,3x\},\quad
\frac{\sigma_{\max}}{\sigma_{\min}}=\frac{2+x}{3x},\qquad
\frac13\sum_s M_s=(1+2x)B^2I_2 .
$$

The average here is taken in the common fixed frame after undoing the shared phase rotation. With unaligned ends compare singular values. Both responses are nonzero for $0<x<1$, $B>0$. Their unequal gains survive every orthogonal change of screen. Averaging can hide that difference. A time-dependent readout with other physically derived channels could behave differently.

A further link to the scalar result is exact. With $\omega=e^{2\pi i/3}$ set $U_n(L)=\sum_j L_{nj}\omega^{Z_{nj}}$. The [site calculation](tt_area.md) gives $U_n(Q)=-2\omega$ and $U_n(C^{\rm in})=\omega/6$. For $R=r/u$, $R^2=x^2+(1-x^2)Q$ on this orbit. Hence

$$
U_n(R^2)=-12(1-x^2)U_n(C^{\rm in}),\qquad
r_1(r_3+r_1)-r_2^2=-|U_n(R^2)|^2/48 .
$$

Here $r_1,r_2,r_3$ denote the three normalized **fixed-window scalar gains** of the response note, not bridge amplitudes. The strength harmonic that distinguishes the moving bonds exactly measures the failure of that particular stationary test. This is an identity on the saved orbit. It does not establish which observable causes the change of strength.

## Scope

This excludes a particular free-channel identification with fixed geometry. It leaves open a nonstationary quantum state, genuinely dynamical orientation, correlated bridge fluctuations, coupled matter or angular channels, a different derived stress readout, and the long-wavelength limit. A raw one-step normalization need not be a physical pole residue in a dispersive system. A failure of this test is not a failure of general relativity or an exclusion of quantum gravity.
