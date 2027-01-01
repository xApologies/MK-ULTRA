# A passive inverse that preserves opposite-edge symmetry

**Result.** Opposite sites can agree throughout the observation and still carry information about the bridge law. In the unrestricted half-turn-symmetric D2 state space, seven consecutive signed field snapshots are generically sufficient and necessary for a smooth local recovery of the two-cut state and three effective equation coefficients. If independent evidence imposes the two-parameter fixed-sign wave relations, the count falls to six. Keep one further snapshot for a prediction in each case. These statements are local. A particular native admissibility condition can restrict the state to a singular subset.

A more specific result gives a test on a single History. One earlier deviation, four exactly matching field cuts, and the returning field can force a common reduction on the two opposite weak edges. There is no need to operate on a single edge or to distinguish the opposite sites. The archived wave fails this test because its earlier deviation is zero. No site, force constant or amplitude is adjusted to make it pass.

## 1. Conventions and assumptions

Use the MK-ULTRA ER–Time Shell integration report §7.1, D1–D2, lines 236–265, at revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. The canonical GR QMO lines 63307–63319 give this comparison exploratory status. Assume an undriven, fixed six-cycle with common positive parameters. Define normalized field $F=H/h$, bridge $R=r/u$, $c_A^2u^2=1/3$, and $g_{j,n}=F_j(n)-F_{j+1}(n)$. Write $D$ for the latter difference matrix. Previous and following cuts are denoted by minus and plus.

$$
 3(2F-F^- - F^+)=D^T\operatorname{diag}(R^2)DF,
 \qquad R^-+R^+=(A-BR^2-Cg^2)R .
$$

Bridge operations are componentwise, with $A=2+\nu r_*^2/I$, $B=\nu u^2/I=y$, $C=c_A^2h^2/I=b/9$. All are ratios of existing quantities. In the symmetric sector, sites $j$ and $j+3$ and the corresponding edges agree after fixing a constant sign convention per edge. Every triple below repeats twice. This symmetry is invariant since the recurrence commutes with the half turn. The effective difference operator on a triple is the cyclic three-site operator with the same factor 3 in the field equation.

For the following exact inverse use a separately identified phase and common field unit. The normalized reference is $F^*_j(n)=(-1)^n(2,-1,-1)_{(j-n)\bmod 3}$. Put $d=(0,1,-1)$ and $\Delta F=F-F^*$. At cut zero the weak edges are 1 and 4, with indices starting at zero.

## 2. A paired change can be inferred from the field

Look for the following signature in one unforced segment, using signs in the same frame at all cuts.

$$
 \Delta F(-3)=-m d,\quad m>0,\qquad
 \Delta F(-2)=\Delta F(-1)=\Delta F(0)=\Delta F(1)=0,\qquad
 \Delta F(2)=p d .
$$

The values $m,p$ are read from the observed endpoints. The case $p=0$ is allowed. The common strong amplitudes are taken positive in one time-independent edge convention for the nonzero-gap entries below, except for the unknown returned entry $q$. This is an explicit sign-sector assumption. Scalar squared weights alone do not prove that sign convention holds.

At each center from $-2$ through 1 the field differences on one pair vanish. Differences of the edge forces recover the forces up to a cycle constant. A zero gap fixes that constant. Hence the data fix the following array, where a question mark denotes an entry initially unmeasured.

| Cut | $R_0$ | $R_1$ | $R_2$ |
|---:|---:|---:|---:|
| $-2$ | 1 | $\sqrt{1+m}$ | ? |
| $-1$ | ? | 1 | 1 |
| 0 | 1 | ? | 1 |
| 1 | 1 | $q$ | ? |

Here $q^2=1+p$. For example the backward field force at $-2$ adds $-m d$ to the earlier field because the edge-1 gap there is 3. At 1 its sign is reversed. No division by a zero gap occurs.

Define $x=A-B-9C-1$ and $M=\sqrt{1+m}-1$. At a unit amplitude with gap magnitude 3 the preceding and following amplitudes sum to $1+x$. Apply this to edge 2 at $-1$, edges 0 and 2 at 0, and edge 1 at $-1$. The four missing entries, in chronological order, are forced to be
$$
 x,\quad x,\quad T=x-M,\quad x .
