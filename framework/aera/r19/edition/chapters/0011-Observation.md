# Chapter 11 --- Physical Observables and Tests {#chapter-11}

## 11.1 What this construction establishes {#section-11-1}

The preceding chapters construct mathematical objects and conditional readout maps from the current Genesis and GR/QMO sources. Scientific verification asks a different, subsequent question: which specified observation would discriminate an instantiated construction from its alternatives? A recoverable derivation, an internally consistent implementation and a measured physical effect are different kinds of evidence. This chapter gives the mathematical interfaces needed to connect them without changing their status by vocabulary alone.

A test begins with a precise proposition, its assumptions and derivation, a predicted observable, a measurement model and a decision rule. Source recovery, a proof under assumptions, numerical consistency, empirical comparison and independent replication answer different questions. A missing ingredient remains a limitation of that test; naming an observable does not produce a measurement.

## 11.2 From a mathematical state to a measured record {#section-11-2}

### 11.3 Typed maps and units {#section-11-3}

The measured record $\mathrm{MeasRec}$ includes the observation of $X$ and the error term $\varepsilon$. The response depends on the parameters of interest $\vartheta$ and the nuisance data $\eta$.

A measurement with a declared response and error model takes the form

$$\begin{equation}
 \mathrm{MeasRec}=\mathcal R_{\rm obs}(X;\vartheta,\eta)+\varepsilon,
\end{equation} \tag{11.1}$$

where $X$ is an admitted mathematical state, $\vartheta$ denotes the theory parameters, $\eta$ nuisance and calibration parameters, and $\varepsilon$ the declared measurement error. This chapter's $\mathcal R_{\rm obs}$ denotes an instrumental response. It is not the native response derivative $B_{\rm resp}$ used in the extended graviton treatment. The carrier of $X$, the domain of the response, output units, sampling rule, calibration, selection and noise law are part of the model.

For an admissible background $X_*$ and a twice differentiable response with locally bounded second derivative, the local linearization is

$$\begin{equation}
 \mathrm{MeasRec}-\mathcal R_{\rm obs}(X_*;\vartheta,\eta)
 =D_X\mathcal R_{\rm obs}|_{X_*}\,\delta X
   +O(\|\delta X\|^2)+\varepsilon.
\end{equation} \tag{11.2}$$

The derivative must be evaluated in the stated tangent space. A formal derivative does not supply the calibration coefficients or justify extending a linear regime through saturation, hysteresis or a changed background.

The calibration parameters $\mathrm{CalibPars}$ have covariance $\Sigma_\alpha$. Their Jacobian $J_\alpha$ propagates that uncertainty to the calibrated quantity. The separate repeatability contribution $U_{\rm rep}^2$ enters the combined squared uncertainty $U_q^2$.

For a scalar calibrated result $\widehat q=\mathcal C(\mathrm{MeasRec};\mathrm{CalibPars})$, first-order propagation of calibration uncertainty gives

$$\begin{equation}
 U_q^2=J_\alpha\Sigma_\alpha J_\alpha^{\mathsf T}
       +U_{\rm rep}^2,
 \qquad J_\alpha=D_\alpha\mathcal C.
\end{equation} \tag{11.3}$$

The sum assumes that the represented calibration and repeatability contributions have no omitted cross-covariance. Nonlinear uncertainty or correlated contributions require the corresponding fuller model. In particular, an internal dimensionless energy scale is not an absolute energy measurement until a source-backed dimensional calibration has been supplied.

### 11.4 Residuals and a probability model {#section-11-4}

The residual $r$ subtracts the predicted mean from the data. For positive-definite covariance $\Sigma$, $\chi^2$ measures its squared length in the inverse covariance metric.

For a specified prediction $\mu(\vartheta,\eta)$, define

$$\begin{equation}
 r=Y-\mu(\vartheta,\eta),\qquad
 \chi^2=r^{\mathsf T}\Sigma^{-1}r.
\end{equation} \tag{11.4}$$

Here $\Sigma$ is a positive-definite covariance on the measured components; it is not an arbitrary matrix chosen to make a residual small. A singular covariance requires a declared supported subspace and a probability model on that subspace before an inverse or generalized inverse can be used. For an $n$-component Gaussian record,

$$\begin{align}
 p(Y\mid\vartheta,\eta)
 &=\frac{\exp(-\chi^2/2)}{(2\pi)^{n/2}|\Sigma|^{1/2}},\\
 \log p(Y\mid\vartheta,\eta)
 &=-\tfrac12\chi^2-\tfrac12\log|\Sigma|
   -\tfrac n2\log(2\pi).
\end{align} \tag{11.5}$$

These are the explicitly conditional comparison formulas of "Formal Gravity Gaps and Validation Boundaries" §§66.13--66.14 and "Validation Architecture and Status Dimensions" §§114.4--114.6. A fit is not obtained by writing them down. At fixed data dimension, the Gaussian normalization is constant exactly when $\det\Sigma$ is constant. Retain the full normalization in the density. A constant log determinant contributes zero to the score and cancels in ratios with the same normalization. The inverse covariance and its derivatives can still vary. Include their contributions, including the covariance term in the Gaussian Fisher matrix below.

### 11.5 Parameter fitting, evidence and predictive comparison {#section-11-5}

The hat marks an estimate. The subscript ML identifies a likelihood maximizer. For a model $H$, its prior density $\mathrm{ModelPrior}$ and its integrated evidence $Z_H$ enter the distinct Bayesian calculation.

The source's likelihood and Bayesian constructions distinguish

$$\begin{align}
 \widehat\vartheta_{\rm ML}&\in\operatorname*{arg\,max}_{\vartheta}
        p(Y\mid\vartheta),\\
 p(\vartheta\mid Y,H)&=
   \frac{p(Y\mid\vartheta,H)\,\mathrm{ModelPrior}(\vartheta\mid H)}{Z_H},\qquad
 Z_H=\int p(Y\mid\vartheta,H)\mathrm{ModelPrior}(\vartheta\mid H)\,d\vartheta,\\
 \frac{p(H_1\mid Y)}{p(H_0\mid Y)}
 &=\frac{Z_{H_1}}{Z_{H_0}}
   \frac{p(H_1)}{p(H_0)}.
\end{align} \tag{11.6}$$

The evidence integrates over a declared prior and parameter domain; it is not the maximum likelihood. Priors, nuisance marginalization, systematic error, numerical integration error and competing models remain visible. A larger likelihood for one proposed model does not uniquely identify its mechanism. Sources: "Gravitational-Wave Compatibility Program" §115.10, "Parameter Choices and Physical Consistency" §§119.4--119.5 and "Future Instruments and Decision Tests" §§128.6--128.7.

The set $\mathcal I_{\mathrm{test}}$ contains the indices of the held-out examples and $n_{\mathrm{test}}$ counts them. For each index $j$, the loss $L$ compares the observation $Y_j$ with its prediction $\widehat Y_j$.

Prediction uses data not already used to choose the model and its parameters. With an explicit held-out set,

$$\begin{equation}
 \widehat R_{\rm test}
 =\frac1{n_{\rm test}}\sum_{j\in\mathcal I_{\rm test}}
   L\bigl(Y_j,\widehat Y_j\bigr).
\end{equation} \tag{11.7}$$

For each of the $n$ binary trials, $p_j$ is the predicted probability of outcome one and $y_j$ the observed zero or one.

The split, preprocessing and selection rule must prevent information leakage. For a binary outcome, "Biological and Cognitive Predictions" §127.9 gives the Brier score

$$\begin{equation}
 L_{\rm Brier}=\frac1n\sum_{j=1}^n(p_j-y_j)^2.
\end{equation} \tag{11.8}$$

For a specified predictive density $q$, the logarithmic score is $-\log q(y)$. These scores test predictions against a stated target and baseline. They do not equate predictive association with a physical ontology. The posterior predictive distribution is

$$\begin{equation}
 p(Y_{\rm new}\mid Y,H)
 =\int p(Y_{\rm new}\mid Y,\vartheta,H)
          p(\vartheta\mid Y,H)\,d\vartheta.
\end{equation} \tag{11.9}$$

The first factor may omit the observed data only if the new observation is conditionally independent of those data given the parameters and model. The prediction interval depends on this choice and the data model.

### 11.6 Sensitivity and identifiability {#section-11-6}

The row $i$ selects an observable $O_i$. The column $j$ selects a parameter $\vartheta_j$ whose fractional change is being tested.

For nonzero positive quantities where logarithms are meaningful, the dimensionless sensitivity used in "Validation Architecture and Status Dimensions" §114.9 is

$$\begin{equation}
 S_{ij}=\frac{\partial\log O_i}{\partial\log\vartheta_j}
       =\frac{\vartheta_j}{O_i}\frac{\partial O_i}{\partial\vartheta_j}.
\end{equation} \tag{11.10}$$

In the forecast matrix both indices run over parameters. The vector $\mu$ gives the predicted data mean, and $\partial_i\mu$ is its derivative with respect to parameter $\vartheta_i$. The inverse covariance $\Sigma^{-1}$ weights these changes.

Zero crossings and signed quantities need their own explicitly chosen local parameterization. For a Gaussian mean $\mu(\vartheta)$ with fixed covariance, the forecast matrix of "Cosmological Observation Windows" §118.10 is

$$\begin{equation}
 F^{\rm forecast}_{ij}
 =\bigl(\partial_i\mu\bigr)^{\mathsf T}
       \Sigma^{-1}\bigl(\partial_j\mu\bigr).
\end{equation} \tag{11.11}$$

Indeed, differentiating the log likelihood gives $\partial_i\log p=(\partial_i\mu)^{\mathsf T}\Sigma^{-1}r$; taking the expectation of the product of two scores and using $\mathbb E[rr^{\mathsf T}]=\Sigma$ yields Equation (11.11). The fixed-covariance assumption is essential. If distinct parameter perturbations have the same image under $D\mu$, this matrix has a null direction. A forecast in such a direction does not become an identified measurement by reporting an inverse.

For the density operator $\rho$, the symmetric logarithmic derivative (SLD) $L_i$ satisfies $\partial_i\rho=\tfrac12(L_i\rho+\rho L_i)$ on the domain specified in (2.199)–(2.200).

This statistical forecast is not the current SLD metric on density operators. The latter uses

$$\begin{equation}
 g^{\rm SLD}_{ij}=\tfrac12\operatorname{Tr}\rho\{L_i,L_j\},\qquad
 Q^{\rm SLD}_{ij}=g^{\rm SLD}_{ij}+iB^{\rm SLD}_{ij},\quad
 B^{\rm SLD}_{ij}=\tfrac1{2i}\operatorname{Tr}\rho[L_i,L_j].
\end{equation} \tag{11.12}$$

The current clarification's full domain, derivative and support conditions remain necessary. No identification with Berry curvature or a Lorentzian spacetime metric follows from the word "Fisher".

## 11.7 Decision rules and independent replication {#section-11-7}

Before seeing the outcome, a test record fixes a statistic $T$, rejection region, null model and error criterion. For example,

$$\begin{equation}
 \mathcal R_\alpha=\{Y:T(Y)\ge c_\alpha\},\qquad
 \Pr_{H_0}(Y\in\mathcal R_\alpha)\le\alpha.
\end{equation} \tag{11.13}$$

Failure to reject is not proof of the null, and rejection of a composite prediction can implicate auxiliary assumptions or an instrument model rather than a unique fundamental law. A valid record also allows invalid-data and inconclusive outcomes. Sources: "Validation Architecture and Status Dimensions" §114.8, "External Data, Replication, and Falsifiability" §§120.1--120.10 and "Prediction Registry and Freeze Protocol" §§121.5--121.10.

For detection, reporting sensitivity without false alarms is incomplete:

$$\begin{equation}
 P_{\rm D}(\tau)=\Pr(T>\tau\mid H_1),\qquad
 P_{\rm FA}(\tau)=\Pr(T>\tau\mid H_0).
\end{equation} \tag{11.14}$$

Sequential likelihood-ratio monitoring may stop when $\log\Lambda_k\notin(\log A,\log B)$, but the stopping rule and its error calibration belong to the declared protocol. Repeated unreported looks at data are not the same test. For $m$ tests, assigning each an error budget $\alpha/m$ bounds the probability of any false rejection by $\alpha$ using the union bound; this does not require independence, but it does require a defined family of tests.

For independent compatible estimates $\widehat\theta_i$ with known variances $s_i^2>0$, the inverse-variance expression retained from "External Data, Replication, and Falsifiability" is

