# A nonlinear instability boundary for the circulating solution

**Result.** On the homogeneous D2 system, the saved sign-reversing orbit is nonlinearly Lyapunov unstable whenever $x^3y\le1$ within the admissible branch below. This includes equality. The instability already occurs among mean-free perturbations that repeat at opposite sites. The strict inequality gives an expanding linear multiplier. Equality needs a nonlinear argument because an unbounded linearization alone does not settle nonlinear instability. For $x^3y>1$ this result gives no claim of stability.

Here instability means that some perturbations, however small, eventually leave a fixed small neighborhood. They can do so while all bridges are still positive and the ordering of the two strength levels is distinguishable. The result does **not** imply growth to infinity from those nearby states. It applies to the local-edge comparison of the ER–Time Shell checkpoint §7.1, D1–D2. Canonical GR QMO lines 63307–63319 give that branch exploratory status. Additional constraints on permissible perturbations would require their own check.

## 1. Reduction with no fitted parameters

Write $P(a,b,c)=(c,a,b)$, $D=I_3-P^T$, $M=\operatorname{diag}(-P,P)$. The six-cycle subspace with equal opposite sites and equal opposite edges is invariant. Use one copy of the three sites and three edges. Use units $H/(u\sqrt I)$ and $r/u$ with high bridge amplitude u and physical model inertia I. Relative to the common scale, the potential per copy is
$$
 V(X,R)=\sum_{j=0}^2\left[\tfrac16 R_j^2(DX)_j^2+\tfrac y4(R_j^2-\beta)^2\right].
$$
The conditions obtained by substituting the saved solution are
$$
 c_A^2u^2=\tfrac13,\qquad y=\nu u^2/I>0,\qquad 0<x<1,
$$
$$
 \beta=r_*^2/u^2=x^2+2(1-x)/(xy),\qquad
 b=9c_A^2h^2/I=(1-x)[1+2/x-y(1+x)]>0 .
$$
The weak amplitude is $xu$. Put $m=\sqrt b$ and $q_*=(m(2,-1,-1)/\sqrt3,(1,x,1))$. At update n the physical pattern in these units is $M^n q_*$. In moving coordinates the two-slice map is exactly
$$
 {\cal T}(v,w)=\big(M^T[2v-\nabla V(v)-M^T w],v\big).
$$
The orbit becomes the fixed point $(q_*,q_*)$. The site mean and its velocity are set to zero, an invariant restriction. The coordinate change preserves distances in the stated units. The six distinct phase points have positive separation, so instability of the moving fixed point gives instability of the periodic orbit too. Take the exit neighborhood sufficiently small for the first point beyond it to be well separated from all other phases by continuity of one update.

## 2. The expanding side

With $G=V''(q_*)$ put $Q(z)=zM+G-2I_6+z^{-1}M^T$. This is the characteristic matrix for variations proportional to $z^n$ in the moving frame. On the unreduced triples,
$$
 \det(M)\det Q(z)=(t+2)f(t),\quad t=z+z^{-1}.
$$
The first factor belongs to the uniform field. The remaining monic polynomial has degree five. The [standalone symbolic check](checks/check_instability.py) verifies the endpoint identity
$$
 f(2)=\frac{16}{3x^3}(x-1)^3(x+2)^2(x^3y-1)[x(x+1)y-x-2].
$$
The last bracket is negative by $b>0$. For $x^3y<1$, $f(2)<0$ and a real root $t>2$ yields $z>1$.

For clarity, the passage to nonlinear instability is elementary. Split the linearization into all generalized eigenspaces of modulus greater than one and their complement. In adapted norms the expanding block expands by at least $\lambda>1$ while the complement grows by at most $\kappa<\lambda$. Such norms follow by scaling the chains in a real Jordan basis. For sufficiently small states the quadratic remainder is smaller than any fixed fraction of both gaps $\lambda-1$ and $\lambda-\kappa$ times the state norm. Thus the cone where the expanding component dominates the other is preserved up to exit, with minimum expansion strictly greater than one. Arbitrarily small nonzero starts in that cone exit a fixed small ball. This argument applies to any expanding multiplier below, real or complex.

## 3. The threshold spectrum

At $x^3 y=1$, admissibility gives $x^3+2x^2-x-1>0$, hence $x>4/5$. Write $f(t)=(t-2)g(t)$. Substitution into the determinant gives
$$
\begin{aligned}
3x^3g(t)={}&3x^3t^4+(x^5+2x^3)t^3\\
 &+(-4x^4-13x^3+12x^2-4)t^2\\
 &+(4x^6+x^5-22x^4-16x^3+52x^2-28)t\\
 &+10x^6+10x^5-40x^4-16x^3+64x^2-28.
\end{aligned}
$$
The following exact sign checks cover the entire threshold. The split at $9/10$ is a proof device, not a choice of modulation.

