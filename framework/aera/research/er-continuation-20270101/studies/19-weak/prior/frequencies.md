# The eleven frequencies of the full six-site comparison

## 1. Derive the reduced spectrum

Use the sign-reversing branch of ER–Time Shell §7.1, D1–D2. Here h is positive, u is the amplitude of a strong bridge, $xu$ is the amplitude of a weak bridge and $0<x<1$. The six sites repeat a triple. With P advancing the entries by one and D taking forward differences, the reference orbit is
$$
 H_n=(-P)^n h(2,-1,-1,2,-1,-1)^T,\qquad
 r_n=P^n u(1,x,1,1,x,1)^T .
$$
The D2 equations force
$$
 c_A^2u^2=1/3,\quad y=\nu u^2/I>0,\quad \beta=r_*^2/u^2=x^2+2(1-x)/(xy),
 \quad b=9c_A^2h^2/I=(1-x)[1+2/x-y(1+x)]>0 .
$$
These are restrictions on the existing constants. No values are selected for a physical realization.

The three-site shift commutes with the tangent update. In the even and odd blocks let $P(a,b',c)=(\sigma c,a,b')$ for $\sigma=+1,-1$ respectively and $D=I_3-P^T$. In coordinates for field and bridge errors with the latter multiplied by $\sqrt I$, the D1 Hessian at time zero and the moving frame are
$$
 M=\operatorname{diag}(-P,P),\quad
 G=\begin{pmatrix} L&J\\J^T&E\end{pmatrix},\qquad
 L=D^T\operatorname{diag}(1,x^2,1)D/3,
$$
$$
 J=2\sqrt{b/3}\,D^T\operatorname{diag}(1,0,-1),\quad
 E=\operatorname{diag}(A,C,A),\quad
 A=1-x+2y,\quad C=2yx^2-2(1-x)/x .
$$
These matrices follow by differentiation with the signed gaps of the even background in **both** parity blocks. A perturbation $M^n z^n v$ gives the matrix pencil $zM+G-2I_6+z^{-1}M^T$. Its determinant times $\det M$ is a monic degree-six polynomial in $t=z+1/z$, by transposition and reciprocity. Divide out $t+2$ in the even block to remove the free uniform field. Call the degree-five and degree-six reduced polynomials $f_+, f_-$ and put $g=f_+ f_-$. This accounts for all 11 pairs in the reduced dynamics. Simple roots strictly in $(-2,2)$ give distinct unit multipliers and define our open simple elliptic region.

To see this region exists, put $d=y-1$ temporarily and let x tend to one from below. At the endpoint the checker verifies
$$
 f_+=(t-2)(t+1)(t+2d)(t^2-2dt+4d^2-3),
$$
$$
 f_-=(3t-2)(t-2d)(9t^2+15t-2)(t^2+2dt+4d^2-3)/27.
$$
For $1<y<3/2$ and away from isolated collisions these roots are simple and interior except $t=2$. This follows directly from the factors, including the roots $\pm d\pm\sqrt{3-3d^2}$ and $(-5\pm\sqrt{33})/6$. At 2 the derivative of the even monic polynomial is positive. The sign of $f_+(2)$ given in [instability.md](instability.md) is positive for x sufficiently close to one from below for each such y. Hence the last root moves inside and $b>0$. The limit itself has zero wave amplitude and is not used as a physical orbit.

## 2. A coefficient certificate for the frequency map

Let $t_j$ be the 11 roots, $\theta_j=\arccos(t_j/2)$, with smooth ordering on an elliptic chart. We need a frequency property of this **two-parameter family**. Almost-everywhere statements for 11 independent free frequencies would not suffice. We show the eleven vectors $\partial_y^k\theta$, $1\le k\le11$, span the entire eleven-dimensional frequency space except on a proper algebraic locus. Choosing the other member of a conjugate pair just changes a coordinate sign.

Work symbolically in the algebra of polynomials in T modulo $g(T,x,y)$. All operations below use rational functions of x and y. For a formal increment s, solve
$$
 g(a(s),x,y+s)=0,\qquad a(0)=T
$$
through order 11. At each order the unknown coefficient is multiplied by $g_t(T,x,y)$, invertible off the repeated-root locus. Next compute the first 11 coefficients starting at degree zero of
$$
 a'(s)\sqrt{\frac{4-T^2}{4-a(s)^2}},
