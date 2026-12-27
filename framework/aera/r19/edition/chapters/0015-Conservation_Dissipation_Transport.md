# Chapter 15 --- Conservation, dissipative variation and geometric transport {#chapter-15}

## 15.1 Energy balance, variational relaxation and parallel transport {#section-15-1}

The velocity $\mathbf v$ carries the density. The diffusivity $D$ controls the gradient contribution to the flux and $\mathrm{FlowSource}$ measures the local source per unit volume.

For the fixed control volume $V$, the directed area element points outward. A positive outward energy flux reduces the energy stored inside. The quantity $q$ is the net local power per unit volume.

"Field-Control and Phase-Engineering Models" and "Energy, Transport, and Propulsion Concepts" explicitly distinguish conventional control and transport models from native engineering claims. For a declared scalar density and flux,

$$\begin{equation}
 \partial_t\rho+\nabla\cdot\mathbf J=\mathrm{FlowSource},\qquad
 \mathbf J=\rho\mathbf v-D\nabla\rho
\end{equation} \tag{15.1}$$

is a diffusive-advection model only with its coefficients, constitutive regime, boundary data and carrier identified. For energy density $u$ and energy flux $\mathbf S$, integration over a fixed control volume and the divergence theorem give

$$\begin{equation}
 \frac{d}{dt}\int_Vu\,dV
 =-\oint_{\partial V}\mathbf S\cdot d\mathbf A+\int_Vq\,dV.
\end{equation} \tag{15.2}$$

The term $\mathbf J_p$ measures the net contribution of momentum transfer to the system’s rate of change. In this balance a positive component adds momentum in that coordinate direction. A surface representation must state its orientation.

An input/output comparison must also record stored energy and losses. The efficiency $E_{\rm useful}/E_{\rm input}$ lies in $[0,1]$ only for the declared complete energy accounting, with positive input and no uncounted release of stored energy. Power $\Delta E/\Delta t$ and the momentum balance

$$\begin{equation}
 \frac{d\mathbf p_{\rm system}}{dt}
 =\mathbf F_{\rm external}+\mathbf J_p
\end{equation} \tag{15.3}$$

require a reaction channel and source capacity. The reaction and boundary fluxes must be included in the system definition.

The order parameter $\phi$ determines the local free-energy density $f$. The coefficient $\kappa$ weights the squared gradient.

The mobilities $L$ and $M$ refer to the nonconserved and conserved laws, respectively.

For the conventional phase-field functional

$$\begin{equation}
 \mathcal F[\phi]=\int_\Omega
   \left(f(\phi)+\frac\kappa2|\nabla\phi|^2\right)dV,
\end{equation} \tag{15.4}$$

spatially constant, prescribed $\kappa$, suitable regularity and boundary conditions that remove the variation's boundary term give $\delta\mathcal F/\delta\phi=f'(\phi)-\kappa\nabla^2\phi$. The source's two distinct modeling choices are

$$\begin{align}
 \partial_t\phi&=-L\,\frac{\delta\mathcal F}{\delta\phi},
       &&\text{nonconserved relaxation},\\
 \partial_t\phi&=\nabla\cdot\left(M\nabla
                         \frac{\delta\mathcal F}{\delta\phi}\right),
       &&\text{conserved relaxation}.
\end{align} \tag{15.5}$$

For $L\ge0$, the first gives $d\mathcal F/dt=-\int L(\delta\mathcal F/\delta\phi)^2dV\le0$. For $M\ge0$ and no chemical-potential flux at the boundary, integration by parts gives $d\mathcal F/dt=-\int M|\nabla(\delta\mathcal F/\delta\phi)|^2dV\le0$ for the second. These are conditional energy estimates for the explicitly chosen conventional models. Neither estimate identifies a native phase object with this material order parameter.

Along the path $\gamma$ with parameter $\lambda$, the components $V^\mu$ evolve under the connection coefficients $\Gamma^\mu_{\nu\rho}$. In the chosen representation the connection form $A$ generates transport $U_\gamma$. The symbol $\mathcal P$ orders factors along the path.

Parallel transport satisfies

$$\begin{equation}
 \frac{dV^\mu}{d\lambda}
 +\Gamma^\mu_{\nu\rho}\frac{dx^\nu}{d\lambda}V^\rho=0,
 \qquad U_\gamma=\mathcal P\exp\left(-\int_\gamma A\right)
