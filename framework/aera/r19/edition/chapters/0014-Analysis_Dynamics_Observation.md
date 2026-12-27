# Chapter 14 --- Analytical tools for dynamics and observation {#chapter-14}

Phase dynamics, reduced evolution and physical observation require different mathematical assumptions. The results below make those assumptions explicit: a dissipative functional does not become a Lorentzian action, a reduced memory equation is not automatically Markovian, and a statistical dependence measure is not a causal mechanism. These arguments support the stability and observation calculations in the physical exposition without identifying their local comparison variables with a native field by name alone.

### 14.1 Phase-bearing states and spatial dynamics {#section-14-1}

On the spatial domain $\mathrm{PhaseDom}_c$, the amplitude $A_c$ and phase $\theta_c$ describe the complex field wherever the phase is defined. The $i$ multiplying the phase is the imaginary unit.

For a complex phase-bearing field on a specified domain, write

$$\begin{equation}
 \psi_c(x,t)=A_c(x,t)e^{i\theta_c(x,t)},\qquad x\in\mathrm{PhaseDom}_c .
\end{equation} \tag{14.1}$$

Now $i$ labels a node with phase $\theta_i$ and natural angular frequency $\omega_i$. The entry $\mathrm{PhaseWeight}_{ij}$ weights the influence of $j$ on $i$. The continuum model uses a kernel $\mathrm{PhaseKern}$ in place of discrete weights.

Phase requires nonzero amplitude and a declared branch and periodicity. A physical interpretation additionally requires a measured carrier, scale, units and observation map. For real phases, finite and continuum interaction models take the forms

$$\begin{align}
 \dot\theta_i&=\omega_i+\sum_j\mathrm{PhaseWeight}_{ij}\sin(\theta_j-\theta_i),\\
 \partial_t\theta(x,t)&=\omega(x)+\int_\Omega \mathrm{PhaseKern}(x,y)
                 \sin(\theta(y,t)-\theta(x,t))\,dy .
\end{align} \tag{14.2}$$

The continuum integral requires an integrable kernel on the stated domain; the finite model requires its graph incidence and coupling units. These are distinct realizations, and neither is identified with ER geometry without a separate correspondence.

The component label $a$ runs from $1$ to $m$. Each diffusion coefficient $D_a$ belongs to its own component. The local reaction $F_a$ can depend on all components and the parameter $\mathrm{ReactPars}$.

A component reaction--diffusion model is

$$\begin{equation}
 \partial_tu_a=D_a\nabla^2u_a+F_a(u_1,\ldots,u_m;\mathrm{ReactPars}).
\end{equation} \tag{14.3}$$

In the linearization $D_{\mathrm{rd}}$ is the diffusion matrix. Mode $k$ has nonzero amplitude vector $a_k$ and temporal exponent $\lambda_k$. Growth is controlled by its real part.

For constant $D_{\rm rd}$, homogeneous equilibrium $F(u_*)=0$ and an admitted mode $-\nabla^2v_k=|k|^2v_k$, substitute $\delta u=e^{\lambda_kt}a_kv_k$ into the linearized equation to obtain

$$\begin{equation}
 [\lambda_kI-J_F+|k|^2D_{\rm rd}]a_k=0,\qquad
 \det[\lambda_kI-J_F+|k|^2D_{\rm rd}]=0\quad(a_k\ne0).
\end{equation} \tag{14.4}$$

Here $(J_F)_{ab}=\partial F_a/\partial u_b|_{u_*}$, which gives the mode growth criterion. Boundary conditions must admit the modes. Positive linear growth is an instability of this model. It does not by itself determine the nonlinear state selected after growth.

A distinct dissipative complex-field model is

$$\begin{equation}
 \partial_t\psi_c=-M_c\frac{\delta\mathcal F_c}
                           {\delta\overline\psi_c}+\eta_c .
\end{equation} \tag{14.5}$$

Here $x$ is a state in the ambient space $\mathcal X$. The $m$ tests $\mathrm{AdmRule}_a$ define the allowed region by simultaneous nonpositivity. The environmental input is denoted by $\mathrm{OpenEnv}$.

Its complex-variation convention, mobility, functional, noise and boundary conditions must be supplied. The functional is not thereby fixed as a native potential. The open-state model $\dot x=F(x)+G(x,\mathrm{OpenEnv})$ retains environmental dependence. An admissible constrained domain can be stated as

$$\begin{equation}
 \mathcal V=
 \{x\in\mathcal X:\mathrm{AdmRule}_a(x)\le0,\ a=1,\ldots,m\}.
\end{equation} \tag{14.6}$$

The inequalities define the domain; forward invariance still requires a dynamical argument. The symbols here denote only this constrained model.



<!-- ATLAS-BEGIN AERA-V14-0001 -->
<figure class="atlas-figure" id="figure-14-1" data-atlas-id="AERA-V14-0001">
<img src="../assets/derived/19ebace8577e3cdc7f0f37c072079b03ca65e5fc38fdf2b5bcc7f430c59100f7.svg" style="width:100%" alt="A complex field separates amplitude and phase" />
<figcaption><strong>Figure 14.1. A complex field separates amplitude and phase.</strong> On the dimensionless interval [0,2π], choose ψ(x)=(1+0.25 cos x)e<sup>ix</sup>, with positive amplitude A and smooth local phase lift θ=x. The three-coordinate graph records x, Re ψ and Im ψ. Its radial segments show amplitude at selected x values; its rotation records phase. The right panel computes the positive Euclidean identity |∂<sub>x</sub>ψ|²=|∂<sub>x</sub>A|²+A²|∂<sub>x</sub>θ|² using A′=−0.25 sin x and θ′=1. The cross term vanishes exactly. The lift is specified on the interval; global phase lifts on other domains and behavior at zeros require separate analysis. This declared comparison is not a measured carrier, Lorentzian positivity result or native field identification. <span class="figure-conditions">Conditions: Dimensionless interval [0,2π] with positive Euclidean metric; A(x)&gt;0 and the explicit smooth phase lift θ=x; Spatial graph height denotes a complex component, not a physical extra dimension.</span> <span class="figure-status">Exact complex-field amplitude/phase decomposition.</span> <a class="figure-section" href="#section-14-1">§14.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0001 -->



PhaseDomain denotes the continuum domain on which the phase field in Figure 14.2 is represented.

<!-- ATLAS-BEGIN AERA-V14-0007 -->
<figure class="atlas-figure" id="figure-14-2" data-atlas-id="AERA-V14-0007">
<img src="../assets/derived/33eac8ab7f467c52c643d3e6bd03ec87189c4e66d29e0b992c7b4bd05f1e4dbb.svg" style="width:100%" alt="Finite and continuum phase laws need a declared correspondence" />
<figcaption><strong>Figure 14.2. Finite and continuum phase laws need a declared correspondence.</strong> On PhaseDomain=[0,1], set the common frequency to zero, θ(x)=1.8x and the integrable kernel K(x,y)=2. The continuum initial velocity is exactly (2/1.8){cos(1.8x)−cos[1.8(1−x)]}. Choose nine midpoint nodes x<sub>i</sub>=(i−1/2)/9, i=1,…,9, and a complete symmetric finite graph with off-diagonal weight 2/9. Its phase velocities are computed from the source finite sine sum. This particular finite law is a declared midpoint quadrature of the continuum integral; the two models are not universally interchangeable. The left panel displays every edge of the complete graph, labels its nine nodes, and prints their phases in a circular explanatory layout; node positions in that layout are not the physical x<sub>i</sub> coordinates. All quantities are dimensionless and no relation to native ER geometry is assumed. <span class="figure-conditions">Conditions: Dimensionless unit interval, θ(x)=1.8x and ω=0; Integrable constant kernel K=2; Nine midpoint nodes and complete symmetric coupling Wij=2/9.</span> <span class="figure-status">Exact continuum phase integral and declared finite discretization.</span> <a class="figure-section" href="#section-14-1">§14.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0007 -->



