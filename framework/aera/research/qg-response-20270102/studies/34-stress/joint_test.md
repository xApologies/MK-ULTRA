# Study 34 · A paired stress and vacuum test with three output times

**Purpose.** Apply two independent matter variations to the same background, compute the metric response and compare it with the *unforced* connected fluctuation of that same metric. This note derives an exact conditional decision criterion. No physical response amplitude is chosen from the desired answer. A native measurement or calculation of the left sides is still required.

## 1. Hold the base History fixed

Let $a,b\in\{+,\times\}$ label unit Frobenius transverse trace-free (TT) tensors on a common transported screen. Use $c=1$. Take a nonzero axial mode of wave number $K>0$ and a positive transverse matter wave number $p$. Denote the gravitational frequency target by $\omega=K$, the stress-drive frequency by $\Omega=\sqrt{K^2+4p^2}$, and $C=16\pi G_N$ from the existing Einstein–Hilbert normalization in Study 33. These are spatially normalized real cosine modes. Fix the axial mode, matter action, boundaries, state preparation, screen and physical clock before applying a perturbation. The source and gravity frequencies have distinct roles.

[The matter derivation](source.md) constructs six real chromatic waves in three quadrature pairs on the r19 (2.27–34) flat test sector. Their amplitudes are $A$ and the two contrasts $d_b$. Keeping $A\ne0$ at the base gives a nonzero background stress. Calling that finite configuration a flat self-consistent vacuum would be an error.

**Common-base alternative.** Start instead at $A=d_+=d_\times=0$. Apply the mixed derivative $\partial_A\partial_{d_b}$ to both stress and metric. For a periodic normalization cell of volume $\mathcal V$, with the same spatial projection as in the matter note, the independent source is

$$
\left.\partial_A\partial_{d_b}T_a(t)\right|_0
 =s\,\delta_{ab}\cos(\Omega t),\qquad
s=\sqrt{3\mathcal V/2}\,p^2.
$$

The energy density, energy flux and spatial trace give zero mixed derivative. The result follows because the stress is quadratic on this field family. No energy positivity is violated. A signed *difference* of stresses need not be a physically prepared stress by itself. For the first polarization use the same $A$ direction and a varied $d_+$, for the second vary $d_\times$. At the level of differentiable histories one can extract each mixed derivative as the limit of the four signed preparations

$$
\frac{h(A,d_b)-h(A,-d_b)-h(-A,d_b)+h(-A,-d_b)}{4 A d_b}.
$$

The same independently specified initial state, environment and all uncontrolled data must be used. At finite amplitudes this extracts the mixed stress exactly in the fixed metric calculation. For a nonlinear observable it is a derivative in the limit. If Resolution is discrete, compare authorized finite alternatives, establish that limit or retain the finite difference label.

With vanishing cosmological and other background residuals this also solves the **mixed perturbative Einstein problem**. The scalar stress and its first derivatives vanish at the origin. With zero incremental free data, the first metric derivatives vanish, so the quadratic Einstein variation on them vanishes. Derivatives of the metric in the quadratic stress enter only at higher order. Thus the mixed Einstein equation has the linear TT operator and precisely the known mixed source above. This is a local perturbative statement about the mixed component. Existence of a global family obeying all second-order zero-mode constraints on a compact space is not inferred. Use a cell for mode normalization, not as a proof of global existence.

For each column define $Y_{ab}=s^{-1}\partial_A\partial_{d_b}\langle h_a\rangle|_0$. Equivalently use the derivative at a common weak nonzero $A$ and divide by $s A$ in the test approximation. All quantities in a comparison must use the same base. In the zero-amplitude limit a disappearing matter wave cannot also be the clock. Require an independently fixed clock or a controlled reference limit. Comparing samples in unrelated time units is insufficient.

### What the matter perturbation actually drives

The metric-conjugate Hamiltonian perturbation in this convention is $-h:T/2$. If the identified matter experiment acts through this coupling alone, with a source-independent detector, an unforced state at the initial cut, and no changes to other initial data, the measured $Y$ is the convolution of the retarded metric response with $\cos\Omega t$. This implication must be established on the native branch. A mixed matter variation in an interacting quantum theory can involve other vertices, a change of the initial state, and direct source dependence of the detector. It then measures a different response. A consistent mixed matter–metric calculation must retain those terms. Neither scalar stress conservation nor an invertible metric chart proves the implication.

