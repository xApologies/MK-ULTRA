# How long can a disturbed six-site circulation last?

**Theorem for the exploratory D2 equations.** Consider the sign-reversing solution below on the mean-free six-cycle. Take an open region of its $(x,y)$ plane where all eleven moving-frame multiplier pairs are distinct, nonreal and on the unit circle. For Lebesgue-almost every point of this region, for each fixed $\tau>131$, all sufficiently small perturbations of size $\varepsilon$ stay small, keep the spatial mean current negative and preserve the consecutive-sample winding for at least
$$
 \exp\big(c\,\varepsilon^{-1/(\tau+1)}\big)
$$
updates. Here $c>0$ depends on the parameter point, exponent and norm. The two halves of the ring may be perturbed independently. This improves the earlier lower bound proportional to $1/\varepsilon$. It gives no all-time conclusion for a fixed disturbance. Constant factors below are proof bounds. They leave D2 unchanged. Almost everywhere refers to area in a mathematical parameter plane. It assigns no probability to a physical History.

## 1. The nonlinear map

Use the ER–Time Shell Integration checkpoint §7.1, D1–D2, classified as exploratory in GR QMO 63307–63319. Let $P$ advance sites by one, $D=I_6-P^T$ and $g=DH$. With componentwise products, homogeneous inertia $I>0$, restoring coefficient $\nu>0$ and wave coefficient $c_A>0$, the steps are
$$
 \Delta^2 H=-c_A^2D^T(r^2g),\qquad I\Delta^2r=-c_A^2r g^2-\nu r(r^2-r_*^2).
$$
Use the earlier solution $H_n=(-P)^n h(2,-1,-1,2,-1,-1)^T$, $r_n=P^n u(1,x,1,1,x,1)^T$, with $0<x<1$, $h,u>0$. Its equations force
$$
 U=c_A^2u^2=1/3,\qquad y=\nu u^2/I,\quad r_*^2/u^2=x^2+2(1-x)/(xy),\quad
 b=9c_A^2h^2/I=(1-x)[1+2/x-y(1+x)]>0 .
$$
Fix the field mean to zero on both initial slices. A common constant displacement can be removed. A perturbation of uniform velocity would drift without bound, so no stability theorem for the unreduced displacement could hold in that direction.

Put $q=(H,\sqrt I r)$ and $M=\operatorname{diag}(-P,P)$. Rotate **both** slices by $M^{-n}$ in $(q_n,q_{n-1})$. Denote the transformed slices by $(v,w)$. D1 has the $M$ symmetry, so the map is autonomous,
$$
 (v,w)\longmapsto(M^T[2v-\nabla V(v)-w],M^T v),
$$
with D1 potential $V$ in mass-scaled variables. The orbit becomes a fixed point. The map preserves $\sum_j dv_j\wedge dw_j$ since $2I_{12}-V''$ is symmetric and $M$ is orthogonal. The form restricted to the two mean-free slices is nondegenerate. There are $d=11$ canonical pairs. Translation to the fixed point leaves a symplectic polynomial map of degree at most three.

## 2. Why exact phase relations cannot persist on an open set

Let $P_\eta$ on a triple take $(a,b,c)$ to $(\eta c,a,b)$ for half-turn parity $\eta=\pm1$. Write $D_\eta=I_3-P_\eta^T$, $M_\eta=\operatorname{diag}(-P_\eta,P_\eta)$. The Hessian block is
$$
 G_\eta=\begin{pmatrix}
 U D_\eta^T\operatorname{diag}(1,x^2,1)D_\eta & J_\eta\\
 J_\eta^T & \operatorname{diag}(1-x+2y,2yx^2-2(1-x)/x,1-x+2y)
 \end{pmatrix},\qquad J_\eta=2\sqrt{Ub} D_\eta^T\operatorname{diag}(1,0,-1).
$$
Let $t=z+z^{-1}$. The linear recurrence yields
$$
 f_\eta(t)=\frac{\det M_\eta\,\det(zM_\eta+G_\eta-2I_6+z^{-1}M_\eta^T)}
 {(t+2)^{[\eta=+1]}} .
$$
The denominator removes the uniform field pair. Transposition makes the numerator reciprocal. The reduced polynomials are rational in $x,y$ and monic in $t$, with degrees five and six. The earlier linear test gives elliptic motion within each parity for each fixed $1<y<3/2$ except $4/3,(7+\sqrt{33})/12$ and $x$ sufficiently close to one from below. The next test also excludes persistent collisions across parities.

Clear denominators of $f_+ f_-$ to obtain a degree-eleven polynomial $F(x,y,t)$ in $t$. Where its roots $t_j$ are simple and in $(-2,2)$ define $\theta_j=\arccos(t_j/2)$ locally. Reordering or reversing individual signs is harmless.

**Rank certificate.** The matrix $\partial_x^a\theta_j$ for $1\le a,j\le11$ is nonsingular outside a proper algebraic subset. Work over rational functions in $x,y$ in the polynomial quotient by $F$, with $t$ the class of the indeterminate. Lift $T(0)=t$ to the unique formal series solving
$$
 F(x+s,y,T(s))=0 .
