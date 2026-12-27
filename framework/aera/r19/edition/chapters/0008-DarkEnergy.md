# Chapter 8 --- Dark Energy {#chapter-8}

## 8.1 The coherent-shell domain {#section-8-1}

Dark Energy has two distinct roles in this framework: a structural nucleation and history-preserving return architecture, and a conditional coherent-shell cosmological readout. The effective correspondence can be derived on its admitted domain without identifying a unique microscopic dark-energy source. A junction beyond shell dissolution, an absolute calibration and empirical validation remain separate requirements. The gravitational equations use the current native Genesis--GR correspondence and its complete source construction.

The cosmological interpretation is expansion within a persistent Time-Shell projection, followed, if a structural threshold is reached, by loss of that coherent projection. It does not require the scale factor to turn around, $\mathrm{ExpRate}$ to vanish, or an ordinary Big Crunch. A subsequent nucleation is a conditional admissible return, not a proved inevitability.



<!-- ATLAS-BEGIN AERA-V08-0001 -->
<figure class="atlas-figure" id="figure-8-1" data-atlas-id="AERA-V08-0001">
<img src="../assets/derived/b47655a42d49c08d7c5797fdf516efd7bf67cd96b7db4bb6cb9da890221cb1a6.svg" style="width:100%" alt="Expansion inside a coherent domain" />
<figcaption><strong>Figure 8.1. Expansion inside a coherent domain.</strong> In this cosmological readout, $\mathrm{ExpRate}$ is the expansion rate and $a$ is the scale factor. The dimensionless display time $\tau$ belongs only to the example. The chapter separates structural nucleation and history-preserving return from a conditional coherent-shell cosmological readout. The left panel is a declared visualization of one comoving circle in a flat FLRW comparison: (X,Y,Z)=(exp(τ) cos(θ),exp(τ) sin(θ),τ), with 0≤τ&lt;ln(3). The red rim marks an independently imposed display endpoint. Since d ln(a)/d τ=1, the example ends while expanding; τ is an uncalibrated dimensionless time. This worldsheet does not assign a circle, cylinder, Euclidean embedding or topology to the native Time Shell. The source permits loss of the coherent projection at a reached structural threshold without requiring ExpRate=0, scale-factor turnaround or a Big Crunch. A post-dissolution junction, physical calibration and renewed nucleation require their own admitted construction. The general Genesis–GR correspondence and complete sector stress construction remain intact; a specific native dark-energy source is not selected by this schematic. <span class="figure-conditions">Conditions: The displayed circle has unit comoving radius and its vertical coordinate is dimensionless time; The chosen endpoint ln(3) is illustrative and is not derived from a shell threshold here; No spacetime metric or physical meaning is assigned to the Euclidean display depth.</span> <span class="figure-status">Source-based domain architecture with a declared kinematic FLRW display.</span> <a class="figure-section" href="#section-8-1">§8.1</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0001 -->

## 8.2 Structural nucleation, update and history {#section-8-2}

Each candidate $b$ has a potential target $\mathrm{NucTarget}_b$. The partial assignment $\mathrm{NucRule}$ applies the five operations from right to left on their common admitted domain.

In this composition, NucShell takes the result of the preceding nucleation steps to the formed Time Shell.

Let $\mathrm{GenBase}$ be the supplied Genesis Field and let $\mathcal T\subseteq\mathrm{GenBase}$ be an admitted instantiated Time-Space domain. For an admissible local candidate $b$, the structural source writes the partial nucleation assignment

$$\begin{equation}
 \mathrm{NucRule}:b\rightharpoonup\mathrm{NucTarget}_b,
 \qquad
 \mathrm{NucRule}=\mathrm{NucShell}\circ\mathrm{Persistence\,Lock}
 \circ\mathrm{Chirality\,Closure}\circ\mathrm{Resolution}
 \circ\mathrm{Bandwidth}.
\end{equation} \tag{8.1}$$

The point-labelled notation means an assignment on an admitted candidate class, not a total function defined by its label alone. Its conditions include support, anchoring, nontrivial realization, chirality closure, binding, persistence, recoverability and recursive shell closure. The factorization is structurally supplied; it does not specify a calibrated physical rate or an energy-driving term.

At step $n$, the decorated state $\mathrm{DecorState}_n$ retains history $\mathrm{HistKeep}_n$. The Bandwidth $\mathrm{StepBand}_n$ restricts extensions of this history. The adjacency and Resolution entries $\operatorname{StepAdj}_n,R_n$ concern candidate relations and their renewed readout. In the earlier update the first argument $K_t$ carries the evolving configuration. Stabilization and local shell context occur in that construction, but their exact placement in this longer tuple is unspecified. The remaining decorations and any additional fields indicated by the ellipsis depend on the particular realization.

At update n the first entry StepConfig gives the configuration then present.

A decorated native state is

$$\begin{equation}
 \mathrm{DecorState}_n=(\mathrm{StepConfig}_n,\operatorname{StepAdj}_n,\mathrm{StepBand}_n,R_n,\mathrm{HistKeep}_n,P_n,\Sigma_n,V_n,\ldots).
\end{equation} \tag{8.2}$$

The candidate set lists the continuations before the history test. Appending $\mathrm{ContCand}$ to $\mathrm{HistKeep}_n$ must produce a word admitted by $\mathrm{WordFamily}_{\mathrm{StepBand}_n}$. The quotient $\mathrm{ContClasses}_n$ counts classes of available continuations under the stated equivalence.

HistNext retains just those continuations from the candidate list NextOptions whose appended histories pass the Bandwidth test.

With the source's structural relation $R_{B_n}=H_{B_n}$, the available continuations are

$$\begin{equation}
 \operatorname{HistNext}(\mathrm{DecorState}_n)=
 \{\mathrm{ContCand}\in\operatorname{NextOptions}(\mathrm{DecorState}_n):\mathrm{HistKeep}_n\star \mathrm{ContCand}\in \mathrm{WordFamily}_{\mathrm{StepBand}_n}\},
 \qquad \mathrm{ContClasses}_n=\operatorname{HistNext}(\mathrm{DecorState}_n)/\!\sim_I .
\end{equation} \tag{8.3}$$

The realization rule $\mathrm{ChirTest}$ distinguishes a single class, several classes and the empty case. In the multiple-class case the verdict of potentiality selects no representative.

When the quotient has no classes, UnrealOut records that no outcome is realized.

The admitted identity/symmetry quotient determines the realization gate:

$$\begin{equation}
 \mathrm{ChirTest}(\mathrm{DecorState}_n)=
 \begin{cases}
  \operatorname{Complete}(\mathrm{ContCand}),&|\mathrm{ContClasses}_n|=1,\\
  \operatorname{Potential}(\mathrm{ContClasses}_n),&|\mathrm{ContClasses}_n|>1,\\
  \operatorname{UnrealOut},&|\mathrm{ContClasses}_n|=0.
 \end{cases}
\end{equation} \tag{8.4}$$

Transport along $\mathrm{ContPick}_n$ changes the incident relations. Re-resolution reads the affected local organization again, including its seed, byte and block structure where present. The final operation $\mathrm{PathClosure}_c$ applies recursive closure to that result on its admitted domain.

In the unique admitted case, ReReadMap takes the transported state to a new resolution before recursive closure.

Multiple admissible classes are not resolved by an invented tie breaker. A singleton quotient supplies one admitted identity class. Writing $\operatorname{Complete}(\mathrm{ContCand})$ as one completed output additionally uses the admitted representative or selection witness, or a proof that completion is independent of representatives. Singleton cardinality alone supplies neither of those conditions. In the unique admitted case the update and history append are

$$\begin{equation}
 \mathrm{DecorState}_{n+1}=\mathrm{PathClosure}_c\circ\operatorname{ReReadMap}
       \circ\operatorname{Transport}_{\mathrm{ContPick}_n}(\mathrm{DecorState}_n),\qquad
 \mathrm{HistKeep}_{n+1}=\mathrm{HistKeep}_n\star \mathrm{ContPick}_n .
\end{equation} \tag{8.5}$$

Availability is recomputed from this new state. Bare fixed additive transfers commute whenever both orders are admissible: adding $\mathrm{FirstInc}$ then $\mathrm{SecondInc}$ gives the same sum as adding $\mathrm{SecondInc}$ then $\mathrm{FirstInc}$. Native order dependence, where present, therefore needs changed context, such as History, Bandwidth, adjacency, connection, stabilization or Portal availability. This statement does not remove the source's context-dependent update.

The labels $\alpha,\beta$ identify the source and receiving domains of a partial boundary map. In the history $\mathrm{PortalPath}$ the first Portal to act is $P_1$. The index on the last factor counts steps in this composition.

PortalRel connects the source boundary to the receiving boundary only where admission succeeds. On a composable path, LastPortal takes the last admitted input to the endpoint boundary.

The Time Shell preserves domain identity while local chirality may continue through $\mathrm{DomainChir}_X^{(0)}\to\mathrm{DomainChir}_X^{(1)}\to\cdots$: persistence is not stasis. For realized domain $\mathrm{RealAddr}=\operatorname{dom}s$ in an address space $\mathrm{AddrSpace}$ and complementary unrealized domain $\mathrm{UnrealDom}=\mathrm{AddrSpace}\setminus \mathrm{RealAddr}$, their topological boundaries coincide. A Portal is the source's partial boundary relation

$$\begin{equation}
 \mathrm{PortalRel}_{\alpha\to\beta}:\partial E_\alpha\rightharpoonup\partial E_\beta,
 \qquad \mathrm{PortalPath}=\mathrm{LastPortal}_n\circ\cdots\circ P_1 .
\end{equation} \tag{8.6}$$

Rainbow Road records an admissible composable history of such relations. The Void is not silently converted into a structured quantum vacuum, and coexisting native roads are not automatically Hilbert superpositions. Exact physical transport kernels remain realization work.



At each step, GateRule determines which available candidates count as equivalent. Its index need not imply a change of rule.

<!-- ATLAS-BEGIN AERA-V08-0002 -->
<figure class="atlas-figure" id="figure-8-2" data-atlas-id="AERA-V08-0002">
<img src="../assets/derived/8f86dc88990db70aa9672e28b230a920f61545b926edcabedd6429ed45d578d9.svg" style="width:100%" alt="Count admitted classes, then resolve the witness" />
<figcaption><strong>Figure 8.2. Count admitted classes, then resolve the witness.</strong> The top row preserves the order of the source factorization of $\mathrm{NucRule}$. Bandwidth acts first, followed by Resolution, Chirality Closure, Persistence Lock and the Time Shell. This map is partial on admitted candidate classes. The gate counts classes in $\mathrm{ContClasses}_n=\operatorname{HistNext}(\mathrm{DecorState}_n)/\!\sim_{\mathcal I_n}$, with availability tested by continuation of the actual History. Here $\mathrm{GateRule}_n$ labels the admitted identity or symmetry rule at the illustrated step. The subscript alone does not imply that the rule changes with $n$. Zero classes gives Unrealized/Fail; more than one class remains $\operatorname{Potential}(\mathrm{ContClasses}_n)$. A singleton class allows the stated $\operatorname{Complete}(\mathrm{ContCand})$ output only with the admitted representative or selection witness, or proof that completion is independent of representative. The displayed $\{\mathrm{ContCand},\mathrm{ContCand}^\prime\}$, $\{b\}$ and $\{c\}$ are illustrative classes, not native candidate data. The second representative $a^\prime$ shares a class with $\mathrm{ContCand}$. In the two-class example $b$ and $c$ each stand alone. In particular, a finite counterexample with one class $\{\mathrm{ContCand},\mathrm{ContCand}^\prime\}$ and two unequal declared completion labels shows why class cardinality alone cannot establish representative-independent completion. The final closure in the diagram, $\mathrm{PathClosure}_c$, occupies the $\mathrm{PathClosure}_c$ slot in (8.5), after transport and re-resolution. Following an admitted update, the decorated context and appended History determine newly recomputed availability. The source supplies no numerical nucleation rate or energy drive through this factorization. <span class="figure-conditions">Conditions: The named candidate labels are a declared finite illustration; Distinct completion labels in the verification counterexample are not native physical outputs.</span> <span class="figure-status">Source-exact partial factorization and quotient gate with a finite counterexample.</span> <a class="figure-section" href="#section-8-2">§8.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0002 -->