For example write $g=g_{\rm base}+g_{\rm phase}+g_\chi+B W B^T A_g$ with $A_g=\mathrm{AdjGain}$ and $B=\Xi$ as in r19 (1.334). Let $u=A,v=d_b$. With fixed $A_g$ and both variations evaluated at the common base, the mixed derivative of the product is
$$
(B W B^T)_{uv}=B W_{uv}B^T+
B_{uv}W B^T+B W B_{uv}^T+B_u W B_v^T+B_v W B_u^T
+B_u W_v B^T+B_v W_u B^T+B W_u B_v^T+B W_v B_u^T.
$$
Subtract the non-weight terms and the variation of every other metric contribution before applying the four-channel inverse. In particular $\partial_{uv}g_\chi$ is not set to zero. If the gain, frame or observation changes, the remaining product-rule terms must also be retained. The Study 33 integration Jacobian is not an equation for these derivatives.

## 2. Predict the two observations in the represented gravitational branch

Let $W_{ab}(t)=\langle\delta h_a(t)\delta h_b(0)\rangle$ denote the **unordered** connected correlation. Here $W(t)$ denotes a fluctuation matrix, distinct from the ER weight matrix above. For $t\ge0$ the matched prediction is

$$
Y(t)= C\frac{\cos\omega t-\cos\Omega t}{\Omega^2-\omega^2}\,I_2,\qquad
W(t)=\frac{C\hbar}{\omega}e^{-i\omega t} I_2 .
$$

The first formula is the forced oscillator with zero incremental initial displacement and velocity. The homogeneous cosine is fixed by those initial conditions. The second follows from the conventional positive-frequency vacuum. The two observations jointly require the following relation, independent of the common amplitude $C$,

$$
\boxed{\hbar(\Omega^2-\omega^2)Y(t)
-\omega[\cos(\omega t)-\cos(\Omega t)]\,W(0)=0.}
$$

This is a null test, not a normalization prescription. Both sides could vanish in a blind experiment. Independently require two nonzero directions, the absolute gain $C$ and the frequency and phase tests below. The measured source is proportional to $p^2$, so the factor $4p^2$ in the denominator cancels in the **unnormalized** signal. In particular
$$
\left.\partial_A\partial_{d_b}\langle h_a(t)\rangle\right|_0
=4\pi G_N\sqrt{3\mathcal V/2}\,[\cos(Kt)-\cos(\Omega t)]\,\delta_{ab}.
$$
No strength coefficient is fitted. At finite time the right side tends to zero with $p\to0$.

## 3. A finite-time theorem using the actual cosine source

A strength of this experiment is that the continuously applied cosine can be tested from sampled output. No impulse reconstruction or numerical differentiation is needed. Here are the required hypotheses.

- The same stationary physical ground state and time-independent Hermitian detector are used in both runs. The matter coupling and initial condition of §1 hold, and the detector has no additional contact response.
- A physical generator exists. All frequencies visible to the detector are in $[0,\pi/\tau]$ for a common positive physical sample spacing $\tau$. The target and drive obey $0<\theta=\omega\tau<\phi=\Omega\tau<\pi$. This bandwidth hypothesis is substantive. A bound on graph eigenvalues alone does not bound all excitation gaps.
- The spectral sums below are finite as in a finite physical sector. The argument extends to finite positive matrix measures with the same support. Degeneracy at zero frequency is permitted.

Let $W(t)=\sum_\nu (P_\nu+iQ_\nu)e^{-i\nu t}$, where each complex matrix is positive Hermitian, $P_\nu$ is real symmetric positive semidefinite and $Q_\nu$ real skew. In our source convention the retarded response for $t>0$ is $-\operatorname{Im}W(t)/\hbar$ entrywise. For the symmetric and skew parts of $Y_n=Y(n\tau)$, denoted $S_n$ and $A_n$, integrate the sine and cosine respectively. Write $u_\nu=\cos(\nu\tau)$, $c=\cos\theta$ and $d=\cos\phi$. For $T_n$ the Chebyshev polynomial of the first kind,

$$
S_n=\sum_{\nu>0} B_\nu\frac{T_n(u_\nu)-T_n(d)}{u_\nu-d},\qquad
B_\nu=\frac{P_\nu}{\hbar}f_\nu,\qquad
f_\nu=\nu\,\frac{u_\nu-d}{\Omega^2-\nu^2}.
$$