$$
Each coefficient follows by dividing the negative residual by $F_t(x,y,t)$, invertible off the discriminant. Form
$$
 G(s)=\left(\frac{4-T(s)^2}{4-t^2}\right)^{-1/2},\qquad G(0)=1 .
$$
Express $[s^k]G(s)T'(s)$ for $k=0,\ldots,10$ in the basis $1,t,\ldots,t^{10}$. Evaluating row $k$ of the resulting rational matrix at $t_j$ gives $-\sqrt{4-t_j^2}\,\partial_x^{k+1}\theta_j/k!$. The evaluation matrix is Vandermonde and invertible for simple roots.

[check_jets.py](check_jets.py) constructs both determinants from the Hessian, then proves the rational matrix determinant is nonzero by reduction modulo 13. At $x\equiv y\equiv2$ the monic polynomial has ascending coefficients
$$
 (3,0,9,9,6,10,4,10,9,3,2,1).
$$
It is square-free and avoids both endpoints. The row determinant is $7\pmod{13}$. All divisions in the lift are defined there. A rational identity of zero would give zero at every such regular reduction. This proves a nonidentity over the reals. The residues certify a polynomial property only, without assigning physical parameter values.

## 3. Quantitative phase separation

At a full-rank point, for every real unit vector $a$, some $|a\cdot\partial_x^j\theta|$ with $1\le j\le11$ has a common positive lower bound. Shrink the rectangle around that point so the index chosen for each $a$ at the center retains half this bound throughout. Countably many such bounded rectangles cover the regular region.

For $k\in\mathbb Z^{11}\setminus\{0\}$ put $L=|k|_1$. For each integer $m$ the set
$$
 |k\cdot\theta-2\pi m|<L^{-\tau}
$$
has area $O(L^{-(\tau+1)/11})$ within a rectangle. Divide by $L$ and fix $y$. Some derivative of order $j\le11$ is bounded away from zero uniformly in $k$ by norm equivalence. If a scalar function with such a derivative has absolute value below $a_0$ on a set of length $l>0$, select $j+1$ points there separated by at least $l/(3j)$ by successively excluding that radius. The divided difference formula and repeated mean value theorem bound the derivative at an intermediate point by a constant times $a_0/l^j$. Thus $l=O(a_0^{1/j})$. Integrate over $y$.

There are $O(L^{10})$ integer vectors at level $L$, with $O(L)$ relevant $m$ per vector. The sum of these areas converges for $\tau>131$. The bad events above a growing cutoff have union of area tending to zero. Exact coincidences also have area zero by shrinking tolerance. Absorbing the remaining finite exceptions into a constant gives for almost every point and some $0<\gamma\le1$
$$
 |e^{ik\cdot\theta}-1|\ge\gamma |k|_1^{-\tau}\quad(k\ne0).
$$
Use $2|\sin(s/2)|\ge2|s|/\pi$ for $|s|\le\pi$. Intersect over rational exponents above 131 and relax the exponent to cover every $\tau>131$ on a common full-measure set. This is a conservative sufficient exponent.

## 4. A formal positive invariant

Choose real linear symplectic coordinates for the simple elliptic linearization. Indeed the symplectic pairing of two eigenvectors vanishes unless their eigenvalues multiply to one. Nondegeneracy pairs each eigenvector with its conjugate. Taking scaled real and imaginary parts gives canonical planes with either sign allowed for their angles. In complex coordinates $Z=(z,\bar z)$ write the map as $F_0(Z)=RZ+F_2(Z)+F_3(Z)$, with $R$ diagonal unitary and the other terms homogeneous of degrees two and three. Here $F_0$ denotes the map, separate from the polynomial $F$ in §2.

There is a formal invariant $J=J_2+J_3+\cdots$, $J_2=\sum |z_j|^2$, with every higher term having zero coefficients on monomials $z^\alpha\bar z^\alpha$. The construction works as follows.

* At each normalization order write the map as an already normalized symplectic map (rotation followed by flows of functions of the actions) composed with a symplectic map tangent to identity whose leading correction has degree $s-1\ge2$. Preservation of the constant symplectic form makes contraction of this correction with the form closed at leading order. Integration on radial segments gives its homogeneous Hamiltonian $H_s$ of degree $s$.
* Conjugating by the time-one flow of a homogeneous Hamiltonian $\chi_s$ changes that leading Hamiltonian by $\chi_s-\chi_s\circ R$. All monomials other than $z^\alpha\bar z^\alpha$ can be removed by nonresonance. The remaining polynomial depends only on the actions and its flow can be incorporated in the normalized part. Lower orders are unchanged. This induction is purely formal.
* Pulling back the normalized actions gives formal invariants beginning with $|z_j|^2$. Sum them, then subtract polynomials in these same invariants successively to cancel the action monomials at every higher order. This preserves invariance and fixes the stated normalization.

