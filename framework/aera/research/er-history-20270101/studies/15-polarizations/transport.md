# Two angular amplitudes on the saved ER sequence

## Separate the wave from the frame

Use the existing sign-reversing D2 comparison on the six-cycle. This test uses the wave equation on the given sequence. The [fixed-bridge test](rigidity.md) separately enforces the feedback equation. Write $q_j(n)=H_j(n)/h$ for the dimensionless scalar envelope and $Z_j(n)$ for the recorded phase. Indices j are cyclic modulo six. The [data](input/joint_history.csv) give

$$
q_j(n)=(-1)^n(3\,{\bf 1}_{j-n=0\bmod3}-1)=Z_j(n)+Z_j(n)^{-1},
\qquad Z_j(n)=\exp[-i(2j+n)\pi/3].
$$

The high and low values of $K_j(n)=c_A^2W_{j,j+1}(n)$ are $1/3$ and $x^2/3$ with $0<x<1$, respectively. The low links have $j-n=1\bmod3$ and carry zero instantaneous scalar gap. The high value follows by substituting the orbit at a peak in the wave equation. Both neighbors have the opposite sign and half its magnitude. No speed or strength is fitted.

On the transverse plane write a real pair as one complex number $v=a+ib$. Its corresponding symmetric tensor has screen entries $(a,b,b,-a)$ in row order. This complex notation packages two real angular coefficients, separate from the complex temporal Fourier amplitude of a wave. A passive turn by angle $\phi$ acts by $e^{-2i\phi}$ in r19 (1.130–131).

Test the recorded phase as a **frame angle**. The data then give the change of basis
$$
\eta=e^{2\pi i/3},\qquad F_{j,n}=Z_j(n)^{-2}=\eta^{n-j}.
$$
Each F denotes a real orthogonal two by two rotation when used as a matrix. Factor it into the earlier site frame $\eta^{-j}$ and the temporal class turn $\eta^n$. This interpretation tests the phase. The sampled sixth-turn angles alone also fit any integer spin differing from two by a multiple of six. A physical identification of this frame and a native rotation action on the allowed perturbations would require further evidence.

## What the events fix

A wait gives $F_{j,n+1}F_{j,n}^{-1}=\eta$. A backward move from j to $j-1$ gives $\eta^2$. Comparing the move to a wait at the receiving site leaves a purely spatial factor $\eta$ from j to $j-1$. This uses the factorization into spatial transport at the opening and temporal comparison at the destination, with the same temporal frame for a resident and an arrival.

The [exact replay](checks/check_transport.py) uses the [saved strands](input/strand_history.csv) and [seven reversible tables](input/decisions.csv). Per rule the 432 waits cover all 108 site-time comparisons. The 216 moves sample 72 of the 108 undirected spatial links counted by layer, three moves per active link. The other 36 links have positive low weight and no move. The latter are untested by motion at those particular layers. All seven rules give the same answer.

## Conditional propagation and uniqueness

Suppose the two angular components are admitted as independent amplitudes in a common frame and obey the same QMO wave law on the specified ER sequence. In these coordinates $y_{j,n}=q_j(n)v$ solves the wave equation for every real pair v. This is a conditional construction, since the QMO equation begins with an admitted gravitational mode. In local coordinates define
$$
X_{j,n}=F_{j,n}q_j(n)v,\qquad C_{p\gets r}=F_p F_r^{-1}
$$
for site-time indices p and r. The result is the same wave equation written with all terms compared in the frame at $p=(j,n)$,
$$
 C_{p\gets(j,n+1)}X_{j,n+1}-2X_{j,n}
 +C_{p\gets(j,n-1)}X_{j,n-1}
 +\sum_{k\sim j}c_A^2 W_{jk}(n)(X_{j,n}-C_{p\gets(k,n)}X_{k,n})=0.
$$
Each term factors into $F_p$ times the corresponding common-frame term. Every site-time response has determinant $q_j(n)^2$ as an operator on v. The columns have equal norm and are orthogonal. Both propagate on identical weights, timing, spatial pattern and phase comparisons. Their superpositions are free at this level. The link matrices telescope around comparison loops. This says nothing by itself about holonomy of the full Helicon or chirality connection.

For this proposed pair the unobserved spatial links are forced. Hold the temporal comparisons fixed. At either endpoint of a low link all contributions except that link are determined by the active links and temporal data. Subtract the displayed solution from the equation with any alternative link map. The difference is the alternative minus the displayed map applied to an invertible two-column matrix, times a strictly positive weight. It must vanish. Thus even without assuming a flat extension the missing link map is uniquely forced **for these columns and this law**. In the backward direction the required opening-layer turn is $+120$ degrees, with inverse for the other direction.

Even without using the active moves, reciprocal orthogonal spatial maps are forced for the pair once the temporal frames are fixed. In common coordinates at a peak, the two neighbors have identical nonzero q and the two weights coincide. The two unknown orthogonal matrices must sum to $2I$. For any unit vector both images have norm one, and their average equals that unit vector. Equality implies both fix the vector. Hence both matrices are the identity in the common frame. Each high link meets one peak. Reciprocity and the preceding low-link calculation finish the argument.