At $\nu=\Omega$ take the continuous limit $f_\Omega=\tau\sin\phi/2$ and the polynomial derivative. Monotonicity of cosine on the stated interval gives $f_\nu>0$ at every positive visible frequency. The zero-gap symmetric block is invisible to response. The first three measured matrices give
$$
M_0=S_1,\quad M_1=S_2/2-d S_1,\quad
M_2=(S_3+3 S_1)/4-d S_2/2 .
$$
By the divided differences of $T_1,T_2,T_3$, $M_j=\sum_{\nu>0}u_\nu^j B_\nu$. Consequently

$$
\boxed{\mathcal E=M_2-2c M_1+c^2 M_0
=\sum_{\nu>0}(u_\nu-c)^2 B_\nu\succeq0.}
$$

**Consequences.** A negative eigenvalue rules out the assumptions. A positive one rules out the single target line in that direction under those assumptions. If $\mathcal E=0$, every visible positive frequency is exactly $\omega$, because positive terms cannot cancel and cosine is injective on the band. A positive Hermitian weight with zero real part vanishes. For any $\epsilon>0$ the total $B_\nu$ at $|u_\nu-c|\ge\epsilon$ is bounded above by $\mathcal E/\epsilon^2$ in positive-matrix order. This last bound is a statement about response weight, not undetectably slow variance.

The skew part tests circular splitting or a zero-gap phase. The convolution gives
$$
A_n=-\sum_\nu Q_\nu\,\frac{\Omega\sin(n\phi)-\nu\sin(n\nu\tau)}
{\hbar(\Omega^2-\nu^2)}
$$
with continuous limits. After $\mathcal E=0$ only $0,\omega$ remain. The combination $A_2-2dA_1$ cancels the zero-gap term and equals $2\omega\sin\theta(c-d)Q_\omega/[\hbar(\Omega^2-\omega^2)]$. Therefore $A_1=A_2=0$ fixes both skew blocks to zero.

Under these checks the **independently tested equal-time noise** has the exact decomposition

$$
\boxed{\operatorname{Re}W(0)-\hbar S_1/f_\omega=P_0\succeq0.}
$$

The excess is just the zero-gap component. A vanishing excess and the absolute normalization $S_1=C(c-d)I_2/(\Omega^2-\omega^2)$ now imply the full Study 33 covariance and retarded response at *every* time in this stationary model. Conversely that target gives all the stated equalities. Thus three sampled response matrices and the equal-time covariance decide the paired claim within this domain. One must still supply the independently calibrated physical units and the stated spectral, state and coupling hypotheses. Choosing a vacuum by forcing equality would invalidate the test.

## 4. Recursion and the physical clock

For the target response the sampled recursion follows directly from the cosine identities:
$$
Y_0=0,\quad Y_1=C(c-d)I_2/(\Omega^2-\omega^2),\quad
Y_{n+1}-2cY_n+Y_{n-1}=2Y_1\cos(n\phi),\quad n\ge1.
$$
The first update is fixed by the initial-value problem. For a *unit integrated stress impulse*, the continuum kernel at the first step is $R_1=C\sin\theta/\omega$. The equivalent integrated forcing coefficient for interior samples under the exact harmonic comparison is
$$
w=\frac{2\omega(c-d)}{(\Omega^2-\omega^2)\sin\theta},\qquad
\frac{w}{\tau}=\frac{\mathrm{sinc}[(\phi+\theta)/2]\ \mathrm{sinc}[(\phi-\theta)/2]}
{\mathrm{sinc}\,\theta},\qquad \mathrm{sinc}\,u=\sin(u)/u .
$$
The first weight is half this value. At $0<\theta<\phi<\pi$, $0<w<\tau$. In fact $2(c-d)/(\phi^2-\theta^2)$ is the average of $\mathrm{sinc}\sqrt x$ between $\theta^2$ and $\phi^2$, strictly smaller than $\mathrm{sinc}\,\theta$. Simply multiplying the continuous stress by the step duration misses the exact forcing even if the sampled frequencies agree. This calculated weight is a diagnostic for the specified source and sampling protocol. It is not a new ER law or permission to adjust native amplitudes.

## 5. What must be evaluated next

For the archived History the two stress insertions, their calibrated time step and a state pairing for the same two physical metric entries are absent from the supplied 108-row table. That table has no measured $Y_n$ or vacuum $W(0)$. They must not be synthesized using the right sides of this test. The [moving-orbit calculation](orbit.md) tests a different, explicitly stated identification without importing those measurements. The [shell calculation](shell.md) tests whether a single native normalization can work across multiple modes. An evolving state needs its own two-time response unless stationarity can be established in the physical frame.
