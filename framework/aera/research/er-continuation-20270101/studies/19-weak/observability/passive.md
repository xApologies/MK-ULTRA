# A passive test for the two retained bridge cuts

**Result.** In the homogeneous unforced six-site D2 comparison, five consecutive full field snapshots generically determine the local two-cut state and **three effective equation coefficients**. This is a local uniqueness theorem for exact nondegenerate observations on one trajectory. It uses no second trajectory, no numerical fit and no imposed change of a weak link. The unperturbed traveling wave is exceptional. Even arbitrarily many repeats of its normalized record cannot identify the coefficients. For that exact wave and **known** coefficients, five cuts recover the nearby state away from the instability threshold. At the threshold six are needed for an inverse on a neighborhood.

These results use the fixed labeled ring and a common measurement frame. They do not assert that native ER events realize arbitrary D2 initial states, or that all six signed field components are available at each cut.

## Equations and units

Use the MK-ULTRA ER–Time Shell checkpoint §7.1, D1–D2, lines 236–265. The GR QMO canonical record at lines 63307–63319 classifies this comparison as exploratory. Use the same fixed field unit h throughout and set $F=H/h$, $u=1/(\sqrt3 c_A)$, $R=r/u$ for $c_A>0$. For the reference branch u equals the strong amplitude. For other states this simply fixes the bridge unit. The recoverable coefficients are
$$
 A=2+\nu r_*^2/I,\qquad B=\nu u^2/I,\qquad C=c_A^2h^2/I .
$$
Here $I,\nu>0$. In earlier notation $A=2+y\beta$, $B=y$, $C=b/9$. The number three in the normalization cancels in physical units. There is no independent new coefficient.

Write $(DF)_j=g_j=F_j-F_{j+1}$ with indices modulo six. Write the directed edge force in these units as $\Phi_j=R_j^2g_j$. The equations are
$$
 3(2F_n-F_{n-1}-F_{n+1})=D^T \Phi_n,\qquad
 R_{j,n-1}+R_{j,n+1}=(A-BR_{j,n}^2-Cg_{j,n}^2)R_{j,n}.
$$
The pair of consecutive field and bridge vectors is a 24-dimensional state. Any two consecutive cuts determine earlier and later cuts by the same recurrence. An independent time-constant reversal of both initial bridge signs on any edge preserves the entire field record. Inverse statements refer to a specified local sign branch. Absolute bridge units require knowledge of $c_A$. The field itself determines neither an absolute bridge sign nor the four microscopic constants separately.

## 1. What to compute from actual data

Use five signed six-vectors $F_{-1},F_0,F_1,F_2,F_3$. The labels $-1$ through 3 are relative time indices. No reference trajectory is subtracted. At each center $n=0,1,2$, compute $Z_n=3(2F_n-F_{n-1}-F_{n+1})$. Reject a nonzero spatial sum of Z under the unforced hypothesis. Since $(D^T \Phi)_j=\Phi_j-\Phi_{j-1}$, choose one edge $a_n$ and sum Z along the oriented ring to obtain five observed differences $d_{jn}=\Phi_{j,n}-\Phi_{a_n,n}$.

Solve these 21 equations for the 18 intermediate amplitudes and $A,B,C$:
$$
 g_{j,n}R_{j,n}^2-g_{a_n,n}R_{a_n,n}^2=d_{jn}
 \quad(j\ne a_n,\ n=0,1,2),
$$
$$
 R_{j,0}+R_{j,2}-(A-B R_{j,1}^2-C g_{j,1}^2)R_{j,1}=0
 \quad(j=0,\ldots,5).
$$
A nonsingular 21 by 21 Jacobian in these unknowns gives a unique smooth local reconstruction. Other distant solutions may exist. Check signs, physical ranges and any independently known data before selecting a branch. The two cuts $(F_0,R_0),(F_1,R_1)$ then supply the retained state. In a nonzero-gap record one can instead set $\Phi_{a_n,n}=k_n$ and use $R_{j,n}^2=(k_n+d_{jn})/g_{j,n}$, $d_{a_n,n}=0$. This reduces the system to six equations for three unmeasured cycle forces and three coefficients on a fixed sign branch. A zero gap pins the cycle force but leaves that bridge invisible at that instant. Never divide by the vanishing gap.

For an independently established rotating reference background, the measured coefficients should also satisfy
$$
 x=A-B-9C-1,\qquad 0<x<1,\qquad (A-Bx^2)x=2,\qquad s=Bx^3.