<!-- ATLAS-BEGIN AERA-V08-0022 -->
<figure class="atlas-figure" id="figure-8-3" data-atlas-id="AERA-V08-0022">
<img src="../assets/derived/78217634e73fecda48afdd3429d615158c142772be83d559e1f88c36c71b93a9.svg" style="width:100%" alt="History changes context; portals remain partial" />
<figcaption><strong>Figure 8.3. History changes context; portals remain partial.</strong> The left example declares decorated states (x,h) with a scalar readout x and finite History word h. T<sub>u</sub> adds one and appends u, while T<sub>v</sub> adds two and appends v. Both orders are admitted in this example and yield x=3, so the fixed additive readout commutes, while histories uv and vu differ. Native order dependence needs this retained context or another changed native datum; scalar addition alone cannot establish it. The right display chooses three closed disks $E_0,E_1,E_2$ in an illustrative plane and marks single boundary pairs $P_{01}=\{(p_0,p_1)\}$, $P_{12}=\{(p_1,p_2)\}$. Because the same $p_1$ is output and input, composition has the one admitted pair $(p_0,p_2)$. Every other boundary point is outside these declared relation domains. For each displayed realized domain, the boundary equals the boundary of its complement in the same ambient address space. The display illustrates partial composability without supplying a physical transport kernel, identifying the Void with a structured quantum vacuum, or turning native coexistence into Hilbert superposition. <span class="figure-conditions">Conditions: The scalar increments, words, three disks and marked point pairs are declared examples; No further history-dependent availability rule is assumed; the figure shows the context that must be retained; The disk geometry is not assigned as native portal topology.</span> <span class="figure-status">Calculated decorated-state ordering and single-pair partial-relation composition.</span> <a class="figure-section" href="#section-8-2">§8.2</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0022 -->

## 8.3 Effective bubble energy and the shell threshold {#section-8-3}

In the continuum example $R$ is a bubble radius, $\sigma_{\mathrm{ER}}$ is a positive energy per area and $\Delta\epsilon$ is the signed energy change per volume. The model takes that change to be negative.

The preserved historical bubble model is

$$\begin{equation}
 E(R)=4\pi\sigma_{\mathrm{ER}}R^2+
             \frac{4\pi}{3}\Delta\epsilon R^3,
 \qquad \sigma_{\mathrm{ER}}>0,\quad\Delta\epsilon<0.
\end{equation} \tag{8.7}$$

Differentiation gives

$$\begin{equation}
 E'(R)=4\pi R(2\sigma_{\mathrm{ER}}+\Delta\epsilon R),\qquad
 R_*=-\frac{2\sigma_{\mathrm{ER}}}{\Delta\epsilon},\qquad
 E''(R_*)=-8\pi\sigma_{\mathrm{ER}}<0.
\end{equation} \tag{8.8}$$

Thus the nonzero stationary radius is an energy barrier, with $E(R_*)=16\pi\sigma_{\mathrm{ER}}^3/(3\Delta\epsilon^2)$. For $R>R_*$ increasing radius lowers this effective energy, but this is not a complete dynamical nucleation trajectory or a White-Core identity. The surface/volume energy densities and the continuum approximation must be admitted separately.

The positive reference scale $a_N=\mathrm{RefScale}$ fixes the unit of shell size. The elasticity coefficient $K_{\mathrm{eff}}=\mathrm{ShellElast}_{\mathrm{eff}}$ has units of binding density times scale.

The historical elastic shell diagnostic is

$$\begin{equation}
 \rho_{\mathrm{bind}}(a)=\mathrm{ShellElast}_{\mathrm{eff}}
                  \frac{(a-\mathrm{RefScale})^2}{a^3},\qquad \mathrm{ShellElast}_{\mathrm{eff}}>0,
 \quad \mathrm{RefScale}>0.
\end{equation} \tag{8.9}$$

The ratio $x=\mathrm{ShellRatio}$ measures size in units of $\mathrm{RefScale}$. The dimensionless threshold $q_{\mathrm{sh}}=\mathrm{ShellLimit}_{\mathrm{sh}}$ measures $\rho_{\mathrm{thr}}$ in units of $\mathrm{ShellElast}_{\mathrm{eff}}/\mathrm{RefScale}$.

We display the shell reference as $\mathrm{RefScale}$, retaining its inverse mapping to the older $a_0$; it is not necessarily today's normalization. The later symbolic source uses a separate threshold $\rho_{\mathrm{thr}}$. Equating it with a cosmological dark-energy density is an additional correspondence, not a consequence of the word binding. With

$$\begin{equation}
 \mathrm{ShellRatio}=a/\mathrm{RefScale},\qquad \mathrm{ShellLimit}_{\mathrm{sh}}=
          \frac{\rho_{\mathrm{thr}}\mathrm{RefScale}}{\mathrm{ShellElast}_{\mathrm{eff}}},\qquad
 f(\mathrm{ShellRatio})=\frac{(\mathrm{ShellRatio}-1)^2}{\mathrm{ShellRatio}^3},
\end{equation} \tag{8.10}$$

the threshold is $f(\mathrm{ShellRatio})=\mathrm{ShellLimit}_{\mathrm{sh}}$. The subscript distinguishes this dimensionless threshold from cosmological deceleration.

**Proposition.**

On $\mathrm{ShellRatio}\ge1$, $f$ has maximum $4/27$ at $\mathrm{ShellRatio}=3$. If $0<\mathrm{ShellLimit}_{\mathrm{sh}}<4/27$, there is exactly one root $x_-\in(1,3)$ and one root $x_+>3$. The strict support condition $f(\mathrm{ShellRatio})>\mathrm{ShellLimit}_{\mathrm{sh}}$ holds between these two roots.

**Proof.**

The polynomial identity

$$\begin{equation}
 4\mathrm{ShellRatio}^3-27(\mathrm{ShellRatio}-1)^2=(\mathrm{ShellRatio}-3)^2(4\mathrm{ShellRatio}-3)
\end{equation} \tag{8.11}$$

proves $f(\mathrm{ShellRatio})\le4/27$ on $\mathrm{ShellRatio}\ge1$, with equality only at $3$. Furthermore

$$\begin{equation}
 f'(\mathrm{ShellRatio})=\frac{(\mathrm{ShellRatio}-1)(3-\mathrm{ShellRatio})}{\mathrm{ShellRatio}^4}.
\end{equation} \tag{8.12}$$

The function increases strictly from zero to $4/27$ on $(1,3)$ and decreases strictly to zero on $(3,\infty)$. Continuity and strict monotonicity prove existence and uniqueness on both branches and the stated sign of the support inequality. ◻

At equality $\mathrm{ShellLimit}_{\mathrm{sh}}=4/27$ there is only a tangency and no strict stable interval; above it there is no support interval in this model. At zero threshold the positive late root moves to infinity rather than giving a finite positive-density failure. For large $\mathrm{ShellRatio}$,

$$\begin{equation}
 f(\mathrm{ShellRatio})=\frac1{\mathrm{ShellRatio}}-\frac2{\mathrm{ShellRatio}^2}+\frac1{\mathrm{ShellRatio}^3},\qquad
 \rho_{\mathrm{bind}}(a)\sim\frac{\mathrm{ShellElast}_{\mathrm{eff}}}{a}.
\end{equation} \tag{8.13}$$

Hence the older power law $\rho_{\mathrm{bind},0}(\mathrm{RefScale}/a)^\gamma$ agrees asymptotically for $\gamma=1$ and $\rho_{\mathrm{bind},0}=\mathrm{ShellElast}_{\mathrm{eff}}/\mathrm{RefScale}$. It is not identical near formation, where the elastic expression vanishes.

For positive reference and limiting bead spacings in the same units, the independent spacing criterion is

$$\begin{equation}
 a_{\mathrm{spacing}}=\mathrm{RefScale}\frac{\ell_{\max}}{\ell_0} .
\end{equation} \tag{8.14}$$

The failure scale $a_f=\mathrm{ShellBreak}_f$ is the earlier of the two candidate limits, subject to the displayed present-day bound.

If each criterion is independently sufficient and the present state is on the coherent support branch, the first admissible late crossing is

$$\begin{equation}
 \mathrm{ShellBreak}_f=\min(\mathrm{RefScale}x_+,a_{\mathrm{spacing}}),\qquad \mathrm{ShellBreak}_f>a_{\mathrm{today}}.
\end{equation} \tag{8.15}$$

Only thresholds reached from the coherent side enter that minimum. An early root $x_-$ is not automatically dissolution. A parameter choice placing the first failure before today is incompatible with the assumed present coherent shell, not a prediction that its failure has already been observed.

Take the threshold rate and the density width to be positive. At the density threshold the dissolution rate is $\Gamma_0$. The width $\mathrm{DissDensity}_\rho$ puts the density difference in dimensionless form.

The historical smooth rate

$$\begin{equation}
 \Gamma_{\mathrm{diss}}(a)=\Gamma_0
       \exp\left[-\frac{\rho_{\mathrm{bind}}(a)-\rho_{\mathrm{thr}}}
                        {\mathrm{DissDensity}_\rho}\right]
\end{equation} \tag{8.16}$$

does not vanish below threshold. A sharp gate multiplying it would be a new model assumption. The exponential needs like dimensions in its numerator and $\mathrm{DissDensity}_\rho$, and this source does not calibrate its physical rate. A field-matching witness $\Phi_i^+-\Phi_i^-=\alpha_i K\Phi_i^{\mathrm{coll}}$ likewise needs its source's extrinsic-curvature convention, hypersurface and conditions; it is not a supplied universal junction for the dissolution event.



ERTension is the ER bubble’s surface energy per unit area.

<!-- ATLAS-BEGIN AERA-V08-0003 -->
<figure class="atlas-figure" id="figure-8-4" data-atlas-id="AERA-V08-0003">
<img src="../assets/derived/2b5501c00267a353d60366305f02aa9a1161e3b2e0caab50f7d2e71435fcd04b.svg" style="width:100%" alt="The nonzero bubble radius is an energy barrier" />
<figcaption><strong>Figure 8.4. The nonzero bubble radius is an energy barrier.</strong> For E(R)=4 π ERTension R<sup>2</sup>+(4 π/3) Δε R<sup>3</sup>, ERTension&gt;0 and Δε&lt;0, the nonzero stationary point is R<sub>*</sub>=-2 ERTension/Δε and E(R<sub>*</sub>)=16 π ERTension<sup>3</sup>/(3 (Δε)<sup>2</sup>). Its second derivative is -8 π ERTension&lt;0, so it is a barrier rather than a stable minimum. Normalization by R<sub>*</sub> and E<sub>*</sub> yields e(r)=3r<sup>2</sup>-2r<sup>3</sup> exactly. The three spheres have radii 0.65, 1 and 1.5 times R<sub>*</sub> on a shared scale and are independent static comparisons; they are not a dynamical history. The curve crosses zero at 1.5 R<sub>*</sub> and decreases after the barrier. Neither that decrease nor the spherical embedding supplies a complete nucleation law or a White-Core identity. The surface and volume densities and the spherical continuum approximation require their own admitted realization. <span class="figure-conditions">Conditions: The continuum energy model is the stated historical comparison; The three selected radii, positions, colors and lighting are display choices; Numerical verification uses ERTension=1.7 and Δε=-0.9 in abstract compatible units.</span> <span class="figure-status">Calculated exact normalized effective energy with spherical comparison geometry.</span> <a class="figure-section" href="#section-8-3">§8.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0003 -->



<!-- ATLAS-BEGIN AERA-V08-0023 -->
<figure class="atlas-figure" id="figure-8-5" data-atlas-id="AERA-V08-0023">
<img src="../assets/derived/10ddd42f16367bb1c64cbbf9dd84a3b692837501beee1d32482df558eb26be06.svg" style="width:100%" alt="The shell threshold has two admitted branches" />
<figcaption><strong>Figure 8.5. The shell threshold has two admitted branches.</strong> For the source elastic diagnostic ρ<sub>bind</sub>=K<sub>eff</sub>(a-a<sub>N</sub>)<sup>2</sup>/a<sup>3</sup>, set x=a/a<sub>N</sub> and q<sub>sh</sub>=ρ<sub>thr</sub> a<sub>N</sub>/K<sub>eff</sub>. On the admitted domain x≥1, f=(x-1)<sup>2</sup>/x<sup>3</sup> has maximum 4/27 at x=3. The derivative and polynomial identity (8.11) establish monotonicity on either side and the global bound. For 0&lt;q<sub>sh</sub>&lt;4/27 there is one root x<sub>−</sub> in (1,3), one root x<sub>+</sub>&gt;3 and strict support f&gt;q<sub>sh</sub> only between them. The left plot chooses q<sub>sh</sub>=0.08; the right computes both admitted branches as q<sub>sh</sub> varies. The cubic also has a root below one, which is excluded by the source domain. At q<sub>sh</sub>=4/27 there is tangency but no strict support interval, and above it no such interval exists. As q<sub>sh</sub> tends to zero the late root tends to infinity. The late expansion f=1/x-2/x<sup>2</sup>+1/x<sup>3</sup> gives ρ<sub>bind</sub> asymptotic to K<sub>eff</sub>/a, but that power law does not describe formation at x=1, where the elastic expression vanishes. The shell threshold has not been identified with cosmological dark-energy density. <span class="figure-conditions">Conditions: The threshold 0.08 is a chosen dimensionless illustration; the branch scan spans 0.02 to 4/27; All plotted roots are restricted to x≥1; K<sub>eff</sub>, a<sub>N</sub> and ρ<sub>thr</sub> retain their independent source meanings.</span> <span class="figure-status">Calculated elastic support curve and two admissible root branches.</span> <a class="figure-section" href="#section-8-3">§8.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0023 -->



