# The angular average already computable from r19

## From Helicon curvature to squared differences

Use r19 (32.335–346) in orthonormal axes on the tangent three-space at a point. With B the Hodge-dual curvature and $Q=B^TB$ after the prescribed internal contraction, the load is $L(v)=\operatorname{tr}Q-v^TQv$ for unit v. The moment $M_0$ integrates L over the direction sphere of area $4\pi$. The moment $M_2$ integrates $(vv^T-I/3)L$. This yields
$$
 M_0=\tfrac{8\pi}{3}\operatorname{tr}Q,\qquad
 M_2=-\tfrac{8\pi}{15}(Q-I\operatorname{tr}Q/3),\qquad
 L(v)=M_0/(4\pi)+\tfrac{15}{8\pi}v^TM_2 v .
$$
The internal Gram expression follows by summing in an orthonormal internal frame. An original single-component curvature has rank at most one and cannot produce all variations of Q. The prior local variation result requires an admissible curvature variation. For example, a full-rank Q permits both sufficiently small transverse traceless changes with fixed trace in the unrestricted local Gram model.

Compare two endpoints only after transporting the second into the first frame. Let $\mu=\Delta M_0/(4\pi)$ and $T=15\Delta M_2/(8\pi)$, so $\Delta L=\mu+v^TTv$ and $\operatorname{tr}T=0$. The normalized spherical mean is
$$
 \langle(\Delta L)^2\rangle_{S^2}
 =\mu^2+\tfrac{2}{15}\|T\|_F^2
 =\mu^2+\tfrac{15}{32\pi^2}\|\Delta M_2\|_F^2.
$$
This uses the invariant fourth moment of a uniform unit vector, $\langle v_i v_j v_k v_l\rangle=(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$.

With an independently specified propagation normal n, let $\Pi=I-nn^T$ and $S=\Pi T\Pi-\Pi\operatorname{tr}(\Pi T)/2$. On the unit circle in the transverse plane the corresponding normalized mean is
$$
 s=\mu-\tfrac12 n^TTn,\qquad
 \langle(\Delta L)^2\rangle_{\perp}=s^2+\tfrac14\|S\|_F^2 .
$$
In transverse axes $S_{11}=-S_{22}=\sqrt2\,a$, $S_{12}=S_{21}=\sqrt2\,b$. This gives exactly $s^2+a^2+b^2$. The three equally spaced doubled directions evaluate it exactly. For a pure transverse T with this same scaling the sphere instead gives $\mu^2+(8/15)(a^2+b^2)$. Both numbers follow from geometry. The integration domain matters.

Thus the preexisting curvature moments are sufficient to **calculate** a rotationally invariant squared load difference. They neither require a fit nor require resolving every direction numerically. This identity is for a load that is already quadratic in curvature. A squared load difference is quartic under common curvature scaling. The D1 force is quadratic in the wave amplitude. An identification of the two needs a readout, units, and a choice of domain. r19 (32.363–366) defines directional density moments and the type of a correction, without an evaluated bridge or metric conversion. Its density weights are not set here.

## A response test that works beyond the linear approximation

In the two-state incidence proposal of r19 (32.354–361), the stationary active fraction $p=\alpha/(\alpha+\beta)$ obeys $p'=(\alpha'\beta-\alpha\beta')/(\alpha+\beta)^2$ at positive rates for fixed other controls. Nondecreasing on-rate and nonincreasing off-rate imply $p'\ge0$, allowing equality. This is an ensemble statement. The ordered discrete LinkAct update uses clipping and can be tested separately.

Consider a directional input $L_v(c)=L^0_v+d(v)^Tc$ at fixed background and scalar part, where $c=(a,b)^T$ and $d(v)=\sqrt2(v_x^2-v_y^2,2v_xv_y)^T$. Let the response $\rho_v$ be nondecreasing at fixed v and context. This includes positive fixed sums of the above active fractions. Use the normalized measure on a sphere, a screen or the three equal samples, and keep the signed transverse moment
$$
 R(c)=\langle d(v)\rho_v(L_v(c))\rangle .
$$
A common monotone change in the other convention can be handled by reversing its sign. For any two inputs c and b' in the allowed domain,
$$
 (c-b')^T(R(c)-R(b'))=
 \langle (L_v(c)-L_v(b'))[\rho_v(L_v(c))-\rho_v(L_v(b'))]\rangle\ \ge0 .
$$
It is strictly positive if the responses are strictly increasing on enough directions to separate the inputs, with positive measure. Thus this retained pair of moments distinguishes both coefficients even for nonlinear responses. A nondecreasing response alone can be constant over the whole perturbation. For differentiable responses with valid differentiation under the integral the Jacobian is $\langle\rho'_v d d^T\rangle$. On the equatorial triple with slopes $p_0,p_1,p_2$,
$$
 \det DR=(p_0p_1+p_1p_2+p_2p_0)/3 .
$$
At least two positive slopes give local rank two for a known scalar part. With unknown scalar and all three slots, the mean and both signed moments together have full local rank when all three slopes are positive. A binary threshold gives no local differential away from a crossing. The same determinant cannot be used for a response to $L_v^2$ unless the derivative of the square is included. Zero amplitude can remove sensitivity.

## Where the order of operations matters

Averaging after an arbitrary activation can spoil three-point quadrature. Write $f_r=s+\sqrt2 A\cos(2\pi r/3-\delta)$ with $A\ge0$. The third central sample moment is $A^3\cos(3\delta)/\sqrt2$. Its continuous angular mean is zero. Thus the mean of a smooth response g has a leading orientation-dependent term $g'''(s)A^3\cos(3\delta)/(6\sqrt2)$ whenever that derivative is nonzero. This follows by Taylor expansion. On an interval a three-times continuously differentiable g that works at every s and sufficiently small A must be at most quadratic there. For a constant positive off-rate and an on-rate used as the varying input, $g(x)=x/(x+\beta)$ has $g'''(x)=6\beta/(x+\beta)^4$. Monotonicity does not ensure exact quadrature. Saturation is addressed in [activation](activation.md).

These facts isolate two distinct roles. A scalar quadratic term can drive a common bridge. Directional data or two signed moment readings can transmit orientation. The source would have to show both functions on the same allowed update, including the erasure or retention of those moments by re-resolution. See the [symbolic tests](checks/check_moments.py).