$$\begin{equation}
 w_i=s_i^{-2},\qquad
 \widehat\mu=\frac{\sum_iw_i\widehat\theta_i}{\sum_iw_i},\qquad
 Q_{\rm het}=\sum_iw_i(\widehat\theta_i-\widehat\mu)^2.
\end{equation} \tag{11.15}$$

Differentiating $\sum_iw_i(\widehat\theta_i-\mu)^2$ with respect to $\mu$ gives the displayed stationary point and positive second derivative $2\sum_iw_i$. Shared calibration, common data or different estimands invalidate the simple independent-estimate interpretation. The heterogeneity statistic does not by itself specify a causal explanation for disagreement. Exact copies of a report have one substantive content identity, not additional independent replications.

## 11.8 Gravitational-wave comparisons {#section-11-8}

### 11.9 The forward chain {#section-11-9}

Detector $k$ records $d_k(t)$. Its response $F_k^A$ to polarization $A$ depends on the direction $\mathbf n$, polarization angle $\psi$ and time. The signal uses the relative delay $\tau_k$ with argument $t-\tau_k$. The additive term $n_k(t)$ is detector noise.

An admitted wave solution must reach an instrument through an explicit chain: source state, generation, propagation, polarization content, detector response, calibration and noise. In a declared polarization basis,

$$\begin{align}
 h_{ij}(t,\mathbf x)&=\sum_A h_A(t,\mathbf x)e^A_{ij},\\
 d_k(t)&=\sum_A F_k^A(\mathbf n,\psi,t)
                 h_A(t-\tau_k)+n_k(t).
\end{align} \tag{11.16}$$

The index $A$ ranges over the polarizations admitted by the selected theory, not every algebraically writable tensor. A detector-network formula does not choose extra polarizations for aera. Source "Gravitational-Wave Compatibility Program" §§115.1--115.3 and "LIGO Observations and Comparison Maps" §116.2 give this testing interface. The current native readout and spin-2 construction supply mathematical inputs under their stated domains; they are not, without further source-backed coupling and calibration, a measured network waveform.

For real time series, fix a positive-frequency band and a measurable one-sided noise power spectral density $S_n(f)>0$, finite almost everywhere there. Work with the Fourier restrictions to this band in the real inner-product space of complex functions square integrable with weight $1/S_n$, identifying functions equal almost everywhere. Equivalently, identify signals whose difference has zero band norm. Define

$$\begin{equation}
 (a\mid b)=4\operatorname{Re}\int_{f_{\min}}^{f_{\max}}
       \frac{\widetilde a(f)\widetilde b(f)^*}{S_n(f)}\,df.
\end{equation} \tag{11.17}$$

This convention is distinct from the two-sided Fourier transform $S_n(f)=\int C_n(\tau)e^{-2\pi i f\tau}d\tau$ of "Future Instruments and Decision Tests" §128.4. For a real stationary process, the positive-frequency one-sided density contains both frequency signs. The convention and exceptional DC endpoint must be fixed before interchanging these expressions.

For data in this space and a template $h$ with $0\lt(h\mid h)\lt\infty$, the normalized matched-filter statistic and the squared template norm are

$$\begin{equation}
 \rho(d;h)=\frac{(d\mid h)}{\sqrt{(h\mid h)}},\qquad
 \rho_{\rm opt}^2=(h\mid h)
 =4\int_{f_{\min}}^{f_{\max}}\frac{|\widetilde h(f)|^2}{S_n(f)}df.
\end{equation} \tag{11.18}$$

The second quantity describes the modeled template strength under these assumptions; it is not a detected signal. For positive noise weighting, Cauchy--Schwarz gives $(d\mid h)^2\le(d\mid d)(h\mid h)$. Stationarity, background estimation, non-Gaussian transients, template error and the search trials factor remain part of the decision, not consequences of this bound.

### 11.10 Waveform differences and population claims {#section-11-10}

For compatible waveforms require a finite positive norm in the comparison band for the first waveform and for every allowed transformation of the second. A nonzero signal supported entirely outside the band has zero band norm and cannot be normalized here. For a nonempty nuisance family with attained optimum, the mismatch is

$$\begin{equation}
 \mathcal M=1-\max_{\lambda\in\Lambda_{\rm nuis}}
       \frac{(h_1\mid h_2(\lambda))}
       {\sqrt{(h_1\mid h_1)(h_2(\lambda)\mid h_2(\lambda))}}.
\end{equation} \tag{11.19}$$

Declare the allowed nuisance transformations, convention and bandwidth. Use the supremum in (11.19) if no maximizing transformation exists. A waveform difference $\delta h=h_{\rm candidate}-h_{\rm reference}$ is not the detector residual $d-h_{\rm candidate}$. A threshold on mismatch needs a noise, population and systematic-error model.

The parameterized departures

$$\begin{equation}
 \delta\Psi(f)=\sum_j\delta\varphi_j b_j(f),\qquad
 \omega^2=c^2k^2+\sum_n\alpha_n k^n
\end{equation} \tag{11.20}$$

are testing coordinates in "Gravitational-Wave Compatibility Program" §§115.7--115.8 and "Gravitational-Wave Discriminants". They are not predictions of the native construction merely because a parameter can be named. Each coefficient needs its units, scale, derivation and validity range. The alternative source convention $a_n k^n/\mathrm{DispScale}^{n-2}$ is a separately normalized parameterization; coefficients cannot be transferred without its scale definition.

For a damped ringdown component,

$$\begin{equation}
 h_n(t)=A_n e^{-t/\tau_n}\cos(\omega_nt+\phi_n),\qquad
 \Omega_n=\omega_n-i/\tau_n,
 \quad\tau_n>0.
\end{equation} \tag{11.21}$$

The sign convention corresponds to $e^{-i\Omega_nt}$. Ratios $\omega_n/\omega_m$ can be useful conditional observables, but mode identification, excitation, reference geometry and response are still needed. The inspiral--merger--ringdown sequence alone supplies no numerical deviation.

Condition on the number $N$ of selected events. Assume a fixed selection rule determined by the recorded data $D_i$ for event $i$, a positive selection probability and an event density evaluated before selection. The population parameters $\eta$ enter both the event likelihood and the probability of selection.

For independent selected events, a population likelihood contains the selection probability $\xi(\eta)$ as well as the event likelihoods, schematically

$$\begin{equation}
 \mathcal L_{\rm pop}(\eta\mid N)
 \propto\prod_{i=1}^N\frac{p(D_i\mid\eta)}{\xi(\eta)}.
\end{equation} \tag{11.22}$$

This is the fixed-count conditional form; a rate model changes the full likelihood. Shared systematics or correlated events also invalidate a naive product. No event catalogue or gravitational-wave data have been analyzed by writing this chapter.

## 11.11 Strong gravity, cosmology and dark-sector observables {#section-11-11}

### 11.12 Geometry, radiation and observation are separate maps {#section-11-12}

For a specified mass and radius, compactness is $GM/(Rc^2)$. For weak-field circular test orbits in spherical symmetry, take M in the frequency law to be the mass enclosed at the orbit. Then

$$\begin{equation}
 \Omega^2=\frac{GM}{r^3},\qquad
 v_c^2(r)=\frac{GM(<r)}r.
\end{equation} \tag{11.23}$$

They do not apply unchanged to arbitrary strong-field, spinning or nonequilibrium geometries. A small-angle shadow or source size obeys $\theta\simeq b_c/D_A$ only after defining the critical impact parameter, distance and emission/observation model. The lens equation $\boldsymbol\beta=\boldsymbol\theta-\boldsymbol\alpha(\boldsymbol\theta)$ is likewise an interface requiring the appropriate projected geometry.

A covariant ray redshift compares measured photon energies,

$$\begin{equation}
 1+z=\frac{(k_\mu u^\mu)_{\rm emit}}
           {(k_\mu u^\mu)_{\rm obs}},
\end{equation} \tag{11.24}$$

with consistent metric signature, future-directed observers and the same ray. For static observers in the same static chart, $\nu_{\rm obs}/\nu_{\rm emit}
=\sqrt{(-g_{tt})_{\rm emit}/(-g_{tt})_{\rm obs}}$. Changing which quantity is called a redshift inverts this ratio; the observable definition must therefore accompany the formula.

Along the ray, $s$ parametrizes propagation. At local frequency $\nu$, the emissivity $j_\nu$ supplies specific intensity $I_\nu$ and the absorption coefficient $\alpha_\nu$ sets the loss per unit intensity.

The geometric source becomes a brightness prediction only through a radiation model such as the source's conditional transfer equation

$$\begin{equation}
 \frac{dI_\nu}{ds}=j_\nu-\alpha_\nu I_\nu.
\end{equation} \tag{11.25}$$

The coefficients, ray parameter, frame and neglected scattering are specified by the selected approximation. A curvature invariant is not a detector count. For example, the Schwarzschild expression $48G^2M^2/r^6$ in the source uses $c=1$; restoring SI dimensions gives $48G^2M^2/(c^4r^6)$. This unit restoration does not calibrate a native energy quantity or establish aera's empirical agreement with a Schwarzschild observation.

### 11.13 Horizons and thermodynamic comparison {#section-11-13}

The source's isolated-horizon conditions and thermodynamic formulas are kept with their scopes. Vanishing outgoing expansion alone is not the full isolated-horizon structure. With the relevant equilibrium assumptions,

$$\begin{equation}
 \delta E=\frac{\kappa_H}{8\pi G}\delta A_H
              +\Omega_H\delta J+\Phi_H\delta Q
 \quad(c=1),
\end{equation} \tag{11.26}$$

uses compatible normalizations of energy, surface gravity and charges. The source formula $T_H=\hbar\kappa_H/(2\pi)$ suppresses Boltzmann and light-speed factors and must not be read as an SI-temperature prediction without those definitions. Similarly, the semiclassical area comparison

$$\begin{equation}
 S_H=\frac{k_Bc^3A_H}{4G\hbar}
\end{equation} \tag{11.27}$$

does not assign this entropy to every abstract information boundary. Pulling a field back to a horizon, $\phi_H=\iota^*\phi$, does not by itself specify horizon dynamics. Source echo delays such as $2|r_*^{\rm barrier}-r_*^{\rm surface}|$ are phenomenological round-trip scales in a declared coordinate model, not observed echoes.

### 11.14 Cosmological transfer and forecast {#section-11-14}

For the flat expanding FLRW comparison of §9.4, with present scale factor one, comoving endpoints and transparent photon-conserving propagation,

$$\begin{equation}
 \mathrm{ExpRate}=\dot a/a,\qquad
 \chi(z)=c\int_0^z\frac{dz'}{\mathrm{ExpRate}(z')},\qquad
 d_L(z)=(1+z)\chi(z)
\end{equation} \tag{11.28}$$

uses the source's spatially flat distance relation. Other curvature assumptions change the transverse distance. For a statistically homogeneous and isotropic dimensionless contrast $\delta$, let $k=|\mathbf k|$ denote the wavenumber, $\delta_D$ the three-dimensional Dirac delta and $P_\delta(k)$ the power spectrum in volume units. The linear transfer $T(k,t)$ acts on the initial mode $\delta_{\rm init}(k)$. For the angular auto-spectrum $C_\ell$, supply a dimensionless scalar source with dimensionless power $\mathcal P(k)$ per logarithmic interval in $k$ and multipole response $\Delta_\ell(k)$ to that same source. For positive wavenumbers the relations in "Cosmological Observation Windows" read