<!-- ATLAS-BEGIN AERA-V08-0024 -->
<figure class="atlas-figure" id="figure-8-6" data-atlas-id="AERA-V08-0024">
<img src="../assets/derived/72d6ce108b470dbdfa3beadcbd715c13c7eb4c8f2a732f8a39fb92e1639f31ce.svg" style="width:100%" alt="The first reached late criterion ends support" />
<figcaption><strong>Figure 8.6. The first reached late criterion ends support.</strong> For the declared illustrative values a<sub>N</sub>=0.01 and q<sub>sh</sub>=0.005, the admitted elastic roots are x<sub>−</sub>=1.079284627313 and x<sub>+</sub>=197.984744623037, giving a late density crossing at a=1.979847446230. With today normalized to a=1, f(100)=0.009801&gt;q<sub>sh</sub> so the present state lies on the supported branch. Choose the independent spacing ratio ell<sub>max</sub>/ell<sub>0</sub>=160, hence a<sub>spacing</sub>=1.6. If each criterion is independently sufficient and reached from the coherent side, the first endpoint is min(a<sub>N</sub> x<sub>+</sub>,a<sub>spacing</sub>)=1.6, which is later than today. The earlier density root is an entry boundary, not dissolution. A choice that failed before today would contradict assumed present coherence rather than demonstrate an observed failure. The right panel plots the source smooth rate against the dimensionless density gap d=(ρ<sub>bind</sub>-ρ<sub>thr</sub>)a<sub>N</sub>/K<sub>eff</sub>, with s=σ<sub>ρ</sub> a<sub>N</sub>/K<sub>eff</sub>=0.02 and $\Gamma_0$&gt;0. Γ/$\Gamma_0$=exp(-d/s) is positive on both sides and equals one at the threshold; adding a sharp gate would change the model. No physical time scale, rate calibration or universal dissolution junction is inferred. <span class="figure-conditions">Conditions: a<sub>N</sub>=0.01, q<sub>sh</sub>=0.005, today a=1 and ell<sub>max</sub>/ell<sub>0</sub>=160 are declared dimensionless example choices; Both failure criteria are assumed independently sufficient and the current state is on the coherent support branch; The plotted rate uses positive $\Gamma_0$ and s=0.02; rate normalization is not a physical calibration.</span> <span class="figure-status">Calculated independently sufficient late criteria and positive exponential rate.</span> <a class="figure-section" href="#section-8-3">§8.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0024 -->

## 8.4 The effective stress tensor and exclusive vacuum placement {#section-8-4}

Use $(-+++)$ signature, physical energy density $\epsilon$ in joules per cubic metre, pressure $p$ in pascals, and $u^\mu u_\mu=-c^2$. An isotropic effective source is

$$\begin{equation}
 T^A_{\mu\nu}=\frac{\epsilon_A+p_A}{c^2}u_\mu u_\nu
                                      +p_Ag_{\mu\nu}.
\end{equation} \tag{8.17}$$

For constant density $\epsilon_A=\epsilon_*>0$ and $p_A=-\epsilon_*$,

$$\begin{equation}
 T^A_{\mu\nu}=-\epsilon_*g_{\mu\nu},\qquad
 \nabla^\mu T^A_{\mu\nu}=0,
 \qquad \Lambda=\frac{8\pi G_N\epsilon_*}{c^4}.
\end{equation} \tag{8.18}$$

Conservation follows directly from constant density and metric compatibility. No native chirality-to-$\epsilon_*$ calculation has been used in this argument.

The supplied Genesis--GR correspondence has native equation

$$\begin{equation}
 \mathfrak E_G+\mathrm{GenCosm}\mathfrak g_G
       =\kappa_G\mathfrak T_G,
\end{equation} \tag{8.19}$$

and its admitted readout sends the geometric/source quantities to $G_{\mu\nu},g_{\mu\nu},T_{\mu\nu}$, with $\rho_G(\kappa_G)=8\pi G_N/c^4$. The full witnessed-transfer source construction and its typed correspondence are given in Sections 2.28 and 2.86; its existence does not select a unique dark-energy-specific source. There are two equivalent readable placements:

$$\begin{align}
 G_{\mu\nu}+\Lambda g_{\mu\nu}
   &=\frac{8\pi G_N}{c^4}T^{\mathrm{ordinary}}_{\mu\nu},
   \\
 G_{\mu\nu}
   &=\frac{8\pi G_N}{c^4}
       (T^{\mathrm{ordinary}}_{\mu\nu}-\epsilon_*g_{\mu\nu}).
\end{align} \tag{8.20}$$

Moving the vacuum term across the equality proves equivalence. Keeping both copies without subtraction doubles the same contribution and is not this model. On the native side, the second placement additionally requires an admitted preimage of the vacuum tensor. For a linear readout, two such preimages differ by a readout-kernel element. Existence, native selection and uniqueness of that lift are not supplied merely by the readable identity. This limitation does not reopen the current general sector stress construction.



<!-- ATLAS-BEGIN AERA-V08-0004 -->
<figure class="atlas-figure" id="figure-8-7" data-atlas-id="AERA-V08-0004">
<img src="../assets/derived/74f8f3c8608a36768faf1522c7abaa3662ddd7fe904ba4dbfa685604e868838a.svg" style="width:100%" alt="One vacuum contribution, two equivalent placements" />
<figcaption><strong>Figure 8.7. One vacuum contribution, two equivalent placements.</strong> For the source convention (-,+,+,+), a comoving orthonormal observer measures positive constant energy density ε<sub>*</sub> and equal pressures p=-ε<sub>*</sub>. The displayed covariant tensor is divided by ε<sub>*</sub> and uses a normalized orthonormal temporal coordinate; it is diag(1,-1,-1,-1). Metric compatibility gives covariant conservation for constant ε<sub>*</sub>. The two Einstein readout equations are algebraically equivalent with κ=8 π G<sub>N</sub>/c<sup>4</sup> and Λ=κ ε<sub>*</sub>: the vacuum term is placed on one side only. T<sub>ord</sub> denotes the remaining ordinary source. This identity does not assert a unique native preimage or select a microscopic dark-energy source. The separate preimage issue is shown in Figure 8.8. <span class="figure-conditions">Conditions: Physical ε<sub>*</sub> is energy per volume and p has the same units; Constant positive ε<sub>*</sub>, metric compatibility, and signature (-,+,+,+); The covariant matrix is normalized by ε<sub>*</sub> in an orthonormal frame; The cosmological term is included exactly once.</span> <span class="figure-status">Source-exact stress algebra and equivalent vacuum placement.</span> <a class="figure-section" href="#section-8-4">§8.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0004 -->



<!-- ATLAS-BEGIN AERA-V08-0028 -->
<figure class="atlas-figure" id="figure-8-8" data-atlas-id="AERA-V08-0028">
<img src="../assets/derived/9fee99e03d7d0bfeab88ef6864ae54809abdc887427a447d9477e6ad0384bb6f.svg" style="width:100%" alt="A linear readout can admit many native preimages" />
<figcaption><strong>Figure 8.8. A linear readout can admit many native preimages.</strong> The prose following the vacuum-placement identity states that, for a linear readout, two admitted preimages of the same vacuum tensor differ by a kernel element. The comparison map $L\colon\mathbb{R}^3\to\mathbb{R}^2$, L(u,v,z)=(u,v), makes this conditional statement visible. The readable target τ=(0.6,0.4) has the affine fiber {(0.6,0.4,z)}. Two marked points $x_{1}$=(0.6,0.4,-0.6) and $x_{2}$=(0.6,0.4,0.9) have the same image, and their difference is (0,0,1.5) in ker L. The dashed source line is the kernel through the origin; the solid parallel line is the target fiber. This geometric illustration neither establishes that an actual native vacuum preimage exists nor supplies a selection rule. It does not replace the general native stress construction already supplied elsewhere in the paper. <span class="figure-conditions">Conditions: Readout linearity is a conditional hypothesis, not a universal assertion about every native interface; The comparison map is L(u,v,z)=(u,v); τ=(0.6,0.4); Two displayed preimages have z=-0.6 and z=0.9; The dimensions and coordinates are explanatory comparison geometry.</span> <span class="figure-status">Exact linear-algebra fact illustrated by a declared map.</span> <a class="figure-section" href="#section-8-4">§8.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0028 -->

## 8.5 Volume energy, pressure and a non-identification theorem {#section-8-5}

Let a coherent flat FLRW cell have physical volume $V(a)=V_0a^3$, $V_0>0$, and effective physical energy $E_A(V)$. In an admitted reversible quasistatic homogeneous variation holding other relevant data fixed,

$$\begin{equation}
 \epsilon_A=E_A/V,\qquad p_A=-\frac{dE_A}{dV},\qquad
 p_A[V_i,V_j]=-\frac{E_A(V_j)-E_A(V_i)}{V_j-V_i}.
\end{equation} \tag{8.21}$$

For the volume-extensive law $E_A(V)=\epsilon_*V$, both the derivative and every nondegenerate finite difference give $p_A=-\epsilon_*$. Thus $w_A=p_A/\epsilon_A=-1$ follows exactly from this chosen volume law, not from persistence alone.

**Proposition.**

If instead $E_A(V)=E_0$ is fixed, its pressure is zero and its density scales as $a^{-3}$. More generally,

$$\begin{equation}
 E_A(V)=E_0(V/V_0)^\alpha
 \quad\Longrightarrow\quad
 p_A=-\alpha\epsilon_A,\qquad
 \epsilon_A\propto a^{3(\alpha-1)}.
\end{equation} \tag{8.22}$$

**Proof.**

The derivative is $dE_A/dV=\alpha E_A/V$; inserting the definitions gives both identities. With $\alpha=0$ this is dust-like dilution, while $\alpha=1$ is constant vacuum density. ◻

The name $\operatorname{PersLevel}$ in the history balance refers to a scalar reading. The difference compares end and start along an admitted transition, and division by $\mathrm{MinPers}$ fixes the native normalization.

A conserved transfer budget cannot therefore be equated to the volume-extensive vacuum energy without additional exchange and accounting data. The native history quantity $\mathrm{HistIncrement}=\Delta\operatorname{PersLevel}/\mathrm{MinPers}$ is separately signed and dimensioned in its native convention. A physical conversion $E_{\mathrm{read}}=J_P \mathrm{HistIncrement}$ requires a calibrated energy scale and an extensive local allocation; neither is inferred here.

For a positive differentiable separately conserved homogeneous density, the first line below holds in time. The second line uses a positive scale factor with nonzero expansion rate, since $d\ln a/dt=\mathrm{ExpRate}$. At an isolated turning point the second line extends by continuity if the density and pressure are continuous and both branch limits exist and agree. On a static interval the first line only fixes the density to be constant and does not determine the pressure.

$$\begin{align}
 \dot\epsilon_A+3\mathrm{ExpRate}(\epsilon_A+p_A)&=0,\\
 p_A(a)&=-\epsilon_A-\frac13\frac{d\epsilon_A}{d\ln a},&
 w_A(a)&=-1-\frac13\frac{d\ln\epsilon_A}{d\ln a}.
\end{align} \tag{8.23}$$

A finite logarithmic comparison is

$$\begin{equation}
 w_{\mathrm{eff}}(a_i,a_j)
 =-1-\frac{\ln[\epsilon_A(a_j)/\epsilon_A(a_i)]}
              {3\ln(a_j/a_i)}.
\end{equation} \tag{8.24}$$

It is an interval-averaged diagnostic on distinct positive scales, not a new native force law. Interactions require exchange terms and change the separate-sector inference.



<!-- ATLAS-BEGIN AERA-V08-0005 -->
<figure class="atlas-figure" id="figure-8-9" data-atlas-id="AERA-V08-0005">
<img src="../assets/derived/2c58f141f8434d00d034ac35a872d9e683a5099106528f078bbce77606dcf67e.svg" style="width:100%" alt="The volume law determines pressure and dilution" />
<figcaption><strong>Figure 8.9. The volume law determines pressure and dilution.</strong> The energy surface is the declared comparison family E/$E_{0}$=(V/$V_{0}$)<sup>α</sup> with $E_{0}$=$V_{0}$=1, V/$V_{0}$ in [0.35,3] and α in [0,1.2]. Highlighted slices α=0,0.5,1 connect to densities normalized at a=1 in a homogeneous cell V=$V_{0}$ a<sup>3</sup>. Under the source reversible quasistatic derivative convention, p=-dE/dV=-α ε and w=p/ε=-α. A fixed total energy therefore gives dustlike a<sup>−3</sup> dilution and p=0; a volume-extensive energy gives constant density and p=-ε. A conserved transfer budget is not identified with the latter without additional accounting. The curves are consequences of a declared volume law; they do not select a microscopic origin or a native constitutive law. <span class="figure-conditions">Conditions: V(a)=$V_{0}$ a<sup>3</sup> with a=1 at the comparison reference; $E_{0}$=$V_{0}$=1 in comparison units; highlighted α=0,0.5,1; Reversible quasistatic homogeneous variation holds the remaining data fixed; No inter-sector exchange term is imposed on this family.</span> <span class="figure-status">Calculated declared family with exact source pressure and continuity relations.</span> <a class="figure-section" href="#section-8-5">§8.5</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0005 -->