$$
Thus the earlier field supplies a specific paired change. It even fixes its absolute decrement in units of u before x is known. At edge 0 at $-1$ the bridge equation imposes $(A-Bx^2)x=2$. The paired **reduction** sector requires $0<M<x<1$. Reject this interpretation if those inequalities or the coefficient tests fail. Set $a=1-M/x$, $s=x^3 y$, giving
$$
 A=2/x+yx^2,\qquad b=2/x-x-1-y(1-x^2)>0,\qquad
 0<s< x^2(x+2)/(x+1)<3/2 .
$$
At zero the current marked amplitude is $xa$. The two incoming bridge cuts have now been derived from the field within this sector. The next amplitudes at 1 and 2 obey
$$
 q=2a-1+s a(1-a^2),\quad p=q^2-1,\quad
 R(2)=(x,v,1),\quad v=q(1+x-yp)-xa .
$$

### If $p\ne0$, the seventh field resolves the ratios

At cut 2 the gaps are $(-p,-3+2p,3-p)$. The site equations at the next field give
$$
 3\Delta F_0(3)=(x^2-1)p,\qquad
 F_1(3)=2p-x^2p/3+v^2(1-2p/3) .
$$
Thus $x=\sqrt{1+3\Delta F_0(3)/p}$, $a=1-M/x$, and $v^2$ are measured. The denominator $1-2p/3$ is positive since $-1<q<1+1/\sqrt 3$ by $s<3/2$ and $a(1-a^2)\le 2/(3\sqrt 3)$, so $p<3/2$.

For each candidate $q=\pm\sqrt{1+p}$ calculate
$$
 y(q)=\frac{q-2a+1}{x^3 a(1-a^2)}.
$$
Reject inadmissible candidates and check the measured $v^2$. If both distinct signs are initially feasible then $Q=\sqrt{1+p}\in(0,1)$ since $q>-1$. Write $y_\pm=y(\pm Q)$. Their gap obeys
$$
 \frac{2Q}{x^3a(1-a^2)}=y_+-y_-<\frac{x+2}{x(1+x)},
 \qquad Q<x^2 a(1-a^2).
$$
Consequently $v_+-v_-=Q[2+2x-p(y_++y_-)]>0$ and
$$
 v_++v_-=2\left[\frac{(-p)Q^2}{x^3a(1-a^2)}-xa\right]<0 .
$$
Their squares differ. Thus at most one sign works, including a unique zero choice if $p=-1$. Require consistency of every site, both inequalities, and the original recurrences.

### If $p=0$, the return is delayed one extra cut

Since $q>-1$, this implies $q=1$, $s=2/[a(1+a)]>1$ and $v=1+M$. The seventh field must satisfy $\Delta F(3)=m d$. The change is visible even though update two cancels. The eighth field gives
$$
 \Delta F(4)=m(5-2w^2)d/3,\qquad
 w=(1+M)(1+x-ym)-1,\qquad
 y=\frac{2}{x(x-M)(2x-M)}.
$$
An earlier cut at $-4$ gives the opposite change and provides an independent check if the same law applies. The bound on s implies $x>4/5$, $y<2$, $a>3/4$ and $M<x/4$. Therefore
$$
 w/(1+M)=x+M/(1+M)-y M(2+M)
 >x-(9/2-4/5)M>0 .
$$
Take the positive root. At fixed M the right side of the expression for w increases strictly with x on $(M,1)$, since y decreases. There is at most one solution. Seven cuts can be insufficient in this exceptional case. A fixed small $M>0$ with x varying in an open interval just below one gives $s=2/[a(1+a)]$ below its strict orbit bound by continuity. Every field from $-3$ to 3 agrees throughout that interval.

For both cases the limit $\lim_{a\to1^-}p/m=2(s-1)/x$ follows by differentiating q and m. This ratio is a derivative, not the stability verdict for a single finite observation. The recovered parameters can instead be used directly in the prior stability test.

## 3. How many cuts are needed without the exact signature?

On the symmetric sector, two consecutive triples of field and bridge give 12 real entries. Three unknown effective parameters give dimension 15. From k observed field triples the spatial mean is affine in time. Hence there are at most $2k+2$ independent readings. A smooth local inverse on an open set needs at least seven cuts. If the fixed-sign orbit constraints for the law are imposed independently, x and y replace three parameters and the lower bound becomes six. Prescribing zero mean and zero drift subtracts two from both sides.

