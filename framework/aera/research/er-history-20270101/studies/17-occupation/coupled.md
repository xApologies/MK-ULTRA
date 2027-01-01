# If the bridges can respond, can they restore a second wave?

**Result.** For the homogeneous, sign-reversing D2 branch, even a simultaneous change of the scalar wave and all bridge amplitudes supplies no second independent tangent with the original forward traveling pattern. The only exceptional forward tangent changes the scale and the weak edges. In the entire parameter region that could have bounded mean-free linearized dynamics, the six-step solution is locally isolated among half-turn-even, mean-free six-step solutions at fixed coefficients. These are statements about the exploratory D1–D2 equations, not a no-go theorem for tensor degrees of freedom.

## 1. The branch under test

The ER–Time Shell checkpoint §7.1 includes field H and link amplitudes r. For a cyclic difference D and homogeneous inherited parameters the undriven equations are
$$
 \Delta^2 H=-c_A^2D^T\operatorname{diag}(r^2)DH,\qquad
 I\Delta^2r=-c_A^2r(DH)^2-\nu r(r^2-r_*^2)
$$
with products of edge values componentwise. The current QMO 63307–63319 explicitly separates this branch from activated original physics. The comparison uses $I,\nu,c_A>0$. On vectors even under the opposite-site exchange, work on triples repeated twice. Let $P(a,b,c)=(c,a,b)$ and $D=I_3-P^T$. Use the [recorded](input/joint_history.csv) pattern
$$
 H_n=(-P)^n h(2,-1,-1)^T,\qquad r_n=P^n u(1,x,1)^T,\quad h,u>0,\quad 0<x<1.
$$
Substitution forces
$$
 c_A^2 u^2=\tfrac13,\quad y=\nu u^2/I,\quad
 \beta=r_*^2/u^2=x^2+\frac{2(1-x)}{xy},\quad
 b=\frac{9c_A^2h^2}{I}=(1-x)[1+2/x-y(1+x)]>0 .
$$
The variables x and y are left symbolic. A test of an individual realization would need its own values.

## 2. Retain all six variations, including the edges

Use perturbation variables $(\delta H,\sqrt I\,\delta r)$. The tangent force matrix at step zero and the rotating frame are
$$
 M=\operatorname{diag}(-P,P),\quad G=\begin{pmatrix}L&J\\J^T&E\end{pmatrix},
 \qquad L=\tfrac13D^T\operatorname{diag}(1,x^2,1)D,
$$
$$
 J=2\sqrt{b/3}\,D^T\operatorname{diag}(1,0,-1),\qquad
 E=\operatorname{diag}(A,C,A),\qquad A=1-x+2y,\quad C=2yx^2-2(1-x)/x .
$$
These follow by differentiating the two equations. In particular the mixed derivatives are nonzero on both high gaps. The matrix at n is $M^nGM^{-n}$. Inserting $M^n z^n v$ into the two-slice linearization gives
$$
 Q(z)v=0,\qquad Q(z)=zM+G-2I_6+z^{-1}M^T .
$$
Reciprocity follows from transposition and orthogonality. With $t=z+z^{-1}$ write $\det(M)\det Q(z)=(t+2)f(t)$, where the uniform field gives $t+2$. The real mean-free polynomial f is monic of degree five. The [exact checker](checks/check_coupled.py) builds it from the displayed matrices. This restates the tangent construction of the earlier Persistent Circulation work and applies a different test to it.

## 3. The same traveling pattern at every step

Forward variations $M^n v$ have $z=1$. Put $F_0=x(x+1)y-x-2<0$. Direct factorization gives
$$
 f(2)=\tfrac{16}{3}(x-1)^3(x+2)^2(x^3 y-1)F_0/x^3 .