## 8.6 The conditional expansion law and parameter identifiability {#section-8-6}

In the flat model, VolFrac gives the fraction left for the volume law after matter and radiation are accounted for.

With $a_{\mathrm{today}}=1$, separate radiation and dust, a flat Einstein readout and the power-law volume family, the exact effective background is

$$\begin{equation}
 \frac{\mathrm{ExpRate}_A(z)^2}{H_0^2}=
 \Omega_r(1+z)^4+\Omega_m(1+z)^3+
 \mathrm{VolFrac}_A(1+z)^{3(1-\alpha)},\qquad
 \mathrm{VolFrac}_A=1-\Omega_r-\Omega_m .
\end{equation} \tag{8.25}$$

For $\alpha=1$ this is exactly the flat constant-vacuum background, inherited by construction. It is not an independent prediction of the source density or a fit. The coherent domain ends at the admissible $a_f$; $z_f=1/a_f-1$ denotes the corresponding model endpoint. An effective-domain termination does not predict a distributional stress jump or a smooth junction. Neither should be extrapolated without a matching construction.

On the expanding constant-vacuum branch, take a positive reference expansion rate and dimensionless radiation, dust, vacuum and reference coefficients. For the selected native configuration the macroscopic White readout $\mathrm{MacroSelect}_{\mathrm{sel}}$ is defined by

$$\begin{equation}
 \mathrm{MacroSelect}_{\mathrm{sel}}=\mathcal W(\Psi_N),\qquad
 C_{\mathrm{DE}}=\mathrm{MacroSelect}_{\mathrm{sel}}C_{\mathrm{ref}},\qquad
 \mathrm{ExpRate}(a)^2=H_{\mathrm{ref}}^2
       (C_ra^{-4}+C_ma^{-3}+C_{\mathrm{DE}}).
\end{equation} \tag{8.26}$$

HistClose acts on the historical weighted sum of depth-dependent Resolution, Bandwidth and occupancy data to give a candidate persistence closure state.

Its organizational precursor is separately defined by

$$\begin{equation}
 G_{\mathrm{org}}=\sum_{d=0}^{D}\mathrm{CloseRes}_d\mathrm{CloseBand}_d\mathrm{CloseOcc}_d,\qquad
 \mathrm{CloseState}_c=\mathrm{HistClose}(G_{\mathrm{org}}),\qquad \mathrm{ClosureShell}_s=\mathrm{CloseState}_c\otimes C.
\end{equation} \tag{8.27}$$

It does not by itself type the closure, numerical coherence threshold or the tensor coupling to the later binding law. $\mathrm{MacroSelect}_{\mathrm{sel}}$ is a macroscopic selection, not an inversion recovering each unknown neon configuration or a literal optical color.

On the displayed uncoupled coherent branch, the calibration symbol $W_{\mathrm{sel}}$ denotes the selector $\mathrm{MacroSelect}_{\mathrm{sel}}$ in (8.26). For nonzero admissible weight scale factor $\mathrm{WeightScale}$, the transformation

$$\begin{equation}
 (\mathrm{MacroSelect}_{\mathrm{sel}},C_{\mathrm{ref}})
 \longmapsto(\mathrm{WeightScale}\,\mathrm{MacroSelect}_{\mathrm{sel}},C_{\mathrm{ref}}/\mathrm{WeightScale})
\end{equation} \tag{8.28}$$

leaves their product and the complete displayed expansion unchanged. No number of digits in a background scan breaks this exact degeneracy. Hold the expansion coefficients fixed and choose $a$ in the common interior of the coherent domains being compared. The uncoupled expansion law (8.26) then gives

$$\begin{equation}
 \frac{\partial \mathrm{ExpRate}}{\partial q_{\mathrm{sh}}}=0,
 \qquad\frac{\partial \mathrm{ExpRate}}{\partial a_N}=0.
\end{equation} \tag{8.29}$$

The endpoint $a_f$ in (8.15) can still move as the shell parameters vary. Past $\mathrm{ExpRate}(z)$ alone therefore does not identify these parameters. The elapsed coherent time is

$$\begin{equation}
 t(a)-t(a_i)=\int_{a_i}^{a}\frac{du}{u\mathrm{ExpRate}(u)}.
\end{equation} \tag{8.30}$$

If $\mathrm{ExpRate}(u)\ge H_{\min}>0$ on the finite interval $[a_{\mathrm{today}},a_f]$, the time to the boundary is at most $H_{\min}^{-1}\ln(a_f/a_{\mathrm{today}})$ and hence finite. A finite threshold without such an evolution bound does not prove a finite proper time. The FLRW singular limit at $a=0$ is not a native nucleation solution.



<!-- ATLAS-BEGIN AERA-V08-0006 -->
<figure class="atlas-figure" id="figure-8-10" data-atlas-id="AERA-V08-0006">
<img src="../assets/derived/505900c5258e58eb3464f9b607f4c946ccffd86810f36a95eb22e535693c61b1.svg" style="width:100%" alt="Expansion remains conditional on the coherent domain" />
<figcaption><strong>Figure 8.10. Expansion remains conditional on the coherent domain.</strong> On a flat coherent Einstein–FLRW branch, choose Ω<sub>r</sub>=0.00009, Ω<sub>m</sub>=0.31 and VolFrac<sub>A</sub>=0.68991 with a<sub>today</sub>=1. The three lines evaluate the supplied power-law family at α=0.7,1,1.2. They are declared comparisons, not fits. The independently assigned coherent endpoint a<sub>f</sub>=2.4 truncates every plotted branch. No post-boundary law is drawn. For α=1, ExpRate(a<sub>f</sub>)/$H_{0}$=0.844000877, so the boundary does not force ExpRate=0 or an expansion turnaround. The right panel integrates $H_{0}$ Δ t from a=1 and obtains 0.982526008. Since ExpRate decreases to the positive H<sub>min</sub>=ExpRate(a<sub>f</sub>) on this interval, the source bound $H_{0}$ Δ t ≤ ln(a<sub>f</sub>)/(H<sub>min</sub>/$H_{0}$) gives 1.037284155. The finite-time conclusion uses this positive lower bound, rather than a finite scale-factor cutoff alone. The α=1 background is the constant-vacuum correspondence by construction, with vacuum counted once. Native shell parameters are not fitted from these ExpRate(a) curves. <span class="figure-conditions">Conditions: Flat Einstein–FLRW readout, separately conserved radiation, dust and volume-law sector; Ω<sub>r</sub>=0.00009, Ω<sub>m</sub>=0.31, VolFrac<sub>A</sub>=0.68991; α=0.7,1,1.2; a<sub>today</sub>=1 and independently declared a<sub>f</sub>=2.4; Only α=1 is used for the elapsed-time calculation; no post-boundary extension is asserted.</span> <span class="figure-status">Calculated declared conditional backgrounds and proper-time integral.</span> <a class="figure-section" href="#section-8-6">§8.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0006 -->



<!-- ATLAS-BEGIN AERA-V08-0029 -->
<figure class="atlas-figure" id="figure-8-11" data-atlas-id="AERA-V08-0029">
<img src="../assets/derived/1ea340c66110ed454e3fb71c53f58df0004c63f9a24a7d32b785684ef64d8e9d.svg" style="width:100%" alt="Background expansion determines a product" />
<figcaption><strong>Figure 8.11. Background expansion determines a product.</strong> Here W<sub>sel</sub> denotes the selector in (8.26). In the displayed uncoupled coherent-branch law ExpRate(a)<sup>2</sup>/H<sub>ref</sub><sup>2</sup>=C<sub>r</sub> a<sup>−4</sup>+C<sub>m</sub> a<sup>−3</sup>+W<sub>sel</sub> C<sub>ref</sub>, all background dependence on W<sub>sel</sub> and C<sub>ref</sub> is through their product. The declared comparison values C<sub>r</sub>=0.0001, C<sub>m</sub>=0.3 and C<sub>DE</sub>=0.6 are not the Frozen Calibration 2.1 tuple. The source-space surface evaluates ExpRate(1)/H<sub>ref</sub>; its red level curve is W<sub>sel</sub> C<sub>ref</sub>=0.6. Three pairs (0.3,2), (0.4,1.5) and (0.6,1) map to the same curve ExpRate(a) for all plotted a, not merely at a=1. They are related by reciprocal positive rescalings within the declared domain. The parameter Jacobian has rank one along this two-parameter family. Equation (8.29) separately states zero sensitivity to the uncoupled shell parameters q<sub>sh</sub> and a<sub>N</sub>. Neither more background digits nor a finer scan selects the two factors or determines the shell endpoint without additional coupling or information. <span class="figure-conditions">Conditions: Uncoupled coherent-branch background with C<sub>DE</sub>=W<sub>sel</sub> C<sub>ref</sub>; Declared C<sub>r</sub>=0.0001, C<sub>m</sub>=0.3, C<sub>DE</sub>=0.6; these are not fitted source coefficients; Displayed pairs (W<sub>sel</sub>,C<sub>ref</sub>)=(0.3,2),(0.4,1.5),(0.6,1); Positive rescalings remain in the displayed comparison domain; no independent endpoint coupling is imposed.</span> <span class="figure-status">Source-exact rescaling invariance evaluated on declared parameters.</span> <a class="figure-section" href="#section-8-6">§8.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0029 -->

### 8.7 Frozen Calibration 2.1 is a calibration, not a prediction {#section-8-7}

The later numerical baseline uses $W_{\mathrm{sel}}$ for the factor in (8.26). Its fitted tuple is

$$\begin{align}
 W_{\mathrm{sel}}&=0.5389276,&
 H_{\mathrm{ref}}&=73\ \mathrm{km\,s^{-1}\,Mpc^{-1}},\\
 C_r&=0.0000783820114168425,& C_m&=0.2678818747,\\
 C_{\mathrm{DE}}&=0.5844998671,&
 C_{\mathrm{ref}}&=C_{\mathrm{DE}}/W_{\mathrm{sel}} .
\end{align} \tag{8.31}$$

The coefficients were rounded from a solution calibrated to $H_0=67.4\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $t_0=13.8$ Gyr. Those two targets are not withheld predictions. In particular $H_0=H_{\mathrm{ref}}\sqrt{C_r+C_m+C_{\mathrm{DE}}}$; the coefficients are not present-day density fractions unless divided by their sum. A separate earlier calibration used $C_m=0.2677779734086515$ and $C_{\mathrm{DE}}=0.5845821504419774$ as a different fitted parameter set. Updating radiation alone shifts its earlier targets; the two calibrated parameter sets must therefore remain distinct. Shell examples such as $a_N=0.01$, $q_{\mathrm{sh}}=0.005$ remain illustrations, not fitted values. Full joint covariance-aware cosmological tests require the additional matter, radiation, sound-horizon and perturbation inputs discussed in the cosmology discussion and the scientific-verification discussion.



<!-- ATLAS-BEGIN AERA-V08-0030 -->
<figure class="atlas-figure" id="figure-8-12" data-atlas-id="AERA-V08-0030">
<img src="../assets/derived/3777ccc84c5dfaa794538973f49c2877684d328e094b9f9b2d34db2e38d90a67.svg" style="width:100%" alt="Logarithmic comparison of raw coefficients and normalized present-day fractions. The age integral and current expansion reproduce the fitted targets, without supplying an independent observational test." />
<figcaption><strong>Figure 8.12. Frozen Calibration 2.1 reproduces its fitted targets.</strong> This plate reproduces only the later Frozen Calibration 2.1 tuple in equation (8.31): W<sub>sel</sub>=0.5389276; H<sub>ref</sub>=73 km s<sup>−1</sup> Mpc<sup>−1</sup>; C<sub>r</sub>=0.0000783820114168425; C<sub>m</sub>=0.2678818747; C<sub>DE</sub>=0.5844998671; and C<sub>ref</sub>=C<sub>DE</sub>/W<sub>sel</sub>=1.08456101914246. The sum of the radiation, matter and constant-sector coefficients is 0.8524601238114169. Division by that sum gives Ω<sub>r</sub>=0.000091948009329, Ω<sub>m</sub>=0.314245637088899, Ω<sub>DE</sub>=0.685662414901772. The left axis is logarithmic so the radiation coefficient remains visible. The right panel integrates the exact displayed flat radiation+dust+constant-sector background from a=0 to today a=1, using its mathematical age convention; this singular limit is not a native nucleation solution. With 1 Mpc=3.0856775814913673e22 m and 1 Julian year=365.25 days=31557600 s, the calculation gives H<sub>0</sub>=67.39999999845 km s<sup>−1</sup> Mpc<sup>−1</sup> and t<sub>0</sub>=13.80000000022 Gyr. These reproduce the paper&#x27;s fitted targets 67.4 and 13.8 within coefficient rounding. The earlier calibration coefficients are not mixed into this calculation. This reproduction is not an independent observational prediction or a joint likelihood test. <span class="figure-conditions">Conditions: Only the later equation (8.31) coefficient tuple is used; H<sub>ref</sub>=73 km s<sup>−1</sup> Mpc<sup>−1</sup>; a<sub>today</sub>=1; H<sub>0</sub>=67.4 km s<sup>−1</sup> Mpc<sup>−1</sup> and t<sub>0</sub>=13.8 Gyr are calibration targets; 1 Mpc=3.0856775814913673e22 m; 1 Julian year=31557600 s; 1 Gyr=1e9 years; The mathematical age integral uses the supplied FLRW background down to a=0; this is not native nucleation.</span> <span class="figure-status">Reproduction of the explicitly fitted frozen calibration 2.1 baseline.</span> <a class="figure-section" href="#section-8-7">§8.7</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0030 -->