\end{equation} \tag{15.6}$$

in the declared connection representation. Transport preserves a geometric structure when that structure is parallel for the chosen connection. For instance, metric compatibility ensures preservation of lengths. Physical energy flux requires a separate construction. The current decomposition $J_5^\mu=J_R^\mu-J_L^\mu$ likewise requires a specified carrier and dynamics.



<!-- ATLAS-BEGIN AERA-V15-0001 -->
<figure class="atlas-figure" id="figure-15-1" data-atlas-id="AERA-V15-0001">
<img src="../assets/derived/1937fa246e594e1953e3efc6fe3947d2308ac2dc851af30a7ddb3e503aaecee6.svg" style="width:100%" alt="A closed route can return a parallel vector rotated" />
<figcaption><strong>Figure 15.1. A closed route can return a parallel vector rotated.</strong> Choose the unit two-sphere with its induced metric and Levi-Civita connection. The positively oriented route N=(0,0,1) → A=(1,0,0) → B=(0,1,0) → N comprises three quarter great circles. A tangent vector $V_{0}$=(1,0,0) at N is transported by the ambient rotations Ry(π/2), Rz(π/2), then Rx(π/2), which realize intrinsic parallel transport along these geodesics. It returns as (0,1,0), rotated by π/2 in the initial tangent plane. The curvature is K=1 and the triangle area is π/2; tangency and norm are checked at each displayed sample. This is a connection-defined geometric comparison. It supplies no carrier, constitutive relation or energy-flow law for the source&#x27;s separate physical transport discussion, and does not identify any native geometric object with a sphere. The source algebraic decomposition $J_5^\mu=J_R^\mu-J_L^\mu$ into right and left current contributions likewise retains its own carrier and dynamics; neither is inferred from these transported vectors. <span class="figure-conditions">Conditions: Unit sphere and its induced Levi-Civita connection; Specified orientation N→A→B→N and initial tangent vector; No native geometry or physical current is inferred.</span> <span class="figure-status">Exact calculated Levi-Civita holonomy on a declared sphere.</span> <a class="figure-section" href="#section-15-1">§15.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0001 -->



<!-- ATLAS-BEGIN AERA-V15-0003 -->
<figure class="atlas-figure" id="figure-15-2" data-atlas-id="AERA-V15-0003">
<img src="../assets/derived/3b6db2f5c2dfb3b9b7c7887623ea7a9ba139da7ea33c9891acfe88dbe48da97e.svg" style="width:100%" alt="Advection moves the center; diffusion broadens the density" />
<figcaption><strong>Figure 15.2. Advection moves the center; diffusion broadens the density.</strong> Take the real line, constant velocity v=0.65, diffusivity D=0.12, zero source, and a normalized Gaussian initially centered at −1 with standard deviation σ₀=0.45. The exact solution remains Gaussian with mean −1+vt and variance σ₀²+2Dt. Its flux J=vρ−D∂<sub>x</sub>ρ is split into advective and diffusive parts at t=1.5. The decaying density and flux supply the boundary behavior at infinity, so total mass remains one. The finite plotting window is only a view of the unbounded solution. An analytic residual check verifies ∂<sub>t</sub>ρ+∂<sub>x</sub>J=0; quadrature verifies normalization. These declared coefficients and carrier make this a conventional advection–diffusion comparison, not a native engineering or propulsion claim. <span class="figure-conditions">Conditions: Dimensionless x and t, carrier R, v=0.65 and D=0.12; Zero source and decaying density/flux at infinity; Normalized Gaussian initial state with mean −1 and σ₀=0.45.</span> <span class="figure-status">Exact scalar advection–diffusion solution on the real line.</span> <a class="figure-section" href="#section-15-1">§15.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0003 -->



