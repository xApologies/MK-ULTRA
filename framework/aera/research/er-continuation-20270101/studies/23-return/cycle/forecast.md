# Predicting the next strength from one circulating record

**Result.** With independent readings of signed modal current and endpoint fields, two preceding strong contacts at one fixed address suffice to predict a weak crossing and its successor under a known homogeneous D2 law. Even if the three ratios in the equation are unknown, three earlier windows generically recover them without dividing by a weak current. This calculation does not use an imposed restart. The exact repeating wave is an exceptional record with no such identification.

## 1. The return being claimed

In the [single recorded circuit](../trace/visits.csv), 36 tracked shares return to their starting sites. Four arrive after 14 updates, four after 15, six after 16, ten after 17 and twelve after 18. Of the 24 with a next recorded decision, all wait on that decision, 16 at a high outgoing bond and eight at a low one. Each share used all six directed contacts exactly once. At each address, the 12 moving triples are disjoint. The [ledger check](../trace/check_visits.py) does not join the end back to the beginning.

A later visit of the **wave** to a fixed bridge can be studied without a second crossing of that bridge by a particular share. The high/low pattern repeats after three updates. Signed fields recur after six on the reference. Eighteen is the full period used for the reference itinerary. On the nearby tori, a return in this note means sampling the same directed contact at the same reference phase. Neither exact periodicity nor a physical return of the same three named shares is assumed. The weights alone do not establish who passed.

## 2. Which observations are needed

Use the homogeneous, unforced, mean-free six-cycle in [the stability argument](../stability/stability.md). Denote the scaled field by $X=H/h$, the signed bridge amplitude by $R=r/u$, and the squared bridge strength in units of $u^2$ by $R^2$. Work near the positive branch with the same reference units throughout. The dimensionless ratios $A=2+\nu r_*^2/I$, $y=\nu u^2/I$, $C=c_A^2 h^2/I$ are those of D2. The reference imposes $c_A^2u^2=1/3$. On one fixed ordered edge $i\to j$ write
$$
 g_n=X_i(n)-X_j(n),\qquad v_n=(X(n+1)-X(n-1))/2,\qquad
 D_n=g_n(v_{i,n}+v_{j,n}) .
$$
Use the current in field units squared, $\mathcal J=J/h^2$, from the symmetric endpoint split of r19 (2.7). For $K_n=c_A^2r_n^2=R_n^2/3$ it gives
$$
 \mathcal J_n=\tfrac12 K_n D_n,\qquad
 R_n=\sqrt{6\mathcal J_n/D_n}\quad(D_n\ne0).
$$

The six is forced by the symmetric split and the wave scale. The opposite orientation reverses both signs. On the reference $\mathcal J=-3/4$ at each strong cut and zero at weak cuts. Equivalently $J/(9h^2)=-1/12$ at each strong cut. The controls in [check_signal.py](check_signal.py) recover unit squared strength on all 64 interior strong rows. For 32 weak rows the numerator and denominator vanish. This is an arithmetic check on a constructed record. A current computed from the unknown strength one is attempting to infer cannot independently test that strength. The total $9h^2$ must not be recomputed as a varying normalization on another trajectory.

**Changing graph.** To check what the observable means, allocate the edge cross term equally at the two endpoints and put
$$
 E_{i,n}=\tfrac12(X_i^+-X_i)^2+\tfrac14\sum_{e\ni i}K_{e,n}g_{e,n}g_{e,n+1}.
$$
Subtract the incoming value. The kinetic difference is $v_i\Delta^2 X_i$ and the current-graph part of the edge difference is $K g(v_i-v_j)/2$. The remainder gives exactly
$$
 E_{i,n}-E_{i,n-1}+\sum_j\mathcal J_{i\to j,n}
 =\tfrac14\sum_{e\ni i}(K_{e,n}-K_{e,n-1})g_{e,n-1}g_{e,n}.