<!-- ATLAS-BEGIN AERA-V14-0008 -->
<figure class="atlas-figure" id="figure-14-3" data-atlas-id="AERA-V14-0008">
<img src="../assets/derived/7bfb6bc41b1b9f4d5909b1811d32103ec0a537a80d09b15170edbafad5c86390.svg" style="width:100%" alt="Admitted spatial modes select the linear growth rates" />
<figcaption><strong>Figure 14.3. Admitted spatial modes select the linear growth rates.</strong> Choose the dimensionless two-component linear reaction Jacobian J=$\begin{bmatrix}1 & 2 \\ -2 & -3\end{bmatrix}$ and diffusion matrix $D=\mathrm{diag}(0.05,1)$. The homogeneous equilibrium has eigenvalues −1, while λ(k) is obtained from the eigenvalues of J−k²D. The continuous curve shows the dispersion relation; the marked integers are precisely the Neumann eigenmodes cos(kx) on [0,π]. Modes k=2 and k=3 grow in this example. The surface displays the first component of the exact k=2 solution δu=0.06$e^{\lambda_2t}a_2\cos(2x)$, normalized to $a_{2,1}=1$. Its boundary normal derivatives vanish. This linear model establishes only its own instability; no nonlinear saturation, selected final pattern or physical measurement is supplied. <span class="figure-conditions">Conditions: Constant J and positive diagonal D as printed; Homogeneous equilibrium and Neumann boundaries on [0,π]; Dimensionless linear perturbation with an explicitly normalized eigenvector.</span> <span class="figure-status">Exact declared reaction–diffusion dispersion and spatial eigenmode.</span> <a class="figure-section" href="#section-14-1">§14.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0008 -->

### 14.2 Coherence and graph dynamics {#section-14-2}

For $N\ge1$ real phases,

$$\begin{equation}
 z_c=N^{-1}\sum_{j=1}^Ne^{i\theta_j}=r_ce^{i\Psi_c},\qquad0\le r_c\le1.
\end{equation} \tag{14.7}$$

The triangle inequality proves the bound. Equality at one requires a shared direction; at zero the argument is undetermined. Neither endpoint identifies the underlying physical carrier. The diagnostic $S_c=\|\nabla\theta_c\|$ needs a differentiable phase branch and norm. The two-point function $C_\psi(r)=\langle\psi(x)\overline{\psi(x+r)}\rangle$ retains its stationarity/homogeneity assumptions; decay alone does not identify a mechanism.

For symmetric nonnegative weights on a finite undirected graph, take the degree matrix to be diagonal. Let $D_{ii}=\sum_jW_{ij}$ and $L_W=D-W$. For real $v$,

$$\begin{equation}
 v^{\mathsf T}L_Wv
 =\tfrac12\sum_{i,j}W_{ij}(v_i-v_j)^2\ge0,\qquad
 L_W\mathbf1=0 .
\end{equation} \tag{14.8}$$

Expansion of the square and symmetry give the identity. On a connected positive-weight graph its zero set consists of constant vectors. Therefore the consensus comparison $\dot x=-L_Wx$ preserves $\bar x=N^{-1}\mathbf1^{\mathsf T}x$ and satisfies

$$\begin{equation}
 \frac d{dt}\tfrac12\|x-\bar x\mathbf1\|^2
 =-(x-\bar x\mathbf1)^{\mathsf T}L_W(x-\bar x\mathbf1)\le0.
\end{equation} \tag{14.9}$$

Spectral decomposition gives exponential decay of the nonconstant components. Disconnected components keep separate constants. Directed graphs need different balance/connectivity assumptions. With common frequencies in a co-rotating small-difference regime, expanding sine to first order gives $\delta\dot\theta=-L_W\delta\theta$. This does not identify $L_W$ with native $\mathcal L_{\rm ER}$ or a native relation graph.

For positive finite null variance, define $Z_r=(r_{\rm obs}-\mathbb E_0r)/\sqrt{\operatorname{Var}_0r}$. Its distribution need not be Gaussian. A departure rejects that null only under its specified calibration; it need not select a unique physical explanation. Mutual information $I(X;Y)=\sum p(x,y)\log[p(x,y)/(p(x)p(y))]$ is a dependence statistic of declared random variables, and does not specify their physical interpretation.



<!-- ATLAS-BEGIN AERA-V14-0002 -->
<figure class="atlas-figure" id="figure-14-4" data-atlas-id="AERA-V14-0002">
<img src="../assets/derived/226599133e3a3148c30187b27fb0d63acf57fcc4ba5b31e8595d2ca287011066.svg" style="width:100%" alt="Graph energy controls the decay of disagreement" />
<figcaption><strong>Figure 14.4. Graph energy controls the decay of disagreement.</strong> Take the five-node undirected path with edge weights (1,0.7,1.2,0.8), weight matrix $W$, Laplacian $L=\operatorname{diag}(W\mathbf1)-W$ and initial state (1.4,−0.6,0.7,−1.2,0.2). The exact matrix exponential exp(−Lt)x(0) preserves the arithmetic mean 0.1. The simple zero eigenvalue corresponds to the constant mode; every other eigenvalue is positive, so disagreement decays exponentially. The quadratic identity $x^\top Lx=\tfrac12\sum_{i,j} W_{ij}(x_i-x_j)^2$, with $i,j$ ranging over all ordered pairs of vertices, verifies both positivity and the derivative of disagreement energy. Disconnected, directed and nonlinear phase models require their stated additional conditions. The displayed path is a mathematical comparison, not a native relation graph. <span class="figure-conditions">Conditions: Five-node connected undirected path with the stated positive weights; Linear deterministic consensus in dimensionless coordinates; Matrix exponential evaluated directly from the declared L and x(0).</span> <span class="figure-status">Exact symmetric finite-graph energy and consensus.</span> <a class="figure-section" href="#section-14-2">§14.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0002 -->

### 14.3 Persistence, memory and inference {#section-14-3}

For the declared flow $\dot x=F(x,u;\lambda)$, distinguish recurrence fraction and exit time:

$$\begin{equation}
 P_\varepsilon(T)=T^{-1}\int_0^T
       \mathbf1_{\{d(x(t),x(0))<\varepsilon\}}dt,\qquad
 \tau_A=\inf\{t>0:x(t)\notin A\}.
\end{equation} \tag{14.10}$$

Require $T>0$, a metric and measurable trajectory; an empty exit set has infinite exit time. Neither quantity is automatically the current persistence set or scalar. Forward invariance is the separate property $x(0)\in A\Rightarrow x(t)\in A$ for admitted $t\ge0$. A local Lyapunov argument requires $V(x_*)=0$, positive definiteness and $\nabla V\cdot F\le0$ in the admitted neighborhood: $V$ cannot increase to cross a sublevel boundary. Asymptotic convergence requires more conditions. The separate coherence functional is $\Gamma_c[x]=\int_{t_0}^{t_1}w(t)C(\mathcal O(x(t)))dt$; weight, observable and integrability are required. A local metric $ds^2=g_{ab}dx^a dx^b$ assumes a suitable differentiable manifold, not merely a dense graph.

Suppose that given the previous state, the next state is independent of the earlier states and observations. Given the current state, the current observation is independent of that past. With transition and observation densities relative to the stated integration measures (counting measures in the discrete case), filtering decomposes as

