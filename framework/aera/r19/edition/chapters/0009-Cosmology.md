# Chapter 9 --- Cosmology {#chapter-9}

## 9.1 The current cosmological reduction and its assumptions {#section-9-1}

A homogeneous-isotropic readable metric, homogeneous phase and chromatic fields, and a total-source decomposition define the cosmological reduction. The resulting Friedmann and perturbation equations apply on that admitted domain. They do not imply that every native configuration is homogeneous or isotropic, nor determine a universal microscopic averaging map. The general native metric and source constructions in the unified-gravity treatment remain distinct from this symmetry-restricted realization.

The index $a$ on $\mathrm{ChromField}_a$ ranges over the seven chromatic components. The letter $a$ with a time argument denotes the cosmological scale factor. For both density $\rho$ and pressure $p$, the phase, chromatic, ER and matter terms are the sector contributions. The mix term carries the derivative interaction once when the phase and chromatic terms are given separately. Omit that term if it is already included in a sector.

For the derivations in the first sections set $c=1$, use $(-+++)$ and write $\rho$ for energy density. The source's homogeneous fields are $\tau=\tau(t)$ and $\mathrm{ChromField}_a=\mathrm{ChromField}_a(t)$, with

$$\begin{equation}
 \rho_{\mathrm{tot}}=\rho_\tau+\rho_\chi+\rho_{\mathrm{mix}}+\rho_{ER}+\rho_m,
 \quad p_{\mathrm{tot}}=p_\tau+p_\chi+p_{\mathrm{mix}}+p_{ER}+p_m .
\end{equation} \tag{9.1}$$

The effective ER density is the evolving quantity. The phase and chromatic densities in (9.2) use the same sector convention as (9.1). The candidate rate $\mathcal F$ also receives the chromatic and phase densities and the scale factor at cosmic time $t$.

Each summand must be the specified sector's actual stress readout. A structural quantity is not admitted as a density merely because it shares a symbol. The current coarse-grained target

$$\begin{equation}
 \dot\rho_{ER}^{\mathrm{eff}}=
 \mathcal F(\rho_{ER}^{\mathrm{eff}},\rho_\chi,\rho_\tau,a(t))
\end{equation} \tag{9.2}$$

names a function whose physical form, units and initial data must still be supplied; it is not an executed ER cosmology.



In the homogeneous background the ER sector contributes an energy density ERDensity and an isotropic pressure ERPressure.

<!-- ATLAS-BEGIN AERA-V09-0001 -->
<figure class="atlas-figure" id="figure-9-1" data-atlas-id="AERA-V09-0001">
<img src="../assets/derived/082016b38d4b8ba99338e830909db07aa4a3bff347bd547d37e74314d1d1ac73.svg" style="width:100%" alt="Cosmological symmetry selects a readable background" />
<figcaption><strong>Figure 9.1. Cosmological symmetry selects a readable background.</strong> The source chooses a homogeneous-isotropic readable metric and homogeneous phase and seven chromatic fields. The three planes illustrate spatially uniform values at three labeled times; their colors do not specify the fields’ dynamical values. Each named sector must contribute its actual stress, with any derivative interaction included exactly once. The resulting total density and pressure enter the Friedmann system on this admitted background. General native metric and stress construction is already supplied. The additional microscopic realization, ER evolution function F, and cosmological initial data are not selected by drawing the homogeneous ansatz. The source’s broader reduction map therefore retains its own inputs and domain. <span class="figure-conditions">Conditions: FLRW symmetry and homogeneous fields are explicit reduction assumptions; Spatial planes display coordinates only; colors label times and no dynamical field values are assigned; Total source includes only specified sectors and counts the derivative interaction once.</span> <span class="figure-status">Source reduction architecture and coordinate-slice display.</span> <a class="figure-section" href="#section-9-1">§9.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0001 -->

## 9.2 FLRW curvature and the complete background derivation {#section-9-2}

The fixed spatial metric $\gamma_{ij}$ has sectional curvature $k$. The spatial indices $i,j$ run over three coordinates. The time-dependent spatial metric $g_{ij}$ includes the square of the scale factor.

Let $\gamma_{ij}$ have constant sectional curvature $k$ and

$$\begin{equation}
 ds^2=-dt^2+a(t)^2\gamma_{ij}dx^idx^j,
 \qquad\gamma_{ij}dx^idx^j=\frac{dr^2}{1-kr^2}+r^2d\Omega^2 .
\end{equation} \tag{9.3}$$

Spatial homogeneity and isotropy require six local Killing fields with $\mathcal L_{\xi}\gamma=0$ in the maximally symmetric model; this does not claim exact small-scale uniformity. One may use normalized $k\in\{-1,0,1\}$ with a length-valued $a$, or dimensionless $a$ and length-valued comoving coordinates with $k$ of inverse-length-squared dimension. The combination $k/a^2$ and all physical curvatures are the same after consistent rescaling. The dimensionless choice $a_0=1$ is used for the observational expressions below.

Put $\mathrm{ExpRate}=\dot a/a$. Direct substitution into the Levi-Civita formula gives

$$\begin{equation}
 \Gamma^0{}_{ij}=a\dot a\gamma_{ij}=\mathrm{ExpRate}\,g_{ij},\quad
 \Gamma^i{}_{0j}=\mathrm{ExpRate}\delta^i_j,\quad
 \Gamma^i{}_{jk}={}^{(\gamma)}\Gamma^i{}_{jk},
 \quad\Gamma^0{}_{00}=\Gamma^i{}_{00}=0.
\end{equation} \tag{9.4}$$

Contracting the curvature with the convention of the unified-gravity treatment yields

$$\begin{align}
 R_{00}&=-3(\dot {\mathrm{ExpRate}}+\mathrm{ExpRate}^2),&R_{0i}&=0,\\
 R_{ij}&=(\dot {\mathrm{ExpRate}}+3\mathrm{ExpRate}^2+2k/a^2)g_{ij},&
 R&=6(\dot {\mathrm{ExpRate}}+2\mathrm{ExpRate}^2+k/a^2),\\
 G_{00}&=3(\mathrm{ExpRate}^2+k/a^2),&
 G_{ij}&=-(2\dot {\mathrm{ExpRate}}+3\mathrm{ExpRate}^2+k/a^2)g_{ij}.
\end{align} \tag{9.5}$$

The intrinsic spatial scalar curvature is ${}^{(3)}R=6k/a^2$; it is not the four-dimensional scalar $R$.

With comoving $u^\mu=(1,0,0,0)$ and $T_{\mu\nu}=(\rho+p)u_\mu u_\nu+pg_{\mu\nu}$, the $00$ and spatial Einstein equations are

$$\begin{align}
 \mathrm{ExpRate}^2+\frac{k}{a^2}&=\frac{8\pi G_N}{3}\rho+\frac\Lambda3,
 \\
 2\dot {\mathrm{ExpRate}}+3\mathrm{ExpRate}^2+\frac{k}{a^2}&=-8\pi G_Np+\Lambda.
\end{align} \tag{9.6}$$

Subtracting three times the first expression gives

$$\begin{equation}
 \dot {\mathrm{ExpRate}}=-4\pi G_N(\rho+p)+\frac{k}{a^2},\qquad
 \frac{\ddot a}{a}=-\frac{4\pi G_N}{3}(\rho+3p)+\frac\Lambda3.
\end{equation} \tag{9.7}$$

These subtractions do not divide by $\mathrm{ExpRate}$ and remain meaningful at a regular turning point. The temporal conservation component is

$$\begin{equation}
 \nabla_\mu T^{\mu0}=
 \dot\rho+3\mathrm{ExpRate}\rho+3\mathrm{ExpRate}\,p=0.
\end{equation} \tag{9.8}$$

Here the first $3\mathrm{ExpRate}$ term comes from $\Gamma^\mu{}_{\mu0}$ and the pressure term from $\Gamma^0{}_{ij}T^{ij}$. Differentiating the constraint and using conservation reproduces the acceleration equation where $\mathrm{ExpRate}\ne0$; at $\mathrm{ExpRate}=0$ the spatial equation, not division by zero, supplies the missing information.

The term $\mathrm{FriedCorr}_F$ denotes a possible correction to the constraint. Its parameter data $\mathrm{FixParams}$ must be specified by the proposed model together with a compatible conservation law.

The adopted system uses precisely this reduction with its total sectors and no separate $\Lambda$ term. The vacuum contribution may instead be included in $\rho,p$ as in Section 8.4; it must not be counted twice. A correction written as

$$\begin{equation}
 \mathrm{ExpRate}^2+k/a^2=\frac{8\pi G_N}{3}\rho+\frac\Lambda3+
             \mathrm{FriedCorr}_F[a,\rho,p;\mathrm{FixParams}]
\end{equation} \tag{9.9}$$

is only a parameterized slot until the action, reduction and compatibility with conservation define $\mathrm{FriedCorr}_F$. Naming an effective density $3\mathrm{FriedCorr}_F/(8\pi G_N)$ does not construct its pressure or dynamics.



<!-- ATLAS-BEGIN AERA-V09-0002 -->
<figure class="atlas-figure" id="figure-9-2" data-atlas-id="AERA-V09-0002">
<img src="../assets/derived/ed7909fc7322fc3651157fb7dfaeb1a3c1984ce8e2fa7a77185b052e4d4bd6b5.svg" style="width:100%" alt="Spatial curvature and spacetime curvature are different" />
<figcaption><strong>Figure 9.2. Spatial curvature and spacetime curvature are different.</strong> For a declared family a(t)=t<sup>2/3</sup>, t&gt;0, the source contraction gives the four-dimensional scalar R = 6[2/(9t²) + k/t<sup>4/3</sup>], whereas the intrinsic spatial scalar is ³R = 6k/t<sup>4/3</sup>. The right panel takes k=0: the spatial scalar vanishes while the spacetime scalar remains nonzero. In units $8\pi G_N=1$ with $\Lambda=0$, this flat section has density 4/(3t²) and pressure zero. The general local FLRW contractions give G₀₀=3(ExpRate²+k/a²) and Gᵢⱼ=−(2Ḣ+3H²+k/a²)gᵢⱼ. Equating these to the actual total source yields both background equations without division by ExpRate. Spatial homogeneity and isotropy are idealized local symmetry assumptions; neither the two-dimensional parameter surface nor the six local Killing fields determines global topology. <span class="figure-conditions">Conditions: Declared a(t)=t<sup>2/3</sup>, t&gt;0, c=1; the plotted surface varies the constant spatial curvature k; k has the coordinate units appropriate to a dimensionless scale factor; The right flat section uses $\Lambda=0$ and $8\pi G_N=1$; curvature surfaces are parameter displays.</span> <span class="figure-status">Calculated local FLRW curvature and Einstein source identities.</span> <a class="figure-section" href="#section-9-2">§9.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0002 -->

### 9.3 Separate and interacting sectors {#section-9-3}

If $p_A=w_A\rho_A$ with constant $w_A$ and the sector is separately conserved with positive density and scale factor, use the first identity below where the expansion rate is nonzero. The second follows even through a turning point because direct differentiation gives $d(\rho_A a^{3(1+w_A)})/dt=0$ by the time-domain conservation law.

$$\begin{equation}
 \frac{d\ln\rho_A}{d\ln a}=-3(1+w_A),\qquad
 \rho_A(a)=\rho_{A0}(a/a_0)^{-3(1+w_A)}.
\end{equation} \tag{9.10}$$

Thus dust, radiation and constant vacuum scale as $a^{-3},a^{-4},1$. For an interacting decomposition,

$$\begin{equation}
 \dot\rho_A+3\mathrm{ExpRate}(\rho_A+p_A)=Q_A,
 \qquad\sum_AQ_A=0 .
\end{equation} \tag{9.11}$$

Summing proves total conservation but not separate conservation. An interaction kernel must establish its $Q_A$ and partner sectors; one cannot keep the separate power laws after adding arbitrary exchange.

At an epoch with $\mathrm{ExpRate}\ne0$, define

$$\begin{equation}
 \Omega_A=\frac{8\pi G_N\rho_A}{3\mathrm{ExpRate}^2},\quad
 \Omega_\Lambda=\frac\Lambda{3\mathrm{ExpRate}^2},\quad
 \Omega_k=-\frac{k}{a^2\mathrm{ExpRate}^2},\qquad
 \sum_A\Omega_A+\Omega_\Lambda+\Omega_k=1.
\end{equation} \tag{9.12}$$

An additional native term is allowed only when its source is separately defined; an unfilled density slot has no inferred value. The deceleration and conformal variables are

$$\begin{equation}
 q_{\mathrm{dec}}=-\frac{\ddot a}{a\mathrm{ExpRate}^2},\qquad
 d\eta=dt/a,\qquad\mathcal H_{\mathrm{conf}}=a'/a=a\mathrm{ExpRate} .
\end{equation} \tag{9.13}$$

This $\mathcal H_{\mathrm{conf}}$ is conformal expansion, not a Helicon. For flat single-fluid expansion with $\Lambda=0$, $w>-1$ and positive density, separation of the Friedmann equation yields $a\propto(t-t_B)^{2/[3(1+w)]}$. The radiation and dust powers are $1/2$ and $2/3$. A positive constant vacuum instead gives $a\propto e^{Ht}$ with $\mathrm{ExpRate}^2=\Lambda/3$ when represented geometrically. These explicit backgrounds are conditional Einstein solutions, not native initial-condition selections.



<!-- ATLAS-BEGIN AERA-V09-0065 -->
<figure class="atlas-figure" id="figure-9-3" data-atlas-id="AERA-V09-0065">
<img src="../assets/derived/67e226f5be40e0e0c326c6427170aadf5fec1710da29dc8d31fda4cdef708a23.svg" style="width:100%" alt="Density fractions in the closed model diverge at its zero expansion rate. The constraint remains regular." />
<figcaption><strong>Figure 9.3. Density fractions become singular when the Hubble rate vanishes.</strong> For nonzero Hubble rate $\mathrm{ExpRate}$, dividing the Friedmann constraint by $\mathrm{ExpRate}^2$ gives the density fractions. Here $\Omega_A$ belongs to the component of density $\rho_A$, $\Omega_\Lambda$ to the cosmological constant and $\Omega_k$ to spatial curvature. The coupling $G_N$ is the gravitational constant. The left flat example chooses coefficients 0.01 for radiation, 0.30 for dust and 0.69 for constant vacuum at a=1. Separate conservation yields their changing normalized fractions, whose sum is one. The right panel is a different exact geometry, closed de Sitter with a=cosh(t), k=1 and Λ=3. For $t\ne 0$, $\Omega_\Lambda=\coth^2(t)$ and $\Omega_k=-\operatorname{csch}^2(t)$, so their sum remains one while both magnitudes diverge toward t=0. At the bounce these ratios are undefined, although the original equation ExpRate²+1/a²=1 and its spatial partner remain regular. This illustrates why density fractions, deceleration q and logarithmic background evolution cannot be extended through ExpRate=0 by algebraic division. <span class="figure-conditions">Conditions: Left: separate flat radiation/dust/vacuum mixture with explicitly illustrative coefficients; Right: exact closed de Sitter, evaluated at t&gt;0; t=0 is excluded from normalized ratios; The two panels are separate backgrounds; the unnormalized Einstein equations govern turning points.</span> <span class="figure-status">Calculated density-fraction normalization and turning-point domain comparison.</span> <a class="figure-section" href="#section-9-3">§9.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0065 -->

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

Since $dt/dz=-1/[(1+z)\mathrm{ExpRate}(z)]$,

$$\begin{equation}
 D_C(z)=c\int_0^z\frac{dz'}{\mathrm{ExpRate}(z')},\quad
 D_M=S_k(D_C),\quad D_A=\frac{D_M}{1+z},\quad
 D_L=(1+z)D_M .
\end{equation} \tag{9.15}$$

Equation (9.15) assumes a single expanding segment with strictly positive expansion rate and monotone redshift. For positive spatial curvature, use these unsigned distances before the first focus. Beyond a focus, specify the image and parity and use beam area to define a nonnegative angular distance. The angular distance follows from transverse proper size at emission. For conserved photons on null geodesics, energy redshift and arrival-time dilation supply two factors of $1+z$ in the flux, giving the displayed luminosity distance and $D_L=(1+z)^2D_A$. Absorption or a different propagation law would require revising these assumptions.

The particle and event integrals are

$$\begin{equation}
 \chi_p(t)=c\int_{t_i}^{t}\frac{dt'}{a(t')},\quad
 \chi_e(t)=c\int_t^{t_f}\frac{dt'}{a(t')},\qquad
 D_p=a\chi_p,\quad D_e=a\chi_e .
\end{equation} \tag{9.16}$$

They exist as finite radii only when the relevant improper integrals converge. For $a\propto t^p$ on $t>0$, the particle integral from zero is finite for $p<1$, while the event integral to infinity is finite for $p>1$. At $p=1$ the logarithm diverges at either respective end. These facts already show why the instantaneous Hubble radius $c/\mathrm{ExpRate}$ is not a universal causal horizon.

For areal radius $R=ar$, the two-dimensional normal metric gives

$$\begin{equation}
 g^{ab}\partial_aR\partial_bR
   =1-(\mathrm{ExpRate}^2/c^2+k/a^2)R^2.
\end{equation} \tag{9.17}$$

The marginal apparent radius is therefore $R_A=c/\sqrt{\mathrm{ExpRate}^2+kc^2/a^2}$ when the denominator is positive. A particle horizon, this marginal surface, a global event horizon and a black-hole horizon are distinct. A finite coherent-shell endpoint without a known continuation does not establish its full future event horizon.



<!-- ATLAS-BEGIN AERA-V09-0003 -->
<figure class="atlas-figure" id="figure-9-4" data-atlas-id="AERA-V09-0003">
<img src="../assets/derived/713a69eabf4860621516901da52c9c5874ecda4dcd578595718e696161d48aec.svg" style="width:100%" alt="Curvature κ_c distinguishes three distance branches. The flat branch also shows angular and luminosity distances." />
<figcaption><strong>Figure 9.4. Curvature converts radial distance into transverse distance.</strong> Choose a dimensionless present scale factor a₀=1 and a declared kinematic family ExpRate(z)=H₀. Then x=H₀D<sub>C</sub>/c=z. The curvature coordinate on the left axis is $\kappa_c=kc^2/H_0^2$. The scaled transverse distance $H_0D_M/c$ equals $\sin(\sqrt{\kappa_c}\,x)/\sqrt{\kappa_c}$ for positive $\kappa_c$, $x$ at zero and $\sinh(\sqrt{-\kappa_c}\,x)/\sqrt{-\kappa_c}$ for negative $\kappa_c$. The positive branch stays before its first conjugate point. The right panel selects the flat member and distinguishes D<sub>C</sub>=D<sub>M</sub>, D<sub>A</sub>=D<sub>M</sub>/(1+z) and D<sub>L</sub>=(1+z)D<sub>M</sub>. Conserved photons following null geodesics give D<sub>L</sub>=(1+z)²D<sub>A</sub> through energy redshift and arrival-time dilation. The assigned common ExpRate is a comparison input; its source dynamics and observational calibration are not inferred from the distance surface. With a physically calibrated luminosity distance, the source defines the distance modulus μ(z)=5 log₁₀[D<sub>L</sub>(z)/(10 pc)]. That last conversion is described in this caption rather than plotted from unassigned absolute units; calibration and selection effects remain part of the likelihood. <span class="figure-conditions">Conditions: a₀=1, ExpRate(z)=H₀&gt;0, comparison units c/H₀ and $\kappa_c=kc^2/H_0^2$; 0≤z≤2.5 and $-0.4\le\kappa_c\le 0.4$; positive-curvature rays remain before the first conjugate point; Comoving source/observer, photon conservation and geodesic propagation for distance duality.</span> <span class="figure-status">Calculated declared curved-flrw distance family.</span> <a class="figure-section" href="#section-9-4">§9.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0003 -->