$$\begin{align}
 \langle\delta(\mathbf k)\delta(\mathbf k')^*\rangle
    &=(2\pi)^3\delta_D(\mathbf k-\mathbf k')P_\delta(k),\\
 \delta(k,t)&=T(k,t)\delta_{\rm init}(k),\\
 C_\ell&=4\pi\int\frac{dk}{k}\,\mathcal P(k)|\Delta_\ell(k)|^2.
\end{align} \tag{11.29}$$

When the angular source is this same contrast at the same epoch and normalization, the radial measure $4\pi k^2\,dk/(2\pi)^3$ gives $\mathcal P(k)=k^3P_\delta(k)/(2\pi^2)$. For a different source its own spectrum and response are required. These relations do not determine $\mathrm{ExpRate}$, $T$, $\mathcal P$ or the radiation-transfer kernel from a title or QMO address. An observable window $O_W=\int W O$ requires a specified measure and normalization; it is not itself a physical field or a measurement.

The source's linear growth comparison

$$\begin{equation}
 \ddot D+2\mathrm{ExpRate}\dot D-4\pi G_{\rm eff}\rho_mD=0
\end{equation} \tag{11.30}$$

is model- and regime-dependent. It does not define a new native $G_{\rm eff}$ or prove a scale-independent growth law. A lensing convergence $\kappa=\int W_\kappa(\chi)\delta(\chi)d\chi$ similarly needs its source distribution and geometric approximation. Cross-data inference must retain shared covariance; multiplying separate likelihoods is justified only by the corresponding conditional independence.

### 11.15 Dark-sector interpretation and representation limits {#section-11-15}

"Dark-Matter and Holographic Predictions" compares spherical rotation, projected density, lensing, two-point statistics and holographic language. A density profile $\rho(r)=\rho_s f(r/r_s;\vartheta)$ is a parameterization. The projected surface density $\Sigma_{\rm lens}$ and $\kappa=\Sigma_{\rm lens}/\Sigma_{\rm crit}$ do not select a unique dark-matter ontology without a full source model. The current galactic qualification retains rotational motion and does not identify a nonzero constant-angular-velocity field with the gradient of a globally smooth scalar phase. No unapproved $C/r^2$ angular-velocity law is imposed here to force that identification.

A proposed encoding $\mathcal E:\mathrm{BdyCodeDom}_{\rm boundary}\to
\mathrm{BulkTarget}_{\rm bulk}$ needs its admitted states, norm, error and reconstruction conditions. An information statistic $I(A;B)=S(A)+S(B)-S(AB)$ requires a specified state space and entropy; an analogy with a holographic boundary does not supply these data. This chapter does not turn an unexplained astronomical residual into a unique mechanism.

## 11.16 Statistical dependence and physical instruments {#section-11-16}

Centered-signal correlation and discrete mutual information are

$$\begin{align}
 C_{ij}&=\frac{\langle x_ix_j\rangle}
              {\sqrt{\langle x_i^2\rangle\langle x_j^2\rangle}},\\
 I(X;Y)&=\sum_{x,y}p(x,y)
               \log\frac{p(x,y)}{p(x)p(y)}.
\end{align} \tag{11.31}$$

Nonzero variances, probability normalization and the support convention are required. Temporal dependence, shared drivers, measurement artifacts, estimator bias and finite-sample effects prevent an association statistic from silently becoming a causal mechanism. An instrument model separates the target signal, measurand, response, noise, calibration and sampling. A lower modeled noise floor is not a detection. Blind injections, background measurements, environmental vetoes, calibration drift, dynamic range and independent replication supply distinct evidence; a favorable fit cannot replace them.

## 11.17 Completing the conditional test mathematics {#section-11-17}

The following arguments derive the response, conservation and inference identities used in a physical comparison. Each result retains its assumptions; no new observation is asserted by these mathematical calculations.

### 11.18 Coupled response and finite-dimensional stability {#section-11-18}

"Gravity, Matter, and Field Coupling", §§78.14--78.16, gives a response interface, not a recovered constitutive law:

$$\begin{equation}
 \mathcal R_{\rm geo}:\mathcal X_\chi\times\mathcal X_{\rm geo}
 \longrightarrow\mathcal Y_{\rm geo},\qquad
 \delta y=D\mathcal R_{\rm geo}|_0(\delta\chi,\delta x).
\end{equation} \tag{11.32}$$

The derivative requires a differentiable map and admitted tangent vectors; units, coefficients and physical realization still have to be supplied. If a particular realization produces a finite-dimensional autonomous system $\dot z=Az$, its solution is $z(t)=e^{tA}z(0)$ and its exact asymptotic stability criterion is

$$\begin{equation}
 \max_{\lambda\in\sigma(A)}\operatorname{Re}\lambda<0.
\end{equation} \tag{11.33}$$

In complex Jordan form each block contributes $e^{\lambda t}\sum_{j=0}^{m-1}t^jN^j/j!$. A polynomial times a strictly decaying exponential is bounded by $C e^{-\alpha t}$ for a sufficiently small positive $\alpha$. Similarity and equivalence of finite-dimensional norms prove sufficiency. Conversely, suppose $Av=\lambda v$ with $v\ne0$ and $\operatorname{Re}\lambda\geq0$. The solution $e^{\lambda t}v$ has norm $e^{t\operatorname{Re}\lambda}\|v\|$, which cannot tend to zero. For a real system at least one of its real and imaginary parts then fails to decay. A nontrivial imaginary-axis Jordan block can also give polynomial growth. This argument does not prove stability of an unspecified unbounded operator, or supply the native geological coupling matrix.

### 11.19 Horizon and curvature measurements {#section-11-19}

For a null generator $\ell$ of a specified equilibrium isolated horizon, "Strong-Gravity Signatures and Open Problems", §§86.2--86.7, distinguishes

$$\begin{equation}
 \theta_{(\ell)}|_{\mathcal H}=0,\qquad
 \mathcal L_\ell A_H=0,\qquad \phi_H=\iota_H^*\phi.
\end{equation} \tag{11.34}$$

Vanishing expansion is only one ingredient of the horizon definition. For a regular cross-section transported by $\ell$, expansion is the fractional area rate: $\mathcal L_\ell dA=\theta_{(\ell)}dA$. Integration proves the area statement in the equilibrium setting; a dynamical horizon can have flux. Pullback only composes the bulk field with the inclusion. It supplies neither a generator for $\mathrm{HorizonEvol}(t):\mathrm{HorSpace}\to\mathrm{HorSpace}$ nor a survival law $\mathcal S_W:\mathcal X_{\rm in}\to\mathcal X_{\rm surv}$. Those source interface questions require their domains, generator, boundary conditions and conservation or transition statements before becoming dynamics.

For the nonrotating Schwarzschild comparison, the round horizon has radius $r_H=2GM/c^2$, hence

$$\begin{equation}
 A_H=4\pi r_H^2=16\pi G^2M^2/c^4.
\end{equation} \tag{11.35}$$

This gives the area for the assumed Schwarzschild horizon. An area alone does not establish horizon existence. Nearby freely falling test worldlines obey the source's Jacobi equation

$$\begin{equation}
 \frac{D^2\xi^\mu}{D\tau^2}
 =-R^\mu{}_{\nu\rho\sigma}u^\nu\xi^\rho u^\sigma.
\end{equation} \tag{11.36}$$

It follows by commuting covariant derivatives in a commuting variation of affinely parameterized geodesics, using the gravity chapter's curvature-sign convention. Initial separation, velocity, frame, clock and detector response are needed to infer curvature from relative acceleration. Curvature, radiation intensity and instrument counts remain different stages of a forward chain.

### 11.20 Physical normalization checks and scattering {#section-11-20}

"Parameter Choices and Physical Consistency", §§119.6--119.8, supplies three distinct checks:

$$\begin{equation}
 [\mathrm{LHS}]=[\mathrm{RHS}],\qquad
 U^\dagger U=UU^\dagger=I,\qquad
 \frac{d\sigma}{d\Omega}=|f(\theta,\phi)|^2.
\end{equation} \tag{11.37}$$

Dimensional consistency is necessary, not sufficient to prove a law. The unitarity equation applies only on its declared Hilbert space and domain; it must not replace native $\mathrm{MoteAnnih}^\dagger \mathrm{MoteAnnih}=P_s$ by a full-space identity. For the elastic scattering normalization, take a unit-amplitude incident plane wave and outgoing wave $f e^{ikr}/r$ at the same asymptotic wave number. Their incoming and radial outgoing currents are $v$ and $v|f|^2/r^2$. Dividing outgoing flux through $r^2d\Omega$ by incoming current proves the cross-section formula. Unequal channel velocities, internal states and other normalizations require the corresponding flux factors. No native interaction, asymptotic states or amplitude are inferred from this conventional calculation.

### 11.21 Residual identities and joint observations {#section-11-21}

The phase difference in "Gravitational-Wave Compatibility Program", §115.7, and parameter difference in "LIGO Observations and Comparison Maps", §116.5, are explicitly

$$\begin{equation}
 \delta\Psi(f)=\Psi_C(f)-\Psi_R(f),\qquad
 \Delta\theta_a=\theta_a^{\rm obs}-\theta_a^{\rm GR}.
\end{equation} \tag{11.38}$$

JointPrior gives the density of the common parameter before combining the instruments.

They are different from both $\delta h=h_C-h_R$ and the data residual $d-h_C$. Compatible phase conventions, waveform alignment, parameter estimators, covariance and nuisance choices precede these subtractions. The source ringdown sum uses $t-t_0$ in both damping and phase; choosing $t_0=0$ gives the chapter's single-mode component, and summing admitted components gives the full signal. That superposition assumes the stated linear mode regime, not arbitrary nonlinear merger dynamics. For conditionally independent instruments,

$$p(\vartheta\mid D_1,\ldots,D_m)
 \propto\mathrm{JointPrior}(\vartheta)\prod_kp(D_k\mid\vartheta). \tag{11.39}$$

This is Bayes' rule with a factorized conditional likelihood, not a reason to multiply already-normalized posteriors and count the prior repeatedly. When datasets share latent calibration or nuisance variables, integrate those variables in the joint model; a product of separately marginalized likelihoods generally fails. The selection efficiency $\epsilon(\vartheta)=\Pr(\mathrm{selected}\mid\vartheta)$ belongs to the population model, not to a declaration that an event was detected.

### 11.22 Projection kernels and cross-statistics {#section-11-22}

The survey window in "Cosmological Observation Windows", §§118.5 and 118.9, is a probability weight only with

$$\begin{equation}
 W\ge0,\quad\int_0^\infty W(z)\,dz=1,\quad
 O_W=\int_0^\infty W(z)O(z)\,dz.
\end{equation} \tag{11.40}$$

If $m\le O\le M$ on its support, positivity and normalization imply $m\le O_W\le M$. Signed filters and unnormalized transfers have no such averaging bound. Selection, tracer bias, beam, initial conditions and nonlinear evolution remain distinct inputs.

For "Dark-Matter and Holographic Predictions", §§124.5--124.6, use the chapter's Fourier covariance and

$$\delta(\mathbf x)=\int\frac{d^3k}{(2\pi)^3}\,\delta(\mathbf k)
 e^{i\mathbf k\cdot\mathbf x}. \tag{11.41}$$

Substitution gives

$$\begin{equation}
 \xi(\mathbf r)=\langle\delta(\mathbf x)\delta(\mathbf x+\mathbf r)\rangle
 =\int\frac{d^3k}{(2\pi)^3}P(\mathbf k)e^{i\mathbf k\cdot\mathbf r}.
\end{equation} \tag{11.42}$$

Reality and homogeneity make the spectrum even, so the opposite Fourier sign is equivalent. Isotropy is needed to reduce the arguments to $r,k$. The source sky cross-statistic is

$$\begin{equation}
 C_{XY}(\ell)=\langle X_{\ell m}Y_{\ell m}^*\rangle_m.
\end{equation} \tag{11.43}$$

Cauchy--Schwarz on the finite $m$ sum bounds its magnitude squared by the product of auto-powers. Masks, correlated noise and unequal transfers change estimators and covariance; the bound neither removes them nor identifies a unique dark-sector mechanism.

### 11.23 Forecast calibration, proper scoring and replication {#section-11-23}

The interval and calibration conditions in "Prediction Registry and Freeze Protocol", §§121.4 and 121.8, are

$$\begin{equation}
 \Pr(O_{\rm new}\in I_{1-\alpha}\mid\mathcal I)=1-\alpha,
 \qquad \Pr(Y=1\mid\widehat p=p)=p.
\end{equation} \tag{11.44}$$

The information, model, forecast population, interval construction and meaning of coverage must be stated. Conditional probability under one model is not automatically repeated-sampling coverage under another. Binning, dependence, sample size and covariate shift constrain empirical calibration assessment. For a Bernoulli outcome with true probability $p$,

$$\begin{equation}
 \mathbb E[(q-Y)^2]=(q-p)^2+p(1-p),
\end{equation} \tag{11.45}$$

so Brier loss is minimized at $q=p$. For densities on one measured space, with the required support and integrability,

$$\begin{equation}
 \mathbb E_p[-\log q]-\mathbb E_p[-\log p]
 =\int p\log(p/q)\,d\mu\ge0.
\end{equation} \tag{11.46}$$

Jensen's inequality for $-\log$ proves the inequality; assigning zero probability to a positive-probability true event yields infinite loss. These are score properties, not proof of a physically correct probability model. Take two independent nonempty samples with independent observations and common finite first and second moments within each group. For the difference estimator in "External Data, Replication, and Falsifiability", §120.4, these assumptions give

$$\begin{equation}
 \widehat\Delta=\overline Y_1-\overline Y_0,\qquad
 \operatorname{Var}(\widehat\Delta)=\sigma_1^2/n_1+\sigma_0^2/n_0.
\end{equation} \tag{11.47}$$

Linearity of expectation proves unbiasedness for the difference of the two population means under this sampling scheme; independence removes cross-covariance. This does not remove confounding or selection. For a new replication, specify the success event, protocol P, predictive replication model Replica and prior data. The event carries the index new and the data carry the index prior in $p_{\rm rep}=\Pr(S_{\rm new}\mid P,\mathrm{Replica},D_{\rm prior})$. This probability concerns success under that protocol and model. It does not measure the truth of a verbal theory. For simple hypotheses, the likelihood ratio is $\Lambda(Y)=p(Y\mid H_1)/p(Y\mid H_0)$ on positive denominator support. Thresholding it differs from integrating parameters into a Bayes factor. Sequential boundaries require $0<A<B$, a frozen stopping rule, maximum duration and error calibration. Invalid-data and inconclusive outcomes must be specified before evaluation. Power, interval width, equivalence margins and negative results remain explicit; nonsignificance does not prove a null.

## 11.24 Model comparison in a physical experiment {#section-11-24}

A waveform comparison starts with compatible source parameters, propagation, polarizations, units and detector conventions. Frequency range, windowing, timing, orientation, duty cycle, data quality and noise estimation determine the response. Subtraction before those conventions agree need not measure a physical difference. Selection efficiency is a probability conditional on source parameters and must be included when a population is inferred from detections.

Strong-gravity observations require a metric, emission model, propagation and instrument response. A shadow-like image is not by itself a unique determination of interior ontology. Cosmological predictions additionally require initial perturbations, transfer functions, windows, beam response, selection and tracer bias: a background expansion equation does not supply them. A dark-sector residual likewise does not identify a unique mechanism, and a boundary analogy is not a demonstrated encoding channel.

Parameter inference fixes units, domains, priors, likelihoods and operator assumptions before the decision rule is applied. Training, tuning and independent test data have different roles. Replication is meaningful only for a specified success event and protocol. Negative outcomes and alternative explanations remain part of the physical comparison; selecting a favorable result after inspecting the data changes the statistical question.

### 11.25 Instrument tests {#section-11-25}

An instrument test compares a defined signal model with the measured response under an independently characterized noise law. Calibration, sampling, dynamic range and isolation determine which signals the apparatus can resolve. Blind injections test recovery without revealing the target to the analysis; background measurements test false detections; environmental vetoes and drift measurements test alternative explanations. Replication must preserve the declared decision rule and state any changed conditions. A modeled noise reduction establishes none of these measurements by itself.

### 11.26 Limits of a horizon signature {#section-11-26}

A proposed horizon signature requires a quantitative native deviation, waveform or transfer model, propagation and likelihood. A phase restriction needs its type and evolution; a proposed transition needs its state domain and a dynamical argument. Instrument response, noise, selection and population models determine how the prediction could be tested. Isolation of a subsystem is not an evaporation calculation, and a theoretical signature is not a detection.

## 11.27 Mathematical scope and empirical interpretation {#section-11-27}

The native spin-two and sector-based stress-energy constructions retain their stated mathematical domains. The adopted phase--chromatic action has its full interacting variation and conservation identity in the gravitational development; it is not merely an isolated stress-sign repair. None of those calculations substitutes for an observational comparison.

The finite mote maps obey $\mathrm{MoteAnnih}^\dagger \mathrm{MoteAnnih}=P_s$, not an identity on the entire two-dimensional chirality space. The candidate White-State Core coupling remains distinct from an established native dynamical correspondence. Quantum-kernel results using the explicitly stated additional assumption retain that assumption; a numerical or software check does not manufacture a missing proof.

The real symmetric SLD metric is the real part of the complex tensor in (11.12), with the same normalization. The classical forecast in (11.11) instead uses a measurement model. No general equality follows. Likewise, the mass construction retains its conditions on $\rho_{\rm mode}$, its zero-mode sector $\mathcal H_0$ and mixed-mode compatibility. A spectral result does not assign a physical identity to every mixed mode automatically.

The Atlas of Becoming results and counterexamples are integrated in the mathematical corpus. Their finite or conditional claims are presented with their hypotheses, without treating historical computational receipts as new experiments. Across these cases, mathematical construction, numerical illustration, calibrated prediction and independent observation remain separate achievements.

## 11.28 Further mathematical specializations {#section-11-28}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 11.29 Measurement model {#section-11-29}

An observational comparison requires a map from theoretical state to measured data,

$$y=h(x;\theta)+\epsilon. \tag{11.48}$$

The instrument response, units, calibration, selection function, and noise distribution must accompany the model.

## 11.30 Residual definition {#section-11-30}

For predicted and observed vectors, the residual is

$$r=y_{\mathrm{obs}}-y_{\mathrm{pred}}(\theta). \tag{11.49}$$

Residual interpretation depends on covariance, model adequacy, preprocessing, and the construction of the prediction.

## 11.31 Covariance-weighted discrepancy {#section-11-31}

For a real symmetric positive-definite covariance matrix, a standard quadratic discrepancy is

$$\chi^2(\theta)=r^{\mathsf T}\Sigma^{-1}r. \tag{11.50}$$

A numerical value is meaningful only when distributional and independence assumptions are examined.

## 11.32 Likelihood comparison {#section-11-32}

For conditionally Gaussian residuals, the log likelihood contains

$$\log\mathcal L(\theta)=-\frac{1}{2}r^{\mathsf T}\Sigma^{-1}r-\frac{1}{2}\log|\Sigma|+C. \tag{11.51}$$

Likelihood support remains conditional on the observation and error models and is not proof of the underlying ontology.

## 11.33 Held-out predictive risk {#section-11-33}

Generalization can be assessed on observations excluded from fitting,

$$R_{\mathrm{test}}=\frac{1}{n_{\mathrm{test}}}\sum_{i\in D_{\mathrm{test}}}\ell(\widehat f(x_i),y_i). \tag{11.52}$$

Split construction, leakage control, hyperparameter selection, and uncertainty must be documented.

## 11.34 Predeclared falsification region {#section-11-34}

A falsifiable test specifies a rejection region before examining the outcome,

$$\mathcal R_\alpha=\{y:T(y)\ge c_\alpha\},\qquad P_{H_0}(Y\in\mathcal R_\alpha)\le\alpha. \tag{11.53}$$

A failed threshold is not automatically theory-wide falsification unless auxiliary assumptions and scope are explicit.

## 11.35 Sensitivity analysis {#section-11-35}

Dependence on parameters can be summarized locally by

$$S_{ij}=\frac{\partial\log O_i}{\partial\log\theta_j}. \tag{11.54}$$

Equation (11.54) holds for positive differentiable observables and parameters. At a zero or sign change use a separately defined sensitivity instead of a logarithmic derivative. Structural nonidentifiability and nonlinear regime changes require analyses beyond a local derivative.

## 11.36 Interpretation and scope {#section-11-36}

Mathematical validity establishes consequences of stated assumptions. Empirical validation additionally requires a measurement map, data and a comparison that can discriminate relevant alternatives. A fitted model need not be uniquely identified, and internal consistency does not substitute for independent measurements or replication.

## 11.37 Polarization decomposition {#section-11-37}

A metric strain observed along a line of sight may be decomposed into polarization tensors,

$$h_{ij}(t,\mathbf n)=\sum_Ah_A(t,\mathbf n)e^A_{ij}(\mathbf n). \tag{11.55}$$

The allowed polarization set depends on the theory and must not be assumed for an untyped candidate model.

## 11.38 Detector response {#section-11-38}

For a detector with antenna responses, the measured strain is modeled by

$$h_d(t)=\sum_AF_d^A(\mathbf n,\psi)h_A(t-\tau_d). \tag{11.56}$$

Calibration, timing, orientation, duty cycle, and data-quality choices are part of the observational map.

## 11.39 Noise-weighted inner product {#section-11-39}

The real signals $a$ and $b$ are compared over the positive frequency band. Tildes denote Fourier transforms and the overbar denotes complex conjugation. The noise power spectrum $S_n$ uses the one-sided convention of §11.153.

Use the weighted space of Fourier restrictions in (11.17), with strictly positive finite noise density almost everywhere on the band. For two such elements the pairing is

$$(a\mid b)=4\operatorname{Re}\int_{f_{\min}}^{f_{\max}}\frac{\widetilde a(f)\overline{\widetilde b(f)}}{S_n(f)}\,df. \tag{11.57}$$

Equation (11.57) holds for real time-domain signals, a positive-frequency band, and a one-sided noise power spectral density. If $S_n^{(2)}$ denotes a two-sided density, $S_n=2S_n^{(2)}$ for positive frequencies; the equivalent full-line expression has no factor four. Frequency range, windowing, noise estimation, and nonstationarity affect the result.

## 11.40 Matched-filter signal-to-noise ratio {#section-11-40}

For data $d$ in the weighted space of (11.57) and a fixed matching template $h$ with $0\lt(h\mid h)\lt\infty$, a normalized linear filter maximizing the signal-to-noise ratio under the stationary additive noise model of §11.154, restricted to this band, is

$$\rho(d;h)=\frac{(d\mid h)}{\sqrt{(h\mid h)}}. \tag{11.58}$$

A high score supports compatibility with the template under the noise model; it does not establish unique theory identity.

## 11.41 Waveform mismatch {#section-11-41}

For a nonempty family of time and phase shifts, require positive finite band norms for the first waveform and each shifted template. When the optimum is attained the normalized mismatch is

$$\mathcal M=1-\max_{t_c,\phi_c}\frac{(h_1\mid h_2(t_c,\phi_c))}{\sqrt{(h_1\mid h_1)(h_2(t_c,\phi_c)\mid h_2(t_c,\phi_c))}}. \tag{11.59}$$

The two arguments shift the template in time and phase. Specify the noise spectrum and the admitted shifts for (11.59) and (11.123). Both use the norm on the restricted band and a supremum if the maximum is not attained.

## 11.42 Phase residual {#section-11-42}

A frequency-dependent phase deviation may be parameterized as

$$\delta\Psi(f)=\Psi_{\mathrm{candidate}}(f)-\Psi_{\mathrm{reference}}(f). \tag{11.60}$$

A candidate program must derive this quantity from its dynamics rather than fit an arbitrary residual after inspection.

## 11.43 Propagation modification {#section-11-43}

In units with light speed one, taking the dispersion scale to be a positive reference wavenumber, a model-independent dispersion scaffold can be written

$$\omega^2=k^2+\sum_{n}a_n\frac{k^n}{\mathrm{DispScale}^{n-2}}. \tag{11.61}$$

Coefficients, dimensions, stability, causality, and applicable regime require a theory-specific derivation.

## 11.44 Ringdown comparison {#section-11-44}

A damped-mode waveform may be represented by

$$h(t)=\sum_nA_ne^{-(t-t_0)/\tau_n}\cos\!\left(\omega_n(t-t_0)+\phi_n\right). \tag{11.62}$$

Mode frequencies and damping times must be predicted, not selected solely to improve fit.

## 11.45 Model comparison {#section-11-45}

Posterior odds between candidate and reference models obey

$$\frac{p(H_c\mid d)}{p(H_r\mid d)}=\frac{p(d\mid H_c)}{p(d\mid H_r)}\frac{p(H_c)}{p(H_r)}. \tag{11.63}$$

Prior volume, selection effects, waveform systematics and calibration uncertainty must be included in the analysis.

## 11.46 Discriminating power {#section-11-46}

Agreement with gravitational-wave data would not uniquely confirm aera. Standard general-relativistic behavior and competing modifications can occupy overlapping observational regions.

## 11.47 Generation boundary {#section-11-47}

The current realization ansatz is

$$h_{\mu\nu}=h^{(0)}_{\mu\nu}+\sum_a\epsilon_a h^{(a)}_{\mu\nu},
\quad
\delta g^{(\tau)}_{\mu\nu}=\alpha(\partial_\mu\bar\tau\partial_\nu\delta\tau+\partial_\mu\delta\tau\partial_\nu\bar\tau). \tag{11.64}$$

The second formula is the first variation of the phase-gradient metric contribution with fixed $\alpha$, not a standalone native spin-2 generator. The first is a chromatic correction family. Initial/boundary data, coefficients, source evolution and asymptotic radiation are still required to obtain a detector-ready signal. A complete calibrated generator is not supplied by the displayed families alone.

When the adopted phase--chromatic action is used for the waveform source, its complete stress includes the mixed term and its scalar equations are the action-derived residuals in §2.10, equations (2.27)–(2.30), corresponding to the "Derivative interaction" section of "Gravity, Matter, and Field Coupling". The historical printed coupled equations are not interchangeable with them: even with zero potentials, they omit terms detected by the source's fixed-background counterexamples. A radiation calculation must evolve one consistent branch and include its ER contribution if present; a known source-sector variation alone does not determine a complete waveform or a detector fit.

## 11.48 Propagation boundary {#section-11-48}

FreqSqCorr is the proposed correction to the square of the propagation frequency at a given wave number. RingShift is the proposed correction added to the general-relativistic ringdown frequency of mode n. Each name includes the full additive change. FreqSqCorr has units of inverse time squared and RingShift has units of inverse time.

Current propagation and ringdown proposals include

$$\omega^2=k^2+\mathrm{FreqSqCorr}_{\tau,\chi,ER}(k),
\qquad \omega_n=\omega_n^{(\mathrm{GR})}+\mathrm{RingShift}_n^{(W)}. \tag{11.65}$$

These are readable realization families in units $c=1$; their correction functions remain instance-dependent. They must not be equated automatically with the native discrete-depth relation $4\sin^2(\mathrm{StepPhase}/2)=\mathrm{GraphSpeed}^2\lambda$: that frequency is conjugate to update depth, and a Time-Shell map plus calibrated scales is required before converting it to detector time. Distance, attenuation, lensing and polarization transport still belong to the full propagation model.

## 11.49 Detector response {#section-11-49}

A theory waveform becomes detector data through an instrument response, calibration and noise model. Those operations must be included before a comparison is meaningful.

## 11.50 Interpretation and scope {#section-11-50}

A detector-ready gravitational-wave calculation requires source evolution, propagation, polarizations, calibration and noise treatment. The native waveform and metric-variation families above, together with the adopted consistent source-sector dynamics, provide inputs to that calculation. They do not yet supply a fully evaluated calibrated radiation waveform or an observational confirmation.

## 11.51 Detector-data model {#section-11-51}

A gravitational-wave data stream can be represented by

$$d_k(t)=\sum_AF_k^Ah_A(t-\tau_k)+n_k(t). \tag{11.66}$$

Response functions, timing, calibration, and noise require instrument-specific provenance.

## 11.52 Noise-weighted comparison {#section-11-52}

On the same weighted space of band restrictions as in (11.17), with finite positive noise density almost everywhere, use the inner product

$$(a\mid b)=4\operatorname{Re}\int_{f_{\min}}^{f_{\max}}\frac{\widetilde a(f)\overline{\widetilde b(f)}}{S_n(f)}\,df. \tag{11.67}$$

Equation (11.67) holds with the one-sided positive-frequency PSD convention of (11.57). A two-sided PSD cannot be substituted while retaining the factor four. It supplies a comparison map, not a recovered aera observational result.

## 11.53 Gaussian likelihood scaffold {#section-11-53}

For data and predicted signals in the space of (11.67), assume a fixed finite Gaussian data model with the stated noise weighting. With a common normalization constant $C$, the residual gives

$$\log\mathcal L(\vartheta)=-\frac{1}{2}(d-h(\vartheta)\mid d-h(\vartheta))+C. \tag{11.68}$$

Here $C$ is additive in the log likelihood. When the weight depends on parameters, evaluate the full quadratic form and the corresponding Gaussian normalization as in (11.5). Waveform systematics, priors, calibration and non-Gaussian noise must be examined.

## 11.54 General-relativistic consistency residual {#section-11-54}

A parameter-level consistency diagnostic can be written

$$\Delta\theta_a=\theta_a^{\mathrm{obs}}-\theta_a^{\mathrm{GR}}. \tag{11.69}$$

The reference prediction, estimator, covariance, and allowed nuisance parameters determine its meaning.

## 11.55 Parameterized deviation {#section-11-55}

A candidate waveform phase can be compared through

$$\Psi(f)=\Psi_{\mathrm{GR}}(f)+\sum_j\delta\varphi_jb_j(f). \tag{11.70}$$

Basis functions and coefficients provide a testing language; they do not derive aera corrections.

## 11.56 Observational graph scaffold {#section-11-56}

A provenance-aware observation graph can be modeled as

$$G_{\mathrm{obs}}=(V_{\mathrm{claim}}\cup V_{\mathrm{data}}\cup V_{\mathrm{analysis}},E_{\mathrm{supports}}\cup E_{\mathrm{tests}}). \tag{11.71}$$

Edge types must preserve direction and status; a dependency edge cannot substitute for a statistical result.

## 11.57 Selection efficiency {#section-11-57}

An observational pipeline must account for detection efficiency,

$$\epsilon(\vartheta)=P(\mathrm{selected}\mid\vartheta). \tag{11.72}$$

Population conclusions require this function or a justified equivalent.

## 11.58 Falsifiable predictions {#section-11-58}

Each proposed prediction needs an observable, parameter range, uncertainty, test statistic and falsifying outcome specified before data inspection.

## 11.59 Multi-instrument combination {#section-11-59}

Conditionally independent observations may be combined through

$$p(\vartheta\mid D_1,\ldots,D_m)\propto p(\vartheta)\prod_{k=1}^{m}p(D_k\mid\vartheta). \tag{11.73}$$

Shared calibration, population assumptions, and correlated systematics invalidate naive factorization.

## 11.60 Pipeline and future-observation boundary {#section-11-60}

The current observational module supplies the model families

$$g^{\mathrm{eff}}_{\mu\nu}=g_{\mu\nu}+\alpha\partial_\mu\tau\partial_\nu\tau+\sum_a\beta_a\chi_a g_{\mu\nu},
\quad \theta(\omega)=\theta_{\mathrm{GR}}+\Delta\theta_\chi(\omega),
\quad \Delta\varphi=\int k_\mu\partial^\mu\tau\,ds. \tag{11.74}$$

These families do not specify the correction functions, all units and normalization, an instrument likelihood, or an executed observation. In particular the phase integral must be dimensionless under a declared phase/wave-vector/curve-parameter convention. The lensing angle and phase are observable targets only after those choices and a source solution are provided.

## 11.61 Interpretation and scope {#section-11-61}

Theory enters a gravitational-wave comparison through a waveform, propagation model and detector response. Data, noise and calibration determine the likelihood. The formulas here define that chain conditionally; they do not report an executed observation or establish a uniquely confirmed native model.

## 11.62 Compactness {#section-11-62}

A dimensionless compactness parameter is

$$\mathcal C=\frac{GM}{Rc^2}. \tag{11.75}$$

Radius choice and model interpretation must be explicit for horizon-scale objects.

## 11.63 Angular-scale comparison {#section-11-63}

For a characteristic length and angular-diameter distance,

$$\theta_*=\frac{R_*}{D_A}. \tag{11.76}$$

Image reconstruction, scattering, emission geometry, and calibration mediate any comparison with horizon-scale structure.

## 11.64 Orbital-frequency scaffold {#section-11-64}

For the spherical weak-field comparison of (11.23), with M the enclosed mass, the circular-orbit frequency obeys

$$\Omega^2=\frac{GM}{r^3}. \tag{11.77}$$

Strong-field corrections and spin must be derived within the chosen spacetime model.

## 11.65 Ringdown modes {#section-11-65}

A damped-mode signal may be represented by

$$h(t)=\sum_nA_ne^{-t/\tau_n}\cos(\omega_nt+\phi_n). \tag{11.78}$$

Mode spectra become a theory test only when frequencies and damping times are independently predicted.

## 11.66 Horizon-area comparison {#section-11-66}

For the nonrotating Schwarzschild reference of (11.35),

$$A_H=16\pi\frac{G^2M^2}{c^4}. \tag{11.79}$$

A candidate geometry must specify whether a corresponding horizon exists and which parameters determine its area.

## 11.67 Lensing map {#section-11-67}

A generic image-plane mapping is

$$\boldsymbol\beta=\boldsymbol\theta-\boldsymbol\alpha(\boldsymbol\theta). \tag{11.80}$$

Deflection, source emission, transfer, and instrument response must be modeled jointly.

## 11.68 Radiative transfer {#section-11-68}

In a local transfer frame, with emissivity and absorption defined in that frame and without scattering, specific intensity satisfies

$$\frac{dI_\nu}{ds}=j_\nu-\alpha_\nu I_\nu.$$

The same relation is displayed in equation (11.25).

Plasma emissivity and absorption can mimic or conceal geometric signatures. Along a curved-space ray the locally measured frequency can change; invariant transport is formulated using $I_\nu/\nu^3$, together with consistently transformed coefficients and an affine parameter. Equation (11.25) alone does not include gravitational redshift.

## 11.69 Curvature diagnostic {#section-11-69}

For a declared spacetime, a coordinate-invariant curvature scalar is

$$K=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}. \tag{11.81}$$

A scalar can diagnose geometry but is not itself a detector observable without a physical coupling map.

## 11.70 Observable residual {#section-11-70}

A strong-gravity comparison may use

$$r_O=O_{\mathrm{obs}}-O_{\mathrm{model}}(\vartheta). \tag{11.82}$$

Covariance, nuisance parameters, selection effects, and alternative astrophysical models determine the residual's significance.

## 11.71 Observable-map boundary {#section-11-71}

Current GR/QMO supplies native black-hole data $(K_H,\mathrm{HorDatum},C_H,W_H,R_{\mathrm{out}})$, the associated horizon invariant, and readable thermodynamic targets described in Chapter 3. Its wave realization further proposes

$$\omega_n=\omega_n^{(\mathrm{GR})}+\mathrm{RingShift}_n^{(W)},
\qquad \Delta t_{\mathrm{echo}}\sim2\int_{r_W}^{r_{\mathrm{peak}}}\frac{dr}{f(r)}. \tag{11.83}$$

For this static radial model take f to be the positive magnitude of the radial coordinate speed of light between the inner reflector and the outer barrier. The delay then gives the coordinate round-trip time as in (2.440), with $c=1$; a physical time scale restores the corresponding factor of $1/c$ when the integral is a length. Existence and convergence require a specified integration region and radial speed, and a reflecting or scattering mechanism is necessary for an echo. No echo amplitude, damping correction, unique metric, or complete instrument forward model follows from the delay estimate alone. The source explicitly retains microstate counting and evaporation calculations as open.

## 11.72 Object-identity boundary {#section-11-72}

A compact or shadow-like observable does not uniquely establish a black-hole ontology,

$$\mathrm{Compact\,Observable}\;\not\Rightarrow\;\mathrm{Unique\,Black\,Hole\,Model}. \tag{11.84}$$

Competing geometries and astrophysical environments must be compared.

## 11.73 Theory-data boundary {#section-11-73}

Curvature and image data occupy different layers,

$$K[g]\;\not\equiv\;I_\nu^{\mathrm{detector}}. \tag{11.85}$$

A radiative and instrumental forward model is required between them.

## 11.74 Interpretation and scope {#section-11-74}

A strong-gravity comparison needs a spacetime solution, emission and propagation model, instrument response and treatment of astrophysical alternatives. A horizon invariant, ringdown correction family or delay estimate alone cannot determine the measured image or signal. No black-hole observation or numerical observational constraint is claimed here.

## 11.75 Expansion history {#section-11-75}

The background expansion rate is defined by

$$\mathrm{ExpRate}(t)=\frac{\dot a(t)}{a(t)}. \tag{11.86}$$

A candidate framework must derive the scale factor dynamics and parameter content before comparison.

## 11.76 Comoving distance {#section-11-76}

In the expanding flat reference setting of (11.28),

$$\chi(z)=c\int_0^z\frac{dz'}{\mathrm{ExpRate}(z')}. \tag{11.87}$$