## 8.8 Causal horizons and alternative effective sectors {#section-8-8}

On an expanding FLRW branch, take the apparent radius only for positive radicand and interpret null path lengths as horizon distances where the spatial domain permits the corresponding causal boundary. The comoving Hubble scale $c/(a\mathrm{ExpRate})$, particle horizon, event horizon and apparent horizon differ:

$$\begin{align}
 \chi_p(t)&=c\int_{t_i}^{t}\frac{dt'}{a(t')},&
 \chi_e(t)&=c\int_t^{t_f}\frac{dt'}{a(t')},\\
 D_p&=a\chi_p,&D_e&=a\chi_e,&
 R_A&=\frac{c}{\sqrt{\mathrm{ExpRate}^2+kc^2/a^2}}.
\end{align} \tag{8.32}$$

The event-horizon interpretation requires the specified complete future and convergence, not merely a cut-off effective interval. A shell endpoint without an extension does not determine that future horizon. The cosmology discussion derives these expressions and the background constraint. For the expanding de Sitter solution with the equilibrium and area-law assumptions of §8.10, one obtains $T_{\mathrm{dS}}=\hbar \mathrm{ExpRate}/(2\pi k_B)$ and $S_{\mathrm{dS}}=\pi k_Bc^5/(G_N\hbar \mathrm{ExpRate}^2)$, without defining a White-State infinity measure.

For comparison, a conventional homogeneous canonical scalar in natural units has $\rho_\phi=\dot\phi^2/2+V$ and $p_\phi=\dot\phi^2/2-V$. Thus $\rho_\phi+3p_\phi
=2\dot\phi^2-2V$, and acceleration sourced by this scalar alone in Einstein gravity requires $V>\dot\phi^2$. Neither this potential nor the scalar is supplied as the microscopic native dark-energy object. A phenomenological $w(a)=w_0+w_a(1-a)$ integrates to

$$\begin{equation}
 \epsilon_A(a)=\epsilon_A(1)
 a^{-3(1+w_0+w_a)}\exp[3w_a(a-1)].
\end{equation} \tag{8.33}$$

It follows by integrating the separately conserved continuity identity; it is a fit family, not a fundamental correspondence. In the flat expanding model with the transparent propagation assumptions of §8.29, $D_L(z)=(1+z)c\int_0^z dz'/\mathrm{ExpRate}(z')$ is an observable target, whose uncertainties and likelihood must be specified before any empirical claim.



<!-- ATLAS-BEGIN AERA-V08-0007 -->
<figure class="atlas-figure" id="figure-8-13" data-atlas-id="AERA-V08-0007">
<img src="../assets/derived/7a5fd9f7507f3c4c6089bb1cf2879f85fb7ec69ec658a0f6bb8414cb7ccd2343.svg" style="width:100%" alt="Different horizons use different parts of the expansion history" />
<figcaption><strong>Figure 8.13. Different horizons use different parts of the expansion history.</strong> Declare spatially flat FLRW geometry with a(t)=t<sup>p</sup> on the full domain t&gt;0, p&gt;0, and c=1 in comparison units. The past conformal integral is finite only for 0&lt;p&lt;1, giving D<sub>p</sub>=t/(1-p). The future integral to infinity is finite only for p&gt;1, giving D<sub>e</sub>=t/(p-1). At p=1 both integrals diverge logarithmically. By contrast the instantaneous Hubble scale is t/p for every p&gt;0; in flat geometry it equals the local apparent-horizon radius. The plotted ratios remove the common time factor. Curves approaching p=1 continue to infinity outside the display range. Numerical integration independently verifies the convergent expressions. Their definitions use different geometric information even when values happen to coincide, as the particle and Hubble radii do at p=1/2. This declared complete background family is a comparison; it does not prescribe the continuation of a native coherent shell through dissolution. <span class="figure-conditions">Conditions: a(t)=t<sup>p</sup> for all t&gt;0, p&gt;0, spatial curvature k=0 and comparison units c=1; Particle horizons use the lower endpoint t=0; event horizons use the complete future to infinity; Displayed lengths are divided by t; divergent causal radii are absent rather than assigned a finite cutoff.</span> <span class="figure-status">Calculated complete flat power-law horizon family.</span> <a class="figure-section" href="#section-8-8">§8.8</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0007 -->

## 8.9 Complete conditional horizon and source calculations {#section-8-9}

Particle horizons, apparent horizons and thermodynamic horizon readouts use different geometric data. Their distinction begins with the FLRW line element in areal-coordinate form:

$$\begin{equation}
 ds^2=-c^2dt^2+a(t)^2\left(\frac{dr^2}{1-kr^2}
                         +r^2d\Omega^2\right),\qquad R=a(t)r.
\end{equation} \tag{8.34}$$

On the two-dimensional radial orbit space, $h^{tt}=-c^{-2}$ and $h^{rr}=(1-kr^2)/a^2$. Since $\partial_tR=\mathrm{ExpRate}\,R$ and $\partial_rR=a$,

$$\begin{equation}
 h^{ab}\partial_aR\partial_bR
 =1-\left(\frac{\mathrm{ExpRate}^2}{c^2}+\frac{k}{a^2}\right)R^2.
\end{equation} \tag{8.35}$$

Setting this radial null-expansion invariant to zero gives the positive apparent-horizon radius in Section 8.8, when the denominator is positive. A zero or negative denominator does not yield a finite positive radius of this form. This local condition does not require integration over the full past or future.

By contrast, introduce the radial comoving geodesic distance $\chi$ by $d\chi=dr/\sqrt{1-kr^2}$. A radial null curve then has $d\chi=\pm c\,dt/a(t)$. Integration from the past endpoint produces $\chi_p$; integration to a specified future endpoint produces $\chi_e$, when the corresponding improper integral exists. Multiplication by $a(t)$ gives proper distance on that time slice. Differentiating those products gives

$$\begin{equation}
 \dot D_p=\mathrm{ExpRate}\,D_p+c,\qquad \dot D_e=\mathrm{ExpRate}\,D_e-c.
\end{equation} \tag{8.36}$$

Thus the instantaneous length $c/\mathrm{ExpRate}$ is not generally either causal horizon. For example, if $a(t)=a_*(t/t_*)^p$ for $t>0$ and $0<p<1$, the past integral gives $D_p=ct/(1-p)$ whereas $c/\mathrm{ExpRate}=ct/p$; the future event integral to infinity diverges. Equality at a particular parameter value does not identify the definitions. These results use a complete stated scale-factor domain, not an arbitrary extension beyond Time-Shell dissolution.



<!-- ATLAS-BEGIN AERA-V08-0015 -->
<figure class="atlas-figure" id="figure-8-14" data-atlas-id="AERA-V08-0015">
<img src="../assets/derived/5204f074a49a97c453e73b3f8a4d010fb84f3292ec18f2e27cbd158527229055.svg" style="width:100%" alt="The apparent horizon is a local zero of radial geometry" />
<figcaption><strong>Figure 8.14. The apparent horizon is a local zero of radial geometry.</strong> Write H(t) = ExpRate(t) for the expansion rate. For the FLRW radial metric with h<sub>tt</sub> = −c² and h<sub>rr</sub> = a²/(1−kr²), the areal radius R = ar satisfies ∂<sub>t</sub>R = HR and ∂<sub>r</sub>R = a. Their inverse-metric contraction is I = 1 − (ExpRate²/c² + k/a²)R². For this display with ExpRate &gt; 0, define ξ = HR/c and κ<sub>c</sub> = kc²/(a² ExpRate²). The surface is I = 1 − (1 + κ<sub>c</sub>)ξ². The black zero curve gives HR<sub>A</sub>/c = 1/√(1 + κ<sub>c</sub>). A finite positive root exists precisely when κ<sub>c</sub> &gt; −1. At equality the invariant is one for every finite radius, while below it the invariant is positive and increasing. At κ<sub>c</sub> = 0 the local radius equals c/ExpRate. The calculation is local and uses neither a past nor a future null integral; it therefore does not determine a particle or event horizon. Positive-curvature cases are interpreted within the admitted radial coordinate chart. The parameter surface is not an embedding of physical space and no Einstein source solution is inferred from it. <span class="figure-conditions">Conditions: FLRW radial chart with 1 − kr² &gt; 0 and ExpRate&gt;0; κ<sub>c</sub> is defined only as a figure-local dimensionless curvature; The positive root is used only when ExpRate² + kc²/a² &gt; 0; No source stress, causal horizon or native continuation is inferred from the local geometric criterion.</span> <span class="figure-status">Calculated exact local radial FLRW invariant.</span> <a class="figure-section" href="#section-8-9">§8.9</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0015 -->

### 8.10 De Sitter regularity and the conditional thermal readout {#section-8-10}

For exact de Sitter geometry with constant $\mathrm{ExpRate}>0$, the static region has

$$\begin{equation}
 ds^2=-f(R)c^2dt^2+\frac{dR^2}{f(R)}+R^2d\Omega^2,
 \qquad f(R)=1-\frac{\mathrm{ExpRate}^2R^2}{c^2},\quad 0\le R<c/\mathrm{ExpRate}.
\end{equation} \tag{8.37}$$

Put $R_h=c/\mathrm{ExpRate}$ and $x=R_h-R$. Near the horizon, $f(R)=2x/R_h+O(x^2/R_h^2)$. With $\rho^2=2R_hx$ the leading radial Euclidean metric is

$$\begin{equation}
 d\rho^2+\mathrm{ExpRate}^2\rho^2dt_E^2.
\end{equation} \tag{8.38}$$

Regularity at $\rho=0$ requires the angle $\mathrm{ExpRate}\,t_E$ to have period $2\pi$. For the regular Euclidean thermal-state prescription, whose imaginary-time period is $\hbar/(k_BT)$, this yields $T=\hbar \mathrm{ExpRate}/(2\pi k_B)$. The thermodynamic step is conditional on that state/prescription; arbitrary nonequilibrium states are not determined by the coordinate chart. Using the semiclassical Einstein horizon-entropy law on the area $A_h=4\pi c^2/\mathrm{ExpRate}^2$ then gives

$$\begin{equation}
 S=\frac{k_Bc^3A_h}{4G_N\hbar}
  =\frac{\pi k_Bc^5}{G_N\hbar \mathrm{ExpRate}^2}.
\end{equation} \tag{8.39}$$

The thermodynamic readout follows with the stated area, units and equilibrium assumptions. It is not a microscopic counting theorem for native Genesis states or a definition of White-State memory.



