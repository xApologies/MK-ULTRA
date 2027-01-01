# All-time circulating trajectories with informative returns in D2

**What changes.** The earlier finite-duration estimate controlled a neighborhood for a long but finite time. Here we obtain a family of trajectories that stay near the circulating solution for all integer times. On each of them every bridge varies in strength on repeated visits to the same six-step phase. At one bridge those visits supply three independent equations for the response law. No restart, outside drive, noise or fitted gain is needed. These conclusions apply to invariant tori of the unforced homogeneous D2 comparison, for almost every parameter pair in its simple elliptic region.

**What stays open.** The original exactly repeating wave stays on its own orbit. It does not spontaneously enter any of these tori. The tori represent nearby initial data. Their existence does not establish confinement of every small perturbation. The saved labels do not identify a parameter pair or prove the occurrence of such data. The graph and addresses are fixed here. Native activation, physical orientation, survival of identity under re-resolution, and Lyapunov stability of the whole neighborhood remain open.

## 1. The exact map and the tested region

Use the [ER–Time Shell equations D1 and D2, §7.1](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L236-L265). [GR QMO](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63307-L63319) treats this as exploratory. Take the fixed six-cycle, common inertia I and quartic coefficient $\nu>0$, zero field mean and mean velocity. Let $P$ shift a vector by one site, $(Pz)_j=z_{j-1}$, $D=1-P^T$ with 1 here the identity, $M=\operatorname{diag}(-P,P)$. Use dimensionless positions $v=(X,R)=(H/h,r/u)$ with reference scales $h,u>0$. The reference is $M^n U$ where $U$ consists of $(2,-1,-1)$ twice followed by $(1,x,1)$ twice. Substitution gives
$$
0<x<1,\quad c_A^2u^2=1/3,\quad y=\nu u^2/I>0,\quad
A=2+\nu r_*^2/I=2/x+yx^2,\quad
9C=b=(1-x)[1+2/x-y(1+x)]>0,\quad C=c_A^2h^2/I.
$$

In the moving frame each slice uses its own $M^{-n}$. The map on current and preceding slices is
$$
F(v,w)=(M^T[Q(v)-M^T w],v),\qquad
Q(v)=\left(2X-\tfrac13 D^T(R^2 DX),\ AR-yR^3-CR(DX)^2\right),
$$
where powers and products inside the force are entrywise. The fixed point is $(U,U)$. With $m=\operatorname{diag}((b/3)I_6,I_6)$, canonical momentum is $p=m(v-M^T w)$, up to a common scale. The force $m(Q(v)-2v)$ is the negative gradient of
$$
\sum_e\left[\tfrac C2R_e^2(DX)_e^2+\tfrac y4R_e^4-\tfrac{A-2}2 R_e^2\right].
$$
Thus kick, drift and simultaneous frame rotation give a real analytic symplectic diffeomorphism. The mean-free subspace is invariant and symplectic of dimension 22. In these coordinates the constant symplectic form is
$$
\omega((v,w),(a,d))=(M^Tw)^T m a-v^Tm M^T d .
$$

Write $L=DF(U,U)$. Require 11 distinct conjugate pairs on the unit circle away from $\pm1$ after mean removal. This open region is nonempty. For clarity, the earlier frequency test in aera_ER_Nonlinear_Stability.zip, frequencies.md §1, reproduced by [the frequency checker](check_frequencies.py), can be reproduced by splitting into opposite-site even and odd modes. Put $t=z+1/z$, $d=y-1$. The monic reduced determinant factors at $x=1$ are
$$
(t-2)(t+1)(t+2d)(t^2-2dt+4d^2-3),\qquad
(3t-2)(t-2d)(9t^2+15t-2)(t^2+2dt+4d^2-3)/27 .
$$
For $0<d<1/2$ away from coincidences all roots are simple and interior to $(-2,2)$ except 2. The even factor evaluated at $t=2$ for general x is $16b(x+2)^2(x-1)^2(x^3y-1)/(3x^2)$. This follows by substituting opposite-site periodic triples in L and removing the uniform field. Hence the boundary root enters the interval for x sufficiently close to 1 from below. The limit $x=1$ itself is excluded. No numerical physical pair is selected.

## 2. The first nonlinear change of frequency

