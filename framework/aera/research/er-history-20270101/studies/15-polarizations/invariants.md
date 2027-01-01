# Which parts of History could detect the two angular changes?

The finite-graph inverse in [curvature.md](curvature.md) uses the broader connection space of (32.335). This note tests a more restricted global realization and the separate question of incidence memory. It uses r19 (32.253–266), (32.335–346), (32.354–366) and [symbolic checks](checks/check_invariants.py).

## A global two-component test on the round three-sphere

Start with the homogeneous nonflat background $A=k\theta$ of (32.255). The broader space of Lie-algebra-valued forms contains $A=M\theta$ for a constant real matrix M mapping the three Maurer–Cartan components to the internal basis. This test is a mathematical specialization of (32.335), **beyond** the supplied one-scalar family. In linked oriented orthonormal frames the dual curvature is
$$
 B=\gamma(\operatorname{cof} M-M).
$$
Here $\gamma$ is the coefficient of $\star(\theta\wedge\theta)$ in those frames. It is fixed by the round radius, algebra normalization and orientation, with $3\gamma^2=\mathrm{C3}/\mathrm{R3}^4$ in (32.259). Indeed the derivative contributes $-M$ by (32.254), and the bracket is proportional to the cross product, which transforms by the cofactor matrix. This extends to singular M by polynomial continuity. The Chern–Simons representative is
$$
 \mathcal C(M)=N\left[2\det M-\operatorname{tr}(M^TM)\right].
$$
The cubic term transforms by the determinant. The term containing the exterior derivative contracts two internal indices in the invariant metric, so it is proportional to $\operatorname{tr}(M^TM)$. Evaluating at $kI$ fixes the two coefficients by (32.266).

Let $M=kI+T$ with $T_{11}=u=-T_{22}$, $T_{12}=T_{21}=v$ and other entries zero. In this note T is a **connection perturbation**. Put $\rho=u^2+v^2$, $b=k(k-1)$ and take the third axis as the comparison normal n. Direct multiplication gives
$$
 B/\gamma=bI-(k+1)T-\rho nn^T,\qquad
 (M_2)_{\rm TT}=\frac{16\pi}{15}\gamma^2 k(k-1)(k+1)T .
$$
The transverse-traceless output is exactly linear even at finite amplitude. The two independent entries of T have the same gain. This comparison degenerates at $k=-1,0,1$. The other changes are
$$
 \mathcal C(M)-\mathcal C(kI)=-2N(k+1)\rho,\qquad
 \frac{\Delta\operatorname{tr}(B^TB)}{\gamma^2}=2(3k+1)\rho+\rho^2.
$$
The angular pair preserves both scalar records at first order. It generally changes them at second order. This example is globally smooth on $S^3$. Homogeneity by itself supplies no traveling profile.

## A nonlinear restriction on this family

For $0<k<1$, $N\ne0$, even a nearby **general** constant matrix M cannot give a nonzero angular perturbation with both scalars exactly fixed. A left orthogonal transformation of positive determinant leaves both records and the Gram matrix invariant. By polar decomposition work with a positive symmetric matrix near $kI$, written as $(k+d)I+Y$ with Y symmetric traceless. The Chern–Simons class is taken locally, so equality modulo integers is equality of nearby representatives. At the reference the derivative of $\mathcal C/N$ in d is $6b\ne0$. Thus equality fixes d smoothly and
$$
 d=\frac{k+1}{6b}\|Y\|_F^2+O(\|Y\|_F^3).
$$
The normalized change of scalar curvature load is therefore
$$
 \frac{\Delta\operatorname{tr}(B^TB)}{\gamma^2}
 = 6b(2k-1)d+(3k+1)\|Y\|_F^2+O(\|Y\|_F^3)
 = 2k(k+2)\|Y\|_F^2+O(\|Y\|_F^3).
$$
The quadratic term is strictly positive. Hence in a sufficiently small neighborhood the only solution has $Y=0$, and then $d=0$. The expansions follow on diagonalizing Y and evaluating the determinant and cofactor expressions. This restriction concerns constant M at fixed global class and scalar load. The corridor construction in [curvature.md](curvature.md) allows spatially varying forms and does not keep every local scalar fixed away from sampled points.

## If ER activation depends on the angular load

At a frozen context let $p=l/(l+m)$ be the stationary active fraction (32.357) for positive on- and off-rates $l,m$. With other variables held fixed, the derivative in the directional Helicon load L is
$$
 p_L=(m l_L-l m_L)/(l+m)^2.
$$
Under the monotonicity proposal (32.361) this is nonnegative, and strictly positive precisely if at least one indicated derivative is strict. A known unchanging p with positive sensitivity then fixes the first-order change in L at the monitored direction. In the moment inverse a pure TT change with entries $(a,b)$ changes a screen reading along direction $(x,y)$ in proportion to
$$
 (x^2-y^2)a+2xy b.
$$
Two such rows for $(x,y)$ and $(d,e)$ have determinant $2(xd+ye)(xe-yd)$. Nonparallel, nonorthogonal projected directions with strict sensitivity would remove both changes at that point if those two stationary fractions were required to stay fixed. With three equally spaced doubled angles the row Gram is $3I/2$. This last comparison applies to repeated observations of the same pair in one frame, or a known transported pair after dividing out its nonzero envelope.

The stored binary moves and waits are neither measured rates nor exact stationary probabilities. The proposal allows zero sensitivity. A known scalar trace, an unchanged set of active bridges, fixed path transports, fixed directional rates and full History equality are distinct tests. No inference here turns equal individual events into equal rates. A complete two-input demonstration must state which of these data are actually frozen under the allowed perturbations, then recompute every other affected variable.