Curvature and model-specific propagation alter distance relations.

## 11.77 Luminosity distance {#section-11-77}

In the same reference setting,

$$d_L(z)=(1+z)\chi(z). \tag{11.88}$$

Calibration, source evolution, selection, lensing, and opacity enter observational inference.

## 11.78 Redshift window {#section-11-78}

A normalized survey window satisfies

$$\int_0^\infty W(z)\,dz=1,\qquad W(z)\ge0. \tag{11.89}$$

The window records sensitivity and selection; it is not a physical field of the theory.

## 11.79 Perturbation spectrum {#section-11-79}

For a statistically homogeneous and isotropic dimensionless contrast, the three-dimensional power $P_\delta(k)$ in (11.29) has units of volume and obeys

$$\left\langle\delta(\mathbf k)\delta^*(\mathbf k')\right\rangle=(2\pi)^3\delta_D(\mathbf k-\mathbf k')P_\delta(k). \tag{11.90}$$

Initial conditions, transfer, nonlinear evolution, and tracer bias must be specified.

## 11.80 Transfer function {#section-11-80}

The linear transfer $T(k,z)$ gives the mode at redshift $z$ from its initial value

$$\delta(k,z)=T(k,z)\delta_{\mathrm{init}}(k). \tag{11.91}$$