Translate the fixed point to zero and write $F=L+B+C_3$ in homogeneous degrees, with $B$ and $C_3$ the symmetric multilinear polarizations, including the Taylor factorials. Let $E_i,E_{\bar i}$ be eigenvectors of L with reciprocal eigenvalues $\lambda_i,\lambda_{\bar i}$ and $\omega(E_i,E_{\bar i})=1$. Choose one i from each pair. Let $\pi_i$ be the dual coordinate. At a nonresonant parameter the quadratic transformation $u=z+H(z,z)+\cdots$ removing the quadratic term is unique, with
$$
H_{ij}=(\lambda_i\lambda_j-L)^{-1} B(E_i,E_j).
$$
In the cubic term the resonant part comes from $C_3(z,z,z)+2B(z,H(z,z))$. Terms from a cubic coordinate change vanish upon resonant projection. Put $k=\bar j$. The coefficient of $z_i z_j z_k$ in coordinate i, divided by $\lambda_i$, is
$$
T_{ij}=\frac{\pi_i\left(6C_3(E_i,E_j,E_k)+4[B(E_i,H_{jk})+B(E_j,H_{ik})+B(E_k,H_{ij})]\right)}
{\lambda_i(1+\delta_{ij})}.
$$
The repeated index for $j=i$ explains the denominator. In symplectic Birkhoff coordinates this is the first frequency derivative with respect to the quadratic actions up to invertible constant factors. Indeed the unique quadratic correction agrees with that in the symplectic normalization, and the normal map rotates each coordinate by its initial angle plus the linear combination of the actions at this order. Each action is proportional to $z_j z_{\bar j}$. Thus full rank of T is precisely the required twist test. Symplecticity also gives opposite coefficients in the reciprocal output and symmetry of T in the stated formal paired coordinates, since the resonant Hamiltonian is a quadratic form in these products.

## 3. Exact generic rank checks

[The checker](check_twist.py) computes from F directly, including both opposite-site parities and their nonlinear interactions. It uses an algebraic test outside the modeled domain, $x=2$, $y=230$, reduced modulo the prime 1000003 with a square root of $-1$ adjoined. These integers test polynomial identities only. The code verifies 22 independent eigenvectors of L with the prescribed symplectic pairings, no extra resonances through order four, the quadratic inverse equations, and the symmetry and reciprocal signs of T. The determinant of T reduces to **565757**, nonzero.

It also computes the 11 by 11 matrix of coefficients of orders 0 through 10 in $\lambda_i'(y+s)/\lambda_i(y+s)$ for the 11 chosen branches. At fixed x, L is affine in y. Write the matrix as $L+sL_1$ and normalize each eigenvector series by its fixed dual coordinate equal to one. If $v_0=E_i$ then $\lambda_{i,h}=\pi_i L_1v_{h-1}$ for $h\ge1$. Subtract $\sum_{k=1}^{h-1}\lambda_{i,k}v_{h-k}$ from $L_1v_{h-1}$, divide each other eigencomponent by $\lambda_i-\lambda_j$, and set component i to zero to obtain $v_h$. Series division gives the logarithmic derivatives. Their determinant reduces to **772798**, also nonzero.

Why this certifies the real family follows from algebra. The twist determinant is invariant under rescaling normalized reciprocal eigenvectors and simultaneous pair permutation. Swapping a pair and restoring its symplectic normalization changes the signs of the corresponding row and column. The squared derivative determinant is also independent of the labeling and reciprocal choices. Hence these are rational functions of x and y by invariance under permutations induced by the splitting-field automorphisms. The modular computation is at a regular simple spectrum. For a direct lifting justification, work over the polynomial ring in x and y with Gaussian integer coefficients, localized at $(1000003,x-2,y-230)$ and completed there. Each simple residue root of the reduced characteristic polynomial lifts by Newton corrections, since its derivative is a unit. The 23 nonzero pivots in the full 24-coordinate eigenvector solve, the paired areas and the tested inverse denominators remain units. Consequently a generic zero identity would also vanish in the residue computation. Both nonzero residues exclude this. Their exceptional loci have zero planar measure.

In an elliptic chart the second calculation gives full rank of the first through eleventh y derivatives of the eigenangles, up to nonzero factorial and imaginary factors. Every nonzero integer linear combination of angles therefore varies locally wherever this rank holds. The countably many exact resonance equations have zero measure by real analyticity. One can also impose a Diophantine condition almost everywhere. On compact regular subcharts, for each unit direction some y derivative of order $j\le11$ of the projected angle is bounded away from zero on each of finitely many local boxes in point and direction. A sublevel strip of width a in the projected value has y length $O(a^{1/j})$ in such a box. This follows by choosing $j+1$ points separated by a fixed fraction of that length and comparing their divided difference with the derivative bound. For integer vectors of maximum norm m, failure of a bound $m^{-\tau}$ on angular distance to multiples of $2\pi$ gives projected width $O(m^{-1-\tau})$. There are $O(m^{10})$ vectors and $O(m)$ multiples per vector on the chart. Summation converges for $\tau>131$. The measure of the bad tail tends to zero. Finite exceptions can be absorbed into a point-dependent constant away from exact resonances.

## 4. KAM implication and the signed circulation

