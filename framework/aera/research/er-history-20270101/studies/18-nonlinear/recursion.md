# The sign retained by six updates

## The original quadratic and its exact error

Let $H_n$ denote the vector of real modal amplitudes and $\pi_n=H_n-H_{n-1}$ its signed incoming differences. The unit of the index is one recursive update. Keep the same site identities and frame throughout, or first transport the data into such a frame. With arbitrary changing adjacency and a possible drive S, define
$$
 \Delta^2 H_n=-L_n H_n+S_n,\qquad
 d_n=(I-L_n)H_n+S_n .
$$
Here L includes the source wave coefficient. The formula also applies to a measured update without an explicit L by computing $d_n=H_{n+1}-H_n+H_{n-1}$ after the event. The native admitted-mode wave is r19 (1.46–53), (2.2–7) and GR QMO 53610–53683. In D2 one has $L_n=D^T\operatorname{diag}(c_A^2r_n^2)D$, $S_n=0$, with r evolving by its own second-order law. No small-error approximation is made.

The exact recurrence and site quadratic are
$$
 H^+=\pi+d,\qquad \pi^+=\pi-H+d,\qquad
 J_j=H_j^2-H_j\pi_j+\pi_j^2 .
$$
Direct expansion gives
$$
 J_j^+-J_j=(2\pi_j-H_j)d_j+d_j^2 .
$$
Thus the site value can stay constant on one update if $d_j=0$ **or** $d_j=H_j-2\pi_j$. The latter changes the signed map and does not imply the same six-step return. A summed cancellation permits further possibilities. For the [saved ring](input/joint_history.csv), $L_nH_n=H_n$, so $d_n=0$ and $J_j=3h^2$ on all 108 observations. Completing the square bounds both $|H_j|$ and $|\pi_j|$ by $2h$ there. For another zero-residual initial pair, the general limit is $2\sqrt{J_j(0)/3}$, not a prescribed amplitude.

## A necessary and sufficient field test from actual History

For $\lambda=\exp(i\pi/3)$ define $a_n=H_n+\lambda^2\pi_n$ componentwise, where the symbol $\pi$ inside the exponential is the circle constant. This is a change of real coordinates. It adds no complex physical mode. Then
$$
 |a_{j,n}|^2=J_j(n),\qquad
 a_{n+1}=\bar\lambda a_n+\lambda d_n,\qquad
 \lambda^n a_n=a_0+\sum_{k=0}^{n-1}\lambda^{k+2}d_k .
$$
The identity follows from $-\lambda^2=\bar\lambda$ and $1+\lambda^2=\lambda$. In a fixed finite site space the field and signed momentum are bounded **exactly when** these phase-weighted partial sums are bounded. An exact six-step return requires the sum over that block to vanish. For a periodic six-step residual, any nonzero block sum accumulates linearly. Without periodicity the block sum may vary. If $d_k$ is bounded, it suffices to bound cumulative block sums since at most five extra terms occur.

For real data, put $D_i=d_{6m+i}$ in a block. The two exact real zero-sum tests after dropping a common phase are
$$
 (D_0-D_3)-(D_2-D_5)=0,\qquad
 (D_1-D_4)+(D_2-D_5)=0 .
$$
In particular an identical residual at opposite steps cancels. With a comparison orbit of zero residual, the same identity bounds the difference from it by the initial difference in a plus the largest accumulated residual. This is a stability criterion only if those accumulated errors can be bounded uniformly as a function of the initial perturbation. Bounded instantaneous forcing alone cannot do that. A separate estimate is needed for the bridges.

A direct sufficient condition is finite total variation of d. Summation by parts and $|1-\lambda|=1$ give, for $n\ge1$,
$$
 \left\|\sum_{k=0}^{n-1}\lambda^{k+2}d_k\right\|
 \le \|d_0\|+\|d_{n-1}\|+\sum_{k=1}^{n-1}\|d_k-d_{k-1}\|.
$$
This sufficient condition can miss bounded oscillatory cancellations. The signed six-step sum tests precisely the missing phase information. These tests require the same site domain or a justified transport between domains. Re-resolution with changing dimension, erasure or a nontrivial frame holonomy requires its own intertwiners.

## Why a bounded activation alone does not suffice

Frozen r19 (32.183–196) clips LinkAct and specifies a threshold. It does not make the propagation operator fixed, the bridge amplitudes sign-preserving, or the residual sums cancel. As a diagnostic, first prescribe exactly the repeated reference bridges and evolve the linear wave on them. With $q_j(n)=(-1)^n(2,-1,-1)_{j-n\bmod3}$ define
$$
 w_n=(q_n-2q_{n-1})/\sqrt3,\qquad
 \mathcal D z_n=\Delta^2 z_n+L_nz_n .
$$
From the recorded pattern,
$$
 \mathcal D q_n=0,\quad
 \mathcal D w_n=-2(1-x^2)w_n/3,\quad
 \mathcal D(nq_n)=q_{n+1}-q_{n-1}=\sqrt3\,w_n .
$$
Consequently the **same sequence of positive, bounded weights** supports the growing scalar solution
$$
 w_n+\frac{2(1-x^2)}{3\sqrt3}\,nq_n .
$$
This is the secular companion of the preceding Helicon occupation study. The coefficient follows by cancellation. A prescribed graph cannot stand in for its full feedback derivative. This growing solution need not solve the coupled D2 equations when its field changes. The coupled tests in [instability.md](instability.md) and [normal_form.md](normal_form.md) allow the edges to respond.

A source-level claim for the original ER events would need an actual evaluator for the propensities in (32.191–192), an admitted sequence with its memory and orientation, and agreement of its field and bridge updates with the tested dynamics. GR QMO lines 63307–63319 explicitly classify the local-edge replacement as exploratory. This record does not supply an unconditional equation for every admitted ER evolution.

[Exact algebra and 108-cut check](checks/check_recursion.py)