<!-- ATLAS-BEGIN AERA-V08-0009 -->
<figure class="atlas-figure" id="figure-8-15" data-atlas-id="AERA-V08-0009">
<img src="../assets/derived/ec7ec4a989739fd027b3be8e71d7ac2c929fdd30f4faf07ea807fe8736c6818f.svg" style="width:100%" alt="A smooth Euclidean horizon cap fixes the time period" />
<figcaption><strong>Figure 8.15. A smooth Euclidean horizon cap fixes the time period.</strong> For exact de Sitter ExpRate&gt;0, the static horizon lies at R<sub>h</sub>=c/ExpRate. With x=R<sub>h</sub>-R and ρ<sup>2</sup>=2R<sub>h</sub> x, the leading Euclidean radial metric is d ρ<sup>2</sup>+ExpRate<sup>2</sup> ρ<sup>2</sup> dt<sub>E</sub><sup>2</sup>. The angle θ=ExpRate t<sub>E</sub> must have period 2π for a smooth origin. The left comparison embeds this regular polar plane beside a cone with angular period π, explicitly illustrating the deficit caused by a different identification; neither object is a physical shell. Under the regular Euclidean equilibrium thermal-state prescription, the imaginary-time period ℏ/(k<sub>B</sub> T)=2π/ExpRate yields T=ℏ ExpRate/(2π k<sub>B</sub>). With the semiclassical Einstein area law and A<sub>h</sub>=4π c<sup>2</sup>/ExpRate<sup>2</sup>, entropy is π k<sub>B</sub> c<sup>5</sup>/(G<sub>N</sub> ℏ ExpRate<sup>2</sup>). The right curves show the normalized ExpRate and ExpRate<sup>−2</sup> scalings relative to a declared H<sub>*</sub>. Geometry alone does not select a thermal state, and this entropy law is not a counting theorem for native Genesis or White-State memory. <span class="figure-conditions">Conditions: Exact de Sitter ExpRate&gt;0, near-horizon Euclidean radial approximation and smooth angular identification; Regular equilibrium Euclidean thermal-state prescription and semiclassical Einstein area entropy law; Cone uses angular factor one-half for comparison; H<sub>*</sub> is an arbitrary positive normalization.</span> <span class="figure-status">Calculated exact de Sitter regularity with declared thermal prescription.</span> <a class="figure-section" href="#section-8-10">§8.10</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0009 -->

### 8.11 Continuity integration and a canonical-scalar comparison {#section-8-11}

For a separately conserved positive homogeneous energy density on a branch with positive scale factor and nonzero expansion rate, $d\ln\epsilon/d\ln a=-3(1+w(a))$. If the same continuous function of scale factor specifies the equation of state on every branch, the integrated law can also be checked in time across a turning point. Differentiate the integral in (8.40) through its upper limit and use the chain rule. The expansion rate then multiplies both sides without any division. For the source's phenomenological $w(a)=w_0+w_a(1-a)$, integrate explicitly between $1$ and $a>0$:

$$\begin{align}
 \ln\frac{\epsilon(a)}{\epsilon(1)}
 &=-3\int_1^a\frac{1+w_0+w_a-w_au}{u}\,du\\
 &=-3(1+w_0+w_a)\ln a+3w_a(a-1).
\end{align} \tag{8.40}$$

Exponentiation gives the density law already stated, with no additional native constitutive assumption. If $Q$ is an exchange term, the starting identity instead reads $\dot\epsilon+3\mathrm{ExpRate}(\epsilon+p)=Q$ and this integral does not apply unchanged.

For the canonical scalar comparison, take natural units and the supplied ordinary Lagrangian $\mathcal L_\phi=-\tfrac12g^{\mu\nu}
\partial_\mu\phi\partial_\nu\phi-V(\phi)$. Its Hilbert variation is

$$\begin{equation}
 T^{\phi}_{\mu\nu}=\partial_\mu\phi\partial_\nu\phi
                                     +g_{\mu\nu}\mathcal L_\phi.
\end{equation} \tag{8.41}$$

For a homogeneous field in the comoving frame, $\mathcal L_\phi=\dot\phi^2/2-V$, so $T_{00}=\dot\phi^2/2+V$ and $T_{ij}=(\dot\phi^2/2-V)g_{ij}$. This proves the source energy/pressure pair rather than identifying a generic native scalar with that conventional field. In Einstein--FLRW gravity with the cosmological term included exactly once in the total source, $\ddot a/a=-4\pi G_N(\rho+3p)/3$ in natural units. Substitution therefore gives $\rho_\phi+3p_\phi=2(\dot\phi^2-V)$ and the stated scalar-dominated acceleration criterion. Other matter, exchange or a different kinetic sign changes the assumptions, not this algebra.



<!-- ATLAS-BEGIN AERA-V08-0010 -->
<figure class="atlas-figure" id="figure-8-16" data-atlas-id="AERA-V08-0010">
<img src="../assets/derived/9f3b526a0bbda54573bd226dd862dd362c89586dc294c83e2117d9ef92c42657.svg" style="width:100%" alt="A chosen equation of state fixes a conserved density" />
<figcaption><strong>Figure 8.16. A chosen equation of state fixes a conserved density.</strong> For the phenomenological CPL parameterization w(a)=w<sub>0</sub>+w<sub>a</sub>(1-a), the source continuity equation d ln ε/d ln a=-3(1+w) integrates to ε(a)/ε(1)=$a^{-3(1+w_0+w_a)}$ exp[3w<sub>a</sub>(a-1)]. The surface fixes w<sub>0</sub>=-0.9, varies w<sub>a</sub> from -0.3 to 0.3, and displays 0.25≤a≤2; the highlighted slices have w<sub>a</sub>=-0.3,0,0.3. These parameters are declared illustrations and the normalization is ε(1)=1. All densities are positive. The dashed w=-1 level is a reference, not a kinetic model classification. This is an effective fit family; it is neither a unique microscopic source identification nor a claimed healthy canonical-scalar realization of every displayed curve. A sector exchange Q would modify the starting continuity equation and this integral. <span class="figure-conditions">Conditions: Positive homogeneous ε and separate conservation, Q=0; w<sub>0</sub>=-0.9, w<sub>a</sub> in [-0.3,0.3], ε(1)=1, a in [0.25,2]; The declared interval is a plotting range rather than a completed cosmological future; No empirical fit or native constitutive source is claimed.</span> <span class="figure-status">Exact continuity integration evaluated on a declared phenomenological family.</span> <a class="figure-section" href="#section-8-11">§8.11</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0010 -->

## 8.12 Return budgets and the exact scope of recurrence {#section-8-12}

Let a transfer budget evolve according to

$$\begin{equation}
 Q'_{\mathrm{shell}}=Q_{\mathrm{shell}}-q,\quad
 Q'_{\mathrm{int}}=Q_{\mathrm{int}}+q,\quad
 Q'_{\mathrm{other}}=Q_{\mathrm{other}},\qquad
 0\le q\le Q_{\mathrm{shell}} .
\end{equation} \tag{8.42}$$

Adding proves $Q'_{\mathrm{tot}}=Q_{\mathrm{tot}}$. This algebraic invariant is not automatically physical energy or native history energy. Only after a volume and unit conversion are given may one define $\rho_{\mathrm{int}}=Q_{\mathrm{int}}/V_{\mathrm{int}}$. At fixed positive volume and controllable transfers up to $Q_{\mathrm{avail}}$, the non-strict threshold is reachable exactly when

$$\begin{equation}
 Q_{\mathrm{int},0}+Q_{\mathrm{avail}}
       \ge\rho_{\mathrm{nuc}}V_{\mathrm{int}}.
\end{equation} \tag{8.43}$$

Necessity is the budget bound. Sufficiency follows by choosing the required transfer, or zero if already above threshold, within that bound. It assumes controllability and does not prove that the actual transport occurs. A strict threshold requires the corresponding strict budget inequality unless it already holds. For changing volume the comparison is $Q_{\mathrm{int}}(n)\ge
\rho_{\mathrm{nuc}}V_{\mathrm{int}}(n)$ at the actual state. The historical natural-unit value $\rho_{\mathrm{nuc}}=3/(8\pi G_NR_0^2)$ needs an explicitly chosen mass/energy-density convention and physical radius before restoring units.

Each return state carries a history drawn from ReturnHist.

An unadorned collapse of two different histories to one White-State reference is many-to-one and cannot possess a left inverse. A history-bearing return instead retains

$$\begin{equation}
 W_{\mathrm{full}}=\{(W,h):h\in \mathrm{ReturnHist}_{\mathrm{adm}}\},\qquad
 \pi_W(W,h)=W,
 \qquad F(W,h)=(W,U(h)).
\end{equation} \tag{8.44}$$

If $U$ is injective, equality of the outputs of $F$ implies equality of the inputs. This avoids a representational information-loss obstruction; it is not a proved physical unitary or an entropy theorem.

KeptBase carries the retained data from one partial recovery step to the next.

With declared partial domains, the cycle is

$$\begin{equation}
 W_{\mathrm{full}}\xrightarrow{\mathcal N}S
 \xrightarrow{E}S_{\mathrm{crit}}\xrightarrow{D}\mathrm{KeptBase}
 \xrightarrow{R_{\mathrm{Road}}}W_{\mathrm{full}},\qquad
 \mathcal T=R_{\mathrm{Road}}\circ D\circ E\circ\mathcal N .
\end{equation} \tag{8.45}$$

Composition is well typed only where each output belongs to the next domain. It is a partial endomorphism there; total recurrence requires every step to exist for every claimed initial state, plus the required budget and transport conditions. Totality has not been established. The earlier $T_{\mathrm{cycle}}
=E_{\mathrm{expand}}\circ M_{\mathrm{nuc}}\circ C_{\mathrm{collapse}}$ is preserved as a historical ordering in its own state domains, not silently identified with this later history-bearing return.



<!-- ATLAS-BEGIN AERA-V08-0025 -->
<figure class="atlas-figure" id="figure-8-17" data-atlas-id="AERA-V08-0025">
<img src="../assets/derived/b438870a42872db559fbf9dc319599eaf6a01a25160d026ace0d637817dc0607.svg" style="width:100%" alt="A conserved budget can make a threshold reachable" />
<figcaption><strong>Figure 8.17. A conserved budget can make a threshold reachable.</strong> The source transfer subtracts q from Q<sub>shell</sub>, adds q to Q<sub>int</sub> and leaves Q<sub>other</sub> unchanged for 0≤q≤Q<sub>shell</sub>. The left example declares (Q<sub>shell</sub>,Q<sub>int</sub>,Q<sub>other</sub>)=(6,2,2) and q=4, giving (2,6,2) with total ten before and after. Q denotes an abstract compatible budget; it is not automatically physical energy or native History energy. After a separately chosen allocation and unit conversion, a fixed positive volume has the nonstrict threshold Q<sub>int</sub>≥ρ<sub>nuc</sub> V<sub>int</sub>. Assuming controllable transfers bounded by Q<sub>avail</sub>, reachability is equivalent to Q<sub>int,0</sub>+Q<sub>avail</sub>≥ρ<sub>nuc</sub> V<sub>int</sub>. The right panel chooses Q<sub>int,0</sub>=2 and ρ<sub>nuc</sub>=1 in declared budget/volume units and shows the required transfer max(0,V<sub>int</sub>-2). The shaded region is feasible under the illustrated available cap six. At V<sub>int</sub>=6, a transfer four reaches equality; at V<sub>int</sub>=9, six is insufficient. Linear feasibility checks independently confirm the inequality for sampled budgets and volumes. A strict threshold needs the corresponding strict budget inequality unless already satisfied. With changing volume the comparison must use Q<sub>int</sub>(n) and V<sub>int</sub>(n) at the actual state. Sufficiency under controllability does not establish a physical return kernel or actual transport. <span class="figure-conditions">Conditions: The triplet (6,2,2), transfer four, ρ<sub>nuc</sub>=1 and cap six are chosen compatible budget units; Each plotted reachability comparison has fixed positive volume; All transfers between zero and the available bound are assumed controllable; The figure uses a nonstrict density threshold.</span> <span class="figure-status">Calculated conserved abstract budget and independently checked transfer feasibility.</span> <a class="figure-section" href="#section-8-12">§8.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0025 -->



<!-- ATLAS-BEGIN AERA-V08-0026 -->
<figure class="atlas-figure" id="figure-8-18" data-atlas-id="AERA-V08-0026">
<img src="../assets/derived/0dfc455773c282739253fced7a5bbc47526c5887042e87270acab4e394bf0695.svg" style="width:100%" alt="Retaining History can preserve distinguishability" />
<figcaption><strong>Figure 8.18. Retaining History can preserve distinguishability.</strong> The source extends the White-State reference to W<sub>full</sub>={(W,h):h in ReturnHist}, with projection π<sub>W</sub>(W,h)=W and return update F(W,h)=(W,U(h)). An unadorned projection identifying different histories cannot possess a left inverse. The left panel demonstrates this with three chosen words ab, ba and ac. On the right, the declared update U(h)=h followed by a fixed token r maps them to abr, bar and acr; removing the final token is a left inverse on the image. More generally, if U is injective then F is injective on the declared history-bearing state domain. The code also checks all 31 words of length at most four over {a,b}, then their appended-r images. This example makes the conditional information-preservation statement exact without supplying a physical return transport, proving quantum unitarity or establishing an entropy theorem. Admissibility of these finite example histories is stipulated for the illustration rather than derived from the native model. <span class="figure-conditions">Conditions: The three displayed histories are declared admitted finite words; U appends the same token r and the codomain includes the resulting words; The left inverse is defined only on U’s image; no universal physical inverse is asserted.</span> <span class="figure-status">Calculated many-to-one projection and injective finite-word return example.</span> <a class="figure-section" href="#section-8-12">§8.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0026 -->