<!-- ATLAS-BEGIN AERA-V09-0063 -->
<figure class="atlas-figure" id="figure-9-5" data-atlas-id="AERA-V09-0063">
<img src="../assets/repaired/AERA-V09-0063-r11.svg" style="width:100%" alt="Conformal geometry separates local and complete-future horizons" />
<figcaption><strong>Figure 9.5. Conformal geometry separates local and complete-future horizons.</strong> Declare a(t)=t² on the complete domain t&gt;0, with k=0 and c=1. The conformal coordinate η=−1/t ranges from negative infinity to zero. Radial light rays have slopes ±1 in the comoving/conformal diagram. The observer’s event boundary is |χ|=−η because the full future integral is $\chi_e=1/t$; its proper distance is $D_e=t$. The flat apparent radius is $R_A=1/\mathrm{ExpRate}=t/2$, hence its comoving radius is −η/2. These two boundaries are distinct even in this simple exact geometry. The orange past light cone ends at the selected observer event η=−1 but extends indefinitely toward η→−∞: the particle integral from t=0 diverges. The plotted lower edge is merely a viewing window. A finite coherent-shell cutoff without a complete future would not establish the event horizon used in this example. <span class="figure-conditions">Conditions: a=t² for the complete t&gt;0 domain, flat spatial geometry and c=1; Conformal η=−1/t; future limit η=0 is excluded from the finite-time spacetime; Diagram uses signed radial comoving coordinates; viewing boundaries are not physical endpoints.</span> <span class="figure-status">Calculated complete accelerating flrw conformal geometry.</span> <a class="figure-section" href="#section-9-4">§9.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0063 -->

## 9.5 Bounces and the distinction from shell dissolution {#section-9-5}

Return to $c=1$. A nondegenerate smooth local minimum obeys

$$\begin{equation}
 a_b>0,\quad \mathrm{ExpRate}_b=0,\quad\dot {\mathrm{ExpRate}}_b>0,
 \qquad
 a(t)=a_b\left[1+\frac12\dot {\mathrm{ExpRate}}_b(t-t_b)^2+
                              O((t-t_b)^3)\right].
\end{equation} \tag{9.18}$$

Continuity gives a contracting branch just before the minimum and an expanding branch just after it. For a ray crossing the minimum, integrate the radial light travel law of §9.4 in time. Redshift need not label the two branches uniquely. A degenerate higher-order minimum needs a different test. Neither case is the expanding-shell dissolution of Section 8.3.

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

For an accelerated congruence the acceleration-divergence term must be restored; hypersurface orthogonality alone does not remove it. In the comoving FLRW congruence $\sigma=0$, $\theta=3\mathrm{ExpRate}$ and the previous $R_{00}$ verify this identity. Defocusing requires the relevant source or curvature sign, not just the word bounce.



<!-- ATLAS-BEGIN AERA-V09-0004 -->
<figure class="atlas-figure" id="figure-9-6" data-atlas-id="AERA-V09-0004">
<img src="../assets/derived/aaa904b03fc11928dc76500b2d3f348d8060c1b48fb2d0a438e8a4cac10738d5.svg" style="width:100%" alt="A bounce changes the sign of expansion; a cutoff need not" />
<figcaption><strong>Figure 9.6. A bounce changes the sign of expansion; a cutoff need not.</strong> The left coordinate worldtube follows a fixed comoving circle in the declared scale factor a(t)=1+t²/4. At t=0 it has a positive minimum, ExpRate=0 and Ḣ=1/2, with contraction before and expansion after. A separate example uses a(t)=exp(t) only for t&lt;1. Its stipulated endpoint leaves ExpRate=1; it is a cutoff of the admitted description, not a bounce. This illustrates the source distinction between expanding-shell dissolution and a smooth nondegenerate minimum. Neither prescribed scale factor supplies a native dissolution law or selects the stress that realizes it. The display’s circle and ambient coordinates are chosen for visualization and do not determine native topology. <span class="figure-conditions">Conditions: a(t)=1+t²/4 near its minimum; comparison a(t)=exp(t) is restricted to t&lt;1; Comoving circular coordinate display with cosmic time vertical; These kinematics do not supply a native mechanism, source dynamics or continuation.</span> <span class="figure-status">Declared kinematic minimum and finite-domain comparison.</span> <a class="figure-section" href="#section-9-5">§9.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0004 -->

### 9.6 An explicitly separate modified illustration {#section-9-6}

The historical illustrative constraint is

$$\begin{equation}
 \mathrm{ExpRate}^2=\frac{8\pi G_N}{3}\rho(1-\rho/\rho_c)-\frac{k}{a^2}.
\end{equation} \tag{9.21}$$

It is not assigned as a native law without an action, reduction and critical-density definition. Its consequences can nevertheless be calculated conditionally. For $k=0$, $\rho_c>0$, constant $w>-1$ and the usual separate continuity equation, choose $t_b=0$ and put

$$\begin{equation}
 A_b=6\pi G_N\rho_c(1+w)^2,\quad
 \rho(t)=\frac{\rho_c}{1+A_bt^2},\quad
 a(t)=a_b(1+A_bt^2)^{1/[3(1+w)]} .
\end{equation} \tag{9.22}$$

Differentiation gives $\mathrm{ExpRate}=2A_bt/[3(1+w)(1+A_bt^2)]$. Substitution verifies both continuity and the modified constraint; its minimum has $\dot {\mathrm{ExpRate}}_b=4\pi G_N\rho_c(1+w)>0$. This is a solved example of the displayed modified model, not a proof that the native framework selects it.

Finiteness of $R$, $R_{\mu\nu}R^{\mu\nu}$ and $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$ is a necessary local regularity check, not a global geodesic-completeness theorem. In FLRW, letting $A=\ddot a/a$ and $B=\mathrm{ExpRate}^2+k/a^2$, the combinations are

$$\begin{equation}
 R=6(A+B),\quad R_{\mu\nu}R^{\mu\nu}=12(A^2+AB+B^2),
 \quad R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=12(A^2+B^2).
\end{equation} \tag{9.23}$$

They are finite at the explicit smooth example's bounce. Stability, global extensions and a mode-transfer map $(\mathcal R_k,S_k,h_k)_-\mapsto(\mathcal R_k,S_k,h_k)_+$ are additional questions. A generalized entropy budget $\Delta S_m+\Delta S_H+\Delta S_{\mathrm{native}}\ge0$ needs an actual definition of the native term and compatible domains. Candidate changes in scalar/tensor spectra, non-Gaussianity or low multipoles remain uncomputed targets until those data are supplied.



<!-- ATLAS-BEGIN AERA-V09-0028 -->
<figure class="atlas-figure" id="figure-9-7" data-atlas-id="AERA-V09-0028">
<img src="../assets/derived/ad5be442f70c80538450449b6eac2ef1c745e083c5f199da926116f20a1d21b1.svg" style="width:100%" alt="Positive and negative branches meet at the critical density ρ_c. The minimum scale is a_b." />
<figcaption><strong>Figure 9.7. The stated modified constraint has an exact bounce example.</strong> Take precisely the source’s separately declared modified constraint, with k=0, critical density $\rho_c\gt 0$, constant w=0 and ordinary separate dust continuity. Define $A_b=6\pi G_N\rho_c$, the dimensionless time $u=\sqrt{A_b}\,t$ and the display normalization $a_b=1$. Then the density ratio is $r=\rho/\rho_c=1/(1+u^2)$, the relative scale is $a/a_b=(1+u^2)^{1/3}$, and the normalized expansion is $h=\mathrm{ExpRate}/\sqrt{8\pi G_N\rho_c/3}=u/(1+u^2)$. These satisfy $h^2=r(1-r)$ and dust continuity. The negative and positive h branches meet at r=1, where the scale factor has a regular minimum. The circle on the right is a density/expansion phase curve, while the left is a chosen comoving-circle coordinate display. This calculation solves the stated comparison model. It does not derive a native action, assign its critical density, prove stability or establish global geodesic completeness. <span class="figure-conditions">Conditions: The modified source constraint is explicitly adopted as a comparison, with k=0 and $\rho_c\gt 0$; Separate dust continuity w=0, bounce time t=0 and normalized $a_b=1$; u is a dimensionless time variable and the 3D circle is only a coordinate display.</span> <span class="figure-status">Calculated exact flat dust realization of the separate modified constraint.</span> <a class="figure-section" href="#section-9-6">§9.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0028 -->

## 9.7 Perturbation dynamics and structure formation {#section-9-7}

The operative perturbation equation includes the interaction stress:

$$\begin{align}
 \tau&=\tau_0(t)+\delta\tau(t,\mathbf x),&
 \mathrm{ChromField}_a&=\mathrm{ChromField}_{a,0}(t)+\delta\mathrm{ChromField}_a(t,\mathbf x),\\
 g_{\mu\nu}&=\bar g_{\mu\nu}+h_{\mu\nu},&
 \delta G_{\mu\nu}&=8\pi G_N
       (\delta T^{(\tau)}_{\mu\nu}+\delta T^{(\chi)}_{\mu\nu}
                +\delta T^{(\mathrm{mix})}_{\mu\nu}
                                      +\delta T^{(ER)}_{\mu\nu}).
\end{align} \tag{9.24}$$

Perturbations of the phase--chromatic sector follow from the selected complete action and its background, with potential $W_\tau$ as defined in the complete interacting scalar action of §2.10. They include the interaction and field-dependent kinetic terms. Additional matter, ER contributions or a cosmological term require their corresponding variations in the field residual. A source map and its boundary data remain required for a physical instance.

### 9.8 The pressureless subhorizon system and its derivation {#section-9-8}

On a specified weak-field, pressureless, subhorizon Einstein regime, write $\rho=\bar\rho(1+\delta)$ and peculiar velocity $\mathbf v$. In comoving coordinates the linear equations are

$$\begin{equation}
 \dot\delta+\frac1a\nabla\cdot\mathbf v=0,\qquad
 \dot{\mathbf v}+\mathrm{ExpRate}\mathbf v=-\frac1a\nabla\Phi_N,\qquad
 \nabla^2\Phi_N=4\pi G_Na^2\bar\rho\delta .
\end{equation} \tag{9.25}$$

Differentiating the first equation and eliminating velocity gives

$$\begin{align}
 \ddot\delta
 &=-\frac1a\nabla\cdot\dot{\mathbf v}
                   +\frac {\mathrm{ExpRate}}a\nabla\cdot\mathbf v\\
 &=\frac{2\mathrm{ExpRate}}{a}\nabla\cdot\mathbf v+
                        \frac1{a^2}\nabla^2\Phi_N,
\end{align} \tag{9.26}$$

hence

$$\begin{equation}
 \ddot\delta+2\mathrm{ExpRate}\dot\delta-4\pi G_N\bar\rho\delta=0.
\end{equation} \tag{9.27}$$

In the flat dust background $\mathrm{ExpRate}=2/(3t)$ and $\bar\rho=1/(6\pi G_Nt^2)$, substitution of $\delta=t^p$ gives $p(p-1)+(4/3)p-2/3=0$, with roots $2/3$ and $-1$. The growing solution is proportional to $a$, the decaying one to $t^{-1}$. This exact limiting check is not nonlinear halo formation.

For an initial growing-mode normalization one may write $\delta_{\mathbf k}(a)=D(a)\delta_{\mathbf k}(a_i)$ with $D(a_i)=1$. Scale-dependent pressure, anisotropic stress, modified gravity or native forces can require $D(a,k)$ and additional equations. In terms of $N=\ln a$, the same pressureless growth equation becomes

$$\begin{equation}
 D_{NN}+(2+\dot {\mathrm{ExpRate}}/\mathrm{ExpRate}^2)D_N-\frac32\Omega_mD=0,
 \qquad f=\frac{d\ln D}{d\ln a}.
\end{equation} \tag{9.28}$$

It requires $\mathrm{ExpRate}\ne0$ and $D>0$ for the logarithmic variables. It is not applied through a bounce by division by vanishing $\mathrm{ExpRate}$.



<!-- ATLAS-BEGIN AERA-V09-0005 -->
<figure class="atlas-figure" id="figure-9-8" data-atlas-id="AERA-V09-0005">
<img src="../assets/derived/6cd5899c01f3bf8c9b45b04bedb73b235f8712c32f42d1d91a178651a0ee6f94.svg" style="width:100%" alt="A specified pressureless system gives two linear growth modes" />
<figcaption><strong>Figure 9.8. A specified pressureless system gives two linear growth modes.</strong> Choose the spatially flat dust solution a = t<sup>2/3</sup>, ExpRate = 2/(3t) and mean density $1/(6\pi G_N t^2)$, with t &gt; 0 and c = 1 in comparison units. The linear continuity, Euler and Poisson equations combine into the displayed growth equation. Substitution of δ proportional to tᵖ gives p = 2/3 and p = −1, hence the normalized branches D₊ = a and D₋ = a<sup>−3/2</sup>. The left surface is the declared mode δ(x,a) = 0.08a cos(40x), displayed over phase u = 40x, for 0.25 ≤ a ≤ 2. Its maximum contrast is 0.16, and k/(aH) = 60√a is at least 30, keeping it subhorizon on this interval. Its shape is a density-contrast display, not a displaced membrane. On the growing branch f = 1. The complete scalar and metric variations remain inputs to a more general problem; this dust limit does not replace those interactions. Logarithmic growth variables are not continued through ExpRate = 0. <span class="figure-conditions">Conditions: Flat Einstein dust background for t &gt; 0; weak-field, pressureless, subhorizon regime; Declared comoving single mode and small amplitudes; no observational fit; The general interacting scalar source is retained separately; ExpRate must be nonzero for logarithmic growth variables.</span> <span class="figure-status">Calculated exact dust linear-growth limit.</span> <a class="figure-section" href="#section-9-8">§9.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0005 -->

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

The variance formula uses the isotropic, zero-mean field, normalized radial window and convergence conditions of §9.14. It follows by convolving with the window, inserting the Fourier expansion and contracting the two modes. An initial curvature spectrum requires its additional transfer normalization; it is not silently the same $P_{\mathrm{init}}$.

For positive mass and differentiable, strictly positive smoothed standard deviation as a function of mass, a spherical-collapse model may define a threshold $\delta_L(a_{\mathrm{coll}})=\delta_c$ and a mass-function convention

$$\begin{equation}
 \frac{dn}{dM}=\frac{\bar\rho}{M}f_{\mathrm{mult}}(\nu)
            \left|\frac{d\ln\sigma^{-1}}{dM}\right|,
 \qquad\nu=\frac{\delta_c}{\sigma(M)} .
\end{equation} \tag{9.31}$$

This equation defines the displayed multiplicity convention; the function and threshold need derivation or calibration for the chosen background. The native collapse operators are not thereby assigned this threshold. For an axisymmetric Newtonian potential the radial force equation for a circular orbit yields $v_c^2(r)=r\partial_r\Phi_N(r,0)$. For each fixed radius $r$ and time $t$, take the real surface density to be square integrable in azimuth. Let $\Sigma_0(r,t)$ be its angular mean and $\Sigma_m(r,t)$ its positive Fourier coefficients with normalization $1/(2\pi)$ against $e^{-im\phi}$. In the angular mean-square sense,

$$\begin{equation}
 \Sigma(r,\phi,t)=\Sigma_0(r,t)+
   \sum_{m\ge1}\left[\Sigma_m(r,t)e^{im\phi}
                    +\overline{\Sigma_m(r,t)}e^{-im\phi}\right] .
\end{equation} \tag{9.32}$$

The conjugate terms state explicitly the reality condition implicit in the historical complex-mode notation. Pattern speed, mode dynamics, stability and ER corrections to the potential are additional data.

A cosmological native realization must supply the perturbative source map from $(\delta\tau,\delta\mathrm{ChromField}_a,\delta\mathcal N)$ to density, pressure, anisotropic stress and the two metric potentials. Current general source closure is preserved, but a specified homogeneous state, its correlations, averaging and perturbation dynamics are still needed for a numerical cosmic spectrum. The existence of collapse or chromatic constructions does not by itself select such a cosmological instance.



<!-- ATLAS-BEGIN AERA-V09-0006 -->
<figure class="atlas-figure" id="figure-9-9" data-atlas-id="AERA-V09-0006">
<img src="../assets/derived/396492e0234d8ff412a4db64d51966f200c563837109e8fcaec1ef213fa52472.svg" style="width:100%" alt="A real spiral pattern and a circular speed need different inputs" />
<figcaption><strong>Figure 9.9. A real spiral pattern and a circular speed need different inputs.</strong> The left panel declares an annular surface density Σ = exp(−r)[1 + 0.2 cos(2φ + 4 ln r)] with 0.25 ≤ r ≤ 4. Color displays the relative modulation Σ/Σ₀ between 0.8 and 1.2 so that the two-arm structure remains visible across the annulus; the underlying radial profile is Σ₀ = exp(−r). Equivalently the complex m = 2 coefficient is 0.1 exp(−r) exp(4i ln r), and its conjugate supplies a real density. The density stays positive everywhere. This is one static Fourier realization, with no selected pattern speed or dynamical evolution. Independently choose the axisymmetric potential Φ = ½v₀² ln(r² + r<sub>c</sub>²), using v₀ = 1 and r<sub>c</sub> = 0.5 in comparison units. The circular force relation gives v<sub>c</sub> = v₀r/√(r² + r<sub>c</sub>²), shown at right. The chosen potential is not solved from the displayed disk density, and the spiral is not claimed as a self-consistent equilibrium. A physical galaxy model must determine that coupling, mode dynamics, stability and any additional ER contribution. <span class="figure-conditions">Conditions: Positive annular two-arm snapshot with explicitly selected Fourier coefficient; Separately prescribed smooth axisymmetric comparison potential; no disk-potential self-consistency asserted; No observational rotation curve, pattern speed or native correction is supplied.</span> <span class="figure-status">Calculated declared real Fourier pattern and separate circular-force example.</span> <a class="figure-section" href="#section-9-9">§9.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0006 -->

## 9.10 Observable definitions and a complete inference contract {#section-9-10}

Distances in Equation (9.15) produce the distance modulus for positive luminosity distance and the commonly compressed BAO distance

$$\begin{equation}
 \mu=5\log_{10}(D_L/10\,\mathrm{pc}),\qquad
 D_H=c/\mathrm{ExpRate},\qquad D_V=[zD_M^2D_H]^{1/3} .
\end{equation} \tag{9.33}$$

Modern measurements can instead retain $D_M$ and $D_H$ separately. BAO comparison also needs a consistently computed sound horizon; a background $\mathrm{ExpRate}(z)$ alone does not supply the baryon-photon physics. For temperature fluctuations expanded in spherical harmonics, statistical isotropy gives

$$\begin{equation}
 \langle a_{\ell m}a_{\ell'm'}^*\rangle
           =C_\ell\delta_{\ell\ell'}\delta_{mm'} .
\end{equation} \tag{9.34}$$

This defines the angular spectrum, not the Einstein--Boltzmann transfer functions required to predict it. The conventional present-day $\sigma_8$ is $\sigma_R$ for a normalized spherical top hat at $R=8h_{100}^{-1}$ Mpc, where $h_{100}=H_0/(100\ \mathrm{km\,s^{-1}\,Mpc^{-1}})$. This $h_{100}$ is not a metric perturbation. Redshift-space analyses probe combinations such as $f\sigma_8$ under their bias and velocity model.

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

At fixed data dimension the last two terms are constant exactly when $\det C$ is parameter independent. Even then, varying $C$ can change the quadratic term and contribute to Fisher information. Keep the full density for evidence calculations. With fixed $C$, differentiating and taking the model expectation gives the Fisher matrix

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
\tau_{\mathrm{re}},\vartheta_{\mathrm{native}})$, but every native entry needs its definition, units, prior, forward effect and degeneracies. Section 8.6 gives an exact background degeneracy; unidentifiable parameter labels do not become measured quantities. Survey-specific selection, covariance and nuisance treatment belong to the verification program in the scientific-verification discussion. No observations are fitted here.



<!-- ATLAS-BEGIN AERA-V09-0064 -->
<figure class="atlas-figure" id="figure-9-10" data-atlas-id="AERA-V09-0064">
<img src="../assets/repaired/AERA-V09-0064-r11.svg" style="width:100%" alt="Three directional distances D_M, D_H and D_V enter the volume comparison. A measured ruler additionally requires r_d." />
<figcaption><strong>Figure 9.10. An isotropic BAO distance compresses two geometric directions.</strong> Choose a flat dust comparison ExpRate/H₀=(1+z)<sup>3/2</sup> and distances in units c/H₀. Then $D_M=2[1-(1+z)^{-1/2}]$ and $D_H=(1+z)^{-3/2}$. The source’s isotropic compression is $D_V=[zD_M^2D_H]^{1/3}$. At $z=1$ the left ellipsoid with semiaxes $(D_M,D_M,zD_H)$ has the same Euclidean volume as the sphere of radius $D_V$. This is a glyph for the product, not an embedding of a physical acoustic shell. The right panel retains the two directional contributions before compression. In a small-separation standard-ruler comparison, transverse angle and radial redshift intervals require an independently calculated comoving sound ruler $r_d$ through $r_d/D_M$ and $r_d/D_H$. No $r_d$, acoustic transfer calculation or observed BAO likelihood is invented here. <span class="figure-conditions">Conditions: Flat dust $\mathrm{ExpRate}(z)/H_0=(1+z)^{3/2}$, normalized c/H₀ units and a₀=1; Ellipsoid and sphere are equal-volume parameter glyphs at z=1; Sound horizon $r_d$ is an additional physical input; ruler intervals use a small-separation approximation.</span> <span class="figure-status">Calculated declared flat dust distance compression and ruler geometry.</span> <a class="figure-section" href="#section-9-10">§9.10</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0064 -->

