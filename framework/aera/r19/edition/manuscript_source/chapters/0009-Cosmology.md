# Chapter 9 --- Cosmology {#chapter-9}

## 9.1 The current cosmological reduction and its assumptions {#section-9-1}

A homogeneous-isotropic readable metric, homogeneous phase and chromatic fields, and a total-source decomposition define the cosmological reduction. The resulting Friedmann and perturbation equations apply on that admitted domain. They do not imply that every native configuration is homogeneous or isotropic, nor determine a universal microscopic averaging map. The general native metric and source constructions in the unified-gravity treatment remain distinct from this symmetry-restricted realization.

For the derivations in the first sections set $c=1$, use $(-+++)$ and write $\rho$ for energy density. The source's homogeneous fields are $\tau=\tau(t)$ and $\chi_a=\chi_a(t)$, with

$$\begin{equation}
 \rho_{\mathrm{tot}}=\rho_\tau+\rho_\chi+\rho_{ER}+\rho_m,
 \qquad p_{\mathrm{tot}}=p_\tau+p_\chi+p_{ER}+p_m .
\end{equation} \tag{9.1}$$

Each summand must be the specified sector's actual stress readout. A structural quantity is not admitted as a density merely because it shares a symbol. The current coarse-grained target

$$\begin{equation}
 \dot\rho_{ER}^{\mathrm{eff}}=
 \mathcal F(\rho_{ER}^{\mathrm{eff}},\rho_\chi,\rho_\tau,a)
\end{equation} \tag{9.2}$$

names a function whose physical form, units and initial data must still be supplied; it is not an executed ER cosmology.

## 9.2 FLRW curvature and the complete background derivation {#section-9-2}

Let $\gamma_{ij}$ have constant sectional curvature $k$ and

$$\begin{equation}
 ds^2=-dt^2+a(t)^2\gamma_{ij}dx^idx^j,
 \qquad\gamma_{ij}dx^idx^j=\frac{dr^2}{1-kr^2}+r^2d\Omega^2 .
\end{equation} \tag{9.3}$$

Spatial homogeneity and isotropy require six local Killing fields with $\mathcal L_{\xi}\gamma=0$ in the maximally symmetric model; this does not claim exact small-scale uniformity. One may use normalized $k\in\{-1,0,1\}$ with a length-valued $a$, or dimensionless $a$ and length-valued comoving coordinates with $k$ of inverse-length-squared dimension. The combination $k/a^2$ and all physical curvatures are the same after consistent rescaling. The dimensionless choice $a_0=1$ is used for the observational expressions below.

Put $H=\dot a/a$. Direct substitution into the Levi-Civita formula gives

$$\begin{equation}
 \Gamma^0{}_{ij}=a\dot a\gamma_{ij}=Hg_{ij},\quad
 \Gamma^i{}_{0j}=H\delta^i_j,\quad
 \Gamma^i{}_{jk}={}^{(\gamma)}\Gamma^i{}_{jk},
 \quad\Gamma^0{}_{00}=\Gamma^i{}_{00}=0.
\end{equation} \tag{9.4}$$

Contracting the curvature with the convention of the unified-gravity treatment yields

$$\begin{align}
 R_{00}&=-3(\dot H+H^2),&R_{0i}&=0,\\
 R_{ij}&=(\dot H+3H^2+2k/a^2)g_{ij},&
 R&=6(\dot H+2H^2+k/a^2),\\
 G_{00}&=3(H^2+k/a^2),&
 G_{ij}&=-(2\dot H+3H^2+k/a^2)g_{ij}.
\end{align} \tag{9.5}$$

The intrinsic spatial scalar curvature is ${}^{(3)}R=6k/a^2$; it is not the four-dimensional scalar $R$.

With comoving $u^\mu=(1,0,0,0)$ and $T_{\mu\nu}=(\rho+p)u_\mu u_\nu+pg_{\mu\nu}$, the $00$ and spatial Einstein equations are

$$\begin{align}
 H^2+\frac{k}{a^2}&=\frac{8\pi G_N}{3}\rho+\frac\Lambda3,
 \\
 2\dot H+3H^2+\frac{k}{a^2}&=-8\pi G_Np+\Lambda.
\end{align} \tag{9.6}$$

Subtracting three times the first expression gives

$$\begin{equation}
 \dot H=-4\pi G_N(\rho+p)+\frac{k}{a^2},\qquad
 \frac{\ddot a}{a}=-\frac{4\pi G_N}{3}(\rho+3p)+\frac\Lambda3.
\end{equation} \tag{9.7}$$

These subtractions do not divide by $H$ and remain meaningful at a regular turning point. The temporal conservation component is

$$\begin{equation}
 \nabla_\mu T^{\mu0}=
 \dot\rho+3H\rho+3Hp=0.
\end{equation} \tag{9.8}$$

Here the first $3H$ term comes from $\Gamma^\mu{}_{\mu0}$ and the pressure term from $\Gamma^0{}_{ij}T^{ij}$. Differentiating the constraint and using conservation reproduces the acceleration equation where $H\ne0$; at $H=0$ the spatial equation, not division by zero, supplies the missing information.

The adopted system uses precisely this reduction with its total sectors and no separate $\Lambda$ term. The vacuum contribution may instead be included in $\rho,p$ as in Chapter (152); it must not be counted twice. A correction written as

$$\begin{equation}
 H^2+k/a^2=\frac{8\pi G_N}{3}\rho+\frac\Lambda3+
             \Delta_F[a,\rho,p;\Theta]
\end{equation} \tag{9.9}$$

is only a parameterized slot until the action, reduction and compatibility with conservation define $\Delta_F$. Naming an effective density $3\Delta_F/(8\pi G_N)$ does not construct its pressure or dynamics.

### 9.3 Separate and interacting sectors {#section-9-3}

If $p_A=w_A\rho_A$ with constant $w_A$ and the sector is separately conserved with positive density, dividing its continuity equation gives

$$\begin{equation}
 \frac{d\ln\rho_A}{d\ln a}=-3(1+w_A),\qquad
 \rho_A(a)=\rho_{A0}(a/a_0)^{-3(1+w_A)}.
\end{equation} \tag{9.10}$$

Thus dust, radiation and constant vacuum scale as $a^{-3},a^{-4},1$. For an interacting decomposition,

$$\begin{equation}
 \dot\rho_A+3H(\rho_A+p_A)=Q_A,
 \qquad\sum_AQ_A=0 .
\end{equation} \tag{9.11}$$

Summing proves total conservation but not separate conservation. An interaction kernel must establish its $Q_A$ and partner sectors; one cannot keep the separate power laws after adding arbitrary exchange.

At an epoch with $H\ne0$, define

$$\begin{equation}
 \Omega_A=\frac{8\pi G_N\rho_A}{3H^2},\quad
 \Omega_\Lambda=\frac\Lambda{3H^2},\quad
 \Omega_k=-\frac{k}{a^2H^2},\qquad
 \sum_A\Omega_A+\Omega_\Lambda+\Omega_k=1.
\end{equation} \tag{9.12}$$

An additional native term is allowed only when its source is separately defined; an unfilled density slot has no inferred value. The deceleration and conformal variables are

$$\begin{equation}
 q_{\mathrm{dec}}=-\frac{\ddot a}{aH^2},\qquad
 d\eta=dt/a,\qquad\mathcal H_{\mathrm{conf}}=a'/a=aH .
\end{equation} \tag{9.13}$$

This $\mathcal H_{\mathrm{conf}}$ is conformal expansion, not a Helicon. For flat single-fluid expansion with $\Lambda=0$, $w>-1$ and positive density, separation of the Friedmann equation yields $a\propto(t-t_B)^{2/[3(1+w)]}$. The radiation and dust powers are $1/2$ and $2/3$. A positive constant vacuum instead gives $a\propto e^{Ht}$ with $H^2=\Lambda/3$ when represented geometrically. These explicit backgrounds are conditional Einstein solutions, not native initial-condition selections.

## 9.4 Redshift, distances and causal boundaries {#section-9-4}

For comoving emitters and receivers in the admitted metric, photon frequency scales as $a^{-1}$, giving $1+z=a_0/a$. Restore $c$ and set $a_0=1$. Radial null propagation obeys $d\chi=c\,dt/a$, where the constant-curvature spatial metric is $d\chi^2+S_k(\chi)^2d\Omega^2$ and

$$\begin{equation}
 S_k(\chi)=
 \begin{cases}
  \sin(\sqrt{k}\chi)/\sqrt{k},&k>0,\\
  \chi,&k=0,\\
  \sinh(\sqrt{-k}\chi)/\sqrt{-k},&k<0.
 \end{cases}
\end{equation} \tag{9.14}$$

Since $dt/dz=-1/[(1+z)H(z)]$,

$$\begin{equation}
 D_C(z)=c\int_0^z\frac{dz'}{H(z')},\quad
 D_M=S_k(D_C),\quad D_A=\frac{D_M}{1+z},\quad
 D_L=(1+z)D_M .
\end{equation} \tag{9.15}$$

The angular distance follows from transverse proper size at emission. For conserved photons on null geodesics, energy redshift and arrival-time dilation supply two factors of $1+z$ in the flux, giving the displayed luminosity distance and $D_L=(1+z)^2D_A$. Absorption or a different propagation law would require revising these assumptions.

The particle and event integrals are

$$\begin{equation}
 \chi_p(t)=c\int_{t_i}^{t}\frac{dt'}{a(t')},\quad
 \chi_e(t)=c\int_t^{t_f}\frac{dt'}{a(t')},\qquad
 D_p=a\chi_p,\quad D_e=a\chi_e .
\end{equation} \tag{9.16}$$

They exist as finite radii only when the relevant improper integrals converge. For $a\propto t^p$ on $t>0$, the particle integral from zero is finite for $p<1$, while the event integral to infinity is finite for $p>1$. At $p=1$ the logarithm diverges at either respective end. These facts already show why the instantaneous Hubble radius $c/H$ is not a universal causal horizon.

For areal radius $R=ar$, the two-dimensional normal metric gives

$$\begin{equation}
 g^{ab}\partial_aR\partial_bR
   =1-(H^2/c^2+k/a^2)R^2.