$$
The first equation follows from a strong bridge with neighbors in **time** of amplitudes $x$ and 1 and field gap of magnitude 3. The second bridge equation uses the zero gap between two strong times. Thus the instability test becomes accessible without a controlled intervention if the measured parameters pass the reference checks. An appropriate test is to reconstruct on five cuts, predict the next full field without changing coefficients, and compare with a withheld cut. If multiple branches fit, carry all of them into the prediction. A singular inverse, incompatible orbit equations or unresolvable uncertainty does not select a branch.

## 2. Why generic recovery is possible even arbitrarily close to the wave

The reference at centers zero and one is
$$
 F_0=(2,-1,-1)^{\times 2},\quad F_1=(1,-2,1)^{\times 2},\quad
 R_0=(1,x,1)^{\times 2},\quad R_1=(1,1,x)^{\times 2}.
$$
The superscript means repeat the triple twice. Keep the true coefficients fixed at any admissible reference values. To prove a determinant is nonzero somewhere in every neighborhood, use the following symbolic nearby states. With $e_j$ the coordinate vectors and $v_j=e_j-\mathbf1/6$, change $F_0$ by $\epsilon v_1$, $F_1$ by $\epsilon v_0$ and $R_1$ by $\epsilon e_2$. Keep $R_0$ unchanged. These specify two cuts of an exact solution since the previous and subsequent cuts follow by the recurrence. They preserve zero field mean and uniform velocity. This is a rank witness only. It is unnecessary to prepare these changes to use the inverse.

For sufficiently small nonzero $\epsilon$, exactly one edge has zero gap at each center. They are $4,2,3$ in that order. In fact the formerly weak gaps on edges 1, 5 and 0 at the three respective centers become $\epsilon,-\epsilon,(7-x^2)\epsilon/3$. At center one the perturbed bridge on edge 2 multiplies a vanishing gap, so the formula for the second field is exact. The other twelve gaps stay nonzero by continuity.

Choose those three zero-gap edges as the anchors. The first 15 equations directly give 15 positive amplitudes by square roots. Edges 0, 1 and 5 now have all three amplitudes measured. On each of these edges form
$$
 M_j=(R_{j,0}+R_{j,2})/R_{j,1}=A-BR_{j,1}^2-Cg_{j,1}^2.
$$
The coefficient matrix has rows
$$
 (1,-1,-(3+\epsilon)^2),\quad
 (1,-1,-9),\quad
 (1,-x^2,-\epsilon^2).
$$
Its determinant has magnitude $(1-x^2)|6\epsilon+\epsilon^2|$. It fixes all three coefficients, even allowing them to vary independently. The missing amplitudes on edges 4 and 3 occur at the end cuts and follow linearly. The remaining unknown $R_{2,1}$ solves a cubic with derivative up to sign $A-3B(x+\epsilon)^2$. This is nonzero for all sufficiently small nonzero $\epsilon$, including at $A=3Bx^2$. This proves the full inverse Jacobian is nonsingular at the witness.

The determinant is polynomial in the state and coefficients after substituting the recurrence. It cannot vanish on an open set of states for any fixed admissible reference parameters, since the witness works for each such choice. Its nonvanishing set is open and dense, also in the mean-free subspace. This conclusion is about the unconstrained D2 state space. An additional native restriction can lie entirely in the singular set. A smaller permitted set must be tested on its own.

Five cuts have 30 real readings with three independent mean equations, exactly 27 independent coordinates. Four cuts have at most 22 independent coordinates. A continuous injective inverse on an open 24- or 27-dimensional state domain is impossible with only four cuts by invariance of dimension. Equivalently, the smooth inverse rank test already fails by counting. For a prescribed zero mean and zero drift the domain and observation counts both lose two dimensions.

## 3. Known coefficients on the reference trajectory

Hold the coefficients fixed. Consider perturbations with identically zero observed field variation over the chosen cuts. Each update then requires
$$
 D^T\operatorname{diag}(R_{j,n}g_{j,n})\,\delta R_n=0 .
$$
The kernel of $D^T$ is the constant edge vector. Two weak gaps vanish at each center, forcing the constant to be zero. Thus every strong amplitude perturbation at that center vanishes. Conditional on the field being unchanged, the six bridge variations evolve independently by
$$
 \delta R_{j,n+1}=(A-3B R_{j,n}^2-Cg_{j,n}^2)\delta R_{j,n}-\delta R_{j,n-1}.