$$
Thus the forward tangent vanishes unless $x^3y=1$. At equality the determinant has a simple zero in y at fixed x, since $F_0\ne0$. Nullity at least two would make every first-order determinant variation zero, so the nullity is exactly one. Along the orbit family at fixed y the derivatives satisfy $\partial_x\beta=0$ and $\partial_x b=-1$ at this point. The nonzero null direction is the scale change $\delta h/h=-\delta x/(2b)$ with $\delta r_0=u(0,\delta x,0)^T$. It leaves the original spatial pattern unchanged up to scale. This tangent is not a second phase and need not integrate to a family at fixed parameters. The scalar field on the original carrier has no independent forward quadrature even with this feedback.

This argument also covers an unspecified edge perturbation accompanying a forward field. In moving axes the field equation determines the two high entries of the edge perturbation from that field, because J has rank two on those columns. They are constant in the moving axes. The edge equation at the high step immediately before an edge becomes weak has only known terms except for that next weak value. It fixes the weak entries as well.

## 4. Can a more general six-step solution evade this test?

For $x^3y<1$ the sign $f(2)<0$ and monicity imply a real root $t>2$, giving exponential growth. At equality the mean-free nullity at $z=1$ is one but the algebraic multiplicity is at least two since $t-2=(z-1)^2/z$. This gives an unbounded linearized direction. Consequently bounded mean-free tangent dynamics require
$$
 x^3y>1,\qquad 1/x^3< y<(x+2)/(x(x+1)).
$$
This is only a necessary condition. We do not assume the actual record is stable. In this entire open region the further sign identities are
$$
 f(-2)<0,\qquad f(-1)<0,\qquad f(1)>0,\qquad f(2)>0 .
$$

**Certificate.** The interval for y implies $x^3+2x^2-x-1>0$, which forces $x>4/5$ by convexity on the nonnegative axis and negativity at both 0 and $4/5$. Use the change of variables
$$
 x=\frac{4/5+u'}{1+u'},\qquad
 y=\frac{x^{-3}+v'(x+2)/(x(x+1))}{1+v'},\quad u',v'>0 .
$$
These are variables to certify signs, not model parameters. Substitute y first. For $t=-2,-1,1$ the positive denominators taken by the checker are respectively $3x^5(1+v')^3(1+x)^3$, $3x^7(1+v')^3(1+x)^2$ and $3x^7(1+v')^3(1+x)^3$. For each of the four coefficients in $v'$ in the numerator, multiply by the claimed sign, substitute x and clear the denominator $(1+u')^d$ with d the coefficient's degree in x. Every resulting polynomial has nonnegative rational coefficients and at least one positive coefficient. This verifies the strict signs without selecting sample values.

Since $M^6=I$, six-periodic variations have only $z^6=1$, giving $t=2,1,-1,-2$. None works after the uniform mode is removed. This also covers invariance under the six-step shift in the [History symmetry test](rotation.md). The nonlinear six-update map is smooth on the even, mean-free two-slice states at fixed parameters. Its derivative minus identity is invertible. The inverse function theorem therefore isolates the recorded fixed point of that return map locally. This excludes nearby **distinct** six-periodic solutions within that system. It does not imply boundedness for arbitrarily long evolution or rule out variations changing the period.

**Finite record.** Even if only the even mean-free *field* perturbation is known to repeat after six steps on cuts 0 through 17, its two high edge perturbations repeat by the mixed term J on interior cuts 1 through 16. The weak value on any edge is determined from the preceding two high values on that same edge and the preceding field by the edge recurrence. Hence cuts 3 through 8 of the complete even perturbation repeat on 9 through 14. Two successive equal phase-space cuts separated by six suffice by the invertible deterministic recurrence. The even and opposite-odd parts of the linearization decouple on the repeated background. No extrapolated periodic edge data were needed for this conditional test.

## 5. Boundary of this conclusion

The result concerns scalar **site** degrees of freedom and their backreaction in this branch at a fixed clock, in the absence of external drive. Independently admitted internal tensor amplitudes, additional matter terms, a different time dependence, and a different native dynamics are outside the exclusion. In particular the two-component aligned construction in [selector.md](selector.md) uses a different state space. No source parameters were assigned to remove a resonance.
