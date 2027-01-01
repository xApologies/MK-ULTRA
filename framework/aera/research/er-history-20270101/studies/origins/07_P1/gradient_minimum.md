# The static gradient minimum is exactly ten bonds

**New sharpening of the bounds in static_support.md.** On that same 24-site control, signed transfers with no gradient constraint need six bonds. If the transfers are differences of one scalar potential on the unit graph, the exact minimum for the single static direction is **ten**. A common ten-bond support even spans all six symmetric cone variations at this linear level. The calculation allows disconnected supports and arbitrary infinitesimal signed variations.

Use $U=AL$ in the notation of the previous note. With QMO lines 66201–66239, simultaneous flux on the equal unit-affinity comparison yields $p=-\kappa Lx$ for a continuity perturbation $x$. The test assumes that these increments act as memory in the symmetric endpoint derivative. For nonzero coupling and nonzero static amplitude, remove the common scalar when testing the span. Count the nonzero entries of $B^Tx$. The question is whether $Ux$ can equal $c$ with at most nine such entries.

### Exhaustive lower bound

1. On each twelve-site bead, select the local bonds on which the potential differs. Removing them leaves components carrying constant potentials. Reject a selected bond whose endpoints lie in the same component, since its difference must vanish. This yields the following component partitions, indexed by the number of selected bonds from zero through nine.

| Selected | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Partitions | 1 | 0 | 12 | 38 | 131 | 460 | 1,221 | 2,439 | 3,287 | 3,193 |

2. Pair the partitions on the two beads subject to a total of at most nine selected internal bonds. This gives 401,480 pairs. Sum the columns of $U$ on each component. The resulting columns span all outputs under the imposed equalities. They sum to zero since $L\mathbf1=0$, so one can be omitted. The rank after adding $c$ stays unchanged for exactly 15,476 pairs, even before imposing any bridge equalities. These are the only cases worth testing further.
3. Let $b$ be the remaining budget of unequal bridge bonds. Every surviving pair has $b<3$. Impose equality across each possible choice of $3-b$ bridges by merging component columns. If a configuration has fewer than $b$ unequal bridges, this test still includes it as we never require a chosen difference to be nonzero in the span calculation. All 16,538 tests strictly increase rank upon adjoining $c$. Consequently nine differences cannot suffice.

### Upper bound

Take the six indicator columns of $S$ on the groups $\{1\},\{3\},\{5\},\{6,7,8\},\{17\},\{18,19,20\}$. The product $US$ is invertible. Potentials in the image of $S$ have possible differences only on

$$
(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(8,0),(16,17),(17,18),(20,12).
$$

Thus ten suffice, and the lower bound forces all ten for a nonzero static output in this family. The inverse is a reachability check. Its columns cannot be used to prescribe physical source data. In particular no static fixed point, physical Helicon map, P1 identification or sustained wave is deduced.

Run `python3 gradient_minimum.py` with Python 3.10 or newer and SymPy. The code combines exact rational matrices with integer ranks. This proof uses the same definitions and pinned sources as static_support.md, especially the handoff’s geometry.md L7–18 and static.md L17–38.
