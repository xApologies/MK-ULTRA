# Chapter 14 --- Analytical tools for dynamics and observation {#chapter-14}

Phase dynamics, reduced evolution and physical observation require different mathematical assumptions. The results below make those assumptions explicit: a dissipative functional does not become a Lorentzian action, a reduced memory equation is not automatically Markovian, and a statistical dependence measure is not a causal mechanism. These arguments support the stability and observation calculations in the physical exposition without identifying their local comparison variables with a native field by name alone.

### 14.1 Phase-bearing states and spatial dynamics {#section-14-1}

For a complex phase-bearing field on a specified domain, write

$$\begin{equation}
 \psi_c(x,t)=A_c(x,t)e^{i\theta_c(x,t)},\qquad x\in\Omega_c .
\end{equation} \tag{14.1}$$

Phase requires nonzero amplitude and a declared branch and periodicity. A physical interpretation additionally requires a measured carrier, scale, units and observation map. For real phases, finite and continuum interaction models take the forms

$$\begin{align}
 \dot\theta_i&=\omega_i+\sum_jW_{ij}\sin(\theta_j-\theta_i),\\
 \partial_t\theta(x,t)&=\omega(x)+\int_\Omega K(x,y)
                 \sin(\theta(y,t)-\theta(x,t))\,dy .
\end{align} \tag{14.2}$$

The continuum integral requires an integrable kernel on the stated domain; the finite model requires its graph incidence and coupling units. These are distinct realizations, and neither is identified with ER geometry without a separate correspondence.

A component reaction--diffusion model is

$$\begin{equation}
 \partial_tu_a=D_a\nabla^2u_a+F_a(u_1,\ldots,u_m;\lambda).
\end{equation} \tag{14.3}$$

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

Its complex-variation convention, mobility, functional, noise and boundary conditions must be supplied. The functional is not thereby fixed as a native potential. The open-state model $\dot x=F(x)+G(x,e)$ retains environmental dependence. An admissible constrained domain can be stated as

$$\begin{equation}
 \mathcal V=
 \{x\in\mathcal X:C_a(x)\le0,\ a=1,\ldots,m\}.
\end{equation} \tag{14.6}$$

The inequalities define the domain; forward invariance still requires a dynamical argument. The symbols here denote only this constrained model.

### 14.2 Coherence and graph dynamics {#section-14-2}

For $N\ge1$ real phases,

$$\begin{equation}
 z_c=N^{-1}\sum_{j=1}^Ne^{i\theta_j}=r_ce^{i\Psi_c},\qquad0\le r_c\le1.
\end{equation} \tag{14.7}$$

The triangle inequality proves the bound. Equality at one requires a shared direction; at zero the argument is undetermined. Neither endpoint identifies the underlying physical carrier. The diagnostic $S_c=\|\nabla\theta_c\|$ needs a differentiable phase branch and norm. The two-point function $C_\psi(r)=\langle\psi(x)\overline{\psi(x+r)}\rangle$ retains its stationarity/homogeneity assumptions; decay alone does not identify a mechanism.

For symmetric nonnegative weights on a finite undirected graph, let $D_{ii}=\sum_jW_{ij}$ and $L_W=D-W$. For real $v$,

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

### 14.3 Persistence, memory and inference {#section-14-3}

For the declared flow $\dot x=F(x,u;\lambda)$, distinguish recurrence fraction and exit time:

$$\begin{equation}
 P_\varepsilon(T)=T^{-1}\int_0^T
       \mathbf1_{\{d(x(t),x(0))<\varepsilon\}}dt,\qquad
 \tau_A=\inf\{t>0:x(t)\notin A\}.
\end{equation} \tag{14.10}$$

Require $T>0$, a metric and measurable trajectory; an empty exit set has infinite exit time. Neither quantity is automatically the current persistence set or scalar. Forward invariance is the separate property $x(0)\in A\Rightarrow x(t)\in A$ for admitted $t\ge0$. A local Lyapunov argument requires $V(x_*)=0$, positive definiteness and $\nabla V\cdot F\le0$ in the admitted neighborhood: $V$ cannot increase to cross a sublevel boundary. Asymptotic convergence requires more conditions. The separate coherence functional is $\Gamma_c[x]=\int_{t_0}^{t_1}w(t)C(\mathcal O(x(t)))dt$; weight, observable and integrability are required. A local metric $ds^2=g_{ab}dx^a dx^b$ assumes a suitable differentiable manifold, not merely a dense graph.