A framework-specific transfer function requires derived evolution equations and initial data.

## 11.81 Angular projection {#section-11-81}

For a supplied dimensionless scalar source, let $\mathcal P(k)$ be its power per logarithmic interval and $\Delta_\ell(k)$ the response to that source at multipole $\ell$. With the normalization of (11.29), the angular auto-spectrum integrates over positive wavenumbers

$$C_\ell=4\pi\int\frac{dk}{k}\,\mathcal P(k)|\Delta_\ell(k)|^2. \tag{11.92}$$

The source kernel, transfer function, window, and instrumental beam belong to the forward model.

## 11.82 Windowed observable {#section-11-82}

A redshift-dependent quantity can be projected as

$$O_W=\int_0^\infty W(z)O(z)\,dz. \tag{11.93}$$

Different windows can yield different effective observables from the same underlying model.

## 11.83 Forecast information {#section-11-83}

For Gaussian data with parameter-dependent mean and parameter-independent positive-definite covariance, a Fisher scaffold is

$$F_{ij}=\frac{\partial\mu^{\mathsf T}}{\partial\theta_i}\Sigma^{-1}\frac{\partial\mu}{\partial\theta_j}. \tag{11.94}$$

If the covariance also depends on the parameters, add the term $\tfrac12\operatorname{Tr}(\Sigma^{-1}\Sigma_{,i}\Sigma^{-1}\Sigma_{,j})$. Differentiate the Gaussian log density, including the log determinant, then take the expectation of products of scores. The score term from the mean derivative is linear in the centered residual and the covariance term is centered quadratic. Their mixed moment vanishes by Gaussian symmetry. Of the three fourth-moment pairings in the quadratic product, centering cancels one and the two equal cross-pairings give the displayed half trace. Forecasts depend on fiducial model, survey assumptions, nuisance parameters, and covariance accuracy.