\end{equation} \tag{9.17}$$

The marginal apparent radius is therefore $R_A=c/\sqrt{H^2+kc^2/a^2}$ when the denominator is positive. A particle horizon, this marginal surface, a global event horizon and a black-hole horizon are distinct. A finite coherent-shell endpoint without a known continuation does not establish its full future event horizon.

## 9.5 Bounces and the distinction from shell dissolution {#section-9-5}

Return to $c=1$. A nondegenerate smooth local minimum obeys

$$\begin{equation}
 a_b>0,\quad H_b=0,\quad\dot H_b>0,
 \qquad
 a(t)=a_b\left[1+\frac12\dot H_b(t-t_b)^2+
                              O((t-t_b)^3)\right].
\end{equation} \tag{9.18}$$

Continuity then gives a contracting branch just before and expanding branch just after the minimum. A degenerate higher-order minimum needs a different test. Neither case is the expanding-shell dissolution of Chapter (152).

In Einstein-FLRW the source conditions at a nondegenerate bounce are

$$\begin{equation}
 \frac{k}{a_b^2}=\frac{8\pi G_N}{3}\rho_b+\frac\Lambda3,
 \qquad
 -\frac{4\pi G_N}{3}(\rho_b+3p_b)+\frac\Lambda3>0 .
\end{equation} \tag{9.19}$$

For $k=0=\Lambda$ these imply $\rho_b=0$ and $\rho_b+p_b<0$. Thus ordinary positive-density matter alone cannot produce that flat bounce. Curvature, a cosmological term or a genuinely different effective dynamics changes the condition, not by relabelling the same source.

For a geodesic, hypersurface-orthogonal unit timelike congruence, Raychaudhuri gives

$$\begin{equation}
 \dot\theta=-\frac13\theta^2-\sigma_{\mu\nu}\sigma^{\mu\nu}
                                  -R_{\mu\nu}u^\mu u^\nu .
\end{equation} \tag{9.20}$$

For an accelerated congruence the acceleration-divergence term must be restored; hypersurface orthogonality alone does not remove it. In the comoving FLRW congruence $\sigma=0$, $\theta=3H$ and the previous $R_{00}$ verify this identity. Defocusing requires the relevant source or curvature sign, not just the word bounce.

### 9.6 An explicitly separate modified illustration {#section-9-6}

The historical illustrative constraint is

$$\begin{equation}
 H^2=\frac{8\pi G_N}{3}\rho(1-\rho/\rho_c)-\frac{k}{a^2}.
\end{equation} \tag{9.21}$$

It is not assigned as a native law without an action, reduction and critical-density definition. Its consequences can nevertheless be calculated conditionally. For $k=0$, $\rho_c>0$, constant $w>-1$ and the usual separate continuity equation, choose $t_b=0$ and put

$$\begin{equation}
 A_b=6\pi G_N\rho_c(1+w)^2,\quad
 \rho(t)=\frac{\rho_c}{1+A_bt^2},\quad
 a(t)=a_b(1+A_bt^2)^{1/[3(1+w)]} .
\end{equation} \tag{9.22}$$

Differentiation gives $H=2A_bt/[3(1+w)(1+A_bt^2)]$. Substitution verifies both continuity and the modified constraint; its minimum has $\dot H_b=4\pi G_N\rho_c(1+w)>0$. This is a solved example of the displayed modified model, not a proof that the native framework selects it.

Finiteness of $R$, $R_{\mu\nu}R^{\mu\nu}$ and $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$ is a necessary local regularity check, not a global geodesic-completeness theorem. In FLRW, letting $A=\ddot a/a$ and $B=H^2+k/a^2$, the combinations are

$$\begin{equation}
 R=6(A+B),\quad R_{\mu\nu}R^{\mu\nu}=12(A^2+AB+B^2),
 \quad R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=12(A^2+B^2).
\end{equation} \tag{9.23}$$

They are finite at the explicit smooth example's bounce. Stability, global extensions and a mode-transfer map $(\mathcal R_k,S_k,h_k)_-\mapsto(\mathcal R_k,S_k,h_k)_+$ are additional questions. A generalized entropy budget $\Delta S_m+\Delta S_H+\Delta S_{\mathrm{native}}\ge0$ needs an actual definition of the native term and compatible domains. Candidate changes in scalar/tensor spectra, non-Gaussianity or low multipoles remain uncomputed targets until those data are supplied.

## 9.7 Perturbation dynamics and structure formation {#section-9-7}

Current Module11 writes

$$\begin{align}
 \tau&=\tau_0(t)+\delta\tau(t,\mathbf x),&
 \chi_a&=\chi_{a,0}(t)+\delta\chi_a(t,\mathbf x),\\
 g_{\mu\nu}&=\bar g_{\mu\nu}+h_{\mu\nu},&
 \delta G_{\mu\nu}&=8\pi G_N
       (\delta T^{(\tau)}_{\mu\nu}+\delta T^{(\chi)}_{\mu\nu}
                                      +\delta T^{(ER)}_{\mu\nu}).
\end{align} \tag{9.24}$$

Perturbations of the phase--chromatic sector follow from the selected complete action and its background, with potential $W_\tau$ as defined in the retained coupled-scalar treatment. They include the interaction and field-dependent kinetic terms. Additional matter, ER contributions or a cosmological term require their corresponding variations in the field residual. A source map and its boundary data remain required for a physical instance.

### 9.8 The pressureless subhorizon system and its derivation {#section-9-8}

On a specified weak-field, pressureless, subhorizon Einstein regime, write $\rho=\bar\rho(1+\delta)$ and peculiar velocity $\mathbf v$. In comoving coordinates the linear equations are

$$\begin{equation}
 \dot\delta+\frac1a\nabla\cdot\mathbf v=0,\qquad
 \dot{\mathbf v}+H\mathbf v=-\frac1a\nabla\Phi_N,\qquad
 \nabla^2\Phi_N=4\pi G_Na^2\bar\rho\delta .
\end{equation} \tag{9.25}$$

Differentiating the first equation and eliminating velocity gives

$$\begin{align}
 \ddot\delta
 &=-\frac1a\nabla\cdot\dot{\mathbf v}
                   +\frac Ha\nabla\cdot\mathbf v\\
 &=\frac{2H}{a}\nabla\cdot\mathbf v+
                        \frac1{a^2}\nabla^2\Phi_N,
\end{align} \tag{9.26}$$

hence

$$\begin{equation}
 \ddot\delta+2H\dot\delta-4\pi G_N\bar\rho\delta=0.
\end{equation} \tag{9.27}$$

In the flat dust background $H=2/(3t)$ and $\bar\rho=1/(6\pi G_Nt^2)$, substitution of $\delta=t^p$ gives $p(p-1)+(4/3)p-2/3=0$, with roots $2/3$ and $-1$. The growing solution is proportional to $a$, the decaying one to $t^{-1}$. This exact limiting check is not nonlinear halo formation.

For an initial growing-mode normalization one may write $\delta_{\mathbf k}(a)=D(a)\delta_{\mathbf k}(a_i)$ with $D(a_i)=1$. Scale-dependent pressure, anisotropic stress, modified gravity or native forces can require $D(a,k)$ and additional equations. In terms of $N=\ln a$, the same pressureless growth equation becomes

$$\begin{equation}
 D_{NN}+(2+\dot H/H^2)D_N-\frac32\Omega_mD=0,
 \qquad f=\frac{d\ln D}{d\ln a}.
\end{equation} \tag{9.28}$$

It requires $H\ne0$ and $D>0$ for the logarithmic variables. It is not applied through a bounce by division by vanishing $H$.

### 9.9 Spectra, collapse statistics and galactic observables {#section-9-9}

Use the Fourier convention and statistically homogeneous two-point law