Apply the classical local KAM theorem for symplectic maps in the nondegenerate twist case. The input is an analytic symplectic map, a simple nonresonant elliptic fixed point and an invertible first derivative of its frequency map with respect to actions. We have even restricted to Diophantine fixed point angles. The conclusion used here is the existence of compact invariant Lagrangian tori arbitrarily close to the fixed point on which the map is conjugate to a translation with Diophantine frequencies. The tori collectively occupy positive measure in sufficiently small neighborhoods, though each has zero ambient volume. See [J. D. Meiss, *Symplectic maps*, p. 5](https://amath.colorado.edu/pub/dynamics/papers/SympMaps.pdf#page=5), [Dullin and Meiss, *Twist Singularities for Symplectic Maps*, p. 2, equation (1) and following paragraphs](https://amath.colorado.edu/pub/dynamics/papers/4Dtwist.pdf#page=2) for the d-dimensional twist criterion and [Krikorian, *On the divergence of Birkhoff normal forms*, §1.2, p. 9 and footnote 15](https://arxiv.org/pdf/1906.01096#page=9) for the analytic map statement and meaning of a KAM torus. The checker verifies the algebraic hypotheses generically. The KAM theorem is an external mathematical input. No convergence of the full formal normal form is assumed.

Take such tori inside any sufficiently small neighborhood. The signed permutations undoing the moving frame preserve distances. Hence the physical comparison trajectories stay close to the appropriate phase at every integer time. All bridge amplitudes stay positive. The neighboring chronological vectors $(X_j^-,X_j)$ on the orbit have oriented determinant $-3$ per adjacent pair, so straight interpolation preserves winding nearby. With $v_j=(X_j^+-X_j^-)/2$ the mean over bonds of $R_j^2 (DX)_j(v_j+v_{j+1})/6$ equals $-1/2$ on the reference. By continuity it remains strictly negative on sufficiently close tori at every cut. This is a signed wave-current test. It does not assign a native unit-string identity or graviton polarization.

## 5. Why a single bridge supplies enough data

Fix any edge e and any phase modulo six. At that phase $M^6=1$, so the observables refer to the same physical address on every return. The sixth iterate on a Diophantine torus is still an irrational translation with dense orbits, since any integer resonance for six times the frequency would already be an integer resonance for the original translation.

**Geometric observation.** Any smooth function of positions alone that is constant on a compact Lagrangian torus must have zero position gradient everywhere on it. Its Hamiltonian vector is symplectically orthogonal to the tangent space and therefore tangent to the torus. In canonical variables the vector is vertical, with positions fixed and momentum velocity equal to the negative position gradient. A nonzero such velocity would produce an unbounded straight line in a compact torus. This applies in the mean-free space, where every edge difference is a nonzero linear functional of position.

Let $g=(DX)_e$ and $R=R_e$. If $a+b_1R^2+b_2g^2=0$ throughout a torus, its R derivative gives $2b_1R=0$. Positivity forces $b_1=0$. If $b_2\ne0$, the remaining gradient forces $g=0$ everywhere. Applying the observation to the linear function g itself is a contradiction. Thus $a=b_1=b_2=0$. In particular neither squared strength nor squared gap can stay constant on the torus. The same reasoning applies after any fixed frame permutation.

By density and continuity the rows
$$
(1,-R^2,-g^2)
$$
span dimension three along every such orbit sampled at that phase, including any infinite forward tail. Three finite visits with independent rows therefore exist. Around each visit record the signed adjacent cuts and evaluate $J=(R^-+R^+)/R$. The equations
$$
(1,-R^2,-g^2)(A,y,C)^T=J
$$
determine all three constants by exact inversion. Equivalently, if the two reference rows are already independently known, some visit must have $x^2-R^2+(1-x^2)g^2/9\ne0$. Both conclusions extend the earlier contrast criterion from a proposed observation to an existence result on this family. A later held-out next strength is predicted by $[(A-yR^2-Cg^2)R-R^-]^2$ in units of $u^2$. No altered input is required. In unscaled fields and signed bridge amplitudes the same row calculation recovers $(2+\nu r_*^2/I,\nu/I,c_A^2/I)$ directly.

There is a finite bound on the number of visits needed on each fixed torus, without any known universal value. For each starting point of the torus choose three future visits giving a nonzero determinant. The same visits work on a neighborhood where the determinant magnitude exceeds half its value at that point. A finite subcover gives a common maximum visit and positive minimum among those lower bounds. Repeating this from any future point gives recurring informative windows. Likewise, the difference between the squared strengths one return apart cannot vanish identically since a continuous observable invariant under the sixth iterate would be constant by density. No uniform waiting-time or conditioning estimate across tori follows. Their contrasts can shrink to zero at the reference wave. Exact inversion of D2 cannot establish that native activation obeys it.

These eleven-dimensional tori have codimension eleven. Their existence leaves room for other trajectories to depart. Neither all-perturbation stability nor a selection rule for the actual History follows.