$$
The right side vanishes on the reference. Away from it the polynomial is not identically zero. One can vary a single preceding edge magnitude while both successive differences on that edge are nonzero. Thus the bare assignment of this storage and this current to the conserved continuity law (32.193) fails for generic nearby states, including almost every point in a positive-volume family. A separate correspondence accounting for graph work or different native observables is necessary. There is no freely inserted compensating flux here.

## 3. Forecast with no weak-current division

Let $n$ be a nominal weak visit. The preceding two times at this address are strong on the reference, with nonzero denominators. This property persists sufficiently near the orbit. Set
$$
 P_k(r)=(A-yr^2-Cg_k^2)r .
$$
At cut n, the fields through n complete both earlier velocity readings, at $n-2$ and $n-1$. Therefore
$$
 R_n=P_{n-1}(R_{n-1})-R_{n-2},\qquad
 \boxed{W_{n+1}/u^2=[P_n(R_n)-R_{n-1}]^2}.
$$
No later field or strength enters. The sign of $R_n$ is preserved in the calculation. Positivity of the two preceding amplitudes must be separately justified. A sign change, a zero denominator or adverse measurement precision may prevent a unique forecast. Rereading $D_n$ before the successor arrives would be circular. The [calculator](forecast.py) uses only fields through n for prediction.

## 4. Eliminate the unknown weak amplitude in earlier windows

Use exactly the same law and edge, and define the row
$$
 B_k=(R_k,-R_k^3,-R_k g_k^2).
$$
Express $R_n$ once from the left and once from the right. This eliminates it and yields
$$
 (B_{n-1}-B_{n+1})(A,y,C)^T=R_{n-2}-R_{n+2}.
$$
All four samples are nominally strong. The actual data must distinguish the sign convention and use the same units as the law. Only the *earlier* windows may use both sides. Current at $n+2$ needs fields through $n+3$. Each completed window also supplies the omitted central bridge equation as a consistency check. With three independent rows, inversion is unique. If a reference calibration is present, verify its two equations. Reject incompatible rows, unphysical signs, altered units or a changed law. A fourth later window tests the law. This is identification of existing ratios under a testable model, not determination of physical constants by fitting a gain.

**Why three such windows can actually work.** Fix centers $0,d,2d$ on edge 1, where $d$ is 3, 6 or 18. Translation gives other choices of origin and edge. In signed amplitudes the determinant of these three rows is a polynomial in the two initial slices with rational functions of $x,y$ as coefficients. Mean-free field constraints are linear. Its nonvanishing can be checked anywhere regular in the algebraic continuation. [check_signal.py](check_signal.py) substitutes $x=2,y=0$ outside the physical range and uses the specified algebraic slices at cuts $-3,-2$ modulo the prime 1000003. The nonzero residues are 889371, 416482 and 476726, respectively. This is a polynomial identity test only. No member of the physical family was selected. The proof works because a zero rational identity at generic arguments could never have these regular nonzero residues.

It follows that for almost every physical parameter pair in the open simple elliptic region the determinant is nonzero for almost every mean-free initial state. The excluded sets have zero Lebesgue measure. Time shifts are allowed by the invertible symplectic map, so a countable union covers exceptional windows. The returning tori occupy positive 22-dimensional volume collectively near the orbit by the [local KAM theorem for maps](https://amath.colorado.edu/pub/dynamics/papers/SympMaps.pdf#page=5). Thus the result holds on almost every starting state within that family in the ambient measure sense. This is stronger than exhibiting nonzero rank at a chosen perturbed state. It does not guarantee this particular sampling scheme on each individual torus. With direct strength readings, [the independent geometric proof](../stability/stability.md) gives informative visits on every full-dimensional torus considered there.

For $d=6$ the first three centers may be 0, 6, 12 with fields from $-3$ through 15. At center 18, use the currents at 16 and 17, and fields through 18, to predict the product at 19. Inspect the independently measured product only afterwards. In contrast, on the exact reference every row difference in this test vanishes. Continuing that orbit or copying it into a longer table cannot identify the missing response. Determinants can be arbitrarily small close to it. No noisy-data performance is asserted.