With a Markov transition and conditional independence of the observation given the current state, filtering decomposes as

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

### 14.5 Stability, recurrence and the admissible state domain {#section-14-5}

The reaction--diffusion determinant follows from the full linearized reaction--diffusion calculation above, with its admitted boundary eigenmodes. A growing linear mode is a model instability; nonlinear saturation, pattern selection and a physically observed pattern are additional questions. The open-state equations $\dot x=F(x)+G(x,e)$ or $\dot x=F(x,u,e)$ require a specified environment/input before they define a closed autonomous flow on $x$.

For the Lyapunov argument, take a locally well-posed autonomous ODE in an open neighborhood of an equilibrium $x_*$ in $\mathbb R^n$. Let $V$ be continuously differentiable, $V(x_*)=0$, $V(x)>0$ for $x\ne x_*$ nearby, and $\nabla V\cdot F\le0$. For a small radius $\varepsilon$ whose closed ball lies in that neighborhood, compactness and positivity give $m_\varepsilon=\min_{\|x-x_*\|=\varepsilon}V(x)>0$. Continuity gives a radius $\delta<\varepsilon$ with $V(x)<m_\varepsilon$ for $\|x-x_*\|<\delta$. Along the corresponding solution $V$ cannot increase. A first exit through the $\varepsilon$ sphere would therefore simultaneously have $V\ge m_\varepsilon$ and $V<m_\varepsilon$, a contradiction. With the usual continuation property for solutions retained in a compact subset of the domain, the solution exists for all forward time and remains inside that sphere. This proves local Lyapunov stability under the complete hypotheses. It does not prove attraction; $\dot x=0$ has constant trajectories and nonincreasing positive $V$ without convergence to one chosen equilibrium.

The admissible set $\{x:C_a(x)\le0\}$ records constraints, not an invariance proof. A differentiable boundary trajectory necessarily satisfies the appropriate directional constraints; a strictly inward condition can exclude a first outward crossing for a smooth regular boundary. At a tangential or singular boundary, a general viability theorem needs its own tangent-cone and existence hypotheses. No such theorem is inferred for an unspecified constraint family.

Recurrence fraction and exit time remain the separate quantities

$$\begin{equation}
 P_\varepsilon(T)=\frac1T\int_0^T
       \mathbf1_{\{d(x(t),x(0))<\varepsilon\}}\,dt,
 \qquad \tau_A=\inf\{t>0:x(t)\notin A\}.
\end{equation} \tag{14.18}$$

For $T>0$ and a measurable trajectory, $0\le P_\varepsilon(T)\le1$. The empty exit set has $\tau_A=+\infty$. These properties do not identify either diagnostic with memory, native scalar persistence or a conserved identity. The coherence functional $\Gamma[x]=\int w(t)C(\mathcal O(x(t)))\,dt$ requires integrability; if $w\ge0$, $\int w=1$ and $c_-\le C\le c_+$, then direct integration gives $c_-\le\Gamma[x]\le c_+$. Without those hypotheses it is not automatically a normalized coherence score. A geometric distance separately requires charts and an admitted positive metric $g_{ab}$; graph density does not supply those data.

### 14.6 Information, observation and the difference between inference and identity {#section-14-6}

For finite discrete laws, with $0\log0=0$, define $D(p\|q)=\sum_{p_i>0}p_i\log(p_i/q_i)$, assigning $+\infty$ if $q_i=0<p_i$. In the finite case, Jensen's inequality for the convex function $-\log$ gives

$$\begin{equation}
 D(p\|q)\ge-\log\sum_{p_i>0}q_i\ge0.
\end{equation} \tag{14.19}$$

Equality requires proportional ratios on the support and no remaining mass, and hence $p=q$. Taking $p=p_{XY}$ and $q=p_Xp_Y$ proves mutual information is nonnegative, with zero precisely at independence. Conditional mutual information is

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

### 14.7 Memory, filtering and conditional estimates {#section-14-7}