$$\begin{align}
 p(x_t\mid y_{1:t-1})
 &=\int p(x_t\mid x_{t-1})p(x_{t-1}\mid y_{1:t-1})dx_{t-1},\\
 p(x_t\mid y_{1:t})
 &=\frac{p(y_t\mid x_t)p(x_t\mid y_{1:t-1})}
 {\int p(y_t\mid x'_t)p(x'_t\mid y_{1:t-1})dx'_t}.
\end{align} \tag{14.11}$$

Marginalization gives the first line, Bayes' rule the second, and the denominator must be positive and finite. The denominator normalizes the posterior; the formula is conditional on the stated stochastic model. The temporal stores are

$$\begin{align}
 m(t)&=\int_0^{T_m}K_m(\tau)y(t-\tau)d\tau,\\
 \widetilde y(t)&=\int_0^{T_i}w(\tau)y(t-\tau)d\tau,\qquad\int_0^{T_i}w=1 .
\end{align} \tag{14.12}$$

Signal history and integrability are required. A positive averaging interpretation also needs $w\ge0$. The window lengths remain model parameters. For finite windows with nonzero union, $J(I_1,I_2)=|I_1\cap I_2|/|I_1\cup I_2|\in[0,1]$ follows from set inclusion.



<!-- ATLAS-BEGIN AERA-V14-0003 -->
<figure class="atlas-figure" id="figure-14-5" data-atlas-id="AERA-V14-0003">
<img src="../assets/derived/cc3d77c2ca2008f51ca003752654f5015bb3d866968856742e8ea6bd7222ca1a.svg" style="width:100%" alt="Recurrence fraction and first exit measure different events" />
<figcaption><strong>Figure 14.5. Recurrence fraction and first exit measure different events.</strong> Use the Euclidean rotation x(t)=(cos t,sin t), initial state (1,0), recurrence radius ε=0.7 and observation time T=4π. Since d(x(t),x(0))=2|sin(t/2)|, the exact recurrence fraction over the two periods is 2 arcsin(ε/2)/π≈0.228. For $A=\{x_1\geq 0\}$, the infimum of outward times is $\tau_A=\pi/2$, even though the orbit later re-enters A and repeatedly returns near its initial state. The orange regions mark recurrence intervals and the red line marks the first-exit time. Neither diagnostic proves forward invariance, gives a universal memory time, or identifies a native persistence scalar. <span class="figure-conditions">Conditions: Euclidean metric, circular autonomous flow and T=4π; Strict recurrence rule d&lt;ε; half-plane A includes its boundary; Infimum exit time may be the boundary time even when the complement is open.</span> <span class="figure-status">Exact recurrence and exit-time comparison.</span> <a class="figure-section" href="#section-14-3">§14.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0003 -->



<!-- ATLAS-BEGIN AERA-V14-0011 -->
<figure class="atlas-figure" id="figure-14-6" data-atlas-id="AERA-V14-0011">
<img src="../assets/derived/e91c3d48e2a8266e37ccf03be3d891d748d6706802a1b9f2c0365a6dd2b838e4.svg" style="width:100%" alt="Filtering separates prediction from normalized correction" />
<figcaption><strong>Figure 14.6. Filtering separates prediction from normalized correction.</strong> Use three hidden states, row-stochastic transition matrix P=$\begin{bmatrix}0.8 & 0.2 & 0 \\ 0.1 & 0.8 & 0.1 \\ 0 & 0.2 & 0.8\end{bmatrix}$, previous posterior (0.5,0.3,0.2), and current-observation likelihood (0.1,0.4,0.8). Marginalization gives predicted state law (0.43,0.38,0.19). Multiplying componentwise by the likelihood gives (0.043,0.152,0.152), whose positive sum Z=0.347 is the predictive observation probability. Division by Z yields the normalized posterior. The display relies on the specified Markov transition and conditional observation independence, and does not extend this recursion to an unspecified non-Markov hidden model or identify a deterministic state update with a posterior law. <span class="figure-conditions">Conditions: Explicit row-stochastic P and three-state prior; Current observation likelihood conditional only on the current state; Positive finite evidence Z=0.347.</span> <span class="figure-status">Exact finite Markov prediction and Bayes correction.</span> <a class="figure-section" href="#section-14-3">§14.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0011 -->

### 14.4 Phase, complex variation and dissipation {#section-14-4}

For a nonzero complex scalar, $A=|\psi|>0$ and $e^{i\theta}=\psi/|\psi|$ give $\psi=Ae^{i\theta}$. The angle is defined modulo $2\pi$, and a continuous angle on a chosen region requires a compatible lift. At $\psi=0$ the angle is undefined; a loop with nonzero winding can prevent a single-valued global angle even without a zero on the loop. Thus the gradient magnitude $\|\nabla\theta\|$ requires a local smooth lift and a chosen spatial metric. It does not follow merely from the existence of a complex field. For a smooth nonzero field on such a chart,

$$\begin{equation}
 \partial_a\psi=e^{i\theta}(\partial_aA+iA\partial_a\theta),
 \qquad |\nabla\psi|^2=|\nabla A|^2+A^2|\nabla\theta|^2.
\end{equation} \tag{14.13}$$

The second identity uses a real positive spatial metric. It follows by multiplying the first expression by its conjugate and cancelling the imaginary cross terms; it is not a Lorentzian positivity statement.

Complex-gradient dynamics requires an explicit variation convention. Write $\psi=a+ib$ and let $\mathcal F[a,b]$ be real and differentiable, with boundary conditions that remove the variation's boundary terms. Put

$$\begin{equation}
 q=\frac{\delta\mathcal F}{\delta\overline\psi}
   :=\frac12\left(\frac{\delta\mathcal F}{\delta a}
                +i\frac{\delta\mathcal F}{\delta b}\right).
\end{equation} \tag{14.14}$$

For a smooth admissible path the real chain rule is $d\mathcal F/dt=2\operatorname{Re}\int\overline q\,\partial_t\psi$. With a real scalar mobility $M(x)\ge0$ and the deterministic equation $\partial_t\psi=-Mq$, this proves

$$\begin{equation}
 \frac{d\mathcal F}{dt}=-2\int M|q|^2\le0.
\end{equation} \tag{14.15}$$

This is a conditional Lyapunov identity for the supplied comparison law. It does not select the functional or establish the dynamics of a particular carrier. For a sufficiently regular deterministic forcing $\eta$, the right side additionally contains $2\operatorname{Re}\int\overline q\eta$ and need not be nonpositive. White-noise forcing requires a stochastic interpretation and its correction terms; it cannot be substituted into this pathwise chain rule without justification. Different conventions for the complex functional derivative change the mobility factor, not the requirement to declare it.

For symmetric real weights $W_{ij}=W_{ji}$ and identical natural frequency, move to the co-rotating phases $\vartheta_i=\theta_i-\omega t$ and define

$$\begin{equation}
 U(\vartheta)=-\frac12\sum_{i,j}W_{ij}
                  \cos(\vartheta_i-\vartheta_j).
\end{equation} \tag{14.16}$$

Differentiating both appearances of each index gives $\partial_iU=\sum_jW_{ij}\sin(\vartheta_i-\vartheta_j)$. The comparison phase equation is therefore $\dot\vartheta_i=-\partial_iU$, and $\dot U=-\sum_i(\partial_iU)^2\le0$. Unequal frequencies, asymmetric weights or external drive invalidate this particular potential argument. Nonincrease does not force all phases to agree: other stationary configurations may exist. The small-difference linearization and connected-graph consensus proof above describe their stated local and linear settings, not global nonlinear synchronization.

For the order parameter $z=N^{-1}\sum_j e^{i\theta_j}$,

$$\begin{equation}
 |z|^2=\frac1{N^2}\sum_{j,k}\cos(\theta_j-\theta_k),
 \qquad 0\le |z|\le1.
\end{equation} \tag{14.17}$$

Complex-conjugate pairing removes the imaginary terms. Equality $|z|=1$ requires all unit phasors to share one direction; $z=0$ has no preferred mean angle. Under the explicitly chosen null of independent uniform phases, the off-diagonal expectations vanish and $\mathbb E_0|z|^2=1/N$. This calculates a null second moment, not $\mathbb E_0|z|$ or a universal normal distribution for a standardized statistic. A departure from this null does not identify a unique mechanism.



<!-- ATLAS-BEGIN AERA-V14-0004 -->
<figure class="atlas-figure" id="figure-14-7" data-atlas-id="AERA-V14-0004">
<img src="../assets/derived/443ca76796b0647c98642a65a630b6b86683f39d47a382f61d077f5c33d9b4fd.svg" style="width:100%" alt="Complex variation fixes the dissipation factor" />
<figcaption><strong>Figure 14.7. Complex variation fixes the dissipation factor.</strong> For the real dimensionless functional F(a,b)=a²+2b², the source convention gives q=½(∂<sub>a</sub>F+i∂<sub>b</sub>F)=a+2ib. With M=1 and no forcing, ψ̇=−q yields a(t)=e<sup>−t</sup>, b(t)=0.7e<sup>−2t</sup>; the exact derivative is Ḟ=−2(a²+4b²)=−2|q|². The surface trajectory starts at (1,0.7). With the same initial state and deterministic real forcing η=2, a(t)=2−e<sup>−t</sup>, while b(t) is unchanged. Its functional can rise because 2 Re(q̄η) has no fixed nonpositive sign. All paths are smooth finite-dimensional comparisons; boundary conditions would be needed for a field functional, and white noise would require a stochastic interpretation and correction terms. <span class="figure-conditions">Conditions: Real quadratic F and q=δF/δψ̄ with the source factor½; Real nonnegative mobility M=1; Deterministic constant forcing only; no stochastic substitution.</span> <span class="figure-status">Exact deterministic complex-variation convention and Lyapunov identity.</span> <a class="figure-section" href="#section-14-4">§14.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0004 -->



<!-- ATLAS-BEGIN AERA-V14-0009 -->
<figure class="atlas-figure" id="figure-14-8" data-atlas-id="AERA-V14-0009">
<img src="../assets/derived/9f2da1bcdbca71b0079c5ae9461a7adda24cb001ea0d98d68f9b2ce747ccef3e.svg" style="width:100%" alt="The order parameter is the mean of unit phasors" />
<figcaption><strong>Figure 14.8. The order parameter is the mean of unit phasors.</strong> For N=5, compare five equal angles 0.45, the angles (−0.9,−0.45,0,0.45,0.9), and the equally spaced angles 2πj/5. Their mean phasors have magnitudes 1, approximately 0.809 and 0. The thick dark arrow shows the mean where it is nonzero; at zero no preferred mean angle exists. The identity |z|²=N<sup>−2</sup>Σ<sub>jk</sub> cos(θ<sub>j</sub>−θ<sub>k</sub>) is checked for all configurations. Under the additional independent uniform-phase null the off-diagonal expectations vanish, yielding E<sub>0</sub>|z|²=1/N. This second moment is not the mean magnitude, a normality claim or an identification of a carrier or mechanism. <span class="figure-conditions">Conditions: Five real phases and the arithmetic mean of unit complex numbers; All three angle lists are explicit; Independent uniform phases are a separate null hypothesis, not the plotted configurations.</span> <span class="figure-status">Exact phase-order parameter and specified null second moment.</span> <a class="figure-section" href="#section-14-4">§14.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0009 -->



<!-- ATLAS-BEGIN AERA-V14-0010 -->
<figure class="atlas-figure" id="figure-14-9" data-atlas-id="AERA-V14-0010">
<img src="../assets/derived/88779f63373c1b43830b1dbeaf00b7f6410eeac919bd4e615dda135091759ef6.svg" style="width:100%" alt="A decreasing phase potential need not imply agreement" />
<figcaption><strong>Figure 14.9. A decreasing phase potential need not imply agreement.</strong> Take three oscillators with identical natural frequency, move to co-rotating phases and set each undirected edge weight to 1. The potential is U=−cos(ϑ1−ϑ2)−cos(ϑ1−ϑ3)−cos(ϑ2−ϑ3), shown in coordinates (ϑ1−ϑ3,ϑ2−ϑ3). The source gradient law gives ϑ̇=−∇U and U̇=−||∇U||²≤0. Two numerical integrations of this specified smooth ODE decrease toward the aligned minimum U=−3. The exact splay configuration (2π/3,−2π/3,0) is stationary with U=1.5 and z=0. It demonstrates that nonincrease alone does not force all phases to agree, even though this stationary example is unstable. Unequal frequencies, asymmetric weights or external drive invalidate this particular potential derivation. <span class="figure-conditions">Conditions: Three all-to-all oscillators with symmetric unit weights and common frequency; Co-rotating phases and exact supplied potential; Smooth deterministic integrations with tight tolerances; stationary splay checked analytically.</span> <span class="figure-status">Declared symmetric nonlinear phase-gradient system.</span> <a class="figure-section" href="#section-14-4">§14.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0010 -->

### 14.5 Stability, recurrence and the admissible state domain {#section-14-5}

The reaction--diffusion determinant follows from the full linearized reaction--diffusion calculation above, with its admitted boundary eigenmodes. A growing linear mode is a model instability; nonlinear saturation, pattern selection and a physically observed pattern are additional questions. Use the input $\mathrm{OpenEnv}$ introduced before (14.6) in $\dot x=F(x)+G(x,\mathrm{OpenEnv})$. For a control $u$ the alternative form is $\dot x=F(x,u,\mathrm{OpenEnv})$. Prescribed time-dependent inputs generally give a nonautonomous system. An autonomous flow on $x$ requires a well-posed law depending on the state alone, with parameters fixed or feedback specified. In (14.24) the environment has its own state and evolution.

For the Lyapunov argument, take a locally well-posed autonomous ODE in an open neighborhood of an equilibrium $x_*$ in $\mathbb R^n$. Let $V$ be continuously differentiable, $V(x_*)=0$, $V(x)>0$ for $x\ne x_*$ nearby, and $\nabla V\cdot F\le0$. For a small radius $\varepsilon$ whose closed ball lies in that neighborhood, compactness and positivity give $m_\varepsilon=\min_{\|x-x_*\|=\varepsilon}V(x)>0$. Continuity gives a radius $\delta<\varepsilon$ with $V(x)<m_\varepsilon$ for $\|x-x_*\|<\delta$. Along the corresponding solution $V$ cannot increase. A first exit through the $\varepsilon$ sphere would therefore simultaneously have $V\ge m_\varepsilon$ and $V<m_\varepsilon$, a contradiction. With the usual continuation property for solutions retained in a compact subset of the domain, the solution exists for all forward time and remains inside that sphere. This proves local Lyapunov stability under the complete hypotheses. It does not prove attraction; $\dot x=0$ has constant trajectories and nonincreasing positive $V$ without convergence to one chosen equilibrium.

The admissible set $\mathcal V=\{x\in\mathcal X:\mathrm{AdmRule}_a(x)\le0\ \text{for every }a=1,\ldots,m\}$ in (14.6) records simultaneous constraints. Invariance requires an additional argument. A differentiable boundary trajectory necessarily satisfies the appropriate directional constraints; a strictly inward condition can exclude a first outward crossing for a smooth regular boundary. At a tangential or singular boundary, a general viability theorem needs its own tangent-cone and existence hypotheses. No such theorem is inferred for an unspecified constraint family.

Recurrence fraction and exit time remain the separate quantities

$$\begin{equation}
 P_\varepsilon(T)=\frac1T\int_0^T
       \mathbf1_{\{d(x(t),x(0))<\varepsilon\}}\,dt,
 \qquad \tau_A=\inf\{t>0:x(t)\notin A\}.
\end{equation} \tag{14.18}$$

For $T>0$ and a measurable trajectory, $0\le P_\varepsilon(T)\le1$. The empty exit set has $\tau_A=+\infty$. These properties do not identify either diagnostic with memory, native scalar persistence or a conserved identity. The coherence functional $\Gamma[x]=\int w(t)C(\mathcal O(x(t)))\,dt$ requires integrability; if $w\ge0$, $\int w=1$ and $c_-\le C\le c_+$, then direct integration gives $c_-\le\Gamma[x]\le c_+$. Without those hypotheses it is not automatically a normalized coherence score. The Riemannian length construction in §14.3 separately requires charts and an admitted positive metric $g_{ab}$; graph density does not supply those data.



<!-- ATLAS-BEGIN AERA-V14-0005 -->
<figure class="atlas-figure" id="figure-14-10" data-atlas-id="AERA-V14-0005">
<img src="../assets/derived/bb5f6c27fa0b2afe0e83cb82ba7f44e04d5b44d924b367ee151f4bc34d1a1a8f.svg" style="width:100%" alt="A Lyapunov barrier needs an admitted vector field" />
<figcaption><strong>Figure 14.10. A Lyapunov barrier needs an admitted vector field.</strong> Choose the autonomous linear field $F(x_1,x_2)=(-x_1-2x_2,x_1-x_2)$ and $V=x_1^2+2x_2^2$. Direct differentiation gives V̇=−2V. On the Euclidean unit sphere the minimum of V is 1, while every |x|&lt;0.5 satisfies V&lt;0.5. A trajectory beginning there cannot cross the unit sphere while V is nonincreasing. The plotted sublevel V=0.64 visualizes an intermediate barrier, and exact matrix-exponential spirals illustrate the chosen flow. In the separate right comparison C=|x|²−1 defines the same disk for both F=−x and F=x, but their normal derivatives at its boundary are −2 and +2. Thus a constraint declaration does not establish invariance. The source local stability argument also requires local well-posedness and a continuation property, and nonincrease alone does not imply attraction. <span class="figure-conditions">Conditions: C¹ positive quadratic V and a globally well-posed linear ODE; Euclidean unit sphere, δ=0.5 and the stated intermediate sublevel; The right panel compares two different vector fields on one constraint set.</span> <span class="figure-status">Exact local Lyapunov barrier and constraint-direction comparison.</span> <a class="figure-section" href="#section-14-5">§14.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0005 -->

### 14.6 Information, observation and the difference between inference and identity {#section-14-6}

For finite discrete laws, with $0\log0=0$, define $D(p\|q)=\sum_{p_i>0}p_i\log(p_i/q_i)$, assigning $+\infty$ if $q_i=0<p_i$. In the finite case, Jensen's inequality for the convex function $-\log$ gives

$$\begin{equation}
 D(p\|q)\ge-\log\sum_{p_i>0}q_i\ge0.
\end{equation} \tag{14.19}$$

Zero divergence requires a constant ratio on the support and no remaining mass, and hence $p=q$. Taking $p=p_{XY}$ and $q=p_Xp_Y$ proves mutual information is nonnegative, with zero precisely at independence. Conditional mutual information is

$$\begin{equation}
 I(X;Y\mid Z)=\sum_zp(z)
 D\bigl(p_{XY\mid z}\|p_{X\mid z}p_{Y\mid z}\bigr)\ge0.
\end{equation} \tag{14.20}$$

Consequently conditional influence and one-step transfer information are well-defined dependence measures when the stated variables and conditioning history are supplied. This proof does not turn predictive dependence into intervention or establish an ER-mediated communication law. An omitted common cause or inadequate conditioning history can change the interpretation without changing the inequality.

For a second-order homogeneous complex field, Cauchy--Schwarz gives

$$\begin{equation}
 |C_\psi(r)|^2
 =|\mathbb E[\psi(x)\overline{\psi(x+r)}]|^2
 \le \mathbb E|\psi(x)|^2\mathbb E|\psi(x+r)|^2=C_\psi(0)^2.
\end{equation} \tag{14.21}$$

This uses finite second moments and translation-invariant second-order data. The covariance conventions and spectral representation were specified in the scientific-verification discussion. Correlation length and null calibration remain different objects.

The observation comparison is $y_t=h(x_t)+\epsilon_t$, with independently specified noise. If two latent states give the same entire observable law, no estimator using only that law can identify which state generated the data: the estimator's distribution is the same under both states. Equality of one observed value is still weaker. Likewise, an exact reconstruction $\mathcal D\mathcal E(y)=y$ on a declared class implies that $\mathcal E$ is injective there, because equal encodings yield equal reconstructions. If $\mathcal E(y_1)=\mathcal E(y_2)$ for $y_1\ne y_2$, exact recovery of both is impossible. These implications establish an identifiability boundary: a noninjective observation cannot support exact inversion on its entire domain.

The finite conditional classifier maximizes $p(k\mid\varphi(\mathcal O))$ under zero--one loss: choosing $a$ has conditional risk $1-p(a\mid
\varphi(\mathcal O))$. Thus every posterior maximizer minimizes that risk, with ties retained or resolved by a declared rule. This calculation requires a specified law and finite label set. It does not validate the labels, causal interpretation or out-of-sample calibration.



<!-- ATLAS-BEGIN AERA-V14-0006 -->
<figure class="atlas-figure" id="figure-14-11" data-atlas-id="AERA-V14-0006">
<img src="../assets/derived/c06e4aa1c59d395425096afa1e186010c3ee7ee635185776ec346e8ad9f4766f.svg" style="width:100%" alt="Statistical dependence does not fix an intervention law" />
<figcaption><strong>Figure 14.11. Statistical dependence does not fix an intervention law.</strong> Let U be a fair Bernoulli variable and specify the structural equations X=U and Y=U. The observed joint table has probability 1/2 on each diagonal cell, while the product of its marginals is 1/4 in every cell. Comparing the joint law $p_{XY}$ with the product $p_X p_Y$ of its marginal laws gives $D(p_{XY}\Vert p_X p_Y)=I(X;Y)=\log 2$ nats. Conditional on U, both variables are fixed and their conditional joint law equals the product of the conditional marginals, giving I(X;Y|U)=0. In this separately declared structural model, intervening to replace X leaves U and Y unchanged, so both intervention means of Y are 1/2 and Δdo=0. This last conclusion depends on the supplied causal law and cannot be recovered from the observed joint table alone. KL and conditional mutual information retain nonnegativity, with support conventions as in the source. <span class="figure-conditions">Conditions: Fair Bernoulli U with structural assignments X=U and Y=U; Natural logarithms and the source zero-mass conventions; do(X=x) replaces only the equation for X; this is an explicit model assumption.</span> <span class="figure-status">Exact finite divergence, conditional-information and intervention comparison.</span> <a class="figure-section" href="#section-14-6">§14.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0006 -->



<!-- ATLAS-BEGIN AERA-V14-0013 -->
<figure class="atlas-figure" id="figure-14-12" data-atlas-id="AERA-V14-0013">
<img src="../assets/repaired/AERA-V14-0013-r11.svg" style="width:100%" alt="Complex correlation is bounded by its zero-lag value" />
<figcaption><strong>Figure 14.12. Complex correlation is bounded by its zero-lag value.</strong> Use the explicitly chosen dimensionless homogeneous complex covariance C(r)=exp(−|r|/1.5)exp(2.4ir), normalized to C(0)=1. Its real and imaginary components spiral as the lag coordinate increases, while |C(r)|²=exp(−2|r|/1.5) equals 1 at zero lag and is strictly below 1 elsewhere. The three-coordinate curve represents complex covariance and lag, not an additional physical spatial dimension. This kernel is a conventional positive-definite choice; its phase modulation shifts the nonnegative spectrum of the exponential covariance. The source inequality follows from Cauchy–Schwarz plus finite second moments and second-order homogeneity. The chosen scale 1.5 is illustrative and neither estimates an observed correlation length nor identifies the mechanism producing a decay. <span class="figure-conditions">Conditions: Explicit positive-definite homogeneous covariance kernel; Finite second moment C(0)=1; Illustrative dimensionless lag scale and oscillation wavenumber.</span> <span class="figure-status">Exact conventional complex covariance and Cauchy–Schwarz bound.</span> <a class="figure-section" href="#section-14-6">§14.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0013 -->



<!-- ATLAS-BEGIN AERA-V14-0014 -->
<figure class="atlas-figure" id="figure-14-13" data-atlas-id="AERA-V14-0014">
<img src="../assets/derived/6aa4ecb6ca680ebc8351cb9b7c13d1d63c884acddfaeff87d2b1ef727c2af2d2.svg" style="width:100%" alt="A noninjective observation loses exact state identity" />
<figcaption><strong>Figure 14.13. A noninjective observation loses exact state identity.</strong> Specify y=h(x)+ε with h(x)=x² and independent Gaussian noise ε∼N(0,0.2²). The two latent states x=−1 and x=+1 both induce the complete conditional observation law N(1,0.2²). Their different signs therefore cannot be identified by an estimator using only that law; the overlaid densities show equality of distributions, a stronger statement than coincidence of a single sampled observation. The same noninjectivity obstruction applies to exact encoders and decoders: if $E(y_1)=E(y_2)$, then $D E(y_1)=D E(y_2)$, so D E cannot equal the identity for both distinct inputs. No inferred physical carrier, noise calibration or empirical sample is represented. <span class="figure-conditions">Conditions: Specified scalar observation x↦x² and independent Gaussian noise; Two fixed latent states −1 and +1; Encoder/decoder implication applies only on the explicitly admitted exact-recovery class.</span> <span class="figure-status">Exact observational nonidentifiability and recovery obstruction.</span> <a class="figure-section" href="#section-14-6">§14.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0014 -->



<!-- ATLAS-BEGIN AERA-V14-0015 -->
<figure class="atlas-figure" id="figure-14-14" data-atlas-id="AERA-V14-0015">
<img src="../assets/derived/df0447f714468f53bb210fe252bb4c296dd1f0fa7662c30cd8bbe02ee5900457.svg" style="width:100%" alt="A decision threshold follows from its loss and probability law" />
<figcaption><strong>Figure 14.14. A decision threshold follows from its loss and probability law.</strong> Take a binary label with priors $\pi_0=0.6$, $\pi_1=0.4$ and score laws S|0∼N(0,1), S|1∼N(1.5,1). Under zero–one loss, posterior maximization changes to label 1 where $\pi_1 f_1(s)\geq\pi_0 f_0(s)$, giving threshold κ=0.75+log(1.5)/1.5≈1.020. Shaded weighted-density tails show the false-positive and false-negative probabilities. Their sum is the expected unit-cost error. If the false-positive cost becomes 2, the optimal threshold increases to 0.75+log(3)/1.5≈1.482. This displays the source risk-minimization calculation and why a threshold requires stated risks and costs. It does not establish calibrated probabilities, scientifically valid labels or a universal classifier threshold. <span class="figure-conditions">Conditions: Two specified Gaussian conditional score laws and finite labels; Priors sum to one and costs are explicitly declared; Equality at the posterior tie can follow any declared tie rule.</span> <span class="figure-status">Exact posterior decision and threshold-risk comparison.</span> <a class="figure-section" href="#section-14-6">§14.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0015 -->

### 14.7 Memory, filtering and conditional estimates {#section-14-7}

The normalized Markov filter in Equation (14.11) follows from marginalization and Bayes' rule under the stated conditional independence. It is not a general formula for non-Markov hidden dynamics. The denominator is the predictive probability density of the current observation and must be positive and finite on the observation being conditioned upon. The subsequent state update $f(x_t,y_t,u_t)+\eta_t$ and reflective update $\rho_{\rm refl}(x_t,\mathcal E(y_{0:t}))$ require their own admitted domains; they are not interchangeable with a posterior law.

For a bounded measurable signal history and an integrable scalar or operator kernel, with strong measurability and complete normed spaces in the vector case, the finite-memory construction satisfies

$$\begin{equation}
 m(t)=\int_0^{T_m}K_m(\tau)y(t-\tau)\,d\tau,
 \qquad
 \|m(t)\|\le\|K_m\|_{L^1}
           \sup_{0\le\tau\le T_m}\|y(t-\tau)\|.
\end{equation} \tag{14.22}$$

The integral triangle inequality proves the bound. For a scalar averaging window $w\ge0$, $\int_0^{T_i}w=1$, integration retains a constant input and keeps a bounded scalar input between its infimum and supremum on the window. Normalization without nonnegativity does not ensure those bounds. For intervals with finite positive union measure, inclusion proves $0\le |I_1\cap I_2|/|I_1\cup I_2|\le1$; a zero-measure union leaves the ratio undefined. Neither the overlap nor the kernel norm selects a universal physical timescale.

Conditional expectation gives a precise optimality statement. If a real loss $\ell$ is square-integrable and $\mathcal H$ is a sub-$\sigma$-algebra, set $q=\mathbb E[\ell\mid\mathcal H]$. For every square-integrable $\mathcal H$-measurable $a$,

$$\begin{equation}
 \mathbb E[(\ell-a)^2]
 =\mathbb E[(\ell-q)^2]+\mathbb E[(q-a)^2].
\end{equation} \tag{14.23}$$

Expand $\ell-a=(\ell-q)+(q-a)$. The cross term vanishes by the defining property $\mathbb E[\ell-q\mid\mathcal H]=0$ and conditional expectation. Thus $q$ is the mean-square-optimal estimate in that information class, unique up to almost-sure equality. This result concerns a specified random variable and information set, without assigning a mechanism to the information set. The threshold rule $\delta(y)=\mathbf1_{\{s(y)\ge\kappa\}}$ needs its false-positive/negative risks and costs; no universal threshold is established by its existence.



<!-- ATLAS-BEGIN AERA-V14-0012 -->
<figure class="atlas-figure" id="figure-14-15" data-atlas-id="AERA-V14-0012">
<img src="../assets/derived/200413b8640d5bbbc991bc9eff3a2859f959bfd6ce7d346e52fdf12d751fc774.svg" style="width:100%" alt="A normalized positive memory window preserves bounds" />
<figcaption><strong>Figure 14.15. A normalized positive memory window preserves bounds.</strong> Choose the finite scalar kernel w(τ)=e<sup>−τ</sup>/(1−e<sup>−2</sup>) on [0,2] and the bounded signal y(t)=0.65+0.25 sin(πt)+0.10 cos(2πt). Its positive unit-mass convolution is computed by deterministic quadrature and remains between the signal minimum and maximum on the moving history window. The shaded band marks these window extrema and the tinted terminal interval marks the two units of history used at t=4. The general source $L^1$ bound follows from the integral triangle inequality for any integrable scalar or operator kernel; the positivity and normalization here additionally give an average. Separately, the finite intervals $I_{1}$=[0,2] and $I_{2}$=[1,3] have intersection length 1 and union length 3, hence J=1/3. No kernel norm or overlap ratio establishes a universal physical memory time. <span class="figure-conditions">Conditions: Bounded scalar history explicitly given for all needed times; Positive exponential kernel, T=2 and analytic unit normalization; Finite intervals with nonzero union length.</span> <span class="figure-status">Declared finite-history convolution and interval-overlap geometry.</span> <a class="figure-section" href="#section-14-7">§14.7</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0012 -->



The two observable cells determine CondInfo, the information conditioning the mean and restricting measurability.

<!-- ATLAS-BEGIN AERA-V14-0016 -->
<figure class="atlas-figure" id="figure-14-16" data-atlas-id="AERA-V14-0016">
<img src="../assets/derived/6d97fdc6dcff7885d1b9bb30ad4368da8750c8a10d4830b0e25aaed4cf447259.svg" style="width:100%" alt="Conditional expectation is a mean-square projection" />
<figcaption><strong>Figure 14.16. Conditional expectation is a mean-square projection.</strong> On four equally likely outcomes, take ℓ=(0,2,1,5) and let CondInfo distinguish the cells {1,2} and {3,4}. The conditional expectation is q=(1,1,3,3). Choose the CondInfo-measurable comparison a=(0,0,2,2). Direct averaging gives E[(ℓ−q)²]=2.5, E[(q−a)²]=1 and E[(ℓ−a)²]=3.5; the cross term E[(ℓ−q)(q−a)] vanishes. The right triangle represents the two orthogonal directions in the $L^2$ probability inner product, with squared lengths labeled by their expected errors. Thus q minimizes mean-square error within the stated information class, uniquely up to almost-sure equality. The information partition is declared and supplies no physical mechanism. <span class="figure-conditions">Conditions: Four equiprobable outcomes and square-integrable real variables; CondInfo generated by the two explicitly stated partition cells; Triangle records $L^2$ geometry; printed expected errors define its metric.</span> <span class="figure-status">Exact finite L<sup>2</sup> conditional-expectation identity.</span> <a class="figure-section" href="#section-14-7">§14.7</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0016 -->

### 14.8 Entropy, eliminated variables and statistical identifiability {#section-14-8}

Let $\mathrm{OutcomeLaw}$ be a probability distribution on a finite set of $n>1$ outcomes. Then $0\le H(\mathrm{OutcomeLaw})\le\log n$ follows from the nonnegativity of individual $-p\log p$ terms and $D(\mathrm{OutcomeLaw}\|1/n)=\log n-H(\mathrm{OutcomeLaw})\ge0$. Consequently $A_{\rm loc}=H(\mathrm{OutcomeLaw})/\log n$ lies in $[0,1]$ under those hypotheses. The uniform law maximizes this normalized entropy; it does not rank the usefulness of the outcomes. Empty or singleton sets require a different convention rather than division by zero.

The retained state $x$ receives environmental forcing through $\mathrm{EnvLink}$. The environment $e$ receives feedback through $\mathrm{EnvFeed}$. The matrix exponential $e^{Dt}$ propagates the unforced environmental state.

Eliminating one component of a linearly coupled system produces an exact memory term. For constant compatible matrices,

$$\begin{equation}
 \dot x=Ax+\mathrm{EnvLink}\,e,\qquad\dot e=\mathrm{EnvFeed}\,x+De,
 \qquad e(t)=e^{Dt}e(0)+\int_0^t e^{D(t-s)}\mathrm{EnvFeed}\,x(s)\,ds.
\end{equation} \tag{14.24}$$

Differentiation proves the last formula and its initial value. Substitution gives $\dot x=Ax+\mathrm{EnvLink}\,e^{Dt}e(0)+\int_0^t\mathrm{EnvLink}\,e^{D(t-s)}\mathrm{EnvFeed}\,x(s)\,ds$. The initial environment supplies a forcing term. The integral records dependence on past values of the retained state when its kernel acts nontrivially on admissible histories. Even two nonzero coupling blocks can give an identically zero kernel. A closed Markov law for the retained state requires a separate argument. For a ratio of perturbed to baseline performance, a nonzero fixed baseline is essential. If the baseline is positive, the admissible perturbation set contains zero, and the quotient is finite below, its infimum is at most one. Nonnegativity requires nonnegative perturbed performance as an additional assumption; negative baselines do not preserve that interpretation.

The multilevel decomposition $y_{it}=\mu+\alpha_i+\beta_G(t)+\epsilon_{it}$ is not identifiable without constraints: replacing $\mu$ by $\mu+c$ and every $\alpha_i$ by $\alpha_i-c$ preserves all fitted values. Centering constraints, a design and a stochastic model can remove such gauge freedom; the mere presence of a group term proves neither a unique group effect nor an underlying shared mechanism. The finite symmetric-graph consensus proof above and the conditional transfer information therefore retain separate meanings.



<!-- ATLAS-BEGIN AERA-V14-0017 -->
<figure class="atlas-figure" id="figure-14-17" data-atlas-id="AERA-V14-0017">
<img src="../assets/derived/b58e8fc5417de5a651a3ae5cafb72f8fac3fb1ea2b0ea5729aa92b9198173705.svg" style="width:100%" alt="Normalized finite entropy is highest at the uniform law" />
<figcaption><strong>Figure 14.17. Normalized finite entropy is highest at the uniform law.</strong> For three outcomes, parameterize the probability simplex $\pi_1+\pi_2+\pi_3=1$, $\pi_i\geq 0$ in equilateral barycentric coordinates. The surface height is A<sub>loc</sub>=H(OutcomeLaw)/log 3, where $H=-\sum_i\pi_i\log\pi_i$ and 0 log 0 is interpreted as 0. Pure outcome laws at the three vertices have entropy zero, and the uniform law (1/3,1/3,1/3) has normalized entropy one. The source identity D(OutcomeLaw∥1/3)=log 3−H(OutcomeLaw) proves the upper bound, while nonnegative terms give the lower bound. The barycentric coordinates of the base are probabilities; the vertical coordinate is information entropy, not physical depth or a usefulness score. The normalization requires n&gt;1. <span class="figure-conditions">Conditions: Finite three-outcome laws and natural logarithms; 0 log 0 = 0 at the simplex boundary; Barycentric base coordinates, with no empirical or native-identity interpretation.</span> <span class="figure-status">Exact normalized entropy on the three-outcome simplex.</span> <a class="figure-section" href="#section-14-8">§14.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0017 -->



<!-- ATLAS-BEGIN AERA-V14-0018 -->
<figure class="atlas-figure" id="figure-14-18" data-atlas-id="AERA-V14-0018">
<img src="../assets/derived/684b4b542823c220336696b9fff4cab814515abe703e324b2706ef800e94edd9.svg" style="width:100%" alt="Eliminating a coupled environment produces exact memory" />
<figcaption><strong>Figure 14.18. Eliminating a coupled environment produces exact memory.</strong> The retained state $x$ and eliminated environment $e$ have self-evolution blocks $A,D$ respectively and coupling blocks $\mathrm{EnvLink},\mathrm{EnvFeed}$. The panel uses $A=-0.3$, $B=\mathrm{EnvLink}=0.8$, $C=\mathrm{EnvFeed}=-0.6$ and $D=-1.2$. The system is $\dot x=Ax+Be$ and $\dot e=Cx+De$, with $(x(0),e(0))=(1,0.7)$. The plotted full state is $\begin{bmatrix}x(t)\\e(t)\end{bmatrix}=\exp\!\left(t\begin{bmatrix}A&\mathrm{EnvLink}\\\mathrm{EnvFeed}&D\end{bmatrix}\right)\begin{bmatrix}1\\0.7\end{bmatrix}$. Variation of constants gives $e(t)=\exp(Dt)e(0)+\int_0^t\exp(D(t-s))\mathrm{EnvFeed}\,x(s)\,ds$. Substituting it into the first equation leaves initial source $0.56\exp(-1.2t)$ and memory kernel $-0.48\exp(-1.2\tau)$ at lag $\tau$. The dashed curve exp(−0.3t) is explicitly the different model obtained by dropping all coupling; it does not reproduce the exact retained-state law. Eliminating e preserves its feedback through history and does not produce a general autonomous Markov equation for x alone. <span class="figure-conditions">Conditions: Constant compatible scalar coefficients and stated initial data; Full solution evaluated by matrix exponential; Reduced convolution independently verified against that solution.</span> <span class="figure-status">Exact declared linear elimination and reduced memory kernel.</span> <a class="figure-section" href="#section-14-8">§14.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0018 -->



<!-- ATLAS-BEGIN AERA-V14-0019 -->
<figure class="atlas-figure" id="figure-14-19" data-atlas-id="AERA-V14-0019">
<img src="../assets/derived/07ad02409c59260693cf62b6c9cb461896d27f3f068846d369c02a67202598e5.svg" style="width:100%" alt="Equivalent parameter choices can preserve every fitted value" />
<figcaption><strong>Figure 14.19. Equivalent parameter choices can preserve every fitted value.</strong> The response $y_{it}=\mu+\alpha_i+\beta_G(t)+\varepsilon_{it}$ for subject $i$ at observation $t$ combines an intercept, subject effect, group term and residual. For a common shift $c$, hold the group contribution fixed at zero and compare two noise-free fitted subject values 0.8 and 1.2. Every parameter triple $(\mu,\alpha_1,\alpha_2)$=(1+c,−0.2−c,0.2−c) gives those same fitted values. The purple gauge orbit lies in three-dimensional parameter space. The plane $\alpha_1+\alpha_2=0$ intersects it only at c=0, selecting μ=1, α=(−0.2,0.2) as one centered representative. This exact algebraic ambiguity is independent of sampling error. Additional centering constraints, design and stochastic assumptions can remove such freedoms, but the mere presence of a group term neither identifies a unique group effect nor establishes an underlying shared physical mechanism. <span class="figure-conditions">Conditions: Two fitted subject values with zero fixed group contribution; Additive shift c and centering $\alpha_1+\alpha_2=0$; Three plotted axes are model parameters, not latent physical coordinates.</span> <span class="figure-status">Exact multilevel intercept gauge and centering geometry.</span> <a class="figure-section" href="#section-14-8">§14.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0019 -->

### 14.9 Statistical evidence and sensitivity {#section-14-9}

A statistical comparison requires calibrated measurements, explicit alternatives and a predictive test. Write $H_0:\theta\in\Theta_0$ and $H_1:\theta\in\Theta_1$. For two groups with $n_0,n_1>1$, one conventional pooled sample variance is

$$\begin{equation}
 s_p^2=\frac{(n_1-1)s_1^2+(n_0-1)s_0^2}{n_1+n_0-2},
 \qquad d=\frac{\overline y_1-\overline y_0}{s_p},\quad s_p>0.
\end{equation} \tag{14.25}$$

This declares a sample scale; common-population-variance interpretations, sampling uncertainty and physical relevance are additional assumptions. The numerator and denominator have the same units, so $d$ is dimensionless; its sign records the declared subtraction order.

For hypotheses with positive prior probabilities and positive finite marginal likelihoods, Bayes' rule gives

$$\begin{equation}
 \frac{p(H_1\mid y)}{p(H_0\mid y)}
 =\frac{p(y\mid H_1)}{p(y\mid H_0)}
  \frac{p(H_1)}{p(H_0)},\qquad
 p(y\mid H)=\int p(y\mid\theta,H)p(\theta\mid H)\,d\theta.
\end{equation} \tag{14.26}$$

The common evidence denominator cancels. A pointwise likelihood is not this integrated evidence, and an unspecified or improper prior may fail to define the ratio. A positive fit does not eliminate untested alternatives.

Conditionally on a predictor trained independently of an iid test set, with integrable loss and the declared same test population,

$$\begin{equation}
 \mathbb E\!\left[\frac1n\sum_{i=1}^n
        \ell(\widehat f(X_i),Y_i)\,\middle|\,\widehat f\right]
 =\mathbb E[\ell(\widehat f(X),Y)\mid\widehat f].
\end{equation} \tag{14.27}$$

Linearity proves this unbiasedness; reusing test labels to choose the predictor invalidates the conditioning. A different deployment population is a separate generalization question. The intervention contrast $\Delta_{\rm do}=\mathbb E[Y\mid\operatorname{do}(X=x_1)]-
\mathbb E[Y\mid\operatorname{do}(X=x_0)]$ requires intervention-defined laws. Observational correlation does not identify them without causal assumptions.

For $m\ge1$ tests whose null false-rejection probabilities are at most $\alpha/m$, the union bound gives

$$\begin{equation}
 \Pr\{\text{at least one false rejection}\}
 \le\sum_{j\in\mathcal H_0}\Pr\{\text{reject }j\}
 \le |\mathcal H_0|\alpha/m\le\alpha.
\end{equation} \tag{14.28}$$

Independence is not needed for this bound, but valid individual tests are. Adaptive multiplicity and selective reporting require their actual design. Finally, for differentiable positive $Q$ and $\theta_j>0$ with other parameters held fixed,

$$\begin{equation}
 \frac{\partial\log Q}{\partial\log\theta_j}
       =\frac{\theta_j}{Q}\frac{\partial Q}{\partial\theta_j}.
\end{equation} \tag{14.29}$$

This is a local dimensionless sensitivity by the chain rule, not a global robustness bound. Zeros, signs, nondifferentiability and changes of held-fixed parameters require separate treatment.


<!-- ATLAS-BEGIN AERA-V14-0020 -->
<figure class="atlas-figure" id="figure-14-20" data-atlas-id="AERA-V14-0020">
<img src="../assets/derived/af57256ca034e6524fbfaef8ceca2ec5ff8151ffd5bb998f34a7791709f9db19.svg" style="width:100%" alt="A pooled effect size divides a mean difference by its sample scale" />
<figcaption><strong>Figure 14.20. A pooled effect size divides a mean difference by its sample scale.</strong> The demonstration samples are $y_{0}$=(1,2,3,4) and $y_{1}$=(2,3,4,5,6), with $n_{0}$=4 and $n_{1}$=5. Their sample means are 2.5 and 4; unbiased sample variances are 5/3 and 2.5. The conventional pooled variance is 15/7, giving $s_p$≈1.464 and d=(4−2.5)/$s_p$≈1.025. Horizontal bars span one pooled sample standard-deviation scale and the black ticks mark the means. Applying the common positive affine unit conversion y′=10y+7 multiplies both the mean difference and $s_p$ by 10, leaving d unchanged. Its sign still follows the declared group-1 minus group-0 subtraction. No empirical group comparison, population-variance assumption, sampling confidence or physical relevance is inferred. <span class="figure-conditions">Conditions: Two explicit demonstration samples with $n_{0}$,$n_{1}$&gt;1; Unbiased within-sample variances and positive pooled scale; Common positive affine conversion only; negative scaling changes the declared orientation.</span> <span class="figure-status">Exact finite-sample standardized effect and unit invariance.</span> <a class="figure-section" href="#section-14-9">§14.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0020 -->



<!-- ATLAS-BEGIN AERA-V14-0021 -->
<figure class="atlas-figure" id="figure-14-21" data-atlas-id="AERA-V14-0021">
<img src="../assets/derived/65e08529f5e49a8a12f616b17a64ed1efffb079f789d3719187b4675ce27381c.svg" style="width:100%" alt="Model odds use integrated evidence and declared priors" />
<figcaption><strong>Figure 14.21. Model odds use integrated evidence and declared priors.</strong> Let the observation law be Y|θ∼N(θ,1), with H<sub>0</sub> fixing θ=0 and H<sub>1</sub> assigning the proper prior θ∼N(0,4). Integrating under H<sub>1</sub> gives Y|H<sub>1</sub>∼N(0,5), while Y|H<sub>0</sub>∼N(0,1). For the chosen demonstration observation y=2, the Bayes factor is p(y|H<sub>1</sub>)/p(y|H<sub>0</sub>)=e<sup>1.6</sup>/√5≈2.215. With prior P(H<sub>1</sub>)=1/4, posterior odds are approximately 0.738 and posterior probability is approximately 0.425. All prior probabilities and evidences are positive and finite, so the common evidence denominator cancels. The observation is a specified calculation input, not a measurement. A pointwise likelihood is not this marginal evidence, and favorable odds against this one alternative do not eliminate untested alternatives. <span class="figure-conditions">Conditions: Normal likelihood variance one; Point hypothesis H<sub>0</sub> and proper normal prior under H<sub>1</sub>; Declared observation y=2 and prior P(H<sub>1</sub>)=1/4.</span> <span class="figure-status">Exact proper-prior Gaussian marginal evidence and odds.</span> <a class="figure-section" href="#section-14-9">§14.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0021 -->



<!-- ATLAS-BEGIN AERA-V14-0022 -->
<figure class="atlas-figure" id="figure-14-22" data-atlas-id="AERA-V14-0022">
<img src="../assets/derived/928d1cdd7a34ccfbc9bef6d4fa8c45f641a2297c0dcabfa6d691e001683ac8cc.svg" style="width:100%" alt="Independent test losses are unbiased for a fixed predictor" />
<figcaption><strong>Figure 14.22. Independent test losses are unbiased for a fixed predictor.</strong> For a fixed independently trained predictor, choose iid Bernoulli test losses with error probability 0.2 and n=20. The exact test error K/20 has K∼Binomial(20,0.2) and mean 0.2. In the separate reuse comparison, two predictors each have true error 0.2 and their two test-loss counts are specified to be independent. Selecting the predictor with the lower observed test score reports $\min(K_1,K_2)/20$, whose exact distribution is P(min=k)=P(K≥k)²−P(K≥k+1)² and whose mean is about 0.150. The chosen model still has true risk 0.2, illustrating optimism from using test outcomes for selection. This is a fully specified probability calculation, not Monte Carlo data or an empirical estimate. The source unbiasedness needs fixed-predictor conditioning, integrable loss, iid tests and the declared same population. <span class="figure-conditions">Conditions: Twenty iid Bernoulli(0.2) losses for each fixed predictor; The selection comparison additionally assumes independent two-model loss counts; Both candidate predictors have the same true risk; no population shift is imposed.</span> <span class="figure-status">Exact held-out risk expectation and selective-reuse illustration.</span> <a class="figure-section" href="#section-14-9">§14.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0022 -->



<!-- ATLAS-BEGIN AERA-V14-0023 -->
<figure class="atlas-figure" id="figure-14-23" data-atlas-id="AERA-V14-0023">
<img src="../assets/derived/15ab53f834addfd1fa8e527258214686b3be5dee6e4e8bd3fb939d7f7115f269.svg" style="width:100%" alt="The union bound controls multiplicity without independence" />
<figcaption><strong>Figure 14.23. The union bound controls multiplicity without independence.</strong> Set α=0.05. For independent tests with every null true and each rejection probability equal to its nominal level, the unadjusted family-wise false-rejection probability is 1−(1−α)<sup>m</sup>, while using per-test level α/m gives 1−(1−α/m)<sup>m</sup>≤α. These exact independent-case curves display the growth from repeated testing and the adjusted limit. The separate five-test bars have identical marginal false-rejection probability 0.01 but three dependence structures: identical events give union probability 0.01; independent events give 1−0.99<sup>5</sup>≈0.049; disjoint events give 0.05. The upper bound therefore does not need independence. It follows from the union bound over true nulls, provided every individual null false-rejection probability satisfies its assigned level. The plot does not license adaptive multiplicity or selective reporting without their actual designs. <span class="figure-conditions">Conditions: Finite m and calibrated per-null error at most α/m; Independence only for the explicitly labeled calculated curves; Five-test comparison uses valid identical, independent and disjoint event constructions.</span> <span class="figure-status">Exact family-wise error and arbitrary-dependence union bound.</span> <a class="figure-section" href="#section-14-9">§14.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0023 -->



<!-- ATLAS-BEGIN AERA-V14-0024 -->
<figure class="atlas-figure" id="figure-14-24" data-atlas-id="AERA-V14-0024">
<img src="../assets/derived/917ec2699418f546114abd8bc977cd428b942f36a889735cb1c3b4cadada4a69.svg" style="width:100%" alt="Local elasticity and worst-case performance answer different questions" />
<figcaption><strong>Figure 14.24. Local elasticity and worst-case performance answer different questions.</strong> Use the dimensionless positive response Q(θ)=θ/(1+θ) for θ&gt;0 and fixed baseline $\theta_0$=1 with Q(1)=1/2. The source chain rule gives logarithmic sensitivity (θ/Q)Q′=1/(1+θ), equal to 1/2 at the baseline. The left panel shows the exact normalized response and its local tangent. For the declared perturbation interval [1−δ,1+δ], 0≤δ&lt;1, monotonicity gives the exact worst-case ratio 2(1−δ)/(2−δ). This interval includes the baseline, so the infimum is at most one; positivity of Q makes it nonnegative. The right panel compares that infimum with the first-order approximation 1−δ/2 and shows why local elasticity is not a global robustness guarantee. All held-fixed inputs, baseline and perturbation assumptions are specified; no native performance or robustness law is supplied. <span class="figure-conditions">Conditions: Positive differentiable response Q and positive fixed baseline; Perturbation interval includes $\theta_0$ and lies inside θ&gt;0; Only θ varies; all other model ingredients are fixed.</span> <span class="figure-status">Exact local logarithmic sensitivity and finite-interval performance ratio.</span> <a class="figure-section" href="#section-14-9">§14.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V14-0024 -->

