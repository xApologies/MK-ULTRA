# A signed circulation that survives an actual change of partners

**Result.** Two consecutive field readings on a ring determine a signed circulation in an exactly specified mode. In a paired extension the historical stress rule can replace four active links while this circulation, and the winding of the measured two-slice polygon, stay fixed. The field can be arbitrarily small. A nonzero circulating **initial state** is needed. The switching does not create it from a vanishing one.

## 1. Contacts selected from incoming continuity

Use the paired matching construction in 09_Evolution/dynamics/selection.md §4 with four cells $j$ around a ring, labeled modulo four. Each cell contains two distinguishable sites. Between neighboring cells all four contacts are candidates. Historical signs in each cell are opposite, all orientations parallel and both continuity values in cell $j$ equal to $C_j$. There are no intra-cell contacts. Assume the upstream simultaneous (N.7b–c) comparison of QMO 66199–66239. Do not flip any protected R-stage signs.

The affinity is exactly 1 for like signs and 0 for unlike signs, so the live contacts form a matching on each bond. Both sites in a cell receive the same updates and experience the same stress. A cell flips both its signs or neither. Consequently **at every step**
$$
 C_j^+=C_j+\kappa(C_{j-1}+C_{j+1}-2C_j),\qquad
 S_j=|C_j-C_{j-1}|+|C_j-C_{j+1}|.
$$
Here $0<\kappa\le1/2$ is the source averaging range. For illustration use a positive common baseline and a single excess $d>0$ on both sites of cell 0. The stresses by cell are $(2d,d,0,d)$. When $d\le S_c<2d$ only cell 0 flips. Both incident bonds change partners, replacing four links and leaving four unchanged. The outgoing continuity transfers on each replaced contact had size $\kappa d$. The other two bonds had zero transfer. There is no switch calendar. The next excesses are $d(1-2\kappa,\kappa,0,\kappa)$. Their sum per layer is $d$. An increasing common affine conversion gives the same redistribution of stored energy using the corresponding energy excess.

Use the same conditional link permissions and order as [the chain](rerouting.md). At each depth following the active contacts around the ring returns to the same site after four edges because the product of the four matching signs is positive. Each snapshot thus has two loops. Which labeled sites form a loop can change. This does not assert persistence of a single labeled path across depths.

## 2. An invariant of the wave and a local accounting identity

Test the separate identification $W_{ij}=w_n$ on every active edge and zero on inactive edges, with $w_n>0$ common within each step. This is a conditional specialization of (32.183–185), distinct from a claim that historical affinity always supplies $W$. Put $K_n=c_A^2w_n$, using positive source GraphSpeed for the current test. Let the wave have equal amplitudes on the two sites of each cell at both incoming depths. This is independent of the input continuity. The unforced (1.48) on the changing graph reduces exactly to the ordinary four-cycle equation, since both matchings see the same two neighboring amplitudes. In the sector $H_{j+2}[n]=-H_j[n]$ on both incoming slices, the neighbor sum vanishes and
$$
 H_j[n+1]=2(1-K_n)H_j[n]-H_j[n-1].
$$
The reduction, including the equality and opposite-site conditions, persists by induction. Fixed weights give the source recurrence. Substitution of a common varying weight is a tested extension on fixed vertex labels, without a general stability claim.

For a consistent choice of direction $j\to j+1$ define
$$
 \boxed{\Omega=H_j[n]H_{j+1}[n+1]-H_{j+1}[n]H_j[n+1].}
$$
This local determinant is the same on each of the four edges by the opposite-site condition. Substitution of the recurrence cancels the common $2(1-K_n)$ and gives the identical determinant at the preceding update. No wave speed, physical clock, amplitude normalization or angle fit is needed for its sign. Reversing the loop, or reversing the order of the slices, reverses it. Every local determinant on the full paired graph can be evaluated by following the current edge and comparing amplitudes at the same site labels on the two slices.

Let $v_j=(H_j[n+1]-H_j[n-1])/2$. For the [symmetric modal current](../forward/modal_current.md) at this update and on either current loop,
$$
 \begin{aligned}
 \sum_{j=0}^3 J_{j\to j+1}
 &=\tfrac{K_n}2\sum_j(H_j-H_{j+1})(v_j+v_{j+1})\\
 &=\tfrac{K_n}2\sum_j(H_jv_{j+1}-H_{j+1}v_j)=2K_n\Omega .
 \end{aligned}
$$
The diagonal products telescope. Each remaining determinant is the mean of the adjacent two-slice determinants. Thus the **spatial mean** signed current is $K_n\Omega/2$ at every update. Individual currents need not be equal. This identity does not need time averaging. A pure independent scalar downhill current with equal conductance around this ring sums to zero. The nonnegative allocation in the forward note has the same loop sum on the fixed ring because each redistribution difference telescopes. On changing labeled loops use the supported original current and keep any local reallocation in storage. Varying $w_n$ can do work even while $\Omega$ stays fixed. At fixed $w$ the partner swap alone does zero total graph work on these common fields, since the graph difference annihilates the field.

## 3. What winds?

Associate to site j the measured pair $u_j=(H_j[n],H_j[n+1])$. Along a current loop the four vertices are $u_0,u_1,-u_0,-u_1$. If $\Omega\ne0$ the polygon joining them by straight segments is the invertible linear image of the diamond with vertices $e_1,e_2,-e_1,-e_2$. It surrounds the origin once, with signed winding $\operatorname{sgn}\Omega$. This construction specifies the interpolation explicitly. If the determinant vanishes the polygon degenerates and the signed loop current vanishes. No winding is assigned by this test. A reversal changes the sign without changing any of the scalar energies in the traveling example of reverse/shell_inverse.md §7.

For constant $0<K<1$, the oscillatory component has $\cos\omega=1-K$. With $H_j[n]=\operatorname{Re}(z_j e^{-i\omega n})$, $z=(a,b,-a,-b)$, the determinant is $\sin\omega\,\operatorname{Im}(\bar a b)$. Nonzero determinant therefore also fixes the winding sign of the complex spatial amplitudes with the same polygon convention. In the traveling case $b=\pm i a$ the current has the sign and magnitude found in the forward calculation. No uniformly changing $K_n$ in this sector and no sequence of the permitted matching switches can induce a nonzero $\Omega$ from zero. Departures from common fields, differential forcing, unequal bond strengths or a source of initial quadrature would require a separate mechanism.

## 4. What the result supplies to the Helicon question

Chat 00 0274–0277 and 1323 ask about circulating structure. On this particular solution the contact loop, sign of transport, modal current and polygon winding can all be computed. Under r19 (1.11–12), (32.405) and QMO 65230–65260 the four structural entries have their own carriers. A graph loop is not automatically an admitted Unit String, modal current is not automatically the continuity circulation, and the polygon in two successive field values is not automatically the structural winding or a topological charge of the connection. Its integer is a property of the measured polygon. The result identifies what a conversion must preserve. It does not derive a graviton, a local onset of the mode, or the physical handedness from scalar smoothing.

Run `python3 -I -B check_winding.py`. It checks all 16 labeled cell sign assignments, all 16 cell flip patterns as algebraic controls, the independently stress-selected update, both lifted loops, the changing-weight determinant and current relation, and the null case for zero quadrature.