## 11.84 Dynamical input and observation {#section-11-84}

The distance, window and statistical formulas provide conditional comparisons. The current native density and averaging family in (11.95), and the variations of the adopted interacting action in (11.96)--(11.97), are mathematical inputs. None alone constitutes a completed cosmological prediction without the remaining model and initial data.

## 11.85 Perturbation-window boundary {#section-11-85}

The current horizon/large-scale module contains the first-order chromatic density proposal

$$\delta\rho_\chi\approx \mathrm{ChromMetric}^{ab}\dot{\mathrm{ChromField}}_{a,0}\delta\dot{\mathrm{ChromField}}_b+\partial_aU(\boldsymbol\chi_0)\delta\mathrm{ChromField}_a,
\qquad \mathcal W_{IJ}\sim\langle W_{ij}\rangle_{\mathrm{coarse\text{-}grained}}. \tag{11.95}$$

The density expression is the variation of $\rho_\chi=\tfrac12\mathrm{ChromMetric}^{ab}\dot\chi_a\dot\chi_b+U$ on a homogeneous background with fixed symmetric field-space coefficients and no perturbation of the lapse. If $\mathrm{ChromMetric}^{ab}$ varies, the additional term $\tfrac12\delta \mathrm{ChromMetric}^{ab}\dot\chi_{a,0}\dot\chi_{b,0}$ is required; metric/time slicing variations likewise cannot be discarded silently. These formulas supply native perturbation and averaging families, not initial conditions, a transfer function, a normalized power spectrum, or a survey fit.

Equation (11.95) is only the chromatic contribution. On a homogeneous unit-lapse background, the adopted complete local scalar sector has

$$\rho_{\tau\chi}=\tfrac12\beta\dot\tau^2+\tfrac12\mathrm{ChromMetric}^{ab}\dot{\mathrm{ChromField}}_a\dot{\mathrm{ChromField}}_b
+\gamma b^a\dot\tau\dot{\mathrm{ChromField}}_a+W_\tau+U,
\qquad b^a=\mathrm{ChromMetric}^{ab}\mathrm{ChromField}_b. \tag{11.96}$$

In (11.96–97), the paired phase and chromatic indices denote the total scalar density and its variation. Both already include the mixed term. A dot differentiates a field in time. In the variation, a zero marks evaluation on the chosen background, including evaluation of the field metric there.

At fixed lapse and fixed constants $\beta,\gamma$, its first variation is

$$\begin{aligned}
\delta\rho_{\tau\chi}={}&\beta\dot\tau_0\delta\dot\tau
+\mathrm{ChromMetric}^{ab}_0\dot{\mathrm{ChromField}}_{a,0}\delta\dot{\mathrm{ChromField}}_b
+\tfrac12\delta \mathrm{ChromMetric}^{ab}\dot{\mathrm{ChromField}}_{a,0}\dot{\mathrm{ChromField}}_{b,0}\\
&+\gamma\bigl(\delta b^a\dot\tau_0\dot{\mathrm{ChromField}}_{a,0}
+b^a_0\delta\dot\tau\dot{\mathrm{ChromField}}_{a,0}
+b^a_0\dot\tau_0\delta\dot{\mathrm{ChromField}}_a\bigr)
+W_\tau'\delta\tau+U_{,a}\delta\mathrm{ChromField}_a,
\end{aligned} \tag{11.97}$$

where $\delta b^a=\delta \mathrm{ChromMetric}^{ab}\mathrm{ChromField}_{b,0}+\mathrm{ChromMetric}^{ab}_0\delta\mathrm{ChromField}_b$. Each term follows by the product rule, with $W_\tau=V/2$ for the adopted Module 4 branch. Potential, phase, and interaction variations cannot be omitted from a claim about the *total* scalar density. Lapse, slicing, coupling-parameter or additional-sector perturbations add their own variations. This local perturbative identity supplies no initial spectrum or observational result.

## 11.86 Selection windows {#section-11-86}

A window describes sensitivity or weighting. Observed data additionally require an instrument and a recorded measurement; the window is not itself the observation.

## 11.87 Interpretation and scope {#section-11-87}

A cosmological observable depends jointly on background dynamics, perturbations, transfer, selection windows and instrument response. The current scalar density variations are defined mathematical inputs. A survey prediction still requires a specified solution, initial spectrum and statistical comparison; no completed survey result follows from the local variations alone.

## 11.88 Parameter vector {#section-11-88}

The quantities allowed to vary in an analysis can be collected as

$$\boldsymbol\theta=(\theta_1,\ldots,\theta_n),\qquad \boldsymbol\theta\in\Theta. \tag{11.98}$$

The parameter space must specify dimensions, allowed domains, priors or constraints, and conventions before estimation is meaningful.

## 11.89 Likelihood-based estimation {#section-11-89}

For specified data and a probabilistic forward model, suppose the likelihood attains a unique maximum. Writing arg max for this maximizing parameter, the estimate is

$$\widehat{\boldsymbol\theta}_{\mathrm{ML}}=\arg\max_{\boldsymbol\theta\in\Theta}p(D\mid\boldsymbol\theta,\mathcal M). \tag{11.99}$$

With ties use the set membership in (11.6). Without attainment there is no such estimate. In every case specify the likelihood, nuisance treatment, identifiability analysis and optimization procedure.

## 11.90 Posterior estimation {#section-11-90}

Bayesian updating is represented by

$$p(\boldsymbol\theta\mid D,\mathcal M)=\frac{p(D\mid\boldsymbol\theta,\mathcal M)p(\boldsymbol\theta\mid\mathcal M)}{p(D\mid\mathcal M)}. \tag{11.100}$$

Prior, likelihood, evidence approximation, sampling diagnostics, and posterior summaries belong in the frozen analysis record.

## 11.91 Dimensional consistency {#section-11-91}

Every equality intended as a physical equation must satisfy the necessary condition

$$[\mathrm{LHS}]=[\mathrm{RHS}]. \tag{11.101}$$

Dimensional agreement can reject malformed expressions, but it neither proves a derivation nor selects a unique physical law.

## 11.92 Unitarity {#section-11-92}

For a genuinely unitary operator on a specified Hilbert space,

$$U^{\dagger}U=UU^{\dagger}=I. \tag{11.102}$$

Equation (11.102) holds for a surjective unitary on that Hilbert space. For the native admissible-sector contract $U_A^{\dagger}U_A=P_A$, norm preservation holds on $\operatorname{ran}(P_A)$; global surjectivity does not follow. Likewise $T_g^{\dagger}T_g=\mathrm{GravFamProj}$ makes $T_g$ an isometry only on the selected graviton sector, with inverse on its closed image, not on all readable states. Domain, inner product, boundary conditions, approximation order, and admissible subspace must be declared before applying this test.

## 11.93 Scattering consistency {#section-11-93}

For a conventional elastic-scattering normalization, the differential cross section is related to the amplitude by

$$\frac{d\sigma}{d\Omega}=|f(\theta,\phi)|^2. \tag{11.103}$$

A framework-specific scattering calculation still needs asymptotic states, flux normalization, interaction dynamics, and a bridge to measurable channels.

## 11.94 Interpretation and scope {#section-11-94}

Parameter inference requires a declared domain, dimensions, likelihood and treatment of nuisance quantities. Dimensional, unitarity and scattering tests constrain consistency within their hypotheses; parameter estimation and empirical confirmation remain separate questions. Reproducibility requires the same model and analysis choices to be stated sufficiently precisely for independent testing.

## 11.95 Preregistered hypothesis {#section-11-95}

For valid data in a predeclared two-outcome test, fix the partition before observation,

$$\mathcal Y=\mathcal Y_{\mathrm{retain}}\sqcup\mathcal Y_{\mathrm{reject}}. \tag{11.104}$$

Thresholds, nuisance handling, stopping rules, and allowed exclusions must be fixed in advance.

## 11.96 Held-out predictive risk {#section-11-96}

For a frozen predictor evaluated on unseen data,

$$\widehat R_{\mathrm{test}}=\frac{1}{n}\sum_{i=1}^{n}L\!\left(y_i,f_{\widehat\theta}(x_i)\right). \tag{11.105}$$

Training, tuning, and test partitions must remain provenance-distinct.

## 11.97 Effect estimate {#section-11-97}

A simple difference estimator has the form

$$\widehat\Delta=\overline Y_1-\overline Y_0. \tag{11.106}$$

Sampling design, uncertainty, confounding, measurement error, and estimand definition control its interpretation.

## 11.98 Evidence combination {#section-11-98}

For compatible independent estimates, an inverse-variance combination is

$$\widehat\mu=\frac{\sum_i w_i\widehat\theta_i}{\sum_i w_i},\qquad w_i=\frac{1}{s_i^2}. \tag{11.107}$$

Compatibility and independence must be assessed rather than assumed.

## 11.99 Heterogeneity {#section-11-99}

Between-study dispersion can be diagnosed by

$$Q=\sum_i w_i(\widehat\theta_i-\widehat\mu)^2. \tag{11.108}$$

Heterogeneity may reflect model variation, population differences, measurement choices, or bias.

## 11.100 Reproducibility probability {#section-11-100}

For an explicitly defined success event $S$ under protocol $P$, condition the prediction for the new replication on that protocol, the predictive model Replica and the prior data.

$$p_{\mathrm{rep}}=\Pr(S_{\mathrm{new}}\mid P,\mathrm{Replica},D_{\mathrm{prior}}). \tag{11.109}$$

A probability requires a stated model and cannot be inferred from verbal consistency alone.

## 11.101 Falsification region {#section-11-101}

Given a test statistic $T$ and threshold $c_\alpha$,

