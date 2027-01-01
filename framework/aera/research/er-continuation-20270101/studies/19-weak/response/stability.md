# Stability forces a constant sign and limits the energy

**Theorem.** Under the assumptions in [the classification](signed.md), every sign-changing solution is nonlinearly Lyapunov unstable in the homogeneous D2 comparison. The instability occurs even in a perturbation subspace of dimension ten after removing uniform position and velocity. Thus the earlier sign-preservation assumption becomes **necessary for stability of the measured orbit** on this model. This does not show that nearby nonlinear trajectories preserve the sign forever. Native restrictions on perturbations might change the verdict.

## 1. A moving frame including amplitude signs

Give the sites and edges of one repeated triple the same perturbations on the opposite triple, after absorbing any constant per-edge sign choice. D2 is invariant under such sign choices and the resulting triple subspace is invariant. Use $P(a_0,a_1,a_2)=(a_2,a_0,a_1)$ and $D=\mathrm{Id}_3-P^T$. At cut n let $S_n=\operatorname{diag}(\operatorname{sgn} R_n)$ on the triple. For variations in the field and the bridge scaled by the square root of inertia, use the moving frame
$$
 U_n=\operatorname{diag}((-P)^n,S_n P^n).
$$
At each update only the transition from the first to the second consecutive strong value has sign factor $\tau$. It occurs at residue zero in current coordinates. Consequently
$$
 U_n^T U_{n+1}=\mathcal M=\operatorname{diag}(-P,\operatorname{diag}(\tau,1,1)P).
$$
These orthogonal frames repeat after six cuts. The inertial normalization was given in [the response derivation](kernel.md). Removing signs of the current amplitudes makes the force Hessian constant in this frame. Set
$$
 L=D^T\operatorname{diag}(1,x^2,1)D/3,\quad C=D^T\operatorname{diag}(1,0,-1),\quad
 c=2(1-s)/x,\qquad s=x^3y.
$$
Its blocks are
$$
 G=\begin{pmatrix}
 L&2\sqrt{b/3}\,C\\
 2\sqrt{b/3}\,C^T&\operatorname{diag}(2-\tau-x+2y,\,2-c,\,2-\tau-x+2y)
 \end{pmatrix}.
$$
The bridge diagonal uses $A-y-b=\tau+x$. A variation with multiplier z in the frame gives the pencil
$$
 Q(z)=z\mathcal M+G-2\mathrm{Id}_6+z^{-1}\mathcal M^T.
$$
The determinant times $\det\mathcal M$ is invariant under $z\leftrightarrow 1/z$ by transposition and monic of degree six in $t=z+z^{-1}$. The uniform field factor is $t+2$ after monic normalization. Write the remaining monic degree-five polynomial as f. The [exact program](check_signed.py) uses similar blocks $2C$ and $2b C^T/3$ to remove radicals. It divides out the uniform factor before the negative endpoint evaluation, equivalently using $t+2=(z+1)^2/z$.

## 2. The two endpoint signs

Direct expansion gives, for both sign patterns,
$$
 f(2)=\frac{16}{3x^2}\,\tau b(x+2\tau)^2(x-\tau)^2(s-1).
$$
If $\tau(s-1)<0$, then $f(2)<0$ and $f$ has a real root greater than two. This produces a real expanding multiplier $z>1$. For the sign-changing row $\tau=-1$, this settles every $s>1$.

For $\tau=-1$ the other endpoint gives
$$
 f(-2)=-\frac{8}{3x^3}
 \left[x^4+2(1-x)(3x+2)+6xy\right]
 \left[-x^2-(1-s)(2s+4+4x-3x^2)\right].
$$
The first bracket is strictly positive. For $0<s\le1$ the second is strictly negative. Thus $f(-2)>0$. Being monic of odd degree, f tends to minus infinity on the negative real side. There is a root below $-2$ and an expanding multiplier $z<-1$. **This includes equality.** The same endpoint sign follows by restricting the original pencil at $-1$ to the complement of the uniform mode.

An expanding multiplier yields nonlinear instability here. Over six steps the tangent has a multiplier of modulus greater than one. Split the derivative of the return into its expanding generalized eigenspaces and their complement. In adapted norms the first expands by at least a number greater than one and the complement grows strictly less than that number. The differentiable remainder is smaller than these strict gaps near zero. A cone dominated by the expanding component stays in that cone and expands up to exit. It contains arbitrarily small initial errors. Taking the exit ball small compared with the separation of the six phases also proves orbital departure. This is a local assertion, not a claim of divergence to infinity.

For $\tau=+1$, $s<1$ is excluded by $f(2)$. The threshold $s=1$ on this branch needs a different argument. The [previous nonlinear fold proof](../prior/instability.md) treats it, including the marginal Jordan case. Thus the only surviving candidate has $\tau=+1$ and $s>1$. The sign classification does not use an imposed sign constraint on perturbations.

## 3. Energy ceiling, strength floor and an observable response bound

The reference identity $E_{\rm wave}=9h^2$ in the action units gives $b=c_A^2E_{\rm wave}/I$. Eliminating y with the strict condition $x^3y>1$ on the surviving branch yields
$$
 0<b<B_c(x)=\frac3x-\frac1{x^3}-1-x
 =\frac{(1-x)(x^3+2x^2-x-1)}{x^3}.
$$
The cubic has just one root in $(0,1)$ by its derivative and endpoint signs. Consequently $x>0.8019377358\ldots$, and the **squared** strength ratio is larger than the square of this root. This threshold uses the relative amplitude, not the ratio of wave energies. Also $B_c'(x)=(3-3x^2-x^4)/x^4$. There is a unique maximum on the allowed interval at
$$
 x_*=\sqrt{\frac{\sqrt{21}-3}{2}},\qquad
 \boxed{\frac{c_A^2 E_{\rm wave}}{I}<B_c(x_*)=0.06228578124835\ldots .}
$$
This is an exact upper bound from a necessary test. The maximum is over the algebraic test window. No claim is made that every value below it is realized by a stable orbit or that the true sharp stability boundary reaches it. It is a dimensionless ratio in the normalization of D2, with no independent calibration as native History energy.

Use $\mathcal R$ for the trace ratio of the two delayed kernels in [the signed calculation](kernel.md). The same necessary conditions give
$$
 0<\mathcal R=\frac{2(s-1)}x<
 2\left(\frac{x(x+2)}{x+1}-\frac1x\right)<1 .
$$
The last function increases to one at $x=1$. Its derivative is $2[1+(1+x)^{-2}+x^{-2}]$. Hence the two-lag memory must have the same trace sign as the one-lag term and a smaller trace. Check the one-lag sign separately. An arbitrary finite pulse ratio is not a substitute for a derivative. None of these tests proves indefinite stability.
