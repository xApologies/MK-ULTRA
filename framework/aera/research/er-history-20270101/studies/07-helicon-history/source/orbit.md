# An exact circulating solution of the QMO local-edge candidate

**Status.** QMO canonical lines 63307–63319 explicitly keep the local-edge and breathing replacements outside the activated original physics. This note solves one branch of the existing [ER–Time Shell checkpoint](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L237-L290), §7, D1–D4. It is a separate comparison from the historical affinity pulse. We neither identify their state variables nor apply an unrecorded switch between them.

## 1. What supplies the gradient here?

At integer step $n$, let $H$ be the real wave field on a fixed simple six-cycle. Edge j runs from j to $j+1$ modulo six. Let $g_j=H_j-H_{j+1}$, $r_j$ the retained real amplitude of a bridge, $W_j=r_j^2$, $K_j=c_A^2 W_j$, and $L(K)$ the positive weighted Laplacian. Write $\Delta^2 f=f^+-2f+f^-$. The source branch D2 is
$$
 \Delta^2 H=-L(K)H,\quad
 I_j\Delta^2r_j=-c_A^2r_jg_j^2-\nu_j r_j(r_j^2-r_{*,j}^2).
$$
The field contribution to the potential on one edge is $S_j=K_j g_j^2/2$. The exact mixed equation is
$$
 I_j r_j\Delta^2 r_j+\nu_j W_j(W_j-r_{*,j}^2)=-2S_j .
$$
The force reads a squared field difference. It has no dependence on the sign of a site energy difference. It can be computed from the gradient part of the D1 potential. The unmultiplied equation must be checked at zeros. The source also retains the sign of each r and its preceding slice. Present strengths alone do not determine the next step. For example, opposite choices of the sign of $r^-$ change $r^+$ by $2|r^-|$ in magnitude of the difference, with different squared outputs except when the other term vanishes. The collective candidate D4 multiplies a single fixed Laplacian by a common scalar. In a repeated eigenspace it preserves each two-slice determinant and cannot create circulation from a standing input in that eigenspace.

## 2. Solve the coupled equations without prescribing a switching rule

Use homogeneous $I>0$, $\nu>0$, $r_*^2>0$, $c_A>0$. This is a symmetry restriction on the existing parameters. Let $P$ shift each entry to the next site. Test the traveling pattern
$$
 H_0=h(2,-1,-1,2,-1,-1),\qquad
 r_0=u(1,x,1,1,x,1),\qquad
 H_n=\sigma^n P^n H_0,\quad r_n=P^n r_0 ,
$$
with $h,u>0$, $0<x<1$ and $\sigma=\pm1$. Reversing the shift reverses circulation. These fields are even under $P^3$. They repeat after three steps for $\sigma=+1$ and six steps for $\sigma=-1$. The strengths repeat after three steps in either case. No site or edge is deleted.

On the mean-zero triple $P+P^{-1}=-I_{\rm id}$, where $I_{\rm id}$ is the identity. The two nonzero gaps per triple have magnitude $3h$, both on edges with amplitude $u$. Thus $L(K)H=3U H$, $U=c_A^2 u^2$. The field equation forces $3U=2+\sigma$. For the bridge equations put
$$
 y=\nu u^2/I,\quad \beta=r_*^2/u^2,\quad b=9c_A^2 h^2/I .
$$
At the low edge the second difference of the amplitude is $2u(1-x)$, and at a high edge it is $u(x-1)$. The two distinct equations and their solution are
$$
 \begin{aligned}
 &2(1-x)+yx(x^2-\beta)=0,\qquad x-1+b+y(1-\beta)=0,\\
 &\boxed{U=(2+\sigma)/3,\quad \beta=x^2+2(1-x)/(xy),\quad
 b=(1-x)[1+2/x-y(1+x)].}
 \end{aligned}
$$
These conditions are necessary and sufficient in the stated family. The values $1,1/3$ are forced eigenvalue conditions for this period and spatial symmetry. No physical coefficient was assigned either value. Given the source parameters, compute $u=\sqrt{U}/c_A$, $y$ and $\beta$. Test every root in $(0,1)$ of $yx^3-(y\beta+2)x+2=0$. Retain only $b>0$ and check $h^2=I b/(9c_A^2)$ against the input if it was independently measured. The inequalities can fail and more than one root can exist. A convenient solution cannot be chosen to represent a missing measurement. The stability note distinguishes the two signs.

## 3. Energy actually moves while the links change

Use the symmetric split from the previous energy-gradient supplement, obtained from (2.7) with the instantaneous weights. Put $v=(H^+-H^-)/2$ and $g_j^+=H_j^+-H_{j+1}^+$. In native field-amplitude-squared units the outgoing interval energy and the signed current are
$$
 E_j[n]=\tfrac12(H_j^+-H_j)^2+\tfrac14(K_jg_jg_j^++K_{j-1}g_{j-1}g_{j-1}^+),
 \qquad J_j[n]=\tfrac12 K_jg_j(v_j+v_{j+1}).
