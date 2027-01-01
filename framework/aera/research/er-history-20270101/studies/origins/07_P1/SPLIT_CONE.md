# When a hidden split can matter to the reconstructed shape

**Conditional calculation.** Suppose the difference between two receiving records enters a 24-site memory as opposite variations at two distinct sites. Which site pairs can hide that difference from the three-return shape? This calculation considers all pairs and every independent third winding. It assigns neither resident to a site and does not convert a transfer into a physical weight.

Use the unit conductances, fixed marks, and endpoint differential in `01_New_results/A_Winding/geometry.md` lines 7–18. The possible endpoint means in frozen `framework/aera/r19/edition/chapters/0034-C19.md` lines 42822–42838, revision `b64366b63976aba49dfb657ad3d87b3bd4ddfe14`, are geometric diagnostics. Their use as conductances here is an additional hypothesis. Take the corrected columns $R=[r,z]$ with $r$ from the two bridge marks and $z$ any nonzero internal circulation on the two beads. The propagation scale, reference and coordinates are fixed. Shape ignores an overall positive scalar multiplier.

## First-order classification

Let $L=\{5,6,7,8\}$ and $M=\{17,18,19,20\}$, the interiors of the length-five chains on the two beads. The pair classes have the following sizes.

| First-order shape response | Site pairs | Count |
|---|---|---:|
| Zero for every third winding | Both in L or both in M | 12 |
| Depends on the third winding | One in L and one in M, or corresponding indices $(i,i+12)$ for $0\le i<12$ outside L | 24 |
| Nonzero for every independent third winding | All remaining pairs | 240 |

For a positive unit variation at site $i$ the cone derivative is $S_i=\tfrac12\sum_{e\ni i}R_e^T R_e$. Opposite variations give $S_i-S_j$. Shape is unchanged precisely when that difference is proportional to $R^TR$. Test first the upper two-by-two blocks, which depend only on $r$. Exact rational cross products of their three independent entries against the entries of $r^Tr$ exclude 240 pairs. The other 36 upper block differences vanish, so any proportionality factor must be zero.

All cycle flows are constant along each of the two chains. The incident dyads therefore agree throughout each interior for every mark, proving the 12 universal cancellations. The remaining 24 pairs compare opposite beads. With $z_B=-z_A$ the corresponding rows reverse sign together and their dyads agree, including the full chain interiors. For each of those 24 pairs, a left-bead circulation with $z_B=0$ and nonzero intensity at the left site gives unequal third diagonal entries. Both winding choices can be realized by integer periods, using oriented cycles. These tests include the exceptional winding from the previous handoff.

## A finite swap differs from unequal steps away from a common baseline

For any full cycle basis $U$ of the vertex incidence matrix and positive edge conductances $K$, set

$$
P_K=U(U^T K^{-1} U)^{-1}U^T,\qquad C_0=d^T P_K d .
$$

Indeed the minimizing current $J=K(d-B^T\phi)$ lies in the cycle space. Write $J=Ua$ and multiply by $U^TK^{-1}$ to obtain $(U^T K^{-1}U)a=U^Td$. Substitution gives the formula. On either chain all five rows of $U$ coincide in the chosen orientation. Consequently the cone depends on that chain only through the sum of its five edge resistances.

Take two sites inside the **same** chain, with all other sites on that chain at a common memory. If two records swap the two memory values, the multiset of unordered endpoint pairs on the chain is unchanged. This holds for adjacent sites as well, since their common edge also retains its unordered endpoints. Any common symmetric endpoint law giving positive conductances then yields exactly equal cones for all marks. Thus a literal interchange of values such as 3 and 4 can be invisible even at finite amplitude under this placement. Clock, density, shift and other observables require separate tests.

A different conversion adds opposite increments $+x,-x$ to a uniform unit baseline, with $|x|<1$. Under the arithmetic mean, an adjacent pair has one edge each of strengths $1+x/2$ and $1-x/2$, a separated pair two each. Write $m=1$ or $2$ accordingly. The chain resistance increases from 5 by

$$
\delta=m\left(\frac1{1+x/2}+\frac1{1-x/2}-2\right)
=\frac{2mx^2}{4-x^2}.
$$

At unit baseline let $P=P_I$ and choose any edge $e$ of that chain. The change in the cycle matrix being inverted is $\delta U_e^T U_e$. The rank-one inverse formula, verifiable by multiplication, gives

$$
C_0(x)-C_0(0)=-\frac{\delta}{1+\delta P_{ee}} R_e^T R_e ,
\qquad R=P d .
$$

Here $P_{ee}=397/2409$ and the first two entries of $R_e$ are $(0,\pm 4/73)$. Hence different absolute increments, including the numerical examples $1/7$ and $2/7$, give different cones and shapes. The difference is nonzero of rank one and cannot be proportional to a positive definite three-dimensional cone. The effect starts at second order. A zero derivative is insufficient to conclude finite invisibility. Applying this conversion requires permission for both signs and any upper-bound changes. Neither conversion is selected by P1.

Run `python3 -B split_cone.py` with SymPy. The script checks all rational pair tests in the complete cycle space, both chain resistance identities and eight direct weighted solves. Compare with `split_cone.txt`.