The cycle passes from the initial state space CycleInit through the post-nucleation space PostNucSpace to the critical state space CriticalSet. CycleStart and CycleExpand perform those first two steps in order. CycleReturn then leads to the return space Ret, and RoadReset carries eligible states back to the initial space. The composite map CyclePass is defined only when each output belongs to the next map’s domain. A single return need not permit a second.

<!-- ATLAS-BEGIN AERA-V08-0027 -->
<figure class="atlas-figure" id="figure-8-19" data-atlas-id="AERA-V08-0027">
<img src="../assets/derived/2290af4ec5d13f4aa6095669ca5e1e15d824d43b7fae4ac2e6b63f2129a84bc4.svg" style="width:100%" alt="One admitted return does not establish recurrence" />
<figcaption><strong>Figure 8.19. One admitted return does not establish recurrence.</strong> From CycleInit, CycleStart leads to PostNucSpace. CycleExpand then reaches CriticalSet, CycleReturn reaches Ret, and RoadReset returns to CycleInit. The composite is CyclePass = RoadReset ∘ CycleReturn ∘ CycleExpand ∘ CycleStart. Each map has a declared partial domain and composition is defined only when every output lies in the next domain. The six-state example on the right is a separate finite construction: W={w<sub>0</sub>,...,w<sub>5</sub>}; N(w<sub>i</sub>)=e<sub>i</sub> for i=0,...,4; E(e<sub>0</sub>)=c<sub>0</sub>, E(e<sub>1</sub>)=c<sub>1</sub>, E(e<sub>2</sub>)=E(e<sub>3</sub>)=c<sub>2</sub>, with E(e<sub>4</sub>) undefined; D(c<sub>0</sub>)=r<sub>0</sub>, D(c<sub>1</sub>)=r<sub>1</sub>, with D(c<sub>2</sub>) undefined; R<sub>Road</sub>(r<sub>0</sub>)=w<sub>1</sub>, with R<sub>Road</sub>(r<sub>1</sub>) undefined. The surviving initial-state counts after successive stages are 6,5,4,2,1. Thus dom(T)={w<sub>0</sub>}, T(w<sub>0</sub>)=w<sub>1</sub> and T(w<sub>1</sub>) is undefined. This calculation illustrates why even an admitted complete passage does not guarantee the next one. The source’s total recurrence would require every step for every claimed initial state together with sufficient budget, transport and renewed nucleation; that totality is not established. The historical three-factor collapse/nucleation/expansion ordering is not silently identified with this separately typed history-bearing composition. <span class="figure-conditions">Conditions: The six initial states and all four finite dictionaries are chosen examples; An absent dictionary entry means undefined, not a transition to a failure state; The finite maps illustrate partiality and do not define native dynamics.</span> <span class="figure-status">Source-exact partial-cycle types and independently composed finite maps.</span> <a class="figure-section" href="#section-8-12">§8.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0027 -->

## 8.13 Conditional barrier and return dynamics {#section-8-13}

The chapter has derived the elastic maximum and branch conditions, the finite threshold/time implication under its hypotheses, vacuum stress and conservation, the exclusive cosmological-term placement, the volume-energy alternatives, background degeneracy, source-defined calibration, budget conservation and partial-cycle typing. These are full mathematical consequences of the specified models.

The elastic maximum determines a barrier on the specified branch. It fixes no law of return after crossing. A physical cycle requires the native source and readable lift, a microscopic volume law, energy calibration, stress matching at dissolution, a return kernel and sufficient renewed nucleation. These inputs are independent of the sector stress derivation. Reproducing a fitted target gives no independent empirical test.

## 8.14 Further mathematical specializations {#section-8-14}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 8.15 Expansion scale {#section-8-15}

For the following FLRW comparisons through §8.30, set the speed of light to one and use the same Newton constant as in (8.18). Densities in these comparisons are energy densities. The background expansion rate is

$$\mathrm{ExpRate}(t)=\frac{\dot a(t)}{a(t)}. \tag{8.46}$$

The scale factor specifies the relative expansion of the chosen homogeneous background.



<!-- ATLAS-BEGIN AERA-V08-0011 -->
<figure class="atlas-figure" id="figure-8-20" data-atlas-id="AERA-V08-0011">
<img src="../assets/derived/39ca9864278eb314950e70570832bcc42b1d779ae56b9716c50280b1c372765a.svg" style="width:100%" alt="A fixed comoving separation grows with the scale factor" />
<figcaption><strong>Figure 8.20. A fixed comoving separation grows with the scale factor.</strong> Choose flat FLRW geometry with a(t)=exp(t/2) over the displayed interval 0≤t≤2. The three cubes are separated display copies of the same local comoving unit cell, not three cells at one time or an embedding of the global universe. Their corresponding corner labels remain fixed, while their proper edge lengths are 1, exp(1/2), and exp(1). A comoving tracer pair with δ χ=1 has D=a δ χ and Ḋ=HD, with ExpRate=1/2 in the declared time units. The right plot separates this growing proper length from the constant coordinate separation. Neither a conserved tracer label nor a fixed comoving coordinate implies fixed proper distance. The example states only its metric and comoving kinematics; it does not construct the native nucleation process or select a source stress through the scale factor alone. <span class="figure-conditions">Conditions: Flat local FLRW cell with a(t)=exp(t/2) on [0,2] and arbitrary normalized time/length units; Comoving tracer labels are fixed and their coordinate separation is one; The three spatially separated cube drawings are comparison copies, not a claim about global topology.</span> <span class="figure-status">Calculated declared exponential FLRW kinematics.</span> <a class="figure-section" href="#section-8-15">§8.15</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0011 -->

## 8.16 Comoving Hubble scale {#section-8-16}

The comoving Hubble radius is

$$r_H(t)=\frac{1}{a(t)\mathrm{ExpRate}(t)}. \tag{8.47}$$

It is a dynamical scale and is not generally identical to a causal particle or event horizon.

This positive-radius expression assumes an expanding branch $\mathrm{ExpRate}>0$. A magnitude on a contracting branch uses $1/(a|\mathrm{ExpRate}|)$; at $\mathrm{ExpRate}=0$ it diverges and cannot serve as a finite causal horizon.

## 8.17 Particle horizon {#section-8-17}

The comoving particle-horizon distance is

$$\chi_{\mathrm p}(t)=\int_{t_{\mathrm i}}^{t}\frac{dt'}{a(t')}. \tag{8.48}$$

Its existence and value depend on the past extent and behavior of the scale factor.



<!-- ATLAS-BEGIN AERA-V08-0012 -->
<figure class="atlas-figure" id="figure-8-21" data-atlas-id="AERA-V08-0012">
<img src="../assets/derived/abedb84668b825485b1672c379de281c4e6bd576a9c86fc8253c4762fdfafe3b.svg" style="width:100%" alt="The particle horizon is the limit of the admitted past light cone" />
<figcaption><strong>Figure 8.21. The particle horizon is the limit of the admitted past light cone.</strong> Declare a(t)=t<sup>2/3</sup> for all t&gt;0, k=0 and c=1. For an observer at t<sub>0</sub>=1, integration of the incoming radial null equation gives χ<sub>γ</sub>(t)=$\int_t^1$ du/a(u)=3(1-t<sup>1/3</sup>). Rotating that radius in a comoving plane draws the displayed past light cone with cosmic time as the vertical coordinate. The limiting rim at $t\to0^+$ has χ<sub>p</sub>(1)=3; t=0 itself is not in the metric domain. Multiplying by a(t) gives the proper photon radius D<sub>γ</sub>=3(t<sup>2/3</sup>-t). This radius first increases and then decreases to zero at reception, with its maximum at t=8/27, D<sub>γ</sub>=4/9, where D<sub>γ</sub>=1/ExpRate. A proper-distance maximum along this ray is not the particle horizon. At reception, D<sub>p</sub>=3 while the Hubble radius is 1.5. The general particle-horizon distance is D<sub>p</sub>(t)=3t and obeys Ḋ<sub>p</sub>=ExpRate D<sub>p</sub>+1. These are coordinate and metric calculations in a stated comparison background; no native Big Bang or shell-return solution is supplied. <span class="figure-conditions">Conditions: Complete flat background a(t)=t<sup>2/3</sup> for t&gt;0, observer at t<sub>0</sub>=1 and comparison units c=1; Cone surface displays two comoving coordinates and cosmic time; it is not an isometric spatial embedding; The past rim is the limiting singular boundary, not an admissible event or native nucleation identification.</span> <span class="figure-status">Calculated exact power-law past null geometry.</span> <a class="figure-section" href="#section-8-17">§8.17</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0012 -->

## 8.18 Event horizon {#section-8-18}

When the future integral converges, the comoving event horizon is

$$\chi_{\mathrm e}(t)=\int_t^{t_{\mathrm f}}\frac{dt'}{a(t')}. \tag{8.49}$$

It depends on the entire future evolution and therefore cannot be inferred from an instantaneous Hubble rate alone.



<!-- ATLAS-BEGIN AERA-V08-0013 -->
<figure class="atlas-figure" id="figure-8-22" data-atlas-id="AERA-V08-0013">
<img src="../assets/derived/88f77d990ffbcdd4534e2609a4c75add04cf02216183f035a57574ececde889c.svg" style="width:100%" alt="An event horizon depends on the complete future" />
<figcaption><strong>Figure 8.22. An event horizon depends on the complete future.</strong> For 0&lt;t≤1, let both geometries have a(t)=exp(t-1). For t≥1, continuation A keeps a<sub>A</sub>=exp(t-1), while B uses a<sub>B</sub>=t. Both positive scale factors are C<sup>1</sup> at the join and share a(1)=1 and ExpRate(1)=1; their second derivatives need not agree. The right plot is finite-cutoff comoving reach, I(T)=$\int_1^T$ dt/a(t), not an event horizon assigned at finite T. Its exact values are 1-exp[-(T-1)] for A and log T for B. After the complete future is specified, A has χ<sub>e</sub>(1)=D<sub>e</sub>(1)=1, whereas B has no finite future event horizon. In A, χ<sub>e</sub>(t)=exp[-(t-1)] and D<sub>e</sub>=1, satisfying Ḋ<sub>e</sub>=ExpRate D<sub>e</sub>-1=0. This explicit pair shows why the instantaneous Hubble rate and the shared past do not determine a future event horizon. A native shell endpoint without a continuation supplies only a remaining conformal reach over its admitted interval, not either of these completed futures. <span class="figure-conditions">Conditions: Common a(t)=exp(t-1) on 0&lt;t≤1; specified positive continuations exp(t-1) and t for t≥1; Spatially flat geometry, c=1 and comoving observer at the join t=1; C<sup>1</sup> matching is kinematic; no native junction, source stress or future selection rule is derived.</span> <span class="figure-status">Calculated C<sup>1</sup>-matched complete future scale-factor comparisons.</span> <a class="figure-section" href="#section-8-18">§8.18</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0013 -->

## 8.19 Proper horizon distances {#section-8-19}

The corresponding proper distances are

$$D_{\mathrm p}(t)=a(t)\chi_{\mathrm p}(t),
\qquad
D_{\mathrm e}(t)=a(t)\chi_{\mathrm e}(t). \tag{8.50}$$

## 8.20 Apparent horizon {#section-8-20}

For FLRW geometry with positive radicand as in §8.9, the areal radius of the apparent horizon is

$$R_A=\frac{1}{\sqrt{\mathrm{ExpRate}^2+k/a^2}}. \tag{8.51}$$

Apparent, particle, event, and Hubble horizons are different constructions.

## 8.21 Background constraint {#section-8-21}

The expansion obeys

$$\mathrm{ExpRate}^2+\frac{k}{a^2}=\frac{8\pi G}{3}\rho+\frac{\Lambda}{3}. \tag{8.52}$$

A dark-energy interpretation requires a source model or cosmological constant rather than an unexplained acceleration label.

## 8.22 Vacuum sector {#section-8-22}

A cosmological constant can be written as

$$\rho_\Lambda=\frac{\Lambda}{8\pi G},
\qquad
p_\Lambda=-\rho_\Lambda. \tag{8.53}$$

The density is constant. For $\Lambda\ne0$ the pressure-to-density ratio is $-1$. At $\Lambda=0$ the relation $p_\Lambda=-\rho_\Lambda$ still holds and the ratio is undefined.

## 8.23 Dark-energy conservation {#section-8-23}

For a separately conserved homogeneous component,

$$\dot\rho_{\mathrm{de}}+3\mathrm{ExpRate}
(\rho_{\mathrm{de}}+p_{\mathrm{de}})=0. \tag{8.54}$$

For interacting sectors specify the partners and derive the energy transfer $Q_A$ into each sector $A$ as in (9.11), with $\sum_A Q_A=0$ for a closed total. The homogeneous transfer can vanish even with a coupling present. In (7.38c), for example, the chromatic transfer vanishes whenever all chromatic velocities vanish.



