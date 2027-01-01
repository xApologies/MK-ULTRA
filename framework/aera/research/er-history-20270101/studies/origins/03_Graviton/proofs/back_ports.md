# Do the two ER97 metric responses match the ER98 propagation geometry?

**Result for one explicit comparison.** Both responses have rank two. Their two shapes disagree for the marked inputs even after accounting for the unknown lapse and an overall gain. This excludes a particular assembly of the recovered pieces. The archive does not assert that this assembly is the physical one.

## Put both answers in the same coordinates

Use the 24-site graph, $U$, $V$, $W$ and source links in back_er.md. Treat the two independent contact returns as a periodic cell, with intrinsic displacement zero on internal bonds. Orient the three bridges B to A. Choose their lattice translations as $0,e_1,e_2$. These are coordinates on the marked return group, with no choice of laboratory spacing. They do not establish a physical embedding. A balanced triple $(-x-y,x,y)$ has net displacement $(x,y)$. These are precisely the marks of the two ER97 potential columns. Thus the wave vector $k$ is dual to the ER97 return coordinates, and the metric comparison uses the **inverse** of the cone.

Let $B$ be the vertex-by-edge incidence matrix, positive at tails, and $d$ the matrix of translations, one row per unoriented edge in the chosen orientation. On the unit graph put $K=L^+$ and $r=d-B^TKBd$. The periodic scalar minimum in [reverse audit §3](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/reverse-audit-r19/derivations.md) has normalized cone $r^Tr$, since $Br=0$. Define $R$ by the internal drops of $B^TV$ and the three bridge rows $(-1,-1),(1,0),(0,1)$. Direct calculation gives

$$
 BR=0,\qquad d^TR=I,\qquad Z=R^TR=\frac1{33}\begin{pmatrix}130&73\\73&146\end{pmatrix},
 \qquad r=RZ^{-1},\qquad r^Tr=Z^{-1}.
$$

This recovers ER98’s resistance matrix as the metric shape. In a decoupled two-dimensional block the [ER200 law](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/er200-metric-recovery/README.md) requires a spatial block proportional to $Z$. No three-dimensional determinant law has been applied to a two-dimensional object.

## Compare the actual first variations

Use $p=U(a,b)^T$ and the arithmetic endpoint variation $\delta W$ of back_er.md on the same edges for both tests. Let $D$ be diagonal in edge space with entries $\delta W_{ij}$. Stationarity of the cell minimum cancels the potential derivative, giving cone variation $r^TDr$. Differentiating the inverse gives

$$
 \delta Z=-R^TDR=\frac1{33}\begin{pmatrix}4a+38b&44a+38b\\44a+38b&50a\end{pmatrix}.
$$

The competing shell term per common gain is $P=V^TWV$. Calculate $\delta P$ by (1.334) with both covector terms. Three distinct response laws follow.

1. Keep the covectors fixed.
2. Hold the initial site loads $LV$ fixed, retain zero mean and set $\delta V=-K\delta L V$.
3. Keep the two marked return currents fixed and re-solve each bead with those currents. With internal bead Laplacian $D_b$ and potential $H_0$ pinned at its first port, differentiate $D_bH_0=E_b T$ to get $D_b\delta H_0=-\delta D_bH_0$. Here $E_b$ selects ports and $T$ is the three-row matrix above. Maintain the passive first contact by adding $-\delta W_{0,12}/2$ to both A columns and using their negatives on B. The assigned currents on the other contacts may require changed drives.

For symmetric matrices let $[A,B,C]$ be the determinant of rows $(11,12,22)$ in that order. Write $Z_a=\partial_a Z$, etc. Matching with fixed other contributions requires $\delta P$ proportional to $\delta Z$ modulo $Z$, since the unknown scale changes only the $Z$ component. Even the first input fails.

| Covector law | $[Z,Z_a,P_a]$ | Squared shear ratio in the same reference $Z$ |
|---|---:|---:|
| Fixed | −935774/107811 | 0.890887 |
| Fixed loads | 103708556/1651771 | 0.266353 |
| Fixed marked returns | −2365910/11979 | 1.199089 |
| Cone target | 0 | 1.207741 |

The squared shear ratio compares the two probes using $\operatorname{tr}[(G^{-1}A-\tfrac12\operatorname{tr}(G^{-1}A)I)^2]$ first for $A=P_a$ then $P_b$, dividing the first by the second. Set $G=Z$ in the table. The exact target is $541069/448001$. A common fixed change of coordinates conjugates the mixed matrices and preserves this ratio. A fixed relative isometry of the baseline and a common scalar gain cannot cure the discrepancy. If instead the entire positive block $P$ is identified with the metric up to an arbitrary fixed congruence and scale, use its own baseline $G=P$. The three ratios are then 3.890253, 0.460432 and 0.886669, again distinct from the target. All comparisons use identical physical probes in the stated order.

Even allowing the gain to vary in the original common coordinates would require $[Z,P,P_i]/[Z,P,Z_i]$ to be identical for $i=a,b$, since the gain derivative contributes only along $P$. The exact replay rejects this in all three cases. A different input assignment, a state-dependent frame, other metric contributions, or a different cell geometry requires a new calculation. In particular, before ruling on aera one would need the authorized relationship among memory weights, propagation weights, geometry and phase.

**Replay.** Run `python check_ports.py` next to `check_doublet.py`. The full results are in ports_results.txt. Both programs use exact arithmetic. No two-by-two array of fitted response coefficients is introduced.
