# Chapter 2 --- Unified Theory of Gravity {#chapter-2}

Gravity in this chapter is the readable geometric response of an admitted native gravitational configuration. The native graviton belongs to the gravitational helicon sector; the Time Shell supplies its geometric readout. Matter, a metric coordinate system, and the Time Shell itself are not substituted for that native construction. The current integration retains the sequence

$$\begin{equation}
 \begin{aligned}
 &\text{gravitational helicon}
   \longrightarrow\text{continuity perturbation}\\
 &\qquad\longrightarrow\text{Time-Shell readout}
   \longrightarrow\text{metric and curvature}.
 \end{aligned}
\end{equation} \tag{2.1}$$

This sequence states dependencies. It does not, by itself, evaluate the operators between them. The purpose here is to give the available calculations and their precise domains, including the return from represented GR data to Genesis data. The current source is GR/QMO, with native Genesis as its upstream authority. The current definitions govern the admitted domain; historical alternatives do not replace them.

## 2.1 Native structure and the admitted geometric domain {#section-2-1}

The Genesis environment is a scoped context carrier. It does not acquire a manifold, metric, causal cone or physical clock merely because a conventional symbol is available. A conventional realization needs its own typed witness. Similarly, a native boundary is not automatically a smooth hypersurface. These distinctions are preserved when passing to the following smooth gravitational branch.

**Assumption.**

[]{#ass:gravity-smooth-domain data-label="ass:gravity-smooth-domain"} Fix a smooth four-dimensional manifold or compatible chart atlas $M$, an admitted nondegenerate Lorentzian metric, the actual selected smooth connection, and the original matter fields, units, constants, gauge prescriptions, initial data and boundary data. Where a Genesis gravitational bundle is used, supply a smooth rank-four bundle isomorphism to $TM$, with compatible scalar action and bracket. Connections in this branch are torsion-free and metric-compatible. These are realization hypotheses, not additional Genesis primitives.

The coupling $\kappa$ fixes the strength of the source in the gravitational equations. Here $G_N$ is Newton’s constant and $c$ is the speed of light.

The local signature used for the action formulas below is $(-,+,+,+)$. Where the source writes $\kappa=8\pi G_N/c^4$, $c$ and $G_N$ are retained physical constants; the $c=1$ formulas are used only in that convention. The native propagation coefficient $\mathrm{GraphSpeed}$ and the integer update depth $n$ are not identified with $c$ and physical time. Native $3+1+1$ organization is likewise not relabeled as five ordinary spatial dimensions.

## 2.2 ER propagation and an exact memory-bearing response {#section-2-2}

### 2.3 An admitted gravitational mode on a fixed ER graph {#section-2-3}

In the discrete evolution, $\mathrm{GravMode}[n]$ is the gravitational Helicon mode at step $n$.

The graph weights form $W$. The matrix $\mathrm{GraphDyn}$ includes the factor $\mathrm{GraphSpeed}^2$ multiplying the graph Laplacian in the recurrence.

GraphForce drives the native graph from outside the system.

Let $W$ be a finite symmetric, entrywise nonnegative ER adjacency matrix. For the already admitted gravitational-helicon amplitude $\mathrm{GravMode}[n]$, define

$$\begin{align}
 \mathrm{ERLap}&=\operatorname{diag}(W\mathbf1)-W,\\
 (\mathrm{ERLap}\mathbf v)_i&=\sum_jW_{ij}(v_i-v_j),
 \\
 \mathrm{GraphDyn}&=\mathrm{GraphSpeed}^2\mathrm{ERLap}.
\end{align} \tag{2.2}$$

$$\begin{equation}
 \begin{aligned}
 &\mathrm{GravMode}[n+1]-2\mathrm{GravMode}[n]+\mathrm{GravMode}[n-1]\\
 &\qquad+\mathrm{GraphDyn}\,\mathrm{GravMode}[n]=\mathrm{GraphForce}_n.
 \end{aligned}
\end{equation} \tag{2.3}$$

The native source law has $\mathrm{GraphForce}_n=0$. A nonzero $\mathrm{GraphForce}_n$ is an explicitly supplied modal response probe, not a stress--energy tensor. The amplitude notation here is local to this admitted sector: using a scalar graph component does not derive helicity two from an arbitrary oscillator. The display binding $\mathrm{GravMode}$ is the same gravitational helicon mode used in the extended graviton treatment; its source notation is $\mathrm{GravMode}$. History remains a separate object. The matrices $\mathrm{GraphDyn}$ and $\mathsf B_W$ below are explicitly local recurrence auxiliaries.

For the quadratic-form, discrete-action and invariant statements in this subsection, amplitudes and modal drives are real vectors, as in the supplied finite-graph derivation. The quadratic form and constant mode follow directly:

$$\begin{equation}
 \mathbf v^\mathsf T\mathrm{ERLap}\mathbf v
  =\sum_{i<j}W_{ij}(v_i-v_j)^2\geq0,
 \qquad \mathrm{ERLap}\mathbf1=0.
\end{equation} \tag{2.4}$$

Self-weights cancel from this Laplacian but remain part of the original network. For fixed endpoint amplitudes, the discrete action

$$\begin{equation}
 S_d=\sum_n\left\{
 \frac12\|\mathrm{GravMode}[n+1]-\mathrm{GravMode}[n]\|^2
 -\frac12\mathrm{GravMode}[n]^\mathsf T\mathrm{GraphDyn}\,\mathrm{GravMode}[n]
 +\mathrm{GraphForce}_n^\mathsf T\mathrm{GravMode}[n]\right\}
\end{equation} \tag{2.5}$$

realizes Equation (2.3). Indeed, the two neighboring kinetic terms contribute $2\mathrm{GravMode}[n]-\mathrm{GravMode}[n-1]-\mathrm{GravMode}[n+1]$; the remaining derivative is $-\mathrm{GraphDyn}\,\mathrm{GravMode}[n]+\mathrm{GraphForce}_n$. Setting their sum to zero proves the recurrence without a continuum-time approximation. This action is the recorded mathematical realization of the modal recurrence, not a replacement for the total native gravitational action.

With zero drive, let $\lambda$ be the graph Laplacian eigenvalue and $a_{\mathrm{mode}}$ the amplitude of its mode. The characteristic multiplier $r$ advances the mode by one native step. For the oscillatory ansatz it is $e^{-i\,\mathrm{StepPhase}}$, with phase measured per step.

For spectral analysis only, complexify this real recurrence. On an eigenmode $\mathrm{ERLap}\mathbf v=\lambda\mathbf v$, substitution of $\mathrm{GravMode}[n]=a_{\mathrm{mode}}\exp(-i\,\mathrm{StepPhase} n)\mathbf v$ gives

$$\begin{equation}
 4\sin^2(\mathrm{StepPhase}/2)=\mathrm{GraphSpeed}^2\lambda,
 \qquad
 \mathrm{StepPhase}^2=\mathrm{GraphSpeed}^2\lambda+O(\lambda^2)
 \quad\text{at fixed }\mathrm{GraphSpeed}\text{ and small }\lambda.
\end{equation} \tag{2.6}$$

Writing $\eta=\mathrm{GraphSpeed}^2\lambda$, the recurrence polynomial is $r^2-(2-\eta)r+1$. It has oscillatory roots for $0<\eta<4$. At $\eta=0$ a solution may be $a+bn$; at $\eta=4$ a repeated root $-1$ permits alternating linear growth. Consequently the zero restoring term is not a theorem that every solution is bounded.

StepInv combines values at adjacent updates and is conserved for fixed weights in the absence of forcing.

For fixed $W$ and zero drive, the exact invariant is

$$\begin{align}
 \mathrm{StepInv}_n
 &=\frac12\|\mathrm{GravMode}[n+1]-\mathrm{GravMode}[n]\|^2
   +\frac12\mathrm{GravMode}[n]^\mathsf T\mathrm{GraphDyn}\,\mathrm{GravMode}[n+1],\\
 &=\frac12\mathbf d_n^\mathsf T
       (\mathsf I-\mathrm{GraphDyn}/4)\mathbf d_n
   +\frac12\mathbf m_n^\mathsf T\mathrm{GraphDyn}\mathbf m_n,
\end{align} \tag{2.7}$$

where $\mathbf d_n=\mathrm{GravMode}[n+1]-\mathrm{GravMode}[n]$ and $\mathbf m_n=(\mathrm{GravMode}[n+1]+\mathrm{GravMode}[n])/2$. To verify conservation, the difference of the kinetic terms is $\tfrac12(\mathrm{GravMode}[n+1]-2\mathrm{GravMode}[n]+\mathrm{GravMode}[n-1])^\mathsf T
(\mathrm{GravMode}[n+1]-\mathrm{GravMode}[n-1])$. The difference of the remaining terms is $\tfrac12\mathrm{GravMode}[n]^\mathsf T\mathrm{GraphDyn}
(\mathrm{GravMode}[n+1]-\mathrm{GravMode}[n-1])$. Symmetry and the recurrence cancel them. The second form is nonnegative on the spectral band $0\leq\mathrm{GraphDyn}\leq4\mathsf I$; endpoint degeneracies still allow the growth just described. This invariant is not assigned an absolute energy unit or identified with a Persistence scalar.



<!-- ATLAS-BEGIN AERA-V02-0002 -->
<figure class="atlas-figure" id="figure-2-1" data-atlas-id="AERA-V02-0002">
<img src="../assets/derived/fd5a89e174b96086cd6f2580ffac478f5d2e37afbfedb530add09ca88a36d328.svg" style="width:100%" alt="A gravitational mode on an ER graph" />
<figcaption><strong>Figure 2.1. A gravitational mode on an ER graph.</strong> A 32-site weighted ring, with nearest-neighbor weight 1 and next-nearest weight 0.2, realizes the admitted native recurrence at GraphSpeed=0.52. The selected cosine mode has wave index 3 and exact StepPhase=2 arcsin(GraphSpeed √(λ)/2). Here λ is the ring eigenvalue of that mode. Height and color encode the same amplitude; the circular embedding is illustrative. The exact discrete invariant and recurrence are verified. This is neither a derivation of spin two from a scalar oscillator nor a physical calibration of update depth. <span class="figure-conditions">Conditions: 32 real sites; fixed symmetric nonnegative W; zero drive; no physical clock or length assignment.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-3">§2.3</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0002 -->

### 2.4 Eliminating an interior without discarding its state {#section-2-4}

At step $n$, $\mathbf s_n$ and $\mathbf b_n$ collect shell and interior amplitudes. The matching drive blocks are $\mathbf J_{s,n}$ and $\mathbf J_{i,n}$. In each matrix subscript the first letter names the output block and the second the input, with $i$ denoting the interior.

Choose a declared shell observation and an interior. For a node partition write $\mathrm{GravMode}[n]=(\mathbf s_n,\mathbf b_n)$ and $\mathsf B_W=2\mathsf I-\mathrm{GraphDyn}$. Its block equations are

$$\begin{align}
 \mathbf s_{n+1}&=\mathsf B_{ss}\mathbf s_n-\mathbf s_{n-1}
       +\mathsf B_{si}\mathbf b_n+\mathbf J_{s,n},\\
 \mathbf b_{n+1}&=\mathsf B_{ii}\mathbf b_n-\mathbf b_{n-1}
       +\mathsf B_{is}\mathbf s_n+\mathbf J_{i,n}.
\end{align} \tag{2.8}$$

The matrix $\mathsf G_m$ propagates the interior recurrence. The corresponding kernel $\mathsf K_m$ measures the feedback reaching the shell at lag $m$.

Set $\mathsf G_0=0$, $\mathsf G_1=\mathsf I$ and $\mathsf G_{m+1}=\mathsf B_{ii}\mathsf G_m-\mathsf G_{m-1}$. The complete interior solution for $n\geq1$ is

$$\begin{equation}
 \mathbf b_n=\mathsf G_n\mathbf b_1-\mathsf G_{n-1}\mathbf b_0
 +\sum_{k=1}^{n-1}\mathsf G_{n-k}
       (\mathsf B_{is}\mathbf s_k+\mathbf J_{i,k}).
\end{equation} \tag{2.9}$$

The $n=1$ case returns $\mathbf b_1$. The $n=2$ case is the interior recurrence at $n=1$. Applying the defining recurrence for $\mathsf G_m$ proves every later case by induction. Substitution gives the exact shell law

$$\begin{align}
 \mathbf s_{n+1}={}&\mathsf B_{ss}\mathbf s_n-\mathbf s_{n-1}
   +\mathbf J_{s,n}
   +\mathsf B_{si}(\mathsf G_n\mathbf b_1-\mathsf G_{n-1}\mathbf b_0)
   \notag\\
 &+\sum_{k=1}^{n-1}\mathsf K_{n-k}\mathbf s_k
   +\sum_{k=1}^{n-1}\mathsf B_{si}\mathsf G_{n-k}\mathbf J_{i,k},
 &\mathsf K_m={}&\mathsf B_{si}\mathsf G_m\mathsf B_{is}.
\end{align} \tag{2.10}$$

**Proposition --- Exact reconstruction of an eliminated interior.**

For the fixed graph, partition, drive and full initial pair, restriction of Equation (2.8) to the shell and reconstruction by Equation (2.9) are inverse descriptions of the full trajectory.

**Proof.**

Every full solution satisfies the derived shell equation. Conversely, start with a shell solution and the retained $\mathbf b_0,\mathbf b_1$. The induction above makes Equation (2.9) satisfy the interior equation. Its substitution into the shell equation supplies the first block equation. Both descriptions have the same initial pair and deterministic recurrence, so both round trips recover the identical trajectory. ◻

Here $\operatorname{GravRead}$ selects the classical Time-Shell readout. A transverse-traceless restriction requires its own hypotheses.

The initial-interior term is not automatically noise. A shell-only second-order law valid for arbitrary hidden initial pairs would require $\mathsf B_{si}=0$: changing $\mathbf b_n$ at fixed shell pair otherwise changes $\mathbf s_{n+1}$ by $\mathsf B_{si}\delta\mathbf b_n$. Conversely that block vanishing decouples the shell. The chosen ports are a candidate realization of part of the Time-Shell interface; this exact elimination does not establish that an arbitrary port selection is the physical projection $\operatorname{GravRead}$.



<!-- ATLAS-BEGIN AERA-V02-0003 -->
<figure class="atlas-figure" id="figure-2-2" data-atlas-id="AERA-V02-0003">
<img src="../assets/derived/0627c2c31dac88dc92ccdc0639c76199278014441bbc93bad5325ee4a2861f5a.svg" style="width:100%" alt="Left, two endpoint ports and five hidden sites on a path. Right, the exact recurrence tracks the full left-port amplitude while dropping memory changes the trace. Below, both kernel rows depend on memory lag." />
<figcaption><strong>Figure 2.2. The eliminated interior still carries memory.</strong> For a seven-site unit-weight path at GraphSpeed=0.5, the two endpoints are observed and five interior sites are eliminated. In path order the initial vector is $(0.2,0.5,-0.3,0.9,0.2,-0.6,0.1)$. Add $(0,0.1,0.02,-0.06,0.03,-0.04,0)$ to obtain the second vector. The exact $G_m$ recurrence and retained initial interior pair reconstruct both shell traces and the interior. The red trace discards interior memory and initial data, illustrating the information it loses. The inset displays the computed shell kernel. The source also admits a stationary Schur complement and a gapped static reduction; these use the same specified partition and require their inverses/gap. <span class="figure-conditions">Conditions: Finite fixed path graph; explicit initial pair in source code; zero forcing; no physical projector selection.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-4">§2.4</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0003 -->

### 2.5 Response, inverse response and a controlled reduction {#section-2-5}

Eliminating the interior variables yields the spectral Schur complement SurfaceDyn and the effective forcing SurfaceDrive on the surface. Where the inverse exists, SurfaceGreen gives the surface response to that forcing.

For a stationary mode, let $z=4\sin^2(\mathrm{StepPhase}/2)$. The block equation $(\mathrm{GraphDyn}-z\mathsf I)\widehat{\mathrm{GravMode}}=\mathrm{GraphForce}$ yields, where the indicated inverse exists,

$$\begin{align}
 \mathrm{SurfaceDyn}_\Sigma(z)
 &=\mathrm{GraphDyn}_{ss}-z\mathsf I
    -\mathrm{GraphDyn}_{si}(\mathrm{GraphDyn}_{ii}-z\mathsf I)^{-1}\mathrm{GraphDyn}_{is},\\
 \mathrm{SurfaceDrive}_{\mathrm{eff}}
 &=\mathrm{GraphForce}_s-\mathrm{GraphDyn}_{si}(\mathrm{GraphDyn}_{ii}-z\mathsf I)^{-1}\mathrm{GraphForce}_i,
 &\mathrm{SurfaceDyn}_\Sigma(z)\mathbf s&=\mathrm{SurfaceDrive}_{\mathrm{eff}},\\
 \mathrm{SurfaceGreen}_\Sigma(z)
 &=\mathrm{SurfaceDyn}_\Sigma(z)^{-1}
   =[(\mathrm{GraphDyn}-z\mathsf I)^{-1}]_{ss}.
\end{align} \tag{2.11}$$

The first line is obtained by solving the interior block for $\mathbf b$ and substituting it into the shell block. Thus $\mathrm{SurfaceDyn}_\Sigma$ is stiffness, whereas $\mathrm{SurfaceGreen}_\Sigma$ is a propagator; they are not interchangeable. Poles retain their actual initial, boundary and continuation prescriptions.

In the reduced surface response, SurfMassMat multiplies the negative spectral parameter in the expansion.

If every connected interior component touches the boundary and $\mathrm{GraphSpeed}>0$, $\mathrm{GraphDyn}_{ii}$ is positive definite. Put $a_{\min}=\lambda_{\min}(\mathrm{GraphDyn}_{ii})$. For $|z|<a_{\min}$,

$$\begin{align}
 \mathrm{SurfaceDyn}_\Sigma(0)
 &=\mathrm{GraphSpeed}^2((\mathrm{ERLap})_{ss}-(\mathrm{ERLap})_{si}(\mathrm{ERLap})_{ii}^{-1}(\mathrm{ERLap})_{is}),\\
 \mathrm{SurfaceDyn}_\Sigma(z)
 &=\mathrm{SurfaceDyn}_\Sigma(0)-z\mathrm{SurfMassMat}_{\mathrm{eff}}+\mathsf R_2(z),
 &\mathrm{SurfMassMat}_{\mathrm{eff}}&=\mathsf I+\mathrm{GraphDyn}_{si}\mathrm{GraphDyn}_{ii}^{-2}\mathrm{GraphDyn}_{is},\\
 \|\mathsf R_2(z)\|
 &\leq\frac{|z|^2\|\mathrm{GraphDyn}_{si}\|^2}
 {a_{\min}^3(1-|z|/a_{\min})}.
\end{align} \tag{2.12}$$

Expand $(\mathrm{GraphDyn}_{ii}-z\mathsf I)^{-1}$ as $\mathrm{GraphDyn}_{ii}^{-1}+z\mathrm{GraphDyn}_{ii}^{-2}
+z^2\mathrm{GraphDyn}_{ii}^{-3}(\mathsf I-z\mathrm{GraphDyn}_{ii}^{-1})^{-1}$ and substitute to obtain these expressions and the norm bound. The extra inertia is a Gram matrix, so $\mathrm{SurfMassMat}_{\mathrm{eff}}>0$. There is no uniform static reduction as the interior gap closes.

## 2.6 Continuity closure and the metric readout {#section-2-6}

Keep $q=\delta C$ as native continuity perturbation, rather than a connection difference. The supplied closure and readout are

$$\begin{align}
 \mathrm{FeedFix}&=\mathrm{CtyRedis}_C[\mathrm{MatterDrive}+\mathrm{GravCorr}(\mathrm{FeedFix})],
 &\mathrm{MatterDrive}&=\delta C_{\mathrm m},\\
 q_0&=\mathrm{CtyRedis}_C[\mathrm{MatterDrive}],
 &q_{n+1}&=\mathrm{CtyRedis}_C[\mathrm{MatterDrive}+\mathrm{GravCorr}(q_n)],\\
 h&=\operatorname{GravRead}(\mathrm{FeedFix}),
 &g&=\bar g+h.
\end{align} \tag{2.13}$$

The iteration is a supplied construction when admissible and convergent; its notation is not a convergence or uniqueness proof. The classical display map $\operatorname{GravRead}$ is the source $\mathrm{MetricProj}_T$, with the same scope used in the extended graviton treatment. The verified realization direction is Time-Shell projection to metric perturbation. A tensor/TT radiative restriction does not replace the full static metric sector.

At a differentiable branch of fixed points, with the background and other explicit parameters fixed, define

$$\begin{equation}
 \mathrm{MatterResp}_{\mathrm{resp}}=D\mathrm{CtyRedis}_C\big|_{\mathrm{MatterDrive}+\mathrm{GravCorr}(\mathrm{FeedFix})},
 \qquad
 \mathrm{LoopDeriv}=\mathrm{MatterResp}_{\mathrm{resp}}
                       D\mathrm{GravCorr}\big|_{\mathrm{FeedFix}}.
\end{equation} \tag{2.14}$$

Differentiation gives $\delta \mathrm{FeedFix}=\mathrm{MatterResp}_{\mathrm{resp}}\delta \mathrm{MatterDrive}
+\mathrm{LoopDeriv}\delta \mathrm{FeedFix}$. If the bounded inverse exists on the admitted perturbation space, then

$$\begin{equation}
 \delta g=D\operatorname{GravRead}\big|_{\mathrm{FeedFix}}
       (\mathsf I-\mathrm{LoopDeriv})^{-1}
       \mathrm{MatterResp}_{\mathrm{resp}}\delta \mathrm{MatterDrive}.
\end{equation} \tag{2.15}$$

In a Banach realization with $\|\mathrm{LoopDeriv}\|<1$, the inverse is its convergent Neumann series. This is a sufficient condition on a supplied instance, not a claimed universal stability bound. Additional explicit source, boundary or background dependence contributes additional derivative terms.



<!-- ATLAS-BEGIN AERA-V02-0004 -->
<figure class="atlas-figure" id="figure-2-3" data-atlas-id="AERA-V02-0004">
<img src="../assets/derived/0a394ee1dc38cc2ab3b7fd389bf23eb4ca5d017e7945f497a89b864130895aa9.svg" style="width:100%" alt="Continuity closure and its response" />
<figcaption><strong>Figure 2.3. Continuity closure and its response.</strong> Take the redistribution map $\mathrm{CtyRedis}_C=I$ to be the identity, the gravitational feedback $\mathrm{GravCorr}(q)=\mathrm{LoopDeriv}\,q$ with $\mathrm{LoopDeriv}=\operatorname{diag}(0.25,0.50,0.72)$, and the source $\mathrm{MatterDrive}=(0.15,0.13,0.07)$. The error $e_0$ is the initial displacement from the fixed point. The state-space trajectory converges to the calculated fixed point and obeys the displayed contraction bound. The response inverse is checked against its Neumann series. This explicit instance illustrates the conditional source theorem; it does not make every native closure contractive or evaluate an unspecified Time-Shell readout map. <span class="figure-conditions">Conditions: A finite three-dimensional real realization; Euclidean norm; all parameters dimensionless.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-6">§2.6</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0004 -->

### 2.7 An explicit ER metric realization and its restricted inverse {#section-2-7}

The circular phase $\mathrm{PhaseField}$ is read modulo $2\pi$. The array $\mathrm{ChanCovects}$ has four spacetime rows and one covector column per ER channel. Its channel contraction uses $W$.

For a supplied phase $\mathrm{PhaseField}:M\to\mathbb R/(2\pi\mathbb Z)$, ER covector array $\mathrm{ChanCovects}_{\mu i}=\Xi_{\mu i}=\xi^{(i)}_\mu$ and chromatic metric contribution, the recovered realization reads

$$\begin{equation}
 g=g^{(0)}+\alpha\,d\,\mathrm{PhaseField}\,d\,\mathrm{PhaseField}^\mathsf T
             +g^{(\chi)}+\mathrm{AdjGain}\,\mathrm{ChanCovects} W\mathrm{ChanCovects}^\mathsf T.
\end{equation} \tag{2.16}$$

Here $d\,\mathrm{PhaseField}$ is understood through compatible local lifts of the circular phase. The expression does not reconstruct winding or global phase data from its squared gradient. $\mathrm{ChanCovects}$ has four spacetime rows and one column per ER channel; channel count is not the dimension of the upstream native structure. The covectors and $g^{(\chi)}$ must be supplied by their actual realizations, not fitted retrospectively just to match a desired metric.

Subtract a common reference instance while holding $\mathrm{ChanCovects}$, $\mathrm{AdjGain}$ and the background fixed. With $v=d\,\mathrm{PhaseField}$,

$$\begin{equation}
 g=g_{\mathrm{ref}}
   +\alpha(vv^\mathsf T-v_{\mathrm{ref}}v_{\mathrm{ref}}^\mathsf T)
   +\Delta g^{(\chi)}
   +\mathrm{AdjGain}\,\mathrm{ChanCovects}(W-W_{\mathrm{ref}})\mathrm{ChanCovects}^\mathsf T.
\end{equation} \tag{2.17}$$

This subtraction prevents adding an already present reference ER contribution twice. It does not set $g^{(\chi)}=0$ merely because a chromatic amplitude vanishes. The local symbols $v$ and $v_{\mathrm{ref}}$ in this subsection are phase-gradient covectors, not History or a new native object. Define the metric remainder

$$\begin{equation}
 \Delta g_{\mathrm{ER}}
 =g-g_{\mathrm{ref}}
 -\alpha(vv^\mathsf T-v_{\mathrm{ref}}v_{\mathrm{ref}}^\mathsf T)
 -\Delta g^{(\chi)}.
\end{equation} \tag{2.18}$$

**Proposition --- Inverse of a fixed four-channel metric map.**

Fix the non-ER context, a nonzero $\mathrm{AdjGain}$ and a real invertible $4\times4$ array $\mathrm{ChanCovects}$. On symmetric entrywise-nonnegative $W$ producing admitted Lorentzian metrics, Equation (2.17) is inverted by

$$\begin{equation}
 W=W_{\mathrm{ref}}+\mathrm{AdjGain}^{-1}
               \Xi^{-1}\Delta g_{\mathrm{ER}}\Xi^{-\mathsf T}.
\end{equation} \tag{2.19}$$

The target domain consists exactly of metrics whose recovered weights satisfy these conditions and any further native restrictions.

**Proof.**

Substituting the metric remainder into Equation (2.19) cancels $\mathrm{AdjGain}$, $\mathrm{ChanCovects}$ and $\Xi^\mathsf T$, leaving $W$. Conversely, substituting the displayed inverse into Equation (2.17) returns $\Delta g_{\mathrm{ER}}$ and therefore $g$. Congruence preserves symmetry. Entrywise nonnegativity and Lorentzian signature are checked on the domain; they do not follow from this cancellation. ◻

For a single constant graph the recovered $W$ must also be constant across the region. More than four channels can leave a nontrivial kernel of $W\mapsto\mathrm{ChanCovects} W\mathrm{ChanCovects}^\mathsf T$. The four-channel theorem is thus not a microscopic uniqueness theorem for all ER networks. Phase, chromatic and other retained fields remain part of the tuple being translated.



To obtain ERMetricInc, the ER part of the metric change, contract the weight difference against the two covector arrays and apply the coupling factor.

<!-- ATLAS-BEGIN AERA-V02-0005 -->
<figure class="atlas-figure" id="figure-2-4" data-atlas-id="AERA-V02-0005">
<img src="../assets/derived/4690a0e8aa2455294c2fa07be4b31a2489b1ddb4c96156bf1bb24d2b66f883e7.svg" style="width:100%" alt="A four-channel metric map with an exact return" />
<figcaption><strong>Figure 2.4. A four-channel metric map with an exact return.</strong> The declared nonsingular four-by-four covector array and AdjGain=0.12 transform a symmetric entrywise-positive W relative to W<sub>ref</sub>=I. The reference metric is diag(-1,1,1,1); phase and chromatic increments are zero in this example. The resulting metric has one negative and three positive eigenvalues. Applying the exact inverse returns W. Tetrahedral placement illustrates channels, and edge color/width represents the declared weights; self-weights are included in the recovered matrix. The construction requires the fixed non-ER context and does not invert arbitrary many-channel histories. Matrix annotations are rounded to two decimal places; the reproducible calculations retain full precision. <span class="figure-conditions">Conditions: Numerical arrays supplied in render_foundations.py; reference contribution subtracted once; admitted signature checked.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-7">§2.7</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0005 -->

### 2.8 Exact downstream geometry {#section-2-8}

Assume $g=\bar g+h$ is an admitted smooth Lorentzian metric on the same domain as $\bar g$. Denote their Levi--Civita connections by $\nabla$ and $\bar\nabla$. The connection difference is the tensor

$$\begin{equation}
 K^\rho{}_{\mu\nu}
 =\Gamma^\rho{}_{\mu\nu}[g]-\bar\Gamma^\rho{}_{\mu\nu}
 =\frac12g^{\rho\sigma}
 \left(\bar\nabla_\mu h_{\nu\sigma}
      +\bar\nabla_\nu h_{\mu\sigma}
      -\bar\nabla_\sigma h_{\mu\nu}\right).
\end{equation} \tag{2.20}$$

To derive it, subtract the two compatibility equations and use torsion-free symmetry: $\bar\nabla_\mu g_{\nu\sigma}
=K^\lambda{}_{\mu\nu}g_{\lambda\sigma}
+K^\lambda{}_{\mu\sigma}g_{\nu\lambda}$. Add the $\mu,\nu$ permutations, subtract the $\sigma$ derivative, and contract with $g^{\rho\sigma}/2$. Since $\bar\nabla\bar g=0$, this gives Equation (2.20).

The full connection $\Gamma$ is compared with the reference connection $\bar\Gamma$ in the same coordinates. Their difference is the tensor $K$.

Substituting $\Gamma=\bar\Gamma+K$ into the curvature definition gives

$$\begin{align}
 R^\rho{}_{\sigma\mu\nu}[g]
 ={}&\bar R^\rho{}_{\sigma\mu\nu}
   +\bar\nabla_\mu K^\rho{}_{\nu\sigma}
   -\bar\nabla_\nu K^\rho{}_{\mu\sigma}\notag\\
 &+K^\rho{}_{\mu\lambda}K^\lambda{}_{\nu\sigma}
   -K^\rho{}_{\nu\lambda}K^\lambda{}_{\mu\sigma},\\
 R_{\sigma\nu}&=R^\rho{}_{\sigma\rho\nu},
 &R&=g^{\sigma\nu}R_{\sigma\nu},
 &G_{\mu\nu}&=R_{\mu\nu}-\frac12Rg_{\mu\nu}.
\end{align} \tag{2.21}$$

The pure background terms, derivative and cross terms, and remaining quadratic terms give the three groups in the first equation. The inverse metric is the full $g^{-1}$. These identities do not neglect powers of $h$. If the supplied native projection is known only to first order, exact curvature of the chosen $\bar g+h$ does not prove that omitted native higher-order metric terms vanish.

## 2.9 The source is a sector tensor {#section-2-9}

The retained construction is sector-based. On a branch where the actions and fields are supplied, the Hilbert definition is

$$\begin{equation}
 T^{(s)}_{\mu\nu}
 =-\frac{2}{\sqrt{-g}}\frac{\delta S_s}{\delta g^{\mu\nu}},
 \qquad
 T_{\mu\nu}=T^{(\tau)}_{\mu\nu}+T^{(\chi)}_{\mu\nu}
             +T^{(ER)}_{\mu\nu}+T^{(\mathrm{matter})}_{\mu\nu}.
\end{equation} \tag{2.22}$$

This sum is the uncoupled-sector form: a retained interaction action contributes its own metric variation. A scalar native energy or mass does not determine all components of $T_{\mu\nu}$, its directional fluxes, or its matter state.

Here τ denotes the phase field and β its kinetic coefficient. The action below fixes the local normalization of the potential.

$$\begin{equation}
 S_\tau=-\frac12\int_Md^4x\sqrt{-g}
       \left[\beta g^{\rho\sigma}\partial_\rho\tau\partial_\sigma\tau
                    +V(\tau)\right].
\end{equation} \tag{2.23}$$

Write $\mathrm{ChromField}=\boldsymbol\chi$ for the seven-component vector with entries $\mathrm{ChromField}_a=\chi_a$, $a=1,\ldots,7$. In the isolated chromatic sector, write $\mathcal L_\chi=\mathrm{ChromLag}$ for the action density. Take a symmetric field-space metric $\mathrm{ChromMetric}^{ab}(\mathrm{ChromField})$ independent of the spacetime metric under this variation, and

$$\begin{equation}
 \mathrm{ChromLag}=-\frac12\mathrm{ChromMetric}^{ab}(\mathrm{ChromField})g^{\rho\sigma}
                 \partial_\rho\mathrm{ChromField}_a\partial_\sigma\mathrm{ChromField}_b
                 -U(\mathrm{ChromField}),
 \qquad S_\chi=\int_Md^4x\sqrt{-g}\,\mathrm{ChromLag}.
\end{equation} \tag{2.24}$$

Using $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$ and holding the fields fixed in the metric variation yields

$$\begin{align}
 T^{(\tau)}_{\mu\nu}
 &=\beta\partial_\mu\tau\partial_\nu\tau
 -\frac12g_{\mu\nu}
       \left[\beta g^{\rho\sigma}\partial_\rho\tau\partial_\sigma\tau
                          +V(\tau)\right],\\
 T^{(\chi)}_{\mu\nu}
 &=\mathrm{ChromMetric}^{ab}(\mathrm{ChromField})\partial_\mu\mathrm{ChromField}_a\partial_\nu\mathrm{ChromField}_b
                        +g_{\mu\nu}\mathrm{ChromLag}.
\end{align} \tag{2.25}$$

For each Lagrangian, the derivative of its kinetic contraction supplies the first term and the determinant variation supplies the displayed metric term. In particular the chromatic sign is the current corrected plus sign. For a spatially homogeneous chromatic field in coordinates with unit lapse and zero shift, the time direction is the future unit normal. The same expression then gives $T^{(\chi)}_{00}=\tfrac12\mathrm{ChromMetric}^{ab}\dot{\mathrm{ChromField}}_a\dot{\mathrm{ChromField}}_b+U$. With nonzero shift, use the normal contraction in (2.122) for the density. Unit lapse alone leaves the spatial contribution to the coordinate time vector in (2.121).

The displayed phase action selects the potential $W_\tau=V/2$. The complete phase--chromatic variation, interaction stress, kinetic matrix and conservation identity are supplied in the retained treatment of the coupled scalar action. The isolated stress tensor above is its uncoupled restriction; it must not be substituted for the full interacting tensor.

The source retains $S_{ER}$ and the original matter action rather than replacing them by a free-scalar completion or by a target-derived source. Evaluation of their contributions requires their actual functional data and admissible fields. In particular, defining $T=(G+\Lambda g)/\kappa$ would turn a source test into an identity and is not an allowed construction. The exact-GR branch instead carries the independent conditions

$$\begin{equation}
 G_{\mu\nu}[g]+\Lambda g_{\mu\nu}-\kappa T_{\mu\nu}=0,
 \qquad \nabla_\mu T^{\mu\nu}=0,
 \qquad \Delta_{\mathrm{source}}[g,T]=0.
\end{equation} \tag{2.26}$$

Here $\Delta_{\mathrm{source}}$ is the source's projected correction operator, retaining its stable historical identity. These are branch conditions, not consequences of merely writing the fixed point or encoding a metric.

### 2.10 The complete interacting scalar action {#section-2-10}

PhaseKin is the phase–phase entry of the kinetic matrix. It remains a free coefficient in the general action. The unit value applies to the illustrative calculation after (2.34). PhaseMix denotes the coupling between the phase and chromatic gradients.

The coupled action retains the full field dependence of one phase and seven real chromatic coordinates. Here $\tau=\mathrm{PhaseSlot}$ and $\boldsymbol\chi=(\chi_1,\ldots,\chi_7)$ with $\chi_a=\mathrm{ChromField}_a$ for $a=1,\ldots,7$. These labels refer to field components, distinct from organizational chirality. Write $u_\mu=\partial_\mu\mathrm{PhaseSlot}$, $v_{a\mu}=\partial_\mu\mathrm{ChromField}_a$, and $b^a=\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)\mathrm{ChromField}_b$. This field-space coefficient is the $J^a$ of the phase variation following (1.121), so $J^a=b^a$ on this branch. It is distinct from native Bandwidth. On a smooth Lorentzian region of signature $(-+++)$, with $c=1$, the adopted density is

$$\begin{aligned}
\mathcal L_s={}&-\frac{\mathrm{PhaseKin}}2u_\mu u^\mu-W_\tau(\mathrm{PhaseSlot})
-\frac12\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)v_{a\mu}v_b{}^\mu-U(\boldsymbol\chi)
-\mathrm{PhaseMix} b^a u_\mu v_a{}^\mu,\\
W_\tau&=\zeta V,\qquad \zeta=\tfrac12\quad\text{for the displayed Module 4 action}.
\end{aligned} \tag{2.27}$$

The separately supplied action with $-V$ has $\zeta=1$. It is an alternative branch with its own declared potential; no universal default changes one branch into the other. The equations below apply to either explicitly selected branch through $W_\tau$. A local real lift of the phase suffices for variation. A global circle-valued phase requires a compatible periodic potential and chart transitions. The seven real chromatic components, symmetric differentiable $\mathrm{ChromMetric}^{ab}$, constant $\mathrm{PhaseKin},\mathrm{PhaseMix}$, and independently varied metric are retained. Boundary terms vanish for compactly supported variations, or must be controlled by an explicit boundary prescription.

In (2.27–28), s labels the complete scalar sector and “mix” labels its interaction term. Vary the metric before substituting a native metric construction. Differentiating each inverse-metric contraction and using $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}g_{\mu\nu}\delta g^{\mu\nu}$ gives

$$\begin{aligned}
T^{s}_{\mu\nu}={}&\mathrm{PhaseKin} u_\mu u_\nu+\mathrm{ChromMetric}^{ab}v_{a\mu}v_{b\nu}
+\mathrm{PhaseMix} b^a(u_\mu v_{a\nu}+u_\nu v_{a\mu})+g_{\mu\nu}\mathcal L_s,\\
T^{\mathrm{mix}}_{\mu\nu}={}&\mathrm{PhaseMix} b^a[u_\mu v_{a\nu}+u_\nu v_{a\mu}-g_{\mu\nu}(u\cdot v_a)].
\end{aligned} \tag{2.28}$$

In particular, the interaction stress cannot be omitted from the total or counted once in each uncoupled sector. The chromatic contribution retains the authorized plus sign $+g_{\mu\nu}\mathcal L_\chi$. This tensor follows from the supplied matter action, without defining it from the Einstein tensor.

Define the residuals by $\delta S_s=\int\sqrt{-g}(\mathrm{EL}_\tau\delta\mathrm{PhaseSlot}+\mathrm{EL}_{\chi_c}\delta\mathrm{ChromField}_c)\,d^4x$ at fixed metric. Integration by parts of $\partial\mathcal L_s/\partial u_\mu=-\mathrm{PhaseKin} u^\mu-\mathrm{PhaseMix} b^av_a{}^\mu$ yields

$$\mathrm{EL}_\tau=\mathrm{PhaseKin}\Box\mathrm{PhaseSlot}-W_\tau'(\mathrm{PhaseSlot})+\mathrm{PhaseMix}\nabla_\mu(b^a\partial^\mu\mathrm{ChromField}_a)=0. \tag{2.29}$$

For constant $\mathrm{ChromMetric}$, the last term is $\mathrm{PhaseMix}\,\mathrm{ChromMetric}^{ab}(\mathrm{ChromField}_b\Box\mathrm{ChromField}_a+\partial_\mu\mathrm{ChromField}_b\partial^\mu\mathrm{ChromField}_a)$. For a variable field-space metric $\mathrm{ChromMetric}$, the derivative also acts on $\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)$. Neither term may be dropped merely by changing the normalization of $V$.

For each field coordinate $\mathrm{ChromField}_c$, let $\partial_c$ mean field-space differentiation. Varying both gradients and all explicit coefficient dependence gives

$$\begin{aligned}
\mathrm{EL}_{\chi_c}={}&\nabla_\mu\big(\mathrm{ChromMetric}^{cb}\partial^\mu\mathrm{ChromField}_b+\mathrm{PhaseMix} b^c\partial^\mu\mathrm{PhaseSlot}\big)
-\frac12(\partial_c\mathrm{ChromMetric}^{ab})\partial_\mu\mathrm{ChromField}_a\partial^\mu\mathrm{ChromField}_b\\
&-\partial_cU-\mathrm{PhaseMix}(\partial_cb^a)\partial_\mu\mathrm{PhaseSlot}\partial^\mu\mathrm{ChromField}_a=0,\\
\partial_cb^a={}&(\partial_c\mathrm{ChromMetric}^{ab})\mathrm{ChromField}_b+\mathrm{ChromMetric}^{ac}.
\end{aligned} \tag{2.30}$$

The first line's divergence comes from the chromatic gradient variation; the remaining terms arise from $\mathrm{ChromMetric}$, $U$, and $b$. Thus this expression retains the full nonlinear field-space metric dependence. For constant symmetric $\mathrm{ChromMetric}$, expanding the divergence cancels the two mixed first-gradient terms because $\mathrm{ChromMetric}^{ca}=\mathrm{ChromMetric}^{ac}$, leaving

$$\mathrm{EL}_{\chi_c}=\mathrm{ChromMetric}^{cb}\Box\mathrm{ChromField}_b-\partial_cU+\mathrm{PhaseMix} b^c\Box\mathrm{PhaseSlot}=0. \tag{2.31}$$

The phase backreaction remains. The originally printed reduced phase--chromatic equations are superseded as equations of motion of (2.27). They are preserved in historical provenance, not simultaneously enforced: at $\mathrm{ChromMetric}=I$, $V=U=0$, $\mathrm{PhaseSlot}=0$, $\chi_1=x$, with other components zero on a Minkowski patch, both printed residuals vanish whereas (2.29) equals $\mathrm{PhaseMix}$. On the same Minkowski patch retain the identity chromatic metric and vanishing potentials. Set $\mathrm{PhaseSlot}=t^2$ and take $\chi_1$ constant with components 2 through 7 zero. The first residual on the left of (2.31) is $-2\mathrm{PhaseMix}\,\chi_1$, a contribution omitted from the earlier equation. The other six residuals vanish. These fixed-background tests establish the action/equation discrepancy; neither configuration is asserted to solve the coupled Einstein equation. No unknown ER term is invented to cancel it.

FieldKin pairs gradients of the phase and the seven chromatic fields. The last line of (2.32) identifies the local coefficients used in the scalar calculations around (2.25), (2.239a) and (2.342a).

The full scalar calculation has a compact check. Let $\phi^I=(\mathrm{PhaseSlot},\chi_1,\ldots,\chi_7)$, $P=W_\tau+U$, and regard $b$ as its seven-component coefficient column. Then

$$\begin{aligned}
\mathrm{FieldKin}&=\begin{pmatrix}\mathrm{PhaseKin}&\mathrm{PhaseMix} b^{\mathsf T}\\\mathrm{PhaseMix} b&\mathrm{ChromMetric}\end{pmatrix},\qquad
\mathcal L_s=-\tfrac12\mathrm{FieldKin}_{IJ}\partial_\mu\phi^I\partial^\mu\phi^J-P,\\
\mathrm{EL}_I&=\nabla_\mu(\mathrm{FieldKin}_{IJ}\partial^\mu\phi^J)
-\tfrac12(\partial_I\mathrm{FieldKin}_{JL})\partial_\mu\phi^J\partial^\mu\phi^L-\partial_IP,\\
\beta&=\mathrm{PhaseKin},\qquad \gamma=\mathrm{PhaseMix},\qquad
G=\mathrm{ChromMetric},\qquad K=\mathrm{FieldKin}.
\end{aligned} \tag{2.32}$$

Here $\mathrm{FieldKin}$ is an eight-dimensional field-space kinetic matrix, not another spacetime metric. Direct differentiation of $T^s_{\mu\nu}=\mathrm{FieldKin}_{IJ}\partial_\mu\phi^I\partial_\nu\phi^J+g_{\mu\nu}\mathcal L_s$ gives

$$\nabla^\mu T^s_{\mu\nu}=\mathrm{EL}_I\partial_\nu\phi^I. \tag{2.33}$$

To see the cancellation, differentiate the first gradient product and $\mathcal L_s$: the two second-derivative terms cancel by symmetry of $\mathrm{FieldKin}$ and commutation of covariant derivatives on scalars. The remaining coefficient derivatives combine into $-\tfrac12\partial_I\mathrm{FieldKin}_{JL}$ and the divergence in (2.32). This is an off-shell identity. All eight scalar equations imply conservation of this isolated coupled sector; conservation alone cannot imply eight scalar equations because their gradients need not distinguish all residuals. If additional sectors contribute to scalar variations, their residuals and stresses must be added before claiming total on-shell conservation.

Kinetic admissibility is also coupled. At a fixed field point with $\mathrm{ChromMetric}\succ0$, completion of the square gives, for real $u$ and $v\in\mathbb R^7$,

$$\begin{aligned}
\begin{pmatrix}u&v^{\mathsf T}\end{pmatrix}\mathrm{FieldKin}\binom{u}{v}
&=(v+\mathrm{PhaseMix}\,\mathrm{ChromMetric}^{-1}bu)^{\mathsf T}\mathrm{ChromMetric}(v+\mathrm{PhaseMix}\,\mathrm{ChromMetric}^{-1}bu)+\sigma u^2,\\
\sigma&=\mathrm{PhaseKin}-\mathrm{PhaseMix}^2b^{\mathsf T}\mathrm{ChromMetric}^{-1}b,
\qquad \mathrm{FieldKin}\succ0\ \Longleftrightarrow\ \mathrm{ChromMetric}\succ0\ \text{and}\ \sigma>0.
\end{aligned} \tag{2.34}$$

Since $b=\mathrm{ChromMetric}\chi$, $\sigma=\mathrm{PhaseKin}-\mathrm{PhaseMix}^2\chi^{\mathsf T}\mathrm{ChromMetric}\chi$. For constant positive-definite $\mathrm{ChromMetric}$, finite positive $\mathrm{PhaseKin}$, and nonzero $\mathrm{PhaseMix}$, this restricts the field domain to an ellipsoidal region; it cannot hold on all $\mathbb R^7$. At $\sigma=0$, the kinetic matrix is degenerate, not an ordinary healthy branch. Uniform control requires an admitted field region with a positive lower eigenvalue bound. Positive $\mathrm{ChromMetric}$ and $\mathrm{PhaseKin}$ separately do not suffice: $\mathrm{ChromMetric}=I$, $\mathrm{PhaseKin}=\mathrm{PhaseMix}=1$, and $\|\chi\|>1$ fail the Schur test.

For an explicit dimensionless illustration, choose $\mathrm{ChromMetric}=I_7$, $\mathrm{PhaseKin}=1$, and choose the first chromatic basis direction parallel to $\chi$. Write $z=|\mathrm{PhaseMix}|\|\chi\|$. Orthogonal chromatic directions contribute six eigenvalues equal to one. The remaining two-dimensional block has characteristic polynomial $(1-k)^2-z^2$, hence eigenvalues $k_\pm=1\pm z$. This reproduces the Schur boundary $z=1$ directly. The example is a field-space calculation, not an inferred physical parameter value or a spacetime trajectory.



<!-- ATLAS-BEGIN AERA-V02-0007 -->
<figure class="atlas-figure" id="figure-2-5" data-atlas-id="AERA-V02-0007">
<img src="../assets/derived/508b5412234f6357146c9112d9d135ba098225658a1a705800602c6d66b8cc01.svg" style="width:100%" alt="Left, a three-coordinate slice of the seven-ball. Right, the two changing kinetic eigenvalues are 1 plus z and 1 minus z. Six stay at one. The lower branch reaches zero at the dotted boundary z = 1." />
<figcaption><strong>Figure 2.5. The coupled kinetic domain has a boundary.</strong> For the source diagnostic ChromMetric=I<sub>7</sub> and PhaseKin=1, two eigenvalues are 1±z while six remain one, with z=|PhaseMix| ||ChromField||. A three-coordinate section of the seven-dimensional admissible ball accompanies the exact spectrum. At z=1 the matrix is degenerate. Positive kinetic energy alone does not establish a potential minimum, nonlinear stability, a spacetime metric or an observed effect. <span class="figure-conditions">Conditions: Source-selected dimensionless spectrum; three-dimensional geometric slice only; no physical coupling calibration.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-10">§2.10</a><div class="retained-interpretation">Dimensionless kinetic spectrum for ChromMetric = I and PhaseKin = 1. The two coupled eigenvalues are 1 + z and 1 - z; six transverse eigenvalues remain one. The shaded positive region terminates at degeneracy. No initial or boundary value problem is solved by this field-space diagnostic.</div></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0007 -->



Positive kinetic energy is not a proof of a potential minimum, nonlinear stability, global existence or empirical validity. Around a constant stationary background with $\partial_IP=0$, local normal modes use the full potential Hessian and the background kinetic matrix; field-dependent backgrounds also require the derivative and connection terms of (2.32). A full native ER action and its variation remain separate source inputs. No completion of the square is installed as a replacement native scalar or ER model. These results adopt the supplied endpoint action derivation for its specified action, while preserving the current native graviton closure and the restricted represented-readable equivalence of Chapter 2.



<!-- ATLAS-BEGIN AERA-V02-0006 -->
<figure class="atlas-figure" id="figure-2-6" data-atlas-id="AERA-V02-0006">
<img src="../assets/derived/c92be75d7fac32ed42ec2a48a1698dc02ec0185f2ea1292b11edc7418b29f4ac.svg" style="width:100%" alt="The source retains its interaction stress" />
<figcaption><strong>Figure 2.6. The source retains its interaction stress.</strong> Inputs and calculations appear in the Figure Companion, entry 2.6. At a declared Minkowski field point with PhaseKin = 1, ChromMetric = I₇ and PhaseMix = 0.4, the scalar tensor is computed by metric variation of the complete action. The phase, chromatic and mixed tensors add exactly. FieldKin acts on one phase and seven chromatic coordinates. The example supplies the field gradients and potential values independently of the metric. This off-shell example supplies no many-mote Hamiltonian, extra ER stress, semiclassical renormalization prescription, or automatic Einstein solution. On-shell scalar conservation uses all eight field residuals through equation (2.33). Matrix annotations are rounded to two decimal places; the reproducible calculations retain full precision. <span class="figure-conditions">Conditions: Flat chart signature (-,+,+,+); β (PhaseKin) = 1; ChromMetric = I₇; stated field gradients and potentials; c=1.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-10">§2.10</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0006 -->

## 2.11 Genesis--GR translation and the exact return {#section-2-11}

Let $V_G$ be the admitted real rank-four gravitational bundle with evaluated native metric $k$, selected connection $\mathcal C$, and evaluated source $\mathrm{FrameSource}_G$. Supply the smooth anchor $\mathrm{GenAnchor}:V_G\to TM$ satisfying $\mathrm{GenAnchor}([u,v]_G)=[\mathrm{GenAnchor}\,u,\mathrm{GenAnchor}\,v]$. In local frames set

$$\begin{equation}
 \mathrm{GenAnchor}(e_a)=(\mathsf A_{\mathrm{fr}})^\mu{}_a\partial_\mu,
 \qquad \mathsf B_{\mathrm{fr}}=\mathsf A_{\mathrm{fr}}^{-1}.
\end{equation} \tag{2.35}$$

The frame matrices are representation context. They are neither native energy nor the Time-Shell projection. Translation acts by $\mathsf A_{\mathrm{fr}}$ on each contravariant slot and $\mathsf B_{\mathrm{fr}}^\mathsf T$ on each covariant slot; the inverse uses $\mathsf B_{\mathrm{fr}}$ and $\mathsf A_{\mathrm{fr}}^\mathsf T$. Thus

$$\begin{align}
 g&=\mathsf B_{\mathrm{fr}}^\mathsf T k\mathsf B_{\mathrm{fr}},
 &k&=\mathsf A_{\mathrm{fr}}^\mathsf T g\mathsf A_{\mathrm{fr}},\\
 T^{\mathrm{up}}&=\mathsf A_{\mathrm{fr}}\mathrm{FrameSource}_G^{\mathrm{up}}
                      \mathsf A_{\mathrm{fr}}^\mathsf T,
 &\mathrm{FrameSource}_G^{\mathrm{up}}&=\mathsf B_{\mathrm{fr}}T^{\mathrm{up}}
                      \mathsf B_{\mathrm{fr}}^\mathsf T.
\end{align} \tag{2.36}$$

**Proposition --- Two-way tensor and connection correspondence.**

Under the smooth-domain assumptions stated at the start of this chapter, the maps $\rho$ and $L$ defined slotwise are two-sided on admitted tensor sections and preserve their tensor operations. They intertwine the selected native connection with the Levi--Civita connection of $g$.

**Proof.**

Every upper-slot round trip contains $\mathsf B_{\mathrm{fr}}
\mathsf A_{\mathrm{fr}}$ or its reverse. Every lower-slot round trip has the corresponding transpose identity. These cancel slot by slot, proving $L\rho=\mathrm{id}$ and $\rho L=\mathrm{id}$. A paired upper/lower contraction cancels the same matrices. Addition, products and permutations are preserved by multilinearity; metric inversion is preserved by uniqueness of the inverse.

Define $D_XY=\mathrm{GenAnchor}(\mathcal C_{\mathrm{GenAnchor}^{-1}X}(\mathrm{GenAnchor}^{-1}Y))$. Bracket compatibility and native zero torsion imply $D_XY-D_YX-[X,Y]=0$. Native metric compatibility, with $g(X,Y)=k(\mathrm{GenAnchor}^{-1}X,\mathrm{GenAnchor}^{-1}Y)$, gives $Xg(Y,Z)=g(D_XY,Z)+g(Y,D_XZ)$. Levi--Civita uniqueness therefore gives $D=\nabla^g$ and

$$\begin{equation}
 \mathrm{GenAnchor}(\mathcal C_uv)=\nabla_{\mathrm{GenAnchor}(u)}(\mathrm{GenAnchor}\,v).
\end{equation} \tag{2.37}$$

Covector differentiation follows by differentiating the evaluation pairing; the Leibniz rule then extends the identity to every tensor product and linear combination. Repetition proves it for every finite order of covariant differentiation on the same smooth domain. ◻

The connection formula retains the derivative of the frame. Writing $\mathcal C_\mu=(\mathsf B_{\mathrm{fr}})^a{}_\mu\mathcal C_a$,

$$\begin{align}
 \Gamma_\mu
 &=\mathsf A_{\mathrm{fr}}\mathcal C_\mu\mathsf B_{\mathrm{fr}}
   -(\partial_\mu\mathsf A_{\mathrm{fr}})\mathsf B_{\mathrm{fr}},\\
 \mathcal C_\mu
 &=\mathsf B_{\mathrm{fr}}\Gamma_\mu\mathsf A_{\mathrm{fr}}
   +\mathsf B_{\mathrm{fr}}(\partial_\mu\mathsf A_{\mathrm{fr}}).
\end{align} \tag{2.38}$$

NativeCurv measures the curvature of the native connection in the chosen frame.

These follow by differentiating $\mathrm{GenAnchor}\,v$ in Equation (2.37); substitution proves both round trips. On frame coefficients write $D_a=(\mathsf A_{\mathrm{fr}})^\mu{}_a\partial_\mu$ for the directional derivative. It acts entry by entry on the coefficient matrices below. The connection $D_XY$ above acts on vector fields. For a noncoordinate native frame with $[e_a,e_b]_G=f^c{}_{ab}e_c$, curvature is

$$\begin{equation}
 (\mathrm{NativeCurv})_{ab}
 =D_a\mathcal C_b-D_b\mathcal C_a
   +[\mathcal C_a,\mathcal C_b]-f^c{}_{ab}\mathcal C_c.
\end{equation} \tag{2.39}$$

Dropping the final term would silently assume a coordinate frame.

The source curvature commutator translates term by term through Equation (2.37):

$$\begin{equation}
 \mathrm{GenAnchor}(\mathrm{NativeCurv}(u,v)w)=R^g(\mathrm{GenAnchor}\,u,\mathrm{GenAnchor}\,v)(\mathrm{GenAnchor}\,w).
\end{equation} \tag{2.40}$$

In the native equation GenCosm corresponds to the cosmological constant, while GenCouple weights the gravitational source.

Contractions therefore give $\rho(\operatorname{Ric}_G)=\operatorname{Ric}[g]$, $\rho(\operatorname{FrameScalar}_G)=R[g]$ and $\rho(\operatorname{FrameEin}_G)=G[g]$. For matched constant $\Lambda,\kappa$,

$$\begin{equation}
 \rho(\operatorname{FrameEin}_G+\mathrm{GenCosm} k-\mathrm{GenCouple}\,\mathrm{FrameSource}_{G,\mathrm{down}})
     =G[g]+\Lambda g-\kappa T.
\end{equation} \tag{2.41}$$

Faithfulness makes zero residual equivalent on the two represented sides. It does not generate a vanishing residual from an unspecified native update.

### 2.12 Flux, conservation and retained matter {#section-2-12}

If local directional flux densities exist, let $\mathrm{FluxProbes}_G$ contain four independent conormal probes and $\mathrm{FluxNative}_G$ the corresponding momentum-flux columns. The supplied flux relation and decoder are

$$\begin{equation}
 \mathrm{FluxNative}_G=\mathrm{FrameSource}_G^{\mathrm{up}}\mathrm{FluxProbes}_G,
 \qquad \mathrm{FrameSource}_G^{\mathrm{up}}=\mathrm{FluxNative}_G\mathrm{FluxProbes}_G^{-1}.
\end{equation} \tag{2.42}$$

FluxGR collects the momentum-flux columns in the gravitational frame.

Under $\mathsf N_{\mathrm{GR}}=\mathsf B_{\mathrm{fr}}^\mathsf T\mathrm{FluxProbes}_G$ and $\mathrm{FluxGR}_{\mathrm{GR}}=\mathsf A_{\mathrm{fr}}\mathrm{FluxNative}_G$,

$$\begin{equation}
 T^{\mathrm{up}}\mathsf N_{\mathrm{GR}}
 =\mathsf A_{\mathrm{fr}}\mathrm{FrameSource}_G^{\mathrm{up}}
     \mathsf A_{\mathrm{fr}}^\mathsf T
     \mathsf B_{\mathrm{fr}}^\mathsf T\mathrm{FluxProbes}_G
 =\mathrm{FluxGR}_{\mathrm{GR}}.
\end{equation} \tag{2.43}$$

The operation $\operatorname{Div}_G$ takes the divergence of the native source. After translation by $\rho$, the index $\mu$ is contracted on the right and $\nu$ labels the remaining covector component.

The flux law, not merely its tensor name, is preserved. A finite total transfer does not supply a smooth pointwise density without the stated refinement hypotheses. Divergence translates as a covector,

$$\begin{equation}
 \rho(\operatorname{Div}_G \mathrm{FrameSource}_G)_\nu=\nabla^\mu T_{\mu\nu}.
\end{equation} \tag{2.44}$$

Raising the free index is a separate metric operation. For constant couplings with nonzero gravitational coupling, the contracted Bianchi identity and the field equation imply the corresponding conservation equation; variable couplings require their derivative terms. Matter fields are retained independently and are not reconstructed from their total stress tensor.



<!-- ATLAS-BEGIN AERA-V02-0008 -->
<figure class="atlas-figure" id="figure-2-7" data-atlas-id="AERA-V02-0008">
<img src="../assets/derived/0ccdfcacb5790334bf766734fe3116e70a8c41378cb5c6e7e00d218e73dea3eb.svg" style="width:100%" alt="Four independent probes recover a tensor" />
<figcaption><strong>Figure 2.7. Four independent probes recover a tensor.</strong> The declared symmetric stress matrix is sampled with four independent conormal probes. Multiplication gives the measured flux columns and the inverse probe matrix exactly recovers the tensor. This illustrates the source decoder and its coordinate covariance, not recovery of the original matter fields from stress alone. Finite cell transfer becomes a local conserved tensor only under the stated density, transport and refinement hypotheses. Equation (2.265) applies to the complete on-shell source; sector exchange and boundary transport must remain in the balance. Matrix annotations are rounded to two decimal places; the reproducible calculations retain full precision. <span class="figure-conditions">Conditions: Four independent probes; numerical matrix values are illustrative; no experimental flux data.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-12">§2.12</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0008 -->

### 2.13 The represented return does not invert all native history {#section-2-13}

FrameMove transports native components between the endpoints of the specified path.

The same intertwiner preserves parallel transport on an admitted path $\gamma$:

$$\begin{equation}
 P_{\mathrm{GR}}(\gamma)
 =\mathsf A_{\mathrm{fr}}(\gamma(1))\mathrm{FrameMove}_G(\gamma)
      \mathsf B_{\mathrm{fr}}(\gamma(0)).
\end{equation} \tag{2.45}$$

Both sides solve the same translated linear transport equation with the same initial value. Uniqueness proves this identity; multiplying by the inverse endpoint frames proves the return. Composition cancels the intermediate frames, and loop holonomy transforms by conjugacy. Native Bandwidth exclusions of paths are not removed by this argument.

For any well-typed finite expression formed from admitted tensor leaves, addition, scalar multiplication, tensor products, permutations, contractions, nondegenerate metric inversion and covariant differentiation,

$$\begin{equation}
 \rho(e_G(v))=e_{\mathrm{GR}}(\rho v),
 \qquad L(e_{\mathrm{GR}}(\rho v))=e_G(v).
\end{equation} \tag{2.46}$$

The proof is structural induction: leaves satisfy the slotwise round trip; each operation node uses its proved preservation rule; finite nesting ends at the leaves. Domains also match. For example, $\det k=(\det\mathsf A_{\mathrm{fr}})^2\det g$ preserves nondegeneracy. Arbitrary infinite limits, unspecified finite path defects, nonlinear coarse Resolution quotients and native matter-generation operations are not admitted by having a name alone.

Let the actual native output package be

$$\begin{equation}
 \mathrm{PktAssign}_{\mathrm{native}}(\mathrm{GravConfig})
 =\bigl(\bar g+\operatorname{GravRead}(\mathrm{FeedFix}(\mathrm{GravConfig})),\mathrm{PktFields},\mathrm{PktAux}\bigr),
 \qquad \mathrm{RepMap}(\mathrm{GravConfig})=\mathrm{PktEncode}_D(\mathrm{PktAssign}_{\mathrm{native}}(\mathrm{GravConfig})).
\end{equation} \tag{2.47}$$

Both PktFields and PktAux depend on the displayed configuration. The prime on a competing representation map distinguishes a candidate with the same readback.

Here $\mathrm{PktFields}$ are the retained original fields and $\mathrm{PktAux}$ the matched boundary, gauge and unit data. Write $\rho_D=\mathrm{PktDecode}_D$ for the packet decoder on the encoded image. For outputs lying in the reversible smooth domain $D$, $\rho_D\mathrm{RepMap}=\rho_D\mathrm{PktEncode}_D\mathrm{PktAssign}_{\mathrm{native}}=\mathrm{PktAssign}_{\mathrm{native}}$. Suppose a competing map $I'$ takes values in $\mathrm{PktEncode}_D(D)$ and has the same readout. On this image $\mathrm{PktEncode}_D\rho_D$ is the identity, so $I'=\mathrm{RepMap}$. This proves uniqueness of the representation attachment at fixed conventions. It proves neither injectivity of $\mathrm{PktAssign}_{\mathrm{native}}$ nor that every GR solution has a microscopic preimage. Gauge-quotient statements require the maps actually to descend to the chosen equivalence classes.



<!-- ATLAS-BEGIN AERA-V02-0009 -->
<figure class="atlas-figure" id="figure-2-8" data-atlas-id="AERA-V02-0009">
<img src="../assets/derived/bafe670ba456a279a4b44a6b3a6cd82f6689bd766e5ac3062837ec7020b52fc1.svg" style="width:100%" alt="A reversible representation keeps its full packet" />
<figcaption><strong>Figure 2.8. A reversible representation keeps its full packet.</strong> The cylinder is an illustrative picture of nonunique upstream states at a shared readout, not a native topology. The reversible attachment acts on the retained packet (g,PktFields,PktAux): metric, original matter fields, and boundary/gauge/unit context. A declared rank-four diagonal frame transformation verifies the metric round trip in the rendering source. Connection translation requires its derivative-of-frame term; finite selectors must possess their stated smooth realization. Represented invertibility neither reconstructs every native history nor proves every GR solution has a native preimage. <span class="figure-conditions">Conditions: Illustrative fiber embedding; real invertible rank-four frame; no assumed microscopic uniqueness.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-13">§2.13</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0009 -->

## 2.14 What is earned in a classical limit {#section-2-14}

Two limits already have explicit controlled statements: the small-spectrum expansion Equation (2.6) and the gapped static response Equation (2.12). Neither identifies native update depth with a measured clock. A further source-backed compatibility calculation concerns a scalar surface response in a declared readable bulk.

For a Euclidean or real spacelike spectral parameter $p>0$,

$$\begin{equation}
 \int_{-\infty}^{\infty}\frac{dq}{2\pi}\frac{1}{q^2+p^2}
 =\frac{1}{2\pi p}
       [\arctan(q/p)]_{-\infty}^{\infty}
 =\frac{1}{2p}.
\end{equation} \tag{2.48}$$

Multiplying by $8\pi G_N$ produces the scalar coefficient $4\pi G_N/p$. For the explicitly specified infinite normal chain with spacing $\ell$,

$$\begin{align}
 \mathcal G_\ell(p)
 &=\int_{-\pi/\ell}^{\pi/\ell}\frac{dk}{2\pi}
   \frac{1}{p^2+4\ell^{-2}\sin^2(\ell k/2)}\\
 &=\frac{1}{\ell}
   \frac{1}{\sqrt{(p^2+2/\ell^2)^2-(2/\ell^2)^2}}
 =\frac{1}{p\sqrt{4+\ell^2p^2}}.
\end{align} \tag{2.49}$$

The middle identity follows after $q=\ell k$ from $\int_{-\pi}^{\pi}(a-b\cos q)^{-1}dq=2\pi/\sqrt{a^2-b^2}$ for $a>|b|$. It can be evaluated directly with $t=\tan(q/2)$, giving $2\int_{-\infty}^{\infty}dt/[(a-b)+(a+b)t^2]$. Consequently

$$\begin{equation}
 8\pi G_N\mathcal G_\ell(p)
 =\frac{4\pi G_N}{p}
   \left(1+\frac{\ell^2p^2}{4}\right)^{-1/2}
 =\frac{4\pi G_N}{p}
   \left[1-\frac{\ell^2p^2}{8}+O(\ell^4p^4)\right].
\end{equation} \tag{2.50}$$

This proves the fixed-$p$ scalar continuum limit of that specified chain. It does not prove the full tensor numerator, polarization constraints, matter coupling or causal prescription. The normal coordinate is a chosen coordinate of the readable bulk, not the native fifth organizational coordinate. No Planck-scale value for $\ell$ or conversion of $n$ to clock time is inferred.

On the supplied exact-GR branch, (2.41) translates the field residual. Conservation follows under §2.12 with matched constant couplings and a nonzero gravitational coupling. Equation (2.46) transports admitted operations. The packet in (2.47) retains the supplied boundary data. Conventional classical predictions on that same solution domain are therefore correspondences of the represented equations. They do not independently confirm a native ontology or establish microscopic coverage of every classical solution.



<!-- ATLAS-BEGIN AERA-V02-0192 -->
<figure class="atlas-figure" id="figure-2-9" data-atlas-id="AERA-V02-0192">
<img src="../assets/derived/61b44dbbd05ed9c6e55c32b3ba7b48104fdf970f60bf0bd4d2f2a19c880e42be.svg" style="width:100%" alt="A controlled scalar continuum limit" />
<figcaption><strong>Figure 2.9. A controlled scalar continuum limit.</strong> The specified infinite normal chain has scalar surface propagator G<sub>ℓ</sub>(p)=1/[p √(4+ℓ²p²)] for p&gt;0. Dividing by the continuum result 1/(2p) gives the plotted ratio, with its 1-(ell p)²/8 expansion. Numerical quadrature independently checks the source spectral integral. The plane and normal lattice illustrate the readable-bulk coordinate choice. This scalar limit does not establish the tensor numerator, causal prescription, matter coupling, a Planck-scale spacing, or a native fifth-coordinate identification. <span class="figure-conditions">Conditions: Source infinite normal chain; Euclidean/spacelike p&gt;0; fixed-p continuum limit; declared dimensionless plot range.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-14">§2.14</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0192 -->

## 2.15 Realizing a native metric and connection {#section-2-15}

MetricBuild forms the native metric NativeMetric from the relational input MetricRel, Bandwidth MetricBand, History MetricHist and chirality MetricChir. MetricDecode gives the readable metric.

The represented calculations above begin with admitted data. To specify exactly what is required upstream, the supplied native map writes

$$\begin{equation}
 \mathrm{NativeMetric}(x;a,b)
 =\mathrm{MetricBuild}_R[\mathrm{MetricRel}_x(a,b),\mathrm{MetricBand}_x,\mathrm{MetricHist}_x,\mathrm{MetricChir}_x],
 \qquad \mathrm{MetricDecode}_G(\mathrm{NativeMetric})=g.
\end{equation} \tag{2.51}$$

Here $\mathrm{MetricRel}_x$ supplies the relevant native relational data, while $\mathrm{MetricBand}_x$, $\mathrm{MetricHist}_x$ and $\mathrm{MetricChir}_x$ retain Bandwidth, History and chirality. In this equation $\mathrm{MetricBuild}_R$ denotes the metric functional, not another quotient bearing the same letters. This is a source definition with a required readout. Writing its arguments does not evaluate the functional or prove that arbitrary smooth metrics occur in its image. The explicit phase and ER constituent formulas in Equation (2.16) are available source constructions; it would also be incorrect to describe all metric construction as absent.

On a supplied smooth realization, the interval pairing reads

$$\begin{equation}
 ds_G^2=\mathrm{NativeMetric}(dX,dX),\qquad
 \mathrm{MetricDecode}_G(ds_G^2)=g_{\mu\nu}dx^\mu dx^\nu.
\end{equation} \tag{2.52}$$

This statement uses a witnessed differential realization of $dX$. It does not turn every native boundary or event into a spacetime coordinate by notation.

For $\operatorname{Adm\,lift}$, read the arguments first. A projected value and a transition with a starting state pose different lifting problems.

For a transition $f$ from state $x$, the selector chooses a lift $\lambda_{f,x}$ subject to Resolution, Bandwidth, History, environment and chirality, in that order. Selection presupposes an admissible lift.

LiftSubset contains the admissible preimages of a readout. The History condition LiftHist restricts which lift can be chosen.

For an arrow and a starting state, the finite selector FinLiftSel picks an admissible lift under the five stated conditions

$$\begin{equation}
 \begin{aligned}
 &\operatorname{LiftSubset}_R(y)\subseteq\Pi^{-1}(y),\\
 &\mathrm{FinLiftSel}_G:(f,x\mid R,B,\mathrm{LiftHist},E,\chi)\longmapsto\lambda_{f,x},
 \qquad\lambda_{f,x}\in\operatorname{Adm\,lift}_{R,B}(f,x).
 \end{aligned}
\end{equation} \tag{2.53}$$

The selected smooth connection used in Equation (2.37) must be the admitted differential realization of that structure. A finite lift selector is not automatically a covariant derivative. Conversely, evaluating a Levi--Civita formula after receiving a metric does not retroactively produce the native selector. Thus the differential realization is a separate input to the translation theorem.

## 2.16 ER recovery beyond the four-channel image {#section-2-16}

To obtain ERResid, subtract the reference metric and the changes in both the phase and chromatic contributions as in (2.18). Divide the resulting symmetric metric remainder by the nonzero graph gain in (2.17).

The four-channel inverse is not the end of the recoverable ER mathematics. Let $\Xi$ now be a real $4\times n$ matrix of row rank four, with $n\geq4$. Use the same reference and phase and chromatic subtractions as in (2.18). For a nonzero graph gain, put

$$\begin{equation}
 \mathrm{ERResid}=\mathrm{AdjGain}^{-1}\Delta g_{\mathrm{ER}},\qquad
 \Xi(W-W_{\mathrm{ref}})\Xi^\mathsf T=\mathrm{ERResid}.
\end{equation} \tag{2.54}$$

The matrix $\mathrm{ERResid}$ is an observed symmetric metric remainder. The recurrence matrix $\mathsf D_W=\mathrm{GraphDyn}$ of (2.2) has a separate role. Choose a right inverse $R_\Xi$ with $\Xi R_\Xi=I_4$.

**Proposition --- The affine family of indistinguishable graph weights.**

The symmetric solutions of Equation (2.54) are exactly

$$\begin{equation}
 W=W_{\mathrm{ref}}+R_\Xi \mathrm{ERResid}R_\Xi^\mathsf T+K,
 \qquad K=K^\mathsf T,\quad \Xi K\Xi^\mathsf T=0.
\end{equation} \tag{2.55}$$

**Proof.**

Apply $\Xi$ on the left and $\Xi^\mathsf T$ on the right. The selected term returns $\mathrm{ERResid}$ and the kernel term vanishes. Conversely, subtract the selected term from any symmetric solution. The remainder is symmetric and is annihilated by the observation map. This proves both directions. ◻

The map from $\operatorname{Sym}_n$ to $\operatorname{Sym}_4$ is onto: for every symmetric $D$, $R_\Xi D R_\Xi^\mathsf T$ maps to $D$. Its rank is ten, so rank--nullity gives

$$\begin{equation}
 \dim\ker(K\mapsto\Xi K\Xi^\mathsf T)=\frac{n(n+1)}2-10.
\end{equation} \tag{2.56}$$

The physical candidate set is this affine family intersected with entrywise nonnegative weights and all additional native restrictions. A right inverse or pseudoinverse does not by itself select a physically admissible unique graph.

### 2.17 A collision that survives strict positivity {#section-2-17}

The source supplies an exact five-channel example. Let

$$\begin{equation}
 \Xi=[I_4\mid e_0],\qquad
 v=(-1,0,0,0,1)^\mathsf T,\qquad K=vv^\mathsf T,
 \qquad W_1=2I_5+\mathbf1\mathbf1^\mathsf T,
 \quad W_2=W_1+\tfrac12K.
\end{equation} \tag{2.57}$$

Here $e_0=(1,0,0,0)^\mathsf T$. Since $\Xi v=0$, $\Xi K\Xi^\mathsf T=0$. Both graphs are symmetric and strictly positive entrywise: the only reduced off-diagonal entries are $1-1/2=1/2$; the changed diagonal entries increase. Thus both give exactly the same metric remainder in this fixed context. This proves nonuniqueness of this particular metric observation, not indistinguishability under every native observable or history. More generally, sufficiently small kernel perturbations of an interior positive graph remain positive.



<!-- ATLAS-BEGIN AERA-V02-0011 -->
<figure class="atlas-figure" id="figure-2-10" data-atlas-id="AERA-V02-0011">
<img src="../assets/derived/19f8eed30511f226e7bc69ff2b3ce8bbff8d7bd9778cbc3e51b656da76f4a2a2.svg" style="width:100%" alt="Two positive graphs, one metric observation" />
<figcaption><strong>Figure 2.10. Two positive graphs, one metric observation.</strong> The source collision uses Ξ=[I<sub>4</sub>|e<sub>0</sub>], v=(-1,0,0,0,1), W<sub>1</sub>=$2I_5+\mathbf{1}\mathbf{1}^{\mathsf T}$ and W<sub>2</sub>=W<sub>1</sub>+vv<sup>T</sup>/2. Both matrices are symmetric and strictly positive entrywise. Their shared four-by-four metric observation is shown. Edge width encodes weights and node color encodes self-weights; the graph embeddings are merely layouts. The kernel dimension is n(n+1)/2-10 for row-rank-four Ξ. Right inversion selects a representative before the native admissibility intersection; it does not confer microscopic uniqueness. Matrix annotations are rounded to two decimal places; the reproducible calculations retain full precision. <span class="figure-conditions">Conditions: Exact source arrays; real symmetric five-channel example; fixed observation context.</span> <span class="figure-status">Exact source example.</span> <a class="figure-section" href="#section-2-17">§2.17</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0011 -->

### 2.18 Jointly separating readouts of one constant graph {#section-2-18}

GraphObs collects observations made with one common symmetric graph matrix across all sample points.

At points $x_1,\ldots,x_m$, the same constant matrix $W$ is observed through known arrays $\Xi(x_a)$. Define the linear observation operator

$$\begin{equation}
 \operatorname{GraphObs}(W)=\bigl(\Xi(x_a)W\Xi(x_a)^\mathsf T\bigr)_{a=1}^m.
\end{equation} \tag{2.58}$$

**Proposition --- Joint identifiability from metric readouts.**

Every symmetric $W$ is uniquely determined by these observations if and only if

$$\begin{equation}
 \bigcap_{a=1}^m\{K\in\operatorname{Sym}_n:
            \Xi(x_a)K\Xi(x_a)^\mathsf T=0\}=\{0\}.
\end{equation} \tag{2.59}$$

Equivalently, a matrix for $\operatorname{GraphObs}$ in symmetric-entry coordinates has column rank $n(n+1)/2$.

**Proof.**

The difference of two networks with equal observations belongs to the displayed intersection. If the intersection is zero, the networks agree. If it contains a nonzero $K$, the linear observations of $W$ and $W+K$ agree. Around an interior positive graph a sufficiently small nonzero multiple of $K$ also preserves strict positivity. When the column rank is full, finite linear algebra supplies a left inverse on the image. This proves uniqueness there, without asserting that arbitrary proposed observations lie in the image. ◻

There are $n(n+1)/2$ unknown symmetric entries and at most $10m$ scalar observations. The dimension count is necessary, while Equation (2.59) is the actual sufficient and necessary test. These statements concern one graph across the sample domain, not separately chosen graphs $W(x_a)$.

### 2.19 The complete five-channel decoder and its image test {#section-2-19}

For the source family

$$\begin{equation}
 \Xi(s)=[I_4\mid se_0],\qquad
 W-W_{\mathrm{ref}}=
 \begin{pmatrix}A&b\\b^\mathsf T&c\end{pmatrix},
\end{equation} \tag{2.60}$$

Let ChannelMat(s) denote the symmetric readout matrix at setting s.

$A$ is symmetric $4\times4$, $b\in\mathbb R^4$ and $c\in\mathbb R$. These are local block variables, distinct from the frame anchor or response derivatives. Matrix multiplication gives the entire readout family

$$\begin{equation}
 \mathrm{ChannelMat}(s)=A+s(e_0b^\mathsf T+be_0^\mathsf T)+s^2c\,e_0e_0^\mathsf T.
\end{equation} \tag{2.61}$$

The three matrices $\mathrm{ChannelMat}(-1),\mathrm{ChannelMat}(0),\mathrm{ChannelMat}(1)$ give

$$\begin{align}
 A&=\mathrm{ChannelMat}(0),\\
 b_0&=\tfrac14\bigl(\mathrm{ChannelMat}(1)_{00}-\mathrm{ChannelMat}(-1)_{00}\bigr),\\
 b_i&=\tfrac12\bigl(\mathrm{ChannelMat}(1)_{i0}-\mathrm{ChannelMat}(-1)_{i0}\bigr),\quad i=1,2,3,\\
 c&=\tfrac12\bigl(\mathrm{ChannelMat}(1)_{00}+\mathrm{ChannelMat}(-1)_{00}-2\mathrm{ChannelMat}(0)_{00}\bigr).
\end{align} \tag{2.62}$$

The constant, odd and even quadratic coefficients have thereby all been recovered. There are ten entries of $A$, four of $b$ and one of $c$. Substitution into Equation (2.61) proves the round trip for every $s$ in the declared domain, not just at the three samples.

Sampling cannot certify arbitrary target fields. A proposed target can be changed by

$$\begin{equation}
 \widetilde D(s)-\mathrm{ChannelMat}(s)=s(s-1)(s+1)E_{22}
\end{equation} \tag{2.63}$$

without changing any of those samples. $E_{22}$ has one unit diagonal entry. This cubic term is not generated by the reconstructed constant graph in the stated quadratic family. Therefore recovery requires both the unique candidate decoder and the full field identity, together with the weight and signature checks. The family $\Xi(s)$ remains supplied realization data; it is not derived microscopic geometry.



<!-- ATLAS-BEGIN AERA-V02-0013 -->
<figure class="atlas-figure" id="figure-2-11" data-atlas-id="AERA-V02-0013">
<img src="../assets/derived/ad85aff314c29421615b044abe9664795fdf7f441c20d75e9ad40aab16b43dad.svg" style="width:100%" alt="Three samples recover a candidate, not every field" />
<figcaption><strong>Figure 2.11. Three samples recover a candidate, not every field.</strong> For Ξ(s)=[I<sub>4</sub>|s e<sub>0</sub>], three source-selected sample locations recover all ten entries of A, four of b and one of c. The declared numerical constant graph supplies the left curves. Adding s(s-1)(s+1)E<sub>22</sub> leaves all three samples unchanged but fails the quadratic field identity. Thus a unique sampled candidate must also pass the full image, weight and signature conditions. The combined observation rank, rather than a count of samples alone, determines identifiability. <span class="figure-conditions">Conditions: Source polynomial family and sample locations; declared positive block coefficients; no arbitrary target acceptance.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-19">§2.19</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0013 -->

## 2.20 Two complete metric-source calculations {#section-2-20}

### 2.21 A curved off-shell phase configuration {#section-2-21}

The source tests a local real lift $\tau=xy$, with $\alpha=\beta=1$, $V=0$, unchanged ER weights and an explicitly zero chromatic increment. In coordinates $(t,x,y,z)$, put $s=1+x^2+y^2$. The metric is

$$\begin{equation}
 g=\eta+d(xy)\,d(xy)^\mathsf T
 =\begin{pmatrix}
 -1&0&0&0\\0&1+y^2&xy&0\\0&xy&1+x^2&0\\0&0&0&1
 \end{pmatrix},\qquad \det g=-s.
\end{equation} \tag{2.64}$$

Its $x,y$ block is $I_2+ww^\mathsf T$, with $w=(y,x)^\mathsf T$. Thus it is positive definite, its inverse is $I_2-ww^\mathsf T/s$, and the whole metric is Lorentzian. In these coordinates the only nonzero Christoffel coefficients are

$$\begin{equation}
 \Gamma^x{}_{xy}=\Gamma^x{}_{yx}=\frac y{s},\qquad
 \Gamma^y{}_{xy}=\Gamma^y{}_{yx}=\frac x{s}.
\end{equation} \tag{2.65}$$

For the graph metric of this particular $\tau$, the Christoffel formula reduces to $\Gamma^k{}_{ij}=w_k\partial_i\partial_j\tau/s$ in the two spatial directions; $\partial_x\partial_y\tau=1$ gives the displayed coefficients. The curvature formula then yields

$$\begin{equation}
 \operatorname{Ric}_{ij}=-\frac{g_{ij}}{s^2}\quad(i,j\in\{x,y\}),
 \qquad R[g]= -\frac{2}{s^2},
\end{equation} \tag{2.66}$$

with the other Ricci components zero. The phase wave operator is

$$\begin{equation}
 \Box_g\tau=-\frac{2xy}{s^2}.
\end{equation} \tag{2.67}$$

Indeed $g^{ij}\partial_i\partial_j\tau=-2xy/s$, and the connection subtraction multiplies this by $1/s$.

For the $V=0$ phase tensor of Equation (2.25), metric compatibility and symmetry of scalar second derivatives give

$$\begin{align}
 \nabla^\mu T^{(\tau)}_{\mu\nu}
 &= (\Box_g\tau)\partial_\nu\tau
   +\partial^\mu\tau\nabla_\mu\partial_\nu\tau
   -\tfrac12\partial_\nu(\partial^\rho\tau\partial_\rho\tau)\\
 &= (\Box_g\tau)\partial_\nu\tau.
\end{align} \tag{2.68}$$

The last two terms cancel. The remaining term is generally nonzero in this fixture. A well-defined constructed metric and a well-defined sector stress are therefore not automatically an on-shell coupled solution. This test avoids the separate potential normalization issue by taking $V=0$; it neither chooses an Einstein-derived stress nor resolves the remaining $S_{ER}$ and interaction inputs.



<!-- ATLAS-BEGIN AERA-V02-0015 -->
<figure class="atlas-figure" id="figure-2-12" data-atlas-id="AERA-V02-0015">
<img src="../assets/derived/245b7dbea6652d4db1976871480a1a80faf84e80c81a110560ae7fb15e7c70e2.svg" style="width:100%" alt="A curved readout can remain off shell" />
<figcaption><strong>Figure 2.12. A curved readout can remain off shell.</strong> The surface z=xy embeds the x-y spatial graph metric of the exact source fixture τ=xy, α=β=1 and V=0. The untouched time and extra spatial direction supply the full Lorentzian metric. Surface color encodes its scalar curvature R=-2/(1+x<sup>2</sup>+y<sup>2</sup>)<sup>2</sup>. The right panel evaluates the nonzero phase residual, so a well-defined metric and sector tensor do not alone make a coupled on-shell solution. No unknown ER stress is invented to cancel it. <span class="figure-conditions">Conditions: Exact source fixture; graph surface is a spatial section; source coordinates and dimensionless plot window.</span> <span class="figure-status">Exact source example.</span> <a class="figure-section" href="#section-2-21">§2.21</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0015 -->

### 2.22 An off-shell expanding endpoint and its source equations {#section-2-22}

The translation source also supplies a spatially flat expanding fixture with $a(t)>0$, independent $\rho(t),p(t)$ and constant $\Lambda,\kappa$. In the matched $c=1$ realization,

$$\begin{equation}
 k=\operatorname{diag}(-1,1,1,1),\qquad
 \mathsf A_{\mathrm{fr}}=\operatorname{diag}(1,a^{-1},a^{-1},a^{-1}),
 \qquad g=\operatorname{diag}(-1,a^2,a^2,a^2).
\end{equation} \tag{2.69}$$

The supplied orthonormal source has diagonal components $(\rho,p,p,p)$. Direct coordinate differentiation gives

$$\begin{align}
 \Gamma^0{}_{ij}&=aa'\delta_{ij},&
 \Gamma^i{}_{0j}&=\Gamma^i{}_{j0}=\frac{a'}a\delta^i_j,\\
 R_{00}&=-3\frac{a''}a,&
 R_{ij}&=(aa''+2a'^2)\delta_{ij},\\
 R&=6\left(\frac{a''}a+\frac{a'^2}{a^2}\right),&
 G_{00}&=3\frac{a'^2}{a^2},\\
 G_{ij}&=-(2aa''+a'^2)\delta_{ij}.&&
\end{align} \tag{2.70}$$

For example, substitution in $R_{\mu\nu}$ differentiates the connection $a'/a$ and cancels its quadratic terms in $R_{00}$; in the spatial components the remaining connection products give $2a'^2$. Contracting the Ricci entries gives the scalar and Einstein expressions shown.

The native-frame residual and covector divergence are consequently

$$\begin{align}
 F_{G,00}&=3(a'/a)^2-\Lambda-\kappa\rho,\\
 F_{G,ii}&=-2a''/a-(a'/a)^2+\Lambda-\kappa p,\\
 (\operatorname{Div}_G\mathrm{FrameSource}_G)_0
   &=-\bigl[\rho'+3(a'/a)(\rho+p)\bigr].
\end{align} \tag{2.71}$$

The coordinate spatial residual is $a^2F_{G,ii}$; the inverse frame map recovers $F_{G,ii}$. The source density and pressure were independent inputs, so these are off-shell identities. Setting the residuals to zero is an additional field-equation requirement; an equation of state, initial data or a microscopic realization has not been supplied merely by this calculation.

### 2.23 A recovered ER input with an exact curved return {#section-2-23}

For the distinct ER fixture, take $t>0$, constant $h>0$, $\mathrm{AdjGain}=1$, $g_{\mathrm{ref}}=\eta$, $W_{\mathrm{ref}}=I_4$, zero phase increment and an explicitly zero chromatic increment. Supply

$$\begin{equation}
 \Xi(t)=\operatorname{diag}(1,f,f,f),\qquad
 f=\sqrt{e^{2ht}-1},\qquad W=\operatorname{diag}(1,2,2,2).
\end{equation} \tag{2.72}$$

The calibrated ER rule computes, rather than assumes as its own input,

$$\begin{equation}
 g=\operatorname{diag}(-1,e^{2ht},e^{2ht},e^{2ht}).
\end{equation} \tag{2.73}$$

In fact $W-I_4=\operatorname{diag}(0,1,1,1)$, so the spatial increment is $f^2I_3=(e^{2ht}-1)I_3$. The four-channel inverse returns the same constant $W$ everywhere on $t>0$. With $a=e^{ht}$, the preceding curvature calculation gives

$$\begin{equation}
 R=12h^2,\qquad G_{\mu\nu}=-3h^2g_{\mu\nu}.
\end{equation} \tag{2.74}$$

A *supplied* zero total stress-energy tensor and $\Lambda=3h^2$ make the endpoint residual zero. The metric remains regular at $t=0$, but this particular $\Xi$ loses rank there: failure of its inverse is not a curvature singularity. This is a constructed Einstein endpoint of the recovered interface. It does not establish that the unspecified native $S_{ER}$ has zero stress for this graph, that all native admissibility constraints accept it, or that the native theory derives the chosen $\Xi(t)$.



<!-- ATLAS-BEGIN AERA-V02-0016 -->
<figure class="atlas-figure" id="figure-2-13" data-atlas-id="AERA-V02-0016">
<img src="../assets/derived/00d351a717d23b080c8b4d61ad5de77aabad167cbf3159474b46b386bca3db66.svg" style="width:100%" alt="Curved metric, restricted ER inverse" />
<figcaption><strong>Figure 2.13. Curved metric, restricted ER inverse.</strong> The source ER fixture has W<sub>ref</sub>=I<sub>4</sub>, W=diag(1,2,2,2), AdjGain=1 and Ξ=diag(1,f,f,f), f=√(exp(2ht)-1). It computes g=diag(-1,exp(2ht),exp(2ht),exp(2ht)); h=0.45 is a dimensionless plotting choice. The inverse returns the same constant W for t&gt;0. At t=0 Ξ loses rank although the metric and scalar curvature are regular. The earlier generic expanding metric has independent ρ and p and an explicit off-shell residual. Only the additionally supplied zero total stress and Λ=3h<sup>2</sup> give the displayed Einstein endpoint; native action/admissibility realization is not inferred. <span class="figure-conditions">Conditions: Source ER array; declared h=0.45; two-dimensional spatial slices for display; t is readable time, not native update depth.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-23">§2.23</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0016 -->

## 2.24 Resolved-field variations and their exact domain {#section-2-24}

A constant finite graph has finitely many parameters. It must not be silently replaced by a local matrix field. The source separately studies a smooth resolved-field interpretation with ten independent symmetric entries $W_{ij}(x)$ in an open admissible sector. Fix invertible $\Xi$, nonzero $\mathrm{AdjGain}$, constant $\alpha$ and the non-ER context under variation, and retain $\tau$ independently. Differentiating the actual constitutive expression gives

$$\begin{equation}
 \delta g=\mathrm{AdjGain}\Xi\delta W\Xi^\mathsf T
  +\alpha\bigl(d\tau\,d(\delta\tau)^\mathsf T
                +d(\delta\tau)\,d\tau^\mathsf T\bigr).
\end{equation} \tag{2.75}$$

For any target pair $(\delta g,\delta\tau)$ in this sector,

$$\begin{equation}
 \begin{aligned}
 \delta W=\mathrm{AdjGain}^{-1}\Xi^{-1}
  \bigl[\delta g-\alpha\{d\tau\,d(\delta\tau)^\mathsf T
                  +d(\delta\tau)\,d\tau^\mathsf T\}\bigr]
  \Xi^{-\mathsf T}.
 \end{aligned}
\end{equation} \tag{2.76}$$

Substitution proves that this map of variations is onto. This is a rank property of the specified field-level constitutive formula, not a count of independent variations for a fixed finite graph.

Let $S[g,\tau,\psi]$ be an actually specified action, and let $E_g^{\mu\nu}$, $E_\tau$ denote its coordinate variational derivative densities. For compactly supported variations, write

$$\delta S=\int d^4x\,
       (E_g^{\mu\nu}\delta g_{\mu\nu}+E_\tau\delta\tau
                                             +E_\psi\delta\psi). \tag{2.77}$$

Using the symmetric matrix pairing, substitution of Equation (2.75) gives

$$\begin{align}
 E_W&=\mathrm{AdjGain}\Xi^\mathsf T E_g\Xi,\\
 E_\tau^{(W)}&=E_\tau
       -2\alpha\,\partial_\nu
                       (E_g^{\mu\nu}\partial_\mu\tau).
\end{align} \tag{2.78}$$

The first equality is the coefficient of $\delta W$. For the second, the two phase-gradient terms are equal by symmetry of $E_g$; one integration by parts moves the derivative from $\delta\tau$. Compact support removes the boundary term. Invertibility of $\Xi$ and nonzero $\mathrm{AdjGain}$ give

$$\begin{equation}
 E_W=0\ \Longleftrightarrow\ E_g=0,
 \qquad E_\tau^{(W)}=E_\tau\quad\hbox{on that locus}.
\end{equation} \tag{2.79}$$

Thus the stationary equations coincide for the same action and retained fields on this declared open sector. No unknown native action is generated by the chain rule. Explicit native $W$-dependence, including any actual $S_{ER}$, must be transformed and retained. At zero weights, permitted variations may be one-sided; other native constraints can restrict the image. Such boundary or constrained sectors are outside this open-sector proof.



<!-- ATLAS-BEGIN AERA-V02-0017 -->
<figure class="atlas-figure" id="figure-2-14" data-atlas-id="AERA-V02-0017">
<img src="../assets/derived/10e14e0bdae54662157eaa851f3910f68a03eea794aedcd2113e30ab1868459d.svg" style="width:100%" alt="Variations and their dual response" />
<figcaption><strong>Figure 2.14. Variations and their dual response.</strong> For declared invertible Ξ and AdjGain=0.3, a symmetric δ W maps to δ g=AdjGain Ξ δ W Ξ<sup>T</sup> and the derivative density maps back as E<sub>W</sub>=AdjGain Ξ<sup>T</sup> E<sub>g</sub> Ξ. Their Frobenius pairings agree numerically. This figure sets δ τ=0 only for its displayed slice; the source includes both phase-gradient terms and the integration-by-parts correction to E<sub>τ</sub>. The equivalence is for the same specified action in an open resolved-field sector. It is not a finite-graph variation count or a proof across zero-weight/constrained boundaries; explicit native W dependence must remain. Matrix annotations are rounded to two decimal places; the reproducible calculations retain full precision. <span class="figure-conditions">Conditions: Declared four-channel arrays; compactly supported variation interpretation; fixed phase slice.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-24">§2.24</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0017 -->

## 2.25 The complete smooth connection calculation {#section-2-25}

The connection intertwiner is not a definition that replaces the native connection by a convenient GR operator. Its coefficients can be computed from the admitted native metric itself. Put $D_a=(\mathsf A_{\mathrm{fr}})^\mu{}_a
\partial_\mu$ and $[e_a,e_b]_G=f^c{}_{ab}e_c$. Write $\mathcal C_{e_a}e_b=\mathcal C^d{}_{ab}e_d$. The selected torsion-free, metric-compatible connection satisfies

$$\begin{equation}
 \begin{aligned}
 2k_{cd}\mathcal C^d{}_{ab}
 ={}&D_a k_{bc}+D_b k_{ca}-D_c k_{ab}\\
 &-k_{ad}f^d{}_{bc}+k_{bd}f^d{}_{ca}+k_{cd}f^d{}_{ab}.
 \end{aligned}
\end{equation} \tag{2.80}$$

To derive it, write metric compatibility for $D_ak_{bc}$ and its two cyclic permutations, add the first two and subtract the third. Replace differences $\mathcal C^d{}_{ab}-\mathcal C^d{}_{ba}$ by the torsion-free bracket coefficients $f^d{}_{ab}$. The surviving terms are precisely the right-hand side above. Nondegeneracy of $k$ solves for the coefficients. This computes the selected smooth connection from its native metric and anchored derivatives; it does not evaluate the earlier finite lift selector.

### 2.26 Affine geodesics, including the null case {#section-2-26}

For a represented curve, write $\dot\gamma=\mathsf A_{\mathrm{fr}}u$. Differentiating and using Equation (2.38) gives

$$\begin{equation}
 \ddot\gamma+\Gamma(\dot\gamma,\dot\gamma)
 =\mathsf A_{\mathrm{fr}}
       \left(\dot u+\mathcal C_\mu\dot\gamma^\mu u\right).
\end{equation} \tag{2.81}$$

Indeed the derivative of $\mathsf A_{\mathrm{fr}}$ from $\ddot\gamma$ cancels the derivative-of-frame term in $\Gamma$; the remaining factors are the displayed native covariant derivative. Since the anchor is invertible, the native affine geodesic equation and the GR equation have exactly matching solutions along the same admitted curves. This covers null geodesics without attempting to vary an identically zero null length functional. The separate length extremum

$$\begin{equation}
 \operatorname*{ext}_{\gamma\in\mathsf{RR}_{D,B}}
            \int_\gamma\sqrt{|\mathrm{NativeMetric}(dX,dX)|}
\end{equation} \tag{2.82}$$

retains its non-null and parameterization conditions and the source's path admissibility.

### 2.27 Local patching and solution-set correspondence {#section-2-27}

The tensor and connection formulas are intrinsic. On an overlap of two actual compatible charts and frames, both constructions represent the same anchor, metric and selected connection. Their tensor components transform by the usual slot maps, while connection coefficients retain the derivative-of-frame term. Consequently the evaluated translations agree on those overlaps. No single global frame is required. This does not prove that arbitrary native branches glue to a smooth manifold, that singular charts are invertible at their singularities, or that every GR spacetime has a native lift.

For a system made from the finite typed expression language of Equation (2.46), retain matched matter and boundary conditions. If $F_G(v)=0$ is its residual system, then faithfulness gives

$$\begin{equation}
 F_G(v)=0\ \Longleftrightarrow\ F_{\mathrm{GR}}(\rho v)=0.
\end{equation} \tag{2.83}$$

The two-sided maps therefore restrict to inverse maps between these represented solution sets. The proof is simply operation preservation for the residuals and the inverse map for reflection of zero, with the matched domains retained. It neither proves that a numerical solver finds a solution nor establishes global nonlinear PDE well-posedness. Upstream native states, missing admissible histories and unexplained boundary charges cannot be deleted by calling them gauge.

## 2.28 From witnessed finite transfer to a complete local source {#section-2-28}

The sector-based Hilbert construction and the source's finite-flux construction have different input obligations. The latter preserves the directional information that a scalar mass or total energy lacks. For an admissible Resolution partition $\mathrm{CellPartition}_R=\{c\}$, the source assigns additive four-momentum and orientation-sensitive witnessed face transfers:

$$\begin{align}
 p_G^a(A\sqcup B)&=p_G^a(A)+p_G^a(B),\\
 \Phi_G^a(-f;H)&=-\Phi_G^a(f;H),\\
 p_G^a(c;H_1)-p_G^a(c;H_0)
 &=-\sum_{f\subset\partial c}\Phi_G^a(f;H_0\to H_1)
                           +S_G^a(c;H).
\end{align} \tag{2.84}$$

$\Phi_G^a$ here is a witnessed four-momentum transfer, not a generic matter field denoted $\Phi$ elsewhere. For closed matter accounting $S_G^a=0$. Summing over adjacent cells cancels internal faces because their orientations are opposite; only boundary flux and actual source terms remain. This finite cancellation does not, by itself, prove the existence of a smooth density.

Use $x^0=ct$ in the local orthonormal frame and take $p_G^a$ in physical momentum units as in (2.88). In (2.85) the energy-scaled measure is $dP_G^a=c\,dp_G^a$. On a spacelike slice with future unit normal $n$ of norm squared $-1$, orient the volume element as $d\Sigma_b=-n_b\,dV$ so that $dP_G^0$ is positive for positive rest energy density. Reversing the face reverses this element. When the required densities exist under admissible refinement, the local definition in this convention is

$$\begin{equation}
 dP_G^a=\mathfrak T_G^{ab}\,d\Sigma_b.
\end{equation} \tag{2.85}$$

On a rest slice $c\,dp_G^0=\mathfrak T_G^{00}dV$, so integration gives energy in (2.88). To compare any face integral in (2.85) with a physical four-momentum transfer in (2.84), divide it by $c$ with the same orientation and frame transport. In the declared GR-equivalent non-spin sector require symmetry $\mathfrak T_G^{ab}=\mathfrak T_G^{ba}$. With the supplied refinement and transport conditions, the closed finite balance has the local conservation form $\nabla^G_a\mathfrak T_G^{ab}=0$. The density, its symmetry and the refinement hypotheses are substantive requirements, not consequences of finite additivity alone.

Here $\mathfrak g_G$ denotes $\mathrm{NativeMetric}$ of (2.51). Its components in the admitted frame are $k_{ab}$ of (2.36). Use this metric and its inverse for every index operation below. Thus $\mathfrak T^G_{ab}$ and $\mathfrak T_{G,ab}$ both denote $\mathfrak T_G^{ab}$ with both slots lowered. Let $u^a$ be timelike with $\mathfrak g_{G,ab}u^au^b=-c^2$. Define

$$\begin{align}
 h_G^{ab}&=\mathrm{NativeMetric}^{ab}+u^au^b/c^2,\\
 \varepsilon_G&=\mathfrak T^G_{ab}u^au^b/c^2,\\
 q_G^a&=-h_G^a{}_c\mathfrak T_G^{cd}u_d,\\
 \sigma_G^{ab}&=h_G^a{}_ch_G^b{}_d\mathfrak T_G^{cd}.
\end{align} \tag{2.86}$$

The source's $q_G^a$ is spatial energy flux, distinct from the native continuity variable $q=\delta C$. The projector satisfies $h_Gu=0$, $h_G^2=h_G$; therefore $q_G^au_a=0$ and both slots of $\sigma_G$ are spatial.

**Proposition --- Observer decomposition of a symmetric stress tensor.**

For the symmetric local tensor and normalized $u$ just specified,

$$\begin{equation}
 \mathfrak T_G^{ab}
 =\varepsilon_G\frac{u^au^b}{c^2}
 +\frac{u^aq_G^b+q_G^au^b}{c^2}+\sigma_G^{ab}.
\end{equation} \tag{2.87}$$

**Proof.**

Insert $\delta^a{}_c=h_G^a{}_c-u^au_c/c^2$ in each slot of $\mathfrak T_G^{cd}$. The spatial--spatial term is $\sigma_G^{ab}$. Each mixed term becomes the displayed flux term by its defining minus sign. The two temporal factors give $u^au^b(u_c\mathfrak T_G^{cd}u_d)/c^4
=\varepsilon_Gu^au^b/c^2$. These are all four terms in the product. ◻

The result retains one energy density, three spatial flux components and six spatial stress components in this symmetric four-dimensional sector. It is not a reconstruction of the original matter fields from ten tensor components. The source rest-normalization condition

$$\begin{equation}
 p_G^0(\Sigma_{\mathrm{rest}})c
       =T_m(M_G([K]))c^2
\end{equation} \tag{2.88}$$

requires the actual mass translation $T_m$ and calibrated units; it is not a derived numerical scale. The current native scalar mass/History accounting is retained in its versioned source namespace and is developed separately in the mass chapters.(Source G9, lines 20--22 and 42--67. The source symbol $M_G$ is quoted in its local normalization statement; no earlier scalar version replaces the current native mass definition. )

### 2.29 Bianchi conservation and variable-coupling terms {#section-2-29}

For the selected torsion-free metric-compatible connection, the differential Bianchi identity and contraction give

$$\begin{equation}
 \nabla^G_{[e}\mathfrak R_G{}^a{}_{|b|cd]}=0,
 \qquad \operatorname{Div}_G\mathfrak E_G=0.
\end{equation} \tag{2.89}$$

Together with $\nabla^G\mathrm{NativeMetric}=0$, the represented field equation implies source conservation for constant $\mathrm{GenCosm}$ and nonzero constant $\mathrm{GenCouple}$. If instead these couplings are variable functions, taking the covariant divergence explicitly yields

$$\begin{equation}
 \mathrm{GenCouple}\nabla^a\mathfrak T_{G,ab}
 =\partial_b\mathrm{GenCosm}
   -(\nabla^a\mathrm{GenCouple})\mathfrak T_{G,ab}.
\end{equation} \tag{2.90}$$

This follows by the product rule; the simple zero-divergence conclusion cannot drop these terms. It is a conditional consequence, not adoption of variable couplings into the native model. Likewise, agreement of an independently defined sector Hilbert tensor with a witnessed flux tensor must be verified for their matched source realization. It is not guaranteed by naming both objects stress--energy.

## 2.30 The accepted Einstein dynamics and its variational normalization {#section-2-30}

The current QMO explicitly distinguishes its accepted conventional GR equation bank from native constitutive laws. The following development gives that accepted layer in full where the supplied equations and derivations determine it. Its use inside aera is conditional on the matched geometric/source branch already specified. Historical chapters supply intermediate exposition. For the current scope of the adopted native tensor sector and the derivation of readable helicities, see §1.42. The sector stress follows from the specified action on its stated domain.

For the action derivation only, use $c=1$ with the displayed Hilbert definition of $T$. Then

$$\begin{equation}
 S[g,\psi]=\frac1{16\pi G_N}\int_M(R-2\Lambda)\sqrt{-g}\,d^4x
              +S_m[g,\psi]+S_{\partial M}.
\end{equation} \tag{2.91}$$

Assume compactly supported metric variations, or the appropriate fixed-boundary problem with its boundary action. The basic variations are

$$\begin{align}
 \delta\sqrt{-g}&=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu},\\
 \delta R&=R_{\mu\nu}\delta g^{\mu\nu}+g^{\mu\nu}\delta R_{\mu\nu},\\
 \delta R_{\mu\nu}
   &=\nabla_\rho\delta\Gamma^\rho{}_{\nu\mu}
                      -\nabla_\nu\delta\Gamma^\rho{}_{\rho\mu}.
\end{align} \tag{2.92}$$

Metric compatibility makes the contraction of the last line a total divergence. After the stated boundary treatment,

$$\begin{equation}
 \delta S=\frac1{16\pi G_N}\int_M\sqrt{-g}
       (G_{\mu\nu}+\Lambda g_{\mu\nu}-8\pi G_NT_{\mu\nu})
                    \delta g^{\mu\nu}\,d^4x
       +\delta_\psi S_m.
\end{equation} \tag{2.93}$$

Thus stationary metric variation gives the Einstein equation, while matter variation retains its own equations. On a non-null boundary with outward unit normal of norm $\epsilon_n=\pm1$, one standard convention is $S_{\partial M}=(8\pi G_N)^{-1}\int\epsilon_n K_{\partial}\sqrt{|\gamma|}
\,d^3x$, where $K_{\partial}=\gamma^{\mu\nu}\nabla_\mu n_\nu$. Corners and null boundaries require their corresponding boundary treatment. This boundary convention is not silently identified with the negative extrinsic-curvature convention used in the ADM section below.

The source also records a physical-units gravitational prefactor $c^3/(16\pi G_N)$ and field coupling $8\pi G_N/c^4$. Restoring $c$ in an action requires matched time-coordinate and matter-action normalization. The $c=1$ derivation above does not claim that these two physical prefactors follow while leaving the matter-action definition untouched. Subsequent physical-unit field formulas state their own $x^0=ct$ convention.



<!-- ATLAS-BEGIN AERA-V02-0018 -->
<figure class="atlas-figure" id="figure-2-15" data-atlas-id="AERA-V02-0018">
<img src="../assets/derived/24d6980e882451aa93f3871096142bb69f60b2b0a35b92f845cb241833daee2d.svg" style="width:100%" alt="Metric variation fixes the source normalization" />
<figcaption><strong>Figure 2.15. Metric variation fixes the source normalization.</strong> The Einstein-Hilbert and matter actions use the manuscript&#x27;s c=1 Hilbert-tensor convention. Compactly supported metric variations, or the stated complete boundary action, make the first variation pair the metric residual E with each admitted symmetric variation. Vanishing for every such direction gives E=0, while matter variations remain separate equations. The colored symmetric matrix is an illustrative residual only, chosen as $\begin{bmatrix}0.8 & 0.3 & -0.1 & 0 \\ 0.3 & -0.6 & 0.2 & 0 \\ -0.1 & 0.2 & 0.4 & -0.2 \\ 0 & 0 & -0.2 & 0.1\end{bmatrix}$; it is not an evaluated gravitational solution. The generic Einstein-limit criterion in section 2.96 additionally requires an actual parameter family, convergence topology and domain; this variational identity does not supply such a family or equate native update depth with physical time. <span class="figure-conditions">Conditions: c=1; signature (-,+,+,+); matched matter normalization; compact support or controlled boundary action; Residual matrix is a nonphysical display fixture; no native calibration.</span> <span class="figure-status">Exact variational identity with a schematic tensor.</span> <a class="figure-section" href="#section-2-30">§2.30</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0018 -->

## 2.31 Complete first variation about a supplied background {#section-2-31}

Let $g(\epsilon)=\bar g+\epsilon h+O(\epsilon^2)$, with smooth symmetric $h$ and $\delta=d/d\epsilon|_0$. The inverse identity $g^{\mu\rho}g_{\rho\nu}=\delta^\mu_\nu$ gives

$$\begin{equation}
 \delta g^{\mu\nu}=-h^{\mu\nu},\qquad
 h^{\mu\nu}=\bar g^{\mu\alpha}\bar g^{\nu\beta}h_{\alpha\beta}.
\end{equation} \tag{2.94}$$

Keeping only first-order terms in the exact connection-difference formula gives

$$\begin{equation}
 \delta\Gamma^\rho{}_{\mu\nu}
 =\tfrac12\bar g^{\rho\sigma}
   (\bar\nabla_\mu h_{\nu\sigma}+\bar\nabla_\nu h_{\mu\sigma}
                                  -\bar\nabla_\sigma h_{\mu\nu}).
\end{equation} \tag{2.95}$$

The quadratic difference terms have order $\epsilon^2$, hence

$$\begin{align}
 \delta R^\rho{}_{\sigma\mu\nu}
 &=\bar\nabla_\mu\delta\Gamma^\rho{}_{\nu\sigma}
                       -\bar\nabla_\nu\delta\Gamma^\rho{}_{\mu\sigma},\\
 \delta R_{\mu\nu}
 &=\tfrac12\bigl(
 \bar\nabla_\rho\bar\nabla_\mu h^\rho{}_{\nu}
 +\bar\nabla_\rho\bar\nabla_\nu h^\rho{}_{\mu}
 -\bar\Box h_{\mu\nu}-\bar\nabla_\nu\bar\nabla_\mu h\bigr),\\
 \delta R&=\bar\nabla_\mu\bar\nabla_\nu h^{\mu\nu}
                   -\bar\Box h-h^{\mu\nu}\bar R_{\mu\nu},\\
 \delta G_{\mu\nu}&=\delta R_{\mu\nu}
          -\tfrac12\bar g_{\mu\nu}\delta R-\tfrac12h_{\mu\nu}\bar R,
 \qquad h=\bar g^{\mu\nu}h_{\mu\nu}.
\end{align} \tag{2.96}$$

The first contraction uses the displayed derivative ordering. The scalar formula also varies the inverse metric; omitting this step loses its background-Ricci term. Reordering covariant derivatives requires the corresponding background curvature commutators. These are exact first variations on the supplied background, not nonlinear laws inferred from a small perturbation.



<!-- ATLAS-BEGIN AERA-V02-0019 -->
<figure class="atlas-figure" id="figure-2-16" data-atlas-id="AERA-V02-0019">
<img src="../assets/derived/6909dde99daef206927c027e1c0b0ef3c9b097e34780b60ffe0dbee5845c3c6b.svg" style="width:100%" alt="First variation and its controlled remainder" />
<figcaption><strong>Figure 2.16. First variation and its controlled remainder.</strong> Inputs and calculations appear in the Figure Companion, entry 2.16. The symmetric matrix H in Figure 2.16 has first diagonal entry 0.25 and spectral norm approximately 0.337917. It differs from the input in Figure 2.29. The perturbed metric is g(ε) = diag(−1,1,1,1) + εH. Left, the exact inverse differs from its first-order expansion by a quadratic remainder; the dashed line is a slope guide, not a fitted theory prediction. Right, the exact metric volume factor is compared with its determinant first variation. H has norm below one, and the displayed interval preserves the Lorentzian signature. The example verifies inverse and determinant identities used before the source connection and curvature variations; it does not assign curvature to a constant matrix or replace their covariant derivative terms. The twice-differentiable Taylor bound in section 2.54 justifies a quadratic remainder under its stated second-derivative bound; first differentiability alone only supplies a little-o remainder. <span class="figure-conditions">Conditions: Background diag(-1,1,1,1); constant symmetric H printed in source; 0.0001 ≤ ε ≤ 0.9; Auxiliary Euclidean spectral norm for error only; the 4x4 path is not a physical solution.</span> <span class="figure-status">Calculated matrix example.</span> <a class="figure-section" href="#section-2-31">§2.31</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0019 -->

### 2.32 Gauge covariance and the varied Bianchi identity {#section-2-32}

Choose the active convention $\delta_\xi h=\mathcal L_\xi\bar g
=2\bar\nabla_{(\mu}\xi_{\nu)}$. Covariance of the Einstein tensor gives

$$\begin{equation}
 \delta G[\mathcal L_\xi\bar g]=\mathcal L_\xi\bar G.
\end{equation} \tag{2.97}$$

It vanishes for a Ricci-flat background. On a background solving an Einstein equation with cosmological constant or matter, it is the variation of the *complete* residual, including transformed matter and the cosmological term, that vanishes along a diffeomorphism. This qualification prevents the historical shorthand $\delta G[\mathcal L_\xi\bar g]=0$ from becoming a false assertion on every sourced background.

Similarly, varying $\nabla^\mu G_{\mu\nu}=0$ gives

$$\begin{equation}
 \begin{aligned}
 0={}&\bar\nabla^\mu\delta G_{\mu\nu}
       -h^{\mu\alpha}\bar\nabla_\alpha\bar G_{\mu\nu}\\
    &-\bar g^{\mu\alpha}\delta\Gamma^\lambda{}_{\alpha\mu}
                                                 \bar G_{\lambda\nu}
       -\bar g^{\mu\alpha}\delta\Gamma^\lambda{}_{\alpha\nu}
                                                 \bar G_{\mu\lambda}.
 \end{aligned}
\end{equation} \tag{2.98}$$

Each term follows by varying one factor: inverse metric, covariant derivative of the tensor, and its two connection actions. The simple divergence-free linearized Einstein tensor is recovered on a vacuum background; the other terms must not be dropped on a general background.



<!-- ATLAS-BEGIN AERA-V02-0020 -->
<figure class="atlas-figure" id="figure-2-17" data-atlas-id="AERA-V02-0020">
<img src="../assets/derived/93c949b2b472d64c6945e3deeb504d481e0b6edb8f24305d3ccaf10642a20af8.svg" style="width:100%" alt="Covariance preserves geometry through a chart change" />
<figcaption><strong>Figure 2.17. Covariance preserves geometry through a chart change.</strong> The displayed two-dimensional spatial chart fixture is x=u, y=v+0.24u², with J=$\begin{bmatrix}1 & 0 \\ 0.48u & 1\end{bmatrix}$ and pulled-back Euclidean metric J<sup>T</sup> J. Its flat intrinsic geometry is unchanged although the coordinate lines and vector components change. This is a simple exact example of natural pullback, not a simulation of a gravitational gauge mode. In the four-dimensional source, δ G[L<sub>ξ</sub> gbar]=L<sub>ξ</sub> Gbar. On a sourced or nonzero-cosmological-constant background, it is the derivative of the complete on-shell residual, including transformed matter, that vanishes along a diffeomorphism. The varied Bianchi identity retains the inverse-metric and connection variation terms; the flat-grid illustration does not justify dropping those terms on general backgrounds. <span class="figure-conditions">Conditions: Spatial chart map x=u,y=v+0.24u²; positive-definite example restricted to the illustrated plane; Four-dimensional gauge identity uses the complete on-shell residual and matched transformed matter.</span> <span class="figure-status">Exact coordinate example with covariant field-law schematic.</span> <a class="figure-section" href="#section-2-32">§2.32</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0020 -->

### 2.33 Flat harmonic dynamics and Newtonian normalization {#section-2-33}

On Minkowski space in four dimensions, put $\widetilde h_{\mu\nu}=h_{\mu\nu}-\tfrac12\eta_{\mu\nu}h$. The tilde is a chapter-local rendering of the source's trace-reversal bar; $\bar g$ continues to denote the background. Since $\widetilde h=-h$, trace reversal is its own inverse. With $v_\nu=\partial^\rho
\widetilde h_{\rho\nu}$, Equation (2.96) becomes

$$\begin{equation}
 G^{(1)}_{\mu\nu}
 =-\tfrac12\Box\widetilde h_{\mu\nu}
  +\partial_{(\mu}v_{\nu)}-\tfrac12\eta_{\mu\nu}\partial^\rho v_\rho.
\end{equation} \tag{2.99}$$

The gauge transformation gives

$$\begin{equation}
 \delta_\xi\widetilde h_{\mu\nu}
 =\partial_\mu\xi_\nu+\partial_\nu\xi_\mu
                -\eta_{\mu\nu}\partial\cdot\xi,
 \qquad \delta_\xi v_\nu=\Box\xi_\nu.
\end{equation} \tag{2.100}$$

Thus imposing $v_\nu=0$ requires a solution of the corresponding gauge-fixing wave equation with its actual boundary data. Residual solutions $\Box\xi_\nu=0$ remain. In physical units with $x^0=ct$,

$$\begin{equation}
 \Box\widetilde h_{\mu\nu}=-\frac{16\pi G_N}{c^4}T_{\mu\nu},
 \qquad \Box=-c^{-2}\partial_t^2+\nabla^2.
\end{equation} \tag{2.101}$$

This follows from $G^{(1)}=8\pi G_NT/c^4$, not from a gauge condition alone.

For a stationary weak field with slow matter, negligible pressure and $T_{00}\simeq\rho_m c^2$, the leading sourced component satisfies $\nabla^2\widetilde h_{00}=-16\pi G_N\rho_m/c^2$. Choosing the decaying Newtonian solution gives

$$\begin{equation}
 \widetilde h_{00}=-4\Phi_N/c^2,\qquad
 h_{00}=-2\Phi_N/c^2,\qquad h_{ij}=-2\Phi_N\delta_{ij}/c^2,
 \qquad \nabla^2\Phi_N=4\pi G_N\rho_m.
\end{equation} \tag{2.102}$$

The inverse trace reversal gives the displayed $h$ components. The slow-particle geodesic equation then yields $d^2x^i/dt^2\simeq-c^2\Gamma^i{}_{00}=-\partial_i\Phi_N$. $\Phi_N$ is a conventional gravitational potential here, not a native closure operator. This derives the normalization in the admitted Einstein limit; it does not derive $G_N$ or a native clock from the ER update parameter.



<!-- ATLAS-BEGIN AERA-V02-0021 -->
<figure class="atlas-figure" id="figure-2-18" data-atlas-id="AERA-V02-0021">
<img src="../assets/derived/1ebce629e583a2265723d7494f3ab6c551f447c10efa7961f9e47eae2b1acc74.svg" style="width:100%" alt="The weak-field source fixes the Newtonian potential" />
<figcaption><strong>Figure 2.18. The weak-field source fixes the Newtonian potential.</strong> For a sphere of mass $M$ and radius $R$ with uniform density $3M/(4\pi R^3)$, the potential at radius $r$ is $\Phi_N=-(G_N M/2R)(3-r^2/R^2)$ inside and $-G_N M/r$ outside. The plot uses $G_N M/(R\,c^2)=0.02$ and encodes $\Phi_N/c^2$ by height and color. Here $G_N$ is the gravitational constant and $c$ the speed of light. The height is a scalar-field display, not a curved-spacetime embedding. The source normalization gives $h_{00}=-2\Phi_N/c^2$, $h_{ij}=-2\Phi_N\delta_{ij}/c^2$, and the slow-particle acceleration $-\nabla\Phi_N$ under the stationary, weak-field, slow-motion assumptions. The interior and exterior values and radial derivatives agree at R. With length-valued coordinates, the Einstein and Ricci components and $8\pi G_N T/c^4$ share dimensions $L^{-2}$; this compatibility does not provide an absolute native energy calibration. <span class="figure-conditions">Conditions: Uniform sphere; $G_N M/(R\,c^2)=0.02$; negligible pressure in the stated Newtonian limit; Figure surface encodes potential; $c$ and $G_N$ retain their physical roles.</span> <span class="figure-status">Calculated conventional weak-field example.</span> <a class="figure-section" href="#section-2-33">§2.33</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0021 -->

## 2.34 Radiation, tensor polarization and observable response {#section-2-34}

In a flat vacuum wave region, substitution of a nonzero Fourier mode $\widetilde h_{\mu\nu}=A_{\mu\nu}e^{ik\cdot x}$ into (2.101) gives $k^2=0$. The harmonic gauge condition gives $k^\mu A_{\mu\nu}=0$. The measured field is the real part of the mode. In the admitted TT specialization the time components vanish and the spatial tensor is transverse and trace-free. Equation (1.131) gives its two readable helicity laws. As explained in §1.42, the native spin-two sector is adopted. Transporting rotations requires an invariant image, and identification with a specified native action requires the intertwining relation.

For a unit spatial direction $n$, define

$$\begin{equation}
 P_{ij}=\delta_{ij}-n_in_j,\qquad
 \Lambda^{\mathrm{TT}}_{ij,kl}
    =P_{i(k}P_{l)j}-\tfrac12P_{ij}P_{kl},\qquad
 h^{\mathrm{TT}}_{ij}=\Lambda^{\mathrm{TT}}_{ij,kl}h_{kl}.
\end{equation} \tag{2.103}$$

$P^2=P$, $Pn=0$ and $\operatorname{tr}P=2$ show that the output is transverse and traceless. Applying the map to an already transverse traceless tensor returns that tensor, hence $\Lambda^{\mathrm{TT}}$ is idempotent on symmetric tensors. This proves the projection rather than merely attaching the label TT.

For an orthonormal transverse pair $(p,q)$,

$$\begin{align}
 e^+&=p\otimes p-q\otimes q,&
 e^\times&=p\otimes q+q\otimes p,\\
 e^A:e^B&=2\delta^{AB},&
 h^{\mathrm{TT}}&=h_+e^++h_\times e^\times.
\end{align} \tag{2.104}$$

The two tensors span the symmetric trace-free tensors in the two-dimensional transverse plane. Under $p'=\cos\psi\,p+\sin\psi\,q$, $q'=-\sin\psi\,p+\cos\psi\,q$, direct multiplication gives

$$\begin{equation}
 \begin{pmatrix}h_+'\\h_\times'\end{pmatrix}
 =\begin{pmatrix}\cos2\psi&\sin2\psi\\-\sin2\psi&\cos2\psi\end{pmatrix}
   \begin{pmatrix}h_+\\h_\times\end{pmatrix},\qquad
 h_+'\pm ih_\times'=e^{\mp2i\psi}(h_+\pm ih_\times).
\end{equation} \tag{2.105}$$

The factor of two is derived from the tensor basis rotation. It does not create additional polarizations. For complex wave amplitudes, the source also defines the polarization observables

$$\begin{equation}
 \begin{aligned}
 I_{\mathrm{pol}}&=|h_+|^2+|h_\times|^2,&
 Q_{\mathrm{pol}}&=|h_+|^2-|h_\times|^2,\\
 U_{\mathrm{pol}}&=2\operatorname{Re}(h_+h_\times^*),&
 V_{\mathrm{pol}}&=2\operatorname{Im}(h_+h_\times^*).
 \end{aligned}
\end{equation} \tag{2.106}$$

Their suffixes mark these local Stokes-like roles rather than native objects with shared letters.

### 2.35 Tides and strain {#section-2-35}

For a congruence of freely falling worldlines, the separation field satisfies the source Jacobi equation

$$\begin{equation}
 \frac{D^2\xi^\mu}{d\tau^2}
   =-R^\mu{}_{\nu\rho\sigma}u^\nu\xi^\rho u^\sigma.
\end{equation} \tag{2.107}$$

It follows by differentiating $\nabla_u u=0$ along a commuting variation field and using the curvature commutator. In a local detector frame, TT gauge gives

$$\begin{equation}
 R_{0i0j}^{(1)}=-\frac1{2c^2}\ddot h^{\mathrm{TT}}_{ij},\qquad
 \frac{d^2\xi^i}{dt^2}=\tfrac12\ddot h^{\mathrm{TT}\,i}{}_j\xi^j.
\end{equation} \tag{2.108}$$

The $c^{-2}$ belongs to curvature components when $x^0=ct$; multiplication by the detector four-velocity removes it in the acceleration equation. Expanding the spatial proper length of a short arm along a unit vector $n$ gives

$$\begin{equation}
 \frac{\delta L}{L}=\tfrac12n^in^jh^{\mathrm{TT}}_{ij}.
\end{equation} \tag{2.109}$$

This is the long-wavelength idealization. Light propagation, antenna geometry, calibration and noise are further detector inputs.



<!-- ATLAS-BEGIN AERA-V02-0022 -->
<figure class="atlas-figure" id="figure-2-19" data-atlas-id="AERA-V02-0022">
<img src="../assets/derived/4cf33c1e8b89a2c217e65c04ab12f55d07451db335bc91be1199d596cc7842c2.svg" style="width:100%" alt="Two transverse tensor patterns" />
<figcaption><strong>Figure 2.19. Two transverse tensor patterns.</strong> For propagation along z, the transverse tensors are e<sub>+</sub>=diag(1,-1,0) and e<sub>×</sub> with xy=yx=1. Displayed rings obey δ ξ=(h<sub>TT</sub>/2)ξ with h=0.36 cos(phase)e<sub>A</sub>; phase is the vertical display coordinate and the displacement is exaggerated. The readout is the real linearized tensor field. The rotated basis components trace (cos 2ψ,-sin 2ψ), making the factor two visible without creating extra polarizations. The same TT field drives geodesic-deviation acceleration ḧ ξ/2 and short-arm strain n<sup>i</sup> n<sup>j</sup> h<sub>ij</sub>/2. These conventional relations use a flat vacuum background, the long-wavelength approximation and a unit arm direction n. They illustrate the readable helicities of §1.42 without fitting an instrument response or deriving the adopted native sector. <span class="figure-conditions">Conditions: Minkowski wave region; z propagation; displacement amplitude 0.36 for visibility; Long-wavelength detector approximation; no calibrated strain; vertical axis is phase.</span> <span class="figure-status">Calculated linear tensor illustration.</span> <a class="figure-section" href="#section-2-35">§2.35</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0022 -->

### 2.36 Retarded fields and the quadrupole calculation {#section-2-36}

For a compact weak source with a chosen retarded boundary condition, the flat wave Green function gives

$$\begin{equation}
 \widetilde h_{\mu\nu}(t,\mathbf x)
 =\frac{4G_N}{c^4}\int\frac{T_{\mu\nu}
       (t-|\mathbf x-\mathbf x'|/c,\mathbf x')}
                           {|\mathbf x-\mathbf x'|}\,d^3x'.
\end{equation} \tag{2.110}$$

For a distant observer and a slow compact source, conservation and integration by parts with vanishing surface flux imply

$$\begin{equation}
 \frac{d^2}{dt^2}\int\frac{T^{00}}{c^2} x_i x_j\,d^3x
       =2\int T_{ij}\,d^3x.
\end{equation} \tag{2.111}$$

The identity uses the energy density divided by the square of the speed of light. To obtain the leading mass moment, use $\partial_tT^{00}=-c\partial_kT^{k0}$ once and $\partial_tT^{0i}=-c\partial_kT^{ki}$ a second time, with $T^{00}\simeq\rho_m c^2$; the two derivatives of $x_ix_j$ contribute the symmetric pair. Defining the trace-free moment

$$\begin{equation}
 Q_{ij}=\int\rho_m(x_ix_j-\tfrac13r^2\delta_{ij})\,d^3x,
\end{equation} \tag{2.112}$$

the transverse-traceless projection removes the trace contribution. At leading order in source size divided by wavelength, the distance expansion gives

$$\begin{equation}
 h^{\mathrm{TT}}_{ij}(t,r\mathbf n)
 =\frac{2G_N}{c^4r}\Lambda^{\mathrm{TT}}_{ij,kl}(\mathbf n)
          \ddot Q_{kl}(t-r/c)+O(r^{-2}).
\end{equation} \tag{2.113}$$

The displayed remainder describes the distance expansion at the retained multipole order. Higher multipoles from the variation of retarded time across the source can still decay as inverse distance. They are omitted separately by the long-wavelength approximation.

In the short-wavelength averaging regime the recorded effective wave stress and outgoing flux are

$$\begin{align}
 t^{\mathrm{GW}}_{\mu\nu}
   &=\frac{c^4}{32\pi G_N}
      \left\langle\nabla_\mu h^{\mathrm{TT}}_{ij}
                        \nabla_\nu h_{\mathrm{TT}}^{ij}\right\rangle,\\
 \mathcal F_{\mathrm{GW}}
   &=\frac{c^3}{32\pi G_N}
                 \left\langle\dot h^{\mathrm{TT}}_{ij}
                                      \dot h_{\mathrm{TT}}^{ij}\right\rangle.
\end{align} \tag{2.114}$$

The source presents this averaged second-order construction, not an exact pointwise tensor for gravitational energy at every scale. Substituting Equation (2.113) and integrating over angles gives

$$\begin{equation}
 P_{\mathrm{GW}}=\frac{G_N}{5c^5}
                     \left\langle\dddot Q_{ij}\dddot Q^{ij}\right\rangle.
\end{equation} \tag{2.115}$$

The coefficient follows from $\int n_in_jd\Omega=(4\pi/3)\delta_{ij}$ and $\int n_in_jn_kn_ld\Omega=(4\pi/15)
(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})$: for symmetric trace-free $X$, $\int(\Lambda^{\mathrm{TT}}X): (\Lambda^{\mathrm{TT}}X)d\Omega
=(8\pi/5)X:X$. Together with the $4G_N^2/(c^8r^2)$ waveform factor this gives the displayed power. No native source model or empirical binary fit is inferred.



<!-- ATLAS-BEGIN AERA-V02-0023 -->
<figure class="atlas-figure" id="figure-2-20" data-atlas-id="AERA-V02-0023">
<img src="../assets/derived/949c309dce3b3348611cfe5d2d35cd44d8c4e1cab84fdbb4f02aef7e92c677cb.svg" style="width:100%" alt="A quadrupole source and its radiative angular pattern" />
<figcaption><strong>Figure 2.20. A quadrupole source and its radiative angular pattern.</strong> Take two equal masses on opposite points of a slow circular orbit in the xy plane. The trace-free mass quadrupole oscillates at twice the orbital frequency. After applying the supplied TT projector and the retarded-time prescription, the axial normalized plus and cross strains are -cos(2 Ω t<sub>ret</sub>) and -sin(2 Ω t<sub>ret</sub>), respectively. Averaging over phase gives the normalized angular power pattern (1+6 cos²θ+cos⁴θ)/8; radius and color both encode this dimensionless pattern. This leading approximation assumes compact slow matter, distant observation, vanishing source surface flux and short-wavelength averaging for wave stress. It is not a strong-field binary evolution or a native binary calibration. Numerical spherical quadrature verifies the manuscript&#x27;s TT angular integral against 8 π X:X/5 for an independent trace-free matrix X. <span class="figure-conditions">Conditions: Equal masses, fixed circular orbit, Ω a/c much less than 1, observer radius much larger than orbit; Strain normalized; no fitted mass, distance or observed data.</span> <span class="figure-status">Calculated conventional quadrupole example.</span> <a class="figure-section" href="#section-2-36">§2.36</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0023 -->

### 2.37 Curved propagation, memory and focusing {#section-2-37}

On an admitted Ricci-flat background in the appropriate Lorenz/trace sector, the recorded equation is

$$\begin{equation}
 \bar\Box h_{\mu\nu}+2\bar R_{\mu\rho\nu\sigma}h^{\rho\sigma}=0.
\end{equation} \tag{2.116}$$

For $h_{\mu\nu}=\operatorname{Re}(Ae_{\mu\nu}e^{i\theta/\epsilon})$, on a region where the leading tensor amplitude is nonzero, the coefficient of $\epsilon^{-2}$ gives $k^2=0$, where $k=d\theta$. Since $k$ is a gradient, $k^\nu\nabla_\nu k_\mu=\tfrac12\nabla_\mu(k^2)=0$. Where the leading amplitude is nonzero, take $A$ real and positive and $e_{\mu\nu}$ a normalized transverse traceless polarization in a fixed radiative gauge. At order $\epsilon^{-1}$, the wave operator gives $2k^\rho\nabla_\rho(Ae_{\mu\nu})+(\nabla_\rho k^\rho)Ae_{\mu\nu}=0$. The algebraic curvature term first contributes at order $\epsilon^0$. Taking the real part of the contraction with the conjugate unit polarization eliminates its derivative by normalization. This gives the flux law, and substitution gives parallel transport. Combining these results with the polarization constraints gives

$$\begin{equation}
 \nabla_\mu(A^2k^\mu)=0,\qquad
 k^\rho\nabla_\rho e_{\mu\nu}=0,
 \qquad k^\mu e_{\mu\nu}=0,\quad g^{\mu\nu}e_{\mu\nu}=0.
\end{equation} \tag{2.117}$$

Thus ray propagation, amplitude focusing and polarization transport have different roles. Locally a normally hyperbolic operator's retarded Green function has schematic direct/tail form $U\delta_+(\sigma)+V\Theta_+(-\sigma)$ in a suitable normal neighborhood; the coefficients, tensor transport and boundary prescription depend on the operator. This is not a numerical native Green function supplied by a label.

Radiative memory is the asymptotic difference

$$\begin{equation}
 \Delta h^{\mathrm{TT}}_{ij}
 =\lim_{u\to+\infty}h^{\mathrm{TT}}_{ij}(u)
  -\lim_{u\to-\infty}h^{\mathrm{TT}}_{ij}(u).
\end{equation} \tag{2.118}$$

A proposed additional native memory component still requires its sourced calculation. For an affinely parameterized timelike geodesic congruence with unit tangent, decompose its projected velocity gradient into expansion, shear and vorticity. Taking the trace of its covariant evolution gives

$$\begin{equation}
 \frac{d\theta}{d\tau}
 =-\frac{\theta^2}{3}-\sigma_{\mu\nu}\sigma^{\mu\nu}
     +\omega_{\mu\nu}\omega^{\mu\nu}-R_{\mu\nu}u^\mu u^\nu.
\end{equation} \tag{2.119}$$

The projected identity follows from the differentiated geodesic equation and the curvature commutator; the trace of the squared projected gradient is $\theta^2/3+\sigma^2-\omega^2$. For an affinely parameterized null congruence, the screen has dimension two, giving

$$\begin{equation}
 \frac{d\theta}{d\lambda}
 =-\frac{\theta^2}{2}-\sigma_{\mu\nu}\sigma^{\mu\nu}
     +\omega_{\mu\nu}\omega^{\mu\nu}-R_{\mu\nu}k^\mu k^\nu.
\end{equation} \tag{2.120}$$

Acceleration or nonaffine parametrization requires its additional terms. Energy conditions and global assumptions remain necessary for focusing or singularity theorems beyond these local identities.



<!-- ATLAS-BEGIN AERA-V02-0024 -->
<figure class="atlas-figure" id="figure-2-21" data-atlas-id="AERA-V02-0024">
<img src="../assets/derived/54a612a5b8cf86d426ad7b696265d54937bcb3d550f47b36621124abd29f9374.svg" style="width:100%" alt="Ray-tube transport and a lasting offset" />
<figcaption><strong>Figure 2.21. Ray-tube transport and a lasting offset.</strong> Left, a prescribed circular ray-tube radius r(λ)=1-0.18 λ on 0≤λ≤3 illustrates the geometric-optics flux relation A² times transverse area=constant. Choosing A=1/r makes the product exactly constant. The Euclidean tube is a display of area transport, not a reconstructed curved spacetime; its converging rays do not select a native metric or clock. Right, h(u)=(1+tanh u)/2+0.32 exp(-u²/2) sin(5u) is a declared dimensionless waveform template with asymptotic offset one. It illustrates the definition of radiative memory only. Source polarization transport, curvature-dependent propagation and the direct/tail Green-function structure have their own connection, tensor and boundary data; no additional native memory component is computed by this illustration. <span class="figure-conditions">Conditions: Tube radius 1-0.18 λ; amplitude 1/r; chosen display parameter and no physical calibration; Illustrative smooth step plus oscillatory burst; not a retarded solution of a supplied source.</span> <span class="figure-status">Declared optical and waveform illustrations.</span> <a class="figure-section" href="#section-2-37">§2.37</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0024 -->

## 2.38 Initial data, constraints and evolution {#section-2-38}

Use $c=1$, signature $(-+++)$, a spacelike slice with future unit normal $n^\mu n_\mu=-1$, and the convention

$$\begin{equation}
 \gamma_{\mu\nu}=g_{\mu\nu}+n_\mu n_\nu,\qquad
 K_{ij}=-\tfrac12\mathcal L_n\gamma_{ij},\qquad
 \partial_t=Nn+\beta.
\end{equation} \tag{2.121}$$

The line element is $ds^2=-N^2dt^2+\gamma_{ij}(dx^i+\beta^idt)(dx^j+\beta^jdt)$. This $K$ is extrinsic curvature, not the connection-difference tensor $K^\rho{}_{\mu\nu}$ or an ER kernel matrix in earlier local formulas. Its sign is fixed here; a positive-normal-Lie-derivative convention elsewhere cannot be copied into these equations without conversion.

Project the same matter tensor:

$$\begin{equation}
 \rho=T_{\mu\nu}n^\mu n^\nu,\qquad
 j_i=-\gamma_i{}^\mu T_{\mu\nu}n^\nu,\qquad
 S_{ij}=\gamma_i{}^\mu\gamma_j{}^\nu T_{\mu\nu},\quad S=\gamma^{ij}S_{ij}.
\end{equation} \tag{2.122}$$

The contracted Gauss and Codazzi identities, with these normal and curvature conventions, give the normal-normal and normal-spatial Einstein projections:

$$\begin{align}
 {}^{(3)}R+K^2-K_{ij}K^{ij}&=16\pi G_N\rho+2\Lambda,\\
 D_j(K^{ij}-\gamma^{ij}K)&=8\pi G_Nj^i.
\end{align} \tag{2.123}$$

For example, the first follows from $2G_{\mu\nu}n^\mu n^\nu={} ^{(3)}R+K^2-K_{ij}K^{ij}$ and $g(n,n)=-1$. The second is the contracted normal-spatial curvature identity. These projections also explain why a scalar density alone cannot close the initial-value data.

The metric evolution is the definition of $K$ written along $\partial_t$:

$$\begin{equation}
 (\partial_t-\mathcal L_\beta)\gamma_{ij}=-2NK_{ij}.
\end{equation} \tag{2.124}$$

The spatial Einstein projection gives

$$\begin{equation}
 \begin{aligned}
 (\partial_t-\mathcal L_\beta)K_{ij}
 ={}&-D_iD_jN
   +N({}^{(3)}R_{ij}+KK_{ij}-2K_{ik}K^k{}_j)\\
 &-8\pi G_NN\left(S_{ij}-\tfrac12\gamma_{ij}(S-\rho)\right)
   -N\Lambda\gamma_{ij}.
 \end{aligned}
\end{equation} \tag{2.125}$$

One obtains it by decomposing the spacetime Ricci tensor into spatial curvature, normal variation of $K$, lapse acceleration and quadratic extrinsic terms, then using the trace-reversed Einstein source. The trace reversal supplies the $S-\rho$ combination; the cosmological term has the displayed negative sign with this $K$. These are the full supplied evolution equations, not a choice of native lapse, shift or matter equations.

The contracted Bianchi identities together with source conservation give a homogeneous propagation system for constraint violations once the evolution equations hold. Under the regularity, gauge, boundary and uniqueness hypotheses of that system, zero initial violations remain zero. This conditional argument does not itself prove well-posedness for every native source prescription. In the conventional canonical formulation with appropriate boundary conditions, the smeared constraints obey

$$\begin{align}
 \{\operatorname{Diff}_{\mathrm{ADM}}[\vec N],\operatorname{Diff}_{\mathrm{ADM}}[\vec M]\}
   &=\operatorname{Diff}_{\mathrm{ADM}}[[\vec N,\vec M]],\\
 \{\operatorname{Diff}_{\mathrm{ADM}}[\vec N],\operatorname{Ham}_{\mathrm{ADM}}[M]\}
   &=\operatorname{Ham}_{\mathrm{ADM}}[\mathcal L_{\vec N}M],\\
 \{\operatorname{Ham}_{\mathrm{ADM}}[N],\operatorname{Ham}_{\mathrm{ADM}}[M]\}
   &=\operatorname{Diff}_{\mathrm{ADM}}[\gamma^{ij}(N\partial_jM-M\partial_jN)].
\end{align} \tag{2.126}$$

$\operatorname{Ham}_{\mathrm{ADM}}$ and $\operatorname{Diff}_{\mathrm{ADM}}$ are local names for the conventional Hamiltonian and spatial-diffeomorphism constraints, not native History or unrelated operators. The last bracket contains metric-dependent structure functions. The source records this conventional algebra; it does not supply a Poisson realization for every native constraint. The formal reduced space

$$\begin{equation}
 \Gamma_{\mathrm{phys}}
 =\{\hbox{constraint-satisfying data}\}/\{\hbox{declared gauge orbits}\}
\end{equation} \tag{2.127}$$

retains functional-analytic, boundary and quotient qualifications.



ExpRate is the logarithmic time derivative of the scale factor wherever the latter is nonzero. Its units are inverse time.

<!-- ATLAS-BEGIN AERA-V02-0025 -->
<figure class="atlas-figure" id="figure-2-22" data-atlas-id="AERA-V02-0025">
<img src="../assets/derived/d8b6630dabdc3084f4a729d249635af50d38020f9261d64e914fd5ab3cdb8084.svg" style="width:100%" alt="A foliation separates normal motion from spatial geometry" />
<figcaption><strong>Figure 2.22. A foliation separates normal motion from spatial geometry.</strong> Left, a spacelike-slice schematic separates the future unit normal contribution Nn from the tangential shift β. The page embedding and spacing illustrate their roles and are not a Lorentzian isometric embedding. At right H = ExpRate is constant. The metric ds² = −dt² + exp(2Ht) δ<sub>ij</sub> dx<sup>i</sup> dx<sup>j</sup> with ExpRate = 0.3, Λ = 3H² = 0.27, N = 1 and β = 0 gives γ<sub>ij</sub> = a² δ<sub>ij</sub> and K<sub>ij</sub> = −ExpRate γ<sub>ij</sub> under the chapter&#x27;s negative-Lie-derivative convention. The plotted components satisfy both metric evolution and the vacuum spatial Einstein evolution, including the displayed term −Λ γ<sub>ij</sub>. ExpRate and t are fixture parameters, not recovered native units. Matter projections, constraints and their preservation remain distinct from these slicing relations. <span class="figure-conditions">Conditions: Signature (-,+,+,+); n·n = −1; K = −ℒ<sub>n</sub> γ/2; Flat de Sitter slicing; ExpRate=0.3; Λ=0.27; no source fields; toy units.</span> <span class="figure-status">Foliation schematic and exact conventional example.</span> <a class="figure-section" href="#section-2-38">§2.38</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0025 -->

## 2.39 Source-scoped upstream representations {#section-2-39}

Taking the exterior derivative of the Helicon one-form gives the field strength HelStrength.

The closed native construction in the extended graviton treatment does not identify every historical use of the word Helicon. The recovered source layers also contain the following six expressions, which must be retained with their distinct roles rather than silently combined into one representation theorem:

$$\begin{align}
 A_{\mathrm{wake}}&=-\partial_\theta G_{\mathrm{wake}},
 &\mathrm{HelForm}_{\mathrm{form}}&=\mathrm{HelForm}_i\,dx^i,
 &\mathrm{HelStrength}_{ij}&=\partial_i\mathrm{HelForm}_j-\partial_j\mathrm{HelForm}_i,
 \\
 \mathrm{ShellCouple}_n&=\langle\nabla\mathrm{ShellDrive}_n,\mathcal R \mathrm{PairInput}\rangle,
 &\mathrm{IterSeed}^{(k)}&=\mathcal R^k\mathrm{IterSeed},
 &\mathrm{HelOp}(\mathrm{HelEigenmode}_\alpha)&=\lambda_\alpha \mathrm{HelEigenmode}_\alpha.
\end{align} \tag{2.128}$$

Here the wake labels distinguish the historical source's $A,G$ from the frame translator and Genesis operator. The one-form labels distinguish that local representation from a Hilbert state space, an angular state and a tuple-valued Helicon. The entries $\mathrm{PairInput},\ \mathrm{IterSeed}$ retain their separate roles as pairing input and iteration seed: neither their common typography nor an indexed dependency supplies an identification between the iterated mode and the eigenproblem's domain. The current one-form definition supports $\mathrm{HelStrength}=d\,\mathrm{HelForm}_{\mathrm{form}}$ on its stated manifold; antisymmetry then follows from the exterior derivative. It does not identify this curvature with a non-Abelian Yang--Mills field strength. Likewise, knowing $\mathcal R^k\mathrm{IterSeed}$ does not select a gravitational value of $k$.

The integrated dependency source explicitly supplies the aggregation

$$\begin{equation}
 \mathrm{HelCouple}=\sum_n\mathrm{ShellWeight}_n\mathrm{ShellCouple}_n.
\end{equation} \tag{2.129}$$

Thus absence of an aggregation formula is not the remaining question. The required pairing spaces, the action and domain of $\mathcal R$, the types and normalization of $\mathrm{ShellWeight}_n$, and convergence for an infinite sum must be specified before this expression becomes a numerical or dynamical instance. The native tensor sector is adopted as described in §1.42. Its readable helicity laws do not identify these source expressions with the sector projection. The representation and pairing requirements therefore remain necessary.

### 2.40 A current-conservation variation without an identity assumption {#section-2-40}

An independently supplied contravariant current $J^\mu$ obeying $\nabla_\mu J^\mu=0$ has first variation

$$\begin{equation}
 \bar\nabla_\mu\delta J^\mu
   +\delta\Gamma^\mu_{\mu\nu}\bar J^\nu=0,
 \qquad
 \delta\Gamma^\mu_{\mu\nu}=\tfrac12\bar\nabla_\nu h.
\end{equation} \tag{2.130}$$

The first equality follows by varying $\partial_\mu J^\mu+\Gamma^\mu_{\mu\nu}J^\nu$; the second follows by tracing the Levi-Civita variation and using metric compatibility. The connection term cannot be omitted merely because the background current is conserved. This is a conditional statement about a specified current. It does not identify the native continuity object $C$ with $J$, nor does it replace its supplied Time-Shell construction by a current-conservation ansatz.



<!-- ATLAS-BEGIN AERA-V02-0026 -->
<figure class="atlas-figure" id="figure-2-23" data-atlas-id="AERA-V02-0026">
<img src="../assets/derived/c227f286ecfc2b6ac3e7cbbb59cbcfc7b0a5203ce5705957f003932be28f9541.svg" style="width:100%" alt="Exponential volume and coordinate current have product one. The two divergence variations cancel pointwise." />
<figcaption><strong>Figure 2.23. A conserved current keeps the connection variation.</strong> In four dimensions choose g(ε)=exp(2 ε f(x)) η, $f(x)=0.16\sin x$, and the independently specified contravariant current J<sup>x</sup>=exp(-4 ε f), with other components zero. Then √(|g|) J<sup>x</sup>=1, so the covariant divergence vanishes exactly. At ε=0, h=2f η, the trace is 8f, δ Γ<sup>μ</sup><sub>μx</sub>=4 f′, and ∂<sub>μ</sub> δ J<sup>μ</sup>=-4 f′. The plotted cancellation displays the connection contribution that cannot be removed merely because the background current is conserved. This mathematical fixture does not identify the native continuity object with a contravariant current or replace the Time-Shell construction. <span class="figure-conditions">Conditions: Four-dimensional conformal Minkowski metric; independently supplied spatial current; smooth $f(x)=0.16\sin x$; Dimensionless demonstration with no native-current identification.</span> <span class="figure-status">Exact conformal current example.</span> <a class="figure-section" href="#section-2-40">§2.40</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0026 -->

## 2.41 Pressure, anisotropic stress and exchange between sectors {#section-2-41}

The full source decomposition can be sharpened without adding a matter model. Use $c=1$ in this subsection and a unit timelike $u$. In (2.131), h denotes the spatial projector and q the flux, obtained by replacing the normal in (2.121) and (2.122) with this observer. For the spatial stress $\sigma_{\mu\nu}$ already obtained from the tensor, define

$$\begin{equation}
 p=\tfrac13h^{\mu\nu}\sigma_{\mu\nu},\qquad
 \pi_{\mu\nu}=\sigma_{\mu\nu}-p h_{\mu\nu},\qquad
 T_{\mu\nu}=\rho u_\mu u_\nu+2u_{(\mu}q_{\nu)}
                              +p h_{\mu\nu}+\pi_{\mu\nu}.
\end{equation} \tag{2.131}$$

Since the spatial projector has trace three, $h^{\mu\nu}\pi_{\mu\nu}=0$. With the spatial stress also written as $\mathrm{SpatialStress}$, both of its slots are spatial, as is $q$. This splits the six spatial stress components into one pressure and five anisotropic components. Specifying only $\rho$ leaves flux, pressure and anisotropy undetermined.

For specified interacting actions, linearity of metric variation gives

$$\begin{equation}
 S=\sum_A S_A+S_{\mathrm{int}},\qquad
 T^{\mathrm{tot}}_{\mu\nu}=\sum_A T^{(A)}_{\mu\nu}
                                     +T^{(\mathrm{int})}_{\mu\nu},\qquad
 T^{(\mathrm{int})}_{\mu\nu}
 =-\frac2{\sqrt{-g}}\frac{\delta S_{\mathrm{int}}}{\delta g^{\mu\nu}}.
\end{equation} \tag{2.132}$$

Once an actual sector split, including the interaction contribution, is fixed, the exchange currents may be written

$$\begin{equation}
 \nabla^\mu T^{(A)}_{\mu\nu}=Q^{(A)}_\nu,\qquad
 \sum_A Q^{(A)}_\nu=0.
\end{equation} \tag{2.133}$$

The sum condition is equivalent to total conservation for that complete split. It does not assert separate conservation of each interacting sector or permit interaction energy to be counted twice. The phase--chromatic sector uses the supplied interacting action and variational equations in §2.10, (2.27)–(2.30), with the complete derivation developed in "Gravity, Matter, and Field Coupling." Its interaction stress and exchange terms must be included consistently; historical generic templates are not alternate native actions.



<!-- ATLAS-BEGIN AERA-V02-0027 -->
<figure class="atlas-figure" id="figure-2-24" data-atlas-id="AERA-V02-0027">
<img src="../assets/derived/4b01bc99dbe9743a0140d2ffa7a52597477c174f60a947abc07e32e69b025443.svg" style="width:100%" alt="Energy density does not determine spatial stress" />
<figcaption><strong>Figure 2.24. Energy density does not determine spatial stress.</strong> In an orthonormal frame for u=(1,0,0,0), choose ρ=3, spatial flux q=(0.7,0.25,0.15), and S=diag(1.8,1.1,0.7). The principal-axis ellipsoid encodes the three positive spatial stresses; it is a tensor glyph rather than a material object or metric. The bar plot splits S into p I and trace-free π with p=1.2. With signature (-,+,+,+), $T_{00}=\rho$, $T_{0i}=-q_i$, and $T_{ij}=S_{ij}$. The ADM energy, momentum and stress projections are projections of this one tensor; ρ alone leaves its flux, pressure and anisotropy undetermined. The anisotropic spatial symmetric tensor has five independent components in general, even though this diagonal fixture displays only two independent anisotropies. <span class="figure-conditions">Conditions: Orthonormal observer; ρ=3; q=(0.7,0.25,0.15); S=diag(1.8,1.1,0.7); Ellipsoid axes are display values of S; no energy-condition theorem inferred.</span> <span class="figure-status">Calculated observer-frame tensor example.</span> <a class="figure-section" href="#section-2-41">§2.41</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0027 -->

## 2.42 Frame curvature and embedded geometry {#section-2-42}

The same connection has a differential-form representation. For a frame connection one-form $\omega^a{}_b$, its curvature two-form is

$$\begin{equation}
 \Omega^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b,
 \qquad
 \Omega^a{}_b=\tfrac12R^a{}_{b\mu\nu}\,dx^\mu\wedge dx^\nu.
\end{equation} \tag{2.134}$$

Here $\Omega$ is frame curvature, not the native orientation or vacuum role. Its exterior Bianchi identity follows directly:

$$\begin{equation}
 D\Omega=d\Omega+\omega\wedge\Omega-\Omega\wedge\omega=0.
\end{equation} \tag{2.135}$$

Indeed $d^2\omega=0$, while $d(\omega\wedge\omega)=d\omega\wedge\omega-\omega\wedge d\omega$. Substitution cancels those terms and the two cubic products. In components this is the differential Bianchi identity already used for conservation. For this torsion-free metric connection the algebraic symmetries are

$$\begin{equation}
 R_{abcd}=-R_{bacd}=-R_{abdc},\qquad
 R_{abcd}=R_{cdab},\qquad R_{a[bcd]}=0.
\end{equation} \tag{2.136}$$

The antisymmetry in the differentiated slots is part of the curvature definition; metric compatibility supplies antisymmetry in the other pair. The torsion-free cyclic identity, together with these antisymmetries, gives the pair-exchange identity. These properties are asserted for this connection, not for an arbitrary independent affine connection with torsion or nonmetricity.

For an admitted non-null hypersurface with unit normal $n^2=\epsilon_n=\pm1$, let $\gamma$ be the induced metric and take $K_{ab}=\gamma_a{}^\mu\gamma_b{}^\nu\nabla_\mu n_\nu$ in this paragraph. Decomposing the ambient covariant derivative into its tangential and normal parts gives Gauss's relation

$$\begin{equation}
 {}^{(\Sigma)}R_{abcd}
 =\gamma_a{}^\mu\gamma_b{}^\nu\gamma_c{}^\rho\gamma_d{}^\sigma
                                     R_{\mu\nu\rho\sigma}
   +\epsilon_n(K_{ac}K_{bd}-K_{ad}K_{bc}).
\end{equation} \tag{2.137}$$

For tangent fields $X,Y$, the normal part of $\nabla_XY$ is $-\epsilon_nK(X,Y)n$. Insert this decomposition twice in the ambient curvature commutator and take its tangential component; the products of the normal terms give the quadratic contribution. The sign $\epsilon_n$ is essential: a spacelike hypersurface in Lorentzian spacetime has timelike normal and $\epsilon_n=-1$. Reversing the definition of $K$ changes both factors and leaves this quadratic expression unchanged. The ADM section has already fixed its own negative-$\mathcal L_n\gamma/2$ convention. The historical displayed Gauss formula without an explicit normal-norm factor is used only with this resolved convention, not copied as a signature-independent identity.

For a nondegenerate plane spanned by $u,v$, sectional curvature is

$$\begin{equation}
 K_{\mathrm{sec}}(u,v)
 =\frac{g(R(u,v)v,u)}{g(u,u)g(v,v)-g(u,v)^2}.
\end{equation} \tag{2.138}$$

It is undefined by this quotient on a degenerate plane, and one scalar value is not the complete Riemann tensor. A round two-sphere has $ds^2=a^2(d\theta^2+\sin^2\theta\,d\phi^2)$. Its nonzero connection coefficients are $\Gamma^\theta{}_{\phi\phi}=-\sin\theta\cos\theta$ and $\Gamma^\phi{}_{\theta\phi}=\Gamma^\phi{}_{\phi\theta}=\cot\theta$. Substitution gives $R_{\theta\phi\theta\phi}=a^2\sin^2\theta$, $K_{\mathrm{sec}}=a^{-2}$ and scalar curvature $R=2/a^2$. This is a conventional fixture, not a newly inferred native sphere realization.



<!-- ATLAS-BEGIN AERA-V02-0028 -->
<figure class="atlas-figure" id="figure-2-25" data-atlas-id="AERA-V02-0028">
<img src="../assets/derived/23a087044db5bc0b7510ea4057ac9c4eaa9535d045104eb57c47548fb289184a.svg" style="width:95%" alt="Intrinsic curvature survives a change of frame" />
<figcaption><strong>Figure 2.25. Intrinsic curvature survives a change of frame.</strong> The fixture is a round sphere of radius a=1. Three geodesic quarter arcs bound an octant with area π a²/2; parallel transport around this oriented loop turns a tangent vector through π/2. The start and return arrows occupy the same base point and display distinct transported tangent directions. The source sphere has sectional curvature a<sup>−2</sup> and scalar curvature 2a<sup>−2</sup>. In an orthonormal two-frame, the nonzero Riemann entries satisfy $R_{1212}=R_{2121}=a^{-2}$ and $R_{1221}=R_{2112}=-a^{-2}$, illustrating pair antisymmetry and pair exchange. Frame curvature and its exterior Bianchi identity refer to the selected torsion-free metric-compatible connection. The diagram does not assume native ER geometry is a sphere; a Lorentzian hypersurface Gauss relation also requires its explicit normal-norm sign. <span class="figure-conditions">Conditions: Unit sphere in Euclidean 3-space; orthonormal frame; positively oriented octant loop; Ordinary Levi-Civita connection; not a native spherical realization.</span> <span class="figure-status">Calculated conventional sphere geometry.</span> <a class="figure-section" href="#section-2-42">§2.42</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0028 -->

## 2.43 Classical strong-field geometry {#section-2-43}

An asymptotically flat black-hole region and its event horizon are defined by

$$\begin{equation}
 \mathcal B=M\setminus J^-(\mathcal I^+),\qquad
 \mathcal H^+=\partial J^-(\mathcal I^+),
\end{equation} \tag{2.139}$$

where $\mathcal I^+$ is future null infinity in the specified conformal completion. The calligraphic display here denotes the source's script null infinity, not a new object. These global causal definitions do not identify every apparent or trapped surface with an event horizon.

### 2.44 Spherical vacuum and its coordinate boundary {#section-2-44}

In $c=1$ units on a regular static spherical region, take

$$\begin{equation}
 ds^2=-e^{2\nu(r)}dt^2+e^{2\lambda_r(r)}dr^2+r^2d\Omega_2^2.
\end{equation} \tag{2.140}$$

The subscript on $\lambda_r$ distinguishes this radial metric function from ER coupling and affine parameters. Put $f=e^{-2\lambda_r}$. The independent vacuum Einstein components reduce to

$$\begin{equation}
 0=G^t{}_t=\frac{f-1}{r^2}+\frac{f'}r,\qquad
 0=G^r{}_r=\frac{f-1}{r^2}+\frac{2f\nu'}r.
\end{equation} \tag{2.141}$$

The first integrates $(rf)'=1$, giving $f=1+C/r$. The second then gives $2\nu'=f'/f$. Normalizing the static time at infinity sets $e^{2\nu}=f$; Newtonian matching gives $C=-2G_NM$. Therefore, restoring physical time,

$$\begin{equation}
 ds^2=-\left(1-\frac{2G_NM}{c^2r}\right)c^2dt^2
 +\left(1-\frac{2G_NM}{c^2r}\right)^{-1}dr^2+r^2d\Omega_2^2,
 \qquad r_s=\frac{2G_NM}{c^2}.
\end{equation} \tag{2.142}$$

This derives the static spherical vacuum family in its stated domain; it is not a proof of every hypothesis of a general uniqueness theorem.

Set $m=G_NM/c^2$ and return to a length-valued time coordinate. On the exterior, $r_*=r+2m\log|r/(2m)-1|$ has $dr_*/dr=f^{-1}$. With $v=t+r_*$ the metric becomes

$$\begin{equation}
 ds^2=-f\,dv^2+2\,dv\,dr+r^2d\Omega_2^2.
\end{equation} \tag{2.143}$$

The $v,r$ block has determinant $-1$ at $r=2m$, so the static-coordinate divergence there is removable. The curvature invariant is instead

$$\begin{equation}
 \mathcal K=R_{\alpha\beta\gamma\delta}R^{\alpha\beta\gamma\delta}
             =\frac{48m^2}{r^6}.
\end{equation} \tag{2.144}$$

It remains finite at $r=2m$ for $M>0$ and diverges at $r=0$. Finite curvature invariants alone would not prove global geodesic completeness in a general geometry.



<!-- ATLAS-BEGIN AERA-V02-0030 -->
<figure class="atlas-figure" id="figure-2-26" data-atlas-id="AERA-V02-0030">
<img src="../assets/derived/7d819a5b20b9646c5bd9b2045a66e79fa9e53683469d477f313e599531fc813b.svg" style="width:100%" alt="A spatial embedding at the Schwarzschild coordinate boundary" />
<figcaption><strong>Figure 2.26. A spatial embedding at the Schwarzschild coordinate boundary.</strong> For the Schwarzschild exterior equatorial constant-static-time slice, $\mathrm{d}\ell^2=(1-2m/r)^{-1}\mathrm{d}r^2+r^2\,\mathrm{d}\phi^2$. Embedding its r≥2m region in Euclidean three-space gives 1+(dz/dr)²=(1-2m/r)<sup>−1</sup> and z=2 √(2m(r-2m)); the display uses $m=1$ and the upper branch only. This embedding is a derived visualization of the specified spatial metric, not the full Lorentzian geometry, an interior, or a native topology claim. The orange rim is the boundary of this static slice chart. In ingoing coordinates v=t+r<sub>*</sub>, the spacetime (v,r) metric block has determinant -1 at r=2m, showing the removable static-coordinate pole. The separate curvature-invariant plate distinguishes this regular horizon from r=0; an embedding alone does not prove geodesic completeness. <span class="figure-conditions">Conditions: Schwarzschild exterior; equatorial constant static time; $m=1$; upper Euclidean embedding branch; No black-hole interior or wormhole topology is inferred from this restricted surface.</span> <span class="figure-status">Exact conventional exterior spatial embedding.</span> <a class="figure-section" href="#section-2-44">§2.44</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0030 -->

### 2.45 Charged and rotating families with their units retained {#section-2-45}

In a conventional electromagnetic normalization, the source's spherical charged lapse is

$$\begin{equation}
 f_{\mathrm{RN}}(r)
 =1-\frac{2G_NM}{c^2r}
       +\frac{G_NQ^2}{4\pi\epsilon_0c^4r^2}.
\end{equation} \tag{2.145}$$

Writing $q_e^2=G_NQ^2/(4\pi\epsilon_0c^4)$ and $a=J/(Mc)$, the horizon polynomials and roots are

$$\begin{align}
 \Delta_{\mathrm K}&=r^2-2mr+a^2,&
 \Delta_{\mathrm{KN}}&=r^2-2mr+a^2+q_e^2,\\
 r_\pm&=m\pm\sqrt{m^2-a^2-q_e^2},&
 a^2+q_e^2&\leq m^2.
\end{align} \tag{2.146}$$

The Kerr specialization has $q_e=0$, while Reissner--Nordström has $a=0$. The roots follow by the quadratic formula. Equality is extremal; a negative discriminant does not give real stationary horizons of this family. The polynomial is not, by itself, a construction of the complete rotating metric or a theorem that all native states are described by these three parameters.

For Kerr, $\Sigma=r^2+a^2\cos^2\theta$. With the usual stationary generator normalization, the recorded horizon quantities in $c=1$ units are

$$\begin{equation}
 A_H=4\pi(r_+^2+a^2),\qquad
 \Omega_H^{\mathrm{rot}}=\frac a{r_+^2+a^2},\qquad
 \kappa_H^{\mathrm{geom}}=\frac{r_+-r_-}{2(r_+^2+a^2)}.
\end{equation} \tag{2.147}$$

The superscripts distinguish angular velocity and geometric surface gravity from unrelated native orientation or gravitational coupling symbols. For a simple static root with the same time normalization, $|\kappa_H^{\mathrm{geom}}|=|f'(r_h)|/2$. It also follows from the Killing horizon identities

$$\begin{equation}
 \xi^\nu\nabla_\nu\xi^\mu=\kappa_H^{\mathrm{geom}}\xi^\mu,
 \qquad\nabla_\mu(\xi^2)=-2\kappa_H^{\mathrm{geom}}\xi_\mu
                      \quad\hbox{on the horizon}.
\end{equation} \tag{2.148}$$

Rescaling $\xi$ rescales the surface gravity, so its normalization must remain part of the data. A cosmological constant changes the static lapse to $f=1-2m/r-\Lambda r^2/3$; black-hole and cosmological roots have different causal roles.

### 2.46 Photon orbits, weak lensing and shadow data {#section-2-46}

Use an affinely parametrized equatorial null geodesic in a regular static spherical region with areal radius $r$. Take $g_{tt}=-f(r)$ with $f(r)>0$, $g_{rr}>0$ and no mixed terms. With $c=1$ the cyclic coordinates give $E=f\dot t$ and $L=r^2\dot\phi$, with dots denoting affine derivatives. For nonradial scattering with time normalized at infinity, $b=|L/E|$ is the impact parameter and $b_c$ its critical value. The null equation is $f g_{rr}\dot r^2+fL^2/r^2=E^2$. With $g_{rr}=1/f(r)$ it becomes

$$\begin{equation}
 \dot r^2+\frac{f(r)L^2}{r^2}=E^2.
\end{equation} \tag{2.149}$$

A circular orbit requires $rf'-2f=0$. For Schwarzschild, this gives $r_{\mathrm{ph}}=3m$ and

$$\begin{equation}
 b_c^2=\frac{r_{\mathrm{ph}}^2}{f(r_{\mathrm{ph}})}=27m^2,
 \qquad b_c=3\sqrt3\,m.
\end{equation} \tag{2.150}$$

The second derivative of $f/r^2$ is negative there, giving the unstable circular orbit in this exterior solution. The observed shadow additionally depends on the observer and emission model.

With $u=1/r$, the same null equation gives $u''+u=3mu^2$, where primes now mean differentiation with respect to $\phi$. For $m/b\ll1$, start with $u_0=\sin\phi/b$. A particular first correction is

$$\begin{equation}
 u(\phi)=\frac{\sin\phi}{b}
          +\frac{m}{2b^2}(3+\cos2\phi)+O(m^2/b^3).
\end{equation} \tag{2.151}$$

The two zeros shift to $\phi\simeq-2m/b$ and $\phi\simeq\pi+2m/b$. Thus the leading deflection is

$$\begin{equation}
 \alpha=\frac{4G_NM}{bc^2}+O((m/b)^2).
\end{equation} \tag{2.152}$$

This is a conventional weak-lensing result, distinct from radiation and from any measured native deviation.

## 2.47 Trapping, causal horizons and the source information boundary {#section-2-47}

For a compact spacelike two-surface, choose future null normals $\ell,n$ with $\ell\cdot n=-1$. Its metric and expansions are

$$\begin{equation}
 q_{ab}=g_{ab}+\ell_an_b+n_a\ell_b,\qquad
 \theta_{(\ell)}=q^{ab}\nabla_a\ell_b,\qquad
 \theta_{(n)}=q^{ab}\nabla_an_b.
\end{equation} \tag{2.153}$$

This surface metric $q_{ab}$ is unrelated to the native continuity variable. Both expansions negative define a future trapped surface; the common future marginal condition is $\theta_{(\ell)}=0$, $\theta_{(n)}<0$. A tube of such leaves may be spacelike, null or timelike. The standard dynamical-horizon case is spacelike, and an outer trapping condition is $\mathcal L_n\theta_{(\ell)}<0$. Under a positive rescaling $\ell\mapsto a\ell$, $n\mapsto a^{-1}n$, the projected derivative of $a$ drops out because $q^{ab}\ell_b=0$, so each expansion rescales positively and its sign is preserved.

The area element obeys

$$\begin{equation}
 \frac{d}{d\lambda}\log\sqrt{\det q}=\theta.
\end{equation} \tag{2.154}$$

It follows from the determinant derivative and the projected deformation tensor. For an affinely parameterized, hypersurface-orthogonal congruence with null convergence $R_{ab}k^ak^b\geq0$, the null Raychaudhuri equation gives $d\theta/d\lambda\leq-\theta^2/2$. If $\theta_0<0$, then $d(1/\theta)/d\lambda\geq1/2$ until a focal point; if the generators extend to affine length $2/|\theta_0|$ and these hypotheses persist up to focusing, a focal point occurs no later than that bound. Otherwise an earlier end of the available affine interval can preclude this conclusion. Turning this local focusing result into geodesic incompleteness or a classical event-horizon area theorem requires the relevant additional global causal, completeness and energy hypotheses. The theorem schema alone is not their proof.

A future Cauchy horizon bounds prediction from a partial Cauchy surface:

$$\begin{equation}
 H^+(\Sigma)=\overline{D^+(\Sigma)}\setminus I^-(D^+(\Sigma)).
\end{equation} \tag{2.155}$$

An apparent horizon instead refers to a marginal outer trapped boundary on a chosen slice. Neither is identified with the global event horizon by name.

For stationary black-hole variations with the standard classical assumptions, the source records the first law and Smarr relation in $c=1$ conventions:

$$\begin{align}
 \delta M&=\frac{\kappa_H^{\mathrm{geom}}}{8\pi G_N}\delta A_H
           +\Omega_H^{\mathrm{rot}}\delta J+\Phi_H^{\mathrm{el}}\delta Q,\\
 M&=\frac{\kappa_H^{\mathrm{geom}}A_H}{4\pi G_N}
                  +2\Omega_H^{\mathrm{rot}}J+\Phi_H^{\mathrm{el}}Q.
\end{align} \tag{2.156}$$

The stationary-family laws and their energy/boundary assumptions are inherited accepted results here; the supplied scalar horizon polynomials alone are not a proof of their general covariant phase-space form. They do not apply unchanged to arbitrary nonequilibrium native configurations or quantum evaporation.

The horizon record HorRecord includes the outgoing readout. The intrinsic record HorizonInfo replaces that readout with chirality data and moves the kernel to the final slot. Entropy uses HorCount, the number of admissible microconfigurations.

HorDatum denotes the second entry of the native horizon record HorRecord, carried unchanged into the first position of HorizonInfo. The archived horizon tuples write this entry as Ω<sub>H</sub>. The correspondence is by position and supplies no physical interpretation of the entry. We write

$$\begin{equation}
 \mathrm{HorRecord}=(K_H,\mathrm{HorDatum},C_H,W_H,R_{\mathrm{out}}),\qquad
 \mathrm{HorizonInfo}=(\mathrm{HorDatum},C_H,W_H,\mathrm{HorChir},K_H),\qquad
 S_{\mathrm{BH}}=k_B\log \mathrm{HorCount}.
\end{equation} \tag{2.157}$$

For the logarithm assume a positive finite count $\mathrm{HorCount}$ at each admitted datum. An integer count continuous in energy is locally constant, so differentiating its logarithm cannot give a nonzero continuous thermal slope. Denote the thermodynamic entropy by $S_{\mathrm{BH}}^{\mathrm{th}}$. To define a temperature, assume a differentiable interpolation of the entropy data at fixed angular momentum $J$, charge $Q$ and other independent controls, or a differentiable thermodynamic limit. Passing a derivative through a limit requires separate control, for example convergence at one energy and locally uniform convergence of the derivatives of differentiable approximants on the interval. Values of the counts alone supply neither the interpolation nor the slope. The required area relation with correction and the conditional temperature law are

$$\begin{equation}
 \log \mathrm{HorCount}=\frac{A_H}{4\ell_P^2}+\Delta_S,\qquad
 \frac1{T_H}=\left(\frac{\partial S_{\mathrm{BH}}^{\mathrm{th}}}{\partial E_H}\right)_{J,Q,\ldots}.
\end{equation} \tag{2.158}$$

In the historical bookkeeping convention (2.159), InfoStart records the information before emission. InfoLeft, InfoRadiated and InfoERCorr denote the residual, radiated and Einstein–Rosen correlation entries. The circled plus marks the proposed composition. It entails neither entropy additivity nor a Hilbert-space factorization.

$$\begin{equation}
 \mathrm{InfoStart}_{\mathrm{initial}}
 =\mathrm{InfoLeft}_{\mathrm{remaining}}\oplus\mathrm{InfoRadiated}_{\mathrm{radiated}}
                           \oplus\mathrm{InfoERCorr}_{\mathrm{ER\text{-}correlation}}.
\end{equation} \tag{2.159}$$

For a specified positive finite horizon count, (2.157) assigns the corresponding entropy. The thermal derivative in (2.158) requires the stated interpolation. The bookkeeping in (2.159) determines no count, evaporation dynamics, recovery curve or White-State coupling. The classical horizon and expanding examples retain their own hypotheses.

## 2.48 Further typed realizations and classical boundary conditions {#section-2-48}

### 2.49 Induced geometry, orientation and symmetry {#section-2-49}

For a smooth embedding $X:\Sigma\to M$, the intrinsic bilinear form is the pullback of the admitted bulk metric:

$$\begin{equation}
 \gamma=X^*g,\qquad
 \gamma_{ab}=g_{\mu\nu}(X)\,\partial_aX^\mu\partial_bX^\nu.
\end{equation} \tag{2.160}$$

Indeed $\gamma(v,w)=g(dX(v),dX(w))$ gives the component formula by the chain rule. Nondegeneracy of $g$ alone does not make every induced form nondegenerate: a null hypersurface is the relevant countercase. An intrinsic shell metric, when this embedding realization is supplied, is not the same operation as the native projection producing a bulk-readable metric perturbation.

In a positively oriented chart on an oriented $n$-manifold, the metric volume form is

$$\begin{equation}
 \mathrm{vol}_g=\sqrt{|\det g|}\,
                       dx^0\wedge\cdots\wedge dx^{n-1}.
\end{equation} \tag{2.161}$$

An orientation reversal changes the sign of this differential form, whereas the positive density $\sqrt{|\det g|}\,|d^nx|$ is orientation independent. This is a differential-geometric convention and does not equate the native chirality map with manifold orientation.

An axisymmetric realization has a rotational Killing generator $\varphi$:

$$\begin{equation}
 \mathcal L_\varphi g=0.
\end{equation} \tag{2.162}$$

The full symmetry reduction requires the corresponding orbit and regularity data. The historical homogeneous-isotropic specialization is

$$\begin{equation}
 ds^2=-dt^2+a(t)^2
       \left(\frac{dr^2}{1-kr^2}+r^2d\Omega_2^2\right).
\end{equation} \tag{2.163}$$

It is recorded here as a conventional metric family in $c=1$ units. Its nonflat background equations, particle and cosmological horizons, and cosmological parameter interpretation belong to the cosmology discussion. This routing is not a claim that a general native cosmology has already been derived; the flat off-shell and exponential fixtures in this chapter have the narrower proven scope stated with their inputs.



<!-- ATLAS-BEGIN AERA-V02-0034 -->
<figure class="atlas-figure" id="figure-2-27" data-atlas-id="AERA-V02-0034">
<img src="../assets/derived/1b28e03c3bd2febfc35a31cf7d610cb0fd7dc46376df6e77386d62f861e50d21.svg" style="width:100%" alt="The induced metric belongs to the embedded surface" />
<figcaption><strong>Figure 2.27. The induced metric belongs to the embedded surface.</strong> For the declared Euclidean paraboloid X(u,v)=(u,v,(u²+v²)/4), the two shown tangents give γ=$\begin{bmatrix}1+u^2/4 & uv/4 \\ uv/4 & 1+v^2/4\end{bmatrix}$. The induced area density is √(1+(u²+v²)/4); its rotational invariance is visible in the radial graph. The oriented area form changes sign under orientation reversal, while this positive density does not. This is an exact illustration of pullback and symmetry, not an identification of native chirality with manifold orientation. A nondegenerate bulk metric can induce a degenerate metric on a null hypersurface. The native map that produces a readable bulk perturbation has a different domain and role from this geometric restriction. The source Robertson-Walker family retains its separately declared cosmological assumptions. <span class="figure-conditions">Conditions: Euclidean three-dimensional bulk; smooth paraboloid; no native manifold assignment; For Lorentzian null embeddings, the induced form may be degenerate.</span> <span class="figure-status">Exact embedded-surface example.</span> <a class="figure-section" href="#section-2-49">§2.49</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0034 -->

### 2.50 A specified gauge-field example and a projector schema {#section-2-50}

For the conventional electromagnetic normalization in four dimensions, take a specified antisymmetric two-form $F$ and the action $S_F=-\tfrac14\int\sqrt{-g}\,F_{\alpha\beta}F^{\alpha\beta}\,d^4x$. Holding the covariant components of $F$ fixed in metric variation gives

$$\begin{equation}
 \delta(F_{\alpha\beta}F^{\alpha\beta})
       =2F_{\mu\alpha}F_\nu{}^\alpha\,\delta g^{\mu\nu},\qquad
 T^{(F)}_{\mu\nu}
       =F_{\mu\alpha}F_\nu{}^\alpha
           -\tfrac14g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}.
\end{equation} \tag{2.164}$$

The determinant variation supplies the second term, and the two inverse metrics in $F^2$ supply the factor two in the first variation. The trace vanishes in four dimensions. In an orthonormal Lorentzian frame this normalization has $T_{00}=(|\mathbf E|^2+|\mathbf B|^2)/2$. Changing the electromagnetic normalization changes the common prefactor. This example is not substituted for the native chromatic action or its corrected stress tensor. The historical generic phase and chromatic templates are interpreted through the actual current sector action and its stated interaction qualification, not adopted as alternate current equations.

For a specified linear endomorphism $P_{\mathrm{ten}}$ of a declared tensor space, a projected sector can be defined by

$$\begin{equation}
 T^{\mathrm{proj}}=P_{\mathrm{ten}}[T],\qquad
 P_{\mathrm{ten}}^2=P_{\mathrm{ten}}.
\end{equation} \tag{2.165}$$

Idempotence makes the output lie in the image and makes a second projection leave it unchanged. It does not specify the image, kernel or covariance of a native projector. Nor does it imply conservation of the projected tensor: derivatives of a position-dependent projector contribute to its divergence. Thus this schema neither replaces the full sector source nor supplies a missing native projection rule.



<!-- ATLAS-BEGIN AERA-V02-0035 -->
<figure class="atlas-figure" id="figure-2-28" data-atlas-id="AERA-V02-0035">
<img src="../assets/derived/8bfd3a7a6acbfcf98d3da835c5eb1fcb0d51003daa8a561709d808a1708d9617.svg" style="width:100%" alt="An electromagnetic tensor has a specified action" />
<figcaption><strong>Figure 2.28. An electromagnetic tensor has a specified action.</strong> The conventional electromagnetic action -F²/4 in an orthonormal Lorentzian frame gives ρ=(E²+B²)/2. The displayed E=(1,0,0) and B=(0,0.7,0) give ρ=0.745 and flux E cross B=(0,0,0.7); the associated four-dimensional Hilbert tensor is traceless. This normalization and tensor do not transfer to the chromatic field by analogy. The right panel is an explicit vector analogue of the projector qualification: for n=(cos(x/2),sin(x/2)), P=n n<sup>T</sup> satisfies P²=P, but applying it to the constant divergence-free v=(1,0) gives divergence=−(sin x)/2. Thus idempotence alone is insufficient for conservation of a position-dependent projected field. A native tensor projector still requires its own domain, image, kernel, covariance and derivative conditions. <span class="figure-conditions">Conditions: E(1,0,0), B(0,0.7,0), standard -F²/4 normalization; arbitrary illustration units; Projector counterexample is a two-dimensional vector analogue, not an asserted native projector.</span> <span class="figure-status">Calculated conventional electromagnetic and projector examples.</span> <a class="figure-section" href="#section-2-50">§2.50</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0035 -->

### 2.51 Perturbative interaction and equilibrium laws {#section-2-51}

Let $\bar g$ be stationary for the specified classical gravitational action $S_g$ under the admitted boundary conditions. Its formal expansion then reads

$$\begin{equation}
 g=\bar g+\kappa_{\mathrm{exp}}h,\qquad
 S_g[\bar g+\kappa_{\mathrm{exp}}h]-S_g[\bar g]
   =\sum_{n\geq2}\kappa_{\mathrm{exp}}^{n-2}S_g^{(n)}[h].
\end{equation} \tag{2.166}$$

Here an overall $\kappa_{\mathrm{exp}}^{-2}$ action normalization has been absorbed as in the source convention; $S_g^{(n)}$ denotes the corresponding Taylor coefficient. On a sourced background, stationarity of the full action permits a nonzero first variation of $S_g$ canceled by the source variation. Terms of degree greater than two organize classical self-interaction. This formal expansion does not assert convergence, an ultraviolet completion, a native normalization of $\kappa_{\mathrm{exp}}$, or a derivation of a quantum interaction from a dependency edge. The quantum and effective-field-theory qualifications are carried into the quantum-gravity treatment.

For a connected equilibrium Killing horizon satisfying the relevant stationarity and energy hypotheses, the conventional zeroth law is

$$\begin{equation}
 \kappa_H^{\mathrm{geom}}=\mathrm{constant\ on\ the\ horizon}.
\end{equation} \tag{2.167}$$

Within the explicitly displayed Kerr family the formula already depends only on the fixed parameters and $r_\pm$, so constancy is immediate for that family. This check is not a proof of the general zeroth-law theorem under weakened matter assumptions. Under the global causal and null-convergence assumptions needed by the classical event-horizon area theorem,

$$\begin{equation}
 \frac{dA_H}{d\lambda}\geq0.
\end{equation} \tag{2.168}$$

The area-variation equation above converts a nonnegative allowed generator expansion into this inequality. The separate argument ruling out negative expansion uses the focusing and global horizon hypotheses; it cannot be replaced by a pointwise field equation alone. Quantum evaporation and a microscopic native horizon trajectory are outside this classical conclusion.

## 2.52 Quantitative admissibility and response domains {#section-2-52}

The preceding metric and response calculations use hypotheses that can be tested in a specified realization. The following proofs make those hypotheses explicit. They do not manufacture a native configuration space, select its physical background, or identify a graph observation with the full Time Shell. The metric is a smooth nondegenerate Lorentzian field on the admitted region, and the finite graph has the previously specified positive conductances.

### 2.53 A controlled neighborhood of a Lorentzian metric {#section-2-53}

Choose a coordinate chart and an auxiliary positive Euclidean norm for matrix estimates. This norm is only a control device; it is not the spacetime metric. At each point let $\bar g$ be a real symmetric invertible matrix, let $h=h^{\mathsf T}$, and set $A=\bar g^{-1}h$. Suppose, on the region being controlled,

$$\begin{equation}
 \|A\|\leq r<1.
\end{equation} \tag{2.169}$$

For every $0\leq t\leq1$, $I+tA$ is invertible by the norm-convergent Neumann series. Since $g_t=\bar g+th=\bar g(I+tA)$, the whole interpolation is nonsingular. The eigenvalues of the real symmetric matrix $g_t$ depend continuously on $t$ and cannot cross zero. Its numbers of positive and negative eigenvalues therefore remain those of $\bar g$. This proves signature preservation, not merely nondegeneracy at the final endpoint.

The inverse and its linear remainder satisfy

$$\begin{align}
 g^{-1}&=(I+A)^{-1}\bar g^{-1}
       =\bar g^{-1}-\bar g^{-1}h\bar g^{-1}
                         +A^2(I+A)^{-1}\bar g^{-1},\\
 \|g^{-1}-\bar g^{-1}+\bar g^{-1}h\bar g^{-1}\|
       &\leq\frac{r^2}{1-r}\,\|\bar g^{-1}\|,
 \qquad \|g^{-1}\|\leq\frac{\|\bar g^{-1}\|}{1-r}.
\end{align} \tag{2.170}$$

The exact identity $(I+A)^{-1}=I-A+A^2(I+A)^{-1}$ follows on multiplying by $I+A$; submultiplicativity gives both bounds. Pointwise smallness of coordinate components without such control does not provide a uniform bound over a region. On a compact subregion smooth data and a uniform margin suffice for this particular estimate. It is a sufficient condition, not a necessary criterion for all admissible Lorentzian metrics.

Along a nonsingular path, Jacobi's determinant identity gives

$$\begin{equation}
 \frac{d}{dt}\sqrt{|\det g_t|}
 =\frac12\sqrt{|\det g_t|}\,
                     \operatorname{tr}(g_t^{-1}\dot g_t).
\end{equation} \tag{2.171}$$

Indeed $d\det g_t/dt=(\det g_t)\operatorname{tr}(g_t^{-1}\dot g_t)$; the determinant has constant nonzero sign on this path, so differentiating its absolute square root gives the displayed result. This supplies the local volume variation used by the action, without treating signature as a decorative label.



<!-- ATLAS-BEGIN AERA-V02-0037 -->
<figure class="atlas-figure" id="figure-2-29" data-atlas-id="AERA-V02-0037">
<img src="../assets/derived/193dc522cc0bc2bc6c290ec0dea72d5a0ad2804a1c95cdd18a22b6a77af73f00.svg" style="width:100%" alt="Left, g(t) = ḡ + tH has one negative and three positive eigenvalues along 0 ≤ t ≤ 1. The smallest absolute eigenvalue among 200 samples is 0.598025. Right, the solid inverse remainder and dashed Neumann bound nearly coincide on logarithmic axes. The remainder is below the bound at all 180 scales s between 0.005 and 0.99. In the spectral norm, r = ‖ḡ⁻¹ H‖ ≈ 0.466205 and rₛ = s r. The bound is rₛ² ‖ḡ⁻¹‖/(1 − rₛ)." />
<figcaption><strong>Figure 2.29. A uniform perturbation bound protects the signature.</strong> Inputs and calculations appear in the Figure Companion, entry 2.29. Figure 2.29 uses a different symmetric matrix H from Figure 2.16. Its first diagonal entry is 0.30 and its spectral norm is approximately 0.466205. With background ḡ = diag(−1,1,1,1) and path g(t) = ḡ + tH, the unscaled norm is r = ‖ḡ⁻¹ H‖ = ‖H‖ &lt; 1. Thus I + t ḡ⁻¹ H is nonsingular throughout 0 ≤ t ≤ 1. The left plot retains one negative and three positive eigenvalues. At perturbation scale s on the right, the scaled norm is r<sub>s</sub> = s r. The inverse remainder has norm at most r<sub>s</sub>² ‖ḡ⁻¹‖/(1 − r<sub>s</sub>) for 0 ≤ r<sub>s</sub> &lt; 1. This is a sufficient controlled-neighborhood condition, not a necessary test for every Lorentzian metric. A spatially varying realization must retain a uniform norm margin and its stated regularity on the whole region; small-looking coordinate components alone are not a proof. <span class="figure-conditions">Conditions: Explicit symmetric H and η in source; Euclidean spectral norm; one constant matrix per parameter; Sufficient bound only; no selected physical background or universal native admissibility claim.</span> <span class="figure-status">Calculated matrix admissibility example.</span> <a class="figure-section" href="#section-2-53">§2.53</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0037 -->

### 2.54 A genuine second-order remainder and a quotient output {#section-2-54}

The source tangent notation requires its actual differentiability hypotheses. In a Banach chart let $F$ be twice continuously differentiable on the segment $x+tv$, $0\leq t\leq1$, with $\|D^2F\|\leq M_F$ there. Integrate the fundamental theorem of calculus twice to obtain

$$\begin{equation}
 \begin{aligned}
 F(x+v)-F(x)-DF_x[v]
   &=\int_0^1(1-t)D^2F_{x+tv}[v,v]\,dt,\\
 \|F(x+v)-F(x)-DF_x[v]\|&\leq\tfrac12M_F\|v\|^2.
 \end{aligned}
\end{equation} \tag{2.172}$$

For $v=\varepsilon\delta C$ this proves the stated $O(\varepsilon^2)$ bound. With only Fréchet differentiability the justified remainder is $o(\|v\|)$, as already distinguished in the validation criteria.

The historical continuity contract proposed an output in gauge classes. Let $X$ be an actually specified admissible native domain with an equivalence relation $\sim_X$, and let $Y$ be a specified symmetric-tensor domain with the chosen gauge relation $\sim_Y$. A given map $p:X\to Y$ determines

$$\begin{equation}
 \bar p:X/{\sim_X}\longrightarrow Y/{\sim_Y},\qquad
 \bar p([x])=[p(x)]
 \quad\Longleftrightarrow\quad
 x\sim_Xx'\ \Longrightarrow\ p(x)\sim_Yp(x').
\end{equation} \tag{2.173}$$

For sufficiency, representatives of the same input class have the same output class by the right-hand implication. For necessity, evaluate the purported class map on two representatives of that class. These two steps prove the criterion. They do not prove the implication for an unspecified native map. The construction $g=\bar g+h$ further retains its background and gauge conventions. Changing the perturbation representative at a fixed background is a linearized statement; it is not automatically a finite exact isometry of every metric formed by adding the representative. The current exact represented translation and restricted image inverses remain the stronger results on their own admitted domains.

### 2.55 Why the finite-graph Dirichlet inverse exists {#section-2-55}

Retain the finite symmetric nonnegative adjacency $W$, $\mathrm{GraphSpeed}>0$, and the shell/interior partition used in Section 2.2. Here $\mathsf D_W=\mathrm{GraphDyn}=\mathrm{GraphSpeed}^2\mathrm{ERLap}$, and $\mathsf D_{ss},\mathsf D_{si},\mathsf D_{is},\mathsf D_{ii}$ denote its shell and interior blocks. Write $\mathsf G_\Sigma(z)=\mathrm{SurfaceGreen}_\Sigma(z)$ where (2.11) is defined and $\mathsf M_{\mathrm{eff}}=\mathrm{SurfMassMat}_{\mathrm{eff}}$ as in (2.12). For an interior vector $b$, extend it by zero on the shell, writing $\tilde b$. Then

$$\begin{equation}
 b^{\mathsf T}\mathsf D_{ii}b
 =\mathrm{GraphSpeed}^2\sum_{u<v}W_{uv}(\tilde b_u-\tilde b_v)^2.
\end{equation} \tag{2.174}$$

It is nonnegative. It is zero exactly when $\tilde b$ is constant along every positive-weight edge. If every interior connected component has a positive-weight path to the shell, that constant must equal its shell value zero. Hence only $b=0$ has zero quadratic form, proving $\mathsf D_{ii}>0$. Conversely, an interior component disconnected from the shell supports a nonzero constant vector with zero form. Thus the stated connectivity condition is also necessary for positive definiteness in this finite graph model. Zero-weight entries are not connecting edges, and self-weights do not alter the Laplacian form.

For a fixed shell vector $s$, complete the square in the full form:

$$\begin{equation}
 \begin{aligned}
 \begin{pmatrix}s\\b\end{pmatrix}^{\mathsf T}\mathsf D_W
               \begin{pmatrix}s\\b\end{pmatrix}
 ={}&s^{\mathsf T}(\mathsf D_{ss}
       -\mathsf D_{si}\mathsf D_{ii}^{-1}\mathsf D_{is})s\\
 &+(b+\mathsf D_{ii}^{-1}\mathsf D_{is}s)^{\mathsf T}
    \mathsf D_{ii}(b+\mathsf D_{ii}^{-1}\mathsf D_{is}s).
 \end{aligned}
\end{equation} \tag{2.175}$$

The minimum is attained uniquely at $b=-\mathsf D_{ii}^{-1}\mathsf D_{is}s$. Positivity of the full graph Laplacian therefore makes its static Schur complement positive semidefinite. It need not be positive definite: the full constant mode induces a constant shell zero mode. Consequently one cannot write a static shell Green inverse without removing that mode by an explicitly chosen constraint, boundary condition or spectral prescription. The earlier $\mathsf G_\Sigma(z)$ was correctly restricted to the values where its inverse exists.

For $|z|<a_{\min}=\lambda_{\min}(\mathsf D_{ii})$, the interior inverse series is controlled by $|z|/a_{\min}<1$. Its tail after the first two terms is

$$\begin{equation}
 (\mathsf D_{ii}-zI)^{-1}-\mathsf D_{ii}^{-1}
                  -z\mathsf D_{ii}^{-2}
 =z^2\mathsf D_{ii}^{-3}(I-z\mathsf D_{ii}^{-1})^{-1}.
\end{equation} \tag{2.176}$$

This proves the previously stated second-order Schur-response error bound. The effective inertia is strictly positive because

$$\begin{equation}
 s^{\mathsf T}\mathsf M_{\mathrm{eff}}s
   =\|s\|^2+\|\mathsf D_{ii}^{-1}\mathsf D_{is}s\|^2>0
                      \quad(s\ne0).
\end{equation} \tag{2.177}$$

Neither conclusion supplies a uniform estimate when the interior gap tends to zero. These are consequences of the fixed finite graph and its retained partition, not a proof that every native Time-Shell realization is a graph Dirichlet boundary problem.

For a connected graph and nonempty shell, let $\mathbf 1_s$ restrict the full constant vector $\mathbf 1$ to that shell. For each fixed symmetric nonnegative reweighting preserving connectivity, (2.4) makes the kernel of $\mathsf D_W$ precisely the constant line. Its orthogonal projector is $\mathbf 1\mathbf 1^{\mathsf T}/(\mathbf 1^{\mathsf T}\mathbf 1)$. In the spectral resolution of $(\mathsf D_W-zI)^{-1}$ it occurs with coefficient $-1/z$, while the other terms remain bounded near zero. The shell block in (2.11) therefore gives $\lim_{z\to0} z\mathsf G_\Sigma(z)=-\mathbf 1_s\mathbf 1_s^{\mathsf T}/(\mathbf 1^{\mathsf T}\mathbf 1)$. This residue is unchanged at fixed vertex set and shell. It annihilates a zero-sum limiting shell drive. The physical selection must still retain the mode. The result concerns a graph spectral parameter and supplies no scattering pole.



<!-- ATLAS-BEGIN AERA-V02-0039 -->
<figure class="atlas-figure" id="figure-2-30" data-atlas-id="AERA-V02-0039">
<img src="../assets/derived/de62f765a0c25405571599325c3614d0fa0526464857488d853fd927688ad2e2.svg" style="width:100%" alt="Unit graph speed and nine unit edges. Shell nodes 0 and 4 couple to interior nodes 1, 2, 3 and 5. The four interior eigenvalues are positive. The static shell Schur operator retains one zero mode." />
<figcaption><strong>Figure 2.30. Connection to the shell removes interior zero modes.</strong> A declared six-node graph with unit weights and shell nodes 0 and 4 has interior nodes 1, 2, 3, 5. Each interior component connects to the shell, making the Dirichlet block strictly positive. The displayed eigenvalues compare this interior block with its static shell Schur complement. The latter is positive semidefinite and retains the shell constant zero mode; a static shell inverse therefore needs a declared zero-mode removal or spectral prescription. Completing the square gives the unique interior minimizer $b=-D_{ii}^{-1}D_{is}\,s$. The source inverse-series estimate requires |z| below the interior minimum eigenvalue and loses uniform control when that gap closes. This graph is a numerical illustration of the stated finite theorem, not an assertion that every native Time Shell is such a boundary partition. <span class="figure-conditions">Conditions: Six nodes; edges enumerated in source; unit symmetric weights; c<sub>A</sub> = 1; shell {0,4}; No physical units or native Time-Shell geometry inferred.</span> <span class="figure-status">Calculated finite graph example.</span> <a class="figure-section" href="#section-2-55">§2.55</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0039 -->

### 2.56 The matter-action reason for on-shell conservation {#section-2-56}

The Bianchi argument assumes a field equation. There is also an independent matter-action argument under the source's diffeomorphism-invariance hypothesis. Let $S_m[g,\psi]$ be a differentiable, diffeomorphism-invariant matter action with its actual fields and a symmetric Hilbert tensor. On a solution of all its matter Euler--Lagrange equations, use an arbitrary smooth compactly supported vector field $\xi$. The induced variations are $\delta_\xi g_{\mu\nu}=2\nabla_{(\mu}\xi_{\nu)}$ and $\delta_\xi\psi=\mathcal L_\xi\psi$ in the appropriate field bundles. The on-shell matter variation vanishes and invariance therefore gives

$$\begin{equation}
 \begin{aligned}
 0=\delta_\xi S_m
   &=\frac12\int\sqrt{-g}\,T^{\mu\nu}\delta_\xi g_{\mu\nu}\,d^4x\\
   &=\int\sqrt{-g}\,T^{\mu\nu}\nabla_\mu\xi_\nu\,d^4x\\
   &=-\int\sqrt{-g}\,(\nabla_\mu T^{\mu\nu})\xi_\nu\,d^4x.
 \end{aligned}
\end{equation} \tag{2.178}$$

Symmetry combines the two metric terms; compact support removes the boundary integral. Since every such $\xi$ is allowed, the distributional fundamental lemma gives $\nabla_\mu T^{\mu\nu}=0$, classically wherever the stated regularity holds. This proof does not require defining matter stress from the Einstein residual. Conversely, off-shell matter terms cannot simply be erased. For interacting sectors only the complete action's on-shell identity applies without additional qualifications; the split-sector divergences are the exchange currents already retained in Equation (2.133). Boundary charges, anomalies in a quantum prescription and nondynamical background structures require their corresponding terms rather than this unmodified compact-support argument.



<!-- ATLAS-BEGIN AERA-V02-0040 -->
<figure class="atlas-figure" id="figure-2-31" data-atlas-id="AERA-V02-0040">
<img src="../assets/derived/0a99d6a0e2c85b0521d723e5d3a9ea1483d748bd8e84f041b26372a09a14d5a6.svg" style="width:100%" alt="Blue and teal sector energies and the purple interaction term sum to the dashed total of two throughout the exchange." />
<figcaption><strong>Figure 2.31. A complete action conserves the total source.</strong> Diffeomorphism invariance of the complete differentiable matter action, all matter equations, a symmetric Hilbert tensor, and compact support yield the displayed integration-by-parts identity and on-shell total covariant conservation. Off shell the scalar sector retains its Euler-Lagrange residual times field gradient. The last line in the diagram returns to the complete on-shell split, where the exchange currents sum to zero. The left balance fixture uses $E_A=1+0.3\sin t$, $E_B=0.8-0.18\sin t$ and $E_{\mathrm{int}}=0.2-0.12\sin t$, whose sum is 2 although no individual term is constant. These illustrative functions expose exchange bookkeeping and are not solutions of a specified native action. In the actual phase-chromatic source, $T^\tau+T^\chi+T^{\mathrm{mix}}$ is the definite supplied split, and interaction stress must be counted exactly once. Boundary charges, quantum anomalies or fixed background structures require their own terms. <span class="figure-conditions">Conditions: Full diffeomorphism-invariant matter action on shell; compact support or matched boundary treatment; Three illustrative energy functions only; not native phase/chromatic dynamics.</span> <span class="figure-status">Exact action identity with declared exchange illustration.</span> <a class="figure-section" href="#section-2-56">§2.56</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0040 -->

### 2.57 Connection conventions and constraint closure {#section-2-57}

The readable geometry fixes a manifold, dimension, signature, coordinates, metric, connection, curvature convention and orientation. In a coordinate chart the selected vector connection acts by

$$\begin{equation}
 (\nabla_\mu V)^\nu=\partial_\mu V^\nu+\Gamma^\nu{}_{\mu\rho}V^\rho,
 \qquad
 [\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma.
\end{equation} \tag{2.179}$$

Differentiating the pairing of a covector with a vector fixes the covector signs; tensor products use the Leibniz rule. These formulas apply to the admitted smooth branch. A torsionful or nonmetric connection requires its own coefficients and curvature convention.

A map from admissible ER configurations to readable locality must state which structures it preserves. The finite-graph response and metric decoders provide particular realizations, not a universal locality theorem. Likewise, specifying a product of sector carriers does not choose an interaction action or its exchange currents.

For constraints on a declared phase space, first-class closure takes the form

$$\begin{equation}
 \{\mathcal C_A,\mathcal C_B\}=f_{AB}{}^C\mathcal C_C
\end{equation} \tag{2.180}$$

The Poisson bracket, index convention and structure functions belong to that claim. The ADM brackets give the explicit conventional realization above; they do not calculate every proposed native constraint algebra.

### 2.58 Horizon geometry and microscopic interpretation {#section-2-58}

A black-hole geometry requires its spacetime and metric, black-hole region, horizons, boundary conditions and admitted parameters. A local horizon calculation also specifies a compact surface, its induced metric, normalized null normals, the two null expansions and the causal character of its foliation tube. These data have different roles: a boundary is not necessarily a black-hole region, and a local trapping condition is not the global definition of an event horizon.

The metric-family and observer calculations above evaluate those quantities in specified instances. Their existence proves neither uniqueness of an arbitrary native realization nor an inner-horizon stability theorem, quantum factorization or evaporation transition. Those are separate dynamical questions.

## 2.59 Explicit validation criteria and their limits {#section-2-59}

The following consistency conditions apply to a proposed realization on its stated domain. For a differentiable curve in a specified configuration manifold $\mathcal C$,

$$\begin{equation}
 \delta C=\left.\frac{dC(\varepsilon)}{d\varepsilon}\right|_0
       \in T_{C_0}\mathcal C,\qquad
 F(C_0+\varepsilon\delta C)
       =F(C_0)+\varepsilon DF_{C_0}[\delta C]+O(\varepsilon^2).
\end{equation} \tag{2.181}$$

The displayed addition is a local-chart or vector-space expression. An actual remainder bound needs the corresponding differentiability and norm hypotheses; first differentiability alone yields an $o(\varepsilon)$ remainder. This schema does not identify the abstract $\mathcal C$ with an unspecified native state space. In particular, it adds no alternate definition to the supplied continuity-to-Time-Shell map.

With length-valued coordinates and a dimensionless metric, the geometric components have the compatible dimensions

$$\begin{equation}
 [R_{\mu\nu}]=[G_{\mu\nu}]=L^{-2},\qquad
 \left[\frac{8\pi G_N}{c^4}T_{\mu\nu}\right]=L^{-2}.
\end{equation} \tag{2.182}$$

Other coordinate conventions require the corresponding component conversion. An additional source term must match both tensor type and dimensions; this test does not establish an absent absolute native energy calibration.

A natural covariant field operator must satisfy, for admitted diffeomorphisms,

$$\begin{equation}
 \mathcal E[\varphi^*g,\varphi^*\psi]
       =\varphi^*\mathcal E[g,\psi].
\end{equation} \tag{2.183}$$

The Einstein operator has this property because Levi-Civita connection, curvature and tensor contraction commute with pullback in their natural bundles. Matter and native added terms require their own declared covariant construction. The earlier linearized gauge identity uses the complete on-shell residual when matter or a cosmological term is present.

For a specified nonlinear residual, the analogous joint expansion is

$$\begin{equation}
 \begin{aligned}
 \mathcal F[\bar g+\varepsilon h,\bar\Psi+\varepsilon\delta\Psi]
  ={}&\mathcal F[\bar g,\bar\Psi]
       +\varepsilon D\mathcal F_{(\bar g,\bar\Psi)}[h,\delta\Psi]\\
     &+O(\varepsilon^2).
 \end{aligned}
\end{equation} \tag{2.184}$$

RecovParam is the parameter varied in the proposed test of whether the field equation approaches its general relativity form.

The background solves the zeroth-order equation before the homogeneous linearized problem is interpreted. A separately claimed parameter recovery has to specify a domain and convergence topology for

$$\begin{equation}
 \lim_{\mathrm{RecovParam}\to\mathrm{RecovParam}_{\mathrm{GR}}}
      \mathcal F_{\mu\nu}[g,\Psi;\mathrm{RecovParam}]
    =G_{\mu\nu}+\Lambda g_{\mu\nu}
                         -\frac{8\pi G_N}{c^4}T_{\mu\nu}.
\end{equation} \tag{2.185}$$

This is a criterion for any additional family proposing such a limit. It does not invent a new $\mathrm{RecovParam}$ for the exact conditional GR correspondence already established in this chapter.

After a declared gauge reduction, a square principal symbol $P_{\mathrm{pr}}(k)$ has characteristic covectors among nonzero covectors precisely where

$$\begin{equation}
 \det P_{\mathrm{pr}}(k)=0.
\end{equation} \tag{2.186}$$

For an overdetermined or constrained formulation one instead needs the appropriate symbol-rank/constraint analysis; the bare determinant cannot be used before specifying the reduced system. Characteristic loci alone do not prove strong hyperbolicity or a well-posed initial-value problem. For a chosen evolution and positive energy on a declared function space, an estimate of the form

$$\begin{equation}
 E[u](t)\leq C_{\mathrm{est}}e^{\alpha_{\mathrm{est}}t}E[u](0)
\end{equation} \tag{2.187}$$

has constants uniform on the claimed class and interval. A positive growth exponent permits growth; it is not a decay theorem. Neither the exact finite mode invariant nor a spectral calculation alone proves this nonlinear evolution estimate. The chapter's proven finite-mode and matched-geometry results retain their stated hypotheses while this broader PDE question remains conditional. (The notation $P_{\mathrm{pr}},C_{\mathrm{est}},\alpha_{\mathrm{est}}$ is local to these criteria and is not a new projection or continuation object. )

## 2.60 The native mote operators and the corrected local composition {#section-2-60}

The Genesis source distinguishes a two-dimensional mote realization from the vacuum line. This local distinction must survive the reconstruction: correcting a composition identity does not reduce the mote to one state, supply a many-mote algebra, or construct a gravitational geometry. The current definitions and the accepted local correction are the authority for this section.

Let the two chirality vectors be an orthonormal basis of $\mathcal H_{\mathrm{mote}}$, and use the normalized vacuum vector on $\mathcal H_{\mathrm{vac}}=\operatorname{span}\{\lvert\mathrm{VacState}\rangle\}$. The native maps have the distinct domains

$$\begin{equation}
 \hat {\mathrm{MoteAnnih}}^\dagger:\mathcal H_{\mathrm{vac}}\longrightarrow\mathcal H_{\mathrm{mote}},
 \qquad
 \hat {\mathrm{MoteAnnih}}:\mathcal H_{\mathrm{mote}}\longrightarrow\mathcal H_{\mathrm{vac}}.
\end{equation} \tag{2.188}$$

Their defining actions remain

$$\begin{align}
 \hat {\mathrm{MoteAnnih}}^\dagger\lvert\mathrm{VacState}\rangle
 &=\frac{\lvert+\rangle+\lvert-\rangle}{\sqrt2},
 &\hat {\mathrm{MoteAnnih}}\lvert+\rangle=\hat {\mathrm{MoteAnnih}}\lvert-\rangle
 &=\frac{\lvert\mathrm{VacState}\rangle}{\sqrt2}.
\end{align} \tag{2.189}$$

Define the orthonormal symmetric and antisymmetric vectors

$$\begin{equation}
 \lvert s\rangle=\frac{\lvert+\rangle+\lvert-\rangle}{\sqrt2},
 \qquad
 \lvert a\rangle=\frac{\lvert+\rangle-\lvert-\rangle}{\sqrt2},
 \qquad P_s=\lvert s\rangle\langle s\rvert.
\end{equation} \tag{2.190}$$

These are the already accepted local correction symbols, not new persistent QMO objects.

**Proposition --- The native mote composition and its kernel.**

For the unchanged maps Equation (2.189),

$$\begin{equation}
 \hat {\mathrm{MoteAnnih}}^\dagger\hat {\mathrm{MoteAnnih}}=P_s,
 \qquad \hat {\mathrm{MoteAnnih}}\hat {\mathrm{MoteAnnih}}^\dagger=I_{\mathrm{vac}},
 \qquad \ker\hat {\mathrm{MoteAnnih}}=\operatorname{span}\{\lvert a\rangle\}.
\end{equation} \tag{2.191}$$

In particular the first composition is not the identity on the full mote space.

**Proof.**

In the displayed chirality and vacuum bases the matrices are

$$\begin{equation}
 \hat {\mathrm{MoteAnnih}}=\frac1{\sqrt2}\begin{pmatrix}1&1\end{pmatrix},
 \qquad
 \hat {\mathrm{MoteAnnih}}^\dagger=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}.
\end{equation} \tag{2.192}$$

Their two products are respectively

$$\begin{equation}
 \hat {\mathrm{MoteAnnih}}^\dagger\hat {\mathrm{MoteAnnih}}=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}
 =\lvert s\rangle\langle s\rvert,
 \qquad \hat {\mathrm{MoteAnnih}}\hat {\mathrm{MoteAnnih}}^\dagger=(1).
\end{equation} \tag{2.193}$$

The first matrix equals its adjoint, its square equals itself, and its range is the line spanned by $\lvert s\rangle$. Its action on $\lvert a\rangle$ vanishes. More explicitly,

$$\begin{equation}
 \hat {\mathrm{MoteAnnih}}(x\lvert+\rangle+y\lvert-\rangle)
 =\frac{x+y}{\sqrt2}\lvert\mathrm{VacState}\rangle,
\end{equation} \tag{2.194}$$

whose kernel is exactly the antisymmetric line. Thus the initial isometric space of $\hat {\mathrm{MoteAnnih}}$ is the symmetric line and its final space is the vacuum line. The adjoint reverses those two spaces, rather than supplying an inverse on the orthogonal mote direction. ◻

The historical identity on each chirality basis vector is replaced by the explicit, source-preserving result

$$\begin{equation}
 P_s\lvert s\rangle=\lvert s\rangle,\qquad
 P_s\lvert a\rangle=0,\qquad
 P_s\lvert\pm\rangle=\frac{\lvert+\rangle+\lvert-\rangle}{2}.
\end{equation} \tag{2.195}$$

Only the composition claim is corrected. In particular, an argument requiring $\hat {\mathrm{MoteAnnih}}^\dagger\hat {\mathrm{MoteAnnih}}=I_{\mathrm{mote}}$ must exhibit an additional restriction to the symmetric line; it cannot use that identity on an arbitrary mote state.

### 2.61 Normalized collapse profiles retain both chirality directions {#section-2-61}

The supplied collapse output is

$$\begin{equation}
 \lvert \mathrm{MoteOut}_k\rangle=\mathrm{MoteFold}_k(\mathfrak I_k)
 =\alpha_k\lvert+\rangle+\beta_k\lvert-\rangle,
 \qquad |\alpha_k|^2+|\beta_k|^2=1.
\end{equation} \tag{2.196}$$

The formal infinity-class input retains its native source meaning; this equation does not add a set-theoretic realization of that class. Changing to the symmetric basis gives the complete decomposition

$$\begin{equation}
 \lvert \mathrm{MoteOut}_k\rangle
 =\frac{\alpha_k+\beta_k}{\sqrt2}\lvert s\rangle
  +\frac{\alpha_k-\beta_k}{\sqrt2}\lvert a\rangle.
\end{equation} \tag{2.197}$$

Consequently,

$$\begin{align}
 \hat {\mathrm{MoteAnnih}}\lvert \mathrm{MoteOut}_k\rangle
 &=\frac{\alpha_k+\beta_k}{\sqrt2}\lvert\mathrm{VacState}\rangle,
 &P_s\lvert \mathrm{MoteOut}_k\rangle
 &=\frac{\alpha_k+\beta_k}{\sqrt2}\lvert s\rangle,
 \\
 \|\hat {\mathrm{MoteAnnih}}\lvert \mathrm{MoteOut}_k\rangle\|^2
 &=\frac{|\alpha_k+\beta_k|^2}{2},
 &\|(I-P_s)\lvert \mathrm{MoteOut}_k\rangle\|^2
 &=\frac{|\alpha_k-\beta_k|^2}{2}.
\end{align} \tag{2.198}$$

The two squared norms sum to one by the parallelogram identity. The second need not vanish. Thus the creation image is a distinguished normalized state while the collapse interface still admits every supplied normalized profile. The correction neither forces $\alpha_k=\beta_k$ nor erases chirality bias.



<!-- ATLAS-BEGIN AERA-V02-0043 -->
<figure class="atlas-figure" id="figure-2-32" data-atlas-id="AERA-V02-0043">
<img src="../assets/derived/b786748d31f1caf8150c86dec6beccf9c7e6cd56a10095a18284f952ea54d00f.svg" style="width:100%" alt="Local creation preserves one mote direction" />
<figcaption><strong>Figure 2.32. Local creation preserves one mote direction.</strong> The native maps act between the two-dimensional complex mote space and a separate vacuum line. The drawn plane is a real slice for displaying the symmetric image and antisymmetric kernel; it does not assign physical positions. The full normalized family α=cos(θ/2), β=exp(i φ)sin(θ/2) yields the surviving squared norm at right. The two collapse components sum to unit norm and neither chirality is erased. Generic configuration and constraint spaces do not replace this local definition. No many-mote algebra, core Hamiltonian, or transition dynamics follows from the projector alone. <span class="figure-conditions">Conditions: Native two-state orthonormal chirality basis; normalized pure-state family; no spatial shape or many-mote extension.</span> <span class="figure-status">Exact native local algebra.</span> <a class="figure-section" href="#section-2-61">§2.61</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0043 -->

### 2.62 The White-State Core boundary is not filled by the projector {#section-2-62}

The historical Core Hamiltonian (Model 17.1), discussed in §§1.6 and 2.149, contains $\hat {\mathrm{MoteAnnih}}^\dagger \mathrm{MoteFold}_k(\mathfrak I_k)$. Its right operand is a mote ket, but the domain of $\hat {\mathrm{MoteAnnih}}^\dagger$ in Equation (2.188) is the vacuum line. The local projector computation does not define that composition. The conjugate-looking second term does not cure the absent operator typing.

This boundary is consequential but localized. It applies to a dynamical claim that specifically requires this core Hamiltonian, such as a claimed derivation of a particular nucleation process or ER assembly. The mote definition, normalized collapse profiles, adopted native tensor sector (§1.42) and sector-based metric stress remain within their stated domains. The manuscript therefore carries the corrected local algebra as a proved finite-dimensional result while leaving the missing core dynamics, many-mote extension and realization data explicitly qualified.

## 2.63 Information geometry and its gravitational interpretation boundary {#section-2-63}

The current information-geometry construction retains three different tensors. Only its real symmetric component is the quantum Fisher metric. The ordered operator tensor and its antisymmetric component carry distinct information and are not discarded or renamed as the metric.

Let $\rho(\theta)$ be a differentiable normalized positive density operator on a finite-dimensional Hilbert space, with real parameters $\theta^i$. Hermitian symmetric logarithmic derivatives $L_i$, where they exist, satisfy

$$\begin{equation}
 \partial_i\rho=\frac12(L_i\rho+\rho L_i).
\end{equation} \tag{2.199}$$

The canonical parameter-space tensors are

$$\begin{align}
 g^{\mathrm{SLD}}_{ij}
 &=\frac12\operatorname{Tr}\bigl(\rho\{L_i,L_j\}\bigr),
 \\
 \mathsf Q^{\mathrm{SLD}}_{ij}
 &=\operatorname{Tr}(\rho L_iL_j),
 \\
 \mathsf B^{\mathrm{SLD}}_{ij}
 &=\frac1{2i}\operatorname{Tr}\bigl(\rho[L_i,L_j]\bigr),
 \\
 \mathsf Q^{\mathrm{SLD}}_{ij}
 &=g^{\mathrm{SLD}}_{ij}+i\mathsf B^{\mathrm{SLD}}_{ij}.
\end{align} \tag{2.200}$$

The superscript $\mathrm{SLD}$ is part of the scoped canonical notation. It distinguishes this parameter-space metric from the spacetime metric, and this $\mathsf B^{\mathrm{SLD}}$ from the native response derivative. No one-quarter rescaling is made.

**Proposition --- The SLD tensor and its real metric.**

Under the stated finite-dimensional assumptions, $\mathsf Q^{\mathrm{SLD}}$ is Hermitian and positive semidefinite, $g^{\mathrm{SLD}}$ is real symmetric and positive semidefinite, and $\mathsf B^{\mathrm{SLD}}$ is real antisymmetric.

**Proof.**

Using Hermiticity of the factors and trace cyclicity,

$$\begin{equation}
 \overline{\operatorname{Tr}(\rho L_iL_j)}
 =\operatorname{Tr}(L_jL_i\rho)
 =\operatorname{Tr}(\rho L_jL_i).
\end{equation} \tag{2.201}$$

Taking the sum and difference with the transposed expression proves the reality and symmetry assertions, as well as Equation (2.200). For complex coefficients $z^i$, let $A=\sum_i z^iL_i$. Then

$$\begin{equation}
 \overline z^{\,i}\mathsf Q^{\mathrm{SLD}}_{ij}z^j
 =\operatorname{Tr}(\rho A^\dagger A)
 =\|A\sqrt\rho\|_{\mathrm{HS}}^2\geq0.
\end{equation} \tag{2.202}$$

For real $v^i$, the operator $L_v=\sum_i v^iL_i$ is Hermitian, so

$$\begin{equation}
 v^ig^{\mathrm{SLD}}_{ij}v^j
 =\operatorname{Tr}(\rho L_v^2)\geq0.
\end{equation} \tag{2.203}$$

This proves semidefiniteness. It does not rule out a redundant or null parameter direction. ◻

### 2.64 Existence and the spectral formula {#section-2-64}

In a spectral basis $\rho=\operatorname{diag}(p_a)$, Equation (2.199) reads entry by entry

$$\begin{equation}
 (\partial_i\rho)_{ab}
 =\frac{p_a+p_b}{2}(L_i)_{ab}.
\end{equation} \tag{2.204}$$

It therefore determines

$$\begin{equation}
 (L_i)_{ab}=\frac{2(\partial_i\rho)_{ab}}{p_a+p_b}
 \quad\hbox{when }p_a+p_b>0.
\end{equation} \tag{2.205}$$

If both eigenvalues vanish, existence requires the derivative's corresponding kernel block to vanish. When it does, the Hermitian SLD block there is not fixed by the equation. It makes no contribution to the weighted tensors. To see the latter statement, the trace in Equation (2.200) is $\sum_{a,b}p_a(L_i)_{ab}(L_j)_{ba}$; a change supported entirely in the zero-eigenvalue block can contribute only where $p_a=0$.

This is a local spectral statement. At a rank-changing boundary, existence of the derivative, finite limits of Equation (2.205), and continuity of the tensors must be checked rather than assumed. An infinite-dimensional version requires common operator domains and the relevant trace-class and convergence hypotheses; finite matrix checks do not supply them.



<!-- ATLAS-BEGIN AERA-V02-0046 -->
<figure class="atlas-figure" id="figure-2-33" data-atlas-id="AERA-V02-0046">
<img src="../assets/derived/df257ff4a098b98c4f39746c513b5fa2bd96e3354db6b82542db015f8a1cf9d5.svg" style="width:100%" alt="An information metric has distinct tensor parts" />
<figcaption><strong>Figure 2.33. An information metric has distinct tensor parts.</strong> For ρ=(I+r.σ)/2 at r=(0.35,0.20,0.45), the three real Bloch coordinates are parameters. Solving the SLD equations gives the ordered positive Hermitian tensor Q, its real symmetric metric g, and its real antisymmetric component B. The ellipsoid is the tangent unit ball of g in parameter space. The exact spectral denominator p<sub>a</sub>+p<sub>b</sub> must be nonzero or satisfy the source kernel compatibility condition; this full-rank example does not settle rank-changing boundaries. B is not identified with a magnetic field or a symplectic/Berry form. Matrix annotations are rounded to two decimal places; the reproducible calculations retain full precision. <span class="figure-conditions">Conditions: Normalized full-rank two-level density matrix; dimensionless Bloch parameters; no spacetime metric inference.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-64">§2.64</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0046 -->

### 2.65 Classical normalization and a pure-state check {#section-2-65}

For a normalized commuting family with strictly positive probabilities, $\rho=\operatorname{diag}(p_a(\theta))$, its diagonal SLD is

$$\begin{equation}
 (L_i)_{aa}=\frac{\partial_i p_a}{p_a}.
\end{equation} \tag{2.206}$$

Substituting this expression into the metric gives, with no extra numerical factor,

$$\begin{equation}
 g^{\mathrm{SLD}}_{ij}
 =\sum_a\frac{(\partial_i p_a)(\partial_jp_a)}{p_a},
 \qquad\mathsf B^{\mathrm{SLD}}_{ij}=0.
\end{equation} \tag{2.207}$$

The commuting assumption, not merely normalization, makes the commutator term vanish.

For the supplied normalized pure-state example, set

$$\begin{equation}
 \lvert\psi(\theta)\rangle
 =\begin{pmatrix}\cos(\theta/2)\\\sin(\theta/2)\end{pmatrix},
 \qquad\rho=\lvert\psi\rangle\langle\psi\rvert.
\end{equation} \tag{2.208}$$

Direct differentiation and a minimal Hermitian choice give

$$\begin{equation}
 L_\theta=\begin{pmatrix}-\sin\theta&\cos\theta\\
                         \cos\theta&\sin\theta\end{pmatrix},
 \quad \partial_\theta\rho=\frac12L_\theta,
 \quad \frac12\{L_\theta,\rho\}=\frac12L_\theta.
\end{equation} \tag{2.209}$$

Multiplication gives $L_\theta^2=I$. Hence

$$\begin{equation}
 g^{\mathrm{SLD}}_{\theta\theta}
 =\operatorname{Tr}(\rho L_\theta^2)=1.
\end{equation} \tag{2.210}$$

This verifies the adopted normalization; it does not choose a distinct metric convention or supply a physical unit for the parameter.



<!-- ATLAS-BEGIN AERA-V02-0048 -->
<figure class="atlas-figure" id="figure-2-34" data-atlas-id="AERA-V02-0048">
<img src="../assets/derived/cd92fb5e8f2fbac95c5a6ddabe50f37a58af18c78eb5c259464f943b4c925fdc.svg" style="width:100%" alt="The normalization survives classical and pure-state checks" />
<figcaption><strong>Figure 2.34. The normalization survives classical and pure-state checks.</strong> The supplied pure state (cos(θ/2),sin(θ/2)) has L<sub>θ</sub><sup>2</sup>=I and quantum Fisher component g<sub>θθ</sub>=1. A separate positive commuting Bernoulli family has g<sub>pp</sub>=1/[p(1-p)]. Under p=cos<sup>2</sup>(θ/2) on 0&lt;θ&lt;π, its component also becomes one. These are two source normalization checks with their own states and coordinates. Boundary probabilities are excluded from the strictly positive commuting derivation. <span class="figure-conditions">Conditions: Source pure-state family; positive Bernoulli comparison; dimensionless parameters; no one-quarter scaling.</span> <span class="figure-status">Exact normalization example.</span> <a class="figure-section" href="#section-2-65">§2.65</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0048 -->

### 2.66 The product-state approximation and dimensional scope {#section-2-66}

Within the explicitly supplied product-state approximation, let $\rho=\bigotimes_s\rho_s$. An SLD on a factor is extended by the identity on all other factors. Normalization and Equation (2.199) imply

$$\begin{equation}
 \operatorname{Tr}(\rho_sL_i^{(s)})
 =\operatorname{Tr}(\partial_i\rho_s)=0.
\end{equation} \tag{2.211}$$

For distinct factors the trace of a product factorizes into these zero means, so cross-factor contributions vanish. If the same parameter varies several factors, the factor SLDs sum and their metric contributions add. This is a calculation inside a product approximation, not a derivation that an arbitrary entangled state factorizes.

When $\rho$ is dimensionless and $\theta^i$ has unit $u_i$, $L_i$ has unit $u_i^{-1}$ and all three tensor components have unit $u_i^{-1}u_j^{-1}$. For real coordinate changes, the parameter Jacobian acts covariantly on both indices. This preserves positivity of the metric; it does not determine an absolute unit or a conversion to spacetime length.

### 2.67 Why the metric is not already a Lorentzian spacetime {#section-2-67}

Let $J$ be a real parameter Jacobian. For every real vector $v$,

$$\begin{equation}
 v^T(J^Tg^{\mathrm{SLD}}J)v
 =(Jv)^Tg^{\mathrm{SLD}}(Jv)\geq0.
\end{equation} \tag{2.212}$$

A positive real multiple stays positive semidefinite, a negative multiple becomes negative semidefinite, and a zero multiple vanishes. None is a nondegenerate Lorentzian metric. Thus a proposed spacetime readout requires additional documented structure specifying domains, signature, normalization and null directions. It is not established by the word "metric."

The antisymmetric tensor in Equation (2.200) is not identified with Berry curvature, a magnetic field, or the historical scalar-Hessian flux. No closedness or symplectic nondegeneracy follows merely from its definition. Metric contractions use $g^{\mathrm{SLD}}$; ordered products use $\mathsf Q^{\mathrm{SLD}}$; a commutator consumer uses $\mathsf B^{\mathrm{SLD}}$. The geometric correspondence still requires a definition of the readout and its domain; the tensor identities established here do not by themselves supply that correspondence.



<!-- ATLAS-BEGIN AERA-V02-0049 -->
<figure class="atlas-figure" id="figure-2-35" data-atlas-id="AERA-V02-0049">
<img src="../assets/derived/7ed8e5e0b4e003236da846df8bd0fff422b9b1f698bd1e7b25b9ccf2692c5f9c.svg" style="width:100%" alt="Product information adds; signature remains positive" />
<figcaption><strong>Figure 2.35. Product information adds; signature remains positive.</strong> For the declared product of the source meridian states at angles θ and 2θ, the total SLD has zero-mean cross terms and gives g<sub>θθ</sub>=1+4=5. The torus is an illustrative embedding of the two cyclic parameters, not an isometric representation of their information metric or a factorization of arbitrary entanglement. The right panel contrasts a calculated positive metric ellipse after a real Jacobian with a conventional Lorentzian quadratic level set. Real parameter changes preserve semidefiniteness and cannot provide the missing spacetime signature conversion. <span class="figure-conditions">Conditions: Explicit product-state approximation; two factors; shared parameter speeds 1 and 2; illustrative torus embedding.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-67">§2.67</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0049 -->

## 2.68 Claim boundaries carried into the next chapters {#section-2-68}

The completed local calculations are retained without enlarging their scope: the ER recurrence and exact memory return; the conditional continuity response; the calibrated four-channel metric inverse on its image; exact geometry of a supplied readout; action-compatible sector stress; and the two-way smooth tensor and operation translator. The native graviton retains its stated domain. Section 1.42 distinguishes the adopted native spin-two sector from the readable helicities derived in (1.131).

The qualifications attach to particular interfaces. The actual $\mathrm{CtyRedis}_C$, $\mathrm{GravCorr}$, $\operatorname{GravRead}$, source data, covectors and admissibility witnesses are instance inputs. Fixed-point notation, a coordinate choice or a generic port partition does not construct them.

The phase--chromatic interaction is supplied by the coupled action and its complete variational derivation in the treatment of covariant scalar sectors. Its scalar equations, Hilbert stress tensor and on-shell conservation identity apply under the assumptions of that action. They are not obtained merely by correcting the isolated chromatic stress sign. The interacting kinetic matrix must satisfy its stated positivity conditions; local kinetic positivity is not a proof of global nonlinear stability.

The finite-dimensional consistency of a White-State Core candidate coupling does not establish its native dynamical correspondence. Unspecified multi-mote assembly likewise remains a separate obligation. No candidate creation map or replacement Hamiltonian is installed here as a native law.

Absolute native energy and mass calibration requires the corresponding physical scale. No numerical scale or universal conversion from the native-depth invariant is supplied by this chapter.

The Atlas of Becoming development supplies its finite constructions, corrected hypotheses and counterexamples in the mathematical corpus. Its conditional Hilbert-space recovery does not supply an otherwise unspecified gravitational or quantum realization.

These are scoped qualifications, not a claim that all independent constructions fail.

### 2.69 Light rays and gravitational focusing {#section-2-69}

In vacuum geometric optics, a light ray has tangent $k^\mu$ satisfying

$$g_{\mu\nu}k^\mu k^\nu=0,
\qquad
k^\nu\nabla_\nu k^\mu=0, \tag{2.213}$$

where the second equation uses an affine parameter. This approximation applies when the wavelength is short compared with the relevant geometric variation scale and when refractive media and nonminimal propagation effects are absent. The spacetime metric determines the null trajectories. On the matched Genesis--GR description, the same metric and connection therefore produce the same ray trajectories. \[E3, N1\]

For a compact spherical lens in the weak-field regime, set $m=GM/c^2$ and let $b\gg m$ be the impact parameter. The leading deflection magnitude is

$$\alpha=\frac{4GM}{bc^2}
+O\!\left(\frac{m^2}{b^2}\right). \tag{2.214}$$

The figure illustrates this classical limit. Its rays are consequences of the represented GR geometry. Calling the same deflection an additional quantum-gravity effect would count one prediction twice. A distinctive quantum effect would require a specified correction to propagation or to the metric, with its own scale and state dependence. \[E1, E3\]



<!-- ATLAS-BEGIN AERA-V02-0052 -->
<figure class="atlas-figure" id="figure-2-36" data-atlas-id="AERA-V02-0052">
<img src="../assets/derived/f183243198068096a934b91484177542279483899c93dab4790b68a5bb04838f.svg" style="width:100%" alt="Four weak-field rays with m/b₀ = 0.015 and b/b₀ = ±1, ±1.55. The deflection falls as the absolute impact parameter increases." />
<figcaption><strong>Figure 2.36. Light deflection in the matched weak-field geometry.</strong> The source-specified parameters are $m/b_0=0.015$ and signed impact parameters $b/b_0=\pm 1,\pm 1.55$. The first-order ray formula y=b-(2m/b)(x+√(x²+b²)) has incoming y→b and dy/dx→0 and outgoing deflection magnitude 4m/|b|. The display extends the horizontal view to $\pm 6b_0$ without changing the underlying fixture. The lens marker is schematic and rays do not back-react. This is the inherited weak-field GR prediction of the matched metric and is not an additional quantum-gravity contribution. For neighboring rays, the chapter separately retains expansion, shear and twist in the null Raychaudhuri equation; vacuum Weyl shear can lens even with a zero Ricci focusing term. Its classical focusing bound retains the null-energy, affine and hypersurface-orthogonality hypotheses. <span class="figure-conditions">Conditions: Source parameters $m/b_0=0.015$; $b/b_0=\pm 1,\pm 1.55$; first order in m/|b|; Static spherical weak lens; test rays; no observational or native correction fit.</span> <span class="figure-status">Source-specified first-order weak-field calculation.</span> <a class="figure-section" href="#section-2-69">§2.69</a></figcaption>
</figure>

Classical weak-field GR light deflection by a spherical point-mass lens, with $m=GM/c^2$, $m/b_0=0.015$, and impact parameters $b/b_0=\pm1,\pm1.55$. Coordinates are $x/b_0,y/b_0$. To first order in $m/|b|$, the rays use $y(x)=b-(2m/b)(x+\sqrt{x^2+b^2})$, with incoming conditions $y\to b$, $dy/dx\to0$ as $x\to-\infty$. Their outgoing deflection magnitude is $4m/|b|$. The lens marker is schematic and the test rays do not back-react. This is an inherited classical optical consequence of a matched GR realization, not an additional quantum-lensing prediction.

<!-- ATLAS-END AERA-V02-0052 -->



For a narrow family of neighboring rays, let $\mathcal A(\lambda)$ be its infinitesimal transverse area and $\theta=\mathcal A^{-1}d\mathcal A/d\lambda$ its expansion. In four spacetime dimensions the null Raychaudhuri equation is

$$\frac{d\theta}{d\lambda}
=-\frac12\theta^2
-\sigma_{\mu\nu}\sigma^{\mu\nu}
+\omega_{\mu\nu}\omega^{\mu\nu}
-R_{\mu\nu}k^\mu k^\nu. \tag{2.215}$$

Here shear changes the shape of the cross-section, while twist describes its local rotation. For a surface-orthogonal congruence, $\omega_{\mu\nu}=0$. Einstein's equation and the null condition give

$$R_{\mu\nu}k^\mu k^\nu
=\frac{8\pi G}{c^4}T_{\mu\nu}k^\mu k^\nu. \tag{2.216}$$

If the null energy condition holds, the right-hand side is nonnegative and $d\theta/d\lambda\le-\theta^2/2$. Thus an initially converging smooth congruence reaches a caustic within affine interval at most $2/|\theta_0|$, provided the generators extend through the bound and the hypotheses persist until focusing. An earlier end of the affine interval is a separate possibility. An initially expanding bundle is not thereby required to contract immediately. Vacuum lensing also remains possible: Weyl curvature can generate shear even where the Ricci contribution in (2.215) vanishes. The optical description therefore includes both convergence and distortion. Quantum stress-energy need not obey the classical null energy condition, so the focusing inequality must retain that assumption. \[E3, E4\]

## 2.70 Further mathematical specializations {#section-2-70}

The following constructions retain their own carriers and hypotheses. They refine the preceding argument where the indicated realization applies; a comparison model does not become a native dynamical law by sharing its notation.

## 2.71 Meaning of closure {#section-2-71}

In a gravitational initial-value problem, closure requires constraints, evolution equations, sources, and gauge conditions to remain mutually compatible:

$$\mathcal C[g,K,\psi]=0,
\qquad
\mathcal E[g,K,\psi]=0,
\qquad
\mathcal G[g,K]=\kappa T[g,\psi]. \tag{2.217}$$

Equation (2.217) is a schematic organization. It is not a recovered aera formula. "Closure" means mathematical consistency of a declared system, not merely the presence of a object named closure.

## 2.72 Spatial projection {#section-2-72}

Let $n^\mu$ be the future-directed unit normal to a spacelike slice. Its spatial projector is

$$\gamma_{\mu\nu}=g_{\mu\nu}+n_\mu n_\nu,
\qquad
\gamma_{\mu\nu}n^\nu=0. \tag{2.218}$$

Equation (2.218) holds for signature $(-+++)$. The spacetime metric, slice metric, and normal field are separate inputs to the decomposition.

## 2.73 Extrinsic curvature {#section-2-73}

Choose the convention

$$K_{ij}
=-\frac12\mathcal L_n\gamma_{ij}. \tag{2.219}$$

Reversing the sign convention changes several subsequent signs but not the closure logic; every calculation must remain internally consistent.

## 2.74 Matter projections {#section-2-74}

Stress-energy decomposes relative to $n^\mu$ as

$$\rho=T_{\mu\nu}n^\mu n^\nu,
\qquad
j_i=-\gamma_i{}^\mu T_{\mu\nu}n^\nu,
\qquad
S_{ij}=\gamma_i{}^\mu\gamma_j{}^\nu T_{\mu\nu}. \tag{2.220}$$

Energy density, momentum density, and spatial stress are projections of one tensor, not independent arbitrary sources.

## 2.75 Hamiltonian constraint {#section-2-75}

The normal-normal projection of Einstein's equation gives

$${}^{(3)}R+K^2-K_{ij}K^{ij}
=16\pi G\rho+2\Lambda \tag{2.221}$$

In units $c=1$. Initial data that violate this relation do not define an admissible Einstein evolution.



<!-- ATLAS-BEGIN AERA-V02-0057 -->
<figure class="atlas-figure" id="figure-2-37" data-atlas-id="AERA-V02-0057">
<img src="../assets/derived/ed272a87eaec2d074fdd4dd86527c293e7df67c5dc3e21603e98b1818e3dd499.svg" style="width:100%" alt="The constraints select a surface of initial data" />
<figcaption><strong>Figure 2.37. The constraints select a surface of initial data.</strong> On the homogeneous flat slice let $\mathrm{ExpRate}$ denote the expansion rate and $\gamma_{ij}$ the spatial metric. The extrinsic curvature $K_{ij}=-\mathrm{ExpRate}\gamma_{ij}$ has trace $K=-3\mathrm{ExpRate}$. Raising both indices with the inverse spatial metric gives $K^{ij}=-\mathrm{ExpRate}\gamma^{ij}$. Thus $K^2=9\mathrm{ExpRate}^2$ and $K_{ij}K^{ij}=3\mathrm{ExpRate}^2$, while the momentum divergence vanishes. The teal curve obeys $\rho=(3\mathrm{ExpRate}^2-\Lambda)/(8\pi G_N)$ and $j=0$, with gravitational constant $G_N=1$ and $\Lambda=0.12$. It is a reduced fixture of the full constraint surface, not all gravitational initial data; the small negative-density portion is an algebraic branch and would be removed if a nonnegative-density matter condition is imposed. The off-surface orange point illustrates inadmissible data. The zero trace at right is the conditional preservation statement: zero initial constraints remain zero only when the full evolution, Bianchi identity, matter conservation and appropriate regularity, gauge, boundary and uniqueness assumptions hold. No general native well-posedness theorem is inferred from a drawn zero line. <span class="figure-conditions">Conditions: Homogeneous flat 3-metric; $K_{ij}=-\mathrm{ExpRate}\gamma_{ij}$; $G_N=1$; $\Lambda=0.12$; $j=0$; Negative-density algebraic branch shown without a matter-admissibility claim; constraint preservation remains conditional.</span> <span class="figure-status">Calculated constrained-data example with conditional propagation schematic.</span> <a class="figure-section" href="#section-2-75">§2.75</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0057 -->

## 2.76 Momentum constraint {#section-2-76}

The normal-spatial projection gives

$$D_j\!\left(K^{ij}-\gamma^{ij}K\right)
=8\pi G j^i. \tag{2.222}$$

A proposed native matter handoff must supply both energy and momentum projections consistently.

## 2.77 Metric evolution {#section-2-77}

With lapse $N$ and shift $\beta^i$,

$$(\partial_t-\mathcal L_\beta)\gamma_{ij}=-2NK_{ij}.$$

The same relation is displayed in equation (2.124).

Equation (2.124) holds for the convention of Equation (2.219). Lapse and shift encode foliation freedom; they are not additional physical matter fields.

## 2.78 Curvature evolution {#section-2-78}

The extrinsic curvature evolves schematically as

$$\begin{aligned}
(\partial_t-\mathcal L_\beta)K_{ij}
={}&-D_iD_jN
+N\big({}^{(3)}R_{ij}+K K_{ij}-2K_{ik}K^k{}_j\big)\\
&-8\pi G N\left(S_{ij}-\frac12\gamma_{ij}(S-\rho)\right)
-N\Lambda\gamma_{ij}.
\end{aligned} \tag{2.223}$$

Equation (2.223) holds under the displayed conventions. It shows that source closure requires the spatial stress $S_{ij}$, not only a scalar density.

## 2.79 Constraint preservation {#section-2-79}

If $\mathcal H$ and $\mathcal M_i$ denote the Hamiltonian and momentum constraints, consistency requires

$$\mathcal H|_{t_0}=0,
\quad
\mathcal M_i|_{t_0}=0
\quad\Longrightarrow\quad
\mathcal H|_t=0,
\quad
\mathcal M_i|_t=0. \tag{2.224}$$

Equation (2.224) is the closure requirement. Its proof follows from the evolution system, Bianchi identities, and source conservation under the regularity, gauge, boundary and uniqueness hypotheses in §2.38.

## 2.80 Covariant conservation {#section-2-80}

The Einstein equation and contracted Bianchi identity require

$$\nabla^\mu G_{\mu\nu}=0
\quad\Longrightarrow\quad
\nabla^\mu T_{\mu\nu}=0. \tag{2.225}$$

Equation (2.225) uses a constant cosmological term and a nonzero constant Einstein coupling. A source prescription that fails this condition cannot be attached to an unchanged Einstein tensor without inconsistency.

## 2.81 Riemann symmetry closure {#section-2-81}

For the Levi-Civita curvature tensor,

$$R_{\mu\nu\rho\sigma}
=-R_{\nu\mu\rho\sigma}
=-R_{\mu\nu\sigma\rho}
=R_{\rho\sigma\mu\nu},
\qquad
R_{\mu[\nu\rho\sigma]}=0. \tag{2.226}$$

These identities are algebraic admissibility conditions.

## 2.82 Smeared constraints {#section-2-82}

Let $H[N]$ and $D[\vec N]$ be the Hamiltonian and spatial-diffeomorphism constraints smeared with lapse and shift. Their hypersurface-deformation structure includes

$$\{D[\vec N],D[\vec M]\}
=D[[\vec N,\vec M]]. \tag{2.227}$$

Closure is an algebraic property of constraint generators; it cannot be inferred from a list of dependencies alone.

## 2.83 Mixed bracket {#section-2-83}

The mixed bracket is

$$\{D[\vec N],H[M]\}
=H[\mathcal L_{\vec N}M]. \tag{2.228}$$

It expresses that the Hamiltonian smearing function transforms as a spatial scalar under the diffeomorphism generator.

## 2.84 Hamiltonian bracket {#section-2-84}

The Hamiltonian constraints satisfy

$$\{H[N],H[M]\}
=D\!\left[\gamma^{ij}(N\partial_jM-M\partial_jN)\right]. \tag{2.229}$$

The appearance of the inverse spatial metric as a structure function distinguishes this relation from a Lie algebra with constant structure coefficients.



<!-- ATLAS-BEGIN AERA-V02-0063 -->
<figure class="atlas-figure" id="figure-2-38" data-atlas-id="AERA-V02-0063">
<img src="../assets/derived/88a7112399cd4cf0c0456a4e61081d7967e038b8b3b4aaeddac75eebdb337984.svg" style="width:100%" alt="Two normal deformations induce a tangential shift" />
<figcaption><strong>Figure 2.38. Two normal deformations induce a tangential shift.</strong> The conventional smeared ADM brackets close with the stated spatial-metric structure functions. In the displayed one-dimensional fixture γ<sup>xx</sup>=1, N=sin x and M=cos x give N M′-M N′=-1, an explicit nonzero tangential shift generated by the bracket of two normal deformations. This is a calculation of the bracket&#x27;s smearing function, not a numerical derivation of a field-theoretic Poisson bracket. A general spatial metric changes the structure function. Boundary conditions, the constraint generators and the Poisson structure remain part of the claim, and a native first-class closure requires its own realization rather than a dependency list. <span class="figure-conditions">Conditions: One-dimensional spatial illustration; inverse metric 1; sin/cos smearing functions; Conventional ADM brackets under their boundary conditions; no universal native constraint algebra.</span> <span class="figure-status">Exact smearing-function example in conventional ADM algebra.</span> <a class="figure-section" href="#section-2-84">§2.84</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0063 -->

## 2.85 Reduced phase space {#section-2-85}

Formally, the physical phase space is

$$\Gamma_{\mathrm{phys}}
=\{\text{constraint-satisfying data}\}/\{\text{gauge orbits}\}. \tag{2.230}$$

Equation (2.230) is a formal quotient description. A complete construction requires functional-analytic control, gauge treatment, and boundary conditions.



<!-- ATLAS-BEGIN AERA-V02-0064 -->
<figure class="atlas-figure" id="figure-2-39" data-atlas-id="AERA-V02-0064">
<img src="../assets/derived/2626744221b3b3b3bbdd962ba6fe456d0c239e11154e7965c6b82c5ae90702cf.svg" style="width:100%" alt="A quotient retains an orbit, not its representative" />
<figcaption><strong>Figure 2.39. A quotient retains an orbit, not its representative.</strong> Take a finite-dimensional phase space with canonical pairs (q,p) and (θ,π<sub>θ</sub>), θ periodic, and first-class constraint C=π<sub>θ</sub>. On C=0, its Hamiltonian flow changes θ while q and p remain fixed. Circular fibers in the chosen three-dimensional display therefore project to one point in the (q,p) plane. The pictured range q&gt;0 is only a chart restriction. The criterion in section 2.54 is explicit: a map descends to equivalence classes exactly when equivalent inputs have equivalent outputs. The finite fixture visualizes this requirement; it does not construct the full constrained gravitational quotient, prove its global regularity, or identify a linearized gauge change with an arbitrary finite exact metric isometry. <span class="figure-conditions">Conditions: Canonical (q,p),(θ,π<sub>θ</sub>); C=π<sub>θ</sub>; periodic θ; displayed q&gt;0 range; Gauge-orbit embedding chosen for visibility; gravitational function-space and boundary issues remain separate.</span> <span class="figure-status">Exact finite-dimensional constrained quotient.</span> <a class="figure-section" href="#section-2-85">§2.85</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0064 -->

## 2.86 Typed closure contract {#section-2-86}

The minimum consistency chain is

$$(\gamma,K,\psi)
\longmapsto
(\rho,j,S)
\longmapsto
(\mathcal H,\mathcal M_i,\mathcal E)
\longmapsto
\big(\dot{\mathcal H},\dot{\mathcal M}_i\big)\big|_{\mathcal C=0}=0. \tag{2.231}$$

Each arrow retains the preceding data. The matter triple includes the full spatial stress and its trace. The constraints and evolution also require the geometry, including the spatial metric and extrinsic curvature, with the lapse, shift and boundary data used in (2.123)–(2.125). The final step tests consistency under the propagation assumptions of §2.38.

The Genesis--GR equivalence acts on a complete admitted readable state. Set $\mathcal D=\mathrm{PktDomain}$. With the same packet data and conventions as in (2.47), this is $D$, $\mathrm{PktAssign}$ is $\mathrm{PktAssign}_{\mathrm{native}}$, and $\mathrm{PktDecode}_{\mathcal D}$ is $\rho_D$. Using the readout of §2.6, write

$$\mathrm{PktAssign}(\mathrm{GravConfig})=(\bar g+\mathrm{MetricProj}_T\mathrm{FeedFix},\mathrm{PktFields},\mathrm{PktAux})\in\mathrm{PktDomain},
\quad \mathrm{RepMap}(\mathrm{GravConfig})=\mathrm{PktEncode}_{\mathcal D}\mathrm{PktAssign}(\mathrm{GravConfig}),\quad
\mathrm{PktDecode}_{\mathcal D}\mathrm{PktEncode}_{\mathcal D}=\mathrm{id}_{\mathcal D},\quad
\mathrm{PktEncode}_{\mathcal D}\mathrm{PktDecode}_{\mathcal D}=\mathrm{id}_{\mathrm{PktEncode}_{\mathcal D}(\mathcal D)}. \tag{2.232}$$

The last two entries again refer to this configuration. The second identity acts only on the encoded image, which is why the assumption on the range of the competing map matters.

Here $\mathrm{PktDomain}$ fixes differentiability, signature, units, matter fields $\mathrm{PktFields}$, boundary/initial data $\mathrm{PktAux}$, and coordinate or frame domain. Thus $\mathrm{PktDecode}_{\mathcal D}\mathrm{RepMap}(\mathrm{GravConfig})=\mathrm{PktAssign}(\mathrm{GravConfig})$. If another represented state $I'$ in the same image has the same readout, then $I'=\mathrm{PktEncode}_{\mathcal D}\mathrm{PktDecode}_{\mathcal D}I'=\mathrm{PktEncode}_{\mathcal D}\mathrm{PktAssign}(\mathrm{GravConfig})=\mathrm{RepMap}(\mathrm{GravConfig})$: the representation attachment is unique on this domain.

Consequently the exact residual $G[g]+\Lambda g-\kappa T[\Phi,g]$, the source conservation expression, and the ADM constraints have identical values under the translation when all retained fields, operations and conventions agree. This is construction-preserving equivalence on the represented readable domain. It does not make the microscopic map $\mathrm{PktAssign}$ injective or surjective, infer $T$ by defining it to equal the Einstein tensor, or activate the free-scalar GRC1 demonstration. Lapse, shift, spatial metric, full source projections and boundary data must travel together. The scalar contribution uses the consistent action and equations in §2.10, equations (2.27)–(2.30), corresponding to the "Derivative interaction" section of "Gravity, Matter, and Field Coupling".

The dynamical boundary is explicit. If $g=h(W,\phi)$ is substituted into a specified full action $S[g,\phi,W]$, then

$$\mathcal V_{W,\mathrm{native}}=(D_Wh)^*\mathcal V_g+\mathcal V_{W,\mathrm{explicit}}. \tag{2.233}$$

The star is the formal adjoint for the declared variation pairing, with its boundary terms controlled. For fixed $\Xi$, $g_\chi$ independent of $W$, and arbitrary local symmetric $\delta W(x)$, its first term is $\mathrm{AdjGain}\Xi^{\mathsf T}\mathcal V_g\Xi$. If $\Xi$ or $g_\chi$ varies with $W$, (1.334) supplies additional adjoint terms. An explicit ER-action derivative cannot be discarded: it can cancel a nonzero metric residual. For a single finite constant graph the equation is instead the spacetime integral against finitely many parameter variations; zero integrated residual does not imply a zero local residual. For the matched action with compatible boundaries and no explicit weight term, surjectivity onto the allowed metric variations suffices to recover metric stationarity as in §2.24. In fact (2.233) reflects metric stationarity precisely when no attainable nonzero metric residual lies in the kernel of $(D_Wh)^*$ at the corresponding configuration. This can hold without surjectivity. For instance, restricting $(x^2+y^2)/2$ to $(x,y)=(w,0)$ recovers its sole stationary point even though the differential has rank one. Equality of stationary sets under the map additionally calls for agreement of the remaining field equations and coverage of every claimed stationary configuration. If there is an explicit weight term, test the full sum in (2.233). These conditions distinguish the precise readable representation theorem from an unproved universal native dynamical equivalence. \[Endpoint closure assessment §7, V1--V3.\]

## 2.87 Recovering the represented gravity and matter data {#section-2-87}

On the represented image, decoding recovers the retained metric, fields, source projections, constraints and boundary data. The flux decoder needs independent probes. For the channel inverse (2.19), the gain must be nonzero and the four-channel matrix invertible. With a redundant column system, adding a dyad of a nonzero kernel vector is invisible to the metric whenever both weights are admissible. The equality of translated residuals requires matched sources, couplings and geometric data. Identification of stationary points of actions would additionally require matching the allowed variations and boundary terms.

## 2.88 Round-sphere geometry {#section-2-88}

For a round two-sphere of radius $a$,

$$ds^2=a^2\left(d\theta^2+\sin^2\theta\,d\phi^2\right),
\qquad
R=\frac{2}{a^2}. \tag{2.234}$$

The standard sphere formula supplies context but is not claimed as an exact native equation.

## 2.89 Dimensional consistency {#section-2-89}

In a four-dimensional Einstein sector,

$$[R_{\mu\nu}]=[G_{\mu\nu}]=L^{-2},
\qquad
\left[\frac{8\pi G}{c^4}T_{\mu\nu}\right]=L^{-2}. \tag{2.235}$$

Every proposed native term added to the field equation must have the same tensor type and physical dimensions, with conversion factors declared rather than inferred.

## 2.90 Covariance test {#section-2-90}

For any admitted diffeomorphism $\varphi:M\to M$, a covariant field operator satisfies $\mathcal E[\varphi^*g,\varphi^*\psi]=\varphi^*\mathcal E[g,\psi]$. For the Einstein operator it follows because pullback preserves the defining metric and torsion conditions of the Levi--Civita connection; uniqueness identifies the pulled-back connection with that of the pulled-back metric, after which curvature and contractions commute with the same pullback. Additional matter/native terms must retain their own covariant construction. This is the identity numbered (2.183).

Equation (2.183) is a covariance criterion. A component formula in one coordinate system is not yet a generally covariant law.

## 2.91 Differential identity test {#section-2-91}

A viable geometric equation $\mathcal E_{\mu\nu}=\kappa T_{\mu\nu}$ must obey a compatible identity,

$$\nabla^\mu\mathcal E_{\mu\nu}=0,
\qquad
\nabla^\mu T_{\mu\nu}=0. \tag{2.236}$$

Equation (2.236) is the on-shell conservation compatibility condition for the complete matched source. Off shell, the known scalar contribution instead obeys $\nabla^\mu T^s_{\mu\nu}=\mathrm{EL}_I\partial_\nu\phi^I$, so for $E_{\mu\nu}=G_{\mu\nu}+\Lambda g_{\mu\nu}-\kappa T^s_{\mu\nu}$, $\nabla^\mu E_{\mu\nu}=-\kappa\mathrm{EL}_I\partial_\nu\phi^I$. Additional sectors contribute their own residual identities. Divergence alone is not a derivation of all scalar equations.

## 2.92 Gauge invariance test {#section-2-92}

On a background satisfying the relevant field equation, the linearized Einstein operator obeys

$$\delta G_{\mu\nu}\!\left[\mathcal L_\xi\bar g\right]=\mathcal L_\xi G_{\mu\nu}[\bar g]. \tag{2.237}$$

Equation (2.237) holds under the stated on-shell background condition. A candidate linearized native operator requires its own gauge identity or a proof of explicit gauge breaking.

For a vacuum background with $G[\bar g]=0$, its right-hand side vanishes. On a matter or nonzero-cosmological-constant background the correct on-shell gauge identity belongs to the full residual $E=G+\Lambda g-\kappa T$:

$$DE_{(\bar g,\bar\Phi)}[\mathcal L_\xi\bar g,\mathcal L_\xi\bar\Phi]=\mathcal L_\xi E[\bar g,\bar\Phi]=0. \tag{2.238}$$

Transforming only the metric while holding an interacting background source fixed does not establish this identity.

## 2.93 Hyperbolicity test {#section-2-93}

For a gauge-fixed differential operator with square principal symbol $P(k)$, characteristic covectors satisfy

$$\det P(k)=0. \tag{2.239}$$

For the adopted eight-component phase--chromatic action, differentiating the Euler--Lagrange residual (2.32) shows that its second-derivative part is $K_{IJ}g^{\mu\nu}\partial_\mu\partial_\nu\phi^J$. All derivatives of $K$ multiply only first derivatives of the fields. At a field point where $K$ is invertible, a consistent principal-symbol convention therefore gives



$$
(P_s(k))_{IJ}=K_{IJ}g^{\mu\nu}k_\mu k_\nu,\qquad
\det P_s(k)=\det K\,(g^{\mu\nu}k_\mu k_\nu)^8. \tag{2.239a}
$$



Its nonzero characteristic covectors are precisely null for the prescribed Lorentzian metric. Kinetic admissibility is stronger than invertibility: it is the already derived $G\succ0$, $\beta-\gamma^2b^{\mathsf T}G^{-1}b>0$. These statements concern this specified scalar subsystem, not an unspecified full ER source or an ungauged Einstein system.

A complete constant-background initial-value theorem can be proved for its existing stationary linearization. Assume a constant stationary field point $\phi_*$, a fixed Minkowski metric in the action's $c=1$ units, $K_*\succ0$, and a symmetric potential Hessian $M_*$ with $K_*^{-1/2}M_*K_*^{-1/2}\succeq0$. These are the same local hypotheses used in the potential test, not inferred physical background data. Write $\phi=\phi_*+\varepsilon\eta$ as in §2.199. Here $\varepsilon$ is a real expansion parameter and $\eta$ is the eight-component field perturbation in the order of (2.32), with the phase component followed by the seven chromatic components. Put $\xi=K_*^{1/2}\eta$ and choose an orthogonal field-space matrix $O$ diagonalizing the constant real symmetric $8\times8$ normalized Hessian $\mathrm{NormMatrix}_*=K_*^{-1/2}M_*K_*^{-1/2}$. This is the matrix $\mathcal M_*$ in (2.342c). The variables $z=O^{\mathsf T}\xi$ obey



$$
\partial_t^2z_j-\Delta z_j+\mu_j^2z_j=0,
\qquad \mu_j^2\geq0,\qquad j=1,\ldots,8. \tag{2.239b}
$$



On $\mathbb R^3$, or on an explicitly periodic spatial domain, take initial data in $H^s\times H^{s-1}$, for any real $s$. The asserted solution class is $C(\mathbb R;H^s)\cap C^1(\mathbb R;H^{s-1})\cap C^2(\mathbb R;H^{s-2})$, with the equation understood distributionally. Spatial Fourier transformation gives the unique solution



$$
\widehat z_j(t,k)=\cos(t\Omega_j(k))\widehat z_{j,0}(k)
+\frac{\sin(t\Omega_j(k))}{\Omega_j(k)}\widehat z_{j,1}(k),
\quad \Omega_j(k)=\sqrt{|k|^2+\mu_j^2}, \tag{2.239c}
$$



where the quotient equals $t$ when $\Omega_j=0$. Direct differentiation verifies the equation and both initial values. The multiplier bounds $|\cos(t\Omega)|\leq1$, $|\sin(t\Omega)|/\Omega\leq\min(|t|,1/\Omega)$, with the stated zero-frequency limit, and $\Omega_j(k)\leq C(1+|k|^2)^{1/2}$ give the estimate below. In particular, splitting $|k|\leq1$ and $|k|\geq1$ proves $\langle k\rangle|\sin(t\Omega_j(k))|/\Omega_j(k)\leq\sqrt2\max(T,1)$ for $|t|\leq T$, including massless low modes; here $\langle k\rangle=(1+|k|^2)^{1/2}$.



$$
\sup_{|t|\leq T}\bigl(\|z(t)\|_{H^s}+\|\partial_tz(t)\|_{H^{s-1}}\bigr)
\leq C_T\bigl(\|z_0\|_{H^s}+\|z_1\|_{H^{s-1}}\bigr). \tag{2.239d}
$$



The constants depend on $T$ and the fixed matrices, not the data. Applying the formula first to finite Fourier sums or smooth rapidly decreasing data, and passing to their Sobolev limits by this bound, proves existence and continuous dependence. The equation supplies the second time derivative in $H^{s-2}$. For uniqueness at any real $s$, apply a bounded spatial Fourier cutoff to the difference of two solutions with the same data. It commutes with this constant-coefficient equation and puts the difference in the finite-energy class. The energy identity below makes its time derivative zero, and its zero initial displacement makes the cutoff solution zero. Increasing the cutoff to the identity proves that the original difference vanishes, including when $s$ is negative. For $H^1\times L^2$ data, integration by parts (or the same Fourier formula) gives the conserved quadratic energy



$$
E(t)=\frac12\sum_j\int\bigl(|\partial_tz_j|^2+|\nabla z_j|^2+\mu_j^2|z_j|^2\bigr)\,d^3x=E(0). \tag{2.239e}
$$



There is no boundary flux on the periodic domain; on $\mathbb R^3$ the identity follows by finite-energy approximation. A zero-mass spatially constant periodic mode can grow linearly when its initial velocity is nonzero. The energy does not control its displacement; the finite-interval Sobolev estimate does. Thus this theorem is neither a decay theorem nor global nonlinear stability. A coupled gravitational or nonconstant-background claim additionally needs the specified full source, gauge reduction, constraint propagation and its own well-posedness argument. No conclusion for that larger native system is inferred from the scalar subsystem theorem.



<!-- ATLAS-BEGIN AERA-V02-0070 -->
<figure class="atlas-figure" id="figure-2-40" data-atlas-id="AERA-V02-0070">
<img src="../assets/derived/13808ba18d69c30dcc2c88534eb5539779f66fa229c220997173c01d989b33c0.svg" style="width:100%" alt="A characteristic cone is one part of evolution control" />
<figcaption><strong>Figure 2.40. A characteristic cone is one part of evolution control.</strong> The covector-space cone is the scalar wave principal-symbol zero set -ω²+kx²+ky²=0, displayed as a conventional gauge-reduced comparison fixture. The separate one-dimensional periodic solution u(t,x)=cos x cos t has energy E=one-half integral(u<sub>t</sub>²+u<sub>x</sub>²)dx=π/2, split into the two plotted nonnegative contributions. This supplies an actual linear energy equality for a declared equation, domain and boundary condition. A characteristic determinant alone does not establish strong hyperbolicity or well-posedness of a constrained or overdetermined native system. Likewise, a bound C exp(α t) permits growth when α&gt;0 and is not a decay theorem; neither this linear fixture nor a mode calculation proves global nonlinear stability. <span class="figure-conditions">Conditions: Scalar linear wave with speed 1; periodic interval 0..2π; prescribed smooth solution; Principal symbol is a comparison fixture; no native PDE or nonlinear stability inferred.</span> <span class="figure-status">Calculated conventional wave example.</span> <a class="figure-section" href="#section-2-93">§2.93</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0070 -->

## 2.94 Constraint-closure test {#section-2-94}

If $\mathcal C_A$ are constraints, first-class closure requires

$$\{\mathcal C_A,\mathcal C_B\}
=f_{AB}{}^C\,\mathcal C_C, \tag{2.240}$$

with structure functions or coefficients $f_{AB}{}^C$ defined on the phase space. Naming a native constraint closure does not replace calculation of these brackets.

## 2.95 Background and perturbative limit {#section-2-95}

A nonlinear native metric equation $\mathcal F[g,\Psi]=0$ must admit a controlled expansion,

$$\mathcal F[\bar g+\varepsilon h,\bar\Psi+\varepsilon\delta\Psi]
=\mathcal F[\bar g,\bar\Psi]
+\varepsilon\,D\mathcal F_{(\bar g,\bar\Psi)}[h,\delta\Psi]
+o(\varepsilon). \tag{2.241}$$

The background must solve the zeroth-order equation before the linearized sector can be interpreted consistently.

## 2.96 Einstein-limit test {#section-2-96}

A proposed recovery of general relativity by a parameter limit must specify that limit explicitly,

$$\lim_{\mathrm{RecovParam}\to\mathrm{RecovParam}_{\mathrm{GR}}}
\mathcal F_{\mu\nu}[g,\Psi;\mathrm{RecovParam}]
=G_{\mu\nu}+\Lambda g_{\mu\nu}-\kappa T_{\mu\nu}. \tag{2.242}$$

Equation (2.242) is a limit criterion, not a recovered aera equation. The limiting parameter, topology of convergence, and domain of validity must be specified.

## 2.97 Newtonian-limit test {#section-2-97}

The weak, stationary, slow-motion sector with negligible pressure, vanishing cosmological term and decay at spatial infinity must recover

$$g_{00}=-1-\frac{2\Phi}{c^2}+O(c^{-4}),
\qquad
\nabla^2\Phi=4\pi G\rho. \tag{2.243}$$

Matching only the form of $g_{00}$ is insufficient if the source equation or coupling constant does not reduce correctly.

## 2.98 Radiative-limit test {#section-2-98}

For a massless tensor sector in the general-relativistic limit,

$$k^\mu k_\mu=0,
\qquad
N_{\mathrm{physical\ polarizations}}=2. \tag{2.244}$$

Any additional dispersion, mass, birefringence, or polarization must be derived and confronted with observation.

## 2.99 Stability test {#section-2-99}

For a linearized evolution $\dot u=\mathcal Au$, a positive energy estimate should take the form

$$E[u](t)
\le C e^{\alpha t}E[u](0) \tag{2.245}$$

on the declared interval and function space. If the energy is uniformly equivalent to the square of the chosen norm and this estimate holds for differences of solutions with uniform constants, it yields uniqueness and continuous dependence there. Existence needs a separate argument. A positive growth exponent still permits exponential growth. A spectral mode calculation alone does not prove nonlinear stability.

## 2.100 Observational residuals {#section-2-100}

For predicted observables $m_i(\vartheta)$, data $d_i$, and covariance $C$,

$$\chi^2(\vartheta)
=\big(d-m(\vartheta)\big)^{\mathsf T}
C^{-1}
\big(d-m(\vartheta)\big). \tag{2.246}$$

A proposed experiment becomes a validation only after data, calibration, uncertainties, and an acceptance criterion are supplied.

## 2.101 Likelihood and model comparison {#section-2-101}

ModelPrior gives the prior density of the parameters conditional on the chosen model.

For Gaussian residuals,

$$\mathcal L(d\mid\vartheta,\mathcal M)
\propto
\exp\!\left[-\frac12\chi^2(\vartheta)\right],
\qquad
Z_{\mathcal M}
=\int\mathcal L\,\mathrm{ModelPrior}(\vartheta\mid\mathcal M)\,d\vartheta. \tag{2.247}$$

Equation (2.247) assumes a Gaussian model and parameter-independent positive-definite covariance. If $C=C(\vartheta)$, retain the normalization $\mathcal L\propto[\det C(\vartheta)]^{-1/2}\exp[-\chi^2/2]$ as well as its derivatives. For evidence use a proper prior and the fully normalized likelihood on a common data space, with a finite integral. Even a parameter-independent factor must be kept if it varies across models. For example, at zero residual a one-dimensional Gaussian of twice the standard deviation has half the density.

## 2.102 Established constructions and remaining physical conditions {#section-2-102}

The native spin-two sector is adopted under the conditions in §1.42. The readable helicity laws follow from (1.131). The protected recurrence, sector-based Hilbert stress, exact metric-to-curvature reconstruction, unique smooth representation attachment and typed operation correspondence retain their separate hypotheses. Their stated domains remain essential. They do not determine arbitrary microscopic projectors, clocks, source fields or full native-image coverage.

A local kinetic or contraction condition is not a proof of global stability. Correction identities conditional on preserving the gravitational sector are not an all-orders loop calculation. A proposed ultraviolet completion is not by itself an evaluated physical pole and residue, horizon state count or evaporation information curve. Particular solutions still need their source and boundary data, calibration and independent observational tests.

## 2.103 Metric definition of stress-energy {#section-2-103}

For a matter action $S_{\mathrm m}[g,\psi]$, the Hilbert stress-energy tensor is

$$T_{\mu\nu}
=-\frac{2}{\sqrt{-g}}
\frac{\delta S_{\mathrm m}}{\delta g^{\mu\nu}}. \tag{2.248}$$

Equation (2.248) holds for the displayed sign convention. It ties stress-energy to metric response and prevents an energy-density label from standing in for a complete tensor.

These action conventions use $c=1$; physical action at $x^0=ct$ uses the factor in (1.362). Inserting physical $c$ in a gravitational equation also requires this source normalization.

## 2.104 Covariant balance {#section-2-104}

For diffeomorphism-invariant matter satisfying its field equations,

$$\nabla^\mu T_{\mu\nu}=0. \tag{2.249}$$

Equation (2.249) holds under the stated hypotheses. A proposed chromatic or phase sector must satisfy the same balance or explicitly state its exchange current with other sectors.

## 2.105 Observer decomposition {#section-2-105}

Relative to a unit timelike field $u^\mu$, define

$$\rho=T_{\mu\nu}u^\mu u^\nu,
\qquad
q_\alpha=-h_\alpha{}^\mu T_{\mu\nu}u^\nu,
\qquad
h_{\mu\nu}=g_{\mu\nu}+u_\mu u_\nu. \tag{2.250}$$

Energy density $\rho$, spatial energy flux $q_\alpha$, and the full tensor have different information content.

## 2.106 Pressure and anisotropic stress {#section-2-106}

The spatial stress decomposes as

$$T_{\mu\nu}
=\rho u_\mu u_\nu
+2u_{(\mu}q_{\nu)}
+p h_{\mu\nu}
+\pi_{\mu\nu}, \tag{2.251}$$

where $\pi_{\mu\nu}u^\nu=0$ and $\pi^\mu{}_{\mu}=0$. A scalar "field energy" does not determine pressure, flux, or anisotropic stress.

## 2.107 Scalar-field tensor {#section-2-107}

For a real scalar field with

$$\mathcal L_\phi
=-\frac12g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi
-V(\phi), \tag{2.252}$$

The stress tensor is

$$T^{(\phi)}_{\mu\nu}
=\partial_\mu\phi\partial_\nu\phi
-g_{\mu\nu}
\left(\frac12\partial_\alpha\phi\partial^\alpha\phi+V(\phi)\right). \tag{2.253}$$

They illustrate that a field definition, Lagrangian, and tensor output must be supplied together.

## 2.108 Gauge-field energy {#section-2-108}

For an electromagnetic-type field strength $F_{\mu\nu}$,

$$T^{(F)}_{\mu\nu}
=F_{\mu\alpha}F_\nu{}^\alpha
-\frac14g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}. \tag{2.254}$$

A "chromatic field" cannot inherit this tensor solely by analogy; its representation, curvature, action, and normalization must be recovered or defined.

## 2.109 Phase-field sector {#section-2-109}

For a phase variable $\theta$, a generic effective action may be written

$$S_\theta
=\int_M
\left[-\frac{f^2}{2}
g^{\mu\nu}\partial_\mu\theta\partial_\nu\theta
-U(\theta)\right]
\sqrt{-g}\,d^4x. \tag{2.255}$$

Equation (2.255) is an effective-field schema. The recovered metadata do not fix $f$, $U$, or the physical domain of $\theta$.

The operative native phase action is $\mathcal L_\tau=-\beta(\partial\tau)^2/2-W_\tau$, with $W_\tau=\zeta V$. The displayed Module 4 action selects $\zeta=1/2$; the separately supplied $-V$ branch selects $\zeta=1$. Its stress is (1.378), and its coupled evolution uses equations (2.29)--(2.33). The old reduced printed equations are superseded for this action, rather than retained as an unresolved operative alternative. Neither branch changes the authorized chromatic plus sign.

## 2.110 Multi-component chromatic field {#section-2-110}

The field $\boldsymbol\chi=\mathrm{ChromField}$ has seven components $\mathrm{ChromField}_a$. For the symmetric field-space metric $\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)$ and potential $U$, the isolated density $\mathcal L_\chi=\mathrm{ChromLag}$ of (2.24) is

$$\mathcal L_\chi=-\frac12\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)g^{\mu\nu}\partial_\mu\mathrm{ChromField}_a\partial_\nu\mathrm{ChromField}_b-U(\boldsymbol\chi). \tag{2.256}$$

This supersedes the historical unspecified covariant-derivative model. No gauge connection is added from the name chromatic. The field-space metric and potential are inputs of each numerical instance.

## 2.111 Chromatic stress-energy output {#section-2-111}

Keep $\boldsymbol\chi$ fixed. Assume $\mathrm{ChromMetric}^{ab}(\boldsymbol\chi)$ and $U(\boldsymbol\chi)$ are independent of the spacetime metric. The $\chi$ on $S_\chi$ and $T^{(\chi)}_{\mu\nu}$ labels this sector. Varying the determinant and kinetic contraction gives

$$\delta S_\chi=-\tfrac12\int\sqrt{-g}\,[\mathrm{ChromMetric}^{ab}\partial_\mu\mathrm{ChromField}_a\partial_\nu\mathrm{ChromField}_b+g_{\mu\nu}\mathrm{ChromLag}]\delta g^{\mu\nu}\,d^4x. \tag{2.257}$$

Therefore the authorized current source is

$$T^{(\chi)}_{\mu\nu}=\mathrm{ChromMetric}^{ab}\partial_\mu\mathrm{ChromField}_a\partial_\nu\mathrm{ChromField}_b+g_{\mu\nu}\mathrm{ChromLag}. \tag{2.258}$$

The plus sign supersedes the historical minus sign. On a homogeneous background it yields $\rho_\chi=\frac12\mathrm{ChromMetric}^{ab}\dot{\mathrm{ChromField}}_a\dot{\mathrm{ChromField}}_b+U$ and $p_\chi=\frac12\mathrm{ChromMetric}^{ab}\dot{\mathrm{ChromField}}_a\dot{\mathrm{ChromField}}_b-U$. Positive-semidefinite $\mathrm{ChromMetric}$ implies the null-energy inequality for this isolated minimally coupled sector; it does not certify every interacting sector.



<!-- ATLAS-BEGIN AERA-V02-0078 -->
<figure class="atlas-figure" id="figure-2-41" data-atlas-id="AERA-V02-0078">
<img src="../assets/derived/4c68dd4af5c7f2833c378e3832ff466319a20ef80d5d45167e43a4473d808c0e.svg" style="width:100%" alt="Scalar kinetic and potential terms give different pressures" />
<figcaption><strong>Figure 2.41. Scalar kinetic and potential terms give different pressures.</strong> For the ordinary minimally coupled scalar, the supplied Lagrangian −½(grad φ)²-V gives the Hilbert tensor in equation 2.253. The operative phase action is separately L<sub>τ</sub>=-β(grad τ)²/2-W<sub>τ</sub> with W<sub>τ</sub>=ζ V, retaining ζ=1/2 for the displayed Module 4 branch and ζ=1 for its separately supplied branch. The seven-component chromatic action uses its own symmetric field-space G and potential U; no gauge connection is inferred from its name. Its authorized tensor contains +g<sub>μν</sub> L<sub>χ</sub>. On a homogeneous background, K=½ G<sub>ab</sub> $\dot\chi^a\dot\chi^b$ yields ρ=K+U and p=K-U. The left plot fixes U=1 while varying K. The right declared fixture uses diagonal G=(1,0.8,1.2,0.7,1.1,0.9,1.3) and velocities (0.8,0.5,0.3,-0.4,0.2,-0.6,0.1), showing all seven kinetic contributions. These are algebraic evaluations at a field state, not dynamical solutions. Positive G establishes the isolated minimally coupled sector&#x27;s null contraction, not stability or every interacting sector. <span class="figure-conditions">Conditions: Homogeneous scalar evaluation; U=1 for the left graph; Seven positive diagonal G entries and seven velocities explicitly declared; no six-basin assignment; Actual phase branches retained; isolated tensor is distinct from complete mixed action.</span> <span class="figure-status">Calculated action-compatible scalar examples.</span> <a class="figure-section" href="#section-2-111">§2.111</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0078 -->

## 2.112 Sector composition {#section-2-112}

For interacting sectors, a bookkeeping decomposition is

$$T_{\mu\nu}^{\mathrm{tot}}
=T_{\mu\nu}^{(\mathrm m)}
+T_{\mu\nu}^{(\theta)}
+T_{\mu\nu}^{(\mathrm{chr})}
+T_{\mu\nu}^{(\mathrm{int})}. \tag{2.259}$$

Equation (2.259) includes the interaction tensor (1.379) once. In the present native scalar sector it is the definite decomposition $T^s=T^\tau+T^\chi+T^{\mathrm{mix}}$, not an unspecified source label. Its complete divergence is (2.33). Further ER or matter terms must be separately supplied and varied; they are not inferred from the metric ansatz.

## 2.113 Exchange currents {#section-2-113}

A consistent exchange among sectors has the form

$$\nabla^\mu T^{(A)}_{\mu\nu}=Q^{(A)}_\nu,\qquad
 \sum_A Q^{(A)}_\nu=0.$$

The same relation is displayed in equation (2.133).

It makes "contribution" and "output" quantitative only after the exchange currents are defined.

## 2.114 Projected stress-energy {#section-2-114}

Given a linear projector $P$ on tensor fields, a projected sector may be typed as

$$T^{\mathrm{proj}}=P[T],
\qquad
P^2=P. \tag{2.260}$$

Equation (2.260) is a projector schema. The native projector's domain, image, kernel, and covariance remain required.

## 2.115 Renormalized expectation value {#section-2-115}

In semiclassical gravity, the source may be a renormalized expectation value,

$$G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{8\pi G}{c^4}
\langle T_{\mu\nu}\rangle_{\mathrm{ren}}. \tag{2.261}$$

A renormalization prescription and state dependence are still indispensable.

## 2.116 Mote configuration and Hilbert spaces {#section-2-116}

For a finite mote configuration set $\mathrm{MoteSet}$, a generic Hilbert space is

$$\mathcal H_{\mathrm{MoteSet}}
=\ell^2(\mathrm{MoteSet}),
\qquad
\langle\psi,\varphi\rangle
=\sum_{\omega\in\mathrm{MoteSet}}
\overline{\psi(\omega)}\varphi(\omega). \tag{2.262}$$

Equation (2.262) is a generic configuration-space construction. The actual local native mote space is the preserved $\mathbb C^2$ of equations (1.3)--(1.8); it is not replaced by an unspecified ensemble space. A multi-site configuration model still requires its own $\mathrm{MoteSet}$, inner product and admissibility rules.

## 2.117 Mote closure and admissibility {#section-2-117}

MoteStates collects the states satisfying every closure constraint.

If $C_a$ are closure constraints, the admissible state space is

$$\mathrm{MoteStates}
=\{\psi\in\mathcal H_{\mathrm{MoteSet}}:
\widehat C_a\psi=0\ \text{for all }a\}. \tag{2.263}$$

Equation (2.263) is a constraint schema.

## 2.118 Typed field-to-gravity contract {#section-2-118}

FieldState supplies the state argument of the gravity contract, distinct from the field and its action.

The disciplined chain is

$$(\mathcal F,S,\mathrm{FieldState})
\longmapsto
T_{\mu\nu}
\longmapsto
\big(\rho,q_\mu,p,\pi_{\mu\nu}\big)
\longmapsto
\mathrm{Geometry\,Response}. \tag{2.264}$$

It separates field content, action, state, stress tensor, observer decomposition, and gravitational response.

## 2.119 Scalar stress and projected sources {#section-2-119}

The variations in §2.10 fix the stress of the specified phase and chromatic action. Dropping a mixed term generally changes the metric variation and its divergence. The local mote Hilbert space specifies where states live. To use a projected or renormalized expectation as an additional source one must also give the operator, state, projection and prescription for that expectation. A separate ER action likewise contributes its own variation.

## 2.120 Local energy-momentum conservation {#section-2-120}

For a closed covariant matter system,

$$\nabla_\mu T^{\mu\nu}=0. \tag{2.265}$$

Equation (2.265) applies on shell to the complete source, not independently to every interacting summand. For the supplied phase--chromatic action, (2.33) gives its exact off-shell divergence and (2.29–2.32) its operative residuals. With additional sectors, only their mutually consistent full equations justify total conservation. This does not manufacture a many-mote Hamiltonian or a continuum source map from the local creation operator.

## 2.121 Observer energy current {#section-2-121}

Given a time-flow vector $\xi^\nu$, define the current

$$J^\mu_{(\xi)}=T^{\mu}{}_{\nu}\xi^\nu. \tag{2.266}$$

Its divergence vanishes when $T^{\mu\nu}$ is conserved and $\xi$ is an appropriate symmetry generator.

For symmetric conserved stress, $\nabla_\mu J^\mu_{(\xi)}=T^{\mu\nu}\nabla_{(\mu}\xi_{\nu)}$. A Killing flow makes this vanish; a general time flow does not. The directed boundary element in (2.267) includes the Lorentzian orientation/sign for each component.



<!-- ATLAS-BEGIN AERA-V02-0089 -->
<figure class="atlas-figure" id="figure-2-42" data-atlas-id="AERA-V02-0089">
<img src="../assets/derived/f1c42f969fad932ad7f04c7ba3d457bf9a299ec5b80bcaf632ce7bf01439eea4.svg" style="width:100%" alt="Conserved stress does not conserve every chosen current" />
<figcaption><strong>Figure 2.42. Conserved stress does not conserve every chosen current.</strong> In a flat chart with signature $(-,+,+,+)$ take constant diagonal stress with $T^{00}=\rho=1.4$. Compare the time flows $\xi=\partial_t$ and $\xi=t\,\partial_t$. Lowering the index on the flow in $J^\mu=T^{\mu\nu}\xi_\nu$ gives $J^0=-\rho$ and $J^0=-\rho t$, respectively. The first current has zero divergence. The second has divergence $-\rho$ despite conservation of the stress tensor. This exact example illustrates the symmetry requirement in (2.266). Region balance retains the directed boundary orientation. <span class="figure-conditions">The two illustrative flows use $c=1$ and the same constant stress.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-121">§2.121</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0089 -->

## 2.122 Regional balance law {#section-2-122}

For a spacetime region $\mathcal V$, the divergence theorem gives

$$\int_{\mathcal V}\nabla_\mu J^\mu\,dV
=\int_{\partial\mathcal V}J^\mu n_\mu\,d\Sigma. \tag{2.267}$$

Change inside a region and transport across its boundary are complementary parts of one balance statement.

## 2.123 Continuity equation {#section-2-123}

In a nonrelativistic decomposition,

$$\partial_t\rho_E+\nabla\cdot\mathbf j_E=s_E. \tag{2.268}$$

The source $s_E$ vanishes for a closed local energy sector; nonzero $s_E$ must be matched by exchange with another sector.

## 2.124 Lattice continuity {#section-2-124}

On a mote lattice with site energies $E_s$ and directed currents $j_{s\to t}$, a discrete balance is

$$\frac{dE_s}{dt}
+\sum_{t\sim s}j_{s\to t}
=s_s. \tag{2.269}$$

The balance law has an exact finite-region consequence when the current represents antisymmetric transfer. Let $S$ be a finite set of sites, assume that every site in $S$ has finitely many incident neighbors or that all its incident current sums converge absolutely, and suppose $j_{s\to t}=-j_{t\to s}$ on every internal neighbor pair. Sum (2.269) over $s\in S$. Each internal edge appears twice with opposite signs, giving



$$
\frac{d}{dt}\sum_{s\in S}E_s
=\sum_{s\in S}s_s-\sum_{\substack{s\in S,\ t\notin S\\t\sim s}}j_{s\to t}. \tag{2.269a}
$$



Thus a closed finite region with zero sources conserves its total assigned energy. The proof is cancellation of internal transfers, not a choice of a current law. If the lattice is infinite, passing to an infinite total additionally needs convergence and control of boundary flux; no such passage is automatic. A native application must still provide its adjacency, energies, antisymmetric transfer rule and relation to the evolution parameter. In particular, this result does not manufacture an absolute energy scale or an ER transport dynamics.

## 2.125 Antisymmetric transport {#section-2-125}

If internal transport obeys

$$j_{s\to t}=-j_{t\to s}, \tag{2.270}$$

Then summing (2.269) over a closed finite lattice cancels internal flows. Boundary edges and sources remain visible.

## 2.126 Global lattice energy {#section-2-126}

Define

$$E_{\mathrm{lat}}=\sum_sE_s. \tag{2.271}$$

For a closed lattice with a finite site set or an absolutely convergent balance permitting termwise differentiation and pairwise cancellation, with antisymmetric internal currents and $s_s=0$, $dE_{\mathrm{lat}}/dt=0$.



<!-- ATLAS-BEGIN AERA-V02-0090 -->
<figure class="atlas-figure" id="figure-2-43" data-atlas-id="AERA-V02-0090">
<img src="../assets/derived/dc77ddfc2c0fd21abcae44f0528fc0e973340bda11d6096aec678bc42f96c692.svg" style="width:100%" alt="Internal transfer cancels in the complete balance" />
<figcaption><strong>Figure 2.43. Internal transfer cancels in the complete balance.</strong> A declared nine-site square graph carries antisymmetric internal currents. Each node rate is minus its outgoing net flux, and summing all nine rates gives zero. The arrows, colors and bars show this cancellation quantitatively. The graph, energies and currents are illustrative inputs rather than an inferred native many-mote transport law. Boundary edges or genuine source terms would remain in the total balance. <span class="figure-conditions">Conditions: Closed finite 3x3 graph; specified directed currents; zero external source; no calibrated transport coefficient.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-126">§2.126</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0090 -->

## 2.127 Mote Hilbert space {#section-2-127}

Let $\mathcal H_{\mathrm{mote}}$ be a Hilbert space with normalized state $|\Psi\rangle$,

$$\langle\Psi|\Psi\rangle=1. \tag{2.272}$$

The representation title "Definition 14.1 --- Mote Hilbert Space" and one definition unit are recovered, but the exact native inner product and basis remain authoritative.

## 2.128 Creation and annihilation operators {#section-2-128}

For a bosonic mode as a generic comparison,

$$[a_s,a_t^\dagger]=\delta_{st},
\qquad
[a_s,a_t]=[a_s^\dagger,a_t^\dagger]=0. \tag{2.273}$$

No bosonic, fermionic, or other native algebra is inferred without exact evidence.

The native local operators have instead the domains and partial-isometry identities of equations (1.3)--(1.8): $\mathrm{MoteAnnih}^\dagger \mathrm{MoteAnnih}=P_s$ on the full mote space and $\mathrm{MoteAnnih}\,\mathrm{MoteAnnih}^\dagger=I_{\mathrm{vac}}$. They are not the bosonic operators above. The quotient in (2.275) requires a nonzero created vector in the Hamiltonian domain. Native local creation is defined; a multi-mote Hamiltonian and continuum transport are separate constructions. In particular, the supplied White-State Core expression $\mathrm{MoteAnnih}^\dagger C_k(\mathfrak I_k)$ has a domain mismatch because the output of $C_k$ is a mote ket. A proposed vacuum--mote rank-one coupling resolves its algebraic typing but has not established native dynamical correspondence.

## 2.129 Number operator {#section-2-129}

In that comparison model,

$$N=\sum_s a_s^\dagger a_s. \tag{2.274}$$

For a creation operator to raise the number by one on each number eigenstate it does not annihilate, its commutator on the invariant span of number eigenstates must obey $[N,a_s^\dagger]=a_s^\dagger$.

## 2.130 Energy cost of creation {#section-2-130}

For Hamiltonian $H$, the energy change induced in a normalized state is

$$\Delta E_s
=\frac{\langle\Psi|a_s H a_s^\dagger|\Psi\rangle}
{\langle\Psi|a_s a_s^\dagger|\Psi\rangle}
-\langle\Psi|H|\Psi\rangle. \tag{2.275}$$

For a self-adjoint $H$, take a unit input $\Psi\in D(H)\cap D(a_s^\dagger)$ and require $v=a_s^\dagger\Psi\in D(H)$ with $v\ne0$. The displayed numerator is the quadratic expression $\langle v,Hv\rangle$; an operator-product reading additionally requires the domains of the written composition. The prepared state is $v/\|v\|$, so substituting it into the expectation of $H$ gives the first fraction and subtracting the initial expectation proves (2.275). If $v=0$, no normalized created state and no such quotient exist. This proves the conditional expectation identity without supplying a native creation Hamiltonian or energy calibration.



<!-- ATLAS-BEGIN AERA-V02-0093 -->
<figure class="atlas-figure" id="figure-2-44" data-atlas-id="AERA-V02-0093">
<img src="../assets/derived/d91fcb5dd63fc1a28f0372e7beb9d8f3f69dacc3697f842dba07e3bb734616cc.svg" style="width:100%" alt="A creation energy needs a state and a Hamiltonian" />
<figcaption><strong>Figure 2.44. A creation energy needs a state and a Hamiltonian.</strong> The conventional bosonic ladder has creation amplitude √(n+1) and H=ℏ ω(N+1/2). The initial superposition √(0.7)|0⟩+√(0.3)|2⟩ is reweighted by normalized creation, yielding probabilities 0.4375 at level 1 and 0.5625 at level 3. Its expected energy change is 1.525 ℏ ω; a number eigenstate would instead change by ℏ ω. Thus the conditional source expression requires both the state and Hamiltonian and is not a native creation-energy value. The native maps retain MoteAnnih†MoteAnnih = MoteProj (the symmetric projector P<sub>s</sub> on the mote space) and GG† = I<sub>vac</sub>. In the second product G denotes MoteAnnih. This order gives the identity on the vacuum space. The two products describe the native maps separately from the bosonic commutator. <span class="figure-conditions">Conditions: Conventional infinite oscillator; displayed occupied levels only, not a truncated CCR claim; declared superposition; ℏ ω units.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-130">§2.130</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0093 -->

## 2.131 Creation event as a transition {#section-2-131}

CreateSpace denotes the space at grade N in the proposed creation model.

A creation event can be typed abstractly as

$$\mathfrak C_s:
\mathrm{CreateSpace}_N\longrightarrow\mathrm{CreateSpace}_{N+1}. \tag{2.276}$$

Equation (2.276) is a graded-space schema. The title "Definition 11.2 --- Mote Creation Event" and one definition unit are recovered, but the native map and admissibility conditions are not invented.

## 2.132 Matter identity {#section-2-132}

A mote definition and a creation operator answer different questions:

$$\mathrm{Object\,Type}(m)
\quad\text{versus}\quad
\mathfrak C_s(|\Psi\rangle). \tag{2.277}$$

Equation (2.277) is a type distinction. The title "Definition 12.1 --- Mote" and its definition unit do not specify how creation proceeds.

## 2.133 Unitary transport {#section-2-133}

For a closed quantum system,

$$i\hbar\frac{d}{dt}|\Psi(t)\rangle
=H|\Psi(t)\rangle,
\qquad H=H^\dagger. \tag{2.278}$$

If $H$ is time independent, $\langle H\rangle$ is conserved under this evolution.

## 2.134 Exchange between matter and field sectors {#section-2-134}

For two coupled subsystems forming a conserved total, with the interaction stress included once in the split,

$$\nabla_\mu T^{\mu\nu}_{\mathrm{mote}}=Q^\nu,
\qquad
\nabla_\mu T^{\mu\nu}_{\mathrm{field}}=-Q^\nu. \tag{2.279}$$

Local mote energy may change while total stress-energy remains conserved; the exchange current must be derived, not assumed.



<!-- ATLAS-BEGIN AERA-V02-0098 -->
<figure class="atlas-figure" id="figure-2-45" data-atlas-id="AERA-V02-0098">
<img src="../assets/derived/e393fa2b2864c84ede9040d4d63b4debd6b924d6336def904e531c3fcac7c09e.svg" style="width:100%" alt="Unitary exchange keeps the total balance" />
<figcaption><strong>Figure 2.45. Unitary exchange keeps the total balance.</strong> The declared Hermitian Hamiltonian H=I+0.3 σ<sub>x</sub> acts in the one-excitation sector spanned by |10⟩ and |01⟩, starting in |10⟩. Unitary evolution transfers local excitation as cos²(Jt/ℏ) and sin²(Jt/ℏ), with opposite local rates and constant total energy. The Bloch sphere is the state-space representation of this two-state sector. This conventional finite comparison illustrates a specified exchange; it is not a derivation of native many-mote dynamics or of the covariant exchange current. <span class="figure-conditions">Conditions: Closed finite Hermitian Hamiltonian; one excitation; J=0.3; no calibrated native transport.</span> <span class="figure-status">Calculated declared example.</span> <a class="figure-section" href="#section-2-134">§2.134</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0098 -->

## 2.135 Typed conservation-and-transport contract {#section-2-135}

The mote Hamiltonian MoteEnergy specifies the energy operator separately from the state space and transport data.

The disciplined chain is

$$(\mathcal H_{\mathrm{mote}},\mathrm{MoteEnergy},\mathfrak C)
\longmapsto
T^{\mu\nu}_{\mathrm{mote}}
\longmapsto
J_E^\mu
\longmapsto
\big(\mathrm{local\ balance},\mathrm{boundary\ flux}\big). \tag{2.280}$$

It separates state space, dynamics, creation, stress-energy, current, and transport.

## 2.136 Balance with exchange and boundary flux {#section-2-136}

The scalar identity gives conservation on shell for the full scalar stress. In a transport balance, each internal flux appears once as an outflow and once as an inflow with opposite signs, so summation cancels these terms. Boundary fluxes and any net creation terms remain. An exchange cancels only when both partners enter with equal and opposite rates. The local mote space and creation and annihilation algebra by themselves specify neither a many-mote Hamiltonian nor these currents. A transport model supplies adjacency, site energies, exchange laws and boundary data before a continuum stress is inferred.

## 2.137 Coupling as a typed map {#section-2-137}

For state spaces $X$ and $Y$, a deterministic coupling defined on every input pair must specify a map

$$\mathcal C:X\times Y\longrightarrow Z. \tag{2.281}$$

Equation (2.281) is a typing schema. The construction universal coupling does not become an identity until the domain, codomain, and equivalence notion in $Z$ are declared.



<!-- ATLAS-BEGIN AERA-V02-0101 -->
<figure class="atlas-figure" id="figure-2-46" data-atlas-id="AERA-V02-0101">
<img src="../assets/derived/b49ed5b9d6e543477334c044f11364e16283d1442176d82240efb5ea50f02b72.svg" style="width:100%" alt="Coupling needs a typed operation" />
<figcaption><strong>Figure 2.46. Coupling needs a typed operation.</strong> The left example is C:R³×R³→R³, C(x,y)=x×y, with x=(1,0.25,0) and y=(0,0.9,0.45). It is equivariant under proper rotations and antisymmetric under exchange. Its invariant rule is |C|²=|x|²|y|²−(x·y)². It is generally nonassociative: later binary composition must carry the extra argument and its common codomain. The right example uses C₁=Rot(0.65), C₂=0.8 Rot(−0.65), both on R², so the cycle closes in type while its return is 0.8I. These examples expose the distinct obligations of the source coupling schemas; they do not identify a native universal coupling. <span class="figure-conditions">Conditions: Euclidean finite-dimensional carriers and proper rotations only; Numbers and maps selected solely for illustration; The complete domain is stated for each map; cycles and binary couplings are separate examples.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-137">§2.137</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0101 -->

## 2.138 Uncoupled and interacting dynamics {#section-2-138}

For two quantum subsystems, a standard decomposition is

$$H
=H_X\otimes I_Y
+I_X\otimes H_Y
+H_{\mathrm{int}}. \tag{2.282}$$

Coupling resides in $H_{\mathrm{int}}$; a product state space alone does not establish interaction.



<!-- ATLAS-BEGIN AERA-V02-0102 -->
<figure class="atlas-figure" id="figure-2-47" data-atlas-id="AERA-V02-0102">
<img src="../assets/derived/6d38cc3751c8e331d8109a38cb636642cadd934c7dd73289a350a01db4d9eb98.svg" style="width:100%" alt="The interaction 0.8 σ_z ⊗ σ_z changes the purity of a subsystem from 1 to 1/2 and back while all four basis populations remain 1/4." />
<figcaption><strong>Figure 2.47. Product space alone does not couple states.</strong> The declared two-qubit interaction $H=g\,\sigma_z\otimes\sigma_z$ with g=0.8 and ℏ=1 acts on the entire $\mathbb{C}^4$, starting from |+⟩⊗|+⟩. Its coefficients are $a_{00}=a_{11}=e^{-igt}/2$ and $a_{01}=a_{10}=e^{igt}/2$. All four basis probabilities remain 1/4, but the coefficient matrix generally has rank two. The first subsystem has purity Trρ₁²=1−½sin²(2gt), reaching 1/2 at gt=π/4, while the total state remains pure and normalized under unitary evolution. Thus the tensor-product carrier alone is distinct from an actual interaction and factorization is distinct from basis population. In this finite-dimensional example Hermiticity gives self-adjointness; the source unbounded case still requires equal adjoint domains and boundary conditions. <span class="figure-conditions">Conditions: The entire $\mathbb{C}^4$ is the operator domain; The input |+⟩=(|0⟩+|1⟩)/√2 is explicitly declared; No native mote algebra, entanglement mechanism or many-mote Hamiltonian is asserted.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-138">§2.138</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0102 -->

## 2.139 Bilinear interaction {#section-2-139}

A generic bilinear interaction can be written

$$H_{\mathrm{int}}
=g\sum_a A_a\otimes B_a. \tag{2.283}$$

The coupling constant $g$, operators, index set, domains, and self-adjointness conditions must be fixed in any native realization.

## 2.140 Dimensional consistency {#section-2-140}

Each term in the Hamiltonian must have energy dimension,

$$[g]\,[A_a]\,[B_a]=[E]. \tag{2.284}$$

A universal coupling cannot be dimensionally universal merely because one symbol $g$ is reused across sectors.

## 2.141 Coupled field equations {#section-2-141}

For fields $x$ and $y$ with action

$$S[x,y]=S_X[x]+S_Y[y]+S_{\mathrm{int}}[x,y], \tag{2.285}$$

The equations are

$$\frac{\delta S_X}{\delta x}
+\frac{\delta S_{\mathrm{int}}}{\delta x}=0,
\qquad
\frac{\delta S_Y}{\delta y}
+\frac{\delta S_{\mathrm{int}}}{\delta y}=0. \tag{2.286}$$

Mutual influence must appear in the variational derivatives, not only in a dependency graph.



<!-- ATLAS-BEGIN AERA-V02-0103 -->
<figure class="atlas-figure" id="figure-2-48" data-atlas-id="AERA-V02-0103">
<img src="../assets/derived/3fc64746583a4d1dfe308249a77e9c423fa6c8d4ca01144026e356676f54d1a7.svg" style="width:100%" alt="Interaction appears in both variations" />
<figcaption><strong>Figure 2.48. Interaction appears in both variations.</strong> A declared two-coordinate action S=∫[½(ẋ²+ẏ²)−U(x,y)]dt uses U=½x²+0.8y²+0.45xy. Its Euler–Lagrange equations contain a cross term in each sector with coefficient equal to the mixed second derivative of the potential, as required by the source variational schema. Surface height and color encode U. Solid contours and force arrows include the interaction; dashed contours omit it. This finite-dimensional example illustrates $S=\sum_a S_a+S_{\mathrm{int}}$ and does not select the native gravity–matter or phase–chromatic interaction action. <span class="figure-conditions">Conditions: Dimensionless illustrative oscillator variables; The potential Hessian is positive definite; The original field-space actions and gravitational constraints remain source-specific.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-141">§2.141</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0103 -->

## 2.142 Exchange and total conservation {#section-2-142}

If coupled sectors exchange a conserved quantity, then

$$\nabla_\mu J_X^\mu=Q,
\qquad
\nabla_\mu J_Y^\mu=-Q,
\qquad
\nabla_\mu(J_X^\mu+J_Y^\mu)=0. \tag{2.287}$$

A coupling current $Q$ must be derived from the interaction or stated as an additional law.

## 2.143 Identity under relabelling {#section-2-143}

If $f:X\to X'$, $g:Y\to Y'$, and $h:Z\to Z'$ are admissible representations, a representation-independent coupling should satisfy

$$h\circ\mathcal C_{X,Y}
=\mathcal C_{X',Y'}\circ(f\times g). \tag{2.288}$$

Equation (2.288) is a naturality condition. It is a candidate requirement for universality, not a recovered aera identity.

## 2.144 Associativity across three sectors {#section-2-144}

For composable couplings, coherence may require

$$\mathcal C\big(\mathcal C(x,y),z\big)
=\mathcal C\big(x,\mathcal C(y,z)\big). \tag{2.289}$$

Equation (2.289) is an associativity condition. It is meaningful only when both sides share a common codomain and typing.

## 2.145 Symmetry is optional {#section-2-145}

When the two ordered outputs are comparable in a common target, a coupling need not be commutative,

$$\mathcal C_{X,Y}(x,y)
\ne
\mathcal C_{Y,X}(y,x) \tag{2.290}$$

In general. Equation (2.290) is a warning. Ingress, egress, source, target, and directed couplings may carry irreducible orientation.

## 2.146 Threshold coupling {#section-2-146}

A thresholded effective interaction may have the form

$$g_{\mathrm{eff}}(r)
=g_0\,\Theta(r-r_c). \tag{2.291}$$

Equation (2.291) is an idealized schema.

## 2.147 Cycle coupling {#section-2-147}

For a cycle of spaces $X_1,\ldots,X_n$ and maps $C_i:X_i\to X_{i+1}$, closure requires

$$C_n\circ\cdots\circ C_2\circ C_1:X_1\longrightarrow X_1. \tag{2.292}$$

Closure of types does not prove stability or identity of the composed map.

## 2.148 Error correction through coupling {#section-2-148}

For an isometric encoding $V:\mathcal H_L\to\mathcal H_P$, noise $\mathcal N$, and recovery $\mathcal R$, exact correction satisfies

$$\mathcal R\circ\mathcal N\circ\mathcal V=\mathcal V,\qquad\mathcal V(\rho)=V\rho V^\dagger. \tag{2.293}$$

The source description Error Correction via Core Coupling does not specify a code space, noise channel, or recovery map.

## 2.149 Core-mote coupling {#section-2-149}

A generic coupling between a core variable $w$ and a mote variable $m$ may be typed as

$$\mathcal C_{WM}:W\times M\longrightarrow R_{WM}. \tag{2.294}$$

Its exact native object types and relation must control any substantive interpretation.

In the candidate Hamiltonian CoreMoteHam on the vacuum and mote sectors, MoteCouple weights the transition and its complex conjugate weights the adjoint transition. The self term CoreTerm must satisfy its own self-adjointness condition.

The current Core expression has a specific domain problem: $\mathrm{MoteAnnih}^\dagger$ maps vacuum to mote states, while $C_k(\mathfrak I_k)=|c_k\rangle$ is already a normalized mote ket. The investigated candidate on $\mathcal H_{\mathrm{vac}}\oplus\mathcal H_{\mathrm{mote}}$ is

$$A_k=|c_k\rangle\langle\mathrm{VacState}|,\quad A_k^\dagger=|\mathrm{VacState}\rangle\langle c_k|,\quad
\mathrm{CoreMoteHam}_{\mathrm{candidate}}=\sum_k(\mathrm{MoteCouple}_kA_k+\overline{\mathrm{MoteCouple}_k}A_k^\dagger)+\mathrm{CoreTerm}. \tag{2.295}$$

For a finite sum and self-adjoint $\mathrm{CoreTerm}$, adjunction proves Hermiticity. Normalization gives $\|A_k\|=1$, so $\sum_k|\mathrm{MoteCouple}_k|<\infty$ suffices for norm convergence of an infinite interaction sum. This does not establish native Core dynamics, nucleation or Time-Shell correspondence. The candidate remains proposed and the native $\mathrm{MoteAnnih},\mathrm{MoteAnnih}^\dagger$ and full mote space remain unchanged.

## 2.150 Coupling strength from response {#section-2-150}

For an observable $O$ and parameter $g$, linear response is measured by

$$\chi_{Og}
=\left.\frac{\partial\langle O\rangle}{\partial g}\right|_{g=0}. \tag{2.296}$$

A coupling becomes empirically meaningful only when its observables and response protocol are defined.

## 2.151 Universal identity criterion {#section-2-151}

A genuine universal coupling family $\{\mathcal C_{X,Y}\}$ must preserve declared structure,

$$\mathcal I_Z\big(\mathcal C_{X,Y}(x,y)\big)
=F\big(\mathcal I_X(x),\mathcal I_Y(y)\big), \tag{2.297}$$

for specified invariants $\mathcal I$ and rule $F$. Equation (2.297) is a structural requirement, not a recovered native equation.

## 2.152 Typed universal-coupling contract {#section-2-152}

The declaration CoupleSpec specifies which sectors couple and under which symmetry. Its final entries identify the invariants CouplingInv and the observables CouplingObs of that coupling.

The disciplined declaration is

$$\mathrm{CoupleSpec}
=\big(X,Y,Z,\mathcal C,S_{\mathrm{int}},g,
\mathrm{Sym},\mathrm{CouplingInv},\mathrm{CouplingObs}\big). \tag{2.298}$$

It records spaces, coupling map, interaction, constants, symmetries, invariants, and observables as distinct obligations.

## 2.153 Domain of the coupling criterion {#section-2-153}

In (2.298) the coupling acts on admitted pairs from the two input spaces and takes values in the specified output space. Its constants belong to the stated interaction. The test (2.297) compares the output invariant against the prescribed function of the input invariants on each such pair. This test alone says nothing about iterated coupling when the output is outside a required input space. Naturality, associativity and stability under repeated coupling each require a separate argument. Interpreting the White-State Core algebra as a physical coupling requires corresponding native dynamics and the stated symmetry and composition checks.

## 2.154 A map begins with its domain {#section-2-154}

A mathematical operation is specified by more than a formula,

$$F:X\longrightarrow Y,
\qquad
x\longmapsto F(x). \tag{2.299}$$

The same symbolic expression can define different objects on different domains or codomains.



<!-- ATLAS-BEGIN AERA-V02-0108 -->
<figure class="atlas-figure" id="figure-2-49" data-atlas-id="AERA-V02-0108">
<img src="../assets/derived/dcc7f628cc51f6b2d74b2b30b5a89e5733c16ccd4756a2c89970a747654678f1.svg" style="width:100%" alt="Admissible inputs determine the image" />
<figcaption><strong>Figure 2.49. Admissible inputs determine the image.</strong> The declared map C(x,y)=(s,p)=(x+y,xy) acts only on D={x≥0,y≥0,x+y≤1}. Compatibility restricts the product [0,1]×[0,1]. The exact image is 0≤s≤1 and 0≤p≤s²/4: solving r²−sr+p=0 recovers an unordered nonnegative pair. The marked pairs (0.2,0.6) and (0.6,0.2) have the same image. This demonstrates restriction, partial definition, compatibility, existence and image membership. All quantities are dimensionless, so the sum and product have explicitly compatible declared units. <span class="figure-conditions">Conditions: This is an illustrative finite-dimensional map, not the native metric inverse; An input outside D is not assigned an output by the declared partial map; The target rectangle contains values that are not in the image.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-154">§2.154</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0108 -->

## 2.155 Admissible input subset {#section-2-155}

If only some elements of $X$ satisfy the theory's requirements, define

$$X_{\mathrm{adm}}
=\{x\in X:C_a(x)=0,\ I_b(x)\ge0\}. \tag{2.300}$$

Equality constraints and inequality constraints must be recorded separately and checked before applying a coupling map.

## 2.156 Partial maps {#section-2-156}

A map undefined on part of $X$ is properly written

$$F:X\rightharpoonup Y,
\qquad
\operatorname{dom}(F)\subseteq X. \tag{2.301}$$

Writing a total arrow where only a partial construction exists hides a substantive admissibility condition.

## 2.157 Regularity domain {#section-2-157}

For a differential operator of order $k$, a typical domain is a Sobolev space,

$$D(L)\subseteq H^k(\Omega),
\qquad
L:D(L)\longrightarrow L^2(\Omega). \tag{2.302}$$

Pointwise formulas do not guarantee that derivatives, boundary traces, or integrals exist.

## 2.158 Boundary conditions {#section-2-158}

For a boundary operator $B$, the admissible operator domain may be

$$D_B(L)
=\{u\in H^k(\Omega):Bu|_{\partial\Omega}=0\}. \tag{2.303}$$

Boundary conditions are part of the operator definition and can change its spectrum, kernel, and evolution.



<!-- ATLAS-BEGIN AERA-V02-0111 -->
<figure class="atlas-figure" id="figure-2-50" data-atlas-id="AERA-V02-0111">
<img src="../assets/derived/c323f2ae08ca62120dc38978aaa2e9c90e931119286ae5d926d5127ec10fff62.svg" style="width:100%" alt="The domain is part of the operator" />
<figcaption><strong>Figure 2.50. The domain is part of the operator.</strong> For N eₙ=n eₙ on ℓ²(N), ψₙ=n⁻ᵖ is in ℓ² precisely when p&gt;½, in D(N) when p&gt;3/2 and in D(N²) when p&gt;5/2. The open circles indicate strict thresholds. The unit vectors satisfy ||Neₙ||=n, proving unboundedness. Separately, the formal differential operator −d²/dx² on [0,1] has Dirichlet first eigenvalue π² and Neumann zero eigenvalue; the two boundary conditions therefore define different operators. Composition domains require the intermediate image to lie in the next domain. <span class="figure-conditions">Conditions: Usual ℓ² inner product and maximal diagonal domain for N; H² interval domains with Dirichlet or Neumann boundary traces; The coordinate and spectra are dimensionless; no native operator spectrum is assigned.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-158">§2.158</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0111 -->

## 2.159 Initial data constraints {#section-2-159}

For an evolution equation $\partial_tu=\mathcal E[u]$, initial data must lie in a declared constraint surface,

$$u(0)=u_0\in\mathcal C,
\qquad
\mathcal C=\{u:C[u]=0\}. \tag{2.304}$$

A consistent evolution must also preserve $\mathcal C$.



<!-- ATLAS-BEGIN AERA-V02-0112 -->
<figure class="atlas-figure" id="figure-2-51" data-atlas-id="AERA-V02-0112">
<img src="../assets/derived/96d5413a5b831feb57e58e528114f0151b51778a1883dcda13ade473c4952859.svg" style="width:100%" alt="Evolution can preserve a constraint" />
<figcaption><strong>Figure 2.51. Evolution can preserve a constraint.</strong> The declared planar flow ż=Jz−0.3C(z)z with J(x,y)=(−y,x) and C=x²+y²−1 satisfies Ċ=−0.6(C+1)C exactly. Thus C(0)=0 remains zero by uniqueness. The plotted radii obey r²(t)=[1+(r₀⁻²−1)e⁻⁰·⁶ᵗ]⁻¹ for r₀=0.6,1,1.4. The nonzero residual curves are comparison trajectories, not admissible initial data when C=0 is imposed. <span class="figure-conditions">Conditions: Finite smooth flow on R²; Dimensionless time, coordinates and radius; This example illustrates the source propagation schema rather than a native ADM solution.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-159">§2.159</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0112 -->

## 2.160 Constraint propagation {#section-2-160}

If

$$\frac{d}{dt}C[u(t)]
=A[u(t)]\,C[u(t)], \tag{2.305}$$

Then $C[u(0)]=0$ implies $C[u(t)]=0$ where uniqueness holds. Equation (2.305) is a constraint-propagation schema.

## 2.161 Dimensional admissibility {#section-2-161}

A proposed relation

$$Q=F(Q_1,\ldots,Q_n) \tag{2.306}$$

is dimensionally admissible only if every additive term has the same dimension as $Q$. Equation (2.306) is a unit-consistency requirement.

## 2.162 Product inputs {#section-2-162}

When each pair of individually admissible inputs is compatible, the coupling may be defined on the full product,

$$\mathcal C:X_{\mathrm{adm}}\times Y_{\mathrm{adm}}
\longrightarrow Z, \tag{2.307}$$

Individual admissibility may be insufficient: compatibility constraints can select a smaller subset of the product.

## 2.163 Compatibility locus {#section-2-163}

The compatible pairs are

$$\Gamma_{XY}
=\{(x,y)\in X_{\mathrm{adm}}\times Y_{\mathrm{adm}}:
K(x,y)=0\}. \tag{2.308}$$

The true coupling domain is $\Gamma_{XY}$, not automatically the full Cartesian product.

## 2.164 Symmetry reduction {#section-2-164}

If a group $G$ acts on $X_{\mathrm{adm}}$, physical inputs may be equivalence classes,

$$\mathcal X_{\mathrm{phys}}
=X_{\mathrm{adm}}/G. \tag{2.309}$$

A coupling must either be defined on the quotient or shown to be invariant along group orbits.



<!-- ATLAS-BEGIN AERA-V02-0116 -->
<figure class="atlas-figure" id="figure-2-52" data-atlas-id="AERA-V02-0116">
<img src="../assets/derived/9bc2fd903ac1eddbc0363ae3657f811e45f0517c97f71b7f3a4c53adccb45dd4.svg" style="width:100%" alt="A symmetry orbit keeps one invariant" />
<figcaption><strong>Figure 2.52. A symmetry orbit keeps one invariant.</strong> SO(2) acts on X=R² by rotations. The quotient is labelled by r²=xᵀx, so an invariant scalar map is constant along every circle. The invertible declared C=diag(1.6,0.65) sends circles to ellipses, with representation UY(θ)=C R(θ)C⁻¹ and invariant IY(y)=yᵀC⁻ᵀC⁻¹y. The exact intertwining relation C R=UY C preserves the quotient value. UY need not be orthogonal in the Euclidean target norm; it preserves the displayed weighted form. <span class="figure-conditions">Conditions: Real finite-dimensional carriers; Three sample radii 0.45,0.8,1.1; This is a declared symmetry example, not a universal native gauge quotient.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-164">§2.164</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0116 -->

## 2.165 Gauge invariance of a map {#section-2-165}

For $g\in G$, descent to the quotient requires

$$F(g\cdot x)=F(x) \tag{2.310}$$

for an unquotiented target. With a target quotient it suffices that transformed outputs belong to the same target class, as in (2.173).

## 2.166 Operator-domain discipline {#section-2-166}

For unbounded operators $A$ and $B$, the composition has domain

$$D(AB)
=\{x\in D(B):Bx\in D(A)\}. \tag{2.311}$$

Symbolic juxtaposition does not prove that the composition exists on every state.

## 2.167 Self-adjoint admissibility {#section-2-167}

For quantum evolution generated by $H$, one requires

$$H=H^\dagger,
\qquad
D(H)=D(H^\dagger). \tag{2.312}$$

Formal symmetry on a test domain is not by itself self-adjointness.

## 2.168 Positivity and stability {#section-2-168}

An admissible energy functional may be required to satisfy

$$E[x]\ge E_0
\qquad
\text{for all }x\in X_{\mathrm{adm}}. \tag{2.313}$$

Boundedness, local stability, and dynamical stability remain distinct tests.

## 2.169 Existence and image {#section-2-169}

Even when $x$ is admissible, a target claim requires

$$F(x)\in Y_{\mathrm{target}}
\subseteq Y. \tag{2.314}$$

One must prove both existence of $F(x)$ and membership in the asserted target class.

## 2.170 Typed admissibility contract {#section-2-170}

The disciplined sequence is

$$X
\xrightarrow{\ \mathrm{constraints}\ }
X_{\mathrm{adm}}
\xrightarrow{\ /G\ }
\mathcal X_{\mathrm{phys}}
\xrightarrow{\ F\ }
Y_{\mathrm{target}}. \tag{2.315}$$

It separates raw inputs, constrained inputs, symmetry classes, the map, and its claimed image.

The first arrow denotes restriction to an admitted subset, not a canonical projection from every raw input. In the current GR attachment, $\mathcal D$ includes a nondegenerate Lorentzian metric, compatible source fields and boundary/initial data, with the regularity required for each operation. The represented image $L_{\mathcal D}(\mathcal D)$ has inverse readout $\rho_{\mathcal D}$, but this does not give a unique microscopic state for every GR state. The native fixed-point construction additionally needs an invariant domain and its stated existence or convergence hypotheses (§2.219). The response on a differentiable branch is given in §1.192 (the "Linearization of a nonlinear map" section of "Continuity Perturbation").

## 2.171 Admissible data and descent to classes {#section-2-171}

Initial and boundary data must obey the constraints and regularity conditions, and every intermediate result must belong to the domain of the next operator. For a quotient, equivalent admitted inputs must give equivalent outputs. This is necessary because a map on classes assigns one class to each input class. It suffices because the output class is then independent of the representative. Constraint propagation requires the evolution to preserve the admissible set. Stability further requires control of perturbations within the stated domain.

## 2.172 Operators have domains {#section-2-172}

A linear coupling operator is a map

$$C:D(C)\subseteq\mathcal H_X\longrightarrow\mathcal H_Y. \tag{2.316}$$

The domain is part of the operator; a symbolic rule without $D(C)$ may fail to define a map on relevant states.

## 2.173 Boundedness {#section-2-173}

For a linear map on the entire input Hilbert space, boundedness means the following holds for some finite nonnegative M.

$$\|C\psi\|_Y\le M\|\psi\|_X
\quad\text{for all }\psi\in\mathcal H_X. \tag{2.317}$$

For a proper domain impose the bound there. The Lipschitz estimate gives a unique extension to its closure.

## 2.174 Adjoint relation {#section-2-174}

Assume a dense domain. The adjoint acts exactly on output vectors making the left side bounded in the input norm.

$$\langle C\psi,\phi\rangle_Y
=\langle\psi,C^\dagger\phi\rangle_X. \tag{2.318}$$

The Riesz theorem and density ensure uniqueness. The inner products and boundary conditions enter this identity.

## 2.175 Self-adjoint interaction {#section-2-175}

An interaction Hamiltonian must satisfy

$$H_{\mathrm{int}}=H_{\mathrm{int}}^\dagger,
\qquad
D(H_{\mathrm{int}})=D(H_{\mathrm{int}}^\dagger) \tag{2.319}$$

To generate unitary evolution. Formal symmetry alone is insufficient.

## 2.176 Tensor-product coupling {#section-2-176}

A finite sum of tensor-product interactions has the form

$$H_{\mathrm{int}}
=\sum_{a=1}^r g_a A_a\otimes B_a. \tag{2.320}$$

The operator classes, common domain, convergence, and dimensions of $g_a$ must be declared.

## 2.177 Integral-kernel coupling {#section-2-177}

Between function spaces, an operator may be represented as

$$(C\psi)(y)
=\int_X K(y,x)\psi(x)\,d\mu_X(x). \tag{2.321}$$

The kernel, measures, integrability class, and boundary behavior determine whether the map exists and is bounded.



<!-- ATLAS-BEGIN AERA-V02-0127 -->
<figure class="atlas-figure" id="figure-2-53" data-atlas-id="AERA-V02-0127">
<img src="../assets/derived/20f18e6756a550ed0adc26b22f663d4fa83827a7b85219dc335b0130710d986b.svg" style="width:100%" alt="A causal kernel retains the past" />
<figcaption><strong>Figure 2.53. A causal kernel retains the past.</strong> The declared causal integral operator uses K(t,s)=exp[−(t−s)]Θ(t−s), a decay time normalized to one, and Lebesgue measure ds on [0,8]. The input is exp[−((t−2)/0.45)²] with zero prior input. Numerical quadrature gives the shown response, which obeys ẏ+y=x and y(0)=0. The triangular kernel support makes causality explicit. The finite-interval kernel is square integrable and defines a bounded operator on L²; no unspecified native response kernel is assigned. <span class="figure-conditions">Conditions: Dimensionless time after division by the chosen decay time; Zero prehistory and initial state for this declared example; The factor 1/τ is absorbed in the normalized kernel units.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-177">§2.177</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0127 -->

## 2.178 Composition relation {#section-2-178}

For $A:X\to Y$ and $B:Y\to Z$,

$$B\circ A:X\longrightarrow Z. \tag{2.322}$$

For unbounded operators, composition additionally requires $A(x)\in D(B)$.

## 2.179 Commutator {#section-2-179}

The order sensitivity of two operators is measured by

$$[A,B]=AB-BA. \tag{2.323}$$

Vanishing commutator can express compatible actions, but it is not the same relation as equality or identity.



<!-- ATLAS-BEGIN AERA-V02-0129 -->
<figure class="atlas-figure" id="figure-2-54" data-atlas-id="AERA-V02-0129">
<img src="../assets/derived/f9772513bad9f08074e3deeac6a12379a5925e59e0bc5a1076c86dab98e5905f.svg" style="width:100%" alt="Changing the order changes the result" />
<figcaption><strong>Figure 2.54. Changing the order changes the result.</strong> The declared maps A=Rot(π/3) and B=((1,0.7),(0,1)) act on the unit square. In AB the shear acts first; in BA the rotation acts first. Matching corner colors expose distinct endpoint positions. The commutator measures their difference on the shared R² domain; neither its vanishing nor its nonvanishing is an identity or coupling law for unspecified native operators. <span class="figure-conditions">Conditions: Finite matrices on R² with ordinary composition; All coordinates dimensionless.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-179">§2.179</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0129 -->

## 2.180 Intertwining relation {#section-2-180}

An operator $C$ intertwines representations $U_X$ and $U_Y$ when

$$C\,U_X(g)=U_Y(g)\,C
\quad\text{for every }g. \tag{2.324}$$

This is stronger than a graph claim that two objects are associated.

## 2.181 Projection relation {#section-2-181}

A projector obeys

$$P^2=P. \tag{2.325}$$

If $P=P^\dagger$, it is an orthogonal projector; idempotence and self-adjointness are separate conditions.



<!-- ATLAS-BEGIN AERA-V02-0131 -->
<figure class="atlas-figure" id="figure-2-55" data-atlas-id="AERA-V02-0131">
<img src="../assets/derived/65e9427f4a44868cb6340657d7477f50b34716b4e2df6e9f9f044c7d7ad59793.svg" style="width:95%" alt="An isometry has an inverse on its image" />
<figcaption><strong>Figure 2.55. An isometry has an inverse on its image.</strong> The declared V:R²→R³, V(x,y)=(x,y,0), obeys V†V=I₂ and VV†=P=diag(1,1,0). The projection is both idempotent and self-adjoint. V† recovers x from Vx, but arbitrary target vectors first lose their normal component under VV†. The optional gravitational attachment in §2.182 assumes the corresponding isometry conditions. On $\mathcal H_g=\operatorname{im}\mathrm{GravFamProj}$ the restriction is $\mathrm{GravIsom}=\mathrm{GravTrans}|_{\mathcal H_g}$. Its inverse is defined only on $Y_g=\mathrm{GravIsom}\,\mathcal H_g$. This does not provide an inverse on all readable states or a trace-out channel. <span class="figure-conditions">Conditions: Euclidean finite-dimensional inner products; The source native attachment is cited only under its stated isometry hypotheses.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-181">§2.181</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0131 -->

## 2.182 Isometric embedding {#section-2-182}

An embedding $V:\mathcal H_X\to\mathcal H_Y$ is isometric when

$$V^\dagger V=I_X. \tag{2.326}$$

Surjectivity would additionally require $VV^\dagger=I_Y$.

For the optional native gravitational attachment, $\mathrm{GravTrans}=\mathrm{MetricProj}_TP_{TT}$ and $\mathrm{GravTrans}^\dagger \mathrm{GravTrans}=\mathrm{GravFamProj}$ are supplied conditions. On $\mathcal H_g=\operatorname{im}\mathrm{GravFamProj}$, set $\mathrm{GravIsom}=\mathrm{GravTrans}|_{\mathcal H_g}$ and $Y_g=\mathrm{GravIsom}\mathcal H_g$. Then $\mathrm{GravIsom}^\dagger \mathrm{GravIsom}=I_{\mathcal H_g}$, while $\mathrm{GravIsom}\,\mathrm{GravIsom}^\dagger$ projects onto $Y_g$. For $y=\mathrm{GravIsom}\,x$, $\mathrm{GravIsom}^\dagger y=x$; the inverse is defined only on this image. A sector-preserving operator $A$ transports as $A_Y=\mathrm{GravIsom}\,A\mathrm{GravIsom}^\dagger$ with domain $\mathrm{GravIsom} D(A)$, giving $A_Y\mathrm{GravIsom}\,x=\mathrm{GravIsom}\,Ax$. This does not supply a trace-out channel, an inverse on every readable state, or a general quantum-to-classical equivalence.

## 2.183 Effective operator {#section-2-183}

For a projection $P$ and complementary projection $Q=I-P$, a formal effective operator is

$$H_{\mathrm{eff}}(z)
=PHP+PHQ\,(z-QHQ)^{-1}QHP. \tag{2.327}$$

It illustrates that eliminating a sector generally produces energy-dependent coupling.



<!-- ATLAS-BEGIN AERA-V02-0133 -->
<figure class="atlas-figure" id="figure-2-56" data-atlas-id="AERA-V02-0133">
<img src="../assets/derived/af064c45a3d1d0e19eaec51cb8678406f2e87cf90bb6951ac16f8689e610e14f.svg" style="width:100%" alt="Elimination produces an energy dependence" />
<figcaption><strong>Figure 2.56. Elimination produces an energy dependence.</strong> For the declared H=((0,0.45),(0.45,2)), P projects onto the first coordinate and Q onto the second. The source Schur/Feshbach expression gives Heff(z)=0.45²/(z−2), defined away from z=2. Solving z=Heff(z) recovers both eigenvalues 1±√(1+0.45²). Eliminating the Q sector has retained its influence through a z-dependent resolvent; the resulting scalar is not a constant fundamental coupling. <span class="figure-conditions">Conditions: Finite self-adjoint example; z=2 excluded by invertibility; No native level spacing or coupling value is inferred.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-183">§2.183</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0133 -->

## 2.184 Perturbative response {#section-2-184}

For $H(g)=H_0+gV$, a nondegenerate eigenvalue satisfies at first order

$$E_n(g)=E_n^{(0)}
+g\langle n|V|n\rangle+O(g^2). \tag{2.328}$$

For (2.328), assume an isolated simple eigenvalue of a self-adjoint unperturbed Hamiltonian, a normalized eigenvector and a bounded self-adjoint perturbation with sufficiently small real coupling. On a contour separating this eigenvalue, the resolvent has a uniformly convergent Neumann expansion for small coupling. Its contour projection therefore retains rank one and gives an analytic eigenbranch. Differentiating the eigenvalue equation and pairing with the initial eigenvector cancels the eigenvector variation by self-adjointness, leaving the displayed linear coefficient. Analyticity bounds the remainder by a constant times the squared coupling. It supplies a test of coupling strength rather than a universal law.

## 2.185 Coupled evolution {#section-2-185}

The propagator generated by a time-independent self-adjoint Hamiltonian is

$$U(t)=e^{-itH/\hbar},
\qquad
U(t)^\dagger U(t)=I. \tag{2.329}$$

An interaction relation must preserve the required probability structure or explicitly describe an open system.

## 2.186 Open-system coupling {#section-2-186}

A quantum channel $\mathcal E$ has Kraus form

$$\mathcal E(\rho)
=\sum_a K_a\rho K_a^\dagger,
\qquad
\sum_aK_a^\dagger K_a=I. \tag{2.330}$$

A channel, Hamiltonian interaction, projector, and graph edge are different kinds of relation.

## 2.187 Relation typing {#section-2-187}

A formal relation record can be represented as

$$R=(X,Y,\tau,\mathcal W), \tag{2.331}$$

where $\tau$ names the relation type and $\mathcal W$ contains its mathematical witness. Equation (2.331) is a data schema.

## 2.188 Typed operator-relation contract {#section-2-188}

OpRelType specifies the relation required of the operator. ContractWit supplies the witness that the contract calls for.

The disciplined declaration is

$$\mathfrak O_C
=\big(X,Y,D(C),C,C^\dagger,
\mathrm{OpRelType},\mathrm{Sym},\mathrm{ContractWit}\big). \tag{2.332}$$

It prevents an operator, its adjoint, a symmetry relation, and a database edge from being collapsed.

## 2.189 Domains of coupled operators {#section-2-189}

Specify the carrier, each operator domain, the adjoint and any self-adjoint extension used in the dynamics. For a commutator both compositions must exist on the same vectors, so each first image must belong to the second domain in its order. The two products must have compatible units, including those of their kernels and constants. A projection further requires idempotence. A quantum channel on states requires complete positivity and trace preservation, as illustrated in §1.36.

## 2.190 Coupled sector {#section-2-190}

In CoupledDomain the factors are, in order, gravity, matter, phase and chromatic states.

Let the gravity, matter, phase, and chromatic sectors be represented by

$$\mathrm{CoupledDomain}_{\mathrm{cpl}}
=\mathcal X_g\times\mathcal X_m\times\mathcal X_{\phi}\times\mathcal X_{\chi}. \tag{2.333}$$

Equation (2.333) is a product-space schema. It does not assert that the source corpus supplies one universal state space for all five assigned coupling identifiers.

## 2.191 Total action {#section-2-191}

A conventional coupled-field organization is

$$S[g,\psi,\phi,\chi]
=S_g[g]+S_m[g,\psi]+S_{\phi}[g,\phi]+S_{\chi}[g,\chi]+S_{\mathrm{int}}. \tag{2.334}$$

The interaction action must be specified before the chapter can claim an exact native coupling law.

## 2.192 Matter coupling {#section-2-192}

Minimal matter coupling is expressed through

$$S_m[g,\psi]=\int_M \mathcal L_m(g,\psi,\nabla\psi)\sqrt{-g}\,d^4x. \tag{2.335}$$

Its native evidence does not by itself select this particular Lagrangian.

## 2.193 Stress-energy source {#section-2-193}

In the split (2.334), varying $S_m$ alone at fixed fields gives the matter contribution

$$T^{(\mathrm m)}_{\mu\nu}
=-\frac{2}{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}}. \tag{2.336}$$

It fixes a conventional source interface while leaving the aera-specific realization open.



<!-- ATLAS-BEGIN AERA-V02-0138 -->
<figure class="atlas-figure" id="figure-2-57" data-atlas-id="AERA-V02-0138">
<img src="../assets/repaired/AERA-V02-0138-r12.svg" style="width:100%" alt="A matter source is computed independently" />
<figcaption><strong>Figure 2.57. A matter source is computed independently.</strong> The declared minimally coupled canonical scalar has $L_m=-\tfrac12g^{\mu\nu}\partial_\mu\phi\,\partial_\nu\phi-\tfrac12\phi^2$ on Minkowski space, with m=1 and φ(t)=cos t. Its Klein–Gordon equation holds exactly and its action-derived tensor gives ρ=½ and p=−½cos(2t). The two matrix views show covariant $T_{\mu\nu}$ in the orthonormal frame. With Λ=0 and the separately declared Einstein normalization κ=1, flat $G_{\mu\nu}=0$ leaves a nonzero time component of the metric equation residual, $E_{00}=G_{00}-\kappa T_{00}=-1/2$. The metric is intentionally off shell. Source variation and the gravitational field equation therefore remain independent parts of a complete calculation; this illustration does not replace the native continuity fixed point. <span class="figure-conditions">Conditions: Signature (−,+,+,+), dimensionless coordinates and mass; The canonical scalar is a conventional example, not an asserted complete native matter sector; The Einstein coupling κ=1 is a declared unit choice, distinct from the action expansion parameter.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-193">§2.193</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0138 -->

## 2.194 Gravity response {#section-2-194}

For (2.334), $T^{\mathrm{tot}}_{\mu\nu}$ is the Hilbert variation of $S_m+S_\phi+S_\chi+S_{\mathrm{int}}$ with the normalization in (2.336). Linearity gives the sum in (2.132), with the interaction counted once. If only $S_m$ contributes, the sum reduces to (2.336). The separate native branch of §2.9 also requires the variation of its retained ER action. In units $c=1$, the Einstein response to the total source is

$$G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T^{\mathrm{tot}}_{\mu\nu}. \tag{2.337}$$

A graph dependency involving gravitational self coupling is not a derivation of equation (2.337).

The perturbative $\kappa$ in (2.338) is the field normalization denoted by $\kappa_{\mathrm{exp}}$ in (2.166). It is distinct from the Einstein coupling in (1.360). The native nonlinear construction instead retains $\mathrm{FeedFix}=\mathrm{CtyRedis}_C[\mathrm{MatterDrive}+\mathrm{GravCorr}(\mathrm{FeedFix})]$, then $g=\bar g+\mathrm{MetricProj}_T\mathrm{FeedFix}$, with the complete source packet and exact geometry of the gravity chapters from "Continuity Perturbation" through "Gravity-Matter Closure". Its Einstein residual is checked for the admitted packet, rather than deduced from a dependency edge.

## 2.195 Self-coupling expansion {#section-2-195}

With the normalization of (2.166), subtract the constant background value. If $\delta S_g[\bar g]=0$ for the permitted metric variations and boundary data, the expansion starts at quadratic order,

$$g_{\mu\nu}=\bar g_{\mu\nu}+\kappa h_{\mu\nu},
\qquad
S_g[g]-S_g[\bar g]=\sum_{n\ge 2}\kappa^{n-2}S_g^{(n)}[h]. \tag{2.338}$$

If only the full action (2.334) is stationary, retain the linear term of $S_g$ until it cancels against the other variations in the full expansion. The terms with $n>2$ organize gravitational self-interaction without proving the native meaning of gravitational self coupling.



<!-- ATLAS-BEGIN AERA-V02-0140 -->
<figure class="atlas-figure" id="figure-2-58" data-atlas-id="AERA-V02-0140">
<img src="../assets/derived/f24d467835669f8f3140bf02d1d3f55ffedca4010ef074b93085311102d62948.svg" style="width:100%" alt="A perturbative series needs an error bound" />
<figcaption><strong>Figure 2.58. A perturbative series needs an error bound.</strong> The declared analytic response O(λ)=1/(1−λ) has O₂=1+λ+λ² and exact remainder λ³/(1−λ). Its absolute remainder is bounded by |λ|³/(1−|λ|) for |λ|&lt;1. This example illustrates order bookkeeping and error control for the source weak-coupling series. In the gravitational action expansion the constant and linear pieces are omitted under the source background assumptions and the powers κ<sup>n−2</sup> organize self-interaction; the displayed unit coefficients do not stand for recovered gravitational action coefficients. <span class="figure-conditions">Conditions: Dimensionless λ in the chosen convergence disk; The native action expansion parameter κ is not silently the Einstein coupling; The example is convergent; no claim is made for an unspecified asymptotic series.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-195">§2.195</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0140 -->

## 2.196 Covariant exchange constraint {#section-2-196}

For a closed coupled system, the same total tensor with its indices raised satisfies

$$\nabla_{\mu}T_{\mathrm{tot}}^{\mu\nu}=0. \tag{2.339}$$

Individual sectors may exchange energy-momentum even when their total is conserved.



<!-- ATLAS-BEGIN AERA-V02-0141 -->
<figure class="atlas-figure" id="figure-2-59" data-atlas-id="AERA-V02-0141">
<img src="../assets/derived/3fc8de6310aaaf767ebcf8b46aed1a20580b37bbe68cd35f1bb02bddef7b98d5.svg" style="width:100%" alt="Sector exchange can preserve the total" />
<figcaption><strong>Figure 2.59. Sector exchange can preserve the total.</strong> A declared homogeneous two-sector balance uses E₁=0.6+0.25sin t and E₂=0.4−0.25sin t in a unit volume. The currents J₁=0.25cos t and J₂=−J₁ sum to zero, so the total remains one while both contributions vary. This is a finite balance illustration of the source covariant exchange constraint, not a derivation or calibration of native phase/chromatic exchange currents. <span class="figure-conditions">Conditions: Time, volume and energies normalized for the example; No boundary flux in the declared closed system.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-196">§2.196</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0141 -->

## 2.197 Sector transfer {#section-2-197}

Such exchange can be represented by

$$\nabla_{\mu}T_a^{\mu\nu}=J_a^{\nu},
\qquad
\sum_a J_a^{\nu}=0. \tag{2.340}$$

The source currents $J_a^{\nu}$ require native definitions before they can be attached to phase or chromatic identifiers.

## 2.198 Phase-chromatic pair {#section-2-198}

A two-sector field representation is

$$\Phi=
\begin{pmatrix}\phi\\ \chi\end{pmatrix}. \tag{2.341}$$

This two-coordinate container does not represent the full native field content by itself. The adopted phase--chromatic action has one phase and seven chromatic coordinates, $\phi^I=(\tau,\chi_1,\ldots,\chi_7)$. Its actual quadratic construction is derived below; no two-dimensional invariant reduction is presumed.

## 2.199 Bilinear coupling {#section-2-199}

At quadratic order, a symmetric interaction may be encoded by

$$\mathcal L_{\phi\chi}^{(2)}
=-\frac12\Phi^{\mathsf T}
\begin{pmatrix}m_{\phi}^2&\lambda\\ \lambda&m_{\chi}^2\end{pmatrix}\Phi. \tag{2.342}$$

Equation (2.342) is a generic two-coordinate potential template. The adopted native action determines a different, eight-field quadratic form without choosing numerical parameters. Retain its scalar potential $P(\phi)=W_\tau(\tau)+U(\boldsymbol\chi)$ and its kinetic matrix



$$
K(\phi)=\begin{pmatrix}\beta&\gamma b^{\mathsf T}\\ \gamma b&\mathrm{ChromMetric}\end{pmatrix},
\qquad b^a=\mathrm{ChromMetric}^{ab}\mathrm{ChromField}_b. \tag{2.342a}
$$



Work on a fixed admitted metric background, at a constant stationary scalar value $\phi_*$ with $dP(\phi_*)=0$. Assume the coefficient functions are smooth enough for the displayed Taylor expansion and use the action's selected normalization of $W_\tau$. Put $\phi=\phi_*+\varepsilon\eta$. Since $\partial\phi_*=0$, each derivative of $K$ is multiplied by two first-order field gradients and contributes only at cubic or higher perturbation order. The linear potential term vanishes by stationarity. The coefficient of $\varepsilon^2$ is therefore



$$
\mathcal L^{(2)}=-\frac12(K_*)_{IJ}\partial_\mu\eta^I\partial^\mu\eta^J
-\frac12\eta^{\mathsf T}M_*\eta,
\qquad
M_*=\begin{pmatrix}W_\tau''(\tau_*)&0\\0&\operatorname{Hess}_{\chi}U(\boldsymbol\chi_*)\end{pmatrix}. \tag{2.342b}
$$



The off-diagonal potential block vanishes because the supplied potential is a sum of separate functions. This does not remove the derivative coupling $\gamma b_*$. On the healthy branch $K_*\succ0$, introducing the normalized eight-component perturbation as in §2.93 by $\xi=K_*^{1/2}\eta$ gives



$$
\mathcal L^{(2)}=-\frac12\partial_\mu\xi^{\mathsf T}\partial^\mu\xi
-\frac12\xi^{\mathsf T}\mathcal M_*\xi,
\qquad \mathcal M_*=K_*^{-1/2}M_*K_*^{-1/2}. \tag{2.342c}
$$



Substitution proves the equality of the two quadratic actions. The scalar potential retains the branch chosen in §2.10. The real symmetric matrix $\mathcal M_*$, the normalized Hessian of §2.93, admits orthogonal diagonalization; its eigenvalues determine the squared masses of this fixed-background scalar linearization. Kinetic mixing can therefore mix the normalized modes even though $M_*$ has zero cross-potential entries in the original field coordinates. Nonnegative eigenvalues give the local non-tachyonic condition used in §2.93, not global nonlinear stability. A selected potential, stationary background and couplings are still required to compute the spectrum. A joint gravity claim additionally needs the background Einstein/source constraints and metric perturbations. Neither this derivation nor the two-coordinate illustration selects a native two-field reduction or an absolute mass calibration.


## 2.200 Normal modes {#section-2-200}

The quadratic matrix may be diagonalized by

$$\Phi=R(\theta)\Phi',
\qquad
\tan(2\theta)=\frac{2\lambda}{m_{\phi}^2-m_{\chi}^2}. \tag{2.343}$$

Equation (2.343) holds under its ordinary nondegeneracy assumptions. It supplies a testable template, not a native recovered mixing law.



<!-- ATLAS-BEGIN AERA-V02-0143 -->
<figure class="atlas-figure" id="figure-2-60" data-atlas-id="AERA-V02-0143">
<img src="../assets/derived/17ff71710b8819d128e778f0907783bc560b4f2d2b7a0593bbe8b5e997bd7f4b.svg" style="width:100%" alt="Coupling separates the normal modes" />
<figcaption><strong>Figure 2.60. Coupling separates the normal modes.</strong> The declared generic quadratic matrix M(d)=((1+d,0.25),(0.25,1−d)) has eigenvalues 1±√(d²+0.25²), positive over the displayed interval. Dashed curves show the uncoupled diagonal entries. At d=0 the eigenvectors lie at ±45° and the eigenvalue gap is 0.5. The source mixing-angle equation is interpreted using a continuous atan2 branch through degeneracy of the diagonal entries. This two-coordinate template is not asserted to reduce the native eight-component phase plus seven-chromatic action. <span class="figure-conditions">Conditions: Canonical positive kinetic matrix for this generic example; Dimensionless d and λ=0.25; The complete native scalar system retains its own K and Hessian.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-200">§2.200</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0143 -->

## 2.201 Nonlinear interaction {#section-2-201}

In this two-coordinate example, $\mathrm{QuartMix}$ denotes the scalar quartic coefficient. Its historical label $\eta$ also occurs in (2.342b) for the eight-component perturbation. The illustrative term is

$$\mathcal L_{\mathrm{int}}=-\mathrm{QuartMix}\,\phi^2\chi^2. \tag{2.344}$$

Equation (2.344) is an example. No assigned source declares this term operative.

## 2.202 Geological response channel {#section-2-202}

Write $\mathrm{GeolResp}_{\mathrm{geo}}=\mathcal R_{\mathrm{geo}}$ for the proposed response from chromatic and geological inputs to a geological output. Its type is

$$\mathcal R_{\mathrm{geo}}:
\mathcal X_{\chi}\times\mathcal X_{\mathrm{geo}}
\longrightarrow\mathcal Y_{\mathrm{geo}}. \tag{2.345}$$

Equation (2.345) is an interface schema. No recovered native equation.

## 2.203 Linear response {#section-2-203}

Let the subscript $0$ mark the chosen reference configuration of both inputs. If the proposed map is differentiable there, its first variation is

$$\delta y_{\mathrm{geo}}
=D\mathrm{GeolResp}_{\mathrm{geo}}\big|_{0}
(\delta\chi,\delta x_{\mathrm{geo}}). \tag{2.346}$$

The generic symbol $\mathrm{GeolResp}_{\mathrm{geo}}$ in (2.346) does not select its variables or a universal response. The separately supplied gravitational readout does have a definite conditional derivative. With $\mathrm{FeedUpdate}(q,m)=\mathrm{CtyRedis}_C[m+\mathrm{GravCorr}(q)]$, assume joint Fréchet differentiability of the update at the fixed point and parameter. A differentiable fixed-point branch then satisfies



$$
(I-A)D_m\mathrm{FeedFix}=B,\qquad A=D_q\mathrm{FeedUpdate}(\mathrm{FeedFix},m),\quad B=D_m\mathrm{FeedUpdate}(\mathrm{FeedFix},m). \tag{2.346a}
$$



This follows by differentiating $\mathrm{FeedFix}(m)=\mathrm{FeedUpdate}(\mathrm{FeedFix}(m),m)$ and retaining both partial derivatives. If $I-A$ has a bounded inverse on the admitted perturbation space, a differentiable readout $g=\bar g+\operatorname{GravRead}(\mathrm{FeedFix})$, at fixed background and conventions, gives



$$D_m g=D\operatorname{GravRead}\big|_{\mathrm{FeedFix}}(I-A)^{-1}B. \tag{2.346b}$$



For $\|A\|<1$, the partial sum identity $(I-A)\sum_{j=0}^{N}A^j=I-A^{N+1}$ and the bound $\|A^{N+1}\|\leq\|A\|^{N+1}$ prove the inverse and its norm bound $(1-\|A\|)^{-1}$. The existence of a differentiable branch is separately supplied by the contraction construction with its uniform differentiability hypotheses, or by an appropriate local inverse theorem; an invertible formal expression alone is not that existence proof. Explicit matter dependence in either operator or in the background/readout contributes its own chain-rule terms. This recovers the actual gravity response without identifying every historical geometric coupling with the same map or assigning absent physical units.

## 2.204 Stability of the coupled block {#section-2-204}

For the finite-dimensional autonomous linear system $\dot z=Az$, asymptotic stability of the origin is equivalent to

$$\max_{\lambda\in\sigma(A)}\operatorname{Re}\lambda<0. \tag{2.347}$$

Stability of a coupled block is additional to the existence of coupling edges.

## 2.205 Typed coupling contract {#section-2-205}

The four-sector record CoupledRecord lists the product domain, interaction, currents and geological response, then gives the provenance SectorOrigin and any unresolved types CoupledGaps.

The chapter-level interface is normalized as

$$\mathrm{CoupledRecord}_{gm\phi\chi}
=\big(\mathrm{CoupledDomain}_{\mathrm{cpl}},S_{\mathrm{int}},
\{J_a\},\mathrm{GeolResp}_{\mathrm{geo}},\mathrm{SectorOrigin},\mathrm{CoupledGaps}\big), \tag{2.348}$$

where $\mathrm{SectorOrigin}$ is provenance and $\mathrm{CoupledGaps}$ the unresolved typing ledger.

## 2.206 Coupled scalar equations and stability {#section-2-206}

The full scalar variations and mixed stress in §2.10 hold for the displayed action with its specified background, sources and boundary conditions. Any additional ER interaction contributes through its own variation. The kinetic test concerns the quadratic derivative form. For the separate finite autonomous system (2.347), Jordan blocks produce polynomials times exponentials, which decay for strictly negative real parts. An eigenvector with nonnegative real part prevents asymptotic decay. This argument gives no general global stability theorem for the nonlinear coupled fields.

## 2.207 Local equilibrium {#section-2-207}

Let a coupled evolution law be

$$\dot z=F(z;\gamma),
\qquad
F(z_*;\gamma_*)=0. \tag{2.349}$$

The equilibrium and parameter are generic; a concrete native application must specify their types and admissible domain.

## 2.208 Linearization {#section-2-208}

At fixed parameter, assuming differentiability in the state at the equilibrium,

$$\dot{\delta z}=A_*\delta z+o(\|\delta z\|),
\qquad
A_*=D_zF(z_*;\gamma_*). \tag{2.350}$$

Linear stability is a local statement and cannot establish global persistence.

## 2.209 Spectral criterion {#section-2-209}

For a finite-dimensional autonomous linear system, the origin is asymptotically stable if and only if

$$\alpha(A_*)
=\max_{\lambda\in\sigma(A_*)}\operatorname{Re}\lambda<0. \tag{2.351}$$

With strictly negative spectral abscissa each Jordan block decays exponentially up to a polynomial factor. A positive abscissa gives a growing mode. At zero, an eigenmode fails to decay, and a nontrivial Jordan block on the imaginary axis also permits polynomial growth. For a nonlinear system a zero abscissa of the linearization leaves asymptotic stability undecided. In infinite dimensions, strong decay of individual orbits requires a separate analysis.



<!-- ATLAS-BEGIN AERA-V02-0144 -->
<figure class="atlas-figure" id="figure-2-61" data-atlas-id="AERA-V02-0144">
<img src="../assets/derived/03a4c345cbe851fbd4d7fe2f75de410a56fa01f8888dcf89cf9375a1193c732f.svg" style="width:100%" alt="A stable spectrum can hide transient growth" />
<figcaption><strong>Figure 2.61. A stable spectrum can hide transient growth.</strong> The normal generator ((−0.6,−1.2),(1.2,−0.6)) decays monotonically in the Euclidean norm. The nonnormal generator ((−1,5),(0,−1.4)) has strictly negative eigenvalues but amplifies the initial vector (0,1) transiently before decaying. The comparison generator ((0.14,−1),(1,0.14)) is unstable. The source spectral criterion is an asymptotic statement for a fixed finite-dimensional autonomous linear system; its §2.220 warning prevents replacing a norm-based stability radius by the real-part eigenvalue margin. <span class="figure-conditions">Conditions: All three generators and the Euclidean norm explicitly fixed; Dimensionless time and equal unit initial state; No nonlinear or native global stability is inferred.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-209">§2.209</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0144 -->

## 2.210 Lyapunov certificate {#section-2-210}

A sufficient local certificate is a positive function satisfying

$$V(z_*)=0,
\qquad
V(z)>0,
\qquad
\dot V(z)<0
\quad (z\ne z_*). \tag{2.352}$$

The sufficient result has a precise finite-dimensional domain. Let $\dot z=F(z)$ be autonomous on an open neighborhood of $z_*$ in $\mathbb R^d$, with $F$ locally Lipschitz and $F(z_*)=0$. Let $V\in C^1$ satisfy (2.352) throughout that neighborhood, with $\dot V=\nabla V\cdot F$. Then $z_*$ is locally asymptotically stable.

**Proof.** Choose a closed ball centered at $z_*$ inside the neighborhood. The positive continuous function $V$ has a positive minimum on its boundary. For $c>0$ below that minimum, sufficiently near initial points lie in the compact set $K=\{z\text{ in the ball}:V(z)\leq c\}$, which cannot reach the ball boundary while $V$ decreases. Local existence and continuation on this compact subset give a solution for all forward times. Repeating the construction inside any smaller ball proves Lyapunov stability. Along a trajectory in $K$, $V$ decreases to some $\ell\geq0$. If $\ell>0$, the trajectory stays in the compact subset $K\cap\{V\geq\ell/2\}$, which excludes $z_*$. Continuity and strict negativity of $\dot V$ give $\dot V\leq-\delta<0$ there, contradicting the nonnegative limit. Hence $V\to0$. Its positive minimum on the part of $K$ outside any smaller ball then implies $z(t)\to z_*$. This proves attraction as well as stability. ∎

The theorem requires the stated regularity, finite-dimensional compactness and an actual Lyapunov function. It neither supplies a missing native coupling nor extends automatically to an infinite-dimensional evolution, where coercivity, compactness or another convergence argument must be established separately. The following finite linear example supplies those hypotheses for its own declared generator.



<!-- ATLAS-BEGIN AERA-V02-0145 -->
<figure class="atlas-figure" id="figure-2-62" data-atlas-id="AERA-V02-0145">
<img src="../assets/derived/95988cdd559ee8a20bf10492435dba197a95f6ec6509cadd5ecb01393c195187.svg" style="width:100%" alt="A Lyapunov function gives a geometric certificate" />
<figcaption><strong>Figure 2.62. A Lyapunov function gives a geometric certificate.</strong> For the declared A=((−1,1.6),(−0.4,−0.9)), the Lyapunov equation AᵀP+PA=−I has the computed positive-definite solution P. The bowl V=zᵀPz and its ellipses are actual level sets of that matrix; surface height and color encode V, and trajectory height equals V. Along ż=Az, V̇=−||z||². This supplies an explicit certificate for this finite model rather than asserting that an unspecified native coupling already has a Lyapunov function. <span class="figure-conditions">Conditions: Euclidean coordinates and Q=I; Finite linear flow with fixed generator; The vertical axis is the scalar V, not a physical spatial dimension.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-210">§2.210</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0145 -->

## 2.211 Quadratic certificate {#section-2-211}

For a real Hurwitz matrix and a real symmetric positive-definite weight Q, one may solve

$$A_*^{\mathsf T}P+PA_*=-Q,
\qquad
P>0,
\quad Q>0. \tag{2.353}$$

Integrate the quadratic cost with weight Q along the linear flow from time zero to infinity. Exponential decay gives convergence, and continuity at time zero makes this cost strictly positive for nonzero initial data. It is a quadratic form with matrix P. Starting the integral a time step later removes the initial segment, so differentiation at zero gives (2.353). Applying this certificate requires a concrete linear operator.

## 2.212 Coupled block {#section-2-212}

For a differentiable evolution on two sectors with a product state space, the linearization has the block form

$$A_*=\begin{pmatrix}A&C\\D&B\end{pmatrix}. \tag{2.354}$$

Stability of A and B separately does not automatically imply stability of the coupled block.

## 2.213 Small-gain condition {#section-2-213}

For compatible stable subsystems, a sufficient feedback condition is

$$\|G_1G_2\|_{\infty}<1. \tag{2.355}$$

For example, take compatible bounded causal linear operators on square-integrable signals, with the displayed norm the induced operator norm of their loop. The strict bound makes the sum of all nonnegative powers of the loop converge in operator norm. Telescoping gives a bounded causal inverse of identity minus the loop, hence bounded closed-loop response. No native gain bound is inferred without specified subsystem operators.

## 2.214 Energy estimate {#section-2-214}

An evolution can be bounded through

$$\frac{dE}{dt}\le -aE+bE^{3/2},
\qquad a>0. \tag{2.356}$$

Equation (2.356) is a local estimate. It yields a basin only after constants and norms are established.



<!-- ATLAS-BEGIN AERA-V02-0147 -->
<figure class="atlas-figure" id="figure-2-63" data-atlas-id="AERA-V02-0147">
<img src="../assets/derived/2174699933006fbdb19292ccecbb552e0df027aa30e3030ba3c7fc38c718450e.svg" style="width:100%" alt="An energy estimate gives a local threshold" />
<figcaption><strong>Figure 2.63. An energy estimate gives a local threshold.</strong> For the declared a=1 and b=0.8, the source upper bound −aE+bE<sup>3/2</sup> is negative for 0&lt;E&lt;(a/b)²=1.5625. The right curves solve the equality comparison equation with E(0)=0.2,0.8,1.3, using E(t)=[b/a+(E(0)<sup>−1/2</sup>−b/a)e<sup>at/2</sup>]<sup>−2</sup>. Applying this bound to a system requires a&gt;0, b&gt;0 and a forward-invariant domain on which the estimate holds; it does not establish existence beyond that domain. <span class="figure-conditions">Conditions: Dimensionless a,b,E,t in the illustration; Strictly positive initial energies below the threshold; The mathematical stability basin is unrelated to the six named native basin colors.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-214">§2.214</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0147 -->

## 2.215 Local basin bound {#section-2-215}

If the estimate in equation (2.356) holds, decay is ensured within

$$0<E(0)<\left(\frac{a}{b}\right)^2. \tag{2.357}$$

Equation (2.357) assumes $b>0$ as well as $a>0$, and that the differential estimate holds on a forward-invariant solution domain. If $b=0$, the estimate gives direct exponential decay wherever the solution exists. Neither estimate establishes existence outside that domain.

## 2.216 Coercive potential {#section-2-216}

For a gradient system, local stability may follow from

$$\nabla U(z_*)=0,
\qquad
D^2U(z_*)>0. \tag{2.358}$$

Equation (2.358) is a local strict-minimum criterion for a sufficiently smooth potential. For the operative scalar system, use the full potential $P=W_\tau+U$ and the complete kinetic matrix $K$ of (2.32), not just the isolated $G$ block. At a constant stationary background with $\partial_IP=0$, the quadratic equations are $K_*\Box\eta-M_*\eta=0$, $M_{*IJ}=\partial_I\partial_JP|_*$. If $K_*\succ0$, then $K_*^{-1/2}M_*K_*^{-1/2}\succeq0$ excludes tachyonic potential directions in that constant-background local test. Nonconstant backgrounds require derivative/connection terms, and the full coupled gravity constraints must still be imposed. Kinetic positivity alone supplies none of global nonlinear stability, global existence, or a complete ER source.



Evaluate the coupled potential CoupledPot on CoupledFields, with the phase first and the seven chromatic components following it. The chromatic contribution ChromPot adds to the phase potential on the chosen branch.

<!-- ATLAS-BEGIN AERA-V02-0149 -->
<figure class="atlas-figure" id="figure-2-64" data-atlas-id="AERA-V02-0149">
<img src="../assets/derived/5f5208878f8eaf6069a8a057c6d0dbf8ead1c9853ed5989360abf06dd67f903b.svg" style="width:95%" alt="Potential stability uses the full kinetic matrix" />
<figcaption><strong>Figure 2.64. Potential stability uses the full kinetic matrix.</strong> The field list CoupledFields = (PhaseSlot, ChromField<sub>1</sub>, …, ChromField<sub>7</sub>) gives an eight-dimensional kinetic matrix FieldKin. A subscript star denotes evaluation at the stationary background. Take ChromMetric = $I_7$, PhaseKin = 1, PhaseMix = 0.4 and ChromField<sub>∗</sub> = $(0.5,0,\ldots,0)$. The eigenvalues of FieldKin<sub>∗</sub> are 0.8, 1.2 and six copies of 1. The separated quadratic potential centered at CoupledFields<sub>∗</sub> has Hessian $M_\ast=\operatorname{diag}(1.4,1,1.2,1.3,1.6,1.8,2,2.2)$. All eight eigenvalues of <span style="white-space:nowrap">$W$ = (FieldKin<sub>∗</sub>)<sup>−1/2</sup> $M_\ast$ (FieldKin<sub>∗</sub>)<sup>−1/2</sup></span> are positive. Height and color show the quadratic potential on two kinetically normalized $\xi$ coordinates with the other six set to zero. The criterion is local to a constant stationary background. Global existence and nonlinear gravitational stability require separate arguments. <span class="figure-conditions">The potential is $W_\tau$(PhaseSlot) + ChromPot(ChromField) in a local real phase chart. No global periodicity is assumed and the phase–chromatic Hessian cross term is zero in this example. Nonconstant backgrounds require the additional derivative and connection terms described in §2.216.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-216">§2.216</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0149 -->

## 2.217 Coupling threshold {#section-2-217}

A stability boundary may be defined abstractly by

$$\gamma_c=\inf\{\gamma:\alpha(A(\gamma))\ge 0\}. \tag{2.359}$$

For a real parameter, the set in (2.359) has a unique finite infimum exactly when it is nonempty and bounded below. The infimum need not belong to the set. If $\gamma_c$ is interior to a parameter interval and the spectral abscissa is continuous there, its value at $\gamma_c$ is zero. Indeed, points of the set approach the infimum, while nearby points to its left have negative spectral abscissa. This establishes attainment but leaves the type of crossing open.

## 2.218 Bifurcation test {#section-2-218}

For a differentiable branch of simple eigenvalues, a transverse crossing of the imaginary axis satisfies

$$\operatorname{Re}\lambda(\gamma_c)=0,
\qquad
\frac{d}{d\gamma}\operatorname{Re}\lambda(\gamma_c)\ne0. \tag{2.360}$$

It does not identify the resulting branch without additional nonlinear information.



<!-- ATLAS-BEGIN AERA-V02-0150 -->
<figure class="atlas-figure" id="figure-2-65" data-atlas-id="AERA-V02-0150">
<img src="../assets/derived/75be401384784ff27fafdec5c38b82152480ab6d9332a6fd8c66ad1508a9e36f.svg" style="width:100%" alt="A crossing does not determine the branches" />
<figcaption><strong>Figure 2.65. A crossing does not determine the branches.</strong> Both declared scalar flows F±(z;γ)=γz±z³ have linear eigenvalue λ=γ at z=0, crossing zero with derivative one. For the minus cubic, stable nonzero branches ±√(γ) exist for γ&gt;0. For the plus cubic, unstable nonzero branches ±√(−γ) exist for γ&lt;0. Thus the same linear crossing test does not choose a branch or its stability without the nonlinear terms. No native bifurcation has been identified by these illustrative normal forms. <span class="figure-conditions">Conditions: Real scalar autonomous flows; Stability classified by ∂F/∂z at each equilibrium; The two nonlinear completions are independently declared examples.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-218">§2.218</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0150 -->

## 2.219 Fixed-point contraction {#section-2-219}

For a coupling update map, local uniqueness follows if

$$\|D\mathcal C(z)\|\le q<1 \tag{2.361}$$

This derivative criterion is sufficient on a nonempty closed, convex, invariant subset $D$ of a Banach space, with $\mathcal C$ continuously Fréchet differentiable on an open neighborhood of $D$ and the displayed bound holding on $D$. For $x,y\in D$, its segment remains in $D$, and the fundamental theorem of calculus gives



$$
\mathcal C(y)-\mathcal C(x)=\int_0^1D\mathcal C(x+t(y-x))[y-x]\,dt,
\qquad \|\mathcal C(y)-\mathcal C(x)\|\leq q\|y-x\|. \tag{2.362a}
$$



Completeness and invariance now give the contraction fixed point and its uniqueness. A derivative bound on an arbitrary nonconvex complete set alone does not establish this global Lipschitz estimate: separate components can each contain a fixed point. A supplied global contraction estimate can instead be used directly without convexity. The first-coupling application still requires its actual update map and invariant domain; none is selected by the criterion.

For current gravitational update $\mathrm{FeedUpdate}(q,m)=\mathrm{CtyRedis}_C[m+\mathrm{GravCorr}(q)]$, an invariant complete domain and contraction constant $r<1$ give a unique fixed point and $\|q_n-\mathrm{FeedFix}\|\le r^n\|q_0-\mathrm{FeedFix}\|$. For the response, assume as in §2.203 that the fixed point lies on a differentiable branch. Require joint Fréchet differentiability of the update at $(\mathrm{FeedFix}(m),m)$, where both partial derivatives below are evaluated. Let $\delta q$ be the branch variation induced by $\delta m$. With $I-A$ boundedly invertible on the perturbation space, differentiation of the fixed-point identity and solution for the variation give

$$(I-A)\delta q=B\delta m,\qquad A=D_q\mathrm{FeedUpdate},\quad B=D_m\mathrm{FeedUpdate},\qquad\delta q=(I-A)^{-1}B\delta m. \tag{2.362}$$

For $\|A\|<1$, the Neumann series establishes the inverse and $\|(I-A)^{-1}\|\le(1-\|A\|)^{-1}$. Projection gives the metric response in the "Linearization of a nonlinear map" section of "Continuity Perturbation". This theorem is conditional on its actual bounds and does not invent a first-coupling map or prove global stability of all native states.



<!-- ATLAS-BEGIN AERA-V02-0151 -->
<figure class="atlas-figure" id="figure-2-66" data-atlas-id="AERA-V02-0151">
<img src="../assets/derived/f1a22b812a542d041c0b5567aba924bd5b467377879c67ccc9c2957fc0da99e3.svg" style="width:100%" alt="Contraction controls the return and its response" />
<figcaption><strong>Figure 2.66. Contraction controls the return and its response.</strong> The declared C(q)=Aq+b has A=0.55 Rot(0.45), b=(0.45,0.15), on the complete invariant space R². Its unique fixed point is (I−A)<sup>−1</sup>b. From q₀=(−1,0.7), the Euclidean error equals 0.55ⁿ||q₀−q*||. Linear response is δq*=(I−A)<sup>−1</sup>δb, with inverse norm bounded by 1/(1−0.55). A second map with derivative 0.6 Rot(−0.2) yields product norm 0.33, illustrating the source composition bound. The native update immediately preceding (2.362) uses its own continuity redistribution and gravitational feedback maps; this example demonstrates the theorem without assigning those maps. <span class="figure-conditions">Conditions: Euclidean norm on R² and full invariant domain; Source native existence and convergence hypotheses remain required for its own construction.</span> <span class="figure-status">Declared mathematical example.</span> <a class="figure-section" href="#section-2-219">§2.219</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0151 -->

## 2.220 Perturbation robustness {#section-2-220}

If a stable generator has margin m, a sufficient robustness test is

$$\|\Delta A\|<m. \tag{2.363}$$

Equation (2.363) is a norm-bound schema. The relevant operator norm and margin must be declared.

The margin must be a stability radius or a bound in the chosen operator norm. For a nonnormal matrix it is not generally the distance of an eigenvalue real part from zero; transient amplification can invalidate that substitution.

## 2.221 Stability under composition {#section-2-221}

For sequential coupling maps, perturbations satisfy

$$\|D(\mathcal C_2\circ\mathcal C_1)\|
\le \|D\mathcal C_2\|\,\|D\mathcal C_1\|. \tag{2.364}$$

The bound is useful only when domains, codomains, and norms are compatible.

## 2.222 Interpretation and scope {#section-2-222}

Linear spectral stability, nonlinear control and robustness under perturbation are separate questions. The criteria above apply after an evolution law, state space, domain and norm have been fixed. A favorable spectrum alone does not establish nonlinear or global stability, and a local estimate is not a uniform bound on all admissible backgrounds.

## 2.223 Decoupled reference {#section-2-223}

For independent linear sectors on a direct sum of state spaces, the reference generator is

$$\mathcal L_0=\bigoplus_{a=1}^{N}\mathcal L_a. \tag{2.365}$$

It supplies the reference evolution against which coupling effects may be identified for specified initial data.

## 2.224 Interaction deformation {#section-2-224}

PairLink is the coupling coefficient in the generator deformation. For sectors $a$ and $b$, $\mathrm{PairLink}_{ab}$ weights the interaction operator $\mathcal I_{ab}$ in (2.366).

A coupled model is organized as

$$\mathcal L=\mathcal L_0+\sum_{a<b}\mathrm{PairLink}_{ab}\mathcal I_{ab}. \tag{2.366}$$

Specify a common domain for the sum, the symmetry class and provenance of each interaction, and units for which each weighted term has the dimensions of $\mathcal L_0$.

## 2.225 Weak-coupling expansion {#section-2-225}

Powers of PertParam count orders of the observable expansion.

When the deformation is perturbative,

$$\mathcal O(\mathrm{PertParam})
=\mathcal O^{(0)}+\mathrm{PertParam}\mathcal O^{(1)}
+\mathrm{PertParam}^2\mathcal O^{(2)}+\cdots. \tag{2.367}$$

Convergence, asymptotic validity, and truncation error are separate obligations.

## 2.226 Exact interaction map {#section-2-226}

A mathematically complete coupling must include

$$\mathcal C_{ab}:D_{ab}\subseteq X_a\times X_b\longrightarrow Y_{ab}. \tag{2.368}$$

Equation (2.368) is a typing requirement. A title or dependency edge cannot replace this map.

## 2.227 Composition law {#section-2-227}

Once the extra arguments are fixed or carried, the first condition permits composition on the whole stated domain. The second is a separate path-independence requirement when the direct map has already been specified.

$$\mathcal C_{ab}(D_{ab})\subseteq D_{bc},
\qquad
\mathcal C_{ac}=\mathcal C_{bc}\circ\mathcal C_{ab}. \tag{2.369}$$

The inclusion must be proved or declared as an assumption.

For a binary map as in (2.368), composition must also supply the next input, for example $(x_a,x_b,x_c)\mapsto\mathcal C_{bc}(\mathcal C_{ab}(x_a,x_b),x_c)$, on its compatibility locus. Formula (2.369) is shorthand only after extra arguments are fixed or explicitly carried.

## 2.228 Symmetry compatibility {#section-2-228}

For a group action R, an equivariant coupling satisfies

$$\mathcal C(R_gx,R_gy)=R_g\mathcal C(x,y). \tag{2.370}$$

Symmetry preservation and symmetry breaking must be distinguished.

## 2.229 Conserved exchange {#section-2-229}

For a closed system, let the terms below be the net internal exchange rates into the respective sectors, expressed in common units. If the sectors exhaust the conserved total, then

$$\sum_a J_a=0. \tag{2.371}$$

Equation (2.371) is a balance condition. It becomes physical only after each current and conservation law is typed.

## 2.230 Stable coupling region {#section-2-230}

A coupling belongs to StableRegion when the linearized generator has strictly negative spectral abscissa.

A parameterized stable region can be defined by

$$\mathrm{StableRegion}_{\mathrm{stab}}
=\{\lambda:\alpha(A(\lambda))<0\}. \tag{2.372}$$

Its boundary is not known until the native operator is known.

## 2.231 Response kernel {#section-2-231}

A causal linear response invariant under time translation, with vanishing free response and an integrable kernel on the chosen inputs, has the convolution form

$$\delta y(t)=\int_{-\infty}^{t}K(t-s)\,\delta x(s)\,ds. \tag{2.373}$$

Causality, memory, regularity, and units belong to the kernel specification.

## 2.232 Effective reduction {#section-2-232}

Eliminating an auxiliary sector may yield

$$\mathcal L_{\mathrm{eff}}
=\mathcal L_{aa}-\mathcal L_{ab}\mathcal L_{bb}^{-1}\mathcal L_{ba}. \tag{2.374}$$

Equation (2.374) holds under invertibility assumptions. An effective coupling is not automatically identical to a fundamental one.

## 2.233 Scale dependence {#section-2-233}

RunVars is the vector of parameters at the chosen scale.

Running parameters are represented by

$$\mu\frac{d\,\mathrm{RunVars}_i}{d\mu}=\beta_i(\mathrm{RunVars}). \tag{2.375}$$

Native beta functions must be specified before this renormalization-flow criterion can be applied.

## 2.234 Identifiability {#section-2-234}

The rank test varies the coordinates of ObsParams, the parameters entering the observable map.

For a continuously differentiable observable map Y on an open set of independent real parameters, regular first-order local identifiability is certified by

$$\operatorname{rank}\left(\frac{\partial Y}{\partial\mathrm{ObsParams}}\right)
=\dim\mathrm{ObsParams}. \tag{2.376}$$

A model may be internally consistent while its coupling parameters remain observationally degenerate.

## 2.235 Prediction residual {#section-2-235}

PredVars supplies the parameters of the model prediction subtracted from the observed value.

Comparison with data can be organized by

$$r(\mathrm{PredVars})=Y_{\mathrm{obs}}-Y_{\mathrm{model}}(\mathrm{PredVars}). \tag{2.377}$$

No experimental result is created by defining the residual.

## 2.236 Volume IX coupling contract {#section-2-236}

The volume-level structure is normalized as

$$\mathfrak V_9
=\big(\mathcal A,\mathcal D,\mathcal C,\mathcal G,
\mathcal S,\mathcal E,\mathcal P,\mathcal F_{\mathrm{open}}\big), \tag{2.378}$$

where constructions, domains, couplings, graphs, stability, evidence, provenance, and open requirements remain separate.

## 2.237 Interpretation and scope {#section-2-237}

The admitted Genesis--GR representation and typed-operation correspondence are established in the "Typed closure contract" section of "Gravity-Matter Closure". Fixed-point response is specified in the "Fixed-point contraction" section of "Coupling Limits and Stability"; the phase and chromatic actions and sector stresses are supplied in the field-theory chapters. The scalar potential branch and interacting equations follow from the action in §2.10, equations (2.27)–(2.30), corresponding to the "Derivative interaction" section of "Gravity, Matter, and Field Coupling".

These constructions leave distinct questions about White-State Core dynamics, concrete source and readout data, additional ER actions and external tests. Representation equivalence on its admitted domain does not establish microscopic surjectivity or experimental confirmation.

## 2.238 Geometric setting {#section-2-238}

A classical black-hole geometry begins with a time-oriented Lorentzian manifold

$$(M,g),
\qquad
\operatorname{sign}(g)=(-,+,+,+). \tag{2.379}$$

The metric, differentiability class, asymptotic conditions, and matter content must be specified for any concrete solution.

## 2.239 Black-hole region {#section-2-239}

In an asymptotically flat spacetime, the black-hole region is defined by

$$\mathcal B=M\setminus J^{-}(\mathscr I^{+}). \tag{2.380}$$

It distinguishes a causal region from a material object or a coordinate singularity.

## 2.240 Event horizon {#section-2-240}

The future event horizon is the boundary

$$\mathcal H^{+}=\partial J^{-}(\mathscr I^{+}). \tag{2.381}$$

The event horizon is globally defined and must not be silently identified with every local trapped or apparent horizon.



<!-- ATLAS-BEGIN AERA-V02-0158 -->
<figure class="atlas-figure" id="figure-2-67" data-atlas-id="AERA-V02-0158">
<img src="../assets/derived/c48de37c48f072701d508cbadbb2f98b35a96782f9aeda343a38963e6a5b60af.svg" style="width:100%" alt="Different boundaries answer different questions" />
<figcaption><strong>Figure 2.67. Different boundaries answer different questions.</strong> Panel A integrates outgoing radial null curves dr/dv=(1-2M/r)/2 in an ingoing Eddington-Finkelstein chart with M=G=c=1. The r=2 surface is the future event horizon in the standard Schwarzschild extension; the local ray plot alone does not establish that global extension. Panel B shows the future domain of dependence of a finite spacelike segment in 1+1 Minkowski spacetime. Its null upper boundary is a Cauchy horizon relative to that restricted initial segment, not a black-hole event horizon. An apparent horizon instead requires a specified foliation and outer marginal-surface test. The marginal condition referenced in the diagram as plate 0165 appears in Figure 2.71. The source native Time Shell is not identified with any of these definitions. <span class="figure-conditions">Conditions: Schwarzschild extension and asymptotic conditions assumed; G=c=M=1; Panel B is an independent 1+1 Minkowski example with initial segment [-1,1]; it is not a second region of panel A.</span> <span class="figure-status">Calculated conventional rays and exact causal schematic.</span> <a class="figure-section" href="#section-2-240">§2.240</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0158 -->

## 2.241 Schwarzschild family {#section-2-241}

The exterior vacuum line element for a static spherical mass is

$$ds^2=-\left(1-\frac{2GM}{r}\right)dt^2
+\left(1-\frac{2GM}{r}\right)^{-1}dr^2
+r^2d\Omega^2. \tag{2.382}$$

Equation (2.382) holds in units with the speed of light equal to one. It is a specific solution, not the definition of every black hole.

## 2.242 Schwarzschild radius {#section-2-242}

The static horizon occurs at

$$r_s=2GM. \tag{2.383}$$

Equation (2.383) holds under the same unit convention. Its coordinate appearance and invariant causal meaning are distinct.

## 2.243 Kerr geometry functions {#section-2-243}

For a rotating vacuum solution, define

$$\Sigma=r^2+a^2\cos^2\theta,
\qquad
\Delta=r^2-2GMr+a^2. \tag{2.384}$$

The parameter a is angular momentum per unit mass in the standard convention.

## 2.244 Kerr horizon radii {#section-2-244}

The roots of Delta are

$$r_{\pm}=GM\pm\sqrt{G^2M^2-a^2}. \tag{2.385}$$

Real horizons require the usual subextremal or extremal parameter bound.



<!-- ATLAS-BEGIN AERA-V02-0159 -->
<figure class="atlas-figure" id="figure-2-68" data-atlas-id="AERA-V02-0159">
<img src="../assets/derived/a32b7f1e6d6a837a6587dc8f3188422a1890a6ef74e1c1122fdd0dc1e2b87b4c.svg" style="width:100%" alt="Horizon roots and the extremal boundary" />
<figcaption><strong>Figure 2.68. Horizon roots and the extremal boundary.</strong> The upper and lower surfaces show r<sub>±</sub>=GM±√(G²M²-a²-GQ²) over the dimensionless admissible parameter disk. The dark circular rim is the extremal boundary where both roots equal GM. The right panel is the Q=0 Kerr slice. An over-extremal parameter choice has no real roots of this stationary horizon polynomial; it is not assigned a horizon by extending the plot. These are conditional conventional metric families, with no claim that a particular native gravitational fixed point selects them. <span class="figure-conditions">Conditions: Units G=M=c=1 for numerical plots; the horizontal charge coordinate is the dimensionless square-root-G normalization in the source; The plotted surfaces are parameter-space graphs, not spatial shapes of horizons.</span> <span class="figure-status">Calculated conventional metric family.</span> <a class="figure-section" href="#section-2-244">§2.244</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0159 -->

## 2.245 Kerr-Newman extension {#section-2-245}

For a charged rotating family,

$$\Delta_{\mathrm{KN}}=r^2-2GMr+a^2+GQ^2. \tag{2.386}$$

Equation (2.386) holds in a conventional electromagnetic normalization. Unit and coupling conventions must accompany any numerical use.

## 2.246 Global parameters {#section-2-246}

The stationary family is organized by

$$\mathfrak p_{\mathrm{BH}}=(M,J,Q). \tag{2.387}$$

Equation (2.387) is a parameter schema. It does not by itself prove a uniqueness theorem or its hypotheses.

## 2.247 Horizon area {#section-2-247}

For Kerr geometry, the outer-horizon area is

$$A_H=4\pi\left(r_+^2+a^2\right). \tag{2.388}$$

Area is a geometric invariant of a chosen horizon cross-section, not a substitute for the full geometry.



<!-- ATLAS-BEGIN AERA-V02-0160 -->
<figure class="atlas-figure" id="figure-2-69" data-atlas-id="AERA-V02-0160">
<img src="../assets/derived/24c71a241437faa0b8e8ebd170e18c19c5e5ca072ca7ec68bf3bb19eef484495.svg" style="width:100%" alt="Area, rotation and surface gravity" />
<figcaption><strong>Figure 2.69. Area, rotation and surface gravity.</strong> Area, angular velocity and surface gravity are evaluated from the source Kerr expressions at fixed M with G=c=1. Increasing a/M from zero to one takes A<sub>H</sub>/(16πM²) from one to one-half, MΩ<sub>H</sub> from zero to one-half, and Mκ<sub>H</sub> from one-quarter to zero. The horizon generator is $\xi_H=\partial_t+\Omega_H\partial_\phi$ with the standard stationary normalization. The displayed Killing-horizon condition is part of that conventional geometry, not an independently inferred native angular variable. The plotted angular velocity is distinct from HorDatum in (2.157). <span class="figure-conditions">Conditions: Standard stationary Kerr time normalization; G=c=M=1; Extremal values are endpoint limits of these algebraic quantities and do not establish all nonextremal properties at extremality.</span> <span class="figure-status">Calculated conventional Kerr family.</span> <a class="figure-section" href="#section-2-247">§2.247</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0160 -->

## 2.248 Horizon angular velocity {#section-2-248}

The stationary angular velocity is

$$\Omega_H=\frac{a}{r_+^2+a^2}. \tag{2.389}$$

Equation (2.389) holds in the stated convention. Its role is solution-specific.

## 2.249 Surface gravity {#section-2-249}

For the Kerr outer horizon,

$$\kappa_H=\frac{r_+-r_-}{2(r_+^2+a^2)}. \tag{2.390}$$

Normalization of the horizon generator is part of the definition.

## 2.250 First law of black-hole mechanics {#section-2-250}

For stationary variations,

$$\delta M=\frac{\kappa_H}{8\pi G}\delta A_H
+\Omega_H\delta J+\Phi_H\delta Q. \tag{2.391}$$

Equation (2.391) holds under its stated geometric and energy hypotheses; those assumptions remain essential in every application.

## 2.251 Zeroth-law structure {#section-2-251}

The equilibrium condition is

$$\kappa_H=\mathrm{constant\ on\ }\mathcal H^{+}. \tag{2.392}$$

Equation (2.392) holds under the appropriate stationarity and energy assumptions.

## 2.252 Area monotonicity {#section-2-252}

The classical area theorem is summarized by

$$\frac{dA_H}{d\lambda}\ge0. \tag{2.393}$$

Equation (2.393) holds when its causal and energy-condition hypotheses hold. Quantum evaporation lies outside that classical conclusion.

## 2.253 Perturbative geometry {#section-2-253}

Strong-gravity deviations about a background are organized as

$$g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu},
\qquad
\|h\|\ll1. \tag{2.394}$$

Gauge choice, boundary conditions, mode content, and validity domain must accompany the perturbation.

## 2.254 Typed black-hole contract {#section-2-254}

The geometric record is an ordered tuple of the manifold, metric, black-hole region, horizons, family parameters, equations, assumptions, provenance and unresolved requirements. The first two entries give the spacetime.

The current native horizon record is $\mathrm{HorRecord}=(K_H,\mathrm{HorDatum},C_H,W_H,R_{\mathrm{out}})$, with information invariant $\mathrm{HorizonInfo}=(\mathrm{HorDatum},C_H,W_H,\mathrm{HorChir},K_H)$. The stationary angular velocity $\Omega_H$ in (2.389) is a separate geometric quantity. The current source retains both the native record and the readable Lorentzian geometry. On an admitted smooth readable domain, the Genesis representation of the "Typed closure contract" section of "Gravity-Matter Closure" carries the complete metric, source and boundary data and reproduces exact curvature, not merely weak-field curvature. This supports evaluating a specified black-hole geometry and its invariants; it does not produce a microscopic preimage, global extension or state count from the name of a solution family.

## 2.255 Interpretation and scope {#section-2-255}

A black-hole construction must specify its metric, domain and admissible sources before causal or curvature claims can be evaluated. Standard geometric criteria remain useful comparisons, but they do not select a unique native strong-gravity solution or establish its physical realization.

## 2.256 Surface geometry {#section-2-256}

Let S be a compact spacelike codimension-two surface in spacetime,

$$S\hookrightarrow(M,g). \tag{2.395}$$

Compactness, orientability, regularity, and boundary conditions are part of the surface specification.

## 2.257 Null normals {#section-2-257}

Choose future-directed null normals satisfying

$$\ell^a\ell_a=0,
\qquad
n^an_a=0,
\qquad
\ell^an_a=-1. \tag{2.396}$$

Rescaling the null normals changes some representative quantities while preserving appropriately defined signs and invariants.



<!-- ATLAS-BEGIN AERA-V02-0163 -->
<figure class="atlas-figure" id="figure-2-70" data-atlas-id="AERA-V02-0163">
<img src="../assets/derived/5abd4493a809f418cdc9cd6601be0056bfd47bd8df03c4092300804c7bcc37f8.svg" style="width:100%" alt="Null normals and the surface metric" />
<figcaption><strong>Figure 2.70. Null normals and the surface metric.</strong> A unit sphere at one Minkowski-time slice supplies a declared compact spacelike two-surface. At p=(1,0,0), its spatial tangent plane is drawn in blue and its radial normal in orange. The other panel shows the independent Lorentzian normal plane: $\ell=(\partial_t+\partial_r)/\sqrt{2}$ and $n=(\partial_t-\partial_r)/\sqrt{2}$ obey ℓ²=n²=0 and ℓ·n=-1. The source tensor q removes both normal directions and restricts to the positive metric on the tangent two-plane. This local example illustrates the tensor construction, not the embedding or existence of a native horizon. <span class="figure-conditions">Conditions: Signature (-,+,+,+); normalized null vectors at p on a unit spatial sphere; The left Euclidean display shows only the spatial slice; time appears only in the right normal-plane diagram.</span> <span class="figure-status">Exact local Minkowski example with illustrative embedding.</span> <a class="figure-section" href="#section-2-257">§2.257</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0163 -->

## 2.258 Induced metric {#section-2-258}

The surface metric is

$$q_{ab}=g_{ab}+\ell_an_b+n_a\ell_b. \tag{2.397}$$

Equation (2.397) holds under the stated normalization.

## 2.259 Null expansions {#section-2-259}

The outgoing and ingoing expansions are

$$\theta_{(\ell)}=q^{ab}\nabla_a\ell_b,
\qquad
\theta_{(n)}=q^{ab}\nabla_an_b. \tag{2.398}$$

Expansion signs classify local light-front behavior around the surface.



<!-- ATLAS-BEGIN AERA-V02-0165 -->
<figure class="atlas-figure" id="figure-2-71" data-atlas-id="AERA-V02-0165">
<img src="../assets/derived/e8548b0b2e1b503501fd953470140ae3af0468b7f969c9e428032f94db3eab90.svg" style="width:100%" alt="Light-front expansion through a horizon" />
<figcaption><strong>Figure 2.71. Light-front expansion through a horizon.</strong> For a round sphere in the declared ingoing Schwarzschild metric, choose $\ell=\partial_v+(f/2)\partial_r$ and $n=-\partial_r$, where f=1-2M/r. They have ℓ·n=-1. The expansion formulas then give θ<sub>(ℓ)</sub>=f/r and θ<sub>(n)</sub>=-2/r. The outgoing sign changes at r=2M while the ingoing sign remains negative. The tubes at right encode only the sign of a local area rate, with cross-sectional area proportional to exp(θλ); they are illustrative constant-rate shapes and are not integrated Schwarzschild light fronts. The marginal test is local and does not independently locate a global event horizon. <span class="figure-conditions">Conditions: G=c=M=1; ingoing Eddington-Finkelstein normalization as stated; Tube heights are display parameters and colors distinguish expansion cases, not native basins.</span> <span class="figure-status">Calculated conventional null expansions and illustrative area-rate geometry.</span> <a class="figure-section" href="#section-2-259">§2.259</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0165 -->

## 2.260 Closed trapped surface {#section-2-260}

A future trapped surface obeys

$$\theta_{(\ell)}<0,
\qquad
\theta_{(n)}<0. \tag{2.399}$$

It is a local geometric condition, not an event-horizon definition.

## 2.261 Marginally trapped surface {#section-2-261}

A common future marginal condition is

$$\theta_{(\ell)}=0,
\qquad
\theta_{(n)}<0. \tag{2.400}$$

Which null direction is labeled outgoing must be fixed by context.

## 2.262 Marginally outer trapped tube {#section-2-262}

A hypersurface foliated by marginal leaves is

$$\mathcal T=\bigcup_{v}S_v,
\qquad
\theta_{(\ell)}\big|_{S_v}=0. \tag{2.401}$$

The causal character of the tube distinguishes different horizon notions.

## 2.263 Raychaudhuri evolution {#section-2-263}

For an affinely parameterized hypersurface-orthogonal null congruence,

$$\frac{d\theta}{d\lambda}
=-\frac12\theta^2-\sigma_{ab}\sigma^{ab}-R_{ab}k^ak^b. \tag{2.402}$$

Twist and non-affinity terms must be restored when the stated assumptions do not hold.

## 2.264 Null convergence condition {#section-2-264}

Classical focusing uses

$$R_{ab}k^ak^b\ge0. \tag{2.403}$$

Equation (2.403) is a geometric energy-condition form. Quantum or effective violations require separate treatment.



<!-- ATLAS-BEGIN AERA-V02-0166 -->
<figure class="atlas-figure" id="figure-2-72" data-atlas-id="AERA-V02-0166">
<img src="../assets/derived/eed486ce7dc0afac9ca5b4c11616a85b5ee63600e918a691137072f4bd0b339b.svg" style="width:100%" alt="Focusing is an area contraction" />
<figcaption><strong>Figure 2.72. Focusing is an area contraction.</strong> The displayed congruence sets shear, twist and R<sub>ab</sub> k<sup>a</sup> k<sup>b</sup> to zero and starts at θ(0)=-1 in a declared affine normalization. Raychaudhuri then gives θ=-1/(1-λ/2) and the area law gives $A/A_0=(1-\lambda/2)^2$ for 0≤λ&lt;2. The cone-like display encodes shrinking two-dimensional cross-sections; it is not a spacetime embedding. Its caustic at λ=2 ends this smooth congruence chart. Negative additional focusing terms can strengthen a focusing bound, but this example alone does not establish a singularity theorem or geodesic incompleteness. <span class="figure-conditions">Conditions: Affine, hypersurface-orthogonal, shear-free null congruence; zero Ricci contraction; Initial expansion -1; affine units arbitrary; no continuation through the caustic is drawn.</span> <span class="figure-status">Exact mathematical null-congruence example.</span> <a class="figure-section" href="#section-2-264">§2.264</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0166 -->

## 2.265 Area variation {#section-2-265}

Along a null generator,

$$\frac{d}{d\lambda}\log\sqrt{q}=\theta. \tag{2.404}$$

It relates expansion to local cross-sectional area change.

## 2.266 Dynamical horizon {#section-2-266}

A standard dynamical-horizon signature is summarized by

$$\operatorname{sign}(g|_{\mathcal H_D})=(+,+,+),
\qquad
\theta_{(\ell)}=0,
\quad
\theta_{(n)}<0. \tag{2.405}$$

Equation (2.405) holds for a spacelike foliated horizon. Precise regularity and outer conditions remain part of the definition.



<!-- ATLAS-BEGIN AERA-V02-0168 -->
<figure class="atlas-figure" id="figure-2-73" data-atlas-id="AERA-V02-0168">
<img src="../assets/derived/e2c041d19858cdae26d3812abe94354b3dfd8904ebd65889039d57c7a07f1b13.svg" style="width:95%" alt="Stationary and growing marginal tubes" />
<figcaption><strong>Figure 2.73. Stationary and growing marginal tubes.</strong> A declared Vaidya-type line element ds²=-(1-2m(v)/r)dv²+2dvdr+r²dΩ² gives marginal round leaves r<sub>H</sub>=2m(v). The pullback is ds<sub>H</sub>²=4m′dv²+r<sub>H</sub>²dΩ²: m′&gt;0 makes this tube spacelike while m′=0 gives a null stationary tube. The models use m=1 and m=1+0.12v on 0≤v≤3; their cross-sectional areas are 16πm². Their displayed Euclidean tube shape only illustrates the changing areas. For these null normals θ<sub>(n)</sub>=-2/r and the outer derivative of θ<sub>(ℓ)</sub> is negative on the tube. Full isolated-horizon or dynamical-horizon definitions retain the source regularity, field-equation and invariance assumptions. The variable-mass metric is a declared teaching example, not an asserted native solution. <span class="figure-conditions">Conditions: G=c=1; ingoing spherical metric explicitly supplied; the associated stress would be ingoing null dust; Display v-axis is a parameter in a Euclidean diagram and does not itself determine causal character.</span> <span class="figure-status">Declared conventional metric example with calculated induced signature.</span> <a class="figure-section" href="#section-2-266">§2.266</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0168 -->

## 2.267 Outer trapping condition {#section-2-267}

One future-outer condition is

$$\mathcal L_n\theta_{(\ell)}<0. \tag{2.406}$$

It distinguishes an outer trapping horizon from other marginal tubes.

## 2.268 Cauchy horizon {#section-2-268}

For initial data on a partial Cauchy surface Sigma, the future Cauchy horizon is

$$H^{+}(\Sigma)=\overline{D^{+}(\Sigma)}\setminus I^{-}(D^{+}(\Sigma)). \tag{2.407}$$

Equation (2.407) holds in a standard causal-set convention. It concerns predictability from initial data rather than local trapping.

## 2.269 Event and apparent boundaries {#section-2-269}

The global and slicing-dependent boundaries are schematically distinct,

$$\mathcal H^{+}=\partial J^{-}(\mathscr I^{+}),
\qquad
\mathcal A_t=\partial_{\Sigma_t}\!\left(\bigcup_{S\in\mathscr S_{\mathrm{out}}}\operatorname{Int}_{\Sigma_t}(S)\right). \tag{2.408}$$

Equation (2.408) is a comparison schema. The apparent-horizon expression depends on the chosen foliation.

Here $\mathscr S_{\mathrm{out}}$ is the declared class of admitted outer-trapped surfaces. In the second expression, take the boundary in $\Sigma_t$ of the union of regions enclosed by the admitted outer-trapped surfaces, with a specified outward direction and asymptotic/outer boundary. A boundary of an untyped set of surfaces is not a hypersurface definition by itself. In the present GR realization, the metric of the "Typed closure contract" section of "Gravity-Matter Closure" supplies local null cones and expansions where smooth and nondegenerate. Local geometry alone does not determine $\mathscr I^+$ or the global event horizon, and a native Time Shell is not automatically any of these horizon types.

## 2.270 Cosmological horizon scale {#section-2-270}

For a Robertson-Walker expansion, the comoving particle-horizon scale is

$$\chi_p(t)=\int_{t_i}^{t}\frac{dt'}{a(t')}. \tag{2.409}$$

Cosmological, particle, black-hole, and white-horizon terms must not be collapsed into one geometry.



<!-- ATLAS-BEGIN AERA-V02-0171 -->
<figure class="atlas-figure" id="figure-2-74" data-atlas-id="AERA-V02-0171">
<img src="../assets/derived/35d62899db68665cd08afa50c65ecc1bf3fca9ece72563d86c0784936e6df8ee.svg" style="width:100%" alt="Expansion changes the particle-horizon scale" />
<figcaption><strong>Figure 2.74. Expansion changes the particle-horizon scale.</strong> The source particle-horizon integral is evaluated for a(t)=t<sup>p</sup> with p=1/2, 2/3 and 1, using the same nonzero lower limit t<sub>i</sub>=0.05 and normalization a(1)=1. The proper distance on a same-time Robertson-Walker slice is a(t)χ<sub>p</sub>(t). A finite lower limit is essential for the p=1 example: this plot does not claim a finite particle horizon when that model is extended to t<sub>i</sub>=0. No scale factor here is selected as the native cosmology, and these particle-horizon distances are distinct from a Hubble radius or black-hole horizon. <span class="figure-conditions">Conditions: c=1; declared time units; a(1)=1; finite initial epoch t<sub>i</sub>=.05.</span> <span class="figure-status">Calculated conditional scale-factor examples.</span> <a class="figure-section" href="#section-2-270">§2.270</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0171 -->

## 2.271 Area-encoding template {#section-2-271}

A conventional horizon-information relation is

$$S_H=\frac{A_H}{4G\hbar}. \tag{2.410}$$

Equation (2.410) gives a smooth semiclassical entropy in the stated family. It supplies neither a Module 15 encoding law nor a derivation of the thermodynamic limit from the discrete data in (2.157–158).

Here $c=k_B=1$. The native entropy account uses $k_B\ln \mathrm{HorCount}$ and the explicit microconfiguration constraint in the "Bekenstein-Hawking entropy" section of "Black-Hole Thermodynamics and Radiation"; it is not inferred solely from the geometric area relation.

## 2.272 Interpretation and scope {#section-2-272}

Horizons depend on their geometric definition and, where relevant, the chosen foliation. Surface data, causal type and global accessibility therefore require separate arguments. A trapped-surface calculation alone does not determine every global horizon property.

## 2.273 Static spherical ansatz {#section-2-273}

A static spherical line element may be written

$$ds^2=-f(r)dt^2+f(r)^{-1}dr^2+r^2d\Omega^2. \tag{2.411}$$

The field equations and source content determine the function f.

This is the restricted reciprocal-coefficient ansatz in areal radius. A general static spherical metric instead has independent functions $-e^{2\Phi(r)}dt^2+e^{2\Lambda(r)}dr^2+r^2d\Omega^2$; spherical symmetry alone does not imply $e^{2\Phi}e^{2\Lambda}=1$. The vacuum and electromagnetic families displayed below satisfy the required extra field-equation condition in their stated domains.

## 2.274 Schwarzschild function {#section-2-274}

For the asymptotically flat vacuum family,

$$f_{\mathrm S}(r)=1-\frac{2GM}{r}. \tag{2.412}$$

Equation (2.412) holds in the usual relativistic units.

## 2.275 Charged spherical family {#section-2-275}

For an electromagnetic charge in a conventional normalization,

$$f_{\mathrm{RN}}(r)
=1-\frac{2GM}{r}+\frac{GQ^2}{r^2}. \tag{2.413}$$

Charge conventions and electromagnetic units must accompany the metric.

## 2.276 Rotating vacuum family {#section-2-276}

Kerr geometry is organized by

$$\Delta_{\mathrm K}(r)=r^2-2GMr+a^2. \tag{2.414}$$

Rotation changes the causal and horizon structure relative to the static family.

## 2.277 Charged rotating family {#section-2-277}

The Kerr-Newman horizon polynomial is

$$\Delta_{\mathrm{KN}}(r)=r^2-2GMr+a^2+GQ^2. \tag{2.415}$$

Equation (2.415) holds in the same normalization as equation (2.413).

## 2.278 Family horizons {#section-2-278}

The charged rotating horizon radii are

$$r_{\pm}=GM\pm\sqrt{G^2M^2-a^2-GQ^2}. \tag{2.416}$$

The outer, inner, extremal, and over-extremal cases must remain distinct.

## 2.279 Extremality bound {#section-2-279}

Real stationary horizons require

$$a^2+GQ^2\le G^2M^2. \tag{2.417}$$

Equality is extremal and does not inherit every property of the nonextremal family.

## 2.280 Cosmological extension {#section-2-280}

A static Schwarzschild-de Sitter function is

$$f_{\mathrm{SdS}}(r)
=1-\frac{2GM}{r}-\frac{\Lambda r^2}{3}. \tag{2.418}$$

Black-hole and cosmological roots belong to different horizon roles.



<!-- ATLAS-BEGIN AERA-V02-0174 -->
<figure class="atlas-figure" id="figure-2-75" data-atlas-id="AERA-V02-0174">
<img src="../assets/derived/73f9ddb4b4ac18633307347d56e15c99023d4c3970ff9f9771cfd4c246ef14dc.svg" style="width:100%" alt="Two static roots, two horizon roles" />
<figcaption><strong>Figure 2.75. Two static roots, two horizon roles.</strong> The reciprocal static ansatz uses f(r)=1-2M/r-Λr²/3 with G=c=M=1. For Λ=0.04 its two positive roots bracket the static region f&gt;0. Varying Λ shows the black-hole and cosmological radii approaching the double root r=3M at ΛM²=1/9. The formula κ<sub>h</sub>=|f′(r<sub>h</sub>)|/2 is tied to the specified static Killing-time normalization and applies to simple roots; the degenerate limit requires separate treatment. This conventional family comparison does not select a native cosmological solution. <span class="figure-conditions">Conditions: G=c=M=1; reciprocal static ansatz supplied; Λ&gt;0; Standard static time convention is used without claiming an asymptotically flat normalization.</span> <span class="figure-status">Calculated conventional Schwarzschild-de Sitter example.</span> <a class="figure-section" href="#section-2-280">§2.280</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0174 -->

## 2.281 Killing horizon {#section-2-281}

A Killing horizon generated by xi satisfies

$$\xi^a\xi_a\big|_{\mathcal H}=0,
\qquad
\nabla_a(\xi^b\xi_b)=-2\kappa\xi_a. \tag{2.419}$$

The normalization of xi fixes the associated surface gravity.

## 2.282 Apparent horizon {#section-2-282}

On a chosen slice, a marginal outer surface is located by

$$\theta_{(\ell)}=0,
\qquad
\theta_{(n)}<0. \tag{2.420}$$

Its foliation dependence distinguishes it from a global event horizon.

## 2.283 Boundary variational term {#section-2-283}

Use the boundary convention of §2.30. On each smooth non-null piece let $n$ be the outward unit normal, $\epsilon_n=g(n,n)=\pm1$ and $h$ the induced metric. Write $K=h^{\mu\nu}\nabla_\mu n_\nu$ with $h^{\mu\nu}=g^{\mu\nu}-\epsilon_n n^\mu n^\nu$. With $G$ denoting Newton’s constant, the Gibbons–Hawking–York contribution from these pieces is

$$S_{\mathrm{GHY}}
=\frac{1}{8\pi G}\int_{\partial M}\epsilon_n K\sqrt{|h|}\,d^3x. \tag{2.421}$$

The sign factor is positive on timelike pieces and negative on spacelike pieces. Null pieces and joints require separate terms. The ADM convention for extrinsic curvature remains as defined in its own section.



<!-- ATLAS-BEGIN AERA-V02-0177 -->
<figure class="atlas-figure" id="figure-2-76" data-atlas-id="AERA-V02-0177">
<img src="../assets/derived/2ea903e01656dfeb5b9fe304b1ff1492bb23df2114a0157ac51ba0fa8bf54511.svg" style="width:100%" alt="The boundary term measures extrinsic curvature" />
<figcaption><strong>Figure 2.76. The boundary term measures extrinsic curvature.</strong> For flat spacetime in spherical coordinates, choose the timelike boundary r=R over a duration T and the outward spacelike unit normal. With the displayed sign convention K=2/R and the spherical boundary measure integrates to 4πR²T. The source Gibbons-Hawking-York expression therefore gives S<sub>GHY</sub>=RT/G for this boundary contribution. The two curves show K=2/R and GS<sub>GHY</sub>/T=R in declared numerical units. The worldtube display suppresses one sphere angle; it does not turn the horizon into a material cylinder. Reversing the boundary orientation changes the sign. Null boundaries require a different boundary treatment. <span class="figure-conditions">Conditions: Timelike worldtube r=R; outward spacelike unit normal; K=∇<sub>a</sub> n<sup>a</sup>; G=T=1 in numerical curves; other caps and reference-subtraction terms are outside this isolated boundary contribution.</span> <span class="figure-status">Exact declared flat-spacetime boundary calculation.</span> <a class="figure-section" href="#section-2-283">§2.283</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0177 -->

## 2.284 Surface gravity for static roots {#section-2-284}

Here $r_h$ is a simple zero of the metric function $f$ in (2.411), so $f(r_h)=0$ and $f'(r_h)\ne0$. With the stated time normalization, $\kappa_h$ is the nonnegative magnitude of the surface gravity at that horizon.

For a simple root $r_h$ of equation (2.411),

$$\kappa_h=\frac12\left|f'(r_h)\right|. \tag{2.422}$$

Equation (2.422) holds under a standard time normalization.

## 2.285 Null-geodesic potential {#section-2-285}

Equatorial null motion can be organized by

$$\dot r^2+V_{\mathrm{eff}}(r;E,L)=0. \tag{2.423}$$

The potential is solution- and coordinate-dependent, while observable lensing quantities require invariant interpretation.



<!-- ATLAS-BEGIN AERA-V02-0179 -->
<figure class="atlas-figure" id="figure-2-77" data-atlas-id="AERA-V02-0179">
<img src="../assets/derived/03564497d7d161badf8e0f63e2d8b19f2e480b6b3603d74988fd277b0cb24e61.svg" style="width:100%" alt="The photon barrier sets a critical shadow scale" />
<figcaption><strong>Figure 2.77. The photon barrier sets a critical shadow scale.</strong> The Schwarzschild null radial equation is written as $\dot r$²+L²f/r²-E²=0, with f=1-2M/r. The plotted reduced barrier f/r² has its maximum at r<sub>ph</sub>=3M and second derivative -2/(81M⁴), so the circular null orbit is unstable. It gives b<sub>c</sub>=3√(3)M and the distant small-angle scale θ<sub>sh</sub>≈b<sub>c</sub>/D. The dark sphere depicts the areal horizon radius 2M, teal curves depict the photon sphere radius 3M, and the separate orange plane is an impact-parameter screen with radius b<sub>c</sub>. That screen is not a third physical shell. No accretion flow, emitted image or instrument response is modeled. <span class="figure-conditions">Conditions: G=c=M=1; static spherical metric; distant observer and small-angle relation; Euclidean spheres only compare areal and impact scales; no spacetime isometric embedding is claimed.</span> <span class="figure-status">Calculated conventional Schwarzschild comparison.</span> <a class="figure-section" href="#section-2-285">§2.285</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0179 -->

## 2.286 Circular photon orbit {#section-2-286}

A circular null orbit satisfies

$$V_{\mathrm{eff}}(r_{\mathrm{ph}})=0,
\qquad
V'_{\mathrm{eff}}(r_{\mathrm{ph}})=0. \tag{2.424}$$

Stability additionally depends on the second derivative.

## 2.287 Shadow boundary {#section-2-287}

For a static spherical geometry, a critical impact parameter may be written

$$b_c^2=\frac{r_{\mathrm{ph}}^2}{f(r_{\mathrm{ph}})}. \tag{2.425}$$

Equation (2.425) holds under the stated symmetry assumptions. The Event Horizon Telescope object is an observational construction, not evidence that any particular aera deviation was measured.

## 2.288 Singularity-theorem implication {#section-2-288}

The classical focusing logic may be summarized as

$$\mathrm{Trapped\,Surface}
+\mathrm{Causality}
+\mathrm{Convergence}
\Longrightarrow\mathrm{Geodesic\,Incompleteness}. \tag{2.426}$$

Equation (2.426) is a theorem schema. Complete hypotheses, theorem variants, and conclusions must be supplied for a proof claim.

## 2.289 Interpretation and scope {#section-2-289}

For each admitted metric with its complete source and boundary data, the Genesis--GR attachment preserves the geometry and typed horizon and curvature calculations, as shown in the "Typed closure contract" section of "Gravity-Matter Closure". A coordinate pole requires a suitable regular chart before this smooth-domain statement is used. This correspondence does not prove that a native fixed point realizes every charged or rotating family, nor permit a source to be defined retrospectively by a desired metric.

The established solution families provide precise conditional comparisons. Native selection of a particular family and its observational consequences require further dynamical and measurement input.

## 2.290 Thermal signature {#section-2-290}

In units with the speed of light and Boltzmann constant equal to one, the conventional stationary semiclassical temperature for the outer black-hole horizon with the stated normalization and nonnegative surface gravity is

$$T_H=\frac{\hbar\kappa_H}{2\pi}. \tag{2.427}$$

A temperature construction does not by itself specify detector response, backreaction, or an evaporation endpoint.

## 2.291 Isolated horizon {#section-2-291}

An isolated-horizon cross-section has vanishing outgoing expansion,

$$\theta_{(\ell)}\big|_{\mathcal H_{\mathrm{iso}}}=0. \tag{2.428}$$

The complete definition also requires causal, field-equation, and invariance conditions.

## 2.292 No local area flux {#section-2-292}

For an equilibrium isolated horizon,

$$\mathcal L_{\ell}A_H=0. \tag{2.429}$$

Equation (2.429) holds under the isolated-horizon assumptions. It differs from a dynamical horizon with nonzero flux.

## 2.293 Horizon first law {#section-2-293}

A local equilibrium variation is organized as

$$\delta E_H
=\frac{\kappa_H}{8\pi G}\delta A_H
+\Omega_H\delta J_H+\Phi_H\delta Q_H. \tag{2.430}$$

Equation (2.430) presupposes admissible equilibrium variations, a fixed normalization convention, compatible boundary conditions and an integrable first-law form defining the horizon energy. The Kerr example below supplies such an energy explicitly.



<!-- ATLAS-BEGIN AERA-V02-0183 -->
<figure class="atlas-figure" id="figure-2-78" data-atlas-id="AERA-V02-0183">
<img src="../assets/derived/456714eafeac1b8aa0c66242da7cb6f04cb4d592b053ec06d913f32865e8af92.svg" style="width:100%" alt="The first law is a tangent relation" />
<figcaption><strong>Figure 2.78. The first law is a tangent relation.</strong> For the uncharged Kerr family with G=c=1, eliminating the horizon radius gives M(A,J)=√(A/(16π)+4πJ²/A) on the outer-horizon branch A≥8π|J|. Its tangent obeys dM=(κ/8π)dA+ΩdJ. At A=56, J=0.6 the bars evaluate the two terms for dA=1 and dJ=0.05; the total is a first-order variation, not a finite exact mass difference. The entropy-area and temperature relations below are the conventional stationary semiclassical formulas with k<sub>B</sub>=1. They do not recover a native microstate count or imply evaporation dynamics. The source native information tuple remains separately typed and is not calculated by this surface. <span class="figure-conditions">Conditions: Uncharged stationary Kerr outer-horizon branch; G=c=k<sub>B</sub>=1 and the usual Killing normalization; A∈[26,100], |J|≤1; tangent point A=56,J=.6; thermodynamic relations retain ħ symbolically.</span> <span class="figure-status">Calculated conventional equilibrium and semiclassical relations.</span> <a class="figure-section" href="#section-2-293">§2.293</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0183 -->

## 2.294 Horizon restriction {#section-2-294}

HorIncl embeds the horizon in the ambient manifold.

A bulk phase field restricts to a horizon by pullback,

$$\phi_H=\mathrm{HorIncl}^{*}\phi,
\qquad
\mathrm{HorIncl}:\mathcal H\hookrightarrow M. \tag{2.431}$$



HorizonEvol at time t would evolve a horizon state within its own state space.

<!-- ATLAS-BEGIN AERA-V02-0184 -->
<figure class="atlas-figure" id="figure-2-79" data-atlas-id="AERA-V02-0184">
<img src="../assets/derived/a4b55a7e464a3cfe4510b6fbc185f5326504b766da36f02400d1d2d3a8fa8f22.svg" style="width:100%" alt="Restricting a field supplies surface data" />
<figcaption><strong>Figure 2.79. Restricting a field supplies surface data.</strong> A declared scalar field φ(x,y,z)=xz+0.3y is restricted to the unit sphere by its inclusion map. The left surface and right angular chart show the same function φ<sub>S</sub>(θ,φ)=sinθ cosθ cosφ+0.3 sinθ sinφ. This is a concrete pullback example; the sphere is not asserted to be a native or physical horizon. Adding any multiple of x²+y²+z²−1 to the field leaves its restriction unchanged. The pullback therefore determines no unique bulk field. HorizonEvol(t) and the White-horizon survival map S<sub>W</sub> require independent evolution data, boundary laws and conservation conditions. Neither a transition nor a microscopic state count follows from restriction. <span class="figure-conditions">Conditions: Unit-sphere inclusion into Euclidean spatial coordinates; declared polynomial scalar field; Colors encode scalar value, not native basins or energy; No White-State Core evolution or survival law is inferred.</span> <span class="figure-status">Calculated restriction of the specified scalar field.</span> <a class="figure-section" href="#section-2-294">§2.294</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0184 -->

## 2.295 Restricted evolution {#section-2-295}

HorSpace is the space of horizon states on which the proposed time-dependent evolution would act.

A native horizon dynamics would require an operator

$$\mathrm{HorizonEvol}(t):\mathrm{HorSpace}\longrightarrow\mathrm{HorSpace}. \tag{2.432}$$

Equation (2.432) is a typing schema. Domain, generator, boundary conditions, and conservation properties remain absent.

## 2.296 White-horizon survival map {#section-2-296}

The historical survival question can only be formalized after specifying

$$\mathcal S_W:\mathcal X_{\mathrm{in}}
\longrightarrow\mathcal X_{\mathrm{surv}}. \tag{2.433}$$

Equation (2.433) is a map schema. It is not a recovered transition law or proof that a white horizon exists.

## 2.297 Ringdown signal {#section-2-297}

A linear ringdown model is

$$h(t)=\sum_nA_ne^{-t/\tau_n}\cos(\omega_nt+\varphi_n). \tag{2.434}$$

Mode content and amplitudes depend on the background and excitation.



<!-- ATLAS-BEGIN AERA-V02-0188 -->
<figure class="atlas-figure" id="figure-2-80" data-atlas-id="AERA-V02-0188">
<img src="../assets/derived/13f0a20b9e25d67d08fa19cc3fed61e9b21086f12d64a5152c42522ff736902f.svg" style="width:100%" alt="Ringdown as a sum of damped modes" />
<figcaption><strong>Figure 2.80. Ringdown as a sum of damped modes.</strong> The two-mode source template is evaluated with (A,ω,τ,φ)=(1,2,6,0) and (0.35,3.1,2.8,0.7), in arbitrary declared time and amplitude units. Each term decays exponentially and the complex frequencies lie in the lower half-plane for the exp(-iΩt) convention. These numbers are illustrative choices, not computed black-hole quasinormal frequencies or recovered detector data. A physical application still needs a specified background, perturbation problem, excitation and instrument response. <span class="figure-conditions">Conditions: Explicit two-mode amplitudes, phases, frequencies and damping times as stated; No data fitting or native-to-observer calibration.</span> <span class="figure-status">Calculated illustrative signal template.</span> <a class="figure-section" href="#section-2-297">§2.297</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0188 -->

## 2.298 Quasinormal frequencies {#section-2-298}

The complex frequencies are written

$$\Omega_n=\omega_n-\frac{i}{\tau_n}. \tag{2.435}$$

Stability convention requires positive damping time.

## 2.299 Shadow scale {#section-2-299}

A geometric angular scale is

$$\theta_{\mathrm{sh}}\simeq\frac{b_c}{D}. \tag{2.436}$$

Equation (2.436) holds in a small-angle approximation. Astrophysical transfer and instrument response are additional layers.

## 2.300 Gravitational redshift {#section-2-300}

For static observers in a static metric,

$$1+z=\sqrt{\frac{-g_{tt}(r_{\mathrm{obs}})}{-g_{tt}(r_{\mathrm{em}})}}. \tag{2.437}$$

Observer motion and nonstationarity require a more general frequency ratio.



<!-- ATLAS-BEGIN AERA-V02-0186 -->
<figure class="atlas-figure" id="figure-2-81" data-atlas-id="AERA-V02-0186">
<img src="../assets/derived/b6c60613ef435408f84e8f77ae3deb86915e50ed1d2d355ecada40e61a0bfd38.svg" style="width:100%" alt="Static gravitational redshift" />
<figcaption><strong>Figure 2.81. Static gravitational redshift.</strong> The source static-observer formula is evaluated in Schwarzschild with an observer at r<sub>obs</sub>=10M and an emitter outside 2M. The two illustrative wave traces compare the proper frequencies of static clocks at r<sub>em</sub>=3M and r<sub>obs</sub>=10M, giving ν<sub>em</sub>/ν<sub>obs</sub>=√(0.8/(1/3))≈1.549. Their horizontal axis is the respective local clock, not a single global time trace. The growing ratio near 2M is a limit of static observers; a static worldline on the horizon is not included. Moving emitters or nonstationary geometries need the general observer-frequency calculation. <span class="figure-conditions">Conditions: G=c=M=1; Schwarzschild exterior; static emitter and receiver; Wave amplitudes and arbitrary emission frequency are illustrative, and no observed spectrum is claimed.</span> <span class="figure-status">Calculated conventional static redshift.</span> <a class="figure-section" href="#section-2-300">§2.300</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0186 -->

## 2.301 Tidal signature {#section-2-301}

Geodesic deviation obeys

$$\frac{D^2\xi^{\mu}}{D\tau^2}
=-R^{\mu}{}_{\nu\rho\sigma}
u^{\nu}\xi^{\rho}u^{\sigma}. \tag{2.438}$$

It connects curvature to measurable relative acceleration.



<!-- ATLAS-BEGIN AERA-V02-0189 -->
<figure class="atlas-figure" id="figure-2-82" data-atlas-id="AERA-V02-0189">
<img src="../assets/derived/2d4a3fa7b820277ad15003d9f0e28a3424c03278b76b39f1aa67c728cdf4cf04.svg" style="width:100%" alt="Tidal curvature stretches one direction" />
<figcaption><strong>Figure 2.82. Tidal curvature stretches one direction.</strong> In a local orthonormal freely falling frame for radial Schwarzschild motion, the geodesic-deviation acceleration operator is (GM/r³)diag(2,-1,-1): radial separations stretch while the two transverse separations squeeze. The diagram applies the exaggerated infinitesimal map I+ε diag(2,-1,-1) with ε=0.15 to a unit sphere to make the eigenvectors visible. This finite illustrative map is not an integrated worldtube or an exact finite-time deformation. The right curves give the actual local eigenvalues as functions of areal radius for G=c=M=1. Their trace is zero in the vacuum exterior. <span class="figure-conditions">Conditions: Schwarzschild geometry, radial freely falling orthonormal frame; short-time local geodesic deviation; ε=.15 is a display exaggeration; no body size, material response or instrument is assigned.</span> <span class="figure-status">Calculated conventional local tidal example.</span> <a class="figure-section" href="#section-2-301">§2.301</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0189 -->

## 2.302 Curvature invariant {#section-2-302}

For Schwarzschild geometry,

$$K=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
=\frac{48G^2M^2}{r^6}. \tag{2.439}$$

It distinguishes the curvature singularity from the regular horizon.



<!-- ATLAS-BEGIN AERA-V02-0187 -->
<figure class="atlas-figure" id="figure-2-83" data-atlas-id="AERA-V02-0187">
<img src="../assets/derived/720da8f0b72845512e2d4f761cc5d42bd1274fa55d051d052a59a64fc09a6b55.svg" style="width:100%" alt="A regular horizon and a curvature singularity" />
<figcaption><strong>Figure 2.83. A regular horizon and a curvature singularity.</strong> The Schwarzschild Kretschmann invariant K=48G²M²/r⁶ is finite at r=2GM and diverges as r tends to zero. In the same family the static-coordinate coefficient g<sub>rr</sub>=(1-2GM/r)<sup>−1</sup> diverges at the horizon. The two panels therefore distinguish an invariant singularity from failure of that particular chart. The horizon becomes regular in an appropriate extension; the plot is not a proof of a native microscopic continuation through r=0. <span class="figure-conditions">Conditions: G=c=M=1; nonzero Schwarzschild mass; Log axes in the invariant panel; the coordinate panel only shows the exterior.</span> <span class="figure-status">Calculated conventional curvature and coordinate comparison.</span> <a class="figure-section" href="#section-2-302">§2.302</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0187 -->

## 2.303 Echo-delay template {#section-2-303}

A near-horizon reflecting structure may produce a delay scaling as

$$\Delta t_{\mathrm{echo}}
\sim2\left|r_*(r_{\mathrm{barrier}})-r_*(r_0)\right|. \tag{2.440}$$

Equation (2.440) is a phenomenological template. It is not evidence that echoes or a reflecting surface were observed.



<!-- ATLAS-BEGIN AERA-V02-0190 -->
<figure class="atlas-figure" id="figure-2-84" data-atlas-id="AERA-V02-0190">
<img src="../assets/derived/101c12a94a51440b33563db0263c51f05630121699d55ec7271334a4873c186a.svg" style="width:95%" alt="A reflecting-boundary echo is conditional" />
<figcaption><strong>Figure 2.84. A reflecting-boundary echo is conditional.</strong> The supplied delay schema is evaluated using the Schwarzschild tortoise coordinate r<sub>*</sub>=r+2M log(r/(2M)-1), a declared barrier at 3M, and an assumed reflector at r<sub>0</sub>=2M(1+ε). The curve is 2|r<sub>*</sub>(3M)-r<sub>*</sub>(r<sub>0</sub>)| in M units for 10<sup>−6</sup>≤ε≤0.1. It illustrates the logarithmic delay growth as a hypothetical reflector approaches the horizon. No reflecting boundary, reflection coefficient, echo waveform or observed echo is supplied or inferred; native horizon dynamics remain separate. <span class="figure-conditions">Conditions: G=c=M=1; Schwarzschild exterior tortoise chart; Hypothetical reflector radius and barrier choice are explicit assumptions, not manuscript discoveries.</span> <span class="figure-status">Calculated phenomenological delay template.</span> <a class="figure-section" href="#section-2-303">§2.303</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0190 -->

## 2.304 Parameter residual {#section-2-304}

A strong-gravity test may use

$$r_i=d_i-m_i(\vartheta). \tag{2.441}$$

Data, covariance, calibration, and model systematics must accompany the residual.



<!-- ATLAS-BEGIN AERA-V02-0191 -->
<figure class="atlas-figure" id="figure-2-85" data-atlas-id="AERA-V02-0191">
<img src="../assets/derived/689888ae95b5d81be65d338a31371eac3d75bf5eedd6c67717cbfa34a0568f0d.svg" style="width:100%" alt="Residuals acquire meaning through covariance" />
<figcaption><strong>Figure 2.85. Residuals acquire meaning through covariance.</strong> The declared synthetic residual r=(0.6,-0.4) and covariance C=$\begin{bmatrix}0.7 & 0.32 \\ 0.32 & 0.4\end{bmatrix}$ define the ellipses r<sup>T</sup> C<sup>−1</sup> r=constant. The covariance is positive definite. The second panel varies C<sub>s</sub>=s²C while holding r fixed: in two dimensions the normalization contributes 4 log s+log det C. Omitting it would reward an arbitrarily inflated covariance. This is a demonstration of the source inference form, not measured residuals or a model comparison. Source, calibration, covariance, instrument systematics and parameter freezing before examining target data remain required; the manuscript states that external-data testing has not been performed. <span class="figure-conditions">Conditions: Explicit two-dimensional residual and positive covariance; Gaussian form only; No external data, fitted parameters or empirical likelihood ratios.</span> <span class="figure-status">Calculated synthetic statistical example.</span> <a class="figure-section" href="#section-2-304">§2.304</a></figcaption>
</figure>
<!-- ATLAS-END AERA-V02-0191 -->

## 2.305 Likelihood comparison {#section-2-305}

For Gaussian residuals,

$$-2\log\mathcal L(\vartheta)
=r^{\mathsf T}C^{-1}r+\mathrm{constant}. \tag{2.442}$$

It supplies an inference form, not an experiment or result.

At fixed dimension the normalization is parameter independent exactly when the covariance determinant is constant. For $C=C(\vartheta)$, retain $\log\det C(\vartheta)$ in the full likelihood and all parameter dependence of the inverse covariance. A constant determinant term cancels from likelihood ratios on this common space even when the covariance varies. The current native parameter record additionally requires its frozen version to precede opening the target data; later choices are post-hoc and cannot count as primary confirmation. External-data testing has not yet been performed. Exact readable geometry, the adopted native tensor sector and the readable helicity laws of §1.42 leave that empirical status unchanged.

## 2.306 Interpretation and scope {#section-2-306}

Strong-gravity signatures become testable only after a spacetime solution, source model and observable map have been supplied. The native horizon constructions and conventional geometric comparisons retain their stated assumptions. A proposed signal must still be propagated through an instrument model and compared with competing explanations.