The normalized Markov filter in Equation (14.11) follows from marginalization and Bayes' rule under the stated conditional independence. It is not a general formula for non-Markov hidden dynamics. The denominator is the predictive probability density of the current observation and must be positive and finite on the observation being conditioned upon. The subsequent state update $f(x_t,y_t,u_t)+\eta_t$ and reflective update $\rho_{\rm refl}(x_t,\mathcal E(y_{0:t}))$ require their own admitted domains; they are not interchangeable with a posterior law.

For a bounded signal history and an integrable scalar or operator kernel, the source finite-memory construction satisfies

$$\begin{equation}
 m(t)=\int_0^{T_m}K_m(\tau)y(t-\tau)\,d\tau,
 \qquad
 \|m(t)\|\le\|K_m\|_{L^1}
           \sup_{0\le\tau\le T_m}\|y(t-\tau)\|.
\end{equation} \tag{14.22}$$

The integral triangle inequality proves the bound. For a scalar averaging window $w\ge0$, $\int_0^{T_i}w=1$, integration retains a constant input and keeps a bounded scalar input between its minimum and maximum on the window. Normalization without nonnegativity does not ensure those bounds. For intervals with finite positive union measure, inclusion proves $0\le |I_1\cap I_2|/|I_1\cup I_2|\le1$; a zero-measure union leaves the ratio undefined. Neither the overlap nor the kernel norm selects a universal physical timescale.

Conditional expectation gives a precise optimality statement. If a real loss $\ell$ is square-integrable and $\mathcal H$ is a sub-$\sigma$-algebra, set $q=\mathbb E[\ell\mid\mathcal H]$. For every square-integrable $\mathcal H$-measurable $a$,

$$\begin{equation}
 \mathbb E[(\ell-a)^2]
 =\mathbb E[(\ell-q)^2]+\mathbb E[(q-a)^2].
\end{equation} \tag{14.23}$$

Expand $\ell-a=(\ell-q)+(q-a)$. The cross term vanishes by the defining property $\mathbb E[\ell-q\mid\mathcal H]=0$ and conditional expectation. Thus $q$ is the mean-square-optimal estimate in that information class, unique up to almost-sure equality. This result concerns a specified random variable and information set, without assigning a mechanism to the information set. The threshold rule $\delta(y)=\mathbf1_{\{s(y)\ge\kappa\}}$ needs its false-positive/negative risks and costs; no universal threshold is established by its existence.

### 14.8 Entropy, eliminated variables and statistical identifiability {#section-14-8}

Let $\pi$ be a probability distribution on a finite set of $n>1$ outcomes. Then $0\le H(\pi)\le\log n$ follows from the nonnegativity of individual $-p\log p$ terms and $D(\pi\|1/n)=\log n-H(\pi)\ge0$. Consequently $A_{\rm loc}=H(\pi)/\log n$ lies in $[0,1]$ under those hypotheses. The uniform law maximizes this normalized entropy; it does not rank the usefulness of the outcomes. Empty or singleton sets require a different convention rather than division by zero.

Eliminating one component of a linearly coupled system produces an exact memory term. For constant compatible matrices,

$$\begin{equation}
 \dot x=Ax+Be,\qquad\dot e=Cx+De,
 \qquad e(t)=e^{Dt}e(0)+\int_0^t e^{D(t-s)}Cx(s)\,ds.
\end{equation} \tag{14.24}$$

Differentiation proves the last formula and its initial value. Substitution gives $\dot x=Ax+Be^{Dt}e(0)+\int_0^tBe^{D(t-s)}Cx(s)\,ds$: the effective system remembers the eliminated environment. Off-diagonal coupling produces a reduced memory kernel; it does not establish a Markov equation for the retained variable. For a ratio of perturbed to baseline performance, a nonzero fixed baseline is essential. If the baseline is positive, the admissible perturbation set contains zero, and the quotient is finite below, its infimum is at most one. Nonnegativity requires nonnegative perturbed performance as an additional assumption; negative baselines do not preserve that interpretation.

The multilevel decomposition $y_{it}=\mu+\alpha_i+\beta_G(t)+\epsilon_{it}$ is not identifiable without constraints: replacing $\mu$ by $\mu+c$ and every $\alpha_i$ by $\alpha_i-c$ preserves all fitted values. Centering constraints, a design and a stochastic model can remove such gauge freedom; the mere presence of a group term proves neither a unique group effect or an underlying shared mechanism. The finite symmetric-graph consensus proof above and the conditional transfer information therefore retain separate meanings.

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