<!-- ATLAS-BEGIN AERA-V15-0004 -->
<figure class="atlas-figure" id="figure-15-3" data-atlas-id="AERA-V15-0004">
<img src="../assets/derived/435fc42db789869ba0152b1b4d9c05ed098c86d5390e64d05d2d1580cb18a6b9.svg" style="width:100%" alt="Energy accounting includes supply, loss and storage" />
<figcaption><strong>Figure 15.3. Energy accounting includes supply, loss and storage.</strong> Choose a fixed unit volume with boundary input power 10, useful outward power 7, loss power 3, and integrated volumetric supply 2. With outward normal convention, ∮S·dA=7+3−10=0, so dE/dt=2. Starting with E(0)=20, a duration Δt=2 ends at E=24. The complete supplied energy is 20 through the boundary plus 4 from the bulk source; it equals 14 useful output plus 6 losses plus 4 increased storage. Efficiency for this explicitly complete positive input is 14/24. Initial stored energy is reported and is not silently counted as current supply; here it increases rather than discharges. The geometry only declares a control volume and power channels, with no native energy source or propulsion mechanism. <span class="figure-conditions">Conditions: Fixed unit volume, consistent arbitrary power/energy/time units; Constant specified channels and initial stored energy 20; All bulk and boundary inputs, losses and storage included.</span> <span class="figure-status">Exact fixed-control-volume energy accounting.</span> <a class="figure-section" href="#section-15-1">§15.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0004 -->



<!-- ATLAS-BEGIN AERA-V15-0005 -->
<figure class="atlas-figure" id="figure-15-4" data-atlas-id="AERA-V15-0005">
<img src="../assets/derived/583581165ea9f0b41f2e8af3a74cac59dd00dd7babbe3f6b1f8597da251c3736.svg" style="width:100%" alt="Two dissipative flows treat the mean differently" />
<figcaption><strong>Figure 15.4. Two dissipative flows treat the mean differently.</strong> Use periodic [0,2π], real φ, f(φ)=φ²/2, fixed κ=0.15 and mobilities L=M=1. Set φ(x,0)=0.45+0.55cos x+0.25cos 2x. The chemical potential is $\mu=\phi-\kappa\partial_x^2\phi$, where $x$ is the periodic coordinate. The Fourier mode number is $k$. The mobilities $L,M$ refer respectively to the nonconserved and conserved flows. In nonconserved relaxation the mean decays as 0.45e⁻ᵗ, while mode k decays at rate 1+κk². In conserved relaxation the mean stays 0.45 and mode k decays at rate k²(1+κk²). The displayed profiles and energy curves use these exact solutions. Periodicity removes the variation boundary term and chemical-potential boundary flux. The two independently checked energy identities are dF/dt=−∫μ²dx and dF/dt=−∫(∂<sub>x</sub>μ)²dx. The residual conserved free energy π(0.45)² is consistent with its fixed mean. These are chosen conventional gradient flows, distinct from a physical advection law and from the native Genesis phase action. <span class="figure-conditions">Conditions: Periodic interval [0,2π], f=φ²/2 and fixed κ=0.15; Unit nonnegative mobilities L=M=1; Identical explicit three-mode initial field for both models.</span> <span class="figure-status">Exact Fourier solutions and energy identities for two real gradient flows.</span> <a class="figure-section" href="#section-15-1">§15.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0005 -->



<!-- ATLAS-BEGIN AERA-V15-0007 -->
<figure class="atlas-figure" id="figure-15-5" data-atlas-id="AERA-V15-0007">
<img src="../assets/derived/397986d36b443a5040b2040f9c09b34df42334cc7e2e311e76fa4660376ad32b.svg" style="width:100%" alt="The order of connection transport can change the result" />
<figcaption><strong>Figure 15.5. The order of connection transport can change the result.</strong> Use a trivial real three-dimensional vector bundle and two unit-parameter connection segments with A=−(π/2)X and A=−(π/2)Y, where X and Y are the skew generators of rotations about the x and y axes. With dV/dλ+AV=0, the first order gives U=$R_{y}$(π/2)$R_{x}$(π/2); reversing the segments gives U=$R_{x}$(π/2)$R_{y}$(π/2). Starting at $V_{0}$=(0,1,1)/√2, the final vectors are (1,−1,0)/√2 and (1,0,1)/√2, separated by 60 degrees. Both products preserve the Euclidean inner product. The integrated sum of the two connection segments is the same in either order, but their ordered products differ. The unit spheres show vector directions and norm, not a spatial path or a physical energy carrier. This illustrates why the source writes a path-ordering operator in its declared connection representation. <span class="figure-conditions">Conditions: Trivial real rank-three bundle and Euclidean fiber metric; Piecewise constant connection with explicitly specified signed generators; Initial vector (0,1,1)/√2 and two unit-parameter segments.</span> <span class="figure-status">Exact ordered products of chosen skew connection generators.</span> <a class="figure-section" href="#section-15-1">§15.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0007 -->