- For $4/5\le x\le9/10$ the quartic discriminant is negative. Some t is nonreal, giving a reciprocal pair with one multiplier outside the unit circle.
- For $9/10\le x\le1$ both $g(-2)$ and $g(2)$ are positive. The discriminant of $3x^3g$ with respect to t, after removing powers of x, is a squarefree polynomial of degree 30. Thus at positive x no quartic root has multiplicity above two. Indeed a triple root or two double roots would make the Sylvester matrix for the polynomial and its derivative have nullity at least two. All its cofactors would vanish and the discriminant would have a multiple zero.

For each sign check the program substitutes $x=(l+rv)/(1+v)$ for interval $[l,r]$ and multiplies by $(1+v)^{\deg}$ after clearing positive denominators. Every coefficient of the required signed polynomial is strictly positive. It checks squarefreeness by the polynomial greatest common divisor with the derivative.

It remains to treat the threshold where the even linearization has no expanding multiplier and $x>9/10$. All complementary eigenvalues are then on the unit circle by reciprocity. None equals $1$ or $-1$, and their Jordan blocks have size at most two. The eigenvalue 1 has algebraic multiplicity two since $t-2=(z-1)^2/z$ and $g(2)>0$. We now show the nonlinearity pushes one side of this Jordan pair outward.

## 4. The signed quadratic coefficient

Differentiate the fixed-point family in x at **fixed y**, denoting $w=\partial_x q_*$. This is a device for computing the null vector. The perturbed trajectories below have fixed parameters. At the threshold $\partial_x\beta=0$, $\partial_x b=-1$ and
$$
 w=\left(-\frac{(2,-1,-1)}{2\sqrt3\,m},(0,1,0)\right),\qquad Q(1)w=0 .
$$
The determinant derivative $f_x(2)$ at fixed y, evaluated on the threshold, is
$$
 -16(x-1)^3(x+2)^2(x^3+2x^2-x-1)/x^6>0 .
$$
This nonzero first derivative forces nullity one. In the two-slice variables $e=(w,w)$ is the right eigenvector. A left eigenfunctional is $\ell=(w^TM,-w^TM^T)$. Let $A=D{\cal T}$ at the fixed point. Solve
$$
 Q(1)p=-(M-M^T)w.
$$
This is consistent because the right side is orthogonal to w and $Q(1)$ is symmetric. Then $d=(p,p-w)$ satisfies $(A-I)d=e$.

To compute $\ell d$ write $z=1+\delta$. The coefficient of $\delta^2$ in $Q(z)(w+\delta p)$ is $(M-M^T)p+M^Tw$. Its pairing with w is $\ell d$. In the determinant expansion replace the first basis column w by $w+\delta p$ while keeping complementary columns orthogonal to w. Its terms of degrees zero and one vanish, and the complementary minor is invertible. The determinant's quadratic coefficient divided by its x derivative therefore equals $\ell d/(w^T Q_x(1)w)$. The same ratio from $(t+2)f(t)$ is $g(2)/f_x(2)$. Since $\beta_x=0$ at the threshold, $w^T Q_x(1)w=V'''(q_*)[w,w,w]=6yx$. Only the weak-edge self-potential contributes, as the field variation has zero gap there and the high-edge components of the edge variation vanish. Consequently
$$
 \ell d=6yx\,g(2)/f_x(2)>0,\qquad
 \tfrac12\ell D^2{\cal T}[e,e]=-3yx.
$$

Use $-e,-d$ as the basis of this Jordan block, with coordinates $(a,c)$. The second coordinate is $-\ell/(\ell d)$ acting on a displacement. Its coefficient of $a^2$ in the next update is therefore
$$
 \mu=\frac{f_x(2)}{2g(2)}>0 .
$$
The sign selects the side with **smaller** weak bridge and **larger** field amplitude. The coefficient was computed from the D2 force.

## 5. An outward region for the nonlinear map

Here are details to handle the other oscillatory modes even at their possible double roots. Let W collect the complementary coordinates. The map is analytic. By a polynomial change of W tangent to the identity we can arrange, to any finite order N,
$$
\begin{aligned}
 a'&=a+c+O((|a|+|c|+\|W\|)^2),\\
 c'&=c+\mu a^2+O(|a c|+c^2+(|a|+|c|)\|W\|+\|W\|^2+(|a|+|c|)^3),\\
 W'&=B W+O((|a|+|c|+\|W\|)\|W\|)+O((|a|+|c|)^N).
\end{aligned}
$$
Indeed at each degree $j=2,\ldots,N-1$ subtract a homogeneous polynomial $P_j(a,c)$ in the complementary coordinate. The equation for removing pure terms uses $P_j(a+c,c)-BP_j(a,c)$. Precomposition with the Jordan shear is triangular with diagonal one, whereas B has no eigenvalue one. This system is invertible at each degree. No convergence of an infinite series is needed. The leading mixed term linear in W and linear in $(a,c)$ is fixed at degree two, so its coefficient is independent of how high we continue.