$$
For each edge the pattern repeats weak, strong, strong up to a shift. Two consecutive strong values force the whole variation to be zero on that edge. At a strong, weak, strong triple the two visible neighbors force
$$
 (A-3Bx^2)\delta R_{j,1}=\frac{2(1-s)}x\delta R_{j,1}=0.
$$
Consequently the Jacobian ranks for the full state with a fixed law are as follows.

| Consecutive field snapshots | Update centers | Rank out of 24 | Hidden dimension |
|---:|---:|---:|---:|
| 2 | 0 | 12 | 12 |
| 3 | 1 | 16 | 8 |
| 4 | 2 | 20 | 4 |
| 5 | 3 | 24 for $s\ne1$, 22 for $s=1$ | 0 or 2 |
| 6 | 4 | 24 | 0 |

Each full-column-rank case has a smooth local inverse on its image by selecting a nonsingular square minor. For four snapshots the four invisible bridge entries in the two central cuts can also be varied independently at finite amplitude while retaining the exact field record, using reversibility to supply the outer cuts. For six snapshots on the exact reference fields, the inversion is particularly simple even beyond infinitesimal variations. A zero gap fixes the additive cycle force, every strong magnitude is determined, and every edge has two consecutive strong cuts among the four centers. On the positive branch, the two strong values fix that entire bridge trajectory over the window by the scalar recurrence with known fields. This exact uniqueness does not require a nonzero weak derivative.

## 4. The threshold is an actual ambiguity for five cuts

At $s=1$ the weak-center cubic $f(z)=Az-Bz^3$ has a strict maximum at $x$ with $f(x)=2$. For the exact five reference cuts, solving $f(z)=2$ gives only the double positive root $x$ and the negative root $-2x$. The positive state is isolated over that precise record, although the derivative loses rank.

For nearby records choose two distinct positive roots $z_-,z_+$ of the same equation $f(z)=2-\delta$ for small $\delta>0$. Replace only $R_{2,1}$ by either root, retaining both initial field cuts and $R_0$. The earlier field $F_{-1}$ is identical. The field $F_2$ is unchanged because edge 2 has zero gap at center one. The two values of $R_{2,2}$ agree, so $F_3$ also agrees between these continuations. At center three the difference in $R_{2,3}$ is exactly $-(z_+-z_-)$ by the retained old amplitude. That edge has a nonzero field gap by continuity and both amplitudes are positive. Therefore $F_4$ distinguishes the continuations. Their five-cut observations coincide arbitrarily near the reference, excluding an inverse on any full neighborhood there.

Away from the threshold the fifth-cut inverse can also be poorly conditioned near $s=1$. The weak-center derivative is proportional to $1-s$. With unknown coefficients the generic five-cut determinant also tends to zero at the exact orbit. It is essential to test the actual record. The repeated normalized wave admits a continuous family of coefficient choices obtained by varying $x,y$ in the admissible orbit relations. It cannot supply its own parameter estimate.

## 5. Why waiting through more exact repeats cannot identify the law

Include all three effective coefficients in the unknowns. Along a field-invisible variation of the reference solution, all strong amplitude variations again vanish. Put
$$
 U=\delta A-\delta B-9\delta C,\qquad V=x(\delta A-x^2\delta B),\qquad W=2(1-s)/x .
$$
The changes in the bridge force due purely to coefficient changes are U at a strong cut and V at a weak cut. With four update centers, every weak bridge value across those centers is fixed by a neighboring consecutive pair of strong values. The strong equation sets each weak variation to U. An interior weak cut between strong ones then requires $WU+V=0$. This single nontrivial constraint on three coefficient changes is also sufficient for invisibility through **any** number of updates. Assign zero to strong variations and U to weak ones and both bridge equations hold identically.

Thus the 27-dimensional augmented state has observation rank **25** on six or more exact wave snapshots, including the full eighteen-update record. For five snapshots and $s\ne1$, each parameter change admits a solution for the hidden variations. At $s=1$ one needs $V=0$ and the two interior weak variations are free, giving ranks 24 and 23 respectively. The two persistent invisible directions for six or more cuts are tangents to the actual family of normalized waves, where x and y may vary. A longer record cannot repair that particular loss. Independent physical calibration or admissible variation away from the repeating pattern is required.

The accompanying [exact checker](check_passive.py) verifies the symbolic gap pattern, inverse determinant, rank counts and threshold identities. The local inversion and genericity arguments are analytical.
