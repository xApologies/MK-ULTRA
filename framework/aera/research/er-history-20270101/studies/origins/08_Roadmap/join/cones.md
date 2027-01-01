# When the wave cone and the QMO metric give incompatible answers

**Result.** In the 24-site, 33-bond comparison, the cone can respond in all six spatial directions for the original third mark. A stronger requirement fails for every one of the 30 internal choices for that mark. With the same symmetric endpoint variations feeding the wave and the local QMO adjacency, no fixed covectors reproduce the required first-order metric for every zero-total memory perturbation if the squared lapse responds isotropically to the cone alone. This includes fixed spatial determinant. The observed contradiction already occurs in the spatial block.

This is a new test beyond the old affine-patch obstruction. It needs only a first derivative and does not assume agreement on a finite open patch. It uses a comparison graph and returns. Neither those returns nor the full space of perturbations is declared physical. The proof uses no selection at the suspended occurrence.

## 1. What is being tested

Use the exact graph, incidence $B$, projector $P$, mark columns $r$ and edge order in 01_New_results/A_Winding/winding.py. The two bead graphs each have a nine-cycle with three extra vertices forming a triangle, attached at sites 0, 2 and 4. Three corresponding ports connect the beads. Retain both bridge marks and put a third unit mark on one internal edge $k$. Define $R=[r,P_{:k}]$. Suppress the common positive wave scale in $C$ by a single change of units.

At unit conductances the minimized wave form is $C=R^TR$. The exact differential is $R^T\operatorname{diag}(\delta w)R$ by stationarity of the phase corrector. At equal endpoint memory, test the symmetric idempotent differentiable rule $\delta w_{ij}=(p_i+p_j)/2$. Therefore
$$
\delta C=\sum_i p_i S_i,\qquad
S_i=\tfrac12\sum_{e\ni i} R_e^TR_e,\qquad \sum_i S_i=C .
$$
Here $R_e$ is row $e$. The condition $\sum_i p_i=0$ is imposed throughout. This tests a proposed full conserved tangent space. A theory allowing a smaller set must be tested on the actual allowed space.

Use ER200 with $n=N^2$, $\gamma=n C^{-1}$. Let the relative lapse derivative be
$$
\delta\log n=t\operatorname{tr}(C^{-1}\delta C).
$$
This includes every linear scalar response solely to the cone invariant under rotations in its normalized frame. Indeed the only rotation-invariant scalar linear functional on symmetric matrices is a multiple of trace, by diagonalizing and permuting axes. At fixed spatial volume $t=1/3$ by ER200. At fixed lapse $t=0$. A separate shell variable can make this relation fail, as can a fixed two-dimensional patch with a preferred normal.

Take a fixed metric attachment $g_{ER}=\lambda\Xi W\Xi^T$ from r19 (2.16–19) and Genesis_GR_Native_ER_Attachment/DERIVATION.md §§1–3. Use one channel column per quotient site at one comparison point. Hold the reference, gain, phase, chromatic contribution and covectors fixed. Each varying off-diagonal entry has the stated endpoint derivative, with no other changes. This particular test identifies the weight derivative in both calculations. It does not assume this is required in the theory. A fixed edge-dependent factor on the metric derivative would leave the rank argument the same.

## 2. A certificate independent of all unknown covectors

Apply the fixed congruence $X\mapsto C X C/n$ to the spatial metric variation. The reconstruction requires site matrices
$$D_i(t)=t\operatorname{tr}(C^{-1} S_i)C-S_i.$$
In the attachment, the spatial derivative contributed by $p_i$ is a symmetrized product of the spatial part of column $i$ and the sum of its neighbors, up to fixed gains and the same congruence. Each resulting matrix $H_i$ has rank at most two, with at most one strictly positive and one strictly negative eigenvalue. Its quadratic form is a product of two linear forms and vanishes on a plane. This proves the inertia bounds by intersection with any alleged two-dimensional definite subspace.

Agreement for all zero-sum inputs forces $H_i=D_i+Y$ with one common symmetric $Y$, by applying the equality to $p=e_i-e_j$. Hence all 24 determinants must vanish with the **same** $Y$. In three dimensions,
$$
0=\det Y+\operatorname{adj}(Y):D_i+Y:\operatorname{adj}(D_i)+\det D_i.
$$
Here colon denotes Frobenius contraction. Even if the first three coefficients are relaxed to 13 free numbers, the condition fails for fixed spatial volume. With rows
$$[1,\operatorname{flat}(D_i),\operatorname{flat}(\operatorname{adj}D_i),\det D_i]$$
and flat listing six symmetric entries, the first 13 columns have rank 12 and the full matrix has rank 13 in every placement. Factors two on off-diagonals are absorbed into the unknowns.

For all nonzero $t$ simultaneously, take a left null matrix of the rows $[1,\operatorname{flat}S_i]$. This removes the first seven columns for all $t$. In the seven remaining columns, a necessary condition is that every maximal minor vanish, since the coefficient of the last column must be one. Exact rational polynomial elimination in check_cones.py gives a greatest common divisor of selected minors equal to $t$, $t^2$ or $t^3$ for each placement. This suffices to exclude all nonzero $t$. Each column of the two original bridge marks reverses on interchange of the beads up to a reorientation of edges. The replay verifies the induced congruence on every $S_i$ for each opposite placement.

For $t=0$, in each placement the replay displays a pair $i,j$ with $S_i-S_j$ positive definite by its three positive leading principal minors. For example with mark $0\to1$ use $(2,22)$. But $H_j-H_i=S_i-S_j$ cannot be positive definite, because two planes on which the respective quadratic forms vanish intersect in a nonzero vector. This finishes the exclusion. Full ranks, pairs and polynomial witnesses are reproducible from the archived graph with no floating-point tolerances.

## 3. A second comparison on the moving paired network

For the Science 01 routing of switching.md §4 the wave on the common sector is exactly independent of routing. The metric can nevertheless change. Let $d_i$ be the contrast of the two covectors in a cell. Science 01 aera_8820 L121–129 gives a change $\lambda w(d_i d_j^T+d_j d_i^T)/2$ when one intercell bond switches between mixing and matching, holding the rest fixed.

If both states are required to yield the **same full null cone**, their Lorentz metrics must be proportional. In a frame making the first metric Minkowskian, evaluate the second on $(1,v)$ at all unit $v$. Comparing $v$ with $-v$ eliminates mixed components, and constant quadratic form on the sphere fixes the spatial part to a scalar matrix. A nonzero difference would therefore have rank four. The single-bond expression has rank at most two. For nonzero $\lambda w$ it must vanish, which forces $d_i=0$ or $d_j=0$ since a product of real linear forms cannot vanish identically otherwise. For independently switchable bonds, cells with nonzero contrast must consequently form an independent set. This condition also suffices for routing invariance of this attachment. For coordinated switches test the sum, since changes may cancel.

**Implication.** A physically common realization needs more than separate capacity in two inverses. Check a measured allowed tangent family, moving covectors or other independently supplied channels, an independent determinant measurement and timing. A response depending on additional directional or History data is outside this exclusion. Generating covectors from the target metric would invalidate the comparison.