$$
The discrete wave equation gives
$$
 E_j[n]-E_j[n-1]+J_j[n]-J_{j-1}[n]
 =\tfrac14\sum_{e\ni j}(K_e-K_e^-)g_e^-g_e .
$$
For this orbit every changing edge has zero gap on one of the two slices. **Each work term vanishes exactly.** This is stronger than cancellation of the sum. At the reference step, the triples below repeat twice, then shift each step.

| Sign | $E_j/h^2$ | $J_j/h^2$ | Signed spatial mean current divided by mean site energy |
|---|---|---|---|
| $+1$ | $(9/4,9/4,0)$ | $(9/4,0,9/4)$ | $+1$ |
| $-1$ | $(5/4,5/4,2)$ | $(-3/4,0,-3/4)$ | $-1/3$ |

Every edge carries the same nonzero time-mean current. In the second branch the sign flip between successive fields makes the current run **opposite** to the movement of the strengths. The centered site energy $\widehat E[n]=(E[n]+E[n-1])/2$ has triples $(9/4,9/8,9/8)h^2$ and $(5/4,13/8,13/8)h^2$ respectively. Direct subtraction yields the orbit-specific identity
$$
 \boxed{S_j=4|\widehat E_j-\widehat E_{j+1}|,\quad
 I r_j\Delta^2 r_j+\nu W_j(W_j-r_*^2)=-8|\widehat E_j-\widehat E_{j+1}|.}
$$
The factor four is calculated from the same solution on every edge. The low-strength edge has zero gap and zero centered contrast. The high-strength edges have $S=9Uh^2/2$. This identity is an exact check. A density update would need a separate law. The centered measurement uses the outgoing slice, the allocation is specified, and other D2 states need not satisfy it. In particular, equal scalar differences cannot recover the direction. These site energies are not yet identified with History Energy, a physical surface density, or the separate continuity in (N.7b). The D1 kinetic and potential sums are constant on this orbit by cyclic permutation and simultaneous sign symmetry. No general energy conservation theorem for its time integrator follows.

The neighboring two-slice determinant $\Omega_j=H_j[n]H_{j+1}[n+1]-H_{j+1}[n]H_j[n+1]$ equals $3\sigma h^2$ for every j at every n. The three consecutive-sample points sum to zero and are noncollinear. In the fixed polygon convention their triangle winds once with this sign, and its six-site lift winds twice. The quotient by antipodal sites preserves the field and the weighted operator. Reversing the direction of P changes both signs. Independent identification with the orientation transport, permitted continuity flows and winding in (32.408) is still necessary.

## 4. Can backreaction create a signed determinant from standing data?

An independent initial-value test uses $H_0=(a,d,-a-d)$ twice, $H_{-1}=\ell H_0$ and $r_{-1}=r_0=r$ uniform and positive. Put $U_0=c_A^2r^2$, $t=2-3U_0-\ell$, $A=1-\nu(r^2-r_*^2)/I$, $G=c_A^2/I$. Applying D2, rather than assigning new weights, gives
$$
 H_1=tH_0,\qquad r_{j,1}=r(A-Gg_{j,0}^2).
$$
For the oriented bond $01$ the incoming determinant is zero, while
$$
 \boxed{\Omega_1=9U_0 t^2 G^2 a d(a-d)(a+d)(a+2d)(2a+d).}
$$
To verify, use $H_2=2H_1-H_0-L(K_1)H_1$ and expand the determinant. The constant and the term linear in $G$ cancel because the Laplacian weighted by the squared gaps maps the centered triple to a multiple of itself. The first surviving term is sixth order in initial field amplitude. A reflection interchanging sites 0 and 1 reverses the result. Equal entries, a zero entry, or a zero middle slice give the required null tests. No circulation is created from an absent field.

This is a finite onset calculation. It is **not** a trajectory from that initial state to the exact periodic orbit. The two-slice D2 update is invertible. An exactly periodic state cannot be entered in finite depth from a different orbit. Linear stability of the separate periodic solution is not attraction. The full dynamics also requires the supplied amplitudes and parameters, a valid sector, and a conversion from native storage.

## 5. Why one cannot simply append D2 to the previous pulse

If each retained $r_e$ freezes at a nonzero constant after an event, D2 requires the three absolute field gaps of an even triple to remain constant. On the line, three labeled pair distances fix the three values up to translation and reflection. Centering removes translation. All subsequent centered triples are therefore the same vector up to sign, so their determinants vanish. This argument requires fixed signed amplitudes. Their squares alone leave signs undetermined. A continuous reading that ignores sign history cannot infer the same conclusion.

The historical fixed-angle, positive-threshold branch used for the single pulse settles to fixed affinities. A permanent identification of its fixed final weights with fixed-sign D2 bridge amplitudes would therefore preclude that pulse’s circulating tail. The rotating solution evades this obstruction by continuing to move the weights. It does not replace the historical rule or prove its microscopic implementation. The branches must be checked separately.
