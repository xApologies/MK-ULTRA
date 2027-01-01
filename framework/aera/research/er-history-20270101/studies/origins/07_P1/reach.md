# How far a conserved change must spread

**Result for the archived comparison.** In the three-return unit cell with the third mark on $0\to1$, no first-order change of site memory confined to a connected group of six sites can produce even the static cone target at zero net memory change. A group of seven can span all six cone components. When the increment must itself come from the fixed unit-affinity historical gradient, the static target requires at least **ten bonds with nonzero potential differences**, and ten suffice at the level of linear reachability. This is a sharper constraint than support on six freely assigned signed transfers.

The question is which changes can be represented. No physical initial conditions or coefficients are inferred by solving backwards. A group of positions available to vary does not guarantee that History supplies the requisite patterns. These counts are not a fundamental minimum size of a graviton.

## 1. Fixed hypotheses and coordinates

Retain the 24-site, 33-bond graph of the handoff, unit positive conductances and fixed support, marks, reference frame, propagation scale and clock. One site memory field enters the wave strengths via a differentiable symmetric idempotent endpoint mean at equality. Both endpoint derivatives are $1/2$ by symmetry and differentiating the diagonal identity. The comparison needs signed variations with slack. A hard upper bound at the background can further restrict them. The source lists possible lifts, without identifying this lift as the physical law.

For incidence $B$ positive at the tail and marks $d$, let $P$ project orthogonally onto $\ker B$, $R=Pd$, and $C_0=R^TR$. Define symmetric site matrices and a linear map by

$$
 S_i=\tfrac12\sum_{e\ni i}R_e^TR_e,\qquad
 \mathcal A p=\sum_i p_i S_i.
$$

Stationarity of the corrector gives $\delta C=\mathcal A p$ for the memory increment $p$. Write $A$ for this map in any consistent six-entry vectorization. The two scripts use different entry orders and change the target vector accordingly. The map satisfies $\sum_i S_i=C_0$. The symbols $A,B$ here denote matrices, distinct from the P1 chart names.

In the orthonormal frame a cone perturbation $D$ becomes $C_0^{1/2}DC_0^{1/2}$ in return coordinates. A static perturbation $h=b I_4$ in the flat comparison requires $D=-2bI$, hence a nonzero multiple of $C_0$. It also requires $\delta\log\mu=-3b/(2\alpha)$ with $\alpha\ne0$ and zero shift variation. The cone test is necessary only. At fixed density the full pure transverse, trace-free (TT) targets are the negatives of the two screen tensors. Testing only the screen projection of a contaminated tensor would be weaker.

## 2. An exact search over four sites and 30 third marks

A site set $S$ with zero net change has image

$$
 W_S=\operatorname{span}\{S_i-S_{i_0}: i\in S\setminus\{i_0\}\}.
$$

A static response needs $C_0\in W_S$. For four distinct sites the dimension is at most three. If the static response and a whole TT plane fit, the dimension is exactly three. Remove the scale from each generator using

$$
 M\mapsto M-\tfrac13\operatorname{tr}(C_0^{-1}M)\, C_0 .
$$

The two-dimensional remainder then has to kill a common nonzero vector $k$ in return coordinates. This is also sufficient when $C_0\in W_S$ and $\dim W_S=3$. Indeed a symmetric trace-free matrix annihilating that axis in the orthonormal frame is a screen tensor, and their space has dimension two. The corresponding physical direction in this calibrated comparison is proportional to $C_0^{1/2}k$.

Fix the two bridge marks on $14\to2$ and $16\to4$. Place one unit third mark on each of the 30 internal bonds in turn. Each resulting cone is positive definite. There are $30\binom{24}{4}=318{,}780$ placement and site-set tests. Some placements are equivalent by changes of basis. The count refers to labelled tests.

| Third mark | Four-site sets containing the static direction | Also containing both full TT tensors on some common axis |
|---|---:|---:|
| $2\to10$ | 8 | 0 |
| $14\to22$ | 8 | 0 |
| Other 28 placements combined | 0 | 0 |

For the first row take $\{2,14,22,j\}$, for the second $\{2,10,14,j\}$, with $j\in\{5,6,7,8,17,18,19,20\}$. In all 16 cases the stacked scale-removed matrices have rank three as a map on $k$, so their common kernel is zero. These are all the exceptions for static alone. Reversing the third mark changes the coordinate sign and preserves the test. General multi-bond third windings are outside this enumeration. The original exceptional period line and Hopf frame remain in force.

This test gives the four slots every possible placement, including disconnected sets and arbitrary zero-sum increments. The cell itself contains **no simple four-cycle**, as no two distinct sites have two common neighbors. Treating the four P1 interactions as four literal bonds on this cell already fails. A valid larger embedding would require an independently supplied map, such as paths with additional sites, or a different carrier.