In real Jordan axes write $W=(W_1,W_2)$ with linear part $(R_1 W_1+C W_2,R_2 W_2)$, where $R_i$ are orthogonal. Omit $W_2$ if all complementary roots are simple. Take any $0<l<\sqrt{2\mu/3}<r$ and consider the region
$$
 0<a\ll1,\quad l\le k=c/a^{3/2}\le r,\quad
 \|W_1\|\le a^p,\quad \|W_2\|\le a^{p+1/2}.
$$
The integer p is chosen large enough for the estimates below, then $N>p+1$. These are auxiliary proof bounds only. Uniformly on the region,
$$
 a'=a+k a^{3/2}+O(a^2),\qquad
 k'=k+(\mu-3k^2/2)\sqrt a+O(a).
$$
The leading correction points inward near both endpoints of the k interval and has uniformly small size away from them. Thus the interval persists for small a. The respective upper bounds for the complementary norms after one step are
$$
 a^p+\|C\|a^{p+1/2}+o(a^{p+1/2}),\qquad
 a^{p+1/2}+K a^{p+1}+o(a^{p+1})
$$
where K bounds the fixed degree-two mixed term. The corresponding allowed bounds at $a'$ increase by at least $pl\,a^{p+1/2}$ and $(p+1/2)l\,a^{p+1}$ to leading order. Choose $p\ge2$ so these leading coefficients strictly dominate $\|C\|$ and K. This proves preservation until exit.

Now $a'-a$ lies between positive multiples of $a^{3/2}$. Equivalently $a^{-1/2}-(a')^{-1/2}$ lies between two positive constants. For starts with $a=\varepsilon$, $k$ inside the interval and W zero in the transformed axes, exit from a fixed sufficiently small neighborhood takes order $\varepsilon^{-1/2}$ updates. In physical coordinates the leading perturbation is $-a e+O(a^{3/2})$. Thus the weak edge in units of u is $x-a+O(a^{3/2})$ and the field scale relative to h is $1+a/(2b)+O(a^{3/2})$. On these trajectories each site's previously proposed invariant is
$$
 \frac{H^2-H\pi+\pi^2}{h^2}
 =3\left(1+\frac a b\right)+O(a^{3/2}).
$$
This is a local nonlinear departure mechanism with no freely chosen physical coefficient. It only describes the stated cone while the motion remains close to the orbit.

**Consequence.** A necessary condition for nonlinear Lyapunov stability under the unrestricted homogeneous D2 perturbations is the strict inequality $x^3y>1$. Together with $b>0$ this restricts the search to $1/x^3<y<(x+2)/(x(x+1))$. Other instabilities may remain inside that window. The signed recursion alone cannot certify indefinite bounds there.


## 6. The same coefficients can produce indistinguishable normalized records

At fixed source parameters $(c_A,I,\nu,r_*^2)$ the orbit relation fixes $u^2=1/(3c_A^2)$ and hence both y and $\beta$. The candidate x must solve
$$
 g_{\rm orb}(X)=yX^3-(y\beta+2)X+2=0.
$$
On the positive half-axis the map $X\mapsto X^2+2(1-X)/(Xy)$ decreases to its unique minimum at $X_f=y^{-1/3}$, then increases. Its derivative is $2(X^3 y-1)/(yX^2)$. For $y\le1$ the whole interval $0<X<1$ is therefore unstable. For $y>1$ any stability candidate x must be the larger positive root. The precise other root follows by factoring at x:
$$
 g_{\rm orb}(X)=y(X-x)\left(X^2+xX-\frac{2}{yx}\right),\qquad
 x_-=\frac{\sqrt{x^2+8/(yx)}-x}{2}.
$$
For any admissible $x>X_f$, this gives $0<x_-<X_f<x<1$. The other orbit has the same original coefficients and stronger field. Indeed on every root
$$
 b(X)=1+y(\beta-1)-X,\qquad b(x_-)-b(x)=x-x_->0 .
$$
Thus it too is admissible and is **provably nonlinearly unstable**. In the extreme case of a double positive root both coalesce at the unstable threshold. The larger root above threshold is still only a candidate.

Both distinct roots give exactly the same normalized site pattern $H/h$, the same signs and strong/weak order, the same normalized quadratic value 3, and the same fractions of modal storage and current. The scalar modal energies divided by $h^2$ agree because the differing weak-link weight multiplies a zero gap on that solution. The absolute wave amplitude and actual weak-link strength differ. If an absolute h is independently known in the same units and the source coefficients are known, $x=1+y(\beta-1)-9c_A^2h^2/I$ selects the root directly. The six normalized observations alone cannot make this selection.