<!-- ATLAS-BEGIN AERA-V15-0008 -->
<figure class="atlas-figure" id="figure-15-6" data-atlas-id="AERA-V15-0008">
<img src="../assets/derived/5a2ec0b1376e2cf591e0a929c42615bfb2c7358c07917a714a96697d405089ae.svg" style="width:100%" alt="Momentum change retains its reaction channel and source" />
<figcaption><strong>Figure 15.6. Momentum change retains its reaction channel and source.</strong> Choose two point masses mA=1 and mB=2 connected by a massless spring of stiffness k=1 and rest length 2, initially compressed by one unit with both masses at rest. With zero external force, center-of-mass position is fixed. The signed extension (negative for compression) is q(t)=−cos(ωt), ω=√(3/2); momenta are pA=−√(2/3)sin(ωt), pB=+√(2/3)sin(ωt). At t*=π/(2ω), the initial spring energy 1/2 is fully kinetic and total momentum remains zero. The spring force is external when A alone is selected as the system, but internal for A+B+spring. There is no boundary momentum flux in this closed example. Equation (15.3) is retained with the source sign dp<sub>system</sub>/dt=F<sub>external</sub>+Jp; no outward-flux convention is silently substituted. The exact model demonstrates a finite energy capacity and explicit reaction channel without assigning a native propulsion mechanism. <span class="figure-conditions">Conditions: Two positive point masses and an ideal massless Hooke spring; No external force, no boundary flux, zero initial velocity; Consistent dimensionless units and finite initial spring energy 1/2.</span> <span class="figure-status">Exact closed two-body mechanical momentum and energy balance.</span> <a class="figure-section" href="#section-15-1">§15.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0008 -->

## 15.2 Boundary terms and inhomogeneous coefficients {#section-15-2}

For the real phase-field functional on a fixed spatial domain, the first variation includes the boundary term $\int_{\partial\Omega}\kappa\,\partial_n\phi\,\delta\phi\,dA$. Fixed boundary values, periodic boundaries or the natural zero-normal-gradient condition remove it. If $\kappa$ depends on position, the bulk derivative is $f'(\phi)-\nabla\cdot(\kappa\nabla\phi)$ rather than $f'(\phi)-\kappa\nabla^2\phi$. This dissipative free energy is not the Lorentzian Genesis phase action; its potential is not substituted for $W_\tau$.

For relativistic matter, local conservation applies to the complete interacting stress. The phase--chromatic action gives $\nabla^\mu T^{s}_{\mu\nu}=\mathscr E_I\partial_\nu\varphi^I$, so all scalar equations imply conservation of that isolated sector. If another sector exchanges energy with it, the consistently assembled total is the object with the corresponding on-shell conservation claim. A global energy charge also requires an appropriate background symmetry and controlled boundary flux; a covariant local identity alone does not supply it.


<!-- ATLAS-BEGIN AERA-V15-0002 -->
<figure class="atlas-figure" id="figure-15-7" data-atlas-id="AERA-V15-0002">
<img src="../assets/derived/cd44bb672c0d1697269797096dd58df0f2a376deb07519eed0b8552ee7bf8d10.svg" style="width:100%" alt="The first variation includes a boundary contribution" />
<figcaption><strong>Figure 15.7. The first variation includes a boundary contribution.</strong> For the real functional F[φ]=∫₀¹(φ²/2+(φ′)²/2)dx choose φ=x² and variation η=1. The direct first variation is ∫₀¹(φη+φ′η′)dx=1/3. Integration by parts gives the bulk contribution ∫₀¹(x²−2)dx=−5/3 and the endpoint term [φ′η]₀¹=2, restoring 1/3. No endpoint constraint is imposed on this example, so the boundary term is visibly nonzero. Fixed boundary values require η=0 there; compatible periodic data cancel paired boundary contributions; the natural zero-normal-gradient condition kills the boundary coefficient. These are distinct sufficient choices, not simultaneous requirements. The source concerns a real dissipative free energy on a fixed spatial domain, not a Lorentzian Genesis phase action or a replacement for Wτ. <span class="figure-conditions">Conditions: Fixed one-dimensional domain [0,1] and κ=1; Real φ=x², f(φ)=φ²/2 and direction η=1; Boundary-removal choices stated separately from the unconstrained example.</span> <span class="figure-status">Exact real-field first variation with endpoint accounting.</span> <a class="figure-section" href="#section-15-2">§15.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0002 -->



