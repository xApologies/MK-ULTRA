# Stability of the circulating feedback orbit

**Result.** For the [six-site feedback orbit](orbit.md) of the exploratory D2 equations, the sign-reversing branch has an open regime where every linearized perturbation of the full six-cycle is bounded after removing the uniform field drift. The sign-preserving branch has no such full-ring regime for $0<x<1$ and nonzero amplitude. A model restricted to half-turn-even perturbations can miss its instability.

The claim is linear and finite-dimensional. It does not establish nonlinear stability, attraction, infinite-system stability, physical protection or a uniform bound as the modulation tends to zero. No frequency was adjusted to make a test pass.

## 1. Exact linearized equations in a moving frame

Use the symbols of the orbit note, in particular $U=(2+\sigma)/3$, $y=\nu u^2/I$, $x=r_{\rm low}/u$ and $b=9c_A^2h^2/I>0$. Both signs have a shift symmetry. Scale edge perturbations by $\sqrt I$ so the kinetic mass is identity. The half-turn commutes with every tangent step on this particular background. Split into parity $\epsilon=+1,-1$ by repeating the first three entries with sign $\epsilon$ for the last three. The cyclic shift is then
$$
 P=\begin{pmatrix}0&0&\epsilon\\1&0&0\\0&1&0\end{pmatrix},\quad
 D=I_3-P^T,\qquad M=\operatorname{diag}(\sigma P,P).
$$
Differentiating D1 twice at the reference state, in site then edge order, gives
$$
 G=\begin{pmatrix}
 U D^T\operatorname{diag}(1,x^2,1)D & J\\
 J^T & \operatorname{diag}(A,C,A)
 \end{pmatrix},\quad J=2\sqrt{U b}\,D^T\operatorname{diag}(1,0,-1),
$$
$$
 A=1-x+2y,\qquad C=2yx^2-2(1-x)/x .
$$
The mixed term uses the actual signed field gaps at the even reference. It is not computed from odd reference data in the odd perturbation block. The diagonal edge terms are $c_A^2g_j^2/I+\nu(3r_j^2-r_*^2)/I$, simplified using the orbit equations. The Hessian at update n is $M^n G M^{-n}$. For a perturbation $M^n v_n$, the recurrence is
$$
 Mv_{n+1}+(G-2I_6)v_n+M^T v_{n-1}=0.
$$
As $M$ is orthogonal, growth and boundedness are unchanged. A solution $v_n=z^n v$ has matrix $Q(z)=zM+G-2I_6+z^{-1}M^T$. The monic polynomial $z^6\det(M)\det Q(z)$ is the characteristic polynomial of the two-slice update, and is reciprocal by transposition. Thus $\det(M)\det Q(z)$ is monic of degree six in $t=z+z^{-1}$. In the even block divide off the uniform displacement factor $t-2\sigma$. This removes the affine spatially constant field. Setting its velocity to zero and retaining its constant position is also bounded. Let the remaining polynomials be $f_+(t)$ and $f_-(t)$, with subscript denoting parity. Degrees are five and six.

## 2. A sign test at the end of the oscillatory band

Put $F=yx^2+yx-x-2$. Positive $b$ with $0<x<1$ implies $F<0$. Direct expansion with the displayed matrices gives for both signs
$$
 f_+(2)=48U^2 (x-1)^3(x+2)^2(x^3y-1)F/x^3 .
$$
For $\sigma=+1$ the odd block has
$$
 f_-(2)=128 (x-1)^3(x+1)(x^3y-1)F^2/x^3 .
$$
A negative value forces a real root above 2 by monicity, hence a real $z>1$ and exponential growth. If $x^3 y<1$ the even block already fails for either sign. If $x^3 y>1$ the sign-preserving orbit fails in the odd block. 

At $x^3 y=1$ the even, mean-free determinant at $z=1$ has a simple zero as a function of y with x fixed, because $F\ne0$. Project away the constant coordinate in the even block **before** evaluating at 1. A simple zero in y implies nullity one, since nullity at least two would make every cofactor vanish. But $t-2=(z-1)^2/z$ gives algebraic multiplicity at least two in z. The eigenvectors of the two-slice update at 1 correspond exactly to this nullspace. There is a nontrivial Jordan block and unbounded linearized solutions, including at this equality. This argument varies y along the family of solutions at fixed x when taking the algebraic derivative.