## 9.11 Cycle lineage, memory and the conditional return architecture {#section-9-11}

Cycle dynamics must keep the background, fields, network, inherited data and entropy distinct. One state description is

$$\begin{equation}
 \mathcal C_n=(a_n,\mathrm{ExpRate}_n,\Phi_n,\mathcal N_n,\mathcal I_n,S_n),\quad
 \mathcal U_n(t_2,t_1):\mathcal C_n(t_1)\to\mathcal C_n(t_2),\quad
 \mathcal B_n:\mathcal C_n^{\mathrm{end}}\to
                         \mathcal C_{n+1}^{\mathrm{begin}} .
\end{equation} \tag{9.39}$$

The tuple defines state variables; the arrows additionally require actual dynamics. The Dark Energy discussion gives an actual conditional partial-return architecture; it does not prove every cross-cycle arrow is total or invertible. Candidate invariants would require a defined $\mathcal J$ and controlled error in $\mathcal J(\mathcal C_{n+1})=\mathcal J(\mathcal C_n)+\epsilon_n$. A probabilistic alternative would require a normalized kernel $\int K_n(I'\mid I)\,dI'=1$ and a declared measure.

Here $U$ is the proposed basin and $\varphi_t$ evolves the initial state $x_0$. Distance to the set $\mathcal W$ can tend to zero without the trajectory converging to a particular member of that set.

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



At cycle n, CycleFields supplies the field configuration and CycleGraph the network of vertices, edges and weights. In CycleRecord these entries follow scale and expansion rate. The inherited data CycleInfo and entropy complete the record.

<!-- ATLAS-BEGIN AERA-V09-0007 -->
<figure class="atlas-figure" id="figure-9-11" data-atlas-id="AERA-V09-0007">
<img src="../assets/derived/0188cb50f513e178709f6a070c9ca7d369a61278d62104c86f94c9cdefcc6281.svg" style="width:100%" alt="A cycle state keeps six kinds of data distinct" />
<figcaption><strong>Figure 9.11. A cycle state keeps six kinds of data distinct.</strong> The six-field cycle record CycleRecord=(aₙ,ExpRate,CycleFields,CycleGraph,CycleInfo,Sₙ) separates background scale and rate, native field configuration, network organization, inherited information and entropy. The cards show roles, not numerical state values or a derived product topology. An actual state space must type each component and impose the required constraints. The alternative five-field record (a,ExpRate,ρ,T,I) in equation (9.61) is another organizing choice; its topology entry T and density ρ cannot silently replace the network, fields or entropy without a specified dictionary. Neither record defines the within-cycle evolution Uₙ, cross-cycle map Bₙ, or an invariant that survives a transition. Those maps and their admitted domains remain distinct structures. The current conditional native return architecture is retained; this plate does not claim that every return is total, invertible or recurrent. <span class="figure-conditions">Conditions: The six cards are roles from equations (9.39) and (9.101); no new coordinate realization is assigned; The alternative record in (9.61) requires its own typing; no equality of the two carriers is implied.</span> <span class="figure-status">Source-exact organizational records with explicit carrier distinctions.</span> <a class="figure-section" href="#section-9-11">§9.11</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0007 -->

### 9.12 Memory diagnostics with specified carriers {#section-9-12}

For an actual state/noise model, one can define $x_{n+1}=\mathcal T_n(x_n,\eta_n)$. If the carrier is quantum, a separately justified CPTP channel gives $\rho_{n+1}=\mathcal E_n(\rho_n)$, with fidelity $F_n=F(\rho_n,\mathcal R_n(\rho_{n+1}))$ for a specified decoder. A fixed state $\mathcal T(x_*)=x_*$ does not alone prove stability, uniqueness or a finite basin. For a real observable with finite second moments and second-order stationarity, classical correlation retention at nonnegative lag can use

$$\begin{equation}
 C(k)=\langle O_nO_{n+k}\rangle-
              \langle O_n\rangle\langle O_{n+k}\rangle,
 \qquad C(k)=C(0)e^{-k/\tau_{\mathrm{mem}}}
\end{equation} \tag{9.42}$$

with the second expression conditional on exponential decay and a positive retention time in the same cycle-count unit as the lag. A causal linear-response example is

$$\begin{equation}
 y(t)=\int_{-\infty}^{t}K(t-s)x(s)\,ds,
\end{equation} \tag{9.43}$$

requiring convergence, units, a causal kernel and a realization. For a positive number of nodes the mean phase has a direction only if the mean phasor is nonzero. The phase coherence statistic $re^{i\Phi}=N^{-1}\sum_je^{i\phi_j}$ is bounded by $r\le1$, but synchronization is not recoverable storage without an encoding/readout. Entropy balance $\partial_\mu J_S^\mu=\sigma_S\ge0$ likewise presupposes the current and coarse-graining, with covariant form on curved backgrounds.

The source-specific gaps are the actual cycle-memory channel, ER-assistance resource/error model, synchronization law, admitted carrier for the White-State imprint functional, retention bound and readout. Existing memory-effect evidence is not transferred automatically to every related title. The conditional native return in the Dark Energy discussion and the exact finite-channel tests in the quantum-gravity treatment show what can already be proved and what extra input a physical cosmological memory claim still needs.



<!-- ATLAS-BEGIN AERA-V09-0054 -->
<figure class="atlas-figure" id="figure-9-12" data-atlas-id="AERA-V09-0054">
<img src="../assets/derived/aa161fbe87a2c79c393846b6a5a855707111365019c60aaecdcbabad58d5b914.svg" style="width:100%" alt="A normalized memory channel gives a calculable retention law" />
<figcaption><strong>Figure 9.12. A normalized memory channel gives a calculable retention law.</strong> Choose a classical stationary Markov chain Xₙ∈{−1,+1} with independent symmetric flip probability q=0.1 per step and one-step transition matrix K shown on the left. Its rows sum to one with respect to counting measure and its stationary distribution is (1/2,1/2). With observable Oₙ=Xₙ, the mean is zero and C(0)=1. Independent matrix powers give C(k)=(1−2q)ᵏ, so the source’s exponential retention form is exact here with τ=−1/ln(1−2q)=4.481 channel steps. The effective k-step bit error is p<sub>k</sub>=[1−(1−2q)ᵏ]/2. Reading the final sign directly gives mutual information I(X₀;X<sub>k</sub>)=1−h₂(p<sub>k</sub>) bits for the uniform input, where h₂ is binary entropy. Correlation and information are different quantities. The declared carrier, stationary distribution, channel and readout make both computable; no cosmological memory rate, quantum carrier or native kernel is inferred. <span class="figure-conditions">Conditions: The carrier is a classical sign bit with uniform stationary input, symmetric q=0.1 flips and direct final-sign readout; Lag is measured in identical channel steps; no conversion to a physical cosmic-cycle duration is supplied.</span> <span class="figure-status">Calculated finite normalized classical channel and exact retention.</span> <a class="figure-section" href="#section-9-12">§9.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0054 -->



<!-- ATLAS-BEGIN AERA-V09-0055 -->
<figure class="atlas-figure" id="figure-9-13" data-atlas-id="AERA-V09-0055">
<img src="../assets/derived/fdf3a04ee5dbc054dbfe9a4313c35861f58932c43f60bdd3f3adbb7a07d81172.svg" style="width:100%" alt="A causal memory response needs a specified kernel" />
<figcaption><strong>Figure 9.13. A causal memory response needs a specified kernel.</strong> The source’s causal linear-response form becomes calculable after choosing a kernel and compatible units. Here K(u)=τ⁻¹ exp(−u/τ) for u≥0 and zero otherwise, with τ=1 in the chosen time unit. Its integral is one. For a unit step x(s)=0 before zero and x(s)=1 after zero, the response is y(t)=0 before zero and y(t)=1−exp(−t/τ) for t≥0. The surface shows the contributing integrand exp[−(t−s)] on 0≤s≤t; points at future input times s&gt;t are excluded. Direct quadrature verifies the response, which also satisfies τẏ+y=x and approaches the constant input. K has inverse-time dimensions when x and y have the same units. The plotted surface is a time/lag calculation, not physical space. This declared scalar filter supplies neither a native carrier nor a cosmological memory calibration. <span class="figure-conditions">Conditions: The input is a dimensionless unit step, the positive kernel scale is τ=1 chosen time unit, and output units match input; Integration is over the admitted past; kernel normalization and convergence are explicit.</span> <span class="figure-status">Calculated causal exponential filter with exact step response.</span> <a class="figure-section" href="#section-9-12">§9.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0055 -->



<!-- ATLAS-BEGIN AERA-V09-0056 -->
<figure class="atlas-figure" id="figure-9-14" data-atlas-id="AERA-V09-0056">
<img src="../assets/derived/8cbe5b643125b413a6fa7c2af3762c8a937a5e65724c57a38f43f42ebac5d83d.svg" style="width:100%" alt="Perfect phase coherence can coexist with lost information" />
<figcaption><strong>Figure 9.14. Perfect phase coherence can coexist with lost information.</strong> The source’s phase coherence statistic is the magnitude r of the mean unit phasor and satisfies 0≤r≤1. This declared classical example uses six oscillators and a fixed reference oscillator of phase zero. A uniform input bit is encoded by setting all six phases to zero for bit 0 or π for bit 1. The decoder reads the sign of the mean cosine relative to that reference. Both codewords have r=1, and an identity channel preserves one bit of mutual information. A second explicitly defined channel sets every output phase to zero regardless of input. It still has r=1, but its output is constant and contains zero information about the input. Thus perfect phase alignment is compatible with either retained or erased memory. The comparison uses classical referenced phases, not an observable quantum global phase. No native encoding, synchronization law, White-State carrier or physical erasure mechanism is assigned by this example. <span class="figure-conditions">Conditions: Six classical oscillators share a fixed phase reference; input bits are uniform and the encoding and sign decoder are explicit; The two chosen channels are phase preservation and deterministic reset to phase zero.</span> <span class="figure-status">Calculated classical coherence and fixed-code information comparison.</span> <a class="figure-section" href="#section-9-12">§9.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0056 -->

## 9.13 Redshift transport and background solution details {#section-9-13}

The distance construction uses a frequency law that follows directly from the admitted metric. Let $k^\mu=dx^\mu/d\lambda$ be an affinely parameterized future null geodesic, and use $c=1$ in this calculation. The null constraint and temporal geodesic equation are

$$a^2\gamma_{ij}k^ik^j=(k^0)^2,\qquad
 \frac{dk^0}{d\lambda}+a\dot a\gamma_{ij}k^ik^j=0. \tag{9.44}$$

For comoving observers $u=\partial_t$, frequency is proportional to $-u\cdot k=k^0>0$. Dividing the second relation by $dt/d\lambda=k^0$ gives $dk^0/dt=-\mathrm{ExpRate}\,k^0$. Integration yields $ak^0=\mathrm{constant}$ and therefore $\omega_{\rm emit}/\omega_{\rm receive}=a_0/a_{\rm emit}$. This redshift relation assumes comoving endpoints and null geodesic propagation. Pure absorption reduces the received flux without changing the redshift of photons that follow those same geodesics. Let $t_e$ and $t_o$ be the emission and reception times of one pulse between fixed comoving endpoints. Write $a_e=a(t_e)$ and $a_o=a(t_o)$. For a neighboring pulse on the same path, varying both limits at fixed separation gives

$$\int_{t_e}^{t_o}\frac{dt}{a(t)}=\text{fixed comoving separation},\qquad
 \frac{\delta t_o}{a_o}=\frac{\delta t_e}{a_e}. \tag{9.45}$$

Together with photon energy redshift this gives the two flux factors in the luminosity-distance argument, without identifying angular distance and luminosity distance.

The single-fluid solutions also follow without a hidden choice of time origin. For $k=\Lambda=0$, $a>0$, $w>-1$ with w constant and positive reference density, set $s=3(1+w)/2>0$ and $C=(8\pi G_N\rho_0a_0^{2s}/3)^{1/2}$. Continuity and the expanding Friedmann branch give

$$\dot a=Ca^{1-s},\qquad
 \frac{d(a^s)}{dt}=sC,\qquad
 a(t)=[sC(t-t_B)]^{1/s}\quad(t>t_B). \tag{9.46}$$

Thus the claimed radiation and dust powers follow by substitution. For $w=-1$, the continuity equation gives constant density and the positive branch instead solves $\dot a=\mathrm{ExpRate}_\Lambda a$, giving $a=a_*e^{\mathrm{ExpRate}_\Lambda(t-t_*)}$. The integration constant is initial data; the native source does not select it merely by supplying the reduction.



<!-- ATLAS-BEGIN AERA-V09-0022 -->
<figure class="atlas-figure" id="figure-9-15" data-atlas-id="AERA-V09-0022">
<img src="../assets/derived/7ba52888dac42bcc19e93086747d9a0016b899d471c691902e731f42457dfa64.svg" style="width:100%" alt="The scale factor sets the expansion rate and clock conversion" />
<figcaption><strong>Figure 9.15. The scale factor sets the expansion rate and clock conversion.</strong> For flat Einstein expansion with Λ=0 and a separately conserved positive-density fluid of constant w&gt;−1, the source integrates a(t)=[sC(t−tB)]<sup>1/s</sup>, s=3(1+w)/2. The plot chooses tB=0 and a(1)=1, giving powers p=1/2, 2/3 and 2. These represent radiation, dust and w=−2/3 respectively. Differentiation gives ExpRate=p/t and deceleration q=(1−p)/p. Integrating dη=dt/a from the common reference t=1 gives the right curves. Their equality at the reference is a coordinate normalization, not equal ExpRate or an inferred native initial condition. The conformal expansion rate aH is a clock-dependent background quantity and is not the Helicon. <span class="figure-conditions">Conditions: t&gt;0, tB=0, a(1)=1, k=Λ=0 and separate conservation; Declared constant w=1/3, 0, −2/3; positive branch and corresponding power p; Conformal time is anchored to zero at t=1 for each separate background.</span> <span class="figure-status">Calculated exact flat single-fluid scale and conformal-time histories.</span> <a class="figure-section" href="#section-9-13">§9.13</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0022 -->



<!-- ATLAS-BEGIN AERA-V09-0049 -->
<figure class="atlas-figure" id="figure-9-16" data-atlas-id="AERA-V09-0049">
<img src="../assets/derived/ab40b6e7262503a92a7eb970dd9f7f6978b932fd013cae82dd35dc97b68eed37.svg" style="width:100%" alt="Null transport links photon redshift to expansion history" />
<figcaption><strong>Figure 9.16. Null transport links photon redshift to expansion history.</strong> Choose the complete flat dust background a(t) = t<sup>2/3</sup>, t&gt;0, with receiver time tₒ=1 and aₒ=1. A comoving emitter at χ=1 sends the plotted ray at tₑ=8/27, because the radial null integral from tₑ to one equals one. With H(t) = ExpRate(t), the affine null geodesic equation gives d(k⁰)/dt = −Hk⁰, so ak⁰ is constant. Here H₀ is the expansion rate at the receiver time. Its emitted-to-received frequency ratio and infinitesimal arrival-time dilation are both aₒ/aₑ=9/4, yielding z=5/4. Expressing the same ExpRate=2/(3t) in redshift gives ExpRate/H₀ = (1+z)<sup>3/2</sup>. The right point corresponds to the same emitter. These exact relations declare the background and observer motion; they do not choose a physical H₀ calibration or fit measurements. <span class="figure-conditions">Conditions: Flat dust a=t<sup>2/3</sup>, t&gt;0, c=1, comoving emitter χ=1 and receiver at χ=0; aₒ=tₒ=1 and H₀=2/3 in the declared time units; Null geodesics, no absorption and no peculiar Doppler factors.</span> <span class="figure-status">Calculated exact flat dust redshift and infinitesimal pulse transport.</span> <a class="figure-section" href="#section-9-13">§9.13</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0049 -->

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



<!-- ATLAS-BEGIN AERA-V09-0009 -->
<figure class="atlas-figure" id="figure-9-17" data-atlas-id="AERA-V09-0009">
<img src="../assets/derived/8fa61b638618c80630948905bb14c891799e1baf5d718e8cf049bad0e303a9a4.svg" style="width:100%" alt="Smoothing selects spectral power before forming a variance" />
<figcaption><strong>Figure 9.17. Smoothing selects spectral power before forming a variance.</strong> For a statistically homogeneous, isotropic, zero-mean real field, choose P(k) = A exp(−L²k²) and the normalized real-space Gaussian smoothing window whose Fourier transform is W(kR) = exp[−(kR)²/2]. The complete three-dimensional covariance contraction reduces to the radial integral with angular factor 1/(2π²). With A = 1 and L = 0.5 in declared units, its exact value is A/[8π<sup>3/2</sup>(L² + R²)<sup>3/2</sup>]. The surface displays the nonnegative radial integrand; the right curve and independent quadrature show its integral. Increasing R removes short-wavelength power and lowers the variance. This construction uses a density-variable spectrum throughout. It does not substitute an initial curvature spectrum without a transfer normalization. The conventional σ₈ is obtained only after specifying the appropriate window, physical scale 8h₁₀₀⁻¹ Mpc and actual density spectrum; this Gaussian comparison does not assign it a measured value. <span class="figure-conditions">Conditions: Homogeneous and isotropic density field; the spectrum is nonnegative and integrable with the selected window; A = 1 and L = 0.5 in comparison units; R ≥ 0, with zero the unsmoothed limit; The spherical angular reduction and Fourier normalization match the source convention.</span> <span class="figure-status">Calculated exact finite Gaussian smoothing example.</span> <a class="figure-section" href="#section-9-14">§9.14</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0009 -->

## 9.15 Cosmological definitions and their domains {#section-9-15}

Background realization, a bounce, recurrence, perturbation growth, observational response and memory are distinct parts of a cosmological model. A shared parameter symbol cannot identify their state spaces or transition maps. In particular, topology data must not be used as a transition operator without an actual map.

A bounce model can carry candidate data $\mathrm{BounceData}_b=(\tau_b,\chi_b,\rho_{{\rm ER},b},\mathcal N_b,\mathcal C_b)$ without thereby defining the White State. Possible observable comparisons include $\Delta P_{\mathcal R}$, $\Delta P_h$, $f_{\rm NL}$, oscillations and low-multipole features; no amplitudes follow from this list. A network invariant between $\mathcal N_-$ and $\mathcal N_+$ requires definition. A nucleation interface $\mathcal N_{\mathcal W}:\mathcal W\times\Xi\to\mathfrak U_{n+1}$ needs a seed carrier, target class and admissibility conditions. An imprint map $\mathcal I_{\rm WS}:\mathrm{Precursor\,Data}\to\mathrm{White\,State\,Memory}$ likewise needs a defined carrier, invariant and readout.

The normalized Genesis collapse construction is already defined. Its cosmological use requires the additional map from native inputs and outputs to nonlinear density evolution and observed structure. The action-derived sector stress and the readable helicities derived on the adopted native tensor sector (§1.42) retain their stated domains independently of that cosmological application.



<!-- ATLAS-BEGIN AERA-V09-0010 -->
<figure class="atlas-figure" id="figure-9-18" data-atlas-id="AERA-V09-0010">
<img src="../assets/derived/780a0d82c0b71bea5434f3aca6960cd5dc4ad638b56db5301b5b3b33c46fb9b2.svg" style="width:100%" alt="A cosmological construction has distinct mathematical tasks" />
<figcaption><strong>Figure 9.18. A cosmological construction has distinct mathematical tasks.</strong> The source distinguishes a cosmological background realization, a bounce mechanism, perturbation dynamics, observational response, cycle evolution and memory. The six boxes organize these tasks without asserting that a shared symbol identifies their state spaces. For example, topology data are not a transition operator, a list of possible observables predicts no amplitudes, and a White-State imprint needs an actual carrier, invariant and readout. The background, distance, growth and spectral calculations have their stated conditional domains. Existing native sector stress, spin-2 and normalized Genesis collapse constructions remain established on their own domains; the absence of one further cosmological correspondence does not remove them. Connections between the boxes require explicit reductions, dynamical maps or measurement models. This is a source-domain guide rather than an additional physical model. <span class="figure-conditions">Conditions: Cards organize the source discussion and are not a numerical model or a new dependency graph; No existing native construction is reclassified as missing.</span> <span class="figure-status">Source-based map of distinct construction domains.</span> <a class="figure-section" href="#section-9-15">§9.15</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0010 -->

## 9.16 The construction boundary {#section-9-16}

The calculations establish the background curvature, conservation laws, component scaling, distance relations, horizon distinctions, local bounce conditions, the separate modified illustration, linear growth and spectral contractions under their stated hypotheses. They also define possible observational comparisons and memory conditions. They do not select a unique native cosmological state, perturbation spectrum, bounce mechanism, recurrence law, absolute memory calibration or observational likelihood. Each further physical claim requires its own realization and evidence.

## 9.17 Further mathematical specializations {#section-9-17}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 9.18 Homogeneous-isotropic geometry {#section-9-18}

The standard cosmological background is the FLRW line element

$$ds^2=-dt^2+a(t)^2\left[\frac{dr^2}{1-kr^2}+r^2d\Omega^2\right]. \tag{9.49}$$

Homogeneity, isotropy, curvature convention, and cosmic time are explicit assumptions.

## 9.19 Cosmological principle {#section-9-19}

As in §9.2, the idealized spatial metric has six locally defined Killing fields, independent as elements of the Killing algebra. The symmetry condition is

$$\mathcal L_{\xi_i}h_{ab}=0
\quad\text{for six independent spatial Killing fields}. \tag{9.50}$$

The principle is an idealized symmetry statement, not an assertion of exact small-scale uniformity.

## 9.20 Expansion rate {#section-9-20}

The Hubble parameter is

$$\mathrm{ExpRate}=\frac{\dot a}{a}. \tag{9.51}$$

An observational comparison requires a specified measurement and calibration model. Examples include distance versus redshift and, by §9.4, the change of cosmic time with redshift.

## 9.21 Friedmann constraint {#section-9-21}

Throughout this background comparison $G_N$ denotes Newton’s constant. Two spacetime indices on $G_{\mu\nu}$ identify the Einstein tensor.

For Einstein gravity with total density rho,

$$\mathrm{ExpRate}^2+\frac{k}{a^2}
=\frac{8\pi G_N}{3}\rho+\frac{\Lambda}{3}. \tag{9.52}$$

Native corrections require their own stress-energy, coupling, and reduction derivation.

## 9.22 Acceleration equation {#section-9-22}

The background acceleration obeys

$$\frac{\ddot a}{a}
=-\frac{4\pi G_N}{3}(\rho+3p)+\frac{\Lambda}{3}. \tag{9.53}$$

Equation (9.53) holds under the same assumptions.

## 9.23 Continuity equation {#section-9-23}

Covariant conservation gives

$$\dot\rho+3\mathrm{ExpRate}(\rho+p)=0. \tag{9.54}$$

Equation (9.54) holds for a homogeneous perfect-fluid total source.

## 9.24 Cosmological constant {#section-9-24}

The constant may be represented as a vacuum sector,

$$\rho_{\Lambda}=\frac{\Lambda}{8\pi G_N},
\qquad
p_{\Lambda}=-\rho_{\Lambda}. \tag{9.55}$$

A relaxation mechanism is additional physics not supplied by this rewriting.



<!-- ATLAS-BEGIN AERA-V09-0015 -->
<figure class="atlas-figure" id="figure-9-19" data-atlas-id="AERA-V09-0015">
<img src="../assets/derived/ca445df4e0dfd5ba87fbbecce031eed00a71bdeec4c3daf9fe57f0b222cfd22a.svg" style="width:100%" alt="The vacuum density stays constant while the normalized pressure is negative. Counting both copies doubles the source." />
<figcaption><strong>Figure 9.19. A constant vacuum density has negative pressure.</strong> In the source’s c=1 convention, a constant vacuum contribution has density $\rho_\Lambda=\Lambda/(8\pi G_N)$ and pressure $p_\Lambda=-\rho_\Lambda$. The left normalized comparison uses the extensive energy $E=\rho_\Lambda V$, whose reversible volume derivative gives that negative pressure. A fixed energy budget has zero volume derivative instead and is shown only as a contrasting law. Constant density and pressure satisfy homogeneous separate continuity because their sum vanishes. The tensor is $-\rho_\Lambda g_{\mu\nu}$; moving it across Einstein’s equation produces the equivalent geometric Λ term. It is included once. This algebraic rewriting does not derive a relaxation process or identify a native microscopic selection rule. <span class="figure-conditions">Conditions: c=1 and positive constant $\rho_\Lambda$; all displayed quantities are normalized to declared references; Pressure interpretation uses a reversible homogeneous volume variation with other inputs fixed; The geometric Λ and vacuum-source descriptions are equivalent placements of one contribution.</span> <span class="figure-status">Source vacuum identity and specified extensive-energy example.</span> <a class="figure-section" href="#section-9-24">§9.24</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0015 -->

## 9.25 Effective closure sector {#section-9-25}

The effective density $\rho_{\mathrm{eff}}$ expresses the correction in density units in the stated convention.

A generic cosmological correction can be isolated as

$$\mathrm{ExpRate}^2+\frac{k}{a^2}
=\frac{8\pi G_N}{3}(\rho+\rho_{\mathrm{eff}}). \tag{9.56}$$

Equation (9.56) is a bookkeeping schema. The Cosmological Closure construction does not by itself determine $\rho_{\mathrm{eff}}$.



<!-- ATLAS-BEGIN AERA-V09-0016 -->
<figure class="atlas-figure" id="figure-9-20" data-atlas-id="AERA-V09-0016">
<img src="../assets/derived/62bb5e6f505dcd9199c7d3340cd054b000a347584891c1e0a677145bd19fb44f.svg" style="width:100%" alt="An added density needs a compatible pressure and evolution" />
<figcaption><strong>Figure 9.20. An added density needs a compatible pressure and evolution.</strong> Declare ΔF(a)=0.08a⁻²(1+0.25a) and interpret it as a separately conserved effective fluid on an interval with a&gt;0 and ExpRate≠0. In units $8\pi G_N=1$ its density is $3\Delta_F$. Separate continuity then requires p=−3ΔF−dΔF/d ln a, giving p=−0.08a⁻²−0.04a⁻¹. The right panel evaluates the independent continuity residual: it vanishes with this pressure but not if pressure is simply set to zero. A valid positive comparison expansion is ExpRate²=0.3a⁻³+0.6+ΔF. Both ordinary sectors and the effective sector have explicitly assigned continuity laws in that example. The source’s empty correction slot by itself determines none of these choices; a native correction requires its actual action, reduction and conservation compatibility. <span class="figure-conditions">Conditions: $8\pi G_N=1$, a&gt;0, and N=ln a on ExpRate≠0 intervals; ΔF is a declared illustration and is additionally assumed to be separately conserved; The source pressure is derived from that assumption; no native correction is inferred.</span> <span class="figure-status">Calculated declared effective-fluid compatibility test.</span> <a class="figure-section" href="#section-9-25">§9.25</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0016 -->

## 9.26 Background perturbations {#section-9-26}

Linear cosmological structure is organized by

$$g_{\mu\nu}=\bar g_{\mu\nu}+\delta g_{\mu\nu},
\qquad
\rho=\bar\rho+\delta\rho. \tag{9.57}$$

Gauge, mode sector, and initial conditions must be stated.

## 9.27 Density contrast {#section-9-27}

For positive mean matter density the dimensionless matter perturbation is

$$\delta=\frac{\delta\rho}{\bar\rho}. \tag{9.58}$$

Growth depends on the background and source dynamics.

## 9.28 Power spectrum {#section-9-28}

For a statistically homogeneous and isotropic field with a spectral density, the two-point function in the stated Fourier convention has the following form.

$$\langle\delta(\mathbf k)\delta(\mathbf k')\rangle
=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P(k). \tag{9.59}$$

Homogeneity gives the translation delta in (9.59). Translation multiplies the Fourier pair by the phase associated with the sum of the two wave vectors. Invariance under every translation restricts the covariance to opposite vectors.

Dependence on the scalar magnitude $k$, rather than the vector $\mathbf k$, additionally assumes statistical isotropy. For example, a cosine of the first Cartesian coordinate with uniform random phase is translation invariant in law. Its covariance is half the cosine of the first component of the separation, so equal lengths in different directions need not give equal covariances.



<!-- ATLAS-BEGIN AERA-V09-0017 -->
<figure class="atlas-figure" id="figure-9-21" data-atlas-id="AERA-V09-0017">
<img src="../assets/derived/e52f7668042967ecadc25ed220684f1bb0bb9d6ff200f3910bffcadaed037e1a.svg" style="width:100%" alt="A real perturbation pairs opposite Fourier wave vectors" />
<figcaption><strong>Figure 9.21. A real perturbation pairs opposite Fourier wave vectors.</strong> On a periodic square of side 2π, choose δ = 0.10 cos(x + y + φ₁) + 0.08 cos(2x − y + φ₂). The displayed realization sets φ₁ = 0.3 and φ₂ = 1.2. Its mean is zero and |δ| ≤ 0.18, so the normalized density 1 + δ stays positive. Opposite Fourier coefficients satisfy c₋ₖ = cₖ*. An ensemble with independent uniform phases is translation invariant. In the covariance without conjugation, a coefficient at k contracts with the coefficient at −k; its nonzero entries are amplitude squared divided by four. With a conjugated second coefficient the matching rule would instead be q = k. The finite-box matrix is the discrete counterpart of the source distributional law, using its own declared normalization. Statistical isotropy is an additional assumption and is not satisfied by this selected two-direction spectrum. It therefore illustrates real-field and homogeneity structure without claiming an isotropic cosmic spectrum. <span class="figure-conditions">Conditions: Finite two-dimensional periodic square with side 2π; Two nonzero wave vectors (1,1) and (2,−1), with their conjugate partners; Independent uniform phases define statistical homogeneity; isotropy is not assumed.</span> <span class="figure-status">Calculated discrete real-field and homogeneous phase-ensemble example.</span> <a class="figure-section" href="#section-9-28">§9.28</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0017 -->

## 9.29 Cosmological reduction {#section-9-29}

A native micro-to-background construction would require

$$\mathcal R_{\mathrm{cos}}:
\mathcal X_{\mathrm{micro}}
\longrightarrow(a,\mathrm{ExpRate},\rho,p,\Pi). \tag{9.60}$$

Equation (9.60) is a map schema. Its fifth output slot has no specified type or law here. The homogeneous scalar reduction below uses the first four quantities and does not require a value in that slot.

The current package supplies a concrete homogeneous reduction ansatz $\tau=\tau(t)$, $\chi_a=\chi_a(t)$, with $\rho_{\mathrm{tot}}=\rho_\tau+\rho_\chi+\rho_{\mathrm{mix}}+\rho_{ER}+\rho_m$ and the corresponding total pressure in the Friedmann and acceleration equations. This supersedes a purely empty Module 10 construction. Its actual sector stress is developed in Section 2.10, equation (2.28). The consistent scalar equations and their conservation identity are equations (2.29)–(2.33), with homogeneous reduction in Sections 9.39 and 9.50. If a sector convention already includes the interaction, remove the separate mix entry rather than count it twice. It still leaves $\dot\rho^{(\mathrm{eff})}_{ER}=\mathcal F(\rho^{(\mathrm{eff})}_{ER},\rho_\chi,\rho_\tau,a)$ as a specified-function requirement, not an evaluated universal evolution. Neither homogeneity nor the smooth Genesis--GR representation proves a microscopic cosmological realization or a cycle transition.

## 9.30 Cycle state {#section-9-30}

For cycle n, CycleBrief records scale, expansion rate, density, topology and inherited data in that order.

A cosmological cycle may be recorded as

$$\mathrm{CycleBrief}_n=(a_n,\mathrm{ExpRate}_n,\rho_n,\mathcal T_n,\mathcal I_n). \tag{9.61}$$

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



The White-State condition sets the weight operator WhiteWeight equal to the identity. A passage from CollapseSpace to ExpandSpace would still require a transition map BounceMap. The proposed bounce record starts with the phase BouncePhase and the chromatic field BounceChrom. BounceERDen is the Einstein–Rosen density evaluated at the candidate bounce.

<!-- ATLAS-BEGIN AERA-V09-0020 -->
<figure class="atlas-figure" id="figure-9-22" data-atlas-id="AERA-V09-0020">
<img src="../assets/derived/1d1dd85938bfa3861d93d4486d74f67bc6b46239aeb0fc8667d468154175821f.svg" style="width:95%" alt="Defined White-State data and a separate transition law" />
<figcaption><strong>Figure 9.22. Defined White-State data and a separate transition law.</strong> The current native White-State data are explicitly χ=0, ∇τ=0 and Wᵢⱼ=δᵢⱼ, equivalently WhiteWeight=I for the stated weight operator. These joint structural conditions are shown together and are not treated as undefined. The cosmological transition BounceMap from CollapseSpace to ExpandSpace in equation (9.63) is separately a typing requirement; its domain, realization and dynamics do not follow from the shared letter W. The bounce-facing tuple BounceData<sub>b</sub> = (BouncePhase<sub>b</sub>, BounceChrom<sub>b</sub>, BounceERDen<sub>b</sub>, N<sub>b</sub>, C<sub>b</sub>) records candidate data and is not an exact definition of the White State. A time-dependent bounce, fluctuation Hessian and attracting cosmological flow require their own construction. The Core coupling-domain question is also separate from the normalized local collapse map and verified mote algebra. Dashed arrows indicate the source-specific transition requirement, not a solved trajectory. <span class="figure-conditions">Conditions: The three native conditions are simultaneous; no finite matrix dimension is assigned by this diagram; The transition BounceMap, native weight matrix WhiteWeight and bounce-facing tuple have distinct declared roles.</span> <span class="figure-status">Source-exact joint native condition and conditional cosmological interface.</span> <a class="figure-section" href="#section-9-32">§9.32</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0020 -->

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

$$G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G_N\,T_{\mu\nu}. \tag{9.66}$$

Any native correction must specify whether it modifies geometry, stress-energy, coupling, or the reduction map.

## 9.37 Homogeneous source {#section-9-37}

A perfect-fluid source has

$$T_{\mu\nu}=(\rho+p)u_\mu u_\nu+p g_{\mu\nu}. \tag{9.67}$$

The variables are effective background quantities unless a microscopic dictionary is supplied.

## 9.38 Expansion variable {#section-9-38}

The Hubble parameter is

$$\mathrm{ExpRate}=\frac{\dot a}{a}. \tag{9.68}$$

## 9.39 Friedmann constraint {#section-9-39}

The temporal field equation gives

$$\mathrm{ExpRate}^2+\frac{k}{a^2}=\frac{8\pi G_N}{3}\rho+\frac{\Lambda}{3}. \tag{9.69}$$

The Friedmann equations do not alone determine a native correction; its stress and dynamics must be specified.

For the displayed metric in cosmic proper time and $c=1$, direct curvature contraction gives

$$G_{00}=3(\mathrm{ExpRate}^2+k/a^2),\qquad
G_{ij}=-(2\dot {\mathrm{ExpRate}}+3\mathrm{ExpRate}^2+k/a^2)g_{ij}. \tag{9.70}$$

With $T_{00}=\rho$, $T_{ij}=pg_{ij}$, the temporal equation gives (9.69). In the sign convention of (9.6), subtracting three times (9.69) from the spatial equation yields $\dot {\mathrm{ExpRate}}=-4\pi G_N(\rho+p)+k/a^2$. Adding $\mathrm{ExpRate}^2$ then yields (9.71). This derivation never divides by $\mathrm{ExpRate}$, so it remains applicable at a regular turning point.

Here $W_\tau=\zeta V$, with $\zeta=1/2$ for the adopted displayed Module 4 action and $\zeta=1$ only for its explicitly selected alternate. The action-derived evolution, rather than the incompatible printed reduced equations, governs each branch. Here $\tau=\mathrm{PhaseSlot}$, $\chi_a=\mathrm{ChromField}_a$ for the seven chromatic components and $\gamma=\mathrm{PhaseMix}$ as in §2.10. The supplied derivative interaction contributes $\rho_{\mathrm{mix}}=p_{\mathrm{mix}}=\gamma b^a\dot\tau\dot\chi_a$, $b^a=\mathrm{ChromMetric}^{ab}\mathrm{ChromField}_b$. Include it exactly once. Set $\Lambda=0$ when matching Module 10 as printed, or add its vacuum contribution once; do not count it both geometrically and as source density.

On the current exact-GR admitted domain, the Genesis representation reproduces these contractions by the typed-operation identity in the "Typed closure contract" section of "Gravity-Matter Closure". It does not generate $\mathrm{ChromMetric}^{ab},U,V,\rho_{ER},p_{ER}$, initial data or an unrecorded correction $\Delta_F$. Source conservation and mutually consistent field equations remain necessary.

## 9.40 Acceleration equation {#section-9-40}

The spatial trace yields

$$\frac{\ddot a}{a}=-\frac{4\pi G_N}{3}(\rho+3p)+\frac{\Lambda}{3}. \tag{9.71}$$

Acceleration requires the right-hand side of (9.71) to be positive. With the cosmological constant counted once as vacuum and the total density positive, this requires total pressure below minus one third of the total density.

## 9.41 Continuity equation {#section-9-41}

Covariant conservation reduces to

$$\dot\rho+3\mathrm{ExpRate}(\rho+p)=0. \tag{9.72}$$

Equation (9.72) holds for a conserved total fluid.

## 9.42 Sector decomposition {#section-9-42}

For separately named background components,

$$\rho=\sum_A\rho_A,\qquad p=\sum_A p_A. \tag{9.73}$$

Equation (9.73) is bookkeeping. A native sector must earn its place through a defined stress-energy contribution and coupling rule.

## 9.43 Equation of state {#section-9-43}

A constant barotropic component is parameterized by

$$p_A=w_A\rho_A. \tag{9.74}$$

It is a phenomenological closure relation, not an explanation of microscopic origin.



<!-- ATLAS-BEGIN AERA-V09-0023 -->
<figure class="atlas-figure" id="figure-9-23" data-atlas-id="AERA-V09-0023">
<img src="../assets/derived/6f92ea9a9a846d22329a6eb58334843e3dce76fc962620a56aae90167f1dada5.svg" style="width:100%" alt="Separate conservation fixes the density scaling" />
<figcaption><strong>Figure 9.23. Separate conservation fixes the density scaling.</strong> For a positive homogeneous sector with constant equation of state p=wρ and separate conservation, integrating continuity gives ρ(a)=ρ₀(a/a₀)<sup>[−3(1+w)]</sup>. The surface uses a₀=1 and logarithmic density height, so every curve crosses zero at a=1. The dust, radiation and constant-vacuum limits follow at w=0, 1/3 and −1. On a flat Einstein background dominated by that single sector and with no separate Λ term, the acceleration diagnostic is q=(1+3w)/2. At w=−1 the expanding solution is exponential rather than the finite-power formula used for w&gt;−1. Interactions invalidate the isolated power law unless their source terms are accounted for; multiple components require their total stress. <span class="figure-conditions">Conditions: a&gt;0, ρ₀&gt;0, a₀=1 and constant −1≤w≤1/3; No inter-sector exchange for the displayed density law; q formula uses a flat single-fluid Einstein model and one vacuum placement.</span> <span class="figure-status">Calculated separately conserved constant-equation-of-state family.</span> <a class="figure-section" href="#section-9-43">§9.43</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0023 -->

## 9.44 Background scaling {#section-9-44}

For constant equation-of-state parameter and separate conservation,

$$\rho_A(a)=\rho_{A0}\,a^{-3(1+w_A)}. \tag{9.75}$$

Apply (9.72) to the separately conserved component A, substitute (9.74) and integrate as in (9.10), with the present scale factor normalized to one.

## 9.45 Density parameters {#section-9-45}

DensityFrac denotes the native contribution to the normalized Friedmann constraint at the selected epoch.

At a selected epoch the normalized Friedmann constraint is

$$1=\Omega_{\mathrm m}+\Omega_{\mathrm r}+\Omega_{\Lambda}+\Omega_k+\mathrm{DensityFrac}_{\mathrm{native}}. \tag{9.76}$$

Equation (9.76) is an effective decomposition. The final term is only a slot; no value or native content is inferred here.

The density parameters and $q$ in (9.77) require $\mathrm{ExpRate}\ne0$; use the unnormalized equations at a bounce. Formula (9.75) assumes $a_0=1$, or replace its power by $(a/a_0)^{-3(1+w_A)}$.

## 9.46 Deceleration parameter {#section-9-46}

The dimensionless acceleration diagnostic is

$$q=-\frac{\ddot a}{a\mathrm{ExpRate}^2}. \tag{9.77}$$

A complete model must connect it to observables rather than merely assign a sign.

## 9.47 Conformal description {#section-9-47}

Conformal time is introduced by

$$d\eta=\frac{dt}{a(t)},\qquad \mathcal H=\frac{a'}{a}=a\mathrm{ExpRate}. \tag{9.78}$$

## 9.48 Effective Friedmann system {#section-9-48}

A general correction can be isolated without claiming its native form:

$$\mathrm{ExpRate}^2+\frac{k}{a^2}=\frac{8\pi G_N}{3}\rho+\frac{\Lambda}{3}+\Delta_{\mathrm F}[a,\rho,p;\Theta]. \tag{9.79}$$

Equation (9.79) is an effective parameterization. The constructions Effective Friedmann Equations and Effective Friedmann System require an explicit derivation of the functional and parameters before the final term becomes native content.

## 9.49 Interacting sectors {#section-9-49}

If components exchange energy while the total remains conserved, one may write

$$\dot\rho_A+3\mathrm{ExpRate}(\rho_A+p_A)=Q_A,
 \qquad\sum_AQ_A=0 .$$

The same relation is displayed in equation (9.11).

It separates total conservation from component-level exchange and exposes where a native coupling law must enter.

## 9.50 Homogeneous scalar reduction {#section-9-50}

The indices $I,J,L$ range over the phase and seven chromatic directions in field space. The full kinetic matrix $\mathrm{FieldKin}$ contains the chromatic block $G_\chi$ with entries $\mathrm{ChromMetric}^{ab}$. The first-kind coefficients $\Gamma^K_{I,JL}$ use derivatives of the full matrix, denoted by K below.

For homogeneous fields in cosmic proper time, let $\phi^I=(\tau,\chi_1,\ldots,\chi_7)$, with the full $\mathrm{FieldKin}$ and $P=W_\tau+U$ of (2.32). Direct substitution into the independently varied scalar equations gives

$$\begin{aligned}
0={}&\frac1{a^3}\frac{d}{dt}\big(a^3K_{IJ}\dot\phi^J\big)
-\frac12(\partial_IK_{JL})\dot\phi^J\dot\phi^L+\partial_IP\\
={}&K_{IJ}(\ddot\phi^J+3\mathrm{ExpRate}\dot\phi^J)
+\Gamma^{K}_{I,JL}\dot\phi^J\dot\phi^L+\partial_IP,\\
\Gamma^{K}_{I,JL}&=\tfrac12(\partial_JK_{IL}+\partial_LK_{IJ}-\partial_IK_{JL}).
\end{aligned} \tag{9.80}$$

The superscript on $\Gamma^K$ labels the kinetic field-space matrix, not a spacetime connection. No inverse of $\mathrm{FieldKin}$ is required by this lower-index equation; solving for accelerations requires its nondegeneracy. In particular,

$$\beta(\ddot\tau+3\mathrm{ExpRate}\dot\tau)+W_\tau'
+\frac\gamma{a^3}\frac{d}{dt}(a^3b^a\dot\chi_a)=0. \tag{9.81}$$

The seven chromatic equations are the $I=c$ components of (9.80), including every derivative of $G_{\chi}$ and $b$; replacing them by the old printed reduced Module 6 equations would destroy the action consistency.

The homogeneous tensor (2.28) gives

$$\rho_s=\tfrac12K_{IJ}\dot\phi^I\dot\phi^J+P,\qquad
p_s=\tfrac12K_{IJ}\dot\phi^I\dot\phi^J-P,\qquad
\rho_s+p_s=K_{IJ}\dot\phi^I\dot\phi^J. \tag{9.82}$$

Differentiating $\rho_s$, using symmetry of $\mathrm{FieldKin}$, and contracting (9.80) with $\dot\phi^I$ proves

$$\dot\rho_s+3\mathrm{ExpRate}(\rho_s+p_s)=-\mathrm{EL}_I\dot\phi^I=0
\quad\text{on the isolated scalar equations}. \tag{9.83}$$

This completes the known scalar background source and conservation reduction, including interaction density once. Other matter or ER sectors may exchange energy with it; then their full residuals and stresses replace the isolated equality. The metric Einstein equations remain (9.6)--(9.7) with the complete specified source. This does not determine an unspecified $S_{ER}$, a microscopic cosmological initial condition, or a new $\Delta_F$.

The homogeneous calculation takes the background data as given. A microscopic realization would additionally require the assignment

$$\mathcal R_{\mathrm{cosmo}}:\mathfrak X_{\mathrm{native}}
\longrightarrow(a,\mathrm{ExpRate},\rho,p,k,\Lambda,\Delta_{\mathrm F},Q_A). \tag{9.84}$$

Its missing instance data do not negate the explicit scalar reduction just derived. Exact represented-readable equality in the "Typed closure contract" section of "Gravity-Matter Closure" preserves these calculations on the matched domain; it is not a universal microscopic lift of every cosmology.



<!-- ATLAS-BEGIN AERA-V09-0018 -->
<figure class="atlas-figure" id="figure-9-24" data-atlas-id="AERA-V09-0018">
<img src="../assets/derived/fa8d6ddc28778ac5df46a1118aad7bc00f3f59a2496e2ed724a4c12ac825f449.svg" style="width:100%" alt="The complete scalar source keeps its kinetic coupling" />
<figcaption><strong>Figure 9.24. The complete scalar source keeps its kinetic coupling.</strong> In the eight-field scalar action, K denotes FieldKin and P = W<sub>τ</sub> + U is its potential. The labels β, γ, G<sub>χ</sub>, τ and χ denote PhaseKin, PhaseMix, ChromMetric, PhaseSlot and ChromField, respectively. Its homogeneous equations retain the lower-index kinetic connection and all field derivatives; contraction with the field velocities yields the isolated source-conservation identity. At the chosen field point the phase coefficient is $\beta=1$, the chromatic block is $G_\chi=I_7$, the coupling is $\gamma=1$ and the field is $\chi=(0.6,0,\ldots,0)$. Set P=1 and retain only the phase and first chromatic velocity in the display. The active kinetic block is $\begin{bmatrix}1 & 0.6 \\ 0.6 & 1\end{bmatrix}$, with six spectator eigenvalues equal to one. The plotted energy surface is ρs=T+P with T=½vᵀKv. Pressure is T−P, so the scalar-dominated Einstein acceleration region with no separate geometric Λ is P&gt;2T. The two markers show different velocities at the same field point. They are not a trajectory. The known stress map is preserved; a separate phase-alignment functional and admitted dynamics must establish whether a cosmological solution enters the accelerating region. <span class="figure-conditions">Conditions: Full source FieldKin at the explicitly declared field point; six spectator field velocities are zero; P=1 is a pointwise comparison value, not a globally specified potential or trajectory; Acceleration inequality assumes scalar domination, Λ=0 and the ordinary Einstein background.</span> <span class="figure-status">Calculated active slice of the complete homogeneous scalar stress.</span> <a class="figure-section" href="#section-9-50">§9.50</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0018 -->

## 9.51 Interpretation and scope {#section-9-51}

A Friedmann realization requires explicit background dynamics, matter content and initial data. The phase, multiversal and White-State constructions do not alone fix an expansion history. Their contribution must be derived on the chosen homogeneous background and checked against the constraint and conservation equations.

## 9.52 Kinematic expansion variable {#section-9-52}

For a homogeneous background, expansion and contraction are distinguished by

$$\mathrm{ExpRate}=\frac{\dot a}{a}. \tag{9.85}$$

Contraction has negative Hubble rate, expansion has positive Hubble rate, and a candidate bounce lies at their boundary.

## 9.53 Local bounce criterion {#section-9-53}

A nondegenerate smooth local minimum of the scale factor at time $t_b$ is characterized by

$$a_b>0,\qquad \mathrm{ExpRate}(t_b)=0,\qquad \dot {\mathrm{ExpRate}}(t_b)>0. \tag{9.86}$$

At a stationary point of a positive scale factor, the rate derivative equals the second derivative of the scale factor divided by the scale factor. Its positive sign therefore gives the strict nondegenerate minimum. This local test selects no global dynamics.

## 9.54 Constraint at the turning point {#section-9-54}

In Einstein-FLRW cosmology the Friedmann constraint at a bounce reads

$$\frac{k}{a_b^2}=\frac{8\pi G_N}{3}\rho_b+\frac{\Lambda}{3}. \tag{9.87}$$

For nonnegative cosmological constant, flat or open backgrounds cannot satisfy this turning-point constraint with strictly positive ordinary total density alone. A negative cosmological constant changes this constraint. A nondegenerate minimum additionally requires positive acceleration.



<!-- ATLAS-BEGIN AERA-V09-0025 -->
<figure class="atlas-figure" id="figure-9-25" data-atlas-id="AERA-V09-0025">
<img src="../assets/derived/ff129937b4c6e0a313014deaaf70a415a76a365dc0ddfec1b420d57e6047f676.svg" style="width:100%" alt="A nondegenerate Einstein bounce must satisfy two source conditions" />
<figcaption><strong>Figure 9.25. A nondegenerate Einstein bounce must satisfy two source conditions.</strong> At a smooth Einstein-FLRW turning point the Friedmann constraint holds. A nondegenerate minimum as in (9.86) also requires positive acceleration. Set $a_b=1$ and $8\pi G_N=1$ for this display. The constraint then gives ρᵦ=3k−Λ. Nonnegative density restricts Λ≤3k. In the k=1 section, positive acceleration requires pᵦ&lt;Λ−1, which is the shaded region in the right panel. The purple point is the exact closed de Sitter solution a(t)=cosh(t), k=1, Λ=3 and no additional matter: ExpRate=tanh(t), and Ḣ(0)=1. A negative Λ can alter the first constraint but does not by itself satisfy the pressure condition. The remaining points show necessary instantaneous conditions, not supplied stable cosmological trajectories. <span class="figure-conditions">Conditions: $c=1$, $8\pi G_N=1$ and $a_b=1$ in comparison units; Positive acceleration is strict; the boundary line itself is not a nondegenerate bounce; Only the marked vacuum point is assigned its full exact scale-factor solution.</span> <span class="figure-status">Calculated Einstein turning-point source regions and exact closed de Sitter instance.</span> <a class="figure-section" href="#section-9-54">§9.54</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0025 -->

## 9.55 Acceleration condition {#section-9-55}

At a nondegenerate minimum satisfying (9.86), the Einstein acceleration equation gives

$$\left.\frac{\ddot a}{a}\right|_{t_b}
=-\frac{4\pi G_N}{3}(\rho_b+3p_b)+\frac{\Lambda}{3}>0. \tag{9.88}$$

It turns the kinematic bounce test into a constraint on the total effective source.

## 9.56 Flat-background energy condition {#section-9-56}

For a flat Einstein background without a cosmological constant, a smooth nondegenerate bounce as in (9.86) implies

$$\rho_b=0,\qquad \rho_b+p_b<0. \tag{9.89}$$

The strict inequality in (9.89) uses nondegeneracy. For example, in dimensionless comparison units the smooth scale factor $a(t)=1+t^4$ has a strict minimum at zero. Its expansion rate $4t^3/(1+t^4)$ changes sign with zero derivative there. In the flat Einstein equations with vanishing cosmological constant this allows $\rho_b+p_b=0$. The behavior near such a higher-order minimum needs a separate test.

The exact background identity $\dot {\mathrm{ExpRate}}=-4\pi G_N(\rho+p)+k/a^2$ shows that a flat nondegenerate bounce requires $\rho+p<0$, even with $\Lambda$. For the complete supplied scalar action, including its derivative interaction, (9.82) gives $\rho_s+p_s=\dot\phi^{\mathsf T}K\dot\phi$. The regular kinetic branch requires strict positivity. Thus even a scalar system obeying only $K\succeq0$ cannot produce this violation by its phase--chromatic interaction alone. Positivity of the separate $\beta,G_{\chi}$ blocks is insufficient; the Schur condition controls the coupled form. A negative direction outside that domain is a kinetic instability concern, not automatically a viable bounce. Any claimed additional ER mechanism, curvature or modified equation needs its own supplied action, domain and stability proof. Equation (9.91) remains an illustrative comparison, not activated native mathematics.



<!-- ATLAS-BEGIN AERA-V09-0026 -->
<figure class="atlas-figure" id="figure-9-26" data-atlas-id="AERA-V09-0026">
<img src="../assets/derived/f10eac5986a1f87a4de96f0395c26a7fd58d1c1e48f47a74185418c35063a680.svg" style="width:100%" alt="Healthy scalar kinetics cannot drive a flat Einstein bounce" />
<figcaption><strong>Figure 9.26. Healthy scalar kinetics cannot drive a flat Einstein bounce.</strong> Here K denotes FieldKin, G<sub>χ</sub> denotes ChromMetric, β denotes PhaseKin and γ denotes PhaseMix. The fields τ and χ denote PhaseSlot and ChromField. In the right panel Ḣ is the time derivative of ExpRate. The full kinetic matrix $K$ includes the phase direction and seven chromatic directions. Take the chromatic block $G_\chi=I_7$ and the phase coefficient $\beta=1$. With $\chi$ aligned along the first chromatic direction, put $q=|\gamma|\,\|\chi\|\ge0$. For this identity chromatic block the horizontal coordinate is q = |PhaseMix| ‖ChromField‖. The two active eigenvalues are $1\pm q$ and the six spectator eigenvalues are one. Strict positivity requires $q<1$. The boundary $q=1$ is degenerate and $q>1$ introduces a negative direction despite positivity of both diagonal blocks. The left surface shows $q=1.3$. For an isolated scalar source in a flat Einstein background the velocity $v=\dot\phi$ gives $\rho_s+p_s=v^\top K v$ and $\dot {\mathrm{ExpRate}}=-4\pi G_N(\rho+p)$, where $G_N$ is the gravitational constant. In units $8\pi G_N=1$, a unit vector in the lowest mode gives $\dot {\mathrm{ExpRate}}=-(1-q)/2$. A healthy kinetic domain therefore cannot produce the positive time derivative of ExpRate required at a flat nondegenerate minimum, even with a geometric Λ term. If it persists throughout an interval with only these scalars, ExpRate is nonincreasing there, excluding even a higher-order transition from contraction to expansion. The negative region is an instability diagnostic, not a demonstrated viable source. Curvature, additional sectors or modified dynamics require their own specified equations. <span class="figure-conditions">Conditions: $\beta=1$, $G_\chi=I_7$, $q=|\gamma|\,\|\chi\|$, with all eight eigenvalues retained; $\dot {\mathrm{ExpRate}}$ projection uses $8\pi G_N=1$, $k=0$ and no additional source with negative density plus pressure; q&gt;1 is explicitly outside the positive kinetic domain.</span> <span class="figure-status">Calculated coupled-kinetic obstruction on the ordinary flat Einstein branch.</span> <a class="figure-section" href="#section-9-56">§9.56</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0026 -->

## 9.57 Raychaudhuri test {#section-9-57}

For the congruence with tangent $u^\mu$, $\theta$ measures expansion and $\sigma_{\mu\nu}$ measures shear. The contraction with the Ricci tensor $R_{\mu\nu}$ probes curvature along the tangent.

For a geodesic, hypersurface-orthogonal timelike congruence,

$$\dot\theta=-\frac{1}{3}\theta^2-\sigma_{\mu\nu}\sigma^{\mu\nu}
-R_{\mu\nu}u^\mu u^\nu. \tag{9.90}$$

Defocusing requires the curvature or effective-source term to overcome the nonpositive expansion and shear contributions.



<!-- ATLAS-BEGIN AERA-V09-0027 -->
<figure class="atlas-figure" id="figure-9-27" data-atlas-id="AERA-V09-0027">
<img src="../assets/derived/1663e5045032a5be5cd242d422f2fa0516e05d8391d83172832f777d17d26dfe.svg" style="width:100%" alt="Defocusing comes from the curvature term in Raychaudhuri" />
<figcaption><strong>Figure 9.27. Defocusing comes from the curvature term in Raychaudhuri.</strong> The declared closed de Sitter metric has a(t)=cosh(t), k=1 and Λ=3 in c=1 comparison units. Its comoving congruence is geodesic, hypersurface orthogonal and shear free. The expansion $\theta=3\tanh t$ has derivative $d\theta/dt=3\operatorname{sech}^2t$ along the congruence. The shear tensor $\sigma_{\mu\nu}$ vanishes and the Ricci tensor contracted with its tangent gives $R_{\mu\nu}u^\mu u^\nu=-3$. Here $\chi$ labels comoving radii. The right panel independently displays the negative expansion term −θ²/3 and positive curvature term 3, whose sum is the positive derivative. The left curves show fixed radial comoving labels through the metric’s proper distance aχ; the drawing is not a Minkowski causal diagram. This exact example illustrates why defocusing requires the stated curvature/source balance. Hypersurface orthogonality alone would not remove the acceleration-divergence term for an accelerated congruence. <span class="figure-conditions">Conditions: a=cosh(t), k=1, Λ=3 and c=1 in comparison units; Comoving unit timelike congruence is geodesic, hypersurface orthogonal and shear free; Spatially separated lines are coordinate worldlines, not claims about Euclidean spacetime distances.</span> <span class="figure-status">Calculated exact Raychaudhuri balance in closed de Sitter.</span> <a class="figure-section" href="#section-9-57">§9.57</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0027 -->

## 9.58 Illustrative modified constraint {#section-9-58}

A commonly studied nonsingular effective form is

$$\mathrm{ExpRate}^2=\frac{8\pi G_N}{3}\rho\left(1-\frac{\rho}{\rho_c}\right)-\frac{k}{a^2}. \tag{9.91}$$

Equation (9.91) is an illustrative parameterization. Its application to aera requires an action, reduction, critical-density definition and derivation.

## 9.59 Near-bounce expansion {#section-9-59}

When the first nonzero local term is quadratic,

$$a(t)=a_b\left[1+\frac{1}{2}\dot {\mathrm{ExpRate}}_b(t-t_b)^2
+O\!\left((t-t_b)^3\right)\right]. \tag{9.92}$$

Positive dot-ExpRate at the turning point yields local re-expansion.



<!-- ATLAS-BEGIN AERA-V09-0029 -->
<figure class="atlas-figure" id="figure-9-28" data-atlas-id="AERA-V09-0029">
<img src="../assets/derived/840f8179f1974d410e791153b29a31955a41fb75e5eaa535e04ab128079a1f92.svg" style="width:100%" alt="A positive minimum alone does not ensure finite curvature" />
<figcaption><strong>Figure 9.28. A positive minimum alone does not ensure finite curvature.</strong> The smooth declared modified example a/aᵦ=(1+u²)<sup>1/3</sup> has expansion 1+u²/3−u⁴/9+O(u⁶). Its quadratic approximation is local; the left panel displays the growing difference away from u=0. In a flat metric with u as the chosen time unit, its spacetime scalar is R=(4/3)(3+u²)/(1+u²)², approaching four. The second comparison a=1+|u|<sup>3/2</sup>/3 also has a positive minimum and a continuous vanishing first derivative, but lacks a finite second derivative there. Evaluating its curvature for u&gt;0 gives the divergent red curve. It therefore does not satisfy the smooth bounce assumptions. At the smooth minimum A=2/3 and B=0, so both the Ricci square and Kretschmann scalar equal 16/3 in these scaled units. Local finite curvature and a locally expanding branch still do not prove a complete stable cosmological continuation. <span class="figure-conditions">Conditions: Flat comparison metric and explicitly scaled time u; no physical critical-density units are inferred; The nonsmooth positive-minimum comparison is evaluated only away from u=0 and is not called a regular bounce; Taylor accuracy is local; finite curvature is separate from global completeness.</span> <span class="figure-status">Calculated near-minimum approximation and necessary regularity distinction.</span> <a class="figure-section" href="#section-9-59">§9.59</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0029 -->

## 9.60 Re-expansion branch {#section-9-60}

The post-bounce branch satisfies

$$0<t-t_b<\delta:\qquad \mathrm{ExpRate}(t)>0,\qquad a(t)>a_b\quad\text{for some }\delta>0. \tag{9.93}$$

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



<!-- ATLAS-BEGIN AERA-V09-0031 -->
<figure class="atlas-figure" id="figure-9-29" data-atlas-id="AERA-V09-0031">
<img src="../assets/derived/b565ff5774847dc8d9a63b56949867e4e8a9b45ad2aba7407825bab24fce0c9c.svg" style="width:95%" alt="A reconfiguration can preserve degrees and change topology" />
<figcaption><strong>Figure 9.29. A reconfiguration can preserve degrees and change topology.</strong> The source proposes a passage from network N₋ to N₊ but does not specify an inherited invariant I(N₋,N₊). This declared graph pair demonstrates the distinction: the six-cycle and two disconnected triangles both have six labeled vertices, six unit-weight undirected edges and degree two at every vertex. Nevertheless their component counts are b₀=1 and b₀=2. Interpreting each as a one-dimensional cell complex with no filled faces, b₁=|E|−|V|+b₀ gives one and two independent cycles respectively. The Laplacian zero-eigenvalue multiplicity independently verifies the component counts. Node positions and edge lengths are display coordinates. No native reconfiguration, physical adjacency scale or bounce process is inferred from this finite example. A proposed cosmological invariant must identify the property being preserved and show that the actual transition preserves it. <span class="figure-conditions">Conditions: Both graphs are finite simple undirected graphs with unit edge weights and no two-dimensional faces; Displayed coordinates are arbitrary; the comparison is not a native transition law.</span> <span class="figure-status">Calculated finite graph invariant comparison.</span> <a class="figure-section" href="#section-9-64">§9.64</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0031 -->

## 9.65 White-state candidate interface {#section-9-65}

The white-state-facing candidate data can be kept distinct as

$$\mathrm{BounceData}_b=(\tau_b,\chi_b,\rho_{\mathrm{ER},b},\mathcal N_b,\mathcal C_b). \tag{9.98}$$

It is an organizational tuple, not an exact recovered definition of the white state or bounce mechanism.

The current native White-State condition is explicitly $\boldsymbol\chi=0$, $\nabla\tau=0$, $W_{ij}=\delta_{ij}$. This joint structural condition does not supply a time-dependent bounce solution or a positive fluctuation Hessian. The Core coupling-domain issue remains separate from the normalized local collapse map and its verified mote algebra.

## 9.66 Observational signature vector {#section-9-66}

A future model could expose

$$\mathcal O_b=(\Delta P_{\mathcal R},\Delta P_h,f_{\mathrm{NL}},
\mathrm{oscillations},\mathrm{low\text{-}\ell\ features}). \tag{9.99}$$

It organizes candidate observable classes without predicting amplitudes, scales, or detection significance.

## 9.67 Tests for a nondegenerate bounce {#section-9-67}

BounceLaw would have to supply dynamics that imply the stated properties of a bounce.

The following implication is the test of a proposed law on the nondegenerate branch (9.86).

$$\mathrm{BounceLaw}
\Longrightarrow
\{a_b>0,\mathrm{ExpRate}_b=0,\dot {\mathrm{ExpRate}}_b>0,
\mathrm{Finite\,Curvature},\mathrm{Stable\,Re\,Expansion}\}. \tag{9.100}$$

A law passes only when the implication holds for the stated data. Finite curvature calls for regularity of the spacetime solution, and stable re-expansion for control under admissible perturbations. The local minimum test addresses neither by itself.

## 9.68 Interpretation and scope {#section-9-68}

A positive scale factor, vanishing Hubble parameter and positive time derivative of the Hubble parameter characterize a nondegenerate local bounce under the stated smoothness assumptions. For a degenerate minimum, replace the strict derivative test with a proof of the change from contraction to expansion. These kinematic conditions do not determine its microscopic cause or ensure a globally nonsingular cosmology. A native mechanism must also control curvature, stability, transfer across the bounce and subsequent evolution.

## 9.69 Cycle-state record {#section-9-69}

A cosmic cycle can be represented without assuming recurrence by the typed state

$$\mathrm{CycleRecord}_n=(a_n,\mathrm{ExpRate}_n,\Phi_n,\mathcal N_n,\mathcal I_n,S_n). \tag{9.101}$$

It distinguishes background geometry, native fields, network organization, inherited data, and entropy at cycle index n.

## 9.70 Intra-cycle evolution {#section-9-70}

The existence of a cycle requires an evolution map

$$\mathcal U_n(t_2,t_1):\mathcal C_n(t_1)\longrightarrow\mathcal C_n(t_2). \tag{9.102}$$

The selected constructions name large-cycle geometry, phase alignment, white-state structure, and cosmic adjacency, but they do not recover one universal generator for this map.



<!-- ATLAS-BEGIN AERA-V09-0035 -->
<figure class="atlas-figure" id="figure-9-30" data-atlas-id="AERA-V09-0035">
<img src="../assets/derived/72d8d7b99dceddc25bccca02f8840e49c531ffd3af15114314451b9bd21db1c1.svg" style="width:95%" alt="Evolution within a cycle differs from crossing to the next" />
<figcaption><strong>Figure 9.30. Evolution within a cycle differs from crossing to the next.</strong> The source separates within-cycle Uₙ(t₂,t₁) from the cross-cycle transition Bₙ. A declared finite-dimensional comparison makes the distinction explicit: on X=[−1,1], U<sub>t</sub>(x)=e⁻ᵗx for t≥0 is the flow of ẋ=−x and satisfies U<sub>s</sub>∘U<sub>t</sub>=U<sub>(s+t)</sub>. It is injective and invertible on its image. At t=1, the two initial values ±0.8 become ±0.8/e. The declared transition B:X→Y=[0,1], B(x)=x², sends these to the same state 0.64/e². No inverse of the within-cycle flow recovers the lost sign after B. The example does not show that an actual native transition loses information; it shows that invertibility and composition of one map do not establish those properties for another. Cosmological carriers, initial data, matching and physical time must be supplied separately. <span class="figure-conditions">Conditions: X=[−1,1], Y=[0,1], nonnegative dimensionless within-cycle times and the displayed maps are chosen comparison data; Injectivity is claimed for U<sub>t</sub> on its domain; its inverse is defined only on its image.</span> <span class="figure-status">Calculated scalar flow and separate many-to-one map.</span> <a class="figure-section" href="#section-9-70">§9.70</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0035 -->

## 9.71 Inter-cycle transition {#section-9-71}

An inherited cyclic theory additionally needs

$$\mathcal B_n:\mathcal C_n^{\mathrm{end}}\longrightarrow\mathcal C_{n+1}^{\mathrm{begin}}. \tag{9.103}$$

A bounce or nucleation title does not establish the domain, codomain, continuity, or invertibility of the cross-cycle map.

## 9.72 Inherited invariant sector {#section-9-72}

Candidate inheritance may be organized by

$$\mathcal J(\mathcal C_{n+1})=\mathcal J(\mathcal C_n)+\epsilon_n. \tag{9.104}$$

The functional J and inheritance error epsilon remain undefined until exact source evidence supplies an invariant or controlled deformation law.



<!-- ATLAS-BEGIN AERA-V09-0037 -->
<figure class="atlas-figure" id="figure-9-31" data-atlas-id="AERA-V09-0037">
<img src="../assets/derived/0d2c45340d054238df0df45693df6776e06831b252793a61521663c442fe40d7.svg" style="width:100%" alt="Inheritance requires a defined invariant and an error bound" />
<figcaption><strong>Figure 9.31. Inheritance requires a defined invariant and an error bound.</strong> The source’s inheritance relation J(Cₙ₊₁)=J(Cₙ)+εₙ requires both a defined functional and a controlled error. This declared example uses positive vectors x in R³, J(x)=x₁+x₂+x₃, M=0.7I+0.1·<b>1</b> <b>1</b>ᵀ (each entry of <b>1</b> is one) and xₙ₊₁=Mxₙ+εₙe₁. Every column of M sums to one, so the invariant relation follows exactly. Starting at (0.55,0.30,0.15), the displayed error sequence is (0.04,−0.02,0.03,−0.01,0.02,−0.03,0.01,0). All states remain positive. Telescoping makes Jₙ−J₀ equal to the sum of earlier signed errors, and the triangle inequality gives the displayed absolute-error envelope. The planes are level sets J=1 and J=1.04; the path records the eight chosen transitions. This is a state-space construction, not physical spatial geometry or a supplied native invariant. Zero error would preserve J exactly but would still not imply a full-state recurrence. <span class="figure-conditions">Conditions: The positive-vector carrier, functional, matrix and finite error sequence are explicit comparison choices; The scalar J alone does not distinguish all states or prove recurrence.</span> <span class="figure-status">Calculated declared invariant and telescoping error bound.</span> <a class="figure-section" href="#section-9-72">§9.72</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0037 -->

## 9.73 Memory channel {#section-9-73}

A non-deterministic inheritance law could instead be encoded by

$$K_n(\mathcal I_{n+1}\mid\mathcal I_n),
\qquad
\int K_n(\mathcal I'\mid\mathcal I)\,d\mathcal I'=1. \tag{9.105}$$

It is a probability-kernel schema, not a recovered native law of cosmic memory crystallization.

## 9.74 Entropy recurrence test {#section-9-74}

A genuinely periodic thermodynamic cycle would require

$$S_{n+1}=S_n, \tag{9.106}$$

For a closed dissipative accounting at fixed coarse graining, the contrasting nondecrease condition is

$$S_{n+1}\ge S_n. \tag{9.107}$$

A model must state whether entropy is reset, exported, coarse-grained differently, or accumulated.



<!-- ATLAS-BEGIN AERA-V09-0038 -->
<figure class="atlas-figure" id="figure-9-32" data-atlas-id="AERA-V09-0038">
<img src="../assets/derived/9a625011fcbbe6339663f67a45dd4d21324338a5851d514ed7d11959023492cf.svg" style="width:100%" alt="Returning a subsystem does not reset the whole entropy budget" />
<figcaption><strong>Figure 9.32. Returning a subsystem does not reset the whole entropy budget.</strong> A periodic complete thermodynamic state must return to the same entropy, whereas a closed dissipative coarse-grained record can satisfy Sₙ₊₁≥Sₙ. The left panel compares a constant total S=4 with the declared dissipative sequence S=4+0.5n. The right panel resolves that increasing total as an open subsystem with repeating entropy S<sub>sys</sub>=3 and an environment S<sub>env</sub>=1+0.5n. Thus returning the subsystem does not return the whole accounting state. The split assumes additive compatible entropy units and explicitly records the exported increment; it is not a microscopic implementation of an entropy reset. Equality of entropy is only a necessary consequence of full-state periodicity, not a sufficient test. The source’s separate matter, horizon and native terms need their own definitions and measure. Neither the expansion rate nor a named phase-cohesion mechanism alone proves the sign of the coarse-grained entropy derivative. <span class="figure-conditions">Conditions: Entropies are dimensionless values in one chosen unit and the subsystem/environment split is assumed additive; The prescribed sequences are an accounting example, not a physical cycle or native state-counting law.</span> <span class="figure-status">Calculated illustrative additive entropy balance.</span> <a class="figure-section" href="#section-9-74">§9.74</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0038 -->

## 9.75 Arrow of time {#section-9-75}

For a coarse-grained entropy functional, an expanding-branch arrow can be diagnosed by

$$\frac{dS_{\mathrm{cg}}}{dt}>0. \tag{9.108}$$

The proposed relation between phase cohesion and the cosmic arrow requires a cohesion functional and dynamics that imply the stated sign.

## 9.76 Approach to a White State {#section-9-76}

For the proposed nonsingular approach to the White State at the bounce, one would need a neighborhood U and evolution maps at times approaching the bounce time such that

$$x_0\in U\quad\Longrightarrow\quad
\lim_{t\to t_b}\operatorname{dist}(\varphi_t(x_0),\mathcal W)=0. \tag{9.109}$$

This limit tests an evolution on a specified metric state space, for the whole indicated basin. A state fixed by the evolution need not attract any neighborhood, as the saddle in Figure 9.33 shows.

The current package defines the joint White-State data $\chi=0$, $\nabla\tau=0$, $W=I$; these identify a candidate state, not an attractor theorem. Neither the finite-dimensional Core candidate of the "Core-mote coupling" section of "Universal Coupling Identity" nor the contraction theorem for gravitational self-coupling in the "Fixed-point contraction" section of "Coupling Limits and Stability" establishes this cosmological flow or its basin. For a finite bounce time even asymptotic attraction at infinite time does not suffice.



<!-- ATLAS-BEGIN AERA-V09-0039 -->
<figure class="atlas-figure" id="figure-9-33" data-atlas-id="AERA-V09-0039">
<img src="../assets/derived/6d0586a8fcc0bac8e4d5819f184149bb085594a3f8e428e52fbc4b9a97c16a36.svg" style="width:100%" alt="A fixed candidate state does not establish attraction" />
<figcaption><strong>Figure 9.33. A fixed candidate state does not establish attraction.</strong> A defined White-State candidate is distinct from a theorem about a cosmological flow and basin. The illustration declares Euclidean R² with three different vector fields fixing the origin. The stable focus ẋ=−x−2y, ẏ=2x−y has distance r(t)=e⁻ᵗ from (1,0), and V=(x²+y²)/2 obeys V̇=−2V; its whole-plane basin is an explicit comparison. The saddle ẋ=x/4, ẏ=−y has r(t)=eᵗ⁄⁴ on its unstable x axis. The finite-arrival radial field is q̇=−q/√‖q‖ for q≠0, with q̇=0 at the origin. Its forward absorbing solution is r(t)=(max(√r₀−t/2,0))², reaching zero at 2√r₀; the displayed r₀ is one. That field is not locally Lipschitz at the origin, and its finite-time behavior is not inferred from the smooth focus. These fully specified examples distinguish fixedness, attraction and the time limit. They do not supply the paper’s native White-State flow, metric, basin or cosmological stability theorem. <span class="figure-conditions">Conditions: The comparison carrier is Euclidean R² with dimensionless time and radius; initial radius is one for the curves; Finite arrival uses the explicitly chosen non-Lipschitz radial field and its forward absorbing solution; The Lyapunov surface is not a physical energy or native White-State potential.</span> <span class="figure-status">Calculated specified focus, saddle and finite-time radial flows.</span> <a class="figure-section" href="#section-9-76">§9.76</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0039 -->

## 9.77 Nucleation interface {#section-9-77}

A cycle-to-new-domain transition may be typed as

$$\mathcal N_{\mathcal W}:\mathcal W\times\Xi
\longrightarrow\mathfrak U_{n+1}. \tag{9.110}$$

The full White-State-to-new-universe assignment in (9.110) is not determined merely by its signature. A narrower structural nucleation construction is already supplied in §8.2:

$$\mathcal N=\mathrm{NucShell}\circ\mathrm{Persistence\,Lock}
\circ\mathrm{Chirality\,Closure}\circ\mathrm{Resolution}
\circ\mathrm{Bandwidth}. \tag{9.110a}$$

Its domain is the class of candidate inputs for which each partial factor is admitted at the output of the preceding factor. The source requires support, anchoring, nontrivial realization, chirality closure, binding, persistence, recoverability and recursive shell closure. The candidate must be admissible in the instantiated Time-Space domain. The resulting value is a persistent, localized, recursively closed Time-Shell domain. Identifying it with an entire successor cosmological universe would require a further construction. This partial, conditional composition uses the corridor interpretation developed in Nature.

To obtain the universe-level assignment in (9.110), the proposed White-State and seed data must enter this admitted candidate class, and its local output must supply the universe-level target. The partial composition alone determines neither that seed encoding nor a physical nucleation rate or universal cyclic return.



<!-- ATLAS-BEGIN AERA-V09-0040 -->
<figure class="atlas-figure" id="figure-9-34" data-atlas-id="AERA-V09-0040">
<img src="../assets/derived/5335174d76cd4c570bd673c57c190b2897a63a507f44fb5bc243bccf50c54a0b.svg" style="width:100%" alt="A nucleation interface needs an admitted seed and target" />
<figcaption><strong>Figure 9.34. A nucleation interface needs an admitted seed and target.</strong> The source types a cycle-to-new-domain interface N<sub>W</sub>:W×Ξ→Uₙ₊₁ and separately requires seed data, target class and admissibility conditions. The right panel preserves those roles. The left is a declared finite partial-map example with abstract inputs {w₀,w₁}, seeds {ξ₀,ξ₁,ξ₂} and targets {u₀,u₁}. Its values are u₀,u₁,undefined on the first input row and u₁,undefined,u₀ on the second. Thus four of six input-seed pairs are admitted and no tie-breaking or completion is assigned to the other two. These labels do not enumerate actual White-State configurations, cosmic seeds or physical universes. The example only demonstrates what an explicit admissible domain and output rule would add to a type signature. A dynamical nucleation rate, energy calibration, matching and repeated-cycle law are not supplied by the table. <span class="figure-conditions">Conditions: Finite input labels, seed labels, domain and target values are declared demonstration data; The source does not identify this table with its native nucleation construction.</span> <span class="figure-status">Source type schema and explicit finite partial-map comparison.</span> <a class="figure-section" href="#section-9-77">§9.77</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0040 -->

## 9.78 Cosmic adjacency graph {#section-9-78}

Large-scale relational structure can be recorded as

$$\mathcal G_{\mathrm{cos}}=(V_{\mathrm{cos}},E_{\mathrm{ER}},w,\ell). \tag{9.111}$$

Vertices, ER-type edges, weights, and length scales remain distinct from the physical claim that such a graph governs cosmology.



<!-- ATLAS-BEGIN AERA-V09-0041 -->
<figure class="atlas-figure" id="figure-9-35" data-atlas-id="AERA-V09-0041">
<img src="../assets/derived/1b972e65e1267c5a29c76c49a7e313dd374328781996a472fe468c4adf6b6898.svg" style="width:100%" alt="Weighted coarse-graining sums edges between chosen cells" />
<figcaption><strong>Figure 9.35. Weighted coarse-graining sums edges between chosen cells.</strong> The source records a cosmic adjacency graph as vertices, ER-type edges, weights and lengths, and gives an ordinary raw-sum coarse-graining. This declared undirected six-vertex example uses cells A={1,2}, B={3,4} and C={5,6}, the displayed positive edge weights, adjacency matrix A and cell-indicator PᵢA equal to one exactly when i belongs to cell A. Direct contraction gives W=PᵀAP with diagonal (0.8,1.0,1.2) and off-diagonal W<sub>AB</sub>=3, W<sub>BC</sub>=1 and W<sub>AC</sub>=2. Each internal undirected edge contributes twice to its diagonal because the ordered-pair sum includes both orientations. Both matrix and explicit cell sums agree, and the total ordered adjacency weight remains 15. This is raw aggregation, not averaging or a native renormalization law. The drawing assigns no physical meaning to Euclidean edge length, and the graph’s separately recorded length variable is not inferred from its weights. <span class="figure-conditions">Conditions: The displayed graph is undirected with no self edges; all weights are dimensionless demonstration values; The cell-indicator matrix is unnormalized, so internal undirected edges count twice on the coarse diagonal; Drawing coordinates do not define physical edge lengths or native scale behavior.</span> <span class="figure-status">Calculated finite partition and weighted adjacency contraction.</span> <a class="figure-section" href="#section-9-78">§9.78</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0041 -->

## 9.79 Coarse-graining {#section-9-79}

For a partition of microscopic vertices into cells A and B, an effective adjacency may be defined by

$$W_{AB}^{(L)}=\sum_{i\in A}\sum_{j\in B}w_{ij}. \tag{9.112}$$

Equation (9.112) is graph coarse-graining. A native scale dependence and normalization must still be specified.

## 9.80 Network inheritance schema {#section-9-80}

The relationship between adjacent cycles can be isolated as

$$\mathcal G_{\mathrm{cos}}^{(n+1)}
=\mathfrak R_n\!\left(\mathcal G_{\mathrm{cos}}^{(n)},\zeta_n\right). \tag{9.113}$$

The reconfiguration operator and noise or seed variable are placeholders for missing mathematics.



<!-- ATLAS-BEGIN AERA-V09-0042 -->
<figure class="atlas-figure" id="figure-9-36" data-atlas-id="AERA-V09-0042">
<img src="../assets/derived/fcc845db1c0de6f9bddd5d3b491132366589a64118b85977f82c9b95cb346221.svg" style="width:100%" alt="Network inheritance depends on the rule and the seed" />
<figcaption><strong>Figure 9.36. Network inheritance depends on the rule and the seed.</strong> The source isolates graph inheritance as Gₙ₊₁=Rₙ(Gₙ,ζₙ), keeping both the reconfiguration and seed variable explicit. This declared example fixes three labeled vertices and a triangular edge set ordered (12,23,31). Parent weights are w=(0.20,0.30,0.50). Let P cyclically permute weights to (w₃,w₁,w₂), and define R by w′=Pw+ζ(1,−1,0). With seeds ζ=±0.05 of equal probability, the descendants are (0.55,0.15,0.30) and (0.45,0.25,0.30). Both remain nonnegative and preserve the weight sum one, yet they are different weighted graphs on the same fixed labels. The mean descendant is Pw, and seed covariance is 0.05²vvᵀ for v=(1,−1,0). The conserved graph-weight budget is not physical energy or an inherited native information measure. This finite stochastic rule illustrates the data needed to evaluate a schema; it does not instantiate the paper’s cosmic reconfiguration or noise source. <span class="figure-conditions">Conditions: Three labeled vertices, fixed triangular edges, cyclic permutation and equal two-point seed distribution are declared; The displayed nonnegative weight budget has no physical-energy or entropy identification.</span> <span class="figure-status">Calculated fixed-topology stochastic edge-weight update.</span> <a class="figure-section" href="#section-9-80">§9.80</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0042 -->

## 9.81 Phase alignment and acceleration {#section-9-81}

To infer acceleration from a specified phase-alignment condition one must verify, on the same solution, the proposed implication

$$\mathcal A[\Phi,\mathcal N]
\Longrightarrow
\rho_{\mathrm{eff}}+3p_{\mathrm{eff}}<0. \tag{9.114}$$

The current phase--chromatic action supplies a stress tensor and homogeneous density and pressure (§2.10, equations (2.27)–(2.30), corresponding to the "Derivative interaction" section of "Gravity, Matter, and Field Coupling" and the chapter "Friedmann and Background Dynamics"). Evaluate the alignment functional and the total density and pressure, including the other adopted sectors, on the same admitted solution. Alignment alone places no bound on the pressure of an independently added sector. No acceleration conclusion here uses (9.114) as an established law.

## 9.82 Stellar and galactic formation {#section-9-82}

A proposed cosmic transition does not alone determine the formation of stars and galaxies. Their formation requires local dynamics and initial data, followed by a comparison with the appropriate observables.

## 9.83 Censorship boundary {#section-9-83}

The weak cosmic-censorship conjecture is commonly summarized schematically as

$$\mathrm{Generic\,Admissible\,Data}
\Longrightarrow
\mathrm{Singular\,Region}\subseteq\mathrm{Black\,Hole\,Region}. \tag{9.115}$$

Equation (9.115) is a conjectural boundary statement. Cosmic censorship and cyclic inheritance are distinct hypotheses.



<!-- ATLAS-BEGIN AERA-V09-0044 -->
<figure class="atlas-figure" id="figure-9-37" data-atlas-id="AERA-V09-0044">
<img src="../assets/derived/a4b2571a6ab81d752b47e1d69b4d908dbcc106e24732fe08980596415ee965bc.svg" style="width:100%" alt="Causal hiding and cosmic lineage are separate hypotheses" />
<figcaption><strong>Figure 9.37. Causal hiding and cosmic lineage are separate hypotheses.</strong> Equation (9.115) states the weak-censorship boundary schematically: for appropriate generic admissible data, a singular region is contained in a black-hole region. The nested shapes represent only that logical containment. Their Euclidean shape and position carry no spacetime metric, causal curves or singular geometry. The statement is retained as conjectural, with its genericity and admissibility requirements. Separately, cosmic lineage requires a transition Bₙ from an end-of-cycle carrier to a beginning-of-cycle carrier. The causal inclusion does not specify such carriers, a transition rule, inherited information or recurrence. Conversely a named cycle map is not a proof of causal hiding. The two source constructions therefore remain distinct even when a broader model eventually attempts to realize both. <span class="figure-conditions">Conditions: The left shapes are a logical set diagram only; no black-hole solution or spacetime geometry is introduced; The censorship statement remains conjectural with its appropriate generic-data qualifications.</span> <span class="figure-status">Source conjectural set inclusion and separate cycle map schema.</span> <a class="figure-section" href="#section-9-83">§9.83</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0044 -->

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

$$\dot{\mathbf v}+\mathrm{ExpRate}\mathbf v=-\frac{1}{a}\nabla\Phi. \tag{9.119}$$

Pressure, anisotropic stress, or native forces require additional terms.

## 9.89 Poisson equation {#section-9-89}

The Newtonian potential is related to the density perturbation by

$$\nabla^2\Phi=4\pi G_N a^2\bar\rho\,\delta. \tag{9.120}$$

Equation (9.120) holds for general relativity in the appropriate limit.

## 9.90 Linear growth equation {#section-9-90}

Combining the preceding relations gives

$$\ddot\delta+2\mathrm{ExpRate}\dot\delta-4\pi G_N\bar\rho\,\delta=0. \tag{9.121}$$

A native modification must identify whether it changes friction, gravitational response, or source clustering.

## 9.91 Growth factor {#section-9-91}

For a single growing mode, normalize its growth factor to one at the reference epoch. The density coefficient at that epoch already includes any earlier transfer. The growing solution is parameterized by

$$\delta_{\mathbf k}(a)=D(a)\,\delta_{\mathbf k}(a_{\mathrm i}). \tag{9.122}$$

Equation (9.122) holds when growth is scale-independent. Modified sectors may require D of both a and k.

## 9.92 Power spectrum {#section-9-92}

As in §9.28, assume statistical homogeneity and isotropy. The power spectrum is defined by

$$\langle\delta(\mathbf k)\delta(\mathbf k')\rangle
=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P_\delta(k). \tag{9.123}$$

A theory becomes predictive only after specifying the initial spectrum and its transfer through cosmic history.

## 9.93 Transfer function {#section-9-93}

As in (9.30), assume a real separable response with scale-independent growth $D(a)$. Here $P_{\mathrm{prim}}$ denotes the spectrum of the chosen initial variable. If that variable is curvature, $T(k)$ must include the conversion to density contrast with the adopted spectrum normalization. With these conventions

$$P_\delta(k,a)=D(a)^2T(k)^2P_{\mathrm{prim}}(k). \tag{9.124}$$

Native phase or ER effects must enter through a derived background, transfer function, or source term.



<!-- ATLAS-BEGIN AERA-V09-0057 -->
<figure class="atlas-figure" id="figure-9-38" data-atlas-id="AERA-V09-0057">
<img src="../assets/derived/55d0799e1edd5d72922fb65f227c784cb5f80d1f06d020873d4fd7300ecb4ba4.svg" style="width:100%" alt="Linear processing acts on amplitudes before it acts on power" />
<figcaption><strong>Figure 9.38. Linear processing acts on amplitudes before it acts on power.</strong> Declare the density-variable input spectrum P<sub>init</sub>(k) = k exp[−(k/3)²], real transfer T(k) = 1/(1 + k²), and scale-independent growth D(a) = a, all in comparison units. The same initial density coefficient is multiplied by D T. Contracting two coefficients therefore multiplies its power by D²|T|². The surface and selected sections show the resulting positive spectrum. The square is essential: multiplying the initial power by D T would give a different normalization and scale response. The filter and initial cutoff are explicit illustrative choices, with no empirical or native derivation claimed. A primordial curvature spectrum is a different variable and must first receive the required density transfer and units. If growth is scale dependent, D(a,k) replaces this declared D(a) and must be supplied by its actual perturbation system. <span class="figure-conditions">Conditions: The initial and final coefficients refer to the same density variable; Declared positive spectrum, real transfer and scale-independent growth; comparison units; No observed data, curvature-to-density conversion or native perturbation solution is substituted.</span> <span class="figure-status">Calculated specified linear density-transfer family.</span> <a class="figure-section" href="#section-9-93">§9.93</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0057 -->

## 9.94 Smoothed variance {#section-9-94}

For a real, statistically homogeneous and isotropic density contrast of zero mean, use the radial smoothing window and convergence assumptions of §9.14. On comoving scale R,

$$\sigma_R^2=\int_0^\infty\frac{dk}{2\pi^2}
\,k^2P_\delta(k)\,|W(kR)|^2. \tag{9.125}$$

## 9.95 Collapse threshold {#section-9-95}

In spherical-collapse modeling, a region collapses when its linearly extrapolated contrast reaches

$$\delta_L(a_{\mathrm{coll}})=\delta_c. \tag{9.126}$$

The value of delta-c is model- and background-dependent and must not be confused with the native Collapse limit construction.



<!-- ATLAS-BEGIN AERA-V09-0046 -->
<figure class="atlas-figure" id="figure-9-39" data-atlas-id="AERA-V09-0046">
<img src="../assets/derived/832f63ccbadc457d2a5412e80fdf04ade2e693ddff65ff74a19a58b0fc6291f9.svg" style="width:100%" alt="A collapse threshold acts on an extrapolated linear contrast" />
<figcaption><strong>Figure 9.39. A collapse threshold acts on an extrapolated linear contrast.</strong> For a declared growing dust mode D(a) = a/a<sub>i</sub> with a<sub>i</sub> = 0.2, the linearly extrapolated contrast is δ<sub>L</sub> = δ<sub>i</sub> a/a<sub>i</sub>. The displayed threshold δ<sub>c</sub> = 1 is a deliberately chosen comparison value, not a calibrated or universal collapse threshold. It gives the algebraic crossing a<sub>cross</sub> = a<sub>i</sub> δ<sub>c</sub>/δ<sub>i</sub>. The left examples vary δ<sub>i</sub>; the right surface varies both positive inputs. A linearly extrapolated contrast can exceed the linear regime as a statistical label; the plotted crossing is not a solved nonlinear density evolution. A spherical-collapse construction must derive or calibrate its actual threshold on the selected background. This δ<sub>c</sub> is distinct from the source’s normalized native collapse map, whose input is a formal infinity class and whose output is a two-dimensional mote state. <span class="figure-conditions">Conditions: Specified growing dust mode; a<sub>i</sub> = 0.2 and positive initial contrasts; δ<sub>c</sub> = 1 is a comparison choice; surface ranges are explicitly displayed; No universal threshold, nonlinear trajectory or identification with native Collapse is asserted.</span> <span class="figure-status">Calculated declared extrapolated linear-threshold example.</span> <a class="figure-section" href="#section-9-95">§9.95</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0046 -->

## 9.96 Halo abundance schema {#section-9-96}

For positive mass and differentiable, strictly positive smoothed standard deviation, the function f of peak height below denotes the multiplicity in (9.31). It is distinct from the growth rate in (9.28). A conventional mass-function form is

$$\frac{dn}{dM}=\frac{\bar\rho}{M}
f(\nu)\left|\frac{d\ln\sigma^{-1}}{dM}\right|,
\qquad \nu=\frac{\delta_c}{\sigma(M)}. \tag{9.127}$$

Equation (9.127) is a statistical framework. The multiplicity function requires calibration or derivation.



<!-- ATLAS-BEGIN AERA-V09-0058 -->
<figure class="atlas-figure" id="figure-9-40" data-atlas-id="AERA-V09-0058">
<img src="../assets/derived/539584ce2f5e54eef98adcf890337e4d917a3d38e67c9438d15640ef2ffaa6d9.svg" style="width:100%" alt="A halo-abundance convention still needs a multiplicity function" />
<figcaption><strong>Figure 9.40. A halo-abundance convention still needs a multiplicity function.</strong> The source convention writes dn/dM = (ρ̄/M) f<sub>mult</sub>(ν) |d ln σ⁻¹/dM|, with ν = δ<sub>c</sub>/σ(M). To illustrate the mass weighting, explicitly choose σ(M) = (M/M₀)<sup>−1/3</sup>, δ<sub>c</sub> = 1 and f<sub>mult</sub>(ν) = √(2/π)ν exp(−ν²/2). These are comparison inputs, not a calibrated aera halo prediction. The logarithmic derivative is 1/(3M), hence the mass fraction per d ln M is M²(dn/dM)/ρ̄ = f<sub>mult</sub>(ν)/3. Its integral is one because the change of variable to ν gives √(2/π) times the integral of exp(−ν²/2) on the positive half-line. This makes the normalization and the difference between number weighting and mass weighting explicit. A physical mass function still needs the selected background, density window, nonlinear collapse model and a justified multiplicity function. The statistical threshold is not the normalized native collapse operator. <span class="figure-conditions">Conditions: Positive mass M, comparison mass scale M₀ and constant mean density; Explicit σ power law, δ<sub>c</sub> = 1 and chosen normalized multiplicity function; No empirical abundance, calibration or native halo law is claimed.</span> <span class="figure-status">Calculated declared mass-function normalization.</span> <a class="figure-section" href="#section-9-96">§9.96</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0058 -->

## 9.97 Galactic rotation {#section-9-97}

For circular motion in an axisymmetric potential,

$$v_c^2(r)=r\,\frac{\partial\Phi(r,0)}{\partial r}. \tag{9.128}$$

A quantitative ER correction to the potential requires a source law and its solution; the target relation does not determine that correction.

## 9.98 Spiral decomposition {#section-9-98}

For a real surface density square integrable in azimuth, combine the conjugate terms of (9.32). The angular mean may depend on time. With the same Fourier normalization, in angular mean square,

$$\Sigma(r,\phi,t)=\Sigma_0(r,t)
+2\operatorname{Re}\sum_{m\ge1}\Sigma_m(r,t)e^{im\phi}. \tag{9.129}$$

A native phase-topology claim must provide mode dynamics, pattern speed, and stability conditions.

## 9.99 Chromatic-sector bridge {#section-9-99}

The named cosmological sector would require a perturbative reduction

$$(\delta\tau,\delta\mathrm{ChromField}_a,\delta\mathcal N)
\longrightarrow
(\delta\rho,\delta p,\pi_{ij},\Phi,\Psi). \tag{9.130}$$

Equation (9.130) specifies the proposed transfer, distinct from the variation of its scalar source. The current adopted phase--chromatic action supplies the density, field-equation and stress variations below; these enter the linearized Einstein and constraint equations on a declared background. A complete growth prediction additionally requires the ER response and other adopted sectors, initial spectra, gauge and initial data, and a solved transfer problem.

For the homogeneous-background density variation below, all coefficients are evaluated on that background and A denotes the lapse perturbation; the last term comes from $N^{-2}=1-2A+O(A^2)$. The complete interacting density follows more economically from $\phi^I$, $\mathrm{FieldKin}$, $P$:

$$\delta\rho_s=\mathrm{FieldKin}_{IJ}\dot{\bar\phi}^I\delta\dot\phi^J
+\left[\tfrac12(\partial_L\mathrm{FieldKin}_{IJ})\dot{\bar\phi}^I\dot{\bar\phi}^J+\partial_LP\right]\delta\phi^L
-A \mathrm{FieldKin}_{IJ}\dot{\bar\phi}^I\dot{\bar\phi}^J. \tag{9.131}$$

This includes phase, chromatic and interaction terms with the selected $W_\tau$, rather than inheriting the superseded reduced equations. For the first variation below, assume $\mathrm{FieldKin}_{IJ}(\phi)$ and $P(\phi)$ are at least $C^2$ on the admitted field domain. On a general smooth background put $\eta^I=\delta\phi^I$, $h_{\mu\nu}=\delta g_{\mu\nu}$, $h=g^{\mu\nu}h_{\mu\nu}$, raising $h$'s indices with the background metric. Varying (2.32) gives the complete first-order scalar residual

$$\begin{aligned}
\delta\mathrm{EL}_I={}&\nabla_\mu\!\left(\mathrm{FieldKin}_{IJ}\nabla^\mu\eta^J+(\partial_L\mathrm{FieldKin}_{IJ})\eta^L\nabla^\mu\phi^J\right)\\
&-\tfrac12(\partial_I\partial_L\mathrm{FieldKin}_{JK})\eta^L\nabla_\mu\phi^J\nabla^\mu\phi^K
-(\partial_I\mathrm{FieldKin}_{JK})\nabla_\mu\eta^J\nabla^\mu\phi^K
-(\partial_I\partial_LP)\eta^L+\mathcal M_I[h],\\
\mathcal M_I[h]={}&-\nabla_\mu(\mathrm{FieldKin}_{IJ}h^{\mu\nu}\partial_\nu\phi^J)
+\tfrac12(\partial_\rho h)\mathrm{FieldKin}_{IJ}\partial^\rho\phi^J
+\tfrac12(\partial_I\mathrm{FieldKin}_{JK})h^{\mu\nu}\partial_\mu\phi^J\partial_\nu\phi^K.
\end{aligned} \tag{9.132}$$

The coefficients and covariant derivatives use the background geometry and fields. The scalar and metric variations and their derivatives are first-order perturbations. The metric terms use $\delta g^{\mu\nu}=-h^{\mu\nu}$ and $\delta\Gamma^\mu_{\mu\rho}=\partial_\rho h/2$. This explains the trace term and prevents silently holding the metric fixed in a gravity perturbation. The corresponding source variation is

$$\begin{aligned}
\delta T^s_{\mu\nu}={}&(\partial_L\mathrm{FieldKin}_{IJ})\eta^L\partial_\mu\phi^I\partial_\nu\phi^J
+\mathrm{FieldKin}_{IJ}(\partial_\mu\eta^I\partial_\nu\phi^J+\partial_\mu\phi^I\partial_\nu\eta^J)\\
&+h_{\mu\nu}\mathcal L_s+g_{\mu\nu}\delta\mathcal L_s,\\
\delta\mathcal L_s={}&\tfrac12\mathrm{FieldKin}_{IJ}h^{\rho\sigma}\partial_\rho\phi^I\partial_\sigma\phi^J
-\mathrm{FieldKin}_{IJ}\partial_\rho\eta^I\partial^\rho\phi^J\\
&-\left[\tfrac12(\partial_L\mathrm{FieldKin}_{IJ})\partial_\rho\phi^I\partial^\rho\phi^J+\partial_LP\right]\eta^L.
\end{aligned} \tag{9.133}$$

These follow by the product and chain rules, without introducing new dynamics. Around an admitted solution, solve $\delta\mathrm{EL}=0$ together with the linearized Einstein and constraint equations, adding all specified extra sectors and $\Lambda h_{\mu\nu}$ when present. Initial spectra, ER response, gauge/initial data and a transfer solution remain required; the known scalar variation is no longer a missing definition.

The galactic source expression $\partial_i\tau_{\mathrm{gal}}=\mathrm{GalGradCoef}(r)\epsilon_{ij}x^j$ also has a specific integrability restriction: the planar curl is proportional to $2\mathrm{GalGradCoef}+r\mathrm{GalGradCoef}'$. A nonzero constant $\mathrm{GalGradCoef}$ is not an exact smooth scalar gradient. The curl-free radial choice $\mathrm{GalGradCoef}=C/r^2$ away from the origin permits a local angular phase but is not imposed without native dynamical support. In this case the circulation around a circle has magnitude twice pi times the absolute value of the coefficient C. A single-valued real potential would have zero circulation, excluding every nonzero C on the full punctured plane. Figure 9.42 displays the local alternative.



<!-- ATLAS-BEGIN AERA-V09-0047 -->
<figure class="atlas-figure" id="figure-9-41" data-atlas-id="AERA-V09-0047">
<img src="../assets/derived/a72747fc81ba47286a4e98397f6e40af2ad0f49af35ee7cc1f391266fa09e752.svg" style="width:100%" alt="The interacting density variation contains four contributions" />
<figcaption><strong>Figure 9.41. The interacting density variation contains four contributions.</strong> The source’s complete homogeneous scalar density is varied with its field-dependent kinetic matrix, potential and lapse retained. This illustration declares K = $\begin{bmatrix}1 + \chi ^2 & 0.25\tau \chi \\ 0.25\tau \chi & 1 + \tau ^2\end{bmatrix}$ and P = 0.5τ² + 0.7χ² + 0.15τ²χ². At the comparison point (τ,χ) = (0.6,0.4), field velocity (0.8,−0.35), velocity perturbation (0.06,0.02) and lapse perturbation A = 0.025, the surface varies the two field displacements. The highlighted displacement is (0.04,−0.03). The bars separate the velocity term, the derivative of K, the potential derivative and the negative lapse term. Their sum agrees with independent finite differentiation of ρ = ½φ̇ᵀKφ̇/N² + P along N = 1 + εA. The selected kinetic matrix is positive definite at the stated points. This is a local action-based comparison, not a solution of a cosmological background. Gauge, other sectors, initial spectra and a coupled transfer solution remain separate inputs. <span class="figure-conditions">Conditions: Two-field smooth K and P are explicitly chosen; their values do not claim native parameter calibration; All coefficients are evaluated at the same declared comparison point; The lapse perturbation and both field derivatives are included; background and transfer equations are not solved here.</span> <span class="figure-status">Calculated exact first variation of a declared interacting action.</span> <a class="figure-section" href="#section-9-99">§9.99</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0047 -->



<!-- ATLAS-BEGIN AERA-V09-0059 -->
<figure class="atlas-figure" id="figure-9-42" data-atlas-id="AERA-V09-0059">
<img src="../assets/derived/fe137c1160f67a91d7561437a6aca6eb1378e01bda0de0c45ffa241636bd3eb8.svg" style="width:100%" alt="A rotating phase-gradient proposal must pass the curl test" />
<figcaption><strong>Figure 9.42. A rotating phase-gradient proposal must pass the curl test.</strong> The source examines the galactic expression ∂ᵢτ = GalGradCoef(r)εᵢⱼxʲ. Choose v = (−y GalGradCoef(r), x GalGradCoef(r)). Its planar curl is 2 GalGradCoef(r) + r GalGradCoef′(r), where the prime denotes radial differentiation. Reversing the orientation reverses the sign of the curl and preserves its zero set. A nonzero constant GalGradCoef therefore cannot be an exact smooth scalar gradient even locally. The choice GalGradCoef = 1/r² has zero curl away from the origin and agrees with the gradient of an angular phase on a simply connected cut chart. It still has circulation 2π around the full annulus, so no globally single-valued real phase exists there without a cut or changed phase interpretation. The diagrams use the annulus 0.5 &lt; r &lt; 1.9. Both panels retain a shared arrow-length scale, showing speeds proportional to r at left and 1/r at right. The dashed ray marks a possible angular branch cut. These comparisons test integrability and topology only. The source does not select GalGradCoef = 1/r² dynamically or derive a galaxy mode from it. <span class="figure-conditions">Conditions: Declared planar orientation and annulus excluding the origin; Scalar phases are smooth on their admitted charts; the angular example uses a branch cut; Shared arrow-length scale preserves the declared relative magnitudes; no physical galactic rotation scale or native dynamics is inferred.</span> <span class="figure-status">Calculated exact curl and local angular-phase comparison.</span> <a class="figure-section" href="#section-9-99">§9.99</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0059 -->



<!-- ATLAS-BEGIN AERA-V09-0060 -->
<figure class="atlas-figure" id="figure-9-43" data-atlas-id="AERA-V09-0060">
<img src="../assets/derived/f9f072da5859bf89428cc0a987fb766f7988bf62b934d8d4bd986a6997c5fc5e.svg" style="width:100%" alt="A scalar source variation must include the perturbed metric" />
<figcaption><strong>Figure 9.43. A scalar source variation must include the perturbed metric.</strong> Inputs and calculations appear in the Figure Companion, entry 9.43. Use the same explicitly declared smooth two-field K and P as the density-variation figure, and a local background metric diag(−1,1,1,1). The included renderer records all field values, first derivatives, field perturbations and metric perturbations used for these matrices. Direct variation of T<sub>μν</sub> = Kᵢⱼ ∂<sub>μ</sub>ϕⁱ ∂<sub>ν</sub>ϕʲ + g<sub>μν</sub>L gives the displayed full tensor. Its metric contribution is h<sub>μν</sub>L + g<sub>μν</sub>δ<sub>g</sub>L, where δ<sub>g</sub>L = ½Kᵢⱼhʳˢ ∂<sub>r</sub>ϕⁱ ∂<sub>s</sub>ϕʲ and δg⁻¹ = −g⁻¹hg⁻¹. Both matrices share a color scale. Independent finite differentiation of the exact stress checks every component; a determinant derivative separately checks the trace term associated with the varying volume element. The point is deliberately off shell: it verifies a local identity, not a solved cosmological state. The source’s complete scalar residual variation must be coupled to the linearized Einstein equations and constraints, with all adopted extra sectors, gauge and initial data. <span class="figure-conditions">Conditions: Explicit smooth two-field comparison action and Lorentzian local background; All derivative, field and metric perturbations are supplied in the reproducible script; This verifies pointwise first-variation identities; it does not replace a coupled solution or select an initial spectrum.</span> <span class="figure-status">Calculated exact off-shell local stress and metric variation.</span> <a class="figure-section" href="#section-9-99">§9.99</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0060 -->

## 9.100 Native collapse-map boundary {#section-9-100}

The amplitudes $\alpha_k$ and $\beta_k$ give the coordinates on the positive and negative chirality states, respectively. The sum of their squared moduli fixes the normalization.

The current source specifies

$$C_k:\{\mathfrak I_k\}\longrightarrow\mathcal H_{\mathrm{mote}},\qquad
C_k(\mathfrak I_k)=\alpha_k|+\rangle+\beta_k|-\rangle,\quad|\alpha_k|^2+|\beta_k|^2=1. \tag{9.134}$$

Here $\mathfrak I_k$ is the formal infinity-class input. The braces on the left specify the singleton containing this input. At index k this is the same input and output convention as for MoteFold in Chapter 1. Its output is a normalized two-dimensional mote state. The displayed evaluation does not specify an extension to other inputs. It does not identify local collapse with the cosmological density threshold $\delta_c$, nor supply a transfer from this state to a galaxy power spectrum. That bridge remains a separate dynamical and observational requirement.



At index k, InfinityInput enters native collapse before normalization of the represented mote state.

<!-- ATLAS-BEGIN AERA-V09-0048 -->
<figure class="atlas-figure" id="figure-9-44" data-atlas-id="AERA-V09-0048">
<img src="../assets/derived/8ef32335337eafa70a2f2013f899aa1de99e520b2eaf011c8017875941fb3729.svg" style="width:100%" alt="Native collapse lands in a normalized two-dimensional state" />
<figcaption><strong>Figure 9.44. Native collapse lands in a normalized two-dimensional state.</strong> The current source defines MoteFold from the formal infinity-class input InfinityInput to a normalized two-dimensional mote state αₖ|+⟩ + βₖ|−⟩, with |αₖ|² + |βₖ|² = 1. The left panel preserves that supplied domain, codomain and normalization. For an explicit geometric display of pure-state rays, choose α = cos(θ/2) and β = exp(iφ)sin(θ/2). Removing the physically irrelevant global phase in this two-state coordinate representation gives the unit vector r = (sinθ cosφ, sinθ sinφ, cosθ). The highlighted ray uses θ = π/3 and φ = 0.8. This sphere visualizes the normalized output state; it is not a spatial universe, the native input class or a proposed cosmological geometry. The existence of this native map is not in question here. Identifying its state with a density field or a galaxy spectrum requires an additional dynamical and measurement correspondence. In particular, MoteFold and the spherical-collapse threshold δ<sub>c</sub> are different constructions. <span class="figure-conditions">Conditions: The native input remains the formal class InfinityInput; no numerical surrogate for it is invented; Orthonormal two-state coordinate basis and global-phase quotient for the displayed output rays; The illustration supplies no cosmological source-to-density or spectrum map.</span> <span class="figure-status">Source-defined collapse and calculated normalized pure-state display.</span> <a class="figure-section" href="#section-9-100">§9.100</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0048 -->

## 9.101 Interpretation and scope {#section-9-101}

The supplied scalar variations provide local dynamical input, while a quantitative structure-formation model additionally requires its background, other sectors and initial data. A White-State definition or normalized collapse map is not by itself a galaxy-formation law.

Nonlinear growth, the power spectrum and galaxy observables must be calculated from a specified realization. No complete nonlinear growth solution or validated galaxy and large-scale-structure prediction follows merely from the local identities above.

## 9.102 Expansion history {#section-9-102}

Redshift and scale factor are related by

$$1+z=\frac{a_0}{a},
\qquad
\mathrm{ExpRate}(z)=\frac{\dot a}{a}. \tag{9.135}$$

Predicting the expansion history in redshift space requires ExpRate as a function of redshift and parameters on the chosen branch. For the flat distance relations below, use the expanding segment and photon assumptions of §9.4 with present scale factor one.

## 9.103 Radial distance {#section-9-103}

For a spatially flat background, the line-of-sight comoving distance is

$$\chi(z)=\int_0^z\frac{dz'}{\mathrm{ExpRate}(z')}. \tag{9.136}$$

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

$$D_V(z)=\left[(1+z)^2d_A(z)^2\frac{z}{\mathrm{ExpRate}(z)}\right]^{1/3}. \tag{9.140}$$

Equation (9.140) holds in natural units. Modern analyses may retain transverse and radial information separately.

## 9.108 CMB angular spectrum {#section-9-108}

Temperature anisotropies are summarized by

$$\langle a_{\ell m}a^*_{\ell' m'}\rangle
=C_\ell\,\delta_{\ell\ell'}\delta_{mm'}. \tag{9.141}$$

Equation (9.141) holds under statistical isotropy.



<!-- ATLAS-BEGIN AERA-V09-0050 -->
<figure class="atlas-figure" id="figure-9-45" data-atlas-id="AERA-V09-0050">
<img src="../assets/derived/7d7f73efbfe6e12fa5a983576f816f18e85d00fbc078ec62f9a23a3423457ecc.svg" style="width:100%" alt="Multipoles 2 and 5 carry ensemble power. One sky realization need not match their means." />
<figcaption><strong>Figure 9.45. An angular spectrum describes an ensemble of sky patterns.</strong> Specify a real statistically isotropic Gaussian scalar field on the unit sphere by C₂ = 1, C₅ = 0.25 and all other angular powers zero, in arbitrary temperature units. For each populated multipole $\ell$, $a_{\ell 0}$ is real Gaussian with variance $C_\ell$. For $m=1,\ldots,\ell$ the real and imaginary parts of $a_{\ell m}$ are independent with variance $C_\ell/2$ each. Set $a_{\ell,-m}=(-1)^m a_{\ell m}^*$ to make the sky real. The left sphere shows the realization with seed 43. The right panel compares its estimator $\bigl(\sum_{m=-\ell}^{\ell}|a_{\ell m}|^2\bigr)/(2\ell+1)$ with the ensemble power $C_\ell$. Their difference is expected for a single draw. Independent spherical integration checks the reality and harmonic norm of the realization. This explicitly chosen two-band ensemble illustrates the angular covariance definition. It contains no observed sky, fitted cosmological parameters or Einstein–Boltzmann transfer calculation and makes no claim about actual acoustic features. <span class="figure-conditions">Conditions: Standard orthonormal spherical harmonics and the stated real-field coefficient constraint; Declared nonnegative C₂ = 1 and C₅ = 0.25, all other powers zero; seed 43; The sphere is an angular display; temperature units are arbitrary and no data are fitted.</span> <span class="figure-status">Calculated synthetic Gaussian harmonic sky.</span> <a class="figure-section" href="#section-9-108">§9.108</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0050 -->

## 9.109 Matter power spectrum {#section-9-109}

Large-scale structure is characterized by

$$\langle\delta(\mathbf k)\delta(\mathbf k')\rangle
=(2\pi)^3\delta_D(\mathbf k+\mathbf k')P(k). \tag{9.142}$$

A native theory must provide an initial spectrum and evolution law before predicting P.

## 9.110 Amplitude on eight-megaparsec scales {#section-9-110}

Use the dimensionless $h_{100}$ defined after (9.34) and the Fourier window $W$ of a normalized spherical top hat. For the matter contrast spectrum $P(k)$ at the epoch in question, the conventional variance is

$$\sigma_8^2=\int_0^\infty\frac{dk}{2\pi^2}
\,k^2P(k)|W(8h_{100}^{-1}\mathrm{Mpc}\,k)|^2. \tag{9.143}$$

## 9.111 Growth rate {#section-9-111}

The growth factor $D(a)$ depends on the scale factor $a$. In a product $f\sigma_8$ at a stated epoch, $\sigma_8$ measures the fluctuation amplitude on the $8h_{100}^{-1}\,\mathrm{Mpc}$ smoothing scale of (9.143) at that epoch.

The logarithmic growth rate is

$$f(a)=\frac{d\ln D(a)}{d\ln a}. \tag{9.144}$$

Redshift-space distortions constrain combinations such as $f\sigma_8$.

## 9.112 Weak-lensing convergence {#section-9-112}

In the Born approximation, convergence has the schematic form

$$\kappa(\boldsymbol\theta)=\int_0^{\chi_s}
d\chi\,W_\kappa(\chi)\,\delta(\chi\boldsymbol\theta,\chi). \tag{9.145}$$

The kernel includes geometry and source-distribution information.



<!-- ATLAS-BEGIN AERA-V09-0052 -->
<figure class="atlas-figure" id="figure-9-46" data-atlas-id="AERA-V09-0052">
<img src="../assets/derived/97c3fb226054086f3504948a92f2d40108d8576436f22146f8157d41e1b5036e.svg" style="width:100%" alt="Weak-lensing convergence is a weighted line-of-sight projection" />
<figcaption><strong>Figure 9.46. Weak-lensing convergence is a weighted line-of-sight projection.</strong> Choose dimensionless comoving distance 0 ≤ χ ≤ 1 and the normalized comparison kernel W = 6χ(1 − χ), with both angular coordinates limited to ±0.08 radians. Two smooth Gaussian density structures have radial centers 0.35 and 0.70, common radial width 0.045, amplitudes 1 and −0.45, transverse centers (0.008,0) and (−0.012,0.008), and transverse widths 0.008 and 0.012. The left screens visualize their central profiles while the calculation retains finite radial extent; transverse axes are enlarged for readability and are not an isometric embedding. The Born ray uses transverse position χθ. Independent quadrature verifies the convergence map at selected angles, and the black contour marks its zero. This declared kernel is a dimensionless comparison. A physical kernel additionally contains geometry, gravitational factors and source distribution. The projection does not reconstruct observed mass or define an ER correction. Lensing convergence κ is distinct from the native source coupling. <span class="figure-conditions">Conditions: Specified flat, small-angle, unperturbed-ray approximation; Declared two Gaussian density contrasts and normalized comparison kernel; all coordinates dimensionless; A physical cosmological kernel and source distribution are separate inputs.</span> <span class="figure-status">Calculated finite-width born line-of-sight comparison.</span> <a class="figure-section" href="#section-9-112">§9.112</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0052 -->

## 9.113 Statistical likelihood {#section-9-113}

The data vector $\mathbf d$ and prediction $\mathbf m_\vartheta$ use the same ordering of observables. Here $\vartheta$ collects the parameters and $C$ is the covariance. The omitted normalization is constant in the fit when $C$ is fixed.

For a Gaussian data vector,

$$-2\ln\mathcal L(\vartheta)
=(\mathbf d-\mathbf m_\vartheta)^T
C^{-1}(\mathbf d-\mathbf m_\vartheta)+\mathrm{constant}. \tag{9.146}$$

Covariance, nuisance parameters, and data-systematics models are part of the inference contract.

If $C$ depends on parameters, retain $\log\det C$ in the likelihood. The current native parameter registry records units, value, uncertainty, derivation, calibration and frozen version; a primary parameter must be frozen before target-data opening. Post-hoc adjustments are disclosed as such. External-data testing remains unperformed, irrespective of the exact representation and sector calculations in this revision.



<!-- ATLAS-BEGIN AERA-V09-0061 -->
<figure class="atlas-figure" id="figure-9-47" data-atlas-id="AERA-V09-0061">
<img src="../assets/derived/71285dac56e6262474bab8a2dfd4c87179f8b4597d55b267175ccfb717a39ebc.svg" style="width:100%" alt="The covariance normalization changes the likelihood" />
<figcaption><strong>Figure 9.47. The covariance normalization changes the likelihood.</strong> Choose the one-dimensional Gaussian density with zero mean, variance s² and standard deviation s &gt; 0. Each left-hand slice integrates to one. For the illustrative residual x = 1, the complete negative twice-log-likelihood, after removing the constant ln(2π), is 1/s² + 2 ln s. Its minimum is at s = 1. The residual quadratic alone decreases toward zero as s grows and would spuriously prefer unbounded variance. At fixed data dimension the log determinant is constant exactly when the determinant is parameter independent. In this one-dimensional family that requires fixed variance. Independent integration checks normalization, and differentiation checks the stationary scale. No measured residual or fitted cosmological uncertainty is used. In a multi-dimensional model, selection, nuisance parameters, covariance and the forward prediction must all be specified before this formula supplies a scientific comparison. <span class="figure-conditions">Conditions: A one-dimensional declared Gaussian family with variance s² &gt; 0; Illustrative residual x = 1; no observational datum is used; Only the parameter-independent additive constant ln(2π) is removed.</span> <span class="figure-status">Calculated exact parameter-dependent Gaussian normalization.</span> <a class="figure-section" href="#section-9-113">§9.113</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0061 -->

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



<!-- ATLAS-BEGIN AERA-V09-0053 -->
<figure class="atlas-figure" id="figure-9-48" data-atlas-id="AERA-V09-0053">
<img src="../assets/derived/60cdeea0442276b81a865ce8eff154f108de0c364f4fbc3bd1e8c04da4c2c4ac.svg" style="width:100%" alt="Observable directions determine parameter identifiability" />
<figcaption><strong>Figure 9.48. Observable directions determine parameter identifiability.</strong> A parameter record becomes inferential only through a specified forward map and covariance. This declared comparison uses two dimensionless parameters, O₁ = θ₁ + θ₂ and O₂ = (θ₁ − θ₂)/2, with independent Gaussian error scales 0.2 and 0.3. The planes show their local directions. O₁ alone measures only the sum, giving rank-one Fisher information and an unbounded strip. The two rows together are independent, giving F = JᵀC⁻¹J and the displayed closed Δχ² = 1 ellipse; this level is not labeled as a joint 68-percent region. Source candidate signatures such as changes in scalar or tensor spectra, non-Gaussianity, oscillations and low-multipole features require their own amplitude and transfer predictions before becoming channels of such a map. Neither the toy observable labels nor a native parameter name supplies those predictions. The classical likelihood Fisher matrix here is distinct from the quantum SLD tensor, its antisymmetric part and the cosmological metric. <span class="figure-conditions">Conditions: Explicit two-parameter map with fixed positive-definite covariance diag(0.04,0.09); Dimensionless comparison parameters and data channels; no observed cosmological data; The Δχ² = 1 contour is a likelihood level, not an assigned joint probability.</span> <span class="figure-status">Calculated linear-Gaussian local identifiability example.</span> <a class="figure-section" href="#section-9-115">§9.115</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0053 -->

## 9.116 Posterior distribution {#section-9-116}

Bayesian inference gives

$$p(\vartheta\mid\mathbf d)
=\frac{\mathcal L(\mathbf d\mid\vartheta)\pi(\vartheta)}
{\int d\vartheta\,\mathcal L(\mathbf d\mid\vartheta)\pi(\vartheta)}. \tag{9.149}$$

Evidence comparison requires fully specified priors and likelihoods.



<!-- ATLAS-BEGIN AERA-V09-0062 -->
<figure class="atlas-figure" id="figure-9-49" data-atlas-id="AERA-V09-0062">
<img src="../assets/derived/9f9b77c9d1f8ff8996bfce1f2eef9c57739e9ae5d946a30255ad14a505fc5d75.svg" style="width:100%" alt="A prior and likelihood jointly determine the posterior geometry" />
<figcaption><strong>Figure 9.49. A prior and likelihood jointly determine the posterior geometry.</strong> Use the explicit linear map J = $\begin{bmatrix}1 & 1 \\ \tfrac12 & -\tfrac12\end{bmatrix}$, covariance C = diag(0.04,0.09) and illustrative data d = (0.4,−0.1). The likelihood center is J⁻¹d. Supply a proper Gaussian prior with mean (−0.3,0.1) and covariance diag(0.25²,0.5²). Completing the square gives posterior precision JᵀC⁻¹J + C₀⁻¹ and the displayed mean. The left surface is the normalized posterior; the right panel compares equal unit quadratic levels of prior, likelihood and posterior. These contours are not labeled as joint 68-percent regions. Independent integration checks the posterior normalization, and direct evaluation of prior times likelihood checks the completed-square expression up to a point-independent evidence factor. The comparison illustrates why local Fisher sensitivity alone is not full Bayesian inference. All parameter and data units here are declared dimensionless, with no cosmological observations or model evidence comparison. <span class="figure-conditions">Conditions: Specified linear forward map, positive-definite data covariance and proper Gaussian prior; Illustrative dimensionless data and parameters; no survey measurements; Unit quadratic contours are likelihood geometry levels, not assigned posterior credibility levels.</span> <span class="figure-status">Calculated exact linear-Gaussian prior and posterior.</span> <a class="figure-section" href="#section-9-116">§9.116</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V09-0062 -->

## 9.117 Native observable bridge {#section-9-117}

A calibrated native observable requires a prediction map

$$(\mathcal C,\mathcal W,\mathcal N_{\mathrm{ER}},\mathcal E_{\mathrm{embed}})
\longrightarrow
\Delta\mathcal O(z,k,\ell;\vartheta_{\mathrm{native}}). \tag{9.150}$$

White-State imprints, sequential-universe connectivity and embedding data do not determine a calibrated observable without specified dynamics and a measurement map.

## 9.118 Interpretation and scope {#section-9-118}

A parameter becomes operational only when its units, allowed domain, effects on observables and measurement channel are specified. Priors, degeneracies and selection effects belong to that comparison. The statistical formulas above do not themselves determine native correction functions or constitute external validation.