<!-- ATLAS-BEGIN AERA-V15-0006 -->
<figure class="atlas-figure" id="figure-15-8" data-atlas-id="AERA-V15-0006">
<img src="../assets/derived/a1c48d76d4e1056874c8326becad403b09b1d0648d9a9e3e3513417ec9cbb148.svg" style="width:100%" alt="Variable stiffness contributes its own spatial derivative" />
<figcaption><strong>Figure 15.8. Variable stiffness contributes its own spatial derivative.</strong> On the periodic interval [0,2π], choose the real field φ=cos x, fixed spatial coefficient κ(x)=1+0.45sin x and f(φ)=φ²/2. The first-variation bulk derivative is μ=φ−$\partial_x$(κφ′)=φ−κφ″−κ′φ′. Here κ remains positive, with minimum 0.55. The shortcut φ−κφ″ omits −κ′φ′=0.45sin x cos x, whose maximum magnitude is 0.225; the shaded band displays that error. A directional-variation check using η=sin 2x confirms the full divergence-form result and its distinction from the shortcut. κ is position-dependent but is held independent of φ during variation. The dissipative free energy remains separate from the Lorentzian Genesis phase action and its potential Wτ. <span class="figure-conditions">Conditions: Periodic domain, real φ=cos x and f=φ²/2; Prescribed κ(x)=1+0.45sin x independent of φ; Compatible periodic variation η=sin 2x for the numerical check.</span> <span class="figure-status">Exact product-rule contribution for a prescribed spatial coefficient.</span> <a class="figure-section" href="#section-15-2">§15.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0006 -->



<!-- ATLAS-BEGIN AERA-V15-0009 -->
<figure class="atlas-figure" id="figure-15-9" data-atlas-id="AERA-V15-0009">
<img src="../assets/derived/93f55194132de802add8cf6ae94dcf5d42a037ebbac246518d31a3e8c2f782ae.svg" style="width:100%" alt="Local conservation and global energy require distinct data" />
<figcaption><strong>Figure 15.9. Local conservation and global energy require distinct data.</strong> The source phase–chromatic identity is $\nabla^\mu T^{s}_{\mu\nu}=\mathscr E_I\partial_\nu\varphi^I$; all its scalar equations imply conservation of that isolated sector. When sectors interact, consistent equations and the complete interacting stress must be assembled before claiming conservation. The figure uses a separate declared closed-box energy comparison E<sub>A</sub>(t) = 1 + 0.35 sin t and E<sub>B</sub>(t) = 1 − 0.35 sin t, with equal and opposite exchange and constant total 2. Its abstract local analogue $\nabla_\mu T_A^{\mu\nu}=Q^\nu$, $\nabla_\mu T_B^{\mu\nu}=-Q^\nu$, with opposite signs for the transfer $Q^\nu$, demonstrates cancellation without specifying a native current or coupling. For a conserved symmetric total stress and a chosen Killing field $\xi$, $j^\mu=T^{\mu\nu}\xi_\nu$ obeys $\nabla_\mu j^\mu=0$. Turning that current into a time-independent charge additionally requires suitable integration hypersurfaces and zero net flux through the remaining boundary between them. Thus the source local covariant identity alone does not provide a global conserved energy. This energy-exchange comparison does not substitute a dissipative free energy for the Genesis phase action or identify its scalar fields with the real phase-field variable used elsewhere. <span class="figure-conditions">Conditions: Illustrative integrated two-sector model in a closed time-translation-symmetric setting; Equal and opposite exchange specified explicitly; Killing-current statement assumes conserved symmetric total stress and controlled boundaries.</span> <span class="figure-status">Typed interacting-stress relationship with exact closed exchange comparison.</span> <a class="figure-section" href="#section-15-2">§15.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V15-0009 -->

