# What the saved phase and continuity can carry

The result below is a finite comparison. It assumes that the recorded shares remain individually linked at each step and that distinct occurrences can be represented by orthonormal vectors. These assumptions are stronger than a record of net flow. The construction uses the existing phase, occupancy and Hilbert norm. It introduces no adjustable coefficient.

## The lossless state

At update $n$, share $i$ occupies site $j_i(n)$. Group the 36 occurrences into cells $b$ by site. Write $N_b$ for a cell's population. Its phase $Z_b$ is the recorded site phase, with the angle measured in sixths of a turn.

$$
 Z_j(n)=e^{i(-2j-n)\pi/3},\qquad
 \frac{H_j[n]}{h}=2\operatorname{Re} Z_j(n).
$$

Each move from $j$ to $j-1$ adds a sixth of a turn and each wait subtracts a sixth. Thus the unitary $D_n$ that transports the linked occurrence basis with its recorded phase increment multiplies each vector by $Z'_c/Z_b$, where $c$ is its next cell and a prime denotes the next layer.

Choose the equal-amplitude embedding $E_n|b\rangle=\sum_{i\in b}|i\rangle/\sqrt{N_b}$. Disjoint supports and normalization give $E_n^\dagger E_n=I$. The compressed evolution $T_n=E_{n+1}^\dagger D_n E_n$ is a contraction. If $M_{cb}$ counts occurrences passing from $b$ to $c$, then

$$
 (T_n)_{cb}=\frac{Z'_c}{Z_b}\frac{M_{cb}}{\sqrt{N'_c N_b}},\qquad
 a_b=Z_b\sqrt{N_b/36},\qquad
 (T_na)_c=Z'_c\sqrt{N'_c/36}.
$$

The last identity uses $\sum_b M_{cb}=N'_c$. This normalized state gives the recorded fractions under the Born rule. The interpretation of the fractions as probabilities is a comparison assumption. The coefficients of $a$ differ from the bare phase field because the embedding must account for occupancy.

## Exactly how many directions survive

Norm equality holds precisely when $D_nE_n a$ lies in the image of $E_{n+1}$. Divide the amplitude of every occurrence by its current site phase. These ratios are unchanged along linked paths. In the image of an embedding they must be constant within each cell. Thus the dimension surviving an entire sequence of compressions is the number of connected components obtained by joining occurrences that ever share a cell during those snapshots. Each component has one independent complex constant. A loss at any earlier compression cannot be reversed by later contractions.

| Cell definition | Dimensions after 1, 2, 3, 4, 5 snapshots | Continuing dimension |
|---|---|---|
| Site | 6, 2, 1, 1, 1 | 1 |
| Site and inherited class | 18, 8, 5, 4, 3 | 3 |

Every site retains residents. On one update the active bonds connect two triples of sites. The next update connects the two triples, explaining the site-only dimension of one after two steps. The [checker](checks/check_phase.py) computes both component sequences for every starting layer of the saved cycle.

The second test grants the earlier D4 class $r=(k+n)\bmod 3$ with $k$ the starting offset. Three components of twelve occurrences each remain. For each current $r$, a normalized vector on its cells has entries $Z_b\sqrt{N_b/12}$ there and zero elsewhere. The map advances this vector to the corresponding next-layer vector at $r+1$ modulo three. The cyclic shift in these moving bases has one uniform character and two conjugate nontrivial characters. This is a discrete kinematic symmetry. The movement of the class names alone supplies neither a physical rotation action nor helicity. Position probabilities alone are insensitive to the relative phases of these three components.

## Why probability weights cannot simply become amplitudes

Consider the separate trial of putting the nonnegative scalar path probabilities directly into the phase sum. Use disjoint path events with total mass at most one per input, orthonormal input and output labels and no additional channels or renormalization. Let $m_{yx}$ be the mass reaching output $y$ from input $x$, and let $K_{yx}$ be the sum of those weights times their unit phases. For every fixed input,

$$
 \sum_y|K_{yx}|^2\leq \sum_y m_{yx}^2
 \leq \left(\sum_y m_{yx}\right)^2\leq1.
$$

Isometry requires equality throughout. The first bound then demands aligned phases at each occupied output, the second permits only one occupied output, and the last demands unit total mass. Orthogonal columns require distinct assigned outputs. For a finite square map this gives a permutation with phases. This restriction concerns only the direct probability substitution. QMO separates the general complex interaction kernel from the scalar transition and configuration kernels.

## Sources and limits

- [Strand record](input/strand_history.csv) and [site record](input/joint_history.csv) from the earlier circulation comparison. The earlier cyclic construction numbers the two opposite copies of offset $k$ by $2k$ and $2k+1$. This indexing checks the comparison class and cannot supply a physical witness.
- MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14, r19 chapter 3, lines 1003–1088, 3103–3112 and 5614–5658. See (3.71), (3.75–77), (3.231) and (3.435–37) for the required dynamics, measurement and image-isometry conditions.
- GR QMO canonical lines 54110–54144, 65580–65643, 65762–65773 and 66439–66461 distinguish admissible cuts, nonnegative path masses, phase sums, gravitational-sector isometry and physical realization. The phase used here comes from the saved trajectory. Its identification with the general interaction phase would require independent evidence.

No physical gravitational projector, generator, vacuum or full quantum Time-Shell map has been deduced by this comparison.