For an actual k-cut record take the $k-2$ interior centers. Use three unknown bridge amplitudes at each center, plus the unknown law. Use two independent field-force differences per center and three bridge equations at each center whose neighboring centers are both present. At seven cuts there are 19 equations for 18 unknowns. At six with the imposed orbit constraints there are 14 for 14. Full column rank at a solution gives smooth local recovery. Keep all admissible branches and test a further withheld cut. The count alone cannot certify rank on a native admissible set.

**Generic sharpness at seven.** Fix any admissible reference x and y. Use the paired family above with a sufficiently close to one and $a\ne1$, so $q,v>0$ and $p\ne0$. This choice is a symbolic rank witness, with no physical input added. Examine a variation leaving every observed field from $-3$ through 3 unchanged. On the first four centers only the four question marks in the table can vary. At center 2 the three products $g_j(2)R_j(2)\delta R_j(2)$ share one cycle value $\ell$.

Write $L=\delta A-\delta B-9\delta C$, $Z=\delta A-x^2\delta B$, $W=\delta B$, $K=A-3Bx^2$, $H=A-3BT^2$. The four hidden variations are all L by the same strong equations used in §2. At the weak center $-1$ and the changed center 0 the linearized equations give
$$
 KL+x Z=0,\qquad H L+T[Z+(x^2-T^2)W]=0 .
$$
At 2 the edge-0 variation is L and the edge-2 variation is $K L+x Z=0$. Hence $\ell=0$ and $-px L=0$. This forces $L=Z=W=0$ and the remaining edge-1 variation vanishes by its recurrence. The augmented observation has full rank 15. The reduced elimination in the checker has a minor with absolute value $|x^2 p T(x^2-T^2)|$.

**Generic sharpness at six with independent orbit relations.** Drop the field at $-3$. The law itself now imposes $KL+xZ=0$ because $\delta x=L$. The unknown variation $U=\delta R_1(0)$ need no longer equal L. The other two strong equations at cut zero still impose $\delta R_0(-1)=\delta R_2(1)=L$. At 2 the same edge-2 and edge-0 constraints force $L=Z=0$. Edge 1 now gives $U=-qpW$ because $v(2p-3)\ne0$. The changed weak equation then becomes
$$
 [T(x^2-T^2)-Hqp]W=0 .
$$
The bracket divided by $1-a$ tends to $2x^3+8(s-1)^2/x>0$ as a tends to one from below, including at the threshold. Thus every invisible variation vanishes, giving full rank 14.

Both finite observation maps have polynomial entries in the free initial data for each fixed law. Their full-rank witnesses make rank failure a proper algebraic subset, including on the zero-mean and zero-drift slice. This proves generic local recovery arbitrarily close to the reference. It does not establish global uniqueness off the explicit signature, good conditioning, or access to these states under the native ER event algebra.

**Exact repeats.** For six or more cuts of the repeating reference the unrestricted symmetric rank is 13 of 15 and the constrained rank is 12 of 14. With a fixed law, every edge has two consecutive visible nonzero-gap centers among four centers. This fixes its entire trajectory on the chosen sign branch. With unknown coefficients, each invisible weak-amplitude change equals L by its adjacent strong pair. An interior weak equation requires $K L+xZ=0$. This single independent relation is sufficient through all later repeats. It is automatic on the wave-law surface. Two free directions persist in either description.

## 4. Native interpretation and checks

The signature would remove the need for a distinguished opposite occurrence. It still needs temporal variation. A static saturated base for the strong weight would forbid $R_1(-2)^2=1+m$ on both opposite edges. The observed propensity histories, orientation arguments, capacities and prior events must be checked independently. Reversibility excludes distinct continuations from an identical complete D2 state. The earlier deviation is an independently testable requirement for this proposed mechanism. An intervening drive or externally imposed event changes the test.

[check_paired.py](check_paired.py) verifies the six-component equations, signed inverse identities, cancellation and reverse check, both reduced rank determinants and the limiting coefficient. All twelve nonwrapping seven-cut windows in the [archived field](../input/joint_history.csv) have $m=p=0$ after shifting sites and field sign together. This record does not exhibit the paired change. A near-zero signal at finite precision does not justify division by p, assignment of a sign, or a claim that an exact cancellation occurred.