$$
with square-root constant term one. Each coefficient has a unique representative in $1,T,\ldots,T^{10}$. Put them in the rows of an 11 by 11 matrix. Evaluation at the roots multiplies that matrix by an invertible Vandermonde matrix. After evaluation, row k and column j give
$$
 -\frac{\sqrt{4-t_j^2}}{(k-1)!}\,\partial_y^k\theta_j,\qquad 1\le k\le11 .
$$
Thus full rank of the rational coefficient matrix suffices.

The [exact program](checks/check_frequencies.py) evaluates the rational identity at the algebraic test point $x=2,y=0$ and reduces modulo 101. Both required inverses are checked by multiplication. The coefficient determinant is **76 modulo 101**. This proves the rational determinant is not identically zero. The test point lies outside the modeled range and is never used as a coupling, a trajectory or a value for the stability estimate. Nonvanishing of a rational function at one regular test point proves generic nonvanishing in any open real domain. The checker does not approximate angles numerically.

## 3. Two routes to the small-divisor bound

For frequencies $\lambda_j=e^{i\theta_j}$ define $d_N$ as in [normal_form.md](normal_form.md). The needed property is the existence at a fixed parameter pair of a finite $G_\tau\ge1$ such that $d_N\le G_\tau N^\tau$ for every N. This G bounds frequency separation, not the ER force. A different choice of conjugate sign permutes the integer tests.

**Self-contained estimate.** Cover the full-rank chart by countably many compact subcharts. On each subchart, for every real unit direction v, at least one y derivative of $v\cdot\theta$ of order 1 through 11 has magnitude bounded below locally. By continuity and compactness in space and direction, finitely many product boxes suffice with a common positive lower bound. If $|f^{(j)}|\ge c>0$ on an interval, the set $|f|<a$ has length at most $C_j(a/c)^{1/j}$. Indeed if its measure is L, select $j+1$ points in that set separated by at least $L/(2j+2)$ by successively removing intervals of that radius. The divided difference is bounded above by a constant times $a/L^j$ and below by $c/j!$ by the mean-value formula. This proves the estimate.

For an integer vector k of maximum norm m, the event $|1-e^{i k\cdot\theta}|<m^{-\tau}$ implies $|k\cdot\theta-2\pi l|\le(\pi/2)m^{-\tau}$ for some integer l. Divide by the length of k. The sublevel estimate and integration in x bound the area per winding l by a constant times $m^{-(1+\tau)/11}$. There are $O(m)$ windings on a chart and $O(m^{10})$ vectors in each shell. The sum is finite for $\tau>131$. The measure of the union of all events in the tail tends to zero. Thus almost every pair violates the inequality only finitely many times. Exact resonance would persist on all multiples, so is absent there. Absorb finitely many exceptions into $G_\tau$. This proves the lifetime exponent $0<\alpha<1/132$ using the supplied proof alone.

**Stronger estimate with a standard theorem.** Apply the extremality theorem of Kleinbock and Margulis in the map formulation of [D. Kleinbock, Diophantine Properties of Measures and Homogeneous Dynamics, §1, Theorem 1.1](https://people.brandeis.edu/~kleinboc/Pub/diophmeas.pdf). The map $\theta/(2\pi)$ from a two-dimensional elliptic chart to $\mathbb R^{11}$ is smooth and nondegenerate almost everywhere by §2. The theorem gives dual exponent 11 at almost every parameter pair. Consequently for every $\tau>11$ there are only finitely many approximations $|k\cdot\theta/(2\pi)-l|<\|k\|_\infty^{-\tau}$ at such a point. The distance to the nearest integer and $|1-e^{i k\cdot\theta}|$ are comparable, so the same argument gives $d_N\le G_\tau N^\tau$. The resulting lifetime exponent can be **any fixed $0<\alpha<1/12$**. One may intersect the full-measure sets for a countable decreasing sequence of such exponents. No external physical dynamics or parameters enter.

These statements are with respect to planar Lebesgue measure on the simple elliptic region. They are not a probability distribution for the code, an estimate for an unknown point, or a guarantee on a prescribed lower-dimensional family. In particular, the saved normalized record does not bound its own $G_\tau$. For a specific pair and order, the finite-order condition can be tested directly without an almost-everywhere argument.
