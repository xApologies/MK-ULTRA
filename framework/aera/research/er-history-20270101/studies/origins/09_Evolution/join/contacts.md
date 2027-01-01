# Do actual contact changes carry the Helicon signal?

## 1. A comparison that uses the same four axes on both sides

The four equivalent slots in frames.md determine unit axes $n_i$ with Gram off-diagonals $-1/3$ at balance. Suppose the *actual* orientation mismatch in the earlier Nature (N.7b) family is the angle between these axes in a shared representative. Take all signs equal initially and all six candidate contacts. Use $N=[n_1\ \cdots\ n_4]$. This is a proposed identification of data, not contained in (N.7a). A local frame at a site must be compared after transport. A separately imposed frame gauge must not turn a change of representative into a physical signal. A common rotation of all the compared axes preserves the following measurement.

Write $P_{ij}=(1+n_i^Tn_j)/2$ off the diagonal, $P_{ii}=0$. At balance $N\mathbf1=0$, $NN^T=4I/3$ and the common affinity is $1/3$. For constant tilts of the four axes at fixed rotation angle, the mean form $H=B\theta$ in frames.md has
$$
 \operatorname{sym}(\delta B)=\frac3{16}\delta(NN^T)
    =\frac9{32} N\,\delta P\,N^T .
$$
Indeed the first equation follows by differentiating Rodrigues' formula, and the second follows from $2\delta P=\delta(N^TN)$ after multiplication on the left and right. Trace vanishes by fixed axis lengths. The skew part of $\delta B$ generates a constant internal rotation at the reference and gives zero load response.

The six edge changes sum to zero, since the squared length of $N\mathbf1$ has zero derivative. Conversely every such change is attained. The derivative of the Gram map on four unit vectors has an eight-dimensional domain. A variation with $\delta P=0$ satisfies $\delta N\mathbf1=0$ since $N^T$ is injective. Hence $\delta N=TN$ for some three-by-three matrix $T$. Substitution gives $T+T^T=0$, leaving precisely three common rotations. Rank is five. On this five-dimensional image $N\delta P N^T=0$ implies $\delta P$ vanishes on $\mathbf1^\perp\times\mathbf1^\perp$. Symmetry gives $\delta P=\mathbf1 z^T+z\mathbf1^T$. Its zero diagonal implies $z=0$. This establishes an isomorphism with the five trace-free symmetric spatial components, without adding a physical gain.

For the homogeneous left frame, $C=-3/R$ on these components. Combining the calculations gives the following cross-check between an upstream contact differential and the selected load:
$$
 \delta M_2=-\frac{9\pi}{40R}\,s^3
 \frac{m}{m+10aK}\,N\,\delta P\,N^T .
$$
The direction and component ratios are available even if the common gain is unknown. The number five counts spatial entries before any screen projection. It is not a physical state count.

**How the historical update can test the same input.** For simultaneous old-state evaluation, the measured first-step map on four continuities is $T_C=I-\kappa L(P)$. At balance its common eigenvalue on the zero-sum subspace is $1-4\kappa/3$. With nonzero $\kappa$ one can recover $\delta P$ from the off-diagonal entries of $\delta T_C/\kappa$ at fixed coupling. Three independent small initial contrasts suffice for the linear map because the constant vector is already fixed. The reference factor and a positive threshold can be left symbolic. Small differences avoid flips, and adding a common offset preserves the stresses and fluxes. This is a proposed comparison protocol requiring independently accessible inputs, not recorded experimental data.

## 2. A sign-only change cannot drive this mechanism

At balance put continuity $C_0+\Delta$ at one site and $C_0$ at the other three, $\Delta>0$. In (N.7b) the central stress is $\Delta$ and each other stress is $\Delta/3$. For $\Delta/3\le S_c<\Delta$ exactly the central sign flips. The three incident affinities change from $1/3$ to $2/3$. The central continuity decreases by $\kappa\Delta$ and the other three each gain $\kappa\Delta/3$. This is a first-step upstream result for supplied angles. It does not require changing the protected data of a locked object.

By contrast, encoding each uniform sign as an overall sign on the corresponding matrix section, $r_jU_j\mapsto\pm r_jU_j$, leaves every $\|D_A(r_jU_j)\|^2$ unchanged. The signed matrices are elements of the linear section space. A negative matrix is not being called a proper rotation. Since the potential in (32.295) is independent of $A$, the minimizing connection at fixed section, its curvature and the load-only ER response are identical. A rate or readout with an independent chirality input could distinguish the branches. The actual history would have to supply that input. Thus the first formula above concerns *tilts at fixed signs*. Feeding arbitrary sign-driven affinity differences into it would give a false signal. In particular, the six-affinity variation for the center flip does not even sum to zero.

## 3. How a directional signal can coexist with a protected wave

Use the binary matching criterion in ../dynamics/selection.md §4. Work at fixed address and fixed screen. For an orthonormal screen pair $e_1,e_2$ let $v_\psi=e_1\cos\psi+e_2\sin\psi$. Because the curvature load is a quadratic form, exactly
$$
 L(v_\psi)=h_0+P_+\cos 2\psi+P_\times\sin 2\psi,\qquad
 L(v_{\psi+\pi/2})=h_0-P_+\cos 2\psi-P_\times\sin 2\psi .
$$
Here $h_0$ is half the screen trace. At the reference $h_0=2K^2$. The selected variation in frames.md produces both independent components. For a pure in-screen traceless variation the first-order shift of $h_0$ is zero. A screen with two cell bonds analyzed at $\psi=0,\pi/4$ would give two independent differences. This is a statement about probes, not a claim about selected directions.

Assign the two orthogonal loads to the two complementary matchings on a bond. Suppose the contact rates actually satisfy $\alpha(h_0+t)=\beta(h_0-t)>0$ on the probed range. Then each cell has exactly one open contact to the other cell at every instant. In the symmetric initial distribution, at elapsed parameter $u$ and directional contrast $t$, the probability contrast between the two matchings is
$$
 \langle B_D-B_X\rangle_{\rm indicator}
 =\frac{\alpha(h_0+t)-\alpha(h_0-t)}
 {\alpha(h_0+t)+\alpha(h_0-t)}
 \left(1-e^{-u[\alpha(h_0+t)+\alpha(h_0-t)]}\right).
$$
The initial equal probabilities are the equilibrium at the balanced reference under that rate test. The derivative at zero is $(1-e^{-2u\alpha(h_0)})\alpha'(h_0)/\alpha(h_0)$. Both screen differences therefore survive when the common derivative is strict. This is an exact evolution of an expectation. The grouping by direction matters. If summed across both matchings, the total weighted occupation is always $2w^2$ and the common wave sees the same conductance $w$. The directional statistic, a modulation of the common propagation cone and a source for another field are distinct claims.

The mirror condition has a sharp restriction. If the same positive monotone rates with all controls fixed were required at two different midpoints $h_1<h_2$, then $\alpha(h_i)=\beta(h_i)$ for both $i$. Monotonicity in opposite directions forces both functions to be constant on $[h_1,h_2]$. A strictly responsive branch cannot keep working at freely shifted screen means. This prevents promoting the first-order in-screen example to arbitrary finite backgrounds. A new control or another rule would require an independent derivation.

**Decision.** One admissible family could in principle carry a signal in directional contrasts while retaining a stable spatial wave sector. Under the fixed-wave and fixed-metric-weight comparison, the independent constraint in ../history/routing.md §4 prevents a changing common metric from being inferred just from a rerouting. The tests here are precise targets for the still-missing evaluation of (32.174–178), (32.366) and the native event permissions. ER200 is unchanged.