$$\begin{align}
 \delta(\mathbf x)&=\int\frac{d^3k}{(2\pi)^3}
                       \delta_{\mathbf k}e^{i\mathbf k\cdot\mathbf x},\\
 \langle\delta_{\mathbf k}\delta_{\mathbf k'}\rangle
   &=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P_\delta(k).
\end{align} \tag{9.29}$$

For a real field $\delta_{-\mathbf k}=\delta_{\mathbf k}^*$. Isotropy further reduces the spectrum to dependence on $|\mathbf k|$. If an admitted real transfer factor $T(k)$ and real scale-independent growth $D(a)$ relate the same chosen initial density variable to the final one,

$$\begin{equation}
 P_\delta(k,a)=D(a)^2T(k)^2P_{\mathrm{init}}(k),\qquad
 \sigma_R^2=\int_0^\infty\frac{dk}{2\pi^2}k^2P_\delta(k)
                                                |W(kR)|^2.
\end{equation} \tag{9.30}$$

The variance follows by convolving with the window, inserting the Fourier expansion and contracting the two modes. An initial curvature spectrum requires its additional transfer normalization; it is not silently the same $P_{\mathrm{init}}$.

A spherical-collapse model may define a threshold $\delta_L(a_{\mathrm{coll}})=\delta_c$ and a mass-function convention

$$\begin{equation}
 \frac{dn}{dM}=\frac{\bar\rho}{M}f_{\mathrm{mult}}(\nu)
            \left|\frac{d\ln\sigma^{-1}}{dM}\right|,
 \qquad\nu=\frac{\delta_c}{\sigma(M)} .
\end{equation} \tag{9.31}$$

This equation defines the displayed multiplicity convention; the function and threshold need derivation or calibration for the chosen background. The native collapse operators are not thereby assigned this threshold. For an axisymmetric Newtonian potential the radial force equation for a circular orbit yields $v_c^2(r)=r\partial_r\Phi_N(r,0)$. A real surface density can be expanded as

$$\begin{equation}
 \Sigma(r,\phi,t)=\Sigma_0(r)+
   \sum_{m\ge1}\left[\Sigma_m(r,t)e^{im\phi}
                    +\overline{\Sigma_m(r,t)}e^{-im\phi}\right] .
\end{equation} \tag{9.32}$$

The conjugate terms state explicitly the reality condition implicit in the historical complex-mode notation. Pattern speed, mode dynamics, stability and ER corrections to the potential are additional data.

A cosmological native realization must supply the perturbative source map from $(\delta\tau,\delta\chi_a,\delta\mathcal N)$ to density, pressure, anisotropic stress and the two metric potentials. Current general source closure is preserved, but a specified homogeneous state, its correlations, averaging and perturbation dynamics are still needed for a numerical cosmic spectrum. The existence of collapse or chromatic constructions does not by itself select such a cosmological instance.

## 9.10 Observable definitions and a complete inference contract {#section-9-10}

Distances in Equation (9.15) produce the distance modulus and the commonly compressed BAO distance

$$\begin{equation}
 \mu=5\log_{10}(D_L/10\,\mathrm{pc}),\qquad
 D_H=c/H,\qquad D_V=[zD_M^2D_H]^{1/3} .
\end{equation} \tag{9.33}$$

Modern measurements can instead retain $D_M$ and $D_H$ separately. BAO comparison also needs a consistently computed sound horizon; a background $H(z)$ alone does not supply the baryon-photon physics. For temperature fluctuations expanded in spherical harmonics, statistical isotropy gives

$$\begin{equation}
 \langle a_{\ell m}a_{\ell'm'}^*\rangle
           =C_\ell\delta_{\ell\ell'}\delta_{mm'} .
\end{equation} \tag{9.34}$$

This defines the angular spectrum, not the Einstein--Boltzmann transfer functions required to predict it. The conventional present-day $\sigma_8$ is $\sigma_R$ at $R=8h_{100}^{-1}$ Mpc, where $h_{100}=H_0/(100\ \mathrm{km\,s^{-1}\,Mpc^{-1}})$. This $h_{100}$ is not a metric perturbation. Redshift-space analyses probe combinations such as $f\sigma_8$ under their bias and velocity model.

In a specified spatially flat, small-angle Born weak-lensing approximation,

$$\begin{equation}
 \kappa_{\mathrm{lens}}(\boldsymbol\theta)
   =\int_0^{\chi_s}d\chi\,W_\kappa(\chi)
                  \delta(\chi\boldsymbol\theta,\chi).
\end{equation} \tag{9.35}$$

Geometry, source distribution, gravitational coupling and approximations belong in $W_\kappa$; this notation does not set a new native kernel. The lensing convergence is not the source coupling $\kappa_G$.

For data $d$, mean prediction $m(\vartheta)$ and a positive-definite Gaussian covariance $C$, the full likelihood is

$$\begin{equation}
 -2\ln\mathcal L=(d-m)^TC^{-1}(d-m)+\ln\det C+n\ln(2\pi).
\end{equation} \tag{9.36}$$

The last two terms are constant only when $C$ and the data dimension are parameter independent. With fixed $C$, differentiating and taking the model expectation gives the Fisher matrix

$$\begin{equation}
 F_{ij}=-\langle\partial_i\partial_j\ln\mathcal L\rangle
       =(\partial_im)^TC^{-1}(\partial_jm).
\end{equation} \tag{9.37}$$

This local sensitivity is not the quantum SLD metric by notation, and does not replace a complete posterior

$$\begin{equation}
 p(\vartheta\mid d)=
 \frac{\mathcal L(d\mid\vartheta)\pi(\vartheta)}
      {\int\mathcal L(d\mid\vartheta)\pi(\vartheta)\,d\vartheta}.
\end{equation} \tag{9.38}$$

The parameter record may include $(H_0,\Omega_m,\Omega_b,\Omega_k,w_0,w_a,A_s,n_s,
\tau_{\mathrm{re}},\vartheta_{\mathrm{native}})$, but every native entry needs its definition, units, prior, forward effect and degeneracies. Chapter (152) gives an exact background degeneracy; unidentifiable parameter labels do not become measured quantities. Survey-specific selection, covariance and nuisance treatment belong to the verification program in the scientific-verification discussion. No observations are fitted here.

## 9.11 Cycle lineage, memory and the conditional return architecture {#section-9-11}

Cycle dynamics must keep the background, fields, network, inherited data and entropy distinct. One state description is

$$\begin{equation}
 \mathcal C_n=(a_n,H_n,\Phi_n,\mathcal N_n,\mathcal I_n,S_n),\quad
 \mathcal U_n(t_2,t_1):\mathcal C_n(t_1)\to\mathcal C_n(t_2),\quad
 \mathcal B_n:\mathcal C_n^{\mathrm{end}}\to
                         \mathcal C_{n+1}^{\mathrm{begin}} .
\end{equation} \tag{9.39}$$

The tuple defines state variables; the arrows additionally require actual dynamics. The Dark Energy discussion gives an actual conditional partial-return architecture; it does not prove every cross-cycle arrow is total or invertible. Candidate invariants would require a defined $\mathcal J$ and controlled error in $\mathcal J(\mathcal C_{n+1})=\mathcal J(\mathcal C_n)+\epsilon_n$. A probabilistic alternative would require a normalized kernel $\int K_n(I'\mid I)\,dI'=1$ and a declared measure.

A genuinely periodic complete thermodynamic state has $S_{n+1}=S_n$. A closed dissipative coarse-grained accounting can instead have $S_{n+1}\ge S_n$. Entropy reset, export or a changed coarse-graining must be stated explicitly; expansion itself does not prove the sign of $dS_{\mathrm{cg}}/dt$. An attractor assertion requires a state space, metric, flow, basin and an actual limit

$$\begin{equation}
 x_0\in U\ \Longrightarrow\
 \operatorname{dist}(\varphi_t(x_0),\mathcal W)\longrightarrow0
\end{equation} \tag{9.40}$$

in its specified time regime. Neither the White-State title nor the still-held Hamiltonian interface supplies that theorem.

For a graph $\mathcal G_{\mathrm{cos}}=(V,E,w,\ell)$ and a partition into cells, ordinary weighted coarse-graining is

$$\begin{equation}
 W^{(L)}_{AB}=\sum_{i\in A,j\in B}w_{ij} .
\end{equation} \tag{9.41}$$

The formula is not a native scale law unless its normalization and readout are fixed. A reconfiguration $\mathcal G^{(n+1)}=\mathfrak R_n(\mathcal G^{(n)},\zeta_n)$, a White-State seed map $\mathcal N_{\mathcal W}(W,\Xi)$ and a phase-alignment implication for $\rho+3p$ remain separate demanded constructions. Stellar and galactic formation requires its own dynamics. Cosmic censorship remains a conjecture about appropriate generic initial data and hidden singular regions, not a proof of a cosmological cycle.

### 9.12 Memory diagnostics with specified carriers {#section-9-12}

For an actual state/noise model, one can define $x_{n+1}=\mathcal T_n(x_n,\eta_n)$. If the carrier is quantum, a separately justified CPTP channel gives $\rho_{n+1}=\mathcal E_n(\rho_n)$, with fidelity $F_n=F(\rho_n,\mathcal R_n(\rho_{n+1}))$ for a specified decoder. A fixed state $\mathcal T(x_*)=x_*$ does not alone prove stability, uniqueness or a finite basin. Classical correlation retention can use

$$\begin{equation}
 C(k)=\langle O_nO_{n+k}\rangle-
              \langle O_n\rangle\langle O_{n+k}\rangle,
 \qquad C(k)=C(0)e^{-k/\tau_{\mathrm{mem}}}
\end{equation} \tag{9.42}$$

only if that exponential model and cycle-count unit are admitted. A causal linear-response example is

$$\begin{equation}
 y(t)=\int_{-\infty}^{t}K(t-s)x(s)\,ds,
\end{equation} \tag{9.43}$$

requiring convergence, units, a causal kernel and a realization. A phase coherence statistic $re^{i\Phi}=N^{-1}\sum_je^{i\phi_j}$ is bounded by $r\le1$, but synchronization is not recoverable storage without an encoding/readout. Entropy balance $\partial_\mu J_S^\mu=\sigma_S\ge0$ likewise presupposes the current and coarse-graining, with covariant form on curved backgrounds.

The source-specific gaps are the actual cycle-memory channel, ER-assistance resource/error model, synchronization law, White-State imprint carrier, retention bound and readout. Existing memory-effect evidence is not transferred automatically to every related title. The conditional native return in the Dark Energy discussion and the exact finite-channel tests in the quantum-gravity treatment show what can already be proved and what extra input a physical cosmological memory claim still needs.

## 9.13 Redshift transport and background solution details {#section-9-13}

The distance construction uses a frequency law that follows directly from the admitted metric. Let $k^\mu=dx^\mu/d\lambda$ be an affinely parameterized future null geodesic, and use $c=1$ in this calculation. The null constraint and temporal geodesic equation are

$$a^2\gamma_{ij}k^ik^j=(k^0)^2,\qquad
 \frac{dk^0}{d\lambda}+a\dot a\gamma_{ij}k^ik^j=0. \tag{9.44}$$

For comoving observers $u=\partial_t$, frequency is proportional to $-u\cdot k=k^0>0$. Dividing the second relation by $dt/d\lambda=k^0$ gives $dk^0/dt=-Hk^0$. Integration yields $ak^0=\mathrm{constant}$ and therefore $\omega_{\rm emit}/\omega_{\rm receive}=a_0/a_{\rm emit}$. This proves the redshift relation under geodesic propagation; it does not apply unchanged to absorption, noncomoving Doppler factors or an altered propagation law. At a fixed emitter, two neighboring null pulses satisfy

$$\int_{t_e}^{t_o}\frac{dt}{a(t)}=\chi_e,\qquad
 \frac{\delta t_o}{a_o}=\frac{\delta t_e}{a_e}. \tag{9.45}$$

Together with photon energy redshift this gives the two flux factors in the luminosity-distance argument, without identifying angular distance and luminosity distance.

The single-fluid solutions also follow without a hidden choice of time origin. For $k=\Lambda=0$, $a>0$, $w>-1$ and positive reference density, set $s=3(1+w)/2>0$ and $C=(8\pi G_N\rho_0a_0^{2s}/3)^{1/2}$. Continuity and the expanding Friedmann branch give

$$\dot a=Ca^{1-s},\qquad
 \frac{d(a^s)}{dt}=sC,\qquad
 a(t)=[sC(t-t_B)]^{1/s}\quad(t>t_B). \tag{9.46}$$

Thus the claimed radiation and dust powers follow by substitution. For $w=-1$, the continuity equation gives constant density and the positive branch instead solves $\dot a=H_\Lambda a$, giving $a=a_*e^{H_\Lambda(t-t_*)}$. The integration constant is initial data; the native source does not select it merely by supplying the reduction.

## 9.14 The full spectrum-to-variance contraction {#section-9-14}

Let a normalized real spatial smoothing window have Fourier transform $W_R(\mathbf k)$, with $W_R(-\mathbf k)=\overline{W_R(\mathbf k)}$. For a statistically homogeneous zero-mean real field, define

$$\delta_R(\mathbf x)=\int\frac{d^3k}{(2\pi)^3}
 W_R(\mathbf k)\delta_{\mathbf k}e^{i\mathbf k\cdot\mathbf x}. \tag{9.47}$$

Under the integrability conditions allowing the covariance integrals,

$$\begin{align}
 \langle\delta_R(\mathbf x)^2\rangle
 &=\int\frac{d^3k\,d^3q}{(2\pi)^6}
  W_R(\mathbf k)W_R(\mathbf q)e^{i(\mathbf k+\mathbf q)\cdot\mathbf x}
  (2\pi)^3\delta_D(\mathbf k+\mathbf q)P(\mathbf k)\\
 &=\int\frac{d^3k}{(2\pi)^3}|W_R(\mathbf k)|^2P(\mathbf k).
\end{align} \tag{9.48}$$

For an isotropic spectrum and radial window, integration over the solid angle gives the factor $4\pi/(2\pi)^3=1/(2\pi^2)$ in the displayed $\sigma_R^2$ integral. The formula also shows why a nonnegative spectrum and a squared window produce a nonnegative variance, and why a divergent integral does not define a finite collapse statistic. If $\delta_{\mathbf k}(a)=D(a)T(k)\delta_{\mathbf k}^{\rm init}$, contraction of the two amplitudes gives $D^2|T|^2P_{\rm init}$ for real $D$; the source's $T^2$ notation uses a real transfer factor. No initial curvature variable is substituted without its additional transfer normalization.

## 9.15 Cosmological definitions and their domains {#section-9-15}

Background realization, a bounce, recurrence, perturbation growth, observational response and memory are distinct parts of a cosmological model. A shared parameter symbol cannot identify their state spaces or transition maps. In particular, topology data must not be used as a transition operator without an actual map.

A bounce model can carry candidate data $\mathfrak W_b=(\tau_b,\chi_b,\rho_{{\rm ER},b},\mathcal N_b,\mathcal C_b)$ without thereby defining the White State. Possible observable comparisons include $\Delta P_{\mathcal R}$, $\Delta P_h$, $f_{\rm NL}$, oscillations and low-multipole features; no amplitudes follow from this list. A network invariant between $\mathcal N_-$ and $\mathcal N_+$ requires definition. A nucleation interface $\mathcal N_{\mathcal W}:\mathcal W\times\Xi\to\mathfrak U_{n+1}$ needs a seed carrier, target class and admissibility conditions. An imprint map $\mathcal I_{\rm WS}:\mathrm{PrecursorData}\to\mathrm{WhiteStateMemory}$ likewise needs a defined carrier, invariant and readout.

The normalized Genesis collapse construction is already defined. Its cosmological use requires the additional map from native inputs and outputs to nonlinear density evolution and observed structure. Sector stress and spin-2 constructions also retain their proved domains; none is treated as absent because a particular cosmological realization remains open.

## 9.16 The construction boundary {#section-9-16}

The calculations establish the background curvature, conservation laws, component scaling, distance relations, horizon distinctions, local bounce conditions, the separate modified illustration, linear growth and spectral contractions under their stated hypotheses. They also define possible observational comparisons and memory conditions. They do not select a unique native cosmological state, perturbation spectrum, bounce mechanism, recurrence law, absolute memory calibration or observational likelihood. Each further physical claim requires its own realization and evidence.

## 9.17 Further mathematical specializations {#section-9-17}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 9.18 Homogeneous-isotropic geometry {#section-9-18}

The standard cosmological background is the FLRW line element

$$ds^2=-dt^2+a(t)^2\left[\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right]. \tag{9.49}$$

Homogeneity, isotropy, curvature convention, and cosmic time are explicit assumptions.

## 9.19 Cosmological principle {#section-9-19}

Spatial homogeneity and isotropy are encoded by

$$\mathcal L_{\xi_i}h_{ab}=0
\quad\text{for six independent spatial Killing fields}. \tag{9.50}$$

The principle is an idealized symmetry statement, not an assertion of exact small-scale uniformity.

## 9.20 Expansion rate {#section-9-20}

The Hubble parameter is

$$H=\frac{\dot a}{a}. \tag{9.51}$$

It becomes observable only through a specified distance-redshift and calibration model.

## 9.21 Friedmann constraint {#section-9-21}

For Einstein gravity with total density rho,

$$H^2+\frac{k}{a^2}
=\frac{8\pi G}{3}\rho+\frac{\Lambda}{3}. \tag{9.52}$$

Native corrections require their own stress-energy, coupling, and reduction derivation.

## 9.22 Acceleration equation {#section-9-22}

The background acceleration obeys

$$\frac{\ddot a}{a}
=-\frac{4\pi G}{3}(\rho+3p)+\frac{\Lambda}{3}. \tag{9.53}$$

Equation (9.53) holds under the same assumptions.

## 9.23 Continuity equation {#section-9-23}

Covariant conservation gives

$$\dot\rho+3H(\rho+p)=0. \tag{9.54}$$

Equation (9.54) holds for a homogeneous perfect-fluid total source.

## 9.24 Cosmological constant {#section-9-24}

The constant may be represented as a vacuum sector,

$$\rho_{\Lambda}=\frac{\Lambda}{8\pi G},
\qquad
p_{\Lambda}=-\rho_{\Lambda}. \tag{9.55}$$

A relaxation mechanism is additional physics not supplied by this rewriting.

## 9.25 Effective closure sector {#section-9-25}

A generic cosmological correction can be isolated as

$$H^2+\frac{k}{a^2}
=\frac{8\pi G}{3}(\rho+\rho_{\mathrm{eff}}). \tag{9.56}$$

Equation (9.56) is a bookkeeping schema. The Cosmological Closure construction does not by itself determine rho_eff.

## 9.26 Background perturbations {#section-9-26}

Linear cosmological structure is organized by

$$g_{\mu\nu}=\bar g_{\mu\nu}+\delta g_{\mu\nu},
\qquad
\rho=\bar\rho+\delta\rho. \tag{9.57}$$

Gauge, mode sector, and initial conditions must be stated.

## 9.27 Density contrast {#section-9-27}

The dimensionless matter perturbation is

$$\delta=\frac{\delta\rho}{\bar\rho}. \tag{9.58}$$

Growth depends on the background and source dynamics.

## 9.28 Power spectrum {#section-9-28}

Statistical structure is characterized by

$$\langle\delta(\mathbf k)\delta(\mathbf k')\rangle
=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P(k). \tag{9.59}$$

Equation (9.59) holds under statistical homogeneity.

Dependence on the scalar magnitude $k$, rather than the vector $\mathbf k$, additionally assumes statistical isotropy. These statistical assumptions do not follow from a particular realization's visual uniformity.

## 9.29 Cosmological reduction {#section-9-29}

A native micro-to-background construction would require

$$\mathcal R_{\mathrm{cos}}:
\mathcal X_{\mathrm{micro}}
\longrightarrow(a,H,\rho,p,\Pi). \tag{9.60}$$

Equation (9.60) is a map schema.

The current package supplies a concrete homogeneous reduction ansatz $\tau=\tau(t)$, $\chi_a=\chi_a(t)$, with $\rho_{\mathrm{tot}}=\rho_\tau+\rho_\chi+\rho_{\mathrm{mix}}+\rho_{ER}+\rho_m$ and the corresponding total pressure in the Friedmann and acceleration equations. This supersedes a purely empty Module 10 construction. Its actual sector stress is developed in §§62 and 71. The consistent scalar equations are (78.13c--f), with complete homogeneous reduction in the "Friedmann constraint" section of "Friedmann and Background Dynamics" and the "Native reduction obligation" section of "Friedmann and Background Dynamics". If a sector convention already includes the interaction, remove the separate mix entry rather than count it twice. It still leaves $\dot\rho^{(\mathrm{eff})}_{ER}=\mathcal F(\rho^{(\mathrm{eff})}_{ER},\rho_\chi,\rho_\tau,a)$ as a specified-function requirement, not an evaluated universal evolution. Neither homogeneity nor the smooth Genesis--GR representation proves a microscopic cosmological realization or a cycle transition.

## 9.30 Cycle state {#section-9-30}

A cosmological cycle may be recorded as

$$\mathfrak C_n=(a_n,H_n,\rho_n,\mathcal T_n,\mathcal I_n). \tag{9.61}$$

Equation (9.61) is an organizational tuple. Topology and inherited data must be explicitly typed.

## 9.31 Universe lineage {#section-9-31}

Cross-cycle inheritance requires a transition

$$\mathcal L_n:\mathfrak C_n\longrightarrow\mathfrak C_{n+1}. \tag{9.62}$$

Equation (9.62) is a map schema.

## 9.32 White-state transition {#section-9-32}

A proposed white-state realization must at minimum specify

$$\mathcal W:\mathcal X_{\mathrm{collapse}}
\longrightarrow\mathcal X_{\mathrm{expansion}}. \tag{9.63}$$

Equation (9.63) is a typing requirement. It is not a recovered bounce law.

## 9.33 Observational likelihood {#section-9-33}

Cosmological parameter inference can be organized by

$$-2\log\mathcal L(\vartheta)
=\big(d-m(\vartheta)\big)^{\mathsf T}
C^{-1}\big(d-m(\vartheta)\big)+\mathrm{constant}. \tag{9.64}$$

Equation (9.64) uses parameter-independent positive-definite Gaussian covariance. For $C(\vartheta)$, add $\ln\det C(\vartheta)$ to $-2\ln\mathcal L$, as in the "Statistical likelihood" section of "Cosmological Observables and Open Parameters"; native parameter inference also requires an actual forward model and calibrated data.

## 9.34 Interpretation and scope {#section-9-34}

A cosmological realization requires a specified background, perturbation dynamics and reduction from native variables to observables. Established cosmology provides comparisons for those steps; it does not determine a cyclic inheritance law or a White-State realization. Those additional constructions remain conditional.

## 9.35 Background geometry {#section-9-35}

The homogeneous and isotropic sector is represented by the Friedmann-Lemaitre-Robertson-Walker line element

$$ds^2=-dt^2+a(t)^2\left[\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right]. \tag{9.65}$$

It fixes the background ansatz; it does not derive that ansatz from the native aera collection of constructions.

## 9.36 Gravitational field equation {#section-9-36}

For an Einstein background with cosmological constant,

$$G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}. \tag{9.66}$$

Any native correction must specify whether it modifies geometry, stress-energy, coupling, or the reduction map.

## 9.37 Homogeneous source {#section-9-37}

A perfect-fluid source has

$$T_{\mu\nu}=(\rho+p)u_\mu u_\nu+p g_{\mu\nu}. \tag{9.67}$$

The variables are effective background quantities unless a microscopic dictionary is supplied.

## 9.38 Expansion variable {#section-9-38}

The Hubble parameter is

$$H=\frac{\dot a}{a}. \tag{9.68}$$

## 9.39 Friedmann constraint {#section-9-39}

The temporal field equation gives

$$H^2+\frac{k}{a^2}=\frac{8\pi G}{3}\rho+\frac{\Lambda}{3}. \tag{9.69}$$

The Friedmann equations do not alone determine a native correction; its stress and dynamics must be specified.

For the displayed metric in cosmic proper time and $c=1$, direct curvature contraction gives

$$G_{00}=3(H^2+k/a^2),\qquad
G_{ij}=-(2\dot H+3H^2+k/a^2)g_{ij}. \tag{9.70}$$

With $T_{00}=\rho$, $T_{ij}=pg_{ij}$, the temporal equation gives (9.69); subtracting it from the spatial equation yields $\dot H=-4\pi G(\rho+p)+k/a^2$. Adding $H^2$ then yields (9.71). This derivation never divides by $H$, so it remains applicable at a regular turning point.

Here $W_\tau=\zeta V$, with $\zeta=1/2$ for the adopted displayed Module4 action and $\zeta=1$ only for its explicitly selected alternate. The action-derived evolution, rather than the incompatible printed reduced equations, governs each branch. The supplied derivative interaction contributes $\rho_{\mathrm{mix}}=p_{\mathrm{mix}}=\gamma b^a\dot\tau\dot\chi_a$, $b^a=G^{ab}\chi_b$. Include it exactly once. Set $\Lambda=0$ when matching Module10 as printed, or add its vacuum contribution once; do not count it both geometrically and as source density.

On the current exact-GR admitted domain, the Genesis representation reproduces these contractions by the typed-operation identity in the "Typed closure contract" section of "Gravity-Matter Closure". It does not generate $G^{ab},U,V,\rho_{ER},p_{ER}$, initial data or an unrecorded correction $\Delta_F$. Source conservation and mutually consistent field equations remain necessary.

## 9.40 Acceleration equation {#section-9-40}

The spatial trace yields

$$\frac{\ddot a}{a}=-\frac{4\pi G}{3}(\rho+3p)+\frac{\Lambda}{3}. \tag{9.71}$$

Acceleration requires negative enough effective pressure or a modified dynamical sector.

## 9.41 Continuity equation {#section-9-41}

Covariant conservation reduces to

$$\dot\rho+3H(\rho+p)=0. \tag{9.72}$$

Equation (9.72) holds for a conserved total fluid.

## 9.42 Sector decomposition {#section-9-42}

For separately named background components,

$$\rho=\sum_A\rho_A,\qquad p=\sum_A p_A. \tag{9.73}$$

Equation (9.73) is bookkeeping. A native sector must earn its place through a defined stress-energy contribution and coupling rule.

## 9.43 Equation of state {#section-9-43}

A constant barotropic component is parameterized by

$$p_A=w_A\rho_A. \tag{9.74}$$

It is a phenomenological closure relation, not an explanation of microscopic origin.

## 9.44 Background scaling {#section-9-44}

For constant equation-of-state parameter and separate conservation,

$$\rho_A(a)=\rho_{A0}\,a^{-3(1+w_A)}. \tag{9.75}$$

8)  and (9.74).

## 9.45 Density parameters {#section-9-45}

At a selected epoch the normalized Friedmann constraint is

$$1=\Omega_{\mathrm m}+\Omega_{\mathrm r}+\Omega_{\Lambda}+\Omega_k+\Omega_{\mathrm{native}}. \tag{9.76}$$

Equation (9.76) is an effective decomposition. The final term is only a slot; no value or native content is inferred here.

The density parameters and $q$ in (9.77) require $H\ne0$; use the unnormalized equations at a bounce. Formula (9.75) assumes $a_0=1$, or replace its power by $(a/a_0)^{-3(1+w_A)}$.

## 9.46 Deceleration parameter {#section-9-46}

The dimensionless acceleration diagnostic is

$$q=-\frac{\ddot a}{aH^2}. \tag{9.77}$$

A complete model must connect it to observables rather than merely assign a sign.

## 9.47 Conformal description {#section-9-47}

Conformal time is introduced by

$$d\eta=\frac{dt}{a(t)},\qquad \mathcal H=\frac{a'}{a}=aH. \tag{9.78}$$

## 9.48 Effective Friedmann system {#section-9-48}

A general correction can be isolated without claiming its native form:

$$H^2+\frac{k}{a^2}=\frac{8\pi G}{3}\rho+\frac{\Lambda}{3}+\Delta_{\mathrm F}[a,\rho,p;\Theta]. \tag{9.79}$$

Equation (9.79) is an effective parameterization. The constructions Effective Friedmann Equations and Effective Friedmann System require an explicit derivation of the functional and parameters before the final term becomes native content.

## 9.49 Interacting sectors {#section-9-49}

If components exchange energy while the total remains conserved, one may write

The same relation is displayed in equation (9.11).

It separates total conservation from component-level exchange and exposes where a native coupling law must enter.

## 9.50 Native reduction obligation {#section-9-50}

For homogeneous fields in cosmic proper time, let $\phi^I=(\tau,\chi_1,\ldots,\chi_7)$, with the full $K$ and $P=W_\tau+U$ of (2.32). Direct substitution into the independently varied scalar equations gives

$$\begin{aligned}
0={}&\frac1{a^3}\frac{d}{dt}\big(a^3K_{IJ}\dot\phi^J\big)
-\frac12(\partial_IK_{JL})\dot\phi^J\dot\phi^L+\partial_IP\\
={}&K_{IJ}(\ddot\phi^J+3H\dot\phi^J)
+\Gamma^{K}_{I,JL}\dot\phi^J\dot\phi^L+\partial_IP,\\
\Gamma^{K}_{I,JL}&=\tfrac12(\partial_JK_{IL}+\partial_LK_{IJ}-\partial_IK_{JL}).
\end{aligned} \tag{9.80}$$

The superscript on $\Gamma^K$ labels the kinetic field-space matrix, not a spacetime connection. No inverse of $K$ is required by this lower-index equation; solving for accelerations requires its nondegeneracy. In particular,

$$\beta(\ddot\tau+3H\dot\tau)+W_\tau'
+\frac\gamma{a^3}\frac{d}{dt}(a^3b^a\dot\chi_a)=0. \tag{9.81}$$

The seven chromatic equations are the $I=c$ components of (9.80), including every derivative of $G$ and $b$; replacing them by the old printed reduced Module6 equations would destroy the action consistency.

The homogeneous tensor (2.28) gives

$$\rho_s=\tfrac12K_{IJ}\dot\phi^I\dot\phi^J+P,\qquad
p_s=\tfrac12K_{IJ}\dot\phi^I\dot\phi^J-P,\qquad
\rho_s+p_s=K_{IJ}\dot\phi^I\dot\phi^J. \tag{9.82}$$

Differentiating $\rho_s$, using symmetry of $K$, and contracting (9.80) with $\dot\phi^I$ proves

$$\dot\rho_s+3H(\rho_s+p_s)=-\mathrm{EL}_I\dot\phi^I=0
\quad\text{on the isolated scalar equations}. \tag{9.83}$$

This completes the known scalar background source and conservation reduction, including interaction density once. Other matter or ER sectors may exchange energy with it; then their full residuals and stresses replace the isolated equality. The metric Einstein equations remain (88.5--7) with the complete specified source. This does not determine an unspecified $S_{ER}$, a microscopic cosmological initial condition, or a new $\Delta_F$.

The broader native realization map remains a separate requirement:

$$\mathcal R_{\mathrm{cosmo}}:\mathfrak X_{\mathrm{native}}
\longrightarrow(a,H,\rho,p,k,\Lambda,\Delta_{\mathrm F},Q_A). \tag{9.84}$$

Its missing instance data do not negate the explicit scalar reduction just derived. Exact represented-readable equality in the "Typed closure contract" section of "Gravity-Matter Closure" preserves these calculations on the matched domain; it is not a universal microscopic lift of every cosmology.

## 9.51 Interpretation and scope {#section-9-51}

A Friedmann realization requires explicit background dynamics, matter content and initial data. The phase, multiversal and White-State constructions do not alone fix an expansion history. Their contribution must be derived on the chosen homogeneous background and checked against the constraint and conservation equations.

## 9.52 Kinematic expansion variable {#section-9-52}

For a homogeneous background, expansion and contraction are distinguished by

$$H=\frac{\dot a}{a}. \tag{9.85}$$

Contraction has negative Hubble rate, expansion has positive Hubble rate, and a candidate bounce lies at their boundary.

## 9.53 Local bounce criterion {#section-9-53}

A regular local minimum of the scale factor at time t-b is characterized by

$$a_b>0,\qquad H(t_b)=0,\qquad \dot H(t_b)>0. \tag{9.86}$$

It is a kinematic criterion; it does not identify a dynamical mechanism.

## 9.54 Constraint at the turning point {#section-9-54}

In Einstein-FLRW cosmology the Friedmann constraint at a bounce reads

$$\frac{k}{a_b^2}=\frac{8\pi G}{3}\rho_b+\frac{\Lambda}{3}. \tag{9.87}$$

For nonnegative cosmological constant, flat or open backgrounds cannot satisfy this turning-point constraint with strictly positive ordinary total density alone. A negative cosmological constant changes this constraint, but does not itself supply the required positive acceleration.

## 9.55 Acceleration condition {#section-9-55}

The acceleration equation requires

$$\left.\frac{\ddot a}{a}\right|_{t_b}
=-\frac{4\pi G}{3}(\rho_b+3p_b)+\frac{\Lambda}{3}>0. \tag{9.88}$$

It turns the kinematic bounce test into a constraint on the total effective source.

## 9.56 Flat-background energy condition {#section-9-56}

For a flat Einstein background without a cosmological constant, a smooth bounce implies

$$\rho_b=0,\qquad \rho_b+p_b<0. \tag{9.89}$$

Equation (9.89) holds under the stated assumptions. Modified gravity, nonzero curvature, or additional effective sectors change the implication.

The exact background identity $\dot H=-4\pi G(\rho+p)+k/a^2$ shows that a flat strict bounce requires $\rho+p<0$, even with $\Lambda$. For the complete supplied scalar action, including its derivative interaction, (9.82) gives $\rho_s+p_s=\dot\phi^{\mathsf T}K\dot\phi$. Thus the healthy kinetic domain $K\succeq0$ cannot produce this violation by its phase--chromatic interaction alone. Positivity of the separate $\beta,G$ blocks is insufficient; the Schur condition controls the coupled form. A negative direction outside that domain is a kinetic instability concern, not automatically a viable bounce. Any claimed additional ER mechanism, curvature or modified equation needs its own supplied action, domain and stability proof. Equation (9.91) remains an illustrative comparison, not activated native mathematics.

## 9.57 Raychaudhuri test {#section-9-57}

For a geodesic, hypersurface-orthogonal timelike congruence,

$$\dot\theta=-\frac{1}{3}\theta^2-\sigma_{\mu\nu}\sigma^{\mu\nu}
-R_{\mu\nu}u^\mu u^\nu. \tag{9.90}$$

Defocusing requires the curvature or effective-source term to overcome the nonpositive expansion and shear contributions.

## 9.58 Illustrative modified constraint {#section-9-58}

A commonly studied nonsingular effective form is

$$H^2=\frac{8\pi G}{3}\rho\left(1-\frac{\rho}{\rho_c}\right)-\frac{k}{a^2}. \tag{9.91}$$

Equation (9.91) is an illustrative parameterization. Its application to aera requires an action, reduction, critical-density definition and derivation.

## 9.59 Near-bounce expansion {#section-9-59}

When the first nonzero local term is quadratic,

$$a(t)=a_b\left[1+\frac{1}{2}\dot H_b(t-t_b)^2
+O\!\left((t-t_b)^3\right)\right]. \tag{9.92}$$

Positive dot-H at the turning point yields local re-expansion.

## 9.60 Re-expansion branch {#section-9-60}

The post-bounce branch satisfies

$$0<t-t_b<\delta:\qquad H(t)>0,\qquad a(t)>a_b\quad\text{for some }\delta>0. \tag{9.93}$$

A complete theory must also establish stability and the duration of the expanding branch.

## 9.61 Nonsingularity criterion {#section-9-61}

A regular bounce requires finite curvature invariants, for example

$$\left|R\right|<\infty,
\qquad
\left|R_{\mu\nu}R^{\mu\nu}\right|<\infty,
\qquad
\left|R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}\right|<\infty. \tag{9.94}$$

A positive minimum scale factor is not by itself enough to prove geodesic completeness.

## 9.62 Perturbation handoff {#section-9-62}

The information carried across a bounce can be typed as a transfer map

$$\mathcal T_b:
(\mathcal R_k,S_k,h_k)_{\mathrm{contract}}
\longrightarrow
(\mathcal R_k,S_k,h_k)_{\mathrm{expand}}. \tag{9.95}$$

It separates scalar curvature, entropy, and tensor modes without asserting a recovered transfer matrix.

## 9.63 Entropy accounting {#section-9-63}

For a closed effective description, a generalized second-law test may be written

$$\Delta S_{\mathrm{matter}}+\Delta S_{\mathrm{horizon}}
+\Delta S_{\mathrm{native}}\ge 0. \tag{9.96}$$

Equation (9.96) is an accounting inequality. The native entropy term requires a definition and state-counting measure.

## 9.64 Network reconfiguration boundary {#section-9-64}

The recovered construction names imply a candidate transformation of network data,

$$\mathcal N_{-}
\xrightarrow{\ \mathrm{bounce}\ }
\mathcal N_{+},
\qquad
\mathcal I(\mathcal N_{-},\mathcal N_{+})\ \mathrm{unspecified}. \tag{9.97}$$

## 9.65 White-state candidate interface {#section-9-65}

The white-state-facing candidate data can be kept distinct as

$$\mathfrak W_b=(\tau_b,\chi_b,\rho_{\mathrm{ER},b},\mathcal N_b,\mathcal C_b). \tag{9.98}$$

It is an organizational tuple, not an exact recovered definition of the white state or bounce mechanism.

The current native White-State condition is explicitly $\boldsymbol\chi=0$, $\nabla\tau=0$, $W_{ij}=\delta_{ij}$. This joint structural condition does not supply a time-dependent bounce solution or a positive fluctuation Hessian. The Core coupling-domain issue remains separate from the normalized local collapse map and its verified mote algebra.

## 9.66 Observational signature vector {#section-9-66}

A future model could expose

$$\mathcal O_b=(\Delta P_{\mathcal R},\Delta P_h,f_{\mathrm{NL}},
\mathrm{oscillations},\mathrm{low\text{-}\ell\ features}). \tag{9.99}$$

It organizes candidate observable classes without predicting amplitudes, scales, or detection significance.

## 9.67 Mechanism proof obligations {#section-9-67}

A completed bounce mechanism must establish

$$\mathrm{Dynamics}
\Longrightarrow
\{a_b>0,H_b=0,\dot H_b>0,
\mathrm{FiniteCurvature},\mathrm{StableReExpansion}\}. \tag{9.100}$$

A complete native mechanism must establish every part of this implication; the local kinematic conditions alone are insufficient.

## 9.68 Interpretation and scope {#section-9-68}

A positive scale factor, vanishing Hubble parameter and positive time derivative of the Hubble parameter characterize a local bounce, subject to the smoothness assumptions above. These kinematic conditions do not determine its microscopic cause or ensure a globally nonsingular cosmology. A native mechanism must also control curvature, stability, transfer across the bounce and subsequent evolution.

## 9.69 Cycle-state record {#section-9-69}

A cosmic cycle can be represented without assuming recurrence by the typed state

$$\mathcal C_n=(a_n,H_n,\Phi_n,\mathcal N_n,\mathcal I_n,S_n). \tag{9.101}$$

It distinguishes background geometry, native fields, network organization, inherited data, and entropy at cycle index n.

## 9.70 Intra-cycle evolution {#section-9-70}

The existence of a cycle requires an evolution map

$$\mathcal U_n(t_2,t_1):\mathcal C_n(t_1)\longrightarrow\mathcal C_n(t_2). \tag{9.102}$$

The selected constructions name large-cycle geometry, phase alignment, white-state structure, and cosmic adjacency, but they do not recover one universal generator for this map.

## 9.71 Inter-cycle transition {#section-9-71}

An inherited cyclic theory additionally needs

$$\mathcal B_n:\mathcal C_n^{\mathrm{end}}\longrightarrow\mathcal C_{n+1}^{\mathrm{begin}}. \tag{9.103}$$

A bounce or nucleation title does not establish the domain, codomain, continuity, or invertibility of the cross-cycle map.

## 9.72 Inherited invariant sector {#section-9-72}

Candidate inheritance may be organized by

$$\mathcal J(\mathcal C_{n+1})=\mathcal J(\mathcal C_n)+\epsilon_n. \tag{9.104}$$

The functional J and inheritance error epsilon remain undefined until exact source evidence supplies an invariant or controlled deformation law.

## 9.73 Memory channel {#section-9-73}

A non-deterministic inheritance law could instead be encoded by

$$K_n(\mathcal I_{n+1}\mid\mathcal I_n),
\qquad
\int K_n(\mathcal I'\mid\mathcal I)\,d\mathcal I'=1. \tag{9.105}$$

It is a probability-kernel schema, not a recovered native law of cosmic memory crystallization.

## 9.74 Entropy recurrence test {#section-9-74}

A genuinely periodic thermodynamic cycle would require

$$S_{n+1}=S_n, \tag{9.106}$$

Whereas a dissipative sequence generally has

$$S_{n+1}\ge S_n. \tag{9.107}$$

A model must state whether entropy is reset, exported, coarse-grained differently, or accumulated.

## 9.75 Arrow of time {#section-9-75}

For a coarse-grained entropy functional, an expanding-branch arrow can be diagnosed by

$$\frac{dS_{\mathrm{cg}}}{dt}>0. \tag{9.108}$$

The proposed relation between phase cohesion and the cosmic arrow requires a cohesion functional and dynamics that imply the stated sign.

## 9.76 White-state attractor claim {#section-9-76}

A nonsingular attractor would require a neighborhood U and flow phi such that

$$x_0\in U\quad\Longrightarrow\quad
\lim_{t\to t_b}\operatorname{dist}(\varphi_t(x_0),\mathcal W)=0. \tag{9.109}$$

A complete white-state model requires a state space, metric, flow, basin and stability proof; these are not all specified here.

The current package defines the joint White-State data $\chi=0$, $\nabla\tau=0$, $W=I$; these identify a candidate state, not an attractor theorem. Neither the finite-dimensional Core candidate of the "Core-mote coupling" section of "Universal Coupling Identity" nor the contraction theorem for gravitational self-coupling in the "Fixed-point contraction" section of "Coupling Limits and Stability" establishes this cosmological flow or its basin. The candidate state is defined; its cosmological dynamical correspondence remains to be established.

## 9.77 Nucleation interface {#section-9-77}

A cycle-to-new-domain transition may be typed as

$$\mathcal N_{\mathcal W}:\mathcal W\times\Xi
\longrightarrow\mathfrak U_{n+1}. \tag{9.110}$$

The seed data Xi, target universe class, and admissibility conditions remain unresolved.

## 9.78 Cosmic adjacency graph {#section-9-78}

Large-scale relational structure can be recorded as

$$\mathcal G_{\mathrm{cos}}=(V_{\mathrm{cos}},E_{\mathrm{ER}},w,\ell). \tag{9.111}$$

Vertices, ER-type edges, weights, and length scales remain distinct from the physical claim that such a graph governs cosmology.

## 9.79 Coarse-graining {#section-9-79}

For a partition of microscopic vertices into cells A and B, an effective adjacency may be defined by

$$W_{AB}^{(L)}=\sum_{i\in A}\sum_{j\in B}w_{ij}. \tag{9.112}$$

Equation (9.112) is graph coarse-graining. A native scale dependence and normalization must still be specified.

## 9.80 Network inheritance schema {#section-9-80}

The relationship between adjacent cycles can be isolated as

$$\mathcal G_{\mathrm{cos}}^{(n+1)}
=\mathfrak R_n\!\left(\mathcal G_{\mathrm{cos}}^{(n)},\zeta_n\right). \tag{9.113}$$

The reconfiguration operator and noise or seed variable are placeholders for missing mathematics.

## 9.81 Phase alignment and acceleration {#section-9-81}

The named relation would require a derivation of the form

$$\mathcal A[\Phi,\mathcal N]
\Longrightarrow
\rho_{\mathrm{eff}}+3p_{\mathrm{eff}}<0. \tag{9.114}$$

The current phase--chromatic action supplies a stress tensor and homogeneous density and pressure (the "Derivative interaction" section of "Gravity, Matter, and Field Coupling" and the chapter "Friedmann and Background Dynamics"). What is still required is a specified phase-alignment functional and an admitted cosmological solution, including any other adopted sectors, that imply the acceleration inequality. The gap is that dynamical implication, not absence of the known scalar stress-energy map.

## 9.82 Stellar and galactic formation {#section-9-82}

A proposed cosmic transition does not alone determine the formation of stars and galaxies. Their formation requires local dynamics and initial data, followed by a comparison with the appropriate observables.

## 9.83 Censorship boundary {#section-9-83}

The weak cosmic-censorship conjecture is commonly summarized schematically as

$$\mathrm{GenericAdmissibleData}
\Longrightarrow
\mathrm{SingularRegion}\subseteq\mathrm{BlackHoleRegion}. \tag{9.115}$$

Equation (9.115) is a conjectural boundary statement. Cosmic censorship and cyclic inheritance are distinct hypotheses.

## 9.84 Interpretation and scope {#section-9-84}

A cycle transition requires a state space, evolution map and a criterion for what survives the transition. Recurrence, memory retention and attractor stability are separate mathematical properties. Their physical interpretation further requires a consistent cross-cycle geometry and measurable consequences; the existence of a named transition does not establish them.

## 9.85 Perturbed cosmological fields {#section-9-85}

Matter density is decomposed into a homogeneous background and perturbation,

$$\rho(t,\mathbf x)=\bar\rho(t)\,[1+\delta(t,\mathbf x)]. \tag{9.116}$$

The density contrast delta is the conventional starting point for linear structure formation.

## 9.86 Fourier modes {#section-9-86}

Spatial perturbations may be expanded as

$$\delta(t,\mathbf x)=\int\frac{d^3k}{(2\pi)^3}
\,\delta_{\mathbf k}(t)e^{i\mathbf k\cdot\mathbf x}. \tag{9.117}$$

Translation invariance diagonalizes the linear evolution by wave vector.

## 9.87 Linear continuity equation {#section-9-87}

For a pressureless component in the Newtonian subhorizon regime,

$$\dot\delta+\frac{1}{a}\nabla\cdot\mathbf v=0. \tag{9.118}$$

## 9.88 Linear Euler equation {#section-9-88}

The peculiar velocity obeys

$$\dot{\mathbf v}+H\mathbf v=-\frac{1}{a}\nabla\Phi. \tag{9.119}$$

Pressure, anisotropic stress, or native forces require additional terms.

## 9.89 Poisson equation {#section-9-89}

The Newtonian potential is related to the density perturbation by

$$\nabla^2\Phi=4\pi G a^2\bar\rho\,\delta. \tag{9.120}$$

Equation (9.120) holds for general relativity in the appropriate limit.

## 9.90 Linear growth equation {#section-9-90}

Combining the preceding relations gives

$$\ddot\delta+2H\dot\delta-4\pi G\bar\rho\,\delta=0. \tag{9.121}$$

A native modification must identify whether it changes friction, gravitational response, or source clustering.

## 9.91 Growth factor {#section-9-91}

The growing solution is parameterized by

$$\delta_{\mathbf k}(a)=D(a)\,\delta_{\mathbf k}(a_{\mathrm i}). \tag{9.122}$$

Equation (9.122) holds when growth is scale-independent. Modified sectors may require D of both a and k.

## 9.92 Power spectrum {#section-9-92}

Statistical homogeneity defines

$$\langle\delta(\mathbf k)\delta(\mathbf k')\rangle
=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P_\delta(k). \tag{9.123}$$

A theory becomes predictive only after specifying the initial spectrum and its transfer through cosmic history.

## 9.93 Transfer function {#section-9-93}

Linear processing of primordial modes is written

$$P_\delta(k,a)=D(a)^2T(k)^2P_{\mathrm{prim}}(k). \tag{9.124}$$

Native phase or ER effects must enter through a derived background, transfer function, or source term.

## 9.94 Smoothed variance {#section-9-94}

On comoving scale R,

$$\sigma_R^2=\int_0^\infty\frac{dk}{2\pi^2}
\,k^2P_\delta(k)\,|W(kR)|^2. \tag{9.125}$$

## 9.95 Collapse threshold {#section-9-95}

In spherical-collapse modeling, a region collapses when its linearly extrapolated contrast reaches

$$\delta_L(a_{\mathrm{coll}})=\delta_c. \tag{9.126}$$

The value of delta-c is model- and background-dependent and must not be confused with the native Collapse limit construction.

## 9.96 Halo abundance schema {#section-9-96}

A conventional mass-function form is

$$\frac{dn}{dM}=\frac{\bar\rho}{M}
f(\nu)\left|\frac{d\ln\sigma^{-1}}{dM}\right|,
\qquad \nu=\frac{\delta_c}{\sigma(M)}. \tag{9.127}$$

Equation (9.127) is a statistical framework. The multiplicity function requires calibration or derivation.

## 9.97 Galactic rotation {#section-9-97}

For circular motion in an axisymmetric potential,

$$v_c^2(r)=r\,\frac{\partial\Phi(r,0)}{\partial r}. \tag{9.128}$$

A quantitative ER correction to the potential requires a source law and its solution; the target relation does not determine that correction.

## 9.98 Spiral decomposition {#section-9-98}

A surface-density pattern may be decomposed as

$$\Sigma(r,\phi,t)=\Sigma_0(r)
+2\operatorname{Re}\sum_{m\ge1}\Sigma_m(r,t)e^{im\phi}. \tag{9.129}$$

A native phase-topology claim must provide mode dynamics, pattern speed, and stability conditions.

## 9.99 Chromatic-sector bridge {#section-9-99}

The named cosmological sector would require a perturbative reduction

$$(\delta\tau,\delta\chi_a,\delta\mathcal N)
\longrightarrow
(\delta\rho,\delta p,\pi_{ij},\Phi,\Psi). \tag{9.130}$$

Equation (9.130) marks the unresolved complete structure-growth reduction, rather than absence of the known scalar source. The current adopted phase--chromatic action supplies the density, field-equation and stress variations below; these enter the linearized Einstein and constraint equations on a declared background. A complete growth prediction additionally requires the ER response and other adopted sectors, initial spectra, gauge and initial data, and a solved transfer problem.

For the homogeneous-background density variation below, all coefficients are evaluated on that background and A denotes the lapse perturbation; the last term comes from $N^{-2}=1-2A+O(A^2)$. The complete interacting density follows more economically from $\phi^I$, $K$, $P$:

$$\delta\rho_s=K_{IJ}\dot{\bar\phi}^I\delta\dot\phi^J
+\left[\tfrac12(\partial_LK_{IJ})\dot{\bar\phi}^I\dot{\bar\phi}^J+\partial_LP\right]\delta\phi^L
-A K_{IJ}\dot{\bar\phi}^I\dot{\bar\phi}^J. \tag{9.131}$$

This includes phase, chromatic and interaction terms with the selected $W_\tau$, rather than inheriting the superseded reduced equations. For the first variation below, assume $K_{IJ}(\phi)$ and $P(\phi)$ are at least $C^2$ on the admitted field domain. On a general smooth background put $\eta^I=\delta\phi^I$, $h_{\mu\nu}=\delta g_{\mu\nu}$, $h=g^{\mu\nu}h_{\mu\nu}$, raising $h$'s indices with the background metric. Varying (2.32) gives the complete first-order scalar residual

$$\begin{aligned}
\delta\mathrm{EL}_I={}&\nabla_\mu\!\left(K_{IJ}\nabla^\mu\eta^J+(\partial_LK_{IJ})\eta^L\nabla^\mu\phi^J\right)\\
&-\tfrac12(\partial_I\partial_LK_{JK})\eta^L\nabla_\mu\phi^J\nabla^\mu\phi^K
-(\partial_IK_{JK})\nabla_\mu\eta^J\nabla^\mu\phi^K
-(\partial_I\partial_LP)\eta^L+\mathcal M_I[h],\\
\mathcal M_I[h]={}&-\nabla_\mu(K_{IJ}h^{\mu\nu}\partial_\nu\phi^J)
+\tfrac12(\partial_\rho h)K_{IJ}\partial^\rho\phi^J
+\tfrac12(\partial_IK_{JK})h^{\mu\nu}\partial_\mu\phi^J\partial_\nu\phi^K.
\end{aligned} \tag{9.132}$$

All quantities on the right are background values. The metric terms use $\delta g^{\mu\nu}=-h^{\mu\nu}$ and $\delta\Gamma^\mu_{\mu\rho}=\partial_\rho h/2$. This explains the trace term and prevents silently holding the metric fixed in a gravity perturbation. The corresponding source variation is

$$\begin{aligned}
\delta T^s_{\mu\nu}={}&(\partial_LK_{IJ})\eta^L\partial_\mu\phi^I\partial_\nu\phi^J
+K_{IJ}(\partial_\mu\eta^I\partial_\nu\phi^J+\partial_\mu\phi^I\partial_\nu\eta^J)\\
&+h_{\mu\nu}\mathcal L_s+g_{\mu\nu}\delta\mathcal L_s,\\
\delta\mathcal L_s={}&\tfrac12K_{IJ}h^{\rho\sigma}\partial_\rho\phi^I\partial_\sigma\phi^J
-K_{IJ}\partial_\rho\eta^I\partial^\rho\phi^J\\
&-\left[\tfrac12(\partial_LK_{IJ})\partial_\rho\phi^I\partial^\rho\phi^J+\partial_LP\right]\eta^L.
\end{aligned} \tag{9.133}$$

These follow by the product and chain rules, without introducing new dynamics. Around an admitted solution, solve $\delta\mathrm{EL}=0$ together with the linearized Einstein and constraint equations, adding all specified extra sectors and $\Lambda h_{\mu\nu}$ when present. Initial spectra, ER response, gauge/initial data and a transfer solution remain required; the known scalar variation is no longer a missing definition.

The galactic source expression $\partial_i\tau_{\mathrm{gal}}=\Omega(r)\epsilon_{ij}x^j$ also has a specific integrability restriction: the planar curl is proportional to $2\Omega+r\Omega'$. A nonzero constant $\Omega$ is not an exact smooth scalar gradient. The curl-free radial choice $\Omega=C/r^2$ away from the origin permits a local angular phase but is not imposed without native dynamical support. A rotational field or connection interpretation remains open; no derived spiral solution depends on guessing that choice.

## 9.100 Native collapse-map boundary {#section-9-100}

The current source specifies

$$C_k:\mathfrak I_k\longrightarrow\mathcal H_{\mathrm{mote}},\qquad
C_k(\mathfrak I_k)=\alpha_k|+\rangle+\beta_k|-\rangle,\quad|\alpha_k|^2+|\beta_k|^2=1. \tag{9.134}$$

Here $\mathfrak I_k$ is the native formal infinity-class input and the output is a normalized two-dimensional mote state. This supersedes the historical claim that its domain and codomain are unrecovered. It does not identify local collapse with the cosmological density threshold $\delta_c$, nor supply a transfer from this state to a galaxy power spectrum. That bridge remains a separate dynamical and observational requirement.

## 9.101 Interpretation and scope {#section-9-101}

The supplied scalar variations provide local dynamical input, while a quantitative structure-formation model additionally requires its background, other sectors and initial data. A White-State definition or normalized collapse map is not by itself a galaxy-formation law.

Nonlinear growth, the power spectrum and galaxy observables must be calculated from a specified realization. No complete nonlinear growth solution or validated galaxy and large-scale-structure prediction follows merely from the local identities above.

## 9.102 Expansion history {#section-9-102}

Redshift and scale factor are related by

$$1+z=\frac{a_0}{a},
\qquad
H(z)=\frac{\dot a}{a}. \tag{9.135}$$

A cosmological model becomes testable only after it determines H as a function of redshift and parameters.

## 9.103 Radial distance {#section-9-103}

For a spatially flat background, the line-of-sight comoving distance is

$$\chi(z)=\int_0^z\frac{dz'}{H(z')}. \tag{9.136}$$

Equation (9.136) holds in units with light speed one.

## 9.104 Luminosity distance {#section-9-104}

The luminosity distance is

$$d_L(z)=(1+z)\chi(z). \tag{9.137}$$

Equation (9.137) holds for flat geometry and connects the expansion history to standard-candle observations.

## 9.105 Angular-diameter distance {#section-9-105}

The angular-diameter distance is

$$d_A(z)=\frac{\chi(z)}{1+z}. \tag{9.138}$$

Equation (9.138) holds for flat geometry and enters standard-ruler measurements.

## 9.106 Distance modulus {#section-9-106}

Observed magnitudes are commonly expressed through

$$\mu(z)=5\log_{10}\!\left(\frac{d_L(z)}{10\,\mathrm{pc}}\right). \tag{9.139}$$

Absolute calibration and selection effects remain part of the likelihood.

## 9.107 Isotropic BAO distance {#section-9-107}

A commonly used combined distance is

$$D_V(z)=\left[(1+z)^2d_A(z)^2\frac{z}{H(z)}\right]^{1/3}. \tag{9.140}$$

Equation (9.140) holds in natural units. Modern analyses may retain transverse and radial information separately.

## 9.108 CMB angular spectrum {#section-9-108}

Temperature anisotropies are summarized by

$$\langle a_{\ell m}a^*_{\ell' m'}\rangle
=C_\ell\,\delta_{\ell\ell'}\delta_{mm'}. \tag{9.141}$$

Equation (9.141) holds under statistical isotropy.

## 9.109 Matter power spectrum {#section-9-109}

Large-scale structure is characterized by

$$\langle\delta(\mathbf k)\delta(\mathbf k')\rangle
=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P(k). \tag{9.142}$$

A native theory must provide an initial spectrum and evolution law before predicting P.

## 9.110 Amplitude on eight-megaparsec scales {#section-9-110}

The conventional amplitude parameter is

$$\sigma_8^2=\int_0^\infty\frac{dk}{2\pi^2}
\,k^2P(k)|W(8h^{-1}\mathrm{Mpc}\,k)|^2. \tag{9.143}$$

## 9.111 Growth rate {#section-9-111}

The logarithmic growth rate is

$$f(a)=\frac{d\ln D(a)}{d\ln a}. \tag{9.144}$$

Redshift-space distortions constrain combinations such as f sigma-eight.

## 9.112 Weak-lensing convergence {#section-9-112}

In the Born approximation, convergence has the schematic form

$$\kappa(\boldsymbol\theta)=\int_0^{\chi_s}
d\chi\,W_\kappa(\chi)\,\delta(\chi\boldsymbol\theta,\chi). \tag{9.145}$$

The kernel includes geometry and source-distribution information.

## 9.113 Statistical likelihood {#section-9-113}

For a Gaussian data vector,

$$-2\ln\mathcal L(\vartheta)
=(\mathbf d-\mathbf m_\vartheta)^T
C^{-1}(\mathbf d-\mathbf m_\vartheta)+\mathrm{constant}. \tag{9.146}$$

Covariance, nuisance parameters, and data-systematics models are part of the inference contract.

If $C$ depends on parameters, retain $\log\det C$ in the likelihood. The current native parameter registry records units, value, uncertainty, derivation, calibration and frozen version; a primary parameter must be frozen before target-data opening. Post-hoc adjustments are disclosed as such. External-data testing remains unperformed, irrespective of the exact representation and sector calculations in this revision.

## 9.114 Fisher information {#section-9-114}

Local forecast sensitivity may be summarized by

$$F_{ij}=-\left\langle
\frac{\partial^2\ln\mathcal L}{\partial\vartheta_i\partial\vartheta_j}
\right\rangle. \tag{9.147}$$

It is a local approximation and does not replace full posterior analysis.

This likelihood Fisher matrix is distinct from the current quantum SLD metric $g^{\mathrm{SLD}}_{ij}=\frac12\operatorname{Tr}(\rho\{L_i,L_j\})$. The ordered tensor $\operatorname{Tr}(\rho L_iL_j)=g^{\mathrm{SLD}}_{ij}+iB^{\mathrm{SLD}}_{ij}$, with $B^{\mathrm{SLD}}_{ij}=\operatorname{Tr}(\rho[L_i,L_j])/(2i)$, remains a separate object. Neither is identified with the cosmological spacetime metric, a Berry curvature or the forecast matrix without an explicit statistical/readout map.

## 9.115 Parameter vector {#section-9-115}

A minimal inference record may be written

$$\vartheta=(H_0,\Omega_m,\Omega_b,\Omega_k,w_0,w_a,
A_s,n_s,\tau_{\mathrm{re}},\vartheta_{\mathrm{native}}). \tag{9.148}$$

Equation (9.148) is parameter bookkeeping. The native subvector must have explicit definitions, priors, dimensions, and predictions.

## 9.116 Posterior distribution {#section-9-116}

Bayesian inference gives

$$p(\vartheta\mid\mathbf d)
=\frac{\mathcal L(\mathbf d\mid\vartheta)\pi(\vartheta)}
{\int d\vartheta\,\mathcal L(\mathbf d\mid\vartheta)\pi(\vartheta)}. \tag{9.149}$$

Evidence comparison requires fully specified priors and likelihoods.

## 9.117 Native observable bridge {#section-9-117}

A calibrated native observable requires a prediction map

$$(\mathcal C,\mathcal W,\mathcal N_{\mathrm{ER}},\mathcal E_{\mathrm{embed}})
\longrightarrow
\Delta\mathcal O(z,k,\ell;\vartheta_{\mathrm{native}}). \tag{9.150}$$

White-State imprints, sequential-universe connectivity and embedding data do not determine a calibrated observable without specified dynamics and a measurement map.

## 9.118 Interpretation and scope {#section-9-118}

A parameter becomes operational only when its units, allowed domain, effects on observables and measurement channel are specified. Priors, degeneracies and selection effects belong to that comparison. The statistical formulas above do not themselves determine native correction functions or constitute external validation.
