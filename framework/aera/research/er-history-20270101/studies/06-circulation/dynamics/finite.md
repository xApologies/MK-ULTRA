# A nonlinear guarantee for a specified number of updates

This is a finite-time companion to [the linear result](stability.md). It applies to the full local D2 map, including disturbances that break half-turn symmetry. It concerns the weak-edge, sign-reversing orbit with $0<x<1$, $b>0$, on the six-cycle. The guarantee is **for each specified finite horizon**, with an allowed initial error decreasing as the horizon grows. There is no assertion that a fixed nonzero disturbance stays small forever.

## 1. Work directly in dimensionless field and bridge variables

Write $X=H/h$, $R=r/u$, $D X_j=X_j-X_{j+1}$ in cyclic order, with the constants of [the orbit](orbit.md). All products of edge quantities in the next equations are entrywise. The dimensionless equations are
$$
 \Delta^2 X=-U D^T[R^2(DX)],\qquad
 \Delta^2 R=-(b/9)R(DX)^2-yR(R^2-\beta).
$$
Use both consecutive slices in the state. Remove the uniform field coordinate on both slices or keep its value fixed with no velocity. The calculations below take zero mean. This is an invariant linear restriction, since the sum of the field forces vanishes. Use $M=\operatorname{diag}(-P,P)$ where $P$ advances the full six-ring by one. If $q=(X,R)$ and $\mathcal F(q)$ denotes the two forces on the right, take state $(M^{-n}q_n,M^{1-n}q_{n-1})$. The moving-frame map is exactly
$$
 (v,w)\longmapsto\big(M^T[2v+\mathcal F(v)-M^T w],v\big).
$$
The rotating orbit is a fixed point $(v_*,v_*)$. Its derivative $A$ is the block matrix with upper row $(M^T[2I+\mathcal F'(v_*)],-(M^T)^2)$ and lower row $(I,0)$. Changing the units from the mass-scaled linear test is a constant similarity. Assume the reduced parity blocks passed the interior simple-root test. Then the mean-free map is diagonalizable with unit-modulus eigenvalues. Use the maximum absolute component across both slices. One valid computable bound on $\|A^m\|$ for all $m\ge0$ is
$$
 K=\sum_{\lambda\ {\rm distinct}}\|\Pi_\lambda\|_\infty,\qquad
 \Pi_\lambda=\prod_{\mu\ne\lambda}(A-\mu I)/(\lambda-\mu).
$$
Use the induced norm on the mean-free subspace. For an upper bound one can also extend each projector by first subtracting both field means and use the full maximum absolute row sum. The triangle inequality gives the bound and $K\ge1$. There is no fitted tolerance. If a bound is used numerically it must be rounded outward. This proof is symbolic.

## 2. A radius derived from the nonlinear terms

Let $e$ be the moving-state error, $s=\|e\|_\infty\le1$. At the reference point $|DX|\le3$, $|R|\le1$. Perturbations in these variables are respectively bounded by $2s,s$. For $R^2 DX$ the terms beyond linear have size at most $(3+4+2)s^2$ from the terms with two bridge errors, one of each, and the cubic. The divergence has norm at most two. For $R(DX)^2$ the three corresponding bounds are $(4+12+4)s^2$. The cubic $R^3$ contributes at most $4s^2$. Signed permutations preserve the norm. Thus
$$
 \|e^+-Ae\|_\infty\le C s^2,\qquad C=\max(18U,20b/9+4y).
$$
Given $N\ge1$ updates, let $\varepsilon$ bound the measured initial error across **both** slices at 0 and $-1$. Set $r=2K\varepsilon$ here only, a dimensionless error radius unrelated to bridge amplitudes. The zero-error case is exact. Otherwise require
$$
 r<\min(1,x),\qquad 2(N+1)KCr<1 .
$$
Expansion of the recurrence about the linear map gives, as long as earlier errors are at most $r$,
$$
 \|e_n\|_\infty\le K\varepsilon+nKC r^2<r\quad(1\le n\le N+1).
$$
Induction closes the estimate. All edge amplitudes stay positive. The extra slice permits measuring centered currents through update $N$. The bound is sufficient and can be conservative.

## 3. A sign test for actual nonlinear trajectories

At the orbit, every adjacent determinant divided by $h^2$ is $-3$. Its change has absolute value at most $8r+2r^2$ by expanding two products with entries of magnitude at most 2. In the same units the spatial mean current is $-1/2$. Each individual edge has current $U R_j^2 g_j(v_j+v_{j+1})/2$ with $g=DX$ and $v=(X^+-X^-)/2$. The reference gap and sum of neighboring velocities have magnitudes at most 3, and each changes by at most $2r$. The squared amplitude changes by at most $2r+r^2$. Consequently the per-edge current error is at most
$$
 B(r)=\tfrac U2[(2r+r^2)(3+2r)^2+2r(3+2r)+6r].
$$
If $8r+2r^2<3$ and $B(r)<1/2$, the complete nonlinear motion has **negative spatial mean current at every tested step**. Each bond also has negative mean current over every complete three-step window in the interval, since its reference average is $-1/2$. The two-sample polygon keeps winding $-2$ under the stated straight interpolation. Indeed continuously interpolating the sampled amplitudes from their reference values preserves each strictly negative determinant by the same error bound, so the polygon cannot cross the origin. Reversing the ring orientation reverses both signs.

All inequalities hold on a nonempty neighborhood for every finite $N$ at any fixed point in the certified linear domain. This is stronger than tracking a single exact trajectory, and weaker than uniform-in-time nonlinear stability. It gives no capture mechanism from a standing wave. The equations used here have exploratory status in QMO.
