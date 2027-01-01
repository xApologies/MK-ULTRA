# Can signed graph work itself be History Energy?

**Conditional exclusion.** A previous small-variation test compared different nearby initial data. Here a single uninterrupted trajectory can supply signed work changes arbitrarily close to zero on either side. That is incompatible with the inherited least positive admissible Persistence difference if it applies to these returns and one identifies their work directly with an increment. No value of the minimum or scale of conversion is chosen.

Use the [bounded-work hypotheses and notation](edge_work.md) and r19 Mass lines 33–55 and 318–340. GR QMO RP-30.6–8 gives $\epsilon_P>0$ under the minimum contract and $E_{\rm hist}=(P_{\rm end}-P_{\rm start})/\epsilon_P$, where P in this note denotes **Persistence**. In the main balance note the different symbol $P_n$ labels mechanical work. No quantization of all Persistence values is assumed.

## 1. Work summed over complete reference periods

Fix a length $L=6m$, $m\ge1$. This includes 18 updates. At a fixed laboratory edge and starting phase let $F_L$ be the sum of the next L graph-work terms G, in the same units throughout. Thus $G/h^2$ here is $W_e$ in the bounded-work note. Also consider the sum over all edges. The time average at this starting phase under the L-step shift equals the torus average. In each block every cyclic index occurs m times. Translation preserves angle measure. Consequently both the single-edge and the all-edge block sums have mean zero by the edge mean calculation.

It remains to exclude a sum identically zero. This matters because a zero reading alone conveys no information. At fixed positive $x,y,C$ of the homogeneous D2 reference, the finite sum is a polynomial of the signed mean-free two-slice data. It is **not** the zero polynomial for any L. To prove this use a formal line of test inputs with $X_j(n)=(-1)^j H_n$ and $R_j(n)=r_n$ in normalized units. These patterns are invariant under the map. Then
$$
 H_{n+1}=(2-4r_n^2/3)H_n-H_{n-1},\qquad
 r_{n+1}=(A-y r_n^2-4C H_n^2)r_n-r_{n-1}.
$$
Take the two initial present variables equal to an indeterminate t, the preceding ones constant and nonzero. There is no change to the physical equation. The indeterminate is used only to test a polynomial identity. At each $n\ge0$ both degrees are $3^n$. The leading terms for H are nonzero products. Those for r contain a sum of squares with strictly positive coefficients and cannot cancel. Each edge work after the first is
$$
 G_n/h^2=\tfrac23(r_n^2-r_{n-1}^2)H_n H_{n-1}.
$$
Its degree $3\cdot3^n+3^{n-1}$ for $n\ge1$ strictly exceeds all preceding degrees, starting from degree three at zero. The six values agree, so their sum also has nonzero leading coefficient.

Thus for each such L and edge, and also for the total, zero initial block sum is a null condition in the full reduced phase volume. Time shifts preserve null sets. A countable union covers all positive m and all shifts. Conditional on the positive-volume family of smooth Diophantine tori in the prior return study, almost every starting state **within that family in ambient measure** belongs to a torus for which each of these continuous functions is nonconstant at each starting phase. This argument does not claim that an individual prescribed torus must pass. A particular nonzero block is a sufficient witness on that torus.

## 2. One trajectory rules out a scalar identification

By zero mean and nonconstancy, each such function takes both signs. The torus is connected, so its range contains both positive and negative values arbitrarily close to zero. Its L-step translation has dense forward tails since the frequency is Diophantine. Hence nonoverlapping blocks on that **same** trajectory realize both signs arbitrarily close to zero and recur in either sign. Small nonzero blocks are present despite bounded cumulative signed work.

If the positive minimum applies to those block histories, no fixed nonzero multiple of the signed total can be their Persistence increment. Neither can a continuous, strictly monotone scalar function taking zero to zero. The same reasoning applies to an individual link only if the minimum is stipulated for such a link increment. A block of 18 reference steps is not by definition a native admissible identity return. If the minimum is imposed only on primitive steps, it need not apply to a sum of them. A difference of two allowed large changes can be small.

## 3. A separate result under a primitive gap

Assume instead that each D2 step on the whole nearby trajectory is an admissible primitive step, that the native scalar P is continuous in common reduced state and phase coordinates including the limit from the nearby tori to the reference, and that P has one common value on all phases of the reference. On sufficiently close tori every adjacent difference is then smaller than $\epsilon_P$ in magnitude by continuity at the finite set of reference phases. Positive differences are forbidden and P is nonincreasing. Recurrence to any starting point on this compact torus with its phase forces equality at every step. Indeed a single strict decrease would persist in all later values and exclude convergence along a subsequence back to the original value. Hence P is constant on that orbit and, by continuity and density, on its full set of return phases.

Under these assumptions a varying activation cannot be recovered from the scalar P alone. Individual factors of the depth profile, directional data, ordered increments on a different admissible clock or information in a full History can behave differently. A projection that omits ever-growing ancestry needs proof. No such projection is supplied by D2. The argument constrains identifications of energy. It does not exclude native redistribution within a fixed total, rule out a restricted admissible set or prove stability of all nearby states.

[Algebraic checks](check_gap.py) verify the reduction and the noncancellation conditions. No finite computation is used as a proof of recurrence.