This uniqueness argument concerns the candidate common envelope. It is a prediction for an independent transport read of the 36 unsampled links, never an observation of those links.

## A direct failure if the frames are ignored

If the entries of X are instead physical site amplitudes already in one fixed frame, the ordinary untransported recurrence must hold for them. But
$$
 F_{j,n}q_j(n)= Z_j(n)^{-1}+Z_j(n)^{-3}=Z_j(n)^{-1}+(-1)^n .
$$
The first term sums to zero over the six sites. The mean of X is therefore $(-1)^n v$. On every symmetric graph with unforced difference dynamics the mean has zero second difference, since each edge cancels between its endpoints. The actual second difference here is $-4(-1)^n v$. Only the trivial input passes. This failure holds for every choice of symmetric weights. Adjusting a strength cannot cure it.

The two tests are compatible. In the transported case the special phase identifies local axes. The conserved mean belongs to the aligned field $F^{-1}X$. In the untransported case the special phase is part of the signal. These are different physical identifications.

## Link to the curvature and data tests

On the nonsingular connection branch the [moment inverse](curvature.md) can realize the target change $q_j(n)T(v)$ at finitely many sites in aligned screens. One can first choose small initial moments and propagate their two aligned columns by the displayed recurrence. Because the saved q is bounded, a sufficiently small input stays inside the positive Gram domain on the finite periodic comparison, with a common positive margin. At repeated cuts require identical data or explicit time-indexed connection states. This yields a sequence of admissible mathematical connection samples on one prescribed graph under the candidate readout. Constructing the connection at each cut to realize that output does not derive its update from the preceding connection, supply its physical admission, or compute a new ER History. The measured tensor in this construction is a **change in a curvature moment**. Equation (32.366) supplies no authorization to assign it directly to the metric or to the gravitational amplitude.

If an observer projects onto a fixed local axis, retaining its result across changes of F imposes rotating directional samples in aligned coordinates. If the measuring vector itself is multiplied by F along with the response, $\langle Fw,Fy\rangle=\langle w,y\rangle$ and the reading is one fixed common projection. The [scalar and angular tests](rigidity.md) specify the observation they use. A read of one projection never certifies freedom to vary the other.

The work leaves the gravitational selector, allowed feedback and identification of the measured connection open. It tests common propagation on a supplied History, not quantum gravitational closure.

## The ordered Time Shell keeps both columns if both are observed

An additional check uses the actual interior elimination in the MK-ULTRA ER–Time Shell checkpoint §8, H1–H2, with the same ordering as r19 (2.8–10). This **graph shell** is a selection of observed sites. It does not evaluate the physical metric map. The goal here is to check whether eliminating unobserved sites would itself split or erase the proposed pair.

Partition the six vertices into nonempty observed sites S and nonempty interior I. Let $B_n=2I_6-c_A^2L_n$ in common axes. Let $s_n,b_n$ denote the observed and interior scalar amplitudes and $Y_n=(b_n,b_{n-1})^T$ the stacked pair of interior slices. Put
$$
 A_n=\begin{pmatrix}B_{II,n}&-I\\ I&0\end{pmatrix},\qquad
 J_n=\binom{B_{IS,n}}{0},\qquad
 D_n=(B_{SI,n},0).
$$
Then $Y_{n+1}=A_nY_n+J_ns_n$. Iteration gives the memory term $D_n A_{n-1}\cdots A_{k+1}J_ks_k$ for each $k<n$, plus the ordered term from the initial interior state. These products cannot in general be reordered. The full site matrices already fail to commute on the saved branch. Since every common-frame block in the conditional pair acts with an identity on the angular plane, the ordered kernel factors exactly as the scalar kernel tensored with that identity. Internal frame changes cancel between factors. Only the endpoint frame changes survive.

For the first return, the empty product gives $K(n+1,n)=B_{SI,n+1}B_{IS,n}$. At a shell vertex j that has a neighbor in the interior,
$$
 K(n+1,n)_{jj}=\sum_{i\in I} c_A^4 W_{ji}(n+1)W_{ij}(n)>0.
$$
The fixed ring support and positive amplitudes ensure this for each cut edge. Its two-component block is a positive multiple of an orthogonal matrix in the local axes. Hence this particular return has rank two. The full wave at each selected site also has rank two because $q_j(n)$ never vanishes. This does not assert that every entry of the full kernel is nonzero, or that an observer retaining only one scalar has two readouts.

The [shell check](checks/check_shell.py) propagates the actual interior data along the saved periodic sequence for each of the 62 nontrivial labelled node partitions and 18 updates. It verifies 1,116 ordered shell recursions and 2,592 positive first-return diagonal entries for all $0<x<1$. The two-column conclusion follows analytically from the factorization. These are consistency checks of the same model, not independent physical experiments.