<!-- ATLAS-BEGIN AERA-V08-0017 -->
<figure class="atlas-figure" id="figure-8-23" data-atlas-id="AERA-V08-0017">
<img src="../assets/derived/b7d444242c7b0880b7c9b597ae6d9fac403e58ccef80f3f0c4c4b8f35f33f49f.svg" style="width:100%" alt="Exchange changes dilution without changing the sum rule" />
<figcaption><strong>Figure 8.23. Exchange changes dilution without changing the sum rule.</strong> This declared two-fluid example makes the source caveat about interacting sectors concrete. Set w<sub>A</sub>=-1, w<sub>m</sub>=0, ξ=0.45, ρ<sub>A</sub>(1)=0.7 and ρ<sub>m</sub>(1)=0.3, and prescribe Q<sub>A</sub>/ExpRate=-ξ ρ<sub>A</sub> and Q<sub>m</sub>/ExpRate=+ξ ρ<sub>A</sub>. On 1≤a≤4, the positive exact solutions are ρ<sub>A</sub>=0.7 a<sup>−ξ</sup> and ρ<sub>m</sub>=0.3 a<sup>−3</sup>+[ξ*0.7/(3-ξ)](a<sup>−ξ</sup>-a<sup>−3</sup>). Dashed curves show the separately conserved ξ=0 comparison with the same initial densities. Even with w<sub>A</sub>=-1, the interacting ρ<sub>A</sub> is not constant. The right panel displays the balanced source terms, whose sum vanishes. Adding the sector equations yields d ρ<sub>total</sub>/d ln a +3 ρ<sub>m</sub>=0, so total continuity includes pressure work; it does not state that total energy in an expanding comoving cell is constant. The exchange law is a transparent mathematical fixture, not a recovered native law, measured coupling or dark-energy source identification. <span class="figure-conditions">Conditions: Homogeneous components with w<sub>A</sub>=-1 and dust w<sub>m</sub>=0; Q<sub>A</sub>/ExpRate=-ξ ρ<sub>A</sub>, Q<sub>m</sub>/ExpRate=+ξ ρ<sub>A</sub>, ξ=0.45; ρ<sub>A</sub>(1)=0.7, ρ<sub>m</sub>(1)=0.3 in comparison units, 1≤a≤4; The source terms cancel in the total continuity equation; pressure work remains.</span> <span class="figure-status">Calculated declared exchange model with an explicit partner sector.</span> <a class="figure-section" href="#section-8-23">§8.23</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0017 -->

## 8.24 Equation of state {#section-8-24}

Where $\rho_{\mathrm{de}}(a)\ne0$, the effective dark-energy parameter is

$$w_{\mathrm{de}}(a)=\frac{p_{\mathrm{de}}(a)}{\rho_{\mathrm{de}}(a)}. \tag{8.55}$$

A measured function w does not by itself identify microscopic origin.

## 8.25 Acceleration condition {#section-8-25}

Cosmic acceleration requires

$$\rho_{\mathrm{tot}}+3p_{\mathrm{tot}}<0. \tag{8.56}$$

Equation (8.56) holds in Einstein-FLRW cosmology. Modified gravity changes the interpretation of the effective source.

Here the total includes the vacuum pair (8.53), if $\Lambda$ is present. If it is kept on the geometric side instead, the equivalent condition is $\rho+3p<\Lambda/(4\pi G)$. Count it once. The current chromatic source gives $\rho_\chi+3p_\chi=2\mathrm{ChromMetric}^{ab}\dot\chi_a\dot\chi_b-2U$; a potential-dominated admitted solution can contribute acceleration, but the supplied action alone does not select that solution or prove a White-State origin of dark energy. Use the interacting source in §2.10 with the Einstein normalization in §2.30 and the vacuum placement in §8.4. A comparison with observations also requires the calibration and inference inputs of §9.10.

For the full coupled scalar sector, the operative relation is $\rho_s+3p_s=2\dot\phi^{\mathsf T}K\dot\phi-2P$, with $P=W_\tau+U$. On the healthy kinetic domain, potential dominance can yield acceleration only for a solution of the complete action-derived equations. It is neither implied by the White-State name nor established by positivity of the isolated chromatic metric alone.

## 8.26 Time-varying parameterization {#section-8-26}

A common phenomenological form is

$$w(a)=w_0+w_a(1-a). \tag{8.57}$$

Equation (8.57) is a fit parameterization, not a fundamental equation.

## 8.27 Scalar-field example {#section-8-27}

For a canonical homogeneous scalar field,

$$\rho_\phi=\frac{1}{2}\dot\phi^2+V(\phi),
\qquad
p_\phi=\frac{1}{2}\dot\phi^2-V(\phi). \tag{8.58}$$

For this scalar as the sole source of an Einstein–FLRW solution, acceleration occurs exactly when the potential exceeds the squared field velocity. With other components, apply (8.56) to the total.



<!-- ATLAS-BEGIN AERA-V08-0019 -->
<figure class="atlas-figure" id="figure-8-24" data-atlas-id="AERA-V08-0019">
<img src="../assets/derived/bd02c1031fb384dae39a06b4b9d1f27938af14c843f99ebc5bb7a91910f21db2.svg" style="width:100%" alt="An action-derived scalar solution can accelerate" />
<figcaption><strong>Figure 8.24. An action-derived scalar solution can accelerate.</strong> The canonical scalar action yields ρ<sub>φ</sub>=φ̇<sup>2</sup>/2+V and p<sub>φ</sub>=φ̇<sup>2</sup>/2-V. To display an actual solution rather than an unconstrained energy point, choose natural comparison units 8 π G=c=1, flat scalar-dominated Einstein–FLRW spacetime, a(t)=t<sup>2</sup>, φ(t)=2 ln t and V(φ)=10 exp(-φ), on 1≤t≤4. These give ExpRate=2/t, φ̇=2/t, ρ<sub>φ</sub>=12/t<sup>2</sup> and p<sub>φ</sub>=-8/t<sup>2</sup>. They solve the Klein–Gordon equation and both Einstein background relations, with w<sub>φ</sub>=-2/3 and $\ddot a$/a=2/t<sup>2</sup>. The left surface is the phase-space energy ρ<sub>φ</sub>(φ,φ̇), not a physical membrane; the red path is the chosen on-shell evolution. The right plane displays the scalar-dominated criterion V&gt;φ̇<sup>2</sup>=2K; the path has V=(5/2)φ̇<sup>2</sup>. This is an ordinary canonical-scalar comparison as permitted by the source, not a demonstration that the native White-State or chromatic sector selects this potential or trajectory. Other matter, exchange, or a changed kinetic sign would alter the interpretation. <span class="figure-conditions">Conditions: Natural comparison units 8 π G=c=1 and flat Einstein–FLRW background; One canonical positive-kinetic scalar dominates; no exchange or second source is included; V(φ)=10 exp(-φ), a=t<sup>2</sup> and φ=2 ln t for 1≤t≤4; The source supplies the action and criterion; the displayed potential and solution are explicitly chosen.</span> <span class="figure-status">Calculated declared exact coupled Einstein–canonical-scalar solution.</span> <a class="figure-section" href="#section-8-27">§8.27</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0019 -->

## 8.28 Horizon thermodynamics {#section-8-28}

Under the positive constant expansion, regular thermal state and area law assumptions of §8.10, for the exact de Sitter horizon with radius ExpRate inverse,

$$T_{\mathrm{dS}}=\frac{\mathrm{ExpRate}}{2\pi},
\qquad
S_{\mathrm{dS}}=\frac{\pi}{G \mathrm{ExpRate}^2}. \tag{8.59}$$

Equation (8.59) holds in natural units. It does not establish a white-state infinity measure.

## 8.29 Distance observable {#section-8-29}

In spatially flat FLRW geometry, normalize today’s scale factor to one and assume expansion along the light path, photon conservation and transparent propagation. Then luminosity distance is

$$d_L(z)=(1+z)\int_0^z\frac{dz'}{\mathrm{ExpRate}(z')}. \tag{8.60}$$

Comparing dark-energy models requires a calibrated expansion history and observational likelihood.



<!-- ATLAS-BEGIN AERA-V08-0031 -->
<figure class="atlas-figure" id="figure-8-25" data-atlas-id="AERA-V08-0031">
<img src="../assets/derived/16522936905412156cdda1b45e7bc354a54bde57c92b8fa0d47388dbabb85204.svg" style="width:100%" alt="Luminosity distance accumulates the expansion history" />
<figcaption><strong>Figure 8.25. Luminosity distance accumulates the expansion history.</strong> In spatially flat FLRW geometry, the luminosity distance is D<sub>L</sub>=(1+z)c $\int_0^z$ dz′/ExpRate(z′). Declare a family with E(z)=ExpRate/H<sub>0</sub>=√[(1-Ω<sub>Λ</sub>)(1+z)<sup>3</sup>+Ω<sub>Λ</sub>], 0≤Ω<sub>Λ</sub>≤1, pressureless matter and constant vacuum energy; radiation is set to zero. The surface displays the dimensionless distance H<sub>0</sub> D<sub>L</sub>/c over redshift and the chosen vacuum fraction, while the right plot selects Ω<sub>Λ</sub>=0,0.7,1. All members have the same present H<sub>0</sub> and the same first-order small-redshift distance, but their accumulated distances differ. Independent quadrature checks the integrated surface. The endpoints have exact forms 2(1+z)(1-1/√(1+z)) for matter only and (1+z)z for vacuum only. The middle curve is a declared illustration rather than the separate frozen Calibration 2.1 source baseline or an observational fit. Comparing observations requires physical calibration, uncertainties and a specified likelihood in addition to this geometric distance law. <span class="figure-conditions">Conditions: Spatially flat FLRW with normalized H<sub>0</sub>, matter fraction 1-Ω<sub>Λ</sub> and constant vacuum fraction Ω<sub>Λ</sub>; Radiation is zero in this comparison; the displayed range is 0≤z≤3 and 0≤Ω<sub>Λ</sub>≤1; The 0.3/0.7 section is an illustrative choice, not the paper’s frozen calibration or a data fit.</span> <span class="figure-status">Calculated declared flat matter-plus-vacuum distance family.</span> <a class="figure-section" href="#section-8-29">§8.29</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0031 -->

## 8.30 White-state bridge boundary {#section-8-30}

The historical White-State comparison has the signature

$$(\mathcal W,\mathcal M_{\mathrm{memory}},\delta\mathcal W)
\longrightarrow
(\rho_{\mathrm{de}},p_{\mathrm{de}},\mathrm{ExpRate},R_A). \tag{8.61}$$

Equation (8.61) is a boundary on the specific White-State-to-dark-energy construction. The current scalar action supplies stress-energy in §2.10. Section 8.25 applies the conditional acceleration test to that source. It does not establish that White-State Core dynamics selects an admitted cosmological solution with the required source, coupling and horizon history. In particular, a stress law evaluated on a chosen scalar state does not select the state from the proposed input.



<!-- ATLAS-BEGIN AERA-V08-0021 -->
<figure class="atlas-figure" id="figure-8-26" data-atlas-id="AERA-V08-0021">
<img src="../assets/derived/1f4a4a833a19aed34118588647db7e3ab6c7a2c74e131ff1ffc5030d6f74fe35.svg" style="width:100%" alt="The White-State bridge must select a source" />
<figcaption><strong>Figure 8.26. The White-State bridge must select a source.</strong> Equation (8.61) names the proposed source-specific relation from White-State data $\mathcal W$, memory $\mathcal M_{\mathrm{memory}}$ and a variation $\delta\mathcal W$ to energy density $\rho_{\mathrm{de}}$, pressure $p_{\mathrm{de}}$, expansion rate $\mathrm{ExpRate}$ and apparent-horizon radius $R_A$ (§8.20). The dashed branch assumes an independently specified variation and source law. Equation (8.61) expresses this proposed relation without deriving it from the stress calculation. The separate lower route preserves the manuscript’s existing complete action and sector stress construction: stress can be obtained from the supplied action, while couplings and admitted initial and boundary data are needed to choose a cosmological solution and horizon history. The known canonical-scalar comparison does not itself establish that a White-Core configuration selects that solution. Thus the diagram neither removes an already supplied stress tensor nor presents the unselected White-State bridge as an established physical prediction. The diagram is a typed relationship map and contains no numerical fit or new dynamical equation. <span class="figure-conditions">Conditions: The arrow styles distinguish a proposed source-specific correspondence from the supplied stress construction; No physical numerical value, unique preimage or automatic source identification is assigned.</span> <span class="figure-status">Source-based type and derivation-status diagram.</span> <a class="figure-section" href="#section-8-30">§8.30</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V08-0021 -->

## 8.31 Interpretation and scope {#section-8-31}

Causal horizons are defined through the appropriate null propagation integrals. A dark-energy model additionally needs a source stress, admissible dynamics and stability analysis. Similar terminology between horizon, White-State and vacuum constructions does not supply these relations or an observational fit.