## 3. An open domain of bounded linearized motion

For $\sigma=-1$ take any fixed $1<y<3/2$ excluding $4/3$ and $(7+\sqrt{33})/12$. Consider $x<1$ sufficiently close to 1. The limit $x=1$ itself has $b=0$ and serves only to count roots. Write $d=y-1$. At the limit the two reduced polynomials factor as
$$
 f_+(t)=(t-2)(t+1)(t+2d)(t^2-2dt+4d^2-3),
$$
$$
 f_-(t)=(3t-2)(t-2d)(9t^2+15t-2)(t^2+2dt+4d^2-3)/27 .
$$
The even roots are $2,-1,-2d,d\pm\sqrt{3-3d^2}$. The odd roots are $2/3,2d,(-5\pm\sqrt{33})/6,-d\pm\sqrt{3-3d^2}$. In the stated interval all are simple within their own block and strictly between $-2$ and $2$, except the even root at 2. The exclusions avoid the two odd collisions inside the interval. The script checks the polynomial identities exactly.

For $x$ just below one, $b>0$, $x^3 y>1$, and $f_+(2)>0$. The limiting derivative at the largest simple root is positive. The root near 2 therefore moves **inside** the interval. All other simple real roots stay real, distinct within each block and interior by continuity. Every such t gives two distinct conjugate unit multipliers. Each reduced block is diagonalizable, so the complete mean-free tangent evolution is bounded at each such parameter point, including disturbances that break half-turn symmetry. Coincidences between separate invariant blocks cannot couple them at this order. The map $\beta=x^2+2(1-x)/(xy)$ has derivative $2-2/y>0$ at 1, so these conditions also give an open range of the underlying dimensionless parameter pair $(\beta,y)$. This argument does not require the constants of a physical realization to have any chosen values.

## 4. How to test an actual supplied instance

Use the cubic and positivity checks in the orbit note first. The exact $f_\epsilon$ polynomials are returned by `frame(sign,parity)` in [the verification program](check_stability.py). For either sign, simple roots strictly inside $(-2,2)$ in each reduced block suffice. A nonreal root or a root outside that interval gives exponential growth. Coincident roots or endpoints in other regimes need their own eigenspace checks. The open-domain argument above makes no classification of the excluded collision values at finite modulation.

This comparison uses a fixed six-ring of candidate bonds and the metric and discrete variables of D2 only. The actual Helicon projector and the evolution of any additional physical constraints are independent tests. QMO explicitly retains the nonlinear checkpoint as exploratory.

## 5. A distinct window when the zero-gap edge is stronger

The main test used $0<x<1$. The same orbit algebra also admits $x>1$ when $b>0$ and $\beta>0$. In that continuation $u$ is the amplitude on strained edges and $xu$ is the **larger** amplitude on the zero-gap edge. For $\sigma=+1$, fixed $11/6<y<2$ and $x$ just above one, the unrestricted D2 recurrence is linearly bounded on the mean-free six-cycle. This continuation does not pass a separate requirement of instantaneous stability for the whole frozen spectrum. Indeed the alternating six-vector gives a Laplacian Rayleigh quotient $4(2+x^2)/3>4$ at $U=1$. Use it only where this extra restriction is absent.

To prove the claim set $s=x-1>0$. Here $F>0$ and $x^3y>1$, so the even endpoint value is positive. The limiting even roots as in §3 are simple, and its root at 2 moves inside by the same argument. The limiting odd polynomial is
$$
 (t-2)^2 (t+1)(t-2d)(t^2+2dt+4d^2-3).
$$
The four roots other than 2 are simple and interior for $5/6<d<1$. At the upper endpoint, expansion gives
$$
 f_-(2)=C s^3+O(s^4),\quad f_-'(2)=D s+O(s^2),\quad f_-''(2)/2=A+O(s),
$$
$$
 C=256(y-1)(2y-3)^2,\quad D=-16(y-2)(2y-1)(6y-11),\quad A=-6(y-2)(2y-1)^2 .
$$
All three are positive. The value at $t=2-Ds/(2A)$ is $-D^2s^2/(4A)+O(s^3)<0$. At a fixed point just below 2 and above the other limiting roots it is positive by continuity, and at 2 it is positive. Thus both roots split inside the band. This separate calculation prevents extrapolating the weak-edge instability to all modulations.
