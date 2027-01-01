# What a turn can and cannot change

**Status.** The orientation question stays open. The implemented frame action, the scalar chirality arrays and a turn of the physical Helicon direction are three distinct tests. None needs a fitted response coefficient.

## 1. The frame and the reconstructed R sequence

GR QMO canonical lines 66070–66087 give the simultaneous frame and connection action. The product $\rho_v^{-1}G_{uv}\rho_u$ is invariant because the two endpoint rotations cancel. Lines 66136–66141 explicitly require a map to physical directions and a separate numerical ER realization. A change of frame alone cannot supply a change of this product.

In the reconstructed H2 runner, lines 175–193 and 370–533, keep the incoming state and conditioning data fixed except for the two source chirality arrays. This comparison varies initial inputs only. In an actual run the source values are copied and protected. The code has no separate physical angle argument. At each cycle before a different survival decision, the following hold by induction.

- The R1 surface, R2 exchange and adjacency write, R3 corridor update, and spatial R4 candidate agree. The code writes an environmental chirality record, but the R sequence does not feed that record back into these calculations.
- With nonnegative candidate entries $K_i$ and total above the code's numerical floor, let $b$ be weighted recovery minus weighted strain and overload. Put $D=2\max|\mathrm{CHI}|$ and let $\epsilon$ denote the denominator safeguard in line 395. With $A_i,B_i$ the two chirality entries, the R5 test is exactly
$$
 \frac{\sum_i K_i |A_i-B_i|}{\sum_i K_i} < (D+\epsilon)b .
$$
Thus a change of the arrays switches selection exactly when their weighted differences straddle this threshold, with equality on the rejected side. Simultaneous sign reversal or exchanging the two arrays preserves the test. Any differing survival score is logged. Only the survival decision controls whether the corridor and persistent memories are reinforced. If that decision agrees, their writes agree and the induction continues. This statement concerns repeated R cycles, not a new T sequence reading the returned environment.
- In the earlier three-cell control all exposed entries have unit recovery, no overload and no strain, so $b=1$. Provided each magnitude is at most $D/2$, even the largest weighted mismatch is at most $D$. Thus the runner's positive numerical safeguard makes every such input pass in exact real arithmetic with these constants. R6 then passes too. Across all cycles these chirality changes alone cannot alter the spatial candidate or binary result in this control. The possible exception on removing the safeguard is informative. At $D>0$, $\epsilon=0$, rejection then requires exact maximal opposition at every positive-weight slot. With $D=0$ the unguarded quotient is undefined. This is a numerical convention, not a physical prediction about opposed orientations.

The same conclusion about the gate in this control holds for any preparation of nonnegative candidate weights on the exposed support above the numerical floor. In finite precision a decision within rounding error of equality needs separate checking. Treating the two arrays as actual physical directions would require an independent source map.

## 2. A coefficient-free test for the angular load

Use r19 chapter 0032-C17, lines 4434–4487. At fixed curvature F and an orthonormal pair of transverse axes define $X=i_{e_1}F$ and $Y=i_{e_2}F$. The source load (32.338) on the circle is exactly

$$
 L(\phi)=\|X\cos\phi+Y\sin\phi\|^2
 =m+c\cos(2\phi)+d\sin(2\phi),
$$
$$
 m=(\|X\|^2+\|Y\|^2)/2,\qquad
 c=(\|X\|^2-\|Y\|^2)/2,\qquad d=\langle X,Y\rangle .
$$

All three numbers come from the same curvature. Put $r=\sqrt{c^2+d^2}$. If the whole circle is available, a change of direction alone can change the scalar load exactly when $r>0$. Its full range has width $2r$. Reversal is invisible in every case. On a restricted direction set one must check the actual values. r19 (32.354–361), lines 4652–4747, proposes monotone rates for a separate stationary binary model. The following test assumes a common nondecreasing scalar response from load to strength. It does not infer that assumption for discrete LinkAct in (32.191).

### Paired wave test