$$\mathcal F_\alpha=\{D:T(D)\ge c_\alpha\}. \tag{11.110}$$

The rejection region is meaningful only for a frozen model, sampling distribution, and error policy.

## 11.102 Multiple comparisons {#section-11-102}

For $m$ planned tests, a Bonferroni control uses

$$\alpha_i=\frac{\alpha}{m}. \tag{11.111}$$

Other justified procedures may be used, but selective reporting cannot replace a declared multiplicity rule.

## 11.103 Independent replication {#section-11-103}

Reusing identical data or implementation does not by itself constitute independent replication. The relevant independence may concern investigators, measurements, implementations or data-generating conditions, according to the claim.

## 11.104 Null-result boundary {#section-11-104}

A nonsignificant result does not establish the null hypothesis,

$$p>\alpha\;\not\Rightarrow\;H_0\ \mathrm{proved}. \tag{11.112}$$

Power, interval width, model assumptions, and equivalence margins determine what a null result can support.

## 11.105 Interpretation and scope {#section-11-105}

Replication tests a stated hypothesis through an independently justified measurement or analysis. The protocol, statistic, uncertainty and rejection rule must be specified before interpreting the outcome. Testability is distinct from a failed test, and a nonsignificant result is not proof of the null hypothesis. No new observation, fit or replication result is asserted here.

## 11.106 Prediction map {#section-11-106}

For a specified model and parameter state, a predicted observable can be written

$$\widehat O=F_{\mathcal M}(\boldsymbol\theta,X). \tag{11.113}$$

Inputs, domain, approximation order, units, and nuisance quantities must be declared.

## 11.107 Probabilistic prediction {#section-11-107}

Under the conditional independence stated after (11.9), the new observation is independent of the earlier data given the parameters and model. In this case the predictive distribution takes the form

$$p(O_{\mathrm{new}}\mid D,\mathcal M)=\int p(O_{\mathrm{new}}\mid\boldsymbol\theta,\mathcal M)p(\boldsymbol\theta\mid D,\mathcal M)\,d\boldsymbol\theta. \tag{11.114}$$

The distribution is conditional on the declared model, data, likelihood, prior, and integration procedure.

## 11.108 Prediction interval {#section-11-108}

An interval forecast may be specified by

$$\Pr\!\left(O_{\mathrm{new}}\in I_{1-\alpha}\mid\mathcal I\right)=1-\alpha. \tag{11.115}$$

The conditioning information and coverage interpretation must accompany the interval.

## 11.109 Pre-observation condition {#section-11-109}

To avoid retrospective relabeling, the freeze time must precede the observation time,

$$t_{\mathrm{freeze}}<t_{\mathrm{observation}}. \tag{11.116}$$

Embargoed or blinded data require equivalent provenance controls.

## 11.110 Proper scoring rule {#section-11-110}

For a predictive density $q$ and observed outcome $o$, the logarithmic score is

$$S_{\log}(q,o)=-\log q(o). \tag{11.117}$$

The score compares stated distributions; it does not supply missing measurement or selection models.

The score has a precise propriety theorem. Let $p,q$ be probability densities with respect to one reference measure. Assume the two expected logarithmic scores under $p$ are finite and $q>0$ wherever $p>0$, apart from null sets. Their difference is


$$
\mathbb E_p[-\log q]-\mathbb E_p[-\log p]
=\int_{p>0}p\log(p/q)\,d\mu\ge0. \tag{11.117a}
$$


Indeed, $-\log u\ge1-u$ for $u>0$; substituting $u=q/p$ and integrating yields a lower bound $1-\int_{p>0}q\,d\mu\ge0$. Equality requires $q/p=1$ on the support of $p$ and no remaining mass outside it, so $q=p$ almost everywhere. Thus truthful density reporting uniquely minimizes expected logarithmic loss within this declared comparison class. If $q$ assigns zero density on positive $p$-mass, its expected loss is infinite in the usual extended convention. The theorem presupposes the actual data law and common outcome space; it does not supply them. Similarly, for a Bernoulli law with success probability $\mathrm{BernProb}$, expansion gives $\mathbb E[(q-Y)^2]=(q-\mathrm{BernProb})^2+\mathrm{BernProb}(1-\mathrm{BernProb})$, proving the stated Brier score's unique expected minimizer without asserting that any empirical mechanism has been verified.

## 11.111 Calibration condition {#section-11-111}

For repeated probability forecasts, calibration can be expressed schematically as

$$\Pr(Y=1\mid\widehat p=p)=p. \tag{11.118}$$

Binning, sample size, dependence, and covariate shift affect empirical assessment.

## 11.112 Decision rule {#section-11-112}

The two-outcome rule on valid data maps each record to a label,

$$R(D)=\begin{cases}\mathrm{PASS},&T(D)\in\mathcal A,\\ \mathrm{FAIL},&T(D)\notin\mathcal A.\end{cases} \tag{11.119}$$

Inconclusive and invalid-data outcomes may be added, but they must be defined before evaluation.

## 11.113 Interpretation and scope {#section-11-113}

A prediction specifies an observable or predictive distribution, its parameter domain, uncertainty and the rule used to compare it with future data. These choices must be fixed before the outcome is known. A later revision does not retroactively change the earlier prediction, and predictive agreement alone need not select a unique mechanism.

## 11.114 Competing waveform families {#section-11-114}

Candidate and reference predictions can be represented by

$$h_C(t;\Lambda),\qquad h_R(t;\Lambda). \tag{11.120}$$

Both families must use compatible source parameters, units, gauges, and detector conventions.

## 11.115 Waveform residual {#section-11-115}

The direct difference is

$$\delta h(t;\Lambda)=h_C(t;\Lambda)-h_R(t;\Lambda). \tag{11.121}$$

Alignment, nuisance maximization, calibration, and waveform uncertainty affect interpretation.

## 11.116 Noise-weighted inner product {#section-11-116}

For a declared positive-frequency band and finite positive noise density almost everywhere, take the two Fourier restrictions in the weighted space of (11.17). Their inner product is

$$(a\mid b)=4\,\Re\int_{f_{\min}}^{f_{\max}}\frac{\widetilde a(f)\widetilde b^*(f)}{S_n(f)}\,df. \tag{11.122}$$

The noise spectrum is one-sided and the integration band is positive frequency, consistently with (11.57); a two-sided spectrum requires changing the factor. The data segment, window, and stationarity assumptions must be frozen.

## 11.117 Waveform mismatch {#section-11-117}

Require a finite positive norm in (11.122) for the candidate and each allowed alignment of the reference. For a nonempty family of shifts, use a supremum unless the following maximum is attained, in which case the mismatch is

$$\mathcal M=1-\max_{\Delta t,\Delta\phi}\frac{(h_C\mid h_R(\Delta t,\Delta\phi))}{\sqrt{(h_C\mid h_C)(h_R(\Delta t,\Delta\phi)\mid h_R(\Delta t,\Delta\phi))}}. \tag{11.123}$$

A threshold becomes a discriminator only after source population, signal-to-noise, and systematic errors are specified.

## 11.118 Model odds {#section-11-118}

Bayesian model odds use the Bayes factor below multiplied by prior model odds as in (11.63). The Bayes factor itself is

$$B_{CR}=\frac{p(D\mid\mathcal M_C)}{p(D\mid\mathcal M_R)}. \tag{11.124}$$

Prior ranges and selection effects must be included with the likelihood.

## 11.119 Propagation discriminant {#section-11-119}

A generic dispersive relation may be parameterized as

$$\omega^2=c^2k^2+\sum_{n\ge0}\alpha_n k^n. \tag{11.125}$$

Coefficients, dimensions, stability, causality, and emission-versus-propagation degeneracies require a theory-specific derivation.

## 11.120 Polarization response {#section-11-120}

After aligning the channels to a common arrival time, with the responses and noise evaluated in the same convention, a detector network measures

$$d_I(t)=\sum_A F_I^A(t)h_A(t)+n_I(t). \tag{11.126}$$

Network geometry and calibration control separability of polarization components.

## 11.121 Ringdown ratio {#section-11-121}

For identified modes in the same frequency convention with nonzero denominator frequency, compare the dimensionless ratio

$$\rho_{nm}=\frac{\omega_n}{\omega_m}. \tag{11.127}$$

A discriminant requires candidate spectra and uncertainties, not merely the existence of damped modes.

## 11.122 Population likelihood {#section-11-122}

For conditionally independent detections with selection factor $\xi$, a schematic population likelihood is

$$\mathcal L(\eta)\propto\prod_{i=1}^{N}\frac{p(D_i\mid\eta)}{\xi(\eta)}. \tag{11.128}$$

As in (11.22), condition on the observed event count N and apply the fixed selection rule to the recorded data. If selection also depends on unrecorded variables, use the joint density of the data and selection in the numerator. An unconditional rate model additionally requires the relevant counting-process probability, for example a Poisson factor with its selection-dependent expected count. Selection normalization, rate modeling, and event-level posteriors must be handled consistently.

## 11.123 Source realization {#section-11-123}

The current waveform and dispersion families are given in (11.64)--(11.65). A candidate discriminant cannot be numerically evaluated until their instance coefficients, source evolution and detector-time calibration are supplied.

## 11.124 Propagation to a detector {#section-11-124}

A physical propagation model must specify distance, redshift, lensing, dispersion, attenuation and polarization transport. Their effects cannot be inferred solely from the source waveform.

## 11.125 Calibration boundary {#section-11-125}

A waveform difference cannot bypass the instrument model,

$$\delta h\;\not\equiv\;\delta d_{\mathrm{measured}}. \tag{11.129}$$

Detector response, noise, calibration, and analysis choices mediate every comparison.

## 11.126 Interpretation and scope {#section-11-126}

A gravitational-wave discriminant becomes numerical only after its source family, native correction functions, detector-time calibration and noise model are supplied. Source and propagation uncertainty must be carried into the comparison with the reference waveform. Competing models can overlap within instrumental sensitivity; no executed external-data comparison is claimed here.

## 11.127 Compactness observable {#section-11-127}

For a mass scale $M$ and characteristic radius $R$,

$$\mathcal C=\frac{GM}{Rc^2}. \tag{11.130}$$

The radius definition and spacetime model must be specified before comparison.

## 11.128 Ringdown spectrum {#section-11-128}

A linear superposition of damped modes can be represented by

$$h(t)=\sum_n A_n e^{-t/\tau_n}\cos(\omega_n t+\phi_n). \tag{11.131}$$

A candidate theory must predict frequencies, damping times, excitation, and their parameter dependence.

## 11.129 Shadow-scale comparison {#section-11-129}

In the small-angle convention of §11.12, an angular feature of transverse physical scale $R_s$ at angular-diameter distance $D_A$ obeys

$$\theta_s=\frac{R_s}{D_A}. \tag{11.132}$$

Emission, scattering, inclination, calibration, and image reconstruction mediate an observed feature.

## 11.130 Redshift prediction {#section-11-130}

For stationary emitter and observer four-velocities,

$$1+z=\frac{(k_\mu u^\mu)_{\mathrm{emit}}}{(k_\mu u^\mu)_{\mathrm{obs}}}. \tag{11.133}$$

The metric, ray path, emitter dynamics, and observer frame must be declared.

## 11.131 Expansion history {#section-11-131}

The background expansion rate is

$$\mathrm{ExpRate}(z)=\frac{\dot a}{a}. \tag{11.134}$$

A framework prediction requires dynamics and initial conditions for $a(t)$.

## 11.132 Distance-redshift relation {#section-11-132}

In the flat reference model with the propagation assumptions of (11.28),

$$d_L(z)=(1+z)c\int_0^z\frac{dz'}{\mathrm{ExpRate}(z')}. \tag{11.135}$$

Curvature, opacity, lensing, and source calibration can alter inference.

## 11.133 Growth prediction {#section-11-133}

A linear growth factor may satisfy a model-dependent equation of the schematic form

$$\ddot D+2\mathrm{ExpRate}\dot D-4\pi G_{\mathrm{eff}}\rho_m D=0. \tag{11.136}$$

The effective coupling, matter sector, scale dependence, and validity regime must be derived.

## 11.134 Lensing projection {#section-11-134}

A projected convergence can be represented as

$$\kappa(\boldsymbol\theta)=\int_0^{\chi_s}W(\chi)\,\delta(\chi,\boldsymbol\theta)\,d\chi. \tag{11.137}$$