For a scalar polynomial use the sum of absolute coefficients as norm, and for a vector take the maximum over components. Denote $a_j=\|J_j\|$ and $C=\max(1,\|F_2\|,\sqrt{\|F_3\|})$. The order-$m$ equation $J\circ F_0=J$ determines each non-action coefficient of $J_m$ by division by $e^{ik\cdot\theta}-1$ with $0<|k|_1\le m$. The action equations are consistent by the formal construction. For $m\ge3$,
$$
 a_m\le\gamma^{-1}m^\tau\sum_{j=2}^{m-1}a_j\binom{m-1}{m-j}C^{m-j}.
$$
Indeed each factor of a product of $j$ coordinates has coefficient norms bounded by $s/(1-Cs)$, giving the binomial at degree $m$. Put $B=2C/\gamma$, $p=\tau+1$. Then
$$
 a_m\le d B^{m-2}(m!/2)^p .
$$
Divide the recurrence by this proposed bound. Since $m^\tau(j!/m!)^\tau\le1$ and $\binom{m-1}{m-j}j!/m!\le1/(m-j)!$, the resulting factor is at most $\gamma^{-1}\sum_{l\ge1}(C/B)^l/l!\le1$ by the geometric series and $\gamma\le1$. The base $a_2=d$ is exact. This argument makes no assertion of convergence of the formal invariant.

## 5. Explicit confinement time

For any integer $M_0\ge2$ and radius $r_0>0$ satisfying
$$
 2 B M_0^p r_0\le \frac1{1+4d},
$$
let $J^{[M_0]}$ be the truncation. For $\|Z\|_\infty=s\le2r_0$ on the real slice, the coefficient bound gives
$$
 |J^{[M_0]}-J_2|\le d s^2\sum_{l\ge1}(B M_0^p s)^l\le s^2/4.
$$
Inside $s\le r_0$ the one-step drift is bounded by $9d r_0^2 2^{-M_0}$. Indeed the terms through degree $M_0$ vanish. Evaluating the absolute coefficient majorant of $F_0$ at $2r_0$ gives at most $3r_0$. The terms of degree above $M_0$ in $J^{[M_0]}\circ F_0$ are bounded at $r_0$ by $2^{-M_0-1}$ times its entire majorant at $2r_0$, which is at most $18d r_0^2$ since $3 B M_0^p r_0<1/2$. Also $F_0$ maps the ball of radius $r_0$ into that of radius $2r_0$.

With initial size at most $r_0/\sqrt{4d+1}$ the initial truncated invariant is at most $r_0^2/4$. At a first crossing of radius $r_0$ it must exceed $3r_0^2/4$. Summing the drift proves confinement through at least
$$
 N=\left\lfloor\frac{2^{M_0}}{36d}\right\rfloor
$$
steps. Set $r_0=\sqrt{4d+1}\,\varepsilon$ and take the largest integer $M_0$ satisfying the displayed radius criterion. This yields the stretched exponential as $\varepsilon\to0$. Norm conversion at a fixed regular point only changes its constants. These bounds may be very conservative numerically.

**Finite-instance option.** If no global $\gamma$ is available, test only $0<|k|_1\le M_0$. Use $\tau=0$ and the minimum of one and the tested divisors for $\gamma$ if positive. The formal normalization through the orders needed for $J_{M_0}$ uses only Hamiltonians of degree at most $M_0$. The truncation bounds still apply through that order. A resonance makes this test inconclusive.

## 6. Return to circulation

Convert $r_0$ by the fixed linear coordinate change to a bound $a$ on both $H/h$ and $r/u$ errors. The moving rotation preserves the maximum norm. Require $a<x$, $8a+2a^2<3$ and
$$
 \tfrac{U}{2}[(2a+a^2)(3+2a)^2+2a(3+2a)+6a]<1/2 .
$$
These hold for sufficiently small initial size at a fixed regular point. The adjacent two-sample determinants in units of $h^2$ equal $-3$ on the reference orbit and vary by at most $8a+2a^2$. Straight interpolation back to the orbit therefore preserves winding $-2$. In the symmetric wave current $U R_j^2 g_j(v_j+v_{j+1})/2$ use $R=r/u$, $g=D(H/h)$ and centered velocity $v$ of $H/h$. The reference gap and neighboring velocity sum have magnitudes at most 3. Each changes by at most $2a$, giving the last error bound above. The reference spatial mean is $-1/2$, as is the mean on each individual edge over a three-step interval. Those signs persist on all such windows using the available time slices. Centered currents use one extra slice, so drop the final guaranteed step if necessary. This changes no asymptotic bound.

**Scope.** The rank certificate is machine-checked. The analytic and symplectic arguments are proofs by hand and remain open to independent review. No positive exact first integral for the perturbed map has been established. An asymptotic lower bound for escape time cannot be promoted to indefinite nonlinear stability, to admission of D2, or to native Helicon winding without an independent map of the measured variables.