Test the hypothesis that the three opposite edge pairs sample one transverse circle at a common address, equally spaced by a third of a turn in doubled angle. At each relevant cut use the same angular profile after cyclic transport. Relative to residue $i=(j-n)\bmod3$ at cut $n$, the same two strong locations recur at 0 and 2, the weak one at 1. A fixed delay can be included if the transported samples are aligned to the strengths they produce. Suppose all strengths use one time-independent nondecreasing response $f$ with the same base. A perturbation may turn the sampled directions together by a different angle at each cut. It leaves the profile, other inputs and response fixed. These are test hypotheses. They do not follow from the six scalar site phases alone.

The reference strengths are $(1,x^2,1)$ in strong units, $0<x<1$. Thus $r>0$, and the weak load must be strictly smaller than either strong load. Order the strong **loads** from smaller to larger. By choosing the sense of the angular axis, the three inputs can be written

$$
 L_w=m-r\cos t,\qquad L_b=m+r\cos(\pi/3+t),\qquad
 L_c=m+r\cos(\pi/3-t),\qquad 0\le t<\pi/3.
$$

Here $t$ is the weak sample's doubled-angle distance from the minimum. Its nearest of the three samples lies within $\pi/3$, with a tie excluded by the different strength. The two strong loads give the same response.

**First exclusion.** The paired reduction from the previous activation checkpoint needs a weak strength below $x^2$ at cut 0 and a strong strength above one at cut $-2$. The former requires $t>0$, since otherwise the weak sample is already at the minimum. Consequently $L_b<L_c$, so $f$ must be constant throughout $[L_b,L_c]$. The latter requires some response above that plateau. There is no solution with a strictly increasing interior response, even allowing lower and upper clipping. Upper saturation at one forbids the earlier excess. This exclusion holds for finite turns.

**Even an internal plateau does not allow arbitrarily small turns in the following sector.** Suppose both strong residues need a strength greater than one at some cuts, possibly different cuts. This includes the paired positive and cancelled returns described below. The smaller reference strong sample must then exceed $L_c$ at some time. In doubled-angle coordinates this requires $\cos(\pi/3+t')>\cos(\pi/3-t)$. Its circular distance to $-\pi/3$ must become less than $\pi/3-t$, starting at $\pi/3+t$. Hence the change of doubled angle exceeds $2t$. At least one actual in-plane turn must exceed **t radians**, taking the shortest distance modulo $\pi$. This lower bound is set by the reference data. For a fixed reference with $t>0$ it excludes a family of turns tending to zero. If $t=0$ the weak reduction was already excluded. A finite turn passing this bound need not work.

### Why both strong residues are tested

The previous paired D2 comparison is defined in aera_ER_Activation_History.zip, symmetry/paired.md §2, and aera_ER_PreResolution.zip, orientation/orientation.md §3. Use the same homogeneous, unforced law and amplitude sign convention. At cut 0 let the weak amplitude be $xa=x-M$, $0<a<1$. At cut $-2$ the amplitude at edge 1 is $1+M$ by the bridge equation at cut $-1$. This is residue 0. With $s=x^3y>1$ on the previous candidate branch, the next edge-1 amplitude and returning field factor are

$$
 q=2a-1+s a(1-a^2),\qquad p=q^2-1.
$$

For all sufficiently small reductions $q-1=(1-a)[s a(1+a)-2]>0$. Positivity of the field coupling C gives $s<x^2(x+2)/(x+1)<3/2$, so $-1<q<1+1/\sqrt3$ and $p<3/2$. If $p>0$, cut 2 has edge-2 amplitude one, preceding amplitude x and gap $3-p$. In the bridge equation $R^++R^-=(A-yR^2-Cg^2)R$, the reference imposes $A-y-9C=1+x$. Thus the amplitude at edge 2, cut 3, is $1+Cp(6-p)>1$. If $p=0$ then $q=1$ and at edge 1, cut 2, the amplitude is $1+x-xa=1+M$. Both are residue 2. The bound for a plateau requires both excesses. The first exclusion does not require the return sign.

The D2 equations are from the ER–Time Shell integration report §7.1, lines 236–265. This argument concerns the earlier paired diagnostic. It leaves open other signals, different addresses or bases, a changed curvature, an explicitly history-dependent response, and any orientation mechanism outside the assumed circle. No H2 chirality value, R5 margin or R4 score has been converted into a physical weight.