Kernel, geometry, tracer bias, and nonlinear evolution belong to the forward model.

## 11.135 Joint likelihood {#section-11-135}

For conditionally modeled datasets,

$$\mathcal L(\boldsymbol\theta)=p(D_{\mathrm{BH}},D_{\mathrm{cosmo}}\mid\boldsymbol\theta,\mathcal M). \tag{11.138}$$

Shared systematics and covariance must be modeled rather than eliminated by notation.

## 11.136 Strong-gravity predictions {#section-11-136}

The native black-hole invariant, microconfiguration entropy, GR area-law target and ringdown correction family are described in "Black-Hole Information" and "Black-Hole and Strong-Gravity Observables." A calculated mode spectrum, damping time, emitted image and instrumental uncertainty still require a solution and forward model.

## 11.137 Cosmological predictions {#section-11-137}

Expansion, growth and spectrum predictions require equations and initial data. The chromatic density variation and coarse-grained adjacency in (11.95) provide source-supported inputs; they do not alone fix the expansion history, growth factor or normalized power spectrum.

For the adopted scalar source, the interacting action, stress and residuals are explicit in §2.10, equations (2.27)–(2.30), corresponding to the "Derivative interaction" section of "Gravity, Matter, and Field Coupling" under its action-derived correction. Equations (11.96)--(11.97) give the corresponding homogeneous density and its variation. The remaining task is a specified cosmological solution including its other sectors and initial or boundary data.

## 11.138 Interpretation and scope {#section-11-138}

Black-hole and cosmological predictions require their respective background solutions, source sectors, initial or boundary data and observable maps. A common parameterization across scales must be derived rather than inferred from shared terminology. No candidate parameter is constrained here by an external dataset.

## 11.139 Rotation-curve scaffold {#section-11-139}

For weak-field circular orbits in a spherical mass distribution as in (11.23),

$$v_c^2(r)=\frac{GM(<r)}{r}. \tag{11.139}$$

Baryons, geometry, nonequilibrium structure, and measurement systematics must accompany a candidate interpretation.

## 11.140 Density profile {#section-11-140}

A generic radial profile can be parameterized by

$$\rho(r)=\rho_s f\!\left(\frac{r}{r_s};\boldsymbol\theta\right). \tag{11.140}$$

The function and parameters must be predicted or fitted under a declared model.

## 11.141 Lensing convergence {#section-11-141}

For projected surface density $\Sigma$,

$$\kappa(\boldsymbol\theta)=\frac{\Sigma(\boldsymbol\theta)}{\Sigma_{\mathrm{crit}}}. \tag{11.141}$$

Source redshift, line-of-sight structure, geometry, and shear calibration enter the forward model.

## 11.142 Two-point statistic {#section-11-142}

For a statistically homogeneous and isotropic real contrast with finite second moment,

$$\xi(r)=\langle\delta(\mathbf x)\delta(\mathbf x+\mathbf r)\rangle. \tag{11.142}$$

Tracer selection and bias affect comparison with observation.

## 11.143 Power spectrum {#section-11-143}

For a statistically homogeneous and isotropic dimensionless contrast, $P(k)$ here denotes the spectrum in volume units of (11.90). The Fourier covariance of the contrast is

$$\langle\delta(\mathbf k)\delta^*(\mathbf k')\rangle=(2\pi)^3\delta_D(\mathbf k-\mathbf k')P(k). \tag{11.143}$$

Initial conditions, transfer, nonlinear evolution, and survey windows remain required.

## 11.144 Encoding map {#section-11-144}

A holographic test requires an explicit map between boundary and bulk records,

$$\mathcal E:\mathrm{BdyCodeDom}_{\partial}\longrightarrow\mathrm{BulkTarget}_{\mathrm{bulk}}. \tag{11.144}$$

Domain, codomain, admissible states, information loss, and reconstruction error must be supplied by the candidate theory.

## 11.145 Area-entropy reference {#section-11-145}

In its applicable semiclassical setting, a horizon entropy scaffold is

$$S=\frac{k_B c^3 A}{4G\hbar}. \tag{11.145}$$

It is not silently transferred to every boundary, shell, or information metaphor.

## 11.146 Mutual information {#section-11-146}

For subsystems $A$ and $B$,

$$I(A:B)=S(A)+S(B)-S(AB). \tag{11.146}$$

Operational interpretation requires a defined state space and entropy functional.

## 11.147 Cross-correlation discriminator {#section-11-147}

Two mapped observables can be compared through

$$C_{XY}(\ell)=\langle X_{\ell m}Y^*_{\ell m}\rangle_m. \tag{11.147}$$

Masks, noise, transfer functions, and chance correlation must be included.

## 11.148 Dark-matter forward-map boundary {#section-11-148}

The current observational module supplies

$$\Phi_{\mathrm{eff}}(r)=\Phi_{\mathrm{GR}}(r)+\delta\Phi_{ER}(r),
\qquad v_c^2=r\partial_r\Phi_{\mathrm{eff}},
\qquad \delta v_c^2=r\partial_r\delta\Phi_{ER}. \tag{11.148}$$

The last relation follows by subtraction at the same radius and under the same circular-orbit approximation. It is a conditional response law, not a supplied radial potential or calibrated dark-matter density. The effective potential, baryonic source, galaxy geometry and stability remain required; neither an arbitrary fitted residual nor a shared name determines the native dark sector.

## 11.149 Holographic-map boundary {#section-11-149}

HorChirVec is the horizon chirality vector in the proposed correspondence between bulk and horizon data.

Current GR/QMO supplies the horizon pullback and a bulk/horizon correspondence proposal,

$$\tau_H(y)=\tau(x(y)),\qquad
\{\tau,\boldsymbol\chi,W\}_{\mathrm{bulk}}\longleftrightarrow
\{\tau_H,\mathrm{HorChirVec},W_H\}_{\mathrm{horizon}}. \tag{11.149}$$

Restriction of a field to a horizon is a defined map, but is generally many-to-one: a nonzero field vanishing on the horizon lies in its kernel. It does not supply the boundary-to-bulk map in (11.144). Exact inversion would in addition require injective restriction on the admitted bulk sector. The restricted graviton transduction inverse in Chapter 3 is valid only on its specified image and cannot be transferred to a universal bulk--boundary decoder.

## 11.150 Interpretation and scope {#section-11-150}

Dark-sector and holographic predictions require separate forward maps. The horizon restriction is defined, but a general invertible bulk--boundary dictionary remains unresolved. A residual signal must be compared with baryonic, instrumental, environmental and competing-gravity explanations before it can identify a dark-sector mechanism.

## 11.151 Forward measurement model {#section-11-151}

MeasModel maps the model parameters to the predicted measurement before observation error is added.

A measured record may be written

$$\mathbf y=\mathrm{MeasModel}(\boldsymbol\theta)+\boldsymbol\varepsilon. \tag{11.150}$$

Parameters, response map, disturbances, units, and sampling process must be declared.

## 11.152 Linear response scaffold {#section-11-152}

Within a justified linear regime,

$$\mathbf y=\mathbf R\mathbf s+\mathbf n. \tag{11.151}$$

Bandwidth, nonlinearity, drift, cross-talk, and saturation delimit the model.

## 11.153 Noise spectrum {#section-11-153}

The stationary noise covariance $C_n$ depends on lag $\tau$. Its Fourier transform in the stated convention gives the two-sided power spectral density $S_n^{(2)}$ at frequency $f$.

For a stationary noise process, a power spectral density can be defined by

$$S_n^{(2)}(f)=\int_{-\infty}^{\infty}C_n(\tau)e^{-2\pi i f\tau}\,d\tau. \tag{11.152}$$

Equation (11.152) is the two-sided PSD. For a real stationary process define $S_n^{(1)}(f)=2S_n^{(2)}(f)$ at $f>0$, so the variance is the full-line integral of $S_n^{(2)}$, equivalently the positive-frequency integral of $S_n^{(1)}$. Stationarity, windowing, environmental lines, and non-Gaussian tails require validation.

For the ordinary integral formula, assume second-order stationarity with covariance continuous at zero and integrable on the real lag axis. The covariance is positive definite, so by the spectral representation theorem it is the inverse Fourier transform of a finite positive measure with total mass equal to the variance. Integrability of the covariance gives this measure the continuous density (11.152) by Fourier inversion. For real noise the density is even, so splitting the full-line integral into positive and negative frequencies proves the stated one-sided normalization. A stationary process with spectral atoms instead requires its spectral measure, with any zero-frequency atom treated separately rather than doubled. Stationarity alone does not guarantee the ordinary density or the integral formula. None of these mathematical conditions supplies the measured noise spectrum.

## 11.154 Matched-filter statistic {#section-11-154}

For a fixed real template $h$ in stationary additive noise with the stated spectral densities, assume a positive finite full-band noise-weighted norm and positive densities almost everywhere. The normalized filter of (11.18) is linear in the data. Its modeled squared optimal signal-to-noise ratio for a matching signal is the squared template norm

$$\rho_{\rm opt}^2=4\int_0^{\infty}\frac{|\widetilde h(f)|^2}{S_n^{(1)}(f)}\,df=\int_{-\infty}^{\infty}\frac{|\widetilde h(f)|^2}{S_n^{(2)}(f)}\,df. \tag{11.153}$$

The equality uses the even full-line integrand for the real template and the factor of two in the one-sided density. Interpret a filter on centered stationary noise as a mean-square integral against its spectral increments. For a trial template, the two-sided filter weights are its conjugate Fourier coefficients divided by the two-sided density. Orthogonal increments give noise variance by integrating the squared weights times that density, exactly the squared template norm. The mean response to the signal is their noise-weighted inner product. Cauchy–Schwarz now gives the maximum response per unit noise standard deviation in the matching template direction. For windowed records use the corresponding covariance. Doubling the signal amplitude quadruples the squared norm in (11.153). Template error, trials factors, nonstationarity and background estimation remain part of the decision problem.

## 11.155 Likelihood-ratio test {#section-11-155}

Two explicit hypotheses may be compared through

$$\Lambda(\mathbf y)=\frac{p(\mathbf y\mid H_1)}{p(\mathbf y\mid H_0)}. \tag{11.154}$$

Both likelihoods and the decision threshold must be fixed independently of the observed preference.

## 11.156 Bayesian model comparison {#section-11-156}

With declared priors, a Bayes factor is

$$B_{10}=\frac{\int p(\mathbf y\mid\boldsymbol\theta_1,H_1)\,p(\boldsymbol\theta_1\mid H_1)\,d\boldsymbol\theta_1}{\int p(\mathbf y\mid\boldsymbol\theta_0,H_0)\,p(\boldsymbol\theta_0\mid H_0)\,d\boldsymbol\theta_0}. \tag{11.155}$$

Prior sensitivity, parameter volume, computational error, and model misspecification must be disclosed.

## 11.157 Operating characteristic {#section-11-157}

A thresholded detector is characterized by

$$P_{\mathrm D}(\tau)=\Pr(T>\tau\mid H_1),\qquad P_{\mathrm{FA}}(\tau)=\Pr(T>\tau\mid H_0). \tag{11.156}$$

Sensitivity cannot be reported without the corresponding false-alarm behavior.

## 11.158 Calibration traceability {#section-11-158}

A calibrated estimate may be represented by

$$\widehat q=\mathcal C(\mathbf y;\boldsymbol\alpha),\qquad U_q^2=\mathbf J_{\alpha}\boldsymbol\Sigma_{\alpha}\mathbf J_{\alpha}^{\mathsf T}+U_{\mathrm{rep}}^2. \tag{11.157}$$

This first-order propagation assumes differentiability and no covariance between the calibration and repeatability contributions; include cross-covariance terms if that assumption fails. Reference standards, transfer uncertainty, repeatability, and drift belong to the reported result.

## 11.159 Sequential decision boundary {#section-11-159}

A sequential test can stop at a declared evidence boundary,

$$\log\Lambda_k\notin(\log A,\log B)\quad\Longrightarrow\quad\mathrm{stop}. \tag{11.158}$$

Stopping rules, error rates, data dependence, and maximum duration must be prespecified.

## 11.160 Interpretation and scope {#section-11-160}

A physical test requires a measurable signal, calibrated response, noise and background treatment, and a decision rule with controlled error rates. A modeled noise floor is not a detection, and a better fit does not uniquely identify a mechanism. No instrument sensitivity, detected signal or engineering readiness is asserted beyond the stated conditional formulas.