## 3. What five or seven sites can do for the handoff mark

Fix the original third mark $0\to1$. The unrestricted five-site minimum has 16 labelled supports of the form $\{2,i,14,j,22\}$ with $5\le i\le8$ and $17\le j\le20$. The matrices are identical across these choices. See [static_support.md](static_support.md) for the static solution. All these supports are disconnected.

**The five-site supports also cover both TT modes along precisely one axis.** Their common span has dimension four including $C_0$. Remove scale as above. Let $M_1,\ldots,M_4$ denote the resulting columns as matrices, spanning three dimensions. To contain a TT plane, the evaluation $M\mapsto Mk$ on that three-dimensional space must have rank at most one. Equivalently all two-row, two-column minors of $[M_1 k,\ldots,M_4 k]$ must vanish. Writing $k=(x,y,z)$, their exact coefficient matrix on $(x^2,xy,xz,y^2,yz,z^2)$ has rank five with first column zero. Thus $y=z=0$ is necessary and sufficient. The evaluation on $(1,0,0)$ has rank one, as required.

For connected sets, grow every singleton by a neighboring vertex, removing duplicates at each size. Every connected set occurs because a leaf of a spanning tree can be removed while preserving connectivity of the remaining vertices.

| Sites in allowed connected set | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Distinct sets | 24 | 33 | 62 | 141 | 330 | 781 | 1,808 |
| Can give the static cone | 0 | 0 | 0 | 0 | 0 | 0 | 822 |
| Span all six cone entries | 0 | 0 | 0 | 0 | 0 | 0 | 822 |

For example $\{0,1,2,4,5,10,11\}$ gives six independent differences. It can realize the cone tangent for arbitrary linear combinations of both polarizations and the static test, with a single fixed support. This does not establish such a solution of the native time evolution. With a smooth positive endpoint law and two-sided slack, the inverse function theorem also gives a local family of cones on that support. The time and density equations remain independent.

## 4. Exact minimum under the historical gradient

Take the stronger trial identification $p=-\kappa BB^T x$ with $\kappa\ne0$ and fixed unit affinity. This is the one-step linear historical increment on a uniform, no-flip background, used here as memory. Put $G=ABB^T$, $c=\operatorname{vec}(C_0)$. The nonzero scalar and sign do not affect membership in a span. Count bonds with $x_i\ne x_j$. A bond carrying no direct cone response still counts if its actual difference is nonzero.

Remove every bond with unequal endpoints. The remaining components have constant potential. Let $Z$ contain their indicator columns, omitting one for the common additive constant. For this partition the static condition with allowed support contained in the cut is exactly $c\in\operatorname{im}GZ$. Conversely all such potentials vanish in difference on uncut bonds. If neighboring component values accidentally agree, that solution uses a smaller support, which the search checks first.

Process each bond in the fixed order. Equal endpoints are contracted. If the edge is cut, record the separated endpoints and forbid every later contraction connecting them. An edge within an existing component cannot be cut. This visits each partition with connected blocks once, since the component partition uniquely fixes which edges cross. At the end the columns of $GZ$ are sums of the corresponding site columns. Integer row operations test the rank before and after adjoining $c$. The five-or-fewer lower bound already follows from the less restrictive incidence test in [static_support.md](static_support.md).

| Cut size | Connected-block partitions | Static in span | Rank six |
|---|---:|---:|---:|
| 6 | 2,808 | 0 | 0 |
| 7 | 12,320 | 0 | 0 |
| 8 | 45,657 | 0 | 0 |
| 9 | 170,508 | 0 | 0 |
| 10 | 595,140 | 81 | 81 |

One rank-six certificate uses independent constant potentials on $\{1\},\{3\},\{5\},\{6,7,8\},\{17\},\{18,19,20\}$ and a common reference on the other sites. The ten crossing bonds can therefore generate every cone tangent at this level. The rider is essential. These potentials demonstrate range. Setting them from the target would not explain how matter or History produces them. The time-independent real symmetric diffusion step alone still has real multipliers and cannot supply the two nonzero traveling phases of the handoff.

## Sources and replay

The frozen snapshot is [b64366b](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). The baseline formulas are in handoff `01_New_results/A_Winding/geometry.md` §§1–4, `static.md` §§1–2, `travel.md` §§1–2, and `02_Conditional_metric/README.md` §§1–3. See also `framework/aera/r19/edition/chapters/0034-C19.md` 42822–42838 and Q 66199–66239. The earlier distinction between the weight diagnostic and a physical stress tensor is retained.

Run `python3 -B reach.py` and `python3 -B gradient.py` here. The exact results are in `reach.json` and `gradient.txt`. The separate `static_support.py` rebuilds the cell by a different inverse and verifies the five-site and six-transfer bounds independently. The all-mark enumeration reuses the archived projector. The checks use rational arithmetic without a floating rank threshold.
