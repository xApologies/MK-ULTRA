# Two driven samples and the equal-time noise

This strengthens the three-sample test in [the joint calculation](joint_test.md). **Two full response matrices at $\tau,2\tau$ and the real equal-time connected covariance determine whether the entire target pair holds** within the specified stationary spectral class. A third driven measurement gives an independent check. No differentiation of measured values is necessary.

## Assumptions and measured data

Keep the same stationary ground state, calibrated generator, fixed Hermitian metric probes, screen, clock, stress coupling $-h:T/2$, zero incremental initial data and no detector contact term as in the joint calculation. Work in physical time with the continuously applied cosine source normalized by its independently known stress. Let $C=16\pi G_N$ and $0<\theta=\omega\tau<\phi=\Omega\tau<\pi$, with $c=\cos\theta$, $d=\cos\phi$. The entire **visible** spectrum must be supported on $[0,\pi/\tau]$. Include degeneracy, zero frequency, exact resonance with the drive and the upper band edge. Finite sums require no smooth spectral density. The same argument works for finite positive matrix measures with this support.

Write the unordered connected covariance as $W(t)=\sum_\nu(P_\nu+iQ_\nu)e^{-i\nu t}$ with positive Hermitian weights, $P_\nu$ real symmetric and $Q_\nu$ real skew. Let $V=\operatorname{Re}W(0)$. For the two normalized driven matrices $Y_n$, let $S_n=(Y_n+Y_n^T)/2$ and $A_n=(Y_n-Y_n^T)/2$.

The cosine integral of the retarded kernel $-\operatorname{Im}W(t)/\hbar$ gives

$$
M_0=S_1=\sum_{\nu>0} B_\nu,\qquad
M_1=S_2/2-d S_1=\sum_{\nu>0}u_\nu B_\nu,
\quad B_\nu=P_\nu f_\nu/\hbar,
$$
$$
u_\nu=\cos(\nu\tau),\qquad
f_\nu=\frac{\nu(u_\nu-d)}{\Omega^2-\nu^2}.
$$

Here $f_\Omega=\tau\sin\phi/2$ by continuity. Every positive frequency up to and including $\pi/\tau$ has $f_\nu>0$. At zero frequency $f_0=0$, and the missing real block $P_0$ must be retained separately.

## A positive discrepancy

Define $x=\arccos u$ and the reciprocal response weight

$$
g(u)=\frac{1}{f_{x/\tau}}
=\frac{F(u)-F(d)}{\tau(u-d)},\qquad
F(u)=\frac{\phi^2}{x}-x,\qquad F(d)=0 .
$$

For $-1<u<1$ put $s=\sin x$. Direct differentiation gives

$$
F'''(u)=\frac{1+2u^2}{s^5}
+\frac{\phi^2}{x^4s^5}\left[
6(s+ux/2)^2+(1+u^2/2)x^2\right]\ge1 .
$$

The integral form of a divided difference gives $g''(u)=\tau^{-1}\int_0^1 r^2 F'''(d+r(u-d))\,dr\ge 1/(3\tau)$. Thus

$$
g(u)-g(c)-g'(c)(u-c)\ge\frac{(u-c)^2}{6\tau}.
$$

The inequality extends to $u=-1$ by continuity of $g$, without using a derivative at the band edge. At $u=d$ use $g(d)=F'(d)/\tau$. The product $g(u_\nu) B_\nu=P_\nu/\hbar$ for every positive frequency makes the expression integrable even for a finite measure with support accumulating at zero. Never evaluate the reciprocal at $u=1$.

Form the two-sample matrix
$$
\boxed{\mathcal D=V-\hbar\,[g(c) M_0+g'(c)(M_1-c M_0)] .}
$$
Here $g(c)=(\Omega^2-\omega^2)/[\omega(c-d)]$ and $g'(c)=[F'(c)/\tau-g(c)]/(c-d)$, with $F'(c)=(1+\phi^2/\theta^2)/\sin\theta$. These are determined by the physical frequencies and sample spacing. Consequently
$$
\mathcal D=P_0+\hbar\sum_{\nu>0}
[g(u_\nu)-g(c)-g'(c)(u_\nu-c)] B_\nu
\succeq P_0+\frac{\hbar}{6\tau}\sum_{\nu>0}(u_\nu-c)^2 B_\nu\succeq0 .
$$

A negative eigenvalue contradicts the comparison assumptions. Zero discrepancy removes static covariance and every off-target spectral line. Positivity of the original Hermitian weights removes the skew weight wherever the real weight vanishes. The sum at right is precisely the three-sample discrepancy $\mathcal E$ of the joint calculation. Accordingly $0\preceq\mathcal E\preceq 6\tau\mathcal D/\hbar$. With experimental error the bound concerns the actual discrepancies, and a measurement uncertainty model is needed.

## Exact decision rule

The three matrix conditions

$$
\mathcal D=0,\qquad S_1=\frac{C(c-d)}{\Omega^2-\omega^2}I_2,\qquad
A_2-2dA_1=0
$$

are necessary and sufficient for the entire paired target under the assumptions. The first leaves only frequency $\omega$. The second sets $P_\omega=C\hbar I_2/\omega$. On that support, integrating the cosine kernel gives
$$
A_2-2d A_1=\frac{2\omega\sin\theta(c-d)}{\hbar(\Omega^2-\omega^2)}Q_\omega .
$$
Its coefficient is strictly positive, so the last condition removes the skew block. Therefore $W(t)=C\hbar e^{-i\omega t}I_2/\omega$ and the positive-time stress response is $C\sin(\omega t)I_2/\omega$. Direct substitution proves necessity. No restriction on invisible states or higher-point functions follows.

## When one sample is enough

If the already supplied modes and time step happen to satisfy $g'(c)=0$, the second driven time is unnecessary. The first two conditions use only $S_1,V$ in this case. The remaining skew test is $A_1=0$. Indeed, at the strict minimum,
$$
F'(c)=\tau g(c)<\tau g(d)=F'(d)
\ \Longrightarrow\
(\phi^2+\theta^2)\sin\phi<2\theta^2\sin\theta
\ \Longrightarrow\
\phi\sin\phi<\theta\sin\theta .
$$
The last implication uses $2\phi\theta\le\phi^2+\theta^2$. Hence the coefficient $-(\Omega\sin\phi-\omega\sin\theta)/[\hbar(\Omega^2-\omega^2)]$ of $Q_\omega$ in $A_1$ cannot vanish. A unique such $c$ in $(d,1)$ exists exactly when $\sin\phi+\phi\cos\phi<0$, since $g'(d)=F''(d)/(2\tau)=(\sin\phi+\phi\cos\phi)/(\tau\phi\sin^3\phi)$ and $g$ diverges at 1.

For every other interior target $c$, strict local monotonicity gives points $u_1,u_2$ on either side with $g(u_1)<g(c)<g(u_2)$ after possible relabeling. Use $B_1=\lambda S_1$, $B_2=(1-\lambda)S_1$ with $\lambda=(g(u_2)-g(c))/(g(u_2)-g(u_1))$, zero skew and $P_i=\hbar g(u_i)B_i$. These two positive lines reproduce both $Y_1$ and the entire equal-time target covariance but disagree at later times. They form a mathematical counterexample in the spectral class. Thus the two driven times are generically needed for this protocol. The exceptional relation does not license altering a physical clock or fitting a mode.

The targets $\theta=0$, $\theta=\pi$, $\theta=\phi$ and drive endpoints require separate protocols. They lie outside the stated matter and sampling assumptions. Frequency folding, moving probes or nonstationary states likewise require a separate derivation.
