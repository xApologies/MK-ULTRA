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

The local signature used for the action formulas below is $(-,+,+,+)$. Where the source writes $\kappa=8\pi G_N/c^4$, $c$ and $G_N$ are retained physical constants; the $c=1$ formulas are used only in that convention. The native propagation coefficient $c_A$ and the integer update depth $n$ are not identified with $c$ and physical time. Native $3+1+1$ organization is likewise not relabeled as five ordinary spatial dimensions.

## 2.2 ER propagation and an exact memory-bearing response {#section-2-2}

### 2.3 An admitted gravitational mode on a fixed ER graph {#section-2-3}

Let $W$ be a finite symmetric, entrywise nonnegative ER adjacency matrix. For the already admitted gravitational-helicon amplitude $\mathsf{HelGrav}[n]$, define

$$\begin{align}
 \mathcal L_{\mathrm{ER}}&=\operatorname{diag}(W\mathbf1)-W,\\
 (\mathcal L_{\mathrm{ER}}\mathbf v)_i&=\sum_jW_{ij}(v_i-v_j),
 \\
 \mathsf D_W&=c_A^2\mathcal L_{\mathrm{ER}}.
\end{align} \tag{2.2}$$

$$\begin{equation}
 \begin{aligned}
 &\mathsf{HelGrav}[n+1]-2\mathsf{HelGrav}[n]+\mathsf{HelGrav}[n-1]\\
 &\qquad+\mathsf D_W\mathsf{HelGrav}[n]=\mathbf J_n.
 \end{aligned}
\end{equation} \tag{2.3}$$

The native source law has $\mathbf J_n=0$. A nonzero $\mathbf J_n$ is an explicitly supplied modal response probe, not a stress--energy tensor. The amplitude notation here is local to this admitted sector: using a scalar graph component does not derive helicity two from an arbitrary oscillator. The display binding $\mathsf{HelGrav}$ is the same gravitational helicon mode used in the extended graviton treatment; its source notation is $H_g$. History remains a separate object. The matrices $\mathsf D_W$ and $\mathsf B_W$ below are explicitly local recurrence auxiliaries.

For the quadratic-form, discrete-action and invariant statements in this subsection, amplitudes and modal drives are real vectors, as in the supplied finite-graph derivation. The quadratic form and constant mode follow directly:

$$\begin{equation}
 \mathbf v^\mathsf T\mathcal L_{\mathrm{ER}}\mathbf v
  =\sum_{i<j}W_{ij}(v_i-v_j)^2\geq0,
 \qquad \mathcal L_{\mathrm{ER}}\mathbf1=0.
\end{equation} \tag{2.4}$$

Self-weights cancel from this Laplacian but remain part of the original network. For fixed endpoint amplitudes, the discrete action

$$\begin{equation}
 S_d=\sum_n\left\{
 \frac12\|\mathsf{HelGrav}[n+1]-\mathsf{HelGrav}[n]\|^2
 -\frac12\mathsf{HelGrav}[n]^\mathsf T\mathsf D_W\mathsf{HelGrav}[n]
 +\mathbf J_n^\mathsf T\mathsf{HelGrav}[n]\right\}
\end{equation} \tag{2.5}$$

realizes Equation (2.3). Indeed, the two neighboring kinetic terms contribute $2\mathsf{HelGrav}[n]-\mathsf{HelGrav}[n-1]-\mathsf{HelGrav}[n+1]$; the remaining derivative is $-\mathsf D_W\mathsf{HelGrav}[n]+\mathbf J_n$. Setting their sum to zero proves the recurrence without a continuum-time approximation. This action is the recorded mathematical realization of the modal recurrence, not a replacement for the total native gravitational action.

For spectral analysis only, complexify this real recurrence. On an eigenmode $\mathcal L_{\mathrm{ER}}\mathbf v=\lambda\mathbf v$, substitution of $\mathsf{HelGrav}[n]=a_{\mathrm{mode}}\exp(-i\omega n)\mathbf v$ gives

$$\begin{equation}
 4\sin^2(\omega/2)=c_A^2\lambda,
 \qquad
 \omega^2=c_A^2\lambda+O(\lambda^2)
 \quad\text{at fixed }c_A\text{ and small }\lambda.
\end{equation} \tag{2.6}$$

Writing $\eta=c_A^2\lambda$, the recurrence polynomial is $r^2-(2-\eta)r+1$. It has oscillatory roots for $0<\eta<4$. At $\eta=0$ a solution may be $a+bn$; at $\eta=4$ a repeated root $-1$ permits alternating linear growth. Consequently the zero restoring term is not a theorem that every solution is bounded.

For fixed $W$ and zero drive, the exact invariant is

$$\begin{align}
 \mathcal I_n
 &=\frac12\|\mathsf{HelGrav}[n+1]-\mathsf{HelGrav}[n]\|^2
   +\frac12\mathsf{HelGrav}[n]^\mathsf T\mathsf D_W\mathsf{HelGrav}[n+1],\\
 &=\frac12\mathbf d_n^\mathsf T
       (\mathsf I-\mathsf D_W/4)\mathbf d_n
   +\frac12\mathbf m_n^\mathsf T\mathsf D_W\mathbf m_n,
\end{align} \tag{2.7}$$

where $\mathbf d_n=\mathsf{HelGrav}[n+1]-\mathsf{HelGrav}[n]$ and $\mathbf m_n=(\mathsf{HelGrav}[n+1]+\mathsf{HelGrav}[n])/2$. To verify conservation, the difference of the kinetic terms is $\tfrac12(\mathsf{HelGrav}[n+1]-2\mathsf{HelGrav}[n]+\mathsf{HelGrav}[n-1])^\mathsf T
(\mathsf{HelGrav}[n+1]-\mathsf{HelGrav}[n-1])$. The difference of the remaining terms is $\tfrac12\mathsf{HelGrav}[n]^\mathsf T\mathsf D_W
(\mathsf{HelGrav}[n+1]-\mathsf{HelGrav}[n-1])$. Symmetry and the recurrence cancel them. The second form is nonnegative on the spectral band $0\leq\mathsf D_W\leq4\mathsf I$; endpoint degeneracies still allow the growth just described. This invariant is not assigned an absolute energy unit or identified with a Persistence scalar.

### 2.4 Eliminating an interior without discarding its state {#section-2-4}

Choose a declared shell observation and an interior. For a node partition write $\mathsf{HelGrav}[n]=(\mathbf s_n,\mathbf b_n)$ and $\mathsf B_W=2\mathsf I-\mathsf D_W$. Its block equations are

$$\begin{align}
 \mathbf s_{n+1}&=\mathsf B_{ss}\mathbf s_n-\mathbf s_{n-1}
       +\mathsf B_{si}\mathbf b_n+\mathbf J_{s,n},\\
 \mathbf b_{n+1}&=\mathsf B_{ii}\mathbf b_n-\mathbf b_{n-1}
       +\mathsf B_{is}\mathbf s_n+\mathbf J_{i,n}.
\end{align} \tag{2.8}$$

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

The initial-interior term is not automatically noise. A shell-only second-order law valid for arbitrary hidden initial pairs would require $\mathsf B_{si}=0$: changing $\mathbf b_n$ at fixed shell pair otherwise changes $\mathbf s_{n+1}$ by $\mathsf B_{si}\delta\mathbf b_n$. Conversely that block vanishing decouples the shell. The chosen ports are a candidate realization of part of the Time-Shell interface; this exact elimination does not establish that an arbitrary port selection is the physical projection $\operatorname{ShellRead}_{\mathrm{cl}}$.

### 2.5 Response, inverse response and a controlled reduction {#section-2-5}

For a stationary mode, let $z=4\sin^2(\omega/2)$. The block equation $(\mathsf D_W-z\mathsf I)\widehat{\mathsf{HelGrav}}=\mathbf J$ yields, where the indicated inverse exists,

$$\begin{align}
 \mathsf D_\Sigma(z)
 &=\mathsf D_{ss}-z\mathsf I
    -\mathsf D_{si}(\mathsf D_{ii}-z\mathsf I)^{-1}\mathsf D_{is},\\
 \mathbf J_{\mathrm{eff}}
 &=\mathbf J_s-\mathsf D_{si}(\mathsf D_{ii}-z\mathsf I)^{-1}\mathbf J_i,
 &\mathsf D_\Sigma(z)\mathbf s&=\mathbf J_{\mathrm{eff}},\\
 \mathsf G_\Sigma(z)
 &=\mathsf D_\Sigma(z)^{-1}
   =[(\mathsf D_W-z\mathsf I)^{-1}]_{ss}.
\end{align} \tag{2.11}$$

The first line is obtained by solving the interior block for $\mathbf b$ and substituting it into the shell block. Thus $\mathsf D_\Sigma$ is stiffness, whereas $\mathsf G_\Sigma$ is a propagator; they are not interchangeable. Poles retain their actual initial, boundary and continuation prescriptions.

If every connected interior component touches the boundary and $c_A>0$, $\mathsf D_{ii}$ is positive definite. Put $a_{\min}=\lambda_{\min}(\mathsf D_{ii})$. For $|z|<a_{\min}$,

$$\begin{align}
 \mathsf D_\Sigma(0)
 &=c_A^2((\mathcal L_{\mathrm{ER}})_{ss}-(\mathcal L_{\mathrm{ER}})_{si}(\mathcal L_{\mathrm{ER}})_{ii}^{-1}(\mathcal L_{\mathrm{ER}})_{is}),\\
 \mathsf D_\Sigma(z)
 &=\mathsf D_\Sigma(0)-z\mathsf M_{\mathrm{eff}}+\mathsf R_2(z),
 &\mathsf M_{\mathrm{eff}}&=\mathsf I+\mathsf D_{si}\mathsf D_{ii}^{-2}\mathsf D_{is},\\
 \|\mathsf R_2(z)\|
 &\leq\frac{|z|^2\|\mathsf D_{si}\|^2}
 {a_{\min}^3(1-|z|/a_{\min})}.
\end{align} \tag{2.12}$$

Expand $(\mathsf D_{ii}-z\mathsf I)^{-1}$ as $\mathsf D_{ii}^{-1}+z\mathsf D_{ii}^{-2}
+z^2\mathsf D_{ii}^{-3}(\mathsf I-z\mathsf D_{ii}^{-1})^{-1}$ and substitute to obtain these expressions and the norm bound. The extra inertia is a Gram matrix, so $\mathsf M_{\mathrm{eff}}>0$. There is no uniform static reduction as the interior gap closes.

## 2.6 Continuity closure and the metric readout {#section-2-6}

Keep $q=\delta C$ as native continuity perturbation, rather than a connection difference. The supplied closure and readout are

$$\begin{align}
 q_\star&=\mathcal R_C[m+\mathcal F_g(q_\star)],
 &m&=\delta C_{\mathrm m},\\
 q_0&=\mathcal R_C[m],
 &q_{n+1}&=\mathcal R_C[m+\mathcal F_g(q_n)],\\
 h&=\operatorname{ShellRead}_{\mathrm{cl}}(q_\star),
 &g&=\bar g+h.
\end{align} \tag{2.13}$$

The iteration is a supplied construction when admissible and convergent; its notation is not a convergence or uniqueness proof. The classical display map $\operatorname{ShellRead}_{\mathrm{cl}}$ is the source $\Pi_T$, with the same scope used in the extended graviton treatment. The verified realization direction is Time-Shell projection to metric perturbation. A tensor/TT radiative restriction does not replace the full static metric sector.

At a differentiable branch of fixed points, with the background and other explicit parameters fixed, define

$$\begin{equation}
 B_{\mathrm{resp}}=D\mathcal R_C\big|_{m+\mathcal F_g(q_\star)},
 \qquad
 A=B_{\mathrm{resp}}
                       D\mathcal F_g\big|_{q_\star}.
\end{equation} \tag{2.14}$$

Differentiation gives $\delta q_\star=B_{\mathrm{resp}}\delta m
+A\delta q_\star$. If the bounded inverse exists on the admitted perturbation space, then

$$\begin{equation}
 \delta g=D\operatorname{ShellRead}_{\mathrm{cl}}\big|_{q_\star}
       (\mathsf I-A)^{-1}
       B_{\mathrm{resp}}\delta m.
\end{equation} \tag{2.15}$$

In a Banach realization with $\|A\|<1$, the inverse is its convergent Neumann series. This is a sufficient condition on a supplied instance, not a claimed universal stability bound. Additional explicit source, boundary or background dependence contributes additional derivative terms.

### 2.7 An explicit ER metric realization and its restricted inverse {#section-2-7}

For a supplied phase $\tau:M\to\mathbb R/(2\pi\mathbb Z)$, ER covector array $\Xi_{\mu i}=\xi^{(i)}_\mu$ and chromatic metric contribution, the recovered realization reads

$$\begin{equation}
 g=g^{(0)}+\alpha\,d\tau\,d\tau^\mathsf T
             +g^{(\chi)}+\lambda\Xi W\Xi^\mathsf T.
\end{equation} \tag{2.16}$$

Here $d\tau$ is understood through compatible local lifts of the circular phase. The expression does not reconstruct winding or global phase data from its squared gradient. $\Xi$ has four spacetime rows and one column per ER channel; channel count is not the dimension of the upstream native structure. The covectors and $g^{(\chi)}$ must be supplied by their actual realizations, not fitted retrospectively just to match a desired metric.

Subtract a common reference instance while holding $\Xi$, $\lambda$ and the background fixed. With $v=d\tau$,

$$\begin{equation}
 g=g_{\mathrm{ref}}
   +\alpha(vv^\mathsf T-v_{\mathrm{ref}}v_{\mathrm{ref}}^\mathsf T)
   +\Delta g^{(\chi)}
   +\lambda\Xi(W-W_{\mathrm{ref}})\Xi^\mathsf T.
\end{equation} \tag{2.17}$$

This subtraction prevents adding an already present reference ER contribution twice. It does not set $g^{(\chi)}=0$ merely because a chromatic amplitude vanishes. The local symbols $v$ and $v_{\mathrm{ref}}$ in this subsection are phase-gradient covectors, not History or a new native object. Define the metric remainder

$$\begin{equation}
 \Delta g_{\mathrm{ER}}
 =g-g_{\mathrm{ref}}
 -\alpha(vv^\mathsf T-v_{\mathrm{ref}}v_{\mathrm{ref}}^\mathsf T)
 -\Delta g^{(\chi)}.
\end{equation} \tag{2.18}$$

**Proposition --- Inverse of a fixed four-channel metric map.**

Fix the non-ER context, a nonzero $\lambda$ and a real invertible $4\times4$ array $\Xi$. On symmetric entrywise-nonnegative $W$ producing admitted Lorentzian metrics, Equation (2.17) is inverted by

$$\begin{equation}
 W=W_{\mathrm{ref}}+\lambda^{-1}
               \Xi^{-1}\Delta g_{\mathrm{ER}}\Xi^{-\mathsf T}.
\end{equation} \tag{2.19}$$

The target domain consists exactly of metrics whose recovered weights satisfy these conditions and any further native restrictions.

**Proof.**

Substituting the metric remainder into Equation (2.19) cancels $\lambda$, $\Xi$ and $\Xi^\mathsf T$, leaving $W$. Conversely, substituting the displayed inverse into Equation (2.17) returns $\Delta g_{\mathrm{ER}}$ and therefore $g$. Congruence preserves symmetry. Entrywise nonnegativity and Lorentzian signature are checked on the domain; they do not follow from this cancellation. ◻

For a single constant graph the recovered $W$ must also be constant across the region. More than four channels can leave a nontrivial kernel of $W\mapsto\Xi W\Xi^\mathsf T$. The four-channel theorem is thus not a microscopic uniqueness theorem for all ER networks. Phase, chromatic and other retained fields remain part of the tuple being translated.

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

The displayed phase action fixes the potential normalization used here:

$$\begin{equation}
 S_\tau=-\frac12\int_Md^4x\sqrt{-g}
       \left[\beta g^{\rho\sigma}\partial_\rho\tau\partial_\sigma\tau
                    +V(\tau)\right].
\end{equation} \tag{2.23}$$

For the isolated chromatic sector, take a symmetric field-space metric $G^{ab}(\boldsymbol\chi)$ independent of the spacetime metric under this variation, and

$$\begin{equation}
 \mathcal L_\chi=-\frac12G^{ab}(\boldsymbol\chi)g^{\rho\sigma}
                 \partial_\rho\chi_a\partial_\sigma\chi_b
                 -U(\boldsymbol\chi),
 \qquad S_\chi=\int_Md^4x\sqrt{-g}\,\mathcal L_\chi.
\end{equation} \tag{2.24}$$

Using $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}\,g_{\mu\nu}\delta g^{\mu\nu}$ and holding the fields fixed in the metric variation yields

$$\begin{align}
 T^{(\tau)}_{\mu\nu}
 &=\beta\partial_\mu\tau\partial_\nu\tau
 -\frac12g_{\mu\nu}
       \left[\beta g^{\rho\sigma}\partial_\rho\tau\partial_\sigma\tau
                          +V(\tau)\right],\\
 T^{(\chi)}_{\mu\nu}
 &=G^{ab}(\boldsymbol\chi)\partial_\mu\chi_a\partial_\nu\chi_b
                        +g_{\mu\nu}\mathcal L_\chi.
\end{align} \tag{2.25}$$

For each Lagrangian, the derivative of its kinetic contraction supplies the first term and the determinant variation supplies the displayed metric term. In particular the chromatic sign is the current corrected plus sign. For a homogeneous chromatic field with unit lapse, the same expression gives $T^{(\chi)}_{00}=\tfrac12G^{ab}\dot\chi_a\dot\chi_b+U$.

The displayed phase action selects the potential $W_\tau=V/2$. The complete phase--chromatic variation, interaction stress, kinetic matrix and conservation identity are supplied in the retained treatment of the coupled scalar action. The isolated stress tensor above is its uncoupled restriction; it must not be substituted for the full interacting tensor.

The source retains $S_{ER}$ and the original matter action rather than replacing them by a free-scalar completion or by a target-derived source. Evaluation of their contributions requires their actual functional data and admissible fields. In particular, defining $T=(G+\Lambda g)/\kappa$ would turn a source test into an identity and is not an allowed construction. The exact-GR branch instead carries the independent conditions

$$\begin{equation}
 G_{\mu\nu}[g]+\Lambda g_{\mu\nu}-\kappa T_{\mu\nu}=0,
 \qquad \nabla_\mu T^{\mu\nu}=0,
 \qquad \Delta_{\mathrm{source}}[g,T]=0.
\end{equation} \tag{2.26}$$

Here $\Delta_{\mathrm{source}}$ is the source's projected correction operator, retaining its stable historical identity. These are branch conditions, not consequences of merely writing the fixed point or encoding a metric.

### 2.10 The complete interacting scalar action {#section-2-10}

The operative native phase--chromatic sector is the supplied seven-component action, with all its field dependence retained. Write $u_\mu=\partial_\mu\tau$, $v_{a\mu}=\partial_\mu\chi_a$, and $b^a=G^{ab}(\boldsymbol\chi)\chi_b$. This $b^a$ is a local field-space coefficient, not the native Bandwidth object. On a smooth Lorentzian region of signature $(-+++)$, with $c=1$, the adopted density is

$$\begin{aligned}
\mathcal L_s={}&-\frac\beta2u_\mu u^\mu-W_\tau(\tau)
-\frac12G^{ab}(\boldsymbol\chi)v_{a\mu}v_b{}^\mu-U(\boldsymbol\chi)
-\gamma b^a u_\mu v_a{}^\mu,\\
W_\tau&=\zeta V,\qquad \zeta=\tfrac12\quad\text{for the displayed Module 4 action}.
\end{aligned} \tag{2.27}$$

The separately supplied action with $-V$ has $\zeta=1$. It is an alternative branch with its own declared potential; no universal default changes one branch into the other. The equations below apply to either explicitly selected branch through $W_\tau$. A local real lift of the phase suffices for variation. A global circle-valued phase requires a compatible periodic potential and chart transitions. The seven real chromatic components, symmetric differentiable $G^{ab}$, constant $\beta,\gamma$, and independently varied metric are retained. Boundary terms vanish for compactly supported variations, or must be controlled by an explicit boundary prescription.

The metric variation is obtained before substituting a native metric construction. Differentiating each inverse-metric contraction and using $\delta\sqrt{-g}=-\tfrac12\sqrt{-g}g_{\mu\nu}\delta g^{\mu\nu}$ gives

$$\begin{aligned}
T^{s}_{\mu\nu}={}&\beta u_\mu u_\nu+G^{ab}v_{a\mu}v_{b\nu}
+\gamma b^a(u_\mu v_{a\nu}+u_\nu v_{a\mu})+g_{\mu\nu}\mathcal L_s,\\
T^{\mathrm{mix}}_{\mu\nu}={}&\gamma b^a[u_\mu v_{a\nu}+u_\nu v_{a\mu}-g_{\mu\nu}(u\cdot v_a)].
\end{aligned} \tag{2.28}$$

In particular, the interaction stress cannot be omitted from the total or counted once in each uncoupled sector. The chromatic contribution retains the authorized plus sign $+g_{\mu\nu}\mathcal L_\chi$. This tensor follows from the supplied matter action, without defining it from the Einstein tensor.

Define the residuals by $\delta S_s=\int\sqrt{-g}(\mathrm{EL}_\tau\delta\tau+\mathrm{EL}_{\chi_c}\delta\chi_c)\,d^4x$ at fixed metric. Integration by parts of $\partial\mathcal L_s/\partial u_\mu=-\beta u^\mu-\gamma b^av_a{}^\mu$ yields

$$\mathrm{EL}_\tau=\beta\Box\tau-W_\tau'(\tau)+\gamma\nabla_\mu(b^a\partial^\mu\chi_a)=0. \tag{2.29}$$

For constant $G$, the last term is $\gamma G^{ab}(\chi_b\Box\chi_a+\partial_\mu\chi_b\partial^\mu\chi_a)$. For variable $G$, its derivative also acts on $G^{ab}(\chi)$. Neither term may be dropped merely by changing the normalization of $V$.

For each field coordinate $\chi_c$, let $\partial_c$ mean field-space differentiation. Varying both gradients and all explicit coefficient dependence gives

$$\begin{aligned}
\mathrm{EL}_{\chi_c}={}&\nabla_\mu\big(G^{cb}\partial^\mu\chi_b+\gamma b^c\partial^\mu\tau\big)
-\frac12(\partial_cG^{ab})\partial_\mu\chi_a\partial^\mu\chi_b\\
&-\partial_cU-\gamma(\partial_cb^a)\partial_\mu\tau\partial^\mu\chi_a=0,\\
\partial_cb^a={}&(\partial_cG^{ab})\chi_b+G^{ac}.
\end{aligned} \tag{2.30}$$

The first line's divergence comes from the chromatic gradient variation; the remaining terms arise from $G$, $U$, and $b$. Thus this expression retains the full nonlinear field-space metric dependence. For constant symmetric $G$, expanding the divergence cancels the two mixed first-gradient terms because $G^{ca}=G^{ac}$, leaving

$$\mathrm{EL}_{\chi_c}=G^{cb}\Box\chi_b-\partial_cU+\gamma b^c\Box\tau=0. \tag{2.31}$$

The phase backreaction remains. The originally printed reduced phase--chromatic equations are superseded as equations of motion of (2.27). They are preserved in historical provenance, not simultaneously enforced: at $G=I$, $V=U=0$, $\tau=0$, $\chi_1=x$, with other components zero on a Minkowski patch, both printed residuals vanish whereas (2.29) equals $\gamma$. With $\tau=t^2$ and constant $\chi_1=c$, (2.31) is $-2\gamma c$, again missing from the printed equation. These fixed-background tests establish the action/equation discrepancy; neither configuration is asserted to solve the coupled Einstein equation. No unknown ER term is invented to cancel it.

The full scalar calculation has a compact check. Let $\phi^I=(\tau,\chi_1,\ldots,\chi_7)$, $P=W_\tau+U$, and regard $b$ as its seven-component coefficient column. Then

$$\begin{aligned}
K&=\begin{pmatrix}\beta&\gamma b^{\mathsf T}\\\gamma b&G\end{pmatrix},\qquad
\mathcal L_s=-\tfrac12K_{IJ}\partial_\mu\phi^I\partial^\mu\phi^J-P,\\
\mathrm{EL}_I&=\nabla_\mu(K_{IJ}\partial^\mu\phi^J)
-\tfrac12(\partial_IK_{JL})\partial_\mu\phi^J\partial^\mu\phi^L-\partial_IP.
\end{aligned} \tag{2.32}$$

Here $K$ is an eight-dimensional field-space kinetic matrix, not another spacetime metric. Direct differentiation of $T^s_{\mu\nu}=K_{IJ}\partial_\mu\phi^I\partial_\nu\phi^J+g_{\mu\nu}\mathcal L_s$ gives

$$\nabla^\mu T^s_{\mu\nu}=\mathrm{EL}_I\partial_\nu\phi^I. \tag{2.33}$$

To see the cancellation, differentiate the first gradient product and $\mathcal L_s$: the two second-derivative terms cancel by symmetry of $K$ and commutation of covariant derivatives on scalars. The remaining coefficient derivatives combine into $-\tfrac12\partial_IK_{JL}$ and the divergence in (2.32). This is an off-shell identity. All eight scalar equations imply conservation of this isolated coupled sector; conservation alone cannot imply eight scalar equations because their gradients need not distinguish all residuals. If additional sectors contribute to scalar variations, their residuals and stresses must be added before claiming total on-shell conservation.

Kinetic admissibility is also coupled. At a fixed field point with $G\succ0$, completion of the square gives, for real $u$ and $v\in\mathbb R^7$,

$$\begin{aligned}
\begin{pmatrix}u&v^{\mathsf T}\end{pmatrix}K\binom{u}{v}
&=(v+\gamma G^{-1}bu)^{\mathsf T}G(v+\gamma G^{-1}bu)+\sigma u^2,\\
\sigma&=\beta-\gamma^2b^{\mathsf T}G^{-1}b,
\qquad K\succ0\ \Longleftrightarrow\ G\succ0\ \text{and}\ \sigma>0.
\end{aligned} \tag{2.34}$$

Since $b=G\chi$, $\sigma=\beta-\gamma^2\chi^{\mathsf T}G\chi$. For constant positive-definite $G$, finite positive $\beta$, and nonzero $\gamma$, this restricts the field domain to an ellipsoidal region; it cannot hold on all $\mathbb R^7$. At $\sigma=0$, the kinetic matrix is degenerate, not an ordinary healthy branch. Uniform control requires an admitted field region with a positive lower eigenvalue bound. Positive $G$ and $\beta$ separately do not suffice: $G=I$, $\beta=\gamma=1$, and $\|\chi\|>1$ fail the Schur test.

For an explicit dimensionless illustration, take the already stated diagnostic choice $G=I_7$, $\beta=1$, and choose the first chromatic basis direction parallel to $\chi$. Write $z=|\gamma|\|\chi\|$. Orthogonal chromatic directions contribute six eigenvalues equal to one. The remaining two-dimensional block has characteristic polynomial $(1-k)^2-z^2$, hence eigenvalues $k_\pm=1\pm z$. This reproduces the Schur boundary $z=1$ directly. The example is a field-space calculation, not an inferred physical parameter value or a spacetime trajectory.

![Dimensionless kinetic spectrum for G = I and beta = 1. The two coupled eigenvalues are 1 + z and 1 - z; six transverse eigenvalues remain one. The shaded positive region terminates at degeneracy. No initial or boundary value problem is solved by this field-space diagnostic.](../figures/79adeb33dfff.svg)

Positive kinetic energy is not a proof of a potential minimum, nonlinear stability, global existence or empirical validity. Around a constant stationary background with $\partial_IP=0$, local normal modes use the full potential Hessian and the background kinetic matrix; field-dependent backgrounds also require the derivative and connection terms of (2.32). A full native ER action and its variation remain separate source inputs. No completion of the square is installed as a replacement native scalar or ER model. These results adopt the supplied endpoint action derivation for its specified action, while preserving the current native graviton closure and the restricted represented-readable equivalence of Chapter 2.

## 2.11 Genesis--GR translation and the exact return {#section-2-11}

Let $V_G$ be the admitted real rank-four gravitational bundle with evaluated native metric $k$, selected connection $\mathcal C$, and evaluated source $t_G$. Supply the smooth anchor $a:V_G\to TM$ satisfying $a([u,v]_G)=[au,av]$. In local frames set

$$\begin{equation}
 a(e_a)=(\mathsf A_{\mathrm{fr}})^\mu{}_a\partial_\mu,
 \qquad \mathsf B_{\mathrm{fr}}=\mathsf A_{\mathrm{fr}}^{-1}.
\end{equation} \tag{2.35}$$

The frame matrices are representation context. They are neither native energy nor the Time-Shell projection. Translation acts by $\mathsf A_{\mathrm{fr}}$ on each contravariant slot and $\mathsf B_{\mathrm{fr}}^\mathsf T$ on each covariant slot; the inverse uses $\mathsf B_{\mathrm{fr}}$ and $\mathsf A_{\mathrm{fr}}^\mathsf T$. Thus

$$\begin{align}
 g&=\mathsf B_{\mathrm{fr}}^\mathsf T k\mathsf B_{\mathrm{fr}},
 &k&=\mathsf A_{\mathrm{fr}}^\mathsf T g\mathsf A_{\mathrm{fr}},\\
 T^{\mathrm{up}}&=\mathsf A_{\mathrm{fr}}t_G^{\mathrm{up}}
                      \mathsf A_{\mathrm{fr}}^\mathsf T,
 &t_G^{\mathrm{up}}&=\mathsf B_{\mathrm{fr}}T^{\mathrm{up}}
                      \mathsf B_{\mathrm{fr}}^\mathsf T.
\end{align} \tag{2.36}$$

**Proposition --- Two-way tensor and connection correspondence.**

Under the smooth-domain assumptions stated at the start of this chapter, the maps $\rho$ and $L$ defined slotwise are two-sided on admitted tensor sections and preserve their tensor operations. They intertwine the selected native connection with the Levi--Civita connection of $g$.

**Proof.**

Every upper-slot round trip contains $\mathsf B_{\mathrm{fr}}
\mathsf A_{\mathrm{fr}}$ or its reverse. Every lower-slot round trip has the corresponding transpose identity. These cancel slot by slot, proving $L\rho=\mathrm{id}$ and $\rho L=\mathrm{id}$. A paired upper/lower contraction cancels the same matrices. Addition, products and permutations are preserved by multilinearity; metric inversion is preserved by uniqueness of the inverse.

Define $D_XY=a(\mathcal C_{a^{-1}X}(a^{-1}Y))$. Bracket compatibility and native zero torsion imply $D_XY-D_YX-[X,Y]=0$. Native metric compatibility, with $g(X,Y)=k(a^{-1}X,a^{-1}Y)$, gives $Xg(Y,Z)=g(D_XY,Z)+g(Y,D_XZ)$. Levi--Civita uniqueness therefore gives $D=\nabla^g$ and

$$\begin{equation}
 a(\mathcal C_uv)=\nabla_{au}(av).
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

These follow by differentiating $av$ in Equation (2.37); substitution proves both round trips. For a noncoordinate native frame with $[e_a,e_b]_G=f^c{}_{ab}e_c$, curvature is

$$\begin{equation}
 (\mathcal R_G)_{ab}
 =D_a\mathcal C_b-D_b\mathcal C_a
   +[\mathcal C_a,\mathcal C_b]-f^c{}_{ab}\mathcal C_c.
\end{equation} \tag{2.39}$$

Dropping the final term would silently assume a coordinate frame.

The source curvature commutator translates term by term through Equation (2.37):

$$\begin{equation}
 a(\mathcal R_G(u,v)w)=R^g(au,av)(aw).
\end{equation} \tag{2.40}$$

Contractions therefore give $\rho(\operatorname{Ric}_G)=\operatorname{Ric}[g]$, $\rho(\operatorname{Scal}_G)=R[g]$ and $\rho(\operatorname{Ein}_G)=G[g]$. For matched constant $\Lambda,\kappa$,

$$\begin{equation}
 \rho(\operatorname{Ein}_G+\Lambda_G k-\kappa_Gt_{G,\mathrm{down}})
     =G[g]+\Lambda g-\kappa T.
\end{equation} \tag{2.41}$$

Faithfulness makes zero residual equivalent on the two represented sides. It does not generate a vanishing residual from an unspecified native update.

### 2.12 Flux, conservation and retained matter {#section-2-12}

If local directional flux densities exist, let $\mathsf N_G$ contain four independent conormal probes and $\mathsf F_G$ the corresponding momentum-flux columns. The supplied flux relation and decoder are

$$\begin{equation}
 \mathsf F_G=t_G^{\mathrm{up}}\mathsf N_G,
 \qquad t_G^{\mathrm{up}}=\mathsf F_G\mathsf N_G^{-1}.
\end{equation} \tag{2.42}$$

Under $\mathsf N_{\mathrm{GR}}=\mathsf B_{\mathrm{fr}}^\mathsf T\mathsf N_G$ and $\mathsf F_{\mathrm{GR}}=\mathsf A_{\mathrm{fr}}\mathsf F_G$,

$$\begin{equation}
 T^{\mathrm{up}}\mathsf N_{\mathrm{GR}}
 =\mathsf A_{\mathrm{fr}}t_G^{\mathrm{up}}
     \mathsf A_{\mathrm{fr}}^\mathsf T
     \mathsf B_{\mathrm{fr}}^\mathsf T\mathsf N_G
 =\mathsf F_{\mathrm{GR}}.
\end{equation} \tag{2.43}$$

The flux law, not merely its tensor name, is preserved. A finite total transfer does not supply a smooth pointwise density without the stated refinement hypotheses. Divergence translates as a covector,

$$\begin{equation}
 \rho(\operatorname{Div}_G t_G)_\nu=\nabla^\mu T_{\mu\nu}.
\end{equation} \tag{2.44}$$

Raising the free index is a separate metric operation. For constant couplings, the contracted Bianchi identity and the field equation imply the corresponding conservation equation; variable couplings require their derivative terms. Matter fields are retained independently and are not reconstructed from their total stress tensor.

### 2.13 The represented return does not invert all native history {#section-2-13}

The same intertwiner preserves parallel transport on an admitted path $\gamma$:

$$\begin{equation}
 P_{\mathrm{GR}}(\gamma)
 =\mathsf A_{\mathrm{fr}}(\gamma(1))P_G(\gamma)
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
 \mathcal P_{\mathrm{native}}(N)
 =\bigl(\bar g+\operatorname{ShellRead}_{\mathrm{cl}}(q_\star(N)),\Phi_N,b_N\bigr),
 \qquad I(N)=L_D(\mathcal P_{\mathrm{native}}(N)).
\end{equation} \tag{2.47}$$

Here $\Phi_N$ are the retained original fields and $b_N$ the matched boundary, gauge and unit data. For outputs lying in the reversible smooth domain $D$, $\rho_DI=\rho_DL_D\mathcal P_{\mathrm{native}}=\mathcal P_{\mathrm{native}}$. If $I'$ has the same readout, applying $L_D$ gives $I'=I$. This proves uniqueness of the representation attachment at fixed conventions. It proves neither injectivity of $\mathcal P_{\mathrm{native}}$ nor that every GR solution has a microscopic preimage. Gauge-quotient statements require the maps actually to descend to the chosen equivalence classes.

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

Within a supplied exact-GR branch, Equation (2.41) preserves the field equations, conservation, boundary data and admitted geometric operations. Conventional classical predictions on that same solution domain are therefore correspondences of the represented equations. They do not independently confirm a native ontology or establish microscopic coverage of every classical solution.

## 2.15 The native metric and connection obligations {#section-2-15}

The represented calculations above begin with admitted data. To specify exactly what is required upstream, the supplied native map writes

$$\begin{equation}
 \mathfrak g_G(x;a,b)
 =\mathcal Q_R[\mathcal R_x(a,b),B_x,H_x,\chi_x],
 \qquad \rho_G(\mathfrak g_G)=g.
\end{equation} \tag{2.51}$$

Here $\mathcal R_x$ supplies the relevant native relational data, while $B_x$, $H_x$ and $\chi_x$ retain Bandwidth, History and chirality. In this equation $\mathcal Q_R$ denotes the metric functional, not another quotient bearing the same letters. This is a source definition with a required readout. Writing its arguments does not evaluate the functional or prove that arbitrary smooth metrics occur in its image. The explicit phase and ER constituent formulas in Equation (2.16) are available source constructions; it would also be incorrect to describe all metric construction as absent.

On a supplied smooth realization, the interval pairing reads

$$\begin{equation}
 ds_G^2=\mathfrak g_G(dX,dX),\qquad
 \rho_G(ds_G^2)=g_{\mu\nu}dx^\mu dx^\nu.
\end{equation} \tag{2.52}$$

This statement uses a witnessed differential realization of $dX$. It does not turn every native boundary or event into a spacetime coordinate by notation.

The source's finite connection selector has the form

$$\begin{equation}
 \begin{aligned}
 &\operatorname{AdmLift}_R(y)\subseteq\Pi^{-1}(y),\\
 &\mathcal C_G:(f,x\mid R,B,H,E,\chi)\longmapsto\lambda_{f,x},
 \qquad\lambda_{f,x}\in\operatorname{AdmLift}_{R,B}(f,x).
 \end{aligned}
\end{equation} \tag{2.53}$$

The selected smooth connection used in Equation (2.37) must be the admitted differential realization of that structure. A finite lift selector is not automatically a covariant derivative. Conversely, evaluating a Levi--Civita formula after receiving a metric does not retroactively produce the native selector. This is the precise boundary between the available operation-preserving translator and a complete raw-native attachment algorithm.

## 2.16 ER recovery beyond the four-channel image {#section-2-16}

The four-channel inverse is not the end of the recoverable ER mathematics. Let $\Xi$ now be a real $4\times n$ matrix of row rank four, with $n\geq4$. Retain the reference and non-ER contributions, and put

$$\begin{equation}
 D_{\mathrm{ER}}=\lambda^{-1}\Delta g_{\mathrm{ER}},\qquad
 \Xi(W-W_{\mathrm{ref}})\Xi^\mathsf T=D_{\mathrm{ER}}.
\end{equation} \tag{2.54}$$

The matrix $D_{\mathrm{ER}}$ is an observed symmetric metric remainder, not the recurrence matrix $\mathsf D_W$. Choose a right inverse $R_\Xi$ with $\Xi R_\Xi=I_4$.

**Proposition --- The affine family of indistinguishable graph weights.**

The symmetric solutions of Equation (2.54) are exactly

$$\begin{equation}
 W=W_{\mathrm{ref}}+R_\Xi D_{\mathrm{ER}}R_\Xi^\mathsf T+K,
 \qquad K=K^\mathsf T,\quad \Xi K\Xi^\mathsf T=0.
\end{equation} \tag{2.55}$$

**Proof.**

Apply $\Xi$ on the left and $\Xi^\mathsf T$ on the right. The selected term returns $D_{\mathrm{ER}}$ and the kernel term vanishes. Conversely, subtract the selected term from any symmetric solution. The remainder is symmetric and is annihilated by the observation map. This proves both directions. ◻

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

### 2.18 Jointly separating readouts of one constant graph {#section-2-18}

At points $x_1,\ldots,x_m$, the same constant matrix $W$ is observed through known arrays $\Xi(x_a)$. Define the linear observation operator

$$\begin{equation}
 \operatorname{Obs}_{\mathrm{ER}}(W)=\bigl(\Xi(x_a)W\Xi(x_a)^\mathsf T\bigr)_{a=1}^m.
\end{equation} \tag{2.58}$$

**Proposition --- Joint identifiability from metric readouts.**

Every symmetric $W$ is uniquely determined by these observations if and only if

$$\begin{equation}
 \bigcap_{a=1}^m\{K\in\operatorname{Sym}_n:
            \Xi(x_a)K\Xi(x_a)^\mathsf T=0\}=\{0\}.
\end{equation} \tag{2.59}$$

Equivalently, a matrix for $\operatorname{Obs}_{\mathrm{ER}}$ in symmetric-entry coordinates has column rank $n(n+1)/2$.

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

$A$ is symmetric $4\times4$, $b\in\mathbb R^4$ and $c\in\mathbb R$. These are local block variables, distinct from the frame anchor or response derivatives. Matrix multiplication gives the entire readout family

$$\begin{equation}
 D(s)=A+s(e_0b^\mathsf T+be_0^\mathsf T)+s^2c\,e_0e_0^\mathsf T.
\end{equation} \tag{2.61}$$

The three matrices $D(-1),D(0),D(1)$ give

$$\begin{align}
 A&=D(0),\\
 b_0&=\tfrac14\bigl(D(1)_{00}-D(-1)_{00}\bigr),\\
 b_i&=\tfrac12\bigl(D(1)_{i0}-D(-1)_{i0}\bigr),\quad i=1,2,3,\\
 c&=\tfrac12\bigl(D(1)_{00}+D(-1)_{00}-2D(0)_{00}\bigr).
\end{align} \tag{2.62}$$

The constant, odd and even quadratic coefficients have thereby all been recovered. There are ten entries of $A$, four of $b$ and one of $c$. Substitution into Equation (2.61) proves the round trip for every $s$ in the declared domain, not just at the three samples.

Sampling cannot certify arbitrary target fields. A proposed target can be changed by

$$\begin{equation}
 \widetilde D(s)-D(s)=s(s-1)(s+1)E_{22}
\end{equation} \tag{2.63}$$

without changing any of those samples. $E_{22}$ has one unit diagonal entry. This cubic term is not generated by the reconstructed constant graph in the stated quadratic family. Therefore recovery requires both the unique candidate decoder and the full field identity, together with the weight and signature checks. The family $\Xi(s)$ remains supplied realization data; it is not derived microscopic geometry.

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
 (\operatorname{Div}_Gt_G)_0
   &=-\bigl[\rho'+3(a'/a)(\rho+p)\bigr].
\end{align} \tag{2.71}$$

The coordinate spatial residual is $a^2F_{G,ii}$; the inverse frame map recovers $F_{G,ii}$. The source density and pressure were independent inputs, so these are off-shell identities. Setting the residuals to zero is an additional field-equation requirement; an equation of state, initial data or a microscopic realization has not been supplied merely by this calculation.

### 2.23 A recovered ER input with an exact curved return {#section-2-23}

For the distinct ER fixture, take $t>0$, constant $h>0$, $\lambda=1$, $g_{\mathrm{ref}}=\eta$, $W_{\mathrm{ref}}=I_4$, zero phase increment and an explicitly zero chromatic increment. Supply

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

A *supplied* zero total flux and $\Lambda=3h^2$ make the endpoint residual zero. The metric remains regular at $t=0$, but this particular $\Xi$ loses rank there: failure of its inverse is not a curvature singularity. This is a constructed Einstein endpoint of the recovered interface. It does not establish that the unspecified native $S_{ER}$ has zero stress for this graph, that all native admissibility constraints accept it, or that the native theory derives the chosen $\Xi(t)$.

## 2.24 Resolved-field variations and their exact domain {#section-2-24}

A constant finite graph has finitely many parameters. It must not be silently replaced by a local matrix field. The source separately studies a smooth resolved-field interpretation with ten independent symmetric entries $W_{ij}(x)$ in an open admissible sector. Fix invertible $\Xi$, nonzero $\lambda$, constant $\alpha$ and the non-ER context under variation, and retain $\tau$ independently. Differentiating the actual constitutive expression gives

$$\begin{equation}
 \delta g=\lambda\Xi\delta W\Xi^\mathsf T
  +\alpha\bigl(d\tau\,d(\delta\tau)^\mathsf T
                +d(\delta\tau)\,d\tau^\mathsf T\bigr).
\end{equation} \tag{2.75}$$

For any target pair $(\delta g,\delta\tau)$ in this sector,

$$\begin{equation}
 \begin{aligned}
 \delta W=\lambda^{-1}\Xi^{-1}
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
 E_W&=\lambda\Xi^\mathsf T E_g\Xi,\\
 E_\tau^{(W)}&=E_\tau
       -2\alpha\,\partial_\nu
                       (E_g^{\mu\nu}\partial_\mu\tau).
\end{align} \tag{2.78}$$

The first equality is the coefficient of $\delta W$. For the second, the two phase-gradient terms are equal by symmetry of $E_g$; one integration by parts moves the derivative from $\delta\tau$. Compact support removes the boundary term. Invertibility of $\Xi$ and nonzero $\lambda$ give

$$\begin{equation}
 E_W=0\ \Longleftrightarrow\ E_g=0,
 \qquad E_\tau^{(W)}=E_\tau\quad\hbox{on that locus}.
\end{equation} \tag{2.79}$$

Thus the stationary equations coincide for the same action and retained fields on this declared open sector. No unknown native action is generated by the chain rule. Explicit native $W$-dependence, including any actual $S_{ER}$, must be transformed and retained. At zero weights, permitted variations may be one-sided; other native constraints can restrict the image. Such boundary or constrained sectors are outside this open-sector proof.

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
            \int_\gamma\sqrt{|\mathfrak g_G(dX,dX)|}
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

The sector-based Hilbert construction and the source's finite-flux construction have different input obligations. The latter preserves the directional information that a scalar mass or total energy lacks. For an admissible Resolution partition $\mathcal P_R=\{c\}$, the source assigns additive four-momentum and orientation-sensitive witnessed face transfers:

$$\begin{align}
 p_G^a(A\sqcup B)&=p_G^a(A)+p_G^a(B),\\
 \Phi_G^a(-f;H)&=-\Phi_G^a(f;H),\\
 p_G^a(c;H_1)-p_G^a(c;H_0)
 &=-\sum_{f\subset\partial c}\Phi_G^a(f;H_0\to H_1)
                           +S_G^a(c;H).
\end{align} \tag{2.84}$$

$\Phi_G^a$ here is a witnessed four-momentum transfer, not a generic matter field denoted $\Phi$ elsewhere. For closed matter accounting $S_G^a=0$. Summing over adjacent cells cancels internal faces because their orientations are opposite; only boundary flux and actual source terms remain. This finite cancellation does not, by itself, prove the existence of a smooth density.

When the additive measures admit the required densities under admissible refinement, the local definition is

$$\begin{equation}
 dP_G^a=\mathfrak T_G^{ab}\,d\Sigma_b.
\end{equation} \tag{2.85}$$

In the declared GR-equivalent non-spin sector require symmetry $\mathfrak T_G^{ab}=\mathfrak T_G^{ba}$. With the supplied refinement and transport conditions, the closed finite balance has the local conservation form $\nabla^G_a\mathfrak T_G^{ab}=0$. The density, its symmetry and the refinement hypotheses are substantive requirements, not consequences of finite additivity alone.

Let $u^a$ be timelike with $\mathfrak g_{G,ab}u^au^b=-c^2$. Define

$$\begin{align}
 h_G^{ab}&=\mathfrak g_G^{ab}+u^au^b/c^2,\\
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

Together with $\nabla^G\mathfrak g_G=0$, the represented field equation implies source conservation for constant $\Lambda_G$ and nonzero constant $\kappa_G$. If instead these couplings are variable functions, taking the covariant divergence explicitly yields

$$\begin{equation}
 \kappa_G\nabla^a\mathfrak T_{G,ab}
 =\partial_b\Lambda_G
   -(\nabla^a\kappa_G)\mathfrak T_{G,ab}.
\end{equation} \tag{2.90}$$

This follows by the product rule; the simple zero-divergence conclusion cannot drop these terms. It is a conditional consequence, not adoption of variable couplings into the native model. Likewise, agreement of an independently defined sector Hilbert tensor with a witnessed flux tensor must be verified for their matched source realization. It is not guaranteed by naming both objects stress--energy.

## 2.30 The accepted Einstein dynamics and its variational normalization {#section-2-30}

The current QMO explicitly distinguishes its accepted conventional GR equation bank from native constitutive laws. The following development gives that accepted layer in full where the supplied equations and derivations determine it. Its use inside aera is conditional on the matched geometric/source branch already specified. Historical chapter witnesses supply intermediate exposition; their older statements about unrecovered native spin-two or sector stress do not override the current closures.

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

## 2.34 Radiation, tensor polarization and observable response {#section-2-34}

In a flat vacuum wave region, a complex Fourier representative $\widetilde h_{\mu\nu}=A_{\mu\nu}e^{ik\cdot x}$ has $k^2=0$ and $k^\mu A_{\mu\nu}=0$ by substitution into Equation (2.101). The measured field is its real part. In the admitted TT specialization the time components vanish and the spatial tensor is transverse and trace-free. This is the readable radiative sector; the source's independent native spin-two closure remains intact.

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
 \frac{d^2}{dt^2}\int\rho_m x_i x_j\,d^3x
       =2\int T_{ij}\,d^3x.
\end{equation} \tag{2.111}$$

To see the two factors, use $\partial_tT^{00}=-c\partial_kT^{k0}$ once and $\partial_tT^{0i}=-c\partial_kT^{ki}$ a second time, with $T^{00}\simeq\rho_m c^2$; the two derivatives of $x_ix_j$ contribute the symmetric pair. Defining the trace-free moment

$$\begin{equation}
 Q_{ij}=\int\rho_m(x_ix_j-\tfrac13r^2\delta_{ij})\,d^3x,
\end{equation} \tag{2.112}$$

the far-field TT projection removes its trace and yields

$$\begin{equation}
 h^{\mathrm{TT}}_{ij}(t,r\mathbf n)
 =\frac{2G_N}{c^4r}\Lambda^{\mathrm{TT}}_{ij,kl}(\mathbf n)
          \ddot Q_{kl}(t-r/c)+O(r^{-2}).
\end{equation} \tag{2.113}$$

This derives the source's leading waveform in its slow-motion and radiation-zone regime, rather than asserting it for arbitrary strong-field systems.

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

### 2.37 Curved propagation, memory and focusing {#section-2-37}

On an admitted Ricci-flat background in the appropriate Lorenz/trace sector, the recorded equation is

$$\begin{equation}
 \bar\Box h_{\mu\nu}+2\bar R_{\mu\rho\nu\sigma}h^{\rho\sigma}=0.
\end{equation} \tag{2.116}$$

For $h_{\mu\nu}=\operatorname{Re}(Ae_{\mu\nu}e^{i\theta/\epsilon})$, the coefficient of $\epsilon^{-2}$ gives $k^2=0$, where $k=d\theta$. Since $k$ is a gradient, $k^\nu\nabla_\nu k_\mu=\tfrac12\nabla_\mu(k^2)=0$. The next-order transport separates into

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

## 2.39 Source-scoped upstream representations {#section-2-39}

The closed native construction in the extended graviton treatment does not identify every historical use of the word Helicon. The recovered source layers also contain the following six expressions, which must be retained with their distinct roles rather than silently combined into one representation theorem:

$$\begin{align}
 A_{\mathrm{wake}}&=-\partial_\theta G_{\mathrm{wake}},
 &\mathcal H_{\mathrm{form}}&=H_i\,dx^i,
 &\mathcal F^{H}_{ij}&=\partial_iH_j-\partial_jH_i,
 \\
 \Gamma_n&=\langle\nabla\Psi_n,\mathcal R H\rangle,
 &H^{(k)}&=\mathcal R^kH,
 &L_H(H_\alpha)&=\lambda_\alpha H_\alpha.
\end{align} \tag{2.128}$$

Here the wake labels distinguish the historical source's $A,G$ from the frame translator and Genesis operator. The one-form labels distinguish that local representation from a Hilbert state space, an angular state and a tuple-valued Helicon. The two occurrences of $H$ in the second line remain source-scoped: neither their common typography nor an indexed dependency supplies an identification between the iterated mode and the eigenproblem's domain. The current one-form definition supports $\mathcal F^H=d\mathcal H_{\mathrm{form}}$ on its stated manifold; antisymmetry then follows from the exterior derivative. It does not identify this curvature with a non-Abelian Yang--Mills field strength. Likewise, knowing $\mathcal R^kH$ does not select a gravitational value of $k$.

The integrated dependency source explicitly supplies the aggregation

$$\begin{equation}
 \Gamma_{\mathrm{tot}}=\sum_n\omega_n\Gamma_n.
\end{equation} \tag{2.129}$$

Thus absence of an aggregation formula is not the remaining question. The required pairing spaces, the action and domain of $\mathcal R$, the types and normalization of $\omega_n$, and convergence for an infinite sum must be specified before this expression becomes a numerical or dynamical instance. No equality of these source-layer expressions with the closed native spin-two construction is asserted. Historical statements that the entire downstream projection was unrecovered are superseded by the adopted native construction; the remaining representation and pairing qualifications are narrower.

### 2.40 A current-conservation variation without an identity assumption {#section-2-40}

An independently supplied contravariant current $J^\mu$ obeying $\nabla_\mu J^\mu=0$ has first variation

$$\begin{equation}
 \bar\nabla_\mu\delta J^\mu
   +\delta\Gamma^\mu_{\mu\nu}\bar J^\nu=0,
 \qquad
 \delta\Gamma^\mu_{\mu\nu}=\tfrac12\bar\nabla_\nu h.
\end{equation} \tag{2.130}$$

The first equality follows by varying $\partial_\mu J^\mu+\Gamma^\mu_{\mu\nu}J^\nu$; the second follows by tracing the Levi-Civita variation and using metric compatibility. The connection term cannot be omitted merely because the background current is conserved. This is a conditional statement about a specified current. It does not identify the native continuity object $C$ with $J$, nor does it replace its supplied Time-Shell construction by a current-conservation ansatz.

## 2.41 Pressure, anisotropic stress and exchange between sectors {#section-2-41}

The full source decomposition can be sharpened without adding a matter model. Use $c=1$ in this subsection and a unit timelike $u$. For the spatial stress $\sigma_{\mu\nu}$ already obtained from the tensor, define

$$\begin{equation}
 p=\tfrac13h^{\mu\nu}\sigma_{\mu\nu},\qquad
 \pi_{\mu\nu}=\sigma_{\mu\nu}-p h_{\mu\nu},\qquad
 T_{\mu\nu}=\rho u_\mu u_\nu+2u_{(\mu}q_{\nu)}
                              +p h_{\mu\nu}+\pi_{\mu\nu}.
\end{equation} \tag{2.131}$$

Since the spatial projector has trace three, $h^{\mu\nu}\pi_{\mu\nu}=0$. Both slots of $\pi$ are spatial, as is $q$. This splits the six spatial stress components into one pressure and five anisotropic components. Specifying only $\rho$ leaves flux, pressure and anisotropy undetermined.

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

The sum condition is equivalent to total conservation for that complete split. It does not assert separate conservation of each interacting sector or permit interaction energy to be counted twice. The phase--chromatic sector uses the supplied interacting action and complete variational derivation developed in "Gravity, Matter, and Field Coupling." Its interaction stress and exchange terms must be included consistently; historical generic templates are not alternate native actions.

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

For an equatorial null curve in a static spherical metric, conserved energy and angular momentum in $c=1$ units are $E=f\dot t$ and $L=r^2\dot\phi$. The null condition becomes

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

It follows from the determinant derivative and the projected deformation tensor. For an affinely parameterized, hypersurface-orthogonal congruence with null convergence $R_{ab}k^ak^b\geq0$, the null Raychaudhuri equation gives $d\theta/d\lambda\leq-\theta^2/2$. If $\theta_0<0$, then $d(1/\theta)/d\lambda\geq1/2$ until a focal point; the bound forces focusing within affine length at most $2/|\theta_0|$. Turning this local focusing result into geodesic incompleteness or a classical event-horizon area theorem requires the relevant additional global causal, completeness and energy hypotheses. The theorem schema alone is not their proof.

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

The native horizon model is separately retained as

$$\begin{equation}
 \mathcal B_H=(K_H,\Omega_H,C_H,W_H,R_{\mathrm{out}}),\qquad
 \mathcal I_{\mathrm{BH}}=(\Omega_H,C_H,W_H,\chi_H,K_H),\qquad
 S_{\mathrm{BH}}=k_B\log N_H.
\end{equation} \tag{2.157}$$

$N_H$ counts admissible microconfigurations compatible with that invariant. Its required GR entropy limit and temperature definition are

$$\begin{equation}
 \log N_H=\frac{A_H}{4\ell_P^2}+\Delta_S,\qquad
 \frac1{T_H}=\frac{\partial S_{\mathrm{BH}}}{\partial E_H}.
\end{equation} \tag{2.158}$$

The source information-composition contract is

$$\begin{equation}
 \mathcal I_{\mathrm{initial}}
 =\mathcal I_{\mathrm{remaining}}\oplus\mathcal I_{\mathrm{radiated}}
                           \oplus\mathcal I_{\mathrm{ER\text{-}correlation}}.
\end{equation} \tag{2.159}$$

The source explicitly leaves horizon-state counting, evaporation evolution and the information-recovery curve open. Writing these contracts does not complete those calculations, supply the unresolved White-State coupling, or turn the classical horizon into a solved microscopic interior. The full semiclassical and quantum analysis belongs to the quantum-gravity treatment; full cosmological backgrounds and horizons belong to the cosmology discussion. The exact expanding fixtures already proved in this chapter remain valid examples with their declared inputs.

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

### 2.51 Perturbative interaction and equilibrium laws {#section-2-51}

For a specified classical gravitational action expanded about an on-shell background, a useful formal bookkeeping convention is

$$\begin{equation}
 g=\bar g+\kappa_{\mathrm{exp}}h,\qquad
 S_g[\bar g+\kappa_{\mathrm{exp}}h]-S_g[\bar g]
   =\sum_{n\geq2}\kappa_{\mathrm{exp}}^{n-2}S_g^{(n)}[h].
\end{equation} \tag{2.166}$$

Here an overall $\kappa_{\mathrm{exp}}^{-2}$ action normalization has been absorbed as in the source convention; $S_g^{(n)}$ denotes the corresponding Taylor coefficient. The first variation vanishes only with the on-shell and boundary conditions. Terms of degree greater than two organize classical self-interaction. This formal expansion does not assert convergence, an ultraviolet completion, a native normalization of $\kappa_{\mathrm{exp}}$, or a derivation of a quantum interaction from a dependency edge. The quantum and effective-field-theory qualifications are carried into the quantum-gravity treatment.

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

Retain the finite symmetric nonnegative adjacency $W$, $c_A>0$, and the shell/interior partition used in Section 2.2. For an interior vector $b$, extend it by zero on the shell, writing $\tilde b$. Then

$$\begin{equation}
 b^{\mathsf T}\mathsf D_{ii}b
 =c_A^2\sum_{u<v}W_{uv}(\tilde b_u-\tilde b_v)^2.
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

The background solves the zeroth-order equation before the homogeneous linearized problem is interpreted. A separately claimed parameter recovery has to specify a domain and convergence topology for

$$\begin{equation}
 \lim_{\lambda\to\lambda_{\mathrm{GR}}}
      \mathcal F_{\mu\nu}[g,\Psi;\lambda]
    =G_{\mu\nu}+\Lambda g_{\mu\nu}
                         -\frac{8\pi G_N}{c^4}T_{\mu\nu}.
\end{equation} \tag{2.185}$$

This is a criterion for any additional family proposing such a limit. It does not invent a new $\lambda$ for the exact conditional GR correspondence already established in this chapter.

After a declared gauge reduction, a square principal symbol $P_{\mathrm{pr}}(k)$ has characteristic covectors where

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

Let the two chirality vectors be an orthonormal basis of $\mathcal H_{\mathrm{mote}}$, and use the normalized vacuum vector on $\mathcal H_{\mathrm{vac}}=\operatorname{span}\{\lvert\Omega\rangle\}$. The native maps have the distinct domains

$$\begin{equation}
 \hat G^\dagger:\mathcal H_{\mathrm{vac}}\longrightarrow\mathcal H_{\mathrm{mote}},
 \qquad
 \hat G:\mathcal H_{\mathrm{mote}}\longrightarrow\mathcal H_{\mathrm{vac}}.
\end{equation} \tag{2.188}$$

Their defining actions remain

$$\begin{align}
 \hat G^\dagger\lvert\Omega\rangle
 &=\frac{\lvert+\rangle+\lvert-\rangle}{\sqrt2},
 &\hat G\lvert+\rangle=\hat G\lvert-\rangle
 &=\frac{\lvert\Omega\rangle}{\sqrt2}.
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
 \hat G^\dagger\hat G=P_s,
 \qquad \hat G\hat G^\dagger=I_{\mathrm{vac}},
 \qquad \ker\hat G=\operatorname{span}\{\lvert a\rangle\}.
\end{equation} \tag{2.191}$$

In particular the first composition is not the identity on the full mote space.

**Proof.**

In the displayed chirality and vacuum bases the matrices are

$$\begin{equation}
 \hat G=\frac1{\sqrt2}\begin{pmatrix}1&1\end{pmatrix},
 \qquad
 \hat G^\dagger=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}.
\end{equation} \tag{2.192}$$

Their two products are respectively

$$\begin{equation}
 \hat G^\dagger\hat G=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}
 =\lvert s\rangle\langle s\rvert,
 \qquad \hat G\hat G^\dagger=(1).
\end{equation} \tag{2.193}$$

The first matrix equals its adjoint, its square equals itself, and its range is the line spanned by $\lvert s\rangle$. Its action on $\lvert a\rangle$ vanishes. More explicitly,

$$\begin{equation}
 \hat G(x\lvert+\rangle+y\lvert-\rangle)
 =\frac{x+y}{\sqrt2}\lvert\Omega\rangle,
\end{equation} \tag{2.194}$$

whose kernel is exactly the antisymmetric line. Thus the initial isometric space of $\hat G$ is the symmetric line and its final space is the vacuum line. The adjoint reverses those two spaces, rather than supplying an inverse on the orthogonal mote direction. ◻

The historical identity on each chirality basis vector is replaced by the explicit, source-preserving result

$$\begin{equation}
 P_s\lvert s\rangle=\lvert s\rangle,\qquad
 P_s\lvert a\rangle=0,\qquad
 P_s\lvert\pm\rangle=\frac{\lvert+\rangle+\lvert-\rangle}{2}.
\end{equation} \tag{2.195}$$

Only the composition claim is corrected. In particular, an argument requiring $\hat G^\dagger\hat G=I_{\mathrm{mote}}$ must exhibit an additional restriction to the symmetric line; it cannot use that identity on an arbitrary mote state.

### 2.61 Normalized collapse profiles retain both chirality directions {#section-2-61}

The supplied collapse output is

$$\begin{equation}
 \lvert c_k\rangle=C_k(\mathfrak I_k)
 =\alpha_k\lvert+\rangle+\beta_k\lvert-\rangle,
 \qquad |\alpha_k|^2+|\beta_k|^2=1.
\end{equation} \tag{2.196}$$

The formal infinity-class input retains its native source meaning; this equation does not add a set-theoretic realization of that class. Changing to the symmetric basis gives the complete decomposition

$$\begin{equation}
 \lvert c_k\rangle
 =\frac{\alpha_k+\beta_k}{\sqrt2}\lvert s\rangle
  +\frac{\alpha_k-\beta_k}{\sqrt2}\lvert a\rangle.
\end{equation} \tag{2.197}$$

Consequently,

$$\begin{align}
 \hat G\lvert c_k\rangle
 &=\frac{\alpha_k+\beta_k}{\sqrt2}\lvert\Omega\rangle,
 &P_s\lvert c_k\rangle
 &=\frac{\alpha_k+\beta_k}{\sqrt2}\lvert s\rangle,
 \\
 \|\hat G\lvert c_k\rangle\|^2
 &=\frac{|\alpha_k+\beta_k|^2}{2},
 &\|(I-P_s)\lvert c_k\rangle\|^2
 &=\frac{|\alpha_k-\beta_k|^2}{2}.
\end{align} \tag{2.198}$$

The two squared norms sum to one by the parallelogram identity. The second need not vanish. Thus the creation image is a distinguished normalized state while the collapse interface still admits every supplied normalized profile. The correction neither forces $\alpha_k=\beta_k$ nor erases chirality bias.

### 2.62 The White-State Core boundary is not filled by the projector {#section-2-62}

The preserved Section 12.229 expression contains $\hat G^\dagger C_k(\mathfrak I_k)$. Its right operand is a mote ket, but the domain of $\hat G^\dagger$ in Equation (2.188) is the vacuum line. The local projector computation does not define that composition. The conjugate-looking second term does not cure the absent operator typing.

This boundary is consequential but localized. It applies to a dynamical claim that specifically requires this core Hamiltonian, such as a claimed derivation of a particular nucleation process or ER assembly. It does not undo the mote definition, normalized collapse profiles, native spin-two construction or sector-based metric stress. The manuscript therefore carries the corrected local algebra as a proved finite-dimensional result while leaving the missing core dynamics, many-mote extension and realization data explicitly qualified.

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

## 2.68 Claim boundaries carried into the next chapters {#section-2-68}

The completed local calculations are retained without enlarging their scope: the ER recurrence and exact memory return; the conditional continuity response; the calibrated four-channel metric inverse on its image; exact geometry of a supplied readout; action-compatible sector stress; and the two-way smooth tensor and operation translator. The native graviton and the bounded native spin-2 construction are not reopened by a historical checkpoint's narrower recovery language.

The qualifications attach to particular interfaces. The actual $\mathcal R_C$, $\mathcal F_g$, $\operatorname{ShellRead}_{\mathrm{cl}}$, source data, covectors and admissibility witnesses are instance inputs. Fixed-point notation, a coordinate choice or a generic port partition does not construct them.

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

![Classical weak-field ray deflection](../figures/e983095aa9f8.svg)

*Figure 2.2. Classical weak-field GR light deflection by a spherical point-mass lens, with $m=GM/c^2$, $m/b_0=0.015$, and impact parameters $b/b_0=\pm1,\pm1.55$. Coordinates are $x/b_0,y/b_0$. To first order in $m/|b|$, the rays use $y(x)=b-(2m/b)(x+\sqrt{x^2+b^2})$, with incoming conditions $y\to b$, $dy/dx\to0$ as $x\to-\infty$. Their outgoing deflection magnitude is $4m/|b|$. The lens marker is schematic and the test rays do not back-react. This is an inherited classical optical consequence of a matched GR realization, not an additional quantum-lensing prediction.*

For a narrow family of neighboring rays, let $\mathcal A(\lambda)$ be its infinitesimal transverse area and $\theta=\mathcal A^{-1}d\mathcal A/d\lambda$ its expansion. In four spacetime dimensions the null Raychaudhuri equation is

$$\frac{d\theta}{d\lambda}
=-\frac12\theta^2
-\sigma_{\mu\nu}\sigma^{\mu\nu}
+\omega_{\mu\nu}\omega^{\mu\nu}
-R_{\mu\nu}k^\mu k^\nu. \tag{2.215}$$

Here shear changes the shape of the cross-section, while twist describes its local rotation. For a surface-orthogonal congruence, $\omega_{\mu\nu}=0$. Einstein's equation and the null condition give

$$R_{\mu\nu}k^\mu k^\nu
=\frac{8\pi G}{c^4}T_{\mu\nu}k^\mu k^\nu. \tag{2.216}$$

If the null energy condition holds, the right-hand side is nonnegative and $d\theta/d\lambda\le-\theta^2/2$. Thus an initially converging smooth congruence reaches a caustic within affine interval at most $2/|\theta_0|$, provided these hypotheses hold until that point. An initially expanding bundle is not thereby required to contract immediately. Vacuum lensing also remains possible: Weyl curvature can generate shear even where the Ricci contribution in (2.215) vanishes. The optical description therefore includes both convergence and distortion. Quantum stress-energy need not obey the classical null energy condition, so the focusing inequality must retain that assumption. \[E3, E4\]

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

## 2.76 Momentum constraint {#section-2-76}

The normal-spatial projection gives

$$D_j\!\left(K^{ij}-\gamma^{ij}K\right)
=8\pi G j^i. \tag{2.222}$$

A proposed native matter handoff must supply both energy and momentum projections consistently.

## 2.77 Metric evolution {#section-2-77}

With lapse $N$ and shift $\beta^i$,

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

Equation (2.224) is the closure requirement. Its proof follows from the evolution system, Bianchi identities, and source conservation under suitable regularity assumptions.

## 2.80 Covariant conservation {#section-2-80}

The Einstein equation and contracted Bianchi identity require

$$\nabla^\mu G_{\mu\nu}=0
\quad\Longrightarrow\quad
\nabla^\mu T_{\mu\nu}=0. \tag{2.225}$$

Equation (2.225) holds for constant couplings. A source prescription that fails this condition cannot be attached to an unchanged Einstein tensor without inconsistency.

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

## 2.85 Reduced phase space {#section-2-85}

Formally, the physical phase space is

$$\Gamma_{\mathrm{phys}}
=\{\text{constraint-satisfying data}\}/\{\text{gauge orbits}\}. \tag{2.230}$$

Equation (2.230) is a formal quotient description. A complete construction requires functional-analytic control, gauge treatment, and boundary conditions.

## 2.86 Typed closure contract {#section-2-86}

The minimum consistency chain is

$$(\gamma,K,\psi)
\longmapsto
(\rho,j,S)
\longmapsto
(\mathcal H,\mathcal M_i,\mathcal E)
\longmapsto
\big(\dot{\mathcal H},\dot{\mathcal M}_i\big)\big|_{\mathcal C=0}=0. \tag{2.231}$$

It keeps initial data, matter projections, constraints, evolution, and propagation of constraints distinct.

The current Genesis--GR equivalence acts on a complete admitted readable state, not on a metric alone. Let

$$P(N)=(\bar g+\Pi_Tq_*,\Phi_N,b_N)\in\mathcal D,
\quad I(N)=L_{\mathcal D}P(N),\quad
\rho_{\mathcal D}L_{\mathcal D}=\mathrm{id}_{\mathcal D},\quad
L_{\mathcal D}\rho_{\mathcal D}=\mathrm{id}_{L_{\mathcal D}(\mathcal D)}. \tag{2.232}$$

Here $\mathcal D$ fixes differentiability, signature, units, matter fields $\Phi_N$, boundary/initial data $b_N$, and coordinate or frame domain. Thus $\rho_{\mathcal D}I(N)=P(N)$. If another represented state $I'$ in the same image has the same readout, then $I'=L_{\mathcal D}\rho_{\mathcal D}I'=L_{\mathcal D}P(N)=I(N)$: the representation attachment is unique on this domain.

Consequently the exact residual $G[g]+\Lambda g-\kappa T[\Phi,g]$, the source conservation expression, and the ADM constraints have identical values under the translation when all retained fields, operations and conventions agree. This is construction-preserving equivalence on the represented readable domain. It does not make the microscopic map $P$ injective or surjective, infer $T$ by defining it to equal the Einstein tensor, or activate the free-scalar GRC1 demonstration. Lapse, shift, spatial metric, full source projections and boundary data must travel together. The scalar contribution uses the consistent action and equations in the "Derivative interaction" section of "Gravity, Matter, and Field Coupling".

The dynamical boundary is explicit. If $g=h(W,\phi)$ is substituted into a specified full action $S[g,\phi,W]$, then

$$\mathcal V_{W,\mathrm{native}}=(D_Wh)^*\mathcal V_g+\mathcal V_{W,\mathrm{explicit}}. \tag{2.233}$$

The star is the formal adjoint for the declared variation pairing, with its boundary terms controlled. For fixed $\Xi$, $g_\chi$ independent of $W$, and arbitrary local symmetric $\delta W(x)$, its first term is $\lambda\Xi^{\mathsf T}\mathcal V_g\Xi$. If $\Xi$ or $g_\chi$ varies with $W$, (1.334) supplies additional adjoint terms. An explicit ER-action derivative cannot be discarded: it can cancel a nonzero metric residual. For a single finite constant graph the equation is instead the spacetime integral against finitely many parameter variations; zero integrated residual does not imply a zero local residual. Thus equality of stationary solution sets requires a fully matched action, regular field map, surjective allowed variations and compatible boundaries. These conditions distinguish the precise readable representation theorem from an unproved universal native dynamical equivalence. \[Endpoint closure assessment §7, V1--V3.\]

## 2.87 Open gravity-matter obligations {#section-2-87}

The represented-readable correspondence preserves the complete admitted metric, fields, source projections, constraints and boundary data. It establishes the stated representation inverse and equality of the translated residuals. It does not prove injectivity or surjectivity of an unrestricted microscopic map, equality of all stationary solution sets, quantum anomaly freedom or general global stability. Such extensions require matched actions, allowed variations and boundary conditions, together with the relevant existence and propagation arguments.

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

For any diffeomorphism $\varphi:M\to M$, a covariant field operator satisfies

The same relation is displayed in equation (2.183).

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

For a gauge-fixed differential operator with principal symbol $P(k)$, characteristic covectors satisfy

$$\det P(k)=0. \tag{2.239}$$

Equation (2.239) is the principal-symbol criterion. A propagation claim is incomplete without a well-posed initial-value problem, characteristic cone, and control of constraint modes.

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

A claimed recovery of general relativity requires an explicit parameter limit,

$$\lim_{\lambda\to\lambda_{\mathrm{GR}}}
\mathcal F_{\mu\nu}[g,\Psi;\lambda]
=G_{\mu\nu}+\Lambda g_{\mu\nu}-\kappa T_{\mu\nu}. \tag{2.242}$$

Equation (2.242) is a limit criterion, not a recovered aera equation. The limiting parameter, topology of convergence, and domain of validity must be specified.

## 2.97 Newtonian-limit test {#section-2-97}

The weak, stationary, slow-motion sector must recover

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

On the declared interval and function space. Equation (2.245) is a generic well-posedness criterion. A spectral mode calculation alone does not prove nonlinear stability.

## 2.100 Observational residuals {#section-2-100}

For predicted observables $m_i(\vartheta)$, data $d_i$, and covariance $C$,

$$\chi^2(\vartheta)
=\big(d-m(\vartheta)\big)^{\mathsf T}
C^{-1}
\big(d-m(\vartheta)\big). \tag{2.246}$$

A proposed experiment becomes a validation only after data, calibration, uncertainties, and an acceptance criterion are supplied.

## 2.101 Likelihood and model comparison {#section-2-101}

For Gaussian residuals,

$$\mathcal L(d\mid\vartheta,\mathcal M)
\propto
\exp\!\left[-\frac12\chi^2(\vartheta)\right],
\qquad
Z_{\mathcal M}
=\int\mathcal L\,\pi(\vartheta\mid\mathcal M)\,d\vartheta. \tag{2.247}$$

Equation (2.247) assumes a Gaussian model and parameter-independent positive-definite covariance. If $C=C(\vartheta)$, retain the normalization $\mathcal L\propto[\det C(\vartheta)]^{-1/2}\exp[-\chi^2/2]$ as well as its derivatives. Evidence also requires a proper declared prior and a finite normalization integral.

## 2.102 Established constructions and remaining physical conditions {#section-2-102}

Native spin-two closure, its protected recurrence, sector-based Hilbert stress, exact metric-to-curvature reconstruction, the unique smooth representation attachment and typed operation correspondence are supplied constructions. Their stated domains remain essential. They do not determine arbitrary microscopic projectors, clocks, source fields or full native-image coverage.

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

The operative native phase action is $\mathcal L_\tau=-\beta(\partial\tau)^2/2-W_\tau$, with $W_\tau=\zeta V$. The displayed Module4 action selects $\zeta=1/2$; the separately supplied $-V$ branch selects $\zeta=1$. Its stress is (1.378), and its coupled evolution uses (78.13c--f). The old reduced printed equations are superseded for this action, rather than retained as an unresolved operative alternative. Neither branch changes the authorized chromatic plus sign.

## 2.110 Multi-component chromatic field {#section-2-110}

The current source supplies a seven-component field $\chi_a$, symmetric field-space metric $G^{ab}(\boldsymbol\chi)$ and potential $U$. Its actual action density is

$$\mathcal L_\chi=-\frac12G^{ab}(\boldsymbol\chi)g^{\mu\nu}\partial_\mu\chi_a\partial_\nu\chi_b-U(\boldsymbol\chi). \tag{2.256}$$

This supersedes the historical unspecified covariant-derivative model. No gauge connection is added from the name chromatic. The field-space metric and potential are inputs of each numerical instance.

## 2.111 Chromatic stress-energy output {#section-2-111}

For fixed $\chi$ and metric-independent $G^{ab}(\chi)$ and $U(\chi)$, variation of the determinant and kinetic contraction gives

$$\delta S_\chi=-\tfrac12\int\sqrt{-g}\,[G^{ab}\partial_\mu\chi_a\partial_\nu\chi_b+g_{\mu\nu}\mathcal L_\chi]\delta g^{\mu\nu}\,d^4x. \tag{2.257}$$

Therefore the authorized current source is

$$T^{(\chi)}_{\mu\nu}=G^{ab}\partial_\mu\chi_a\partial_\nu\chi_b+g_{\mu\nu}\mathcal L_\chi. \tag{2.258}$$

The plus sign supersedes the historical minus sign. On a homogeneous background it yields $\rho_\chi=\frac12G^{ab}\dot\chi_a\dot\chi_b+U$ and $p_\chi=\frac12G^{ab}\dot\chi_a\dot\chi_b-U$. Positive-semidefinite $G$ implies the null-energy inequality for this isolated minimally coupled sector; it does not certify every interacting sector.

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

For a finite mote configuration set $\Omega$, a generic Hilbert space is

$$\mathcal H_{\mathrm{mote}}
=\ell^2(\Omega),
\qquad
\langle\psi,\varphi\rangle
=\sum_{\omega\in\Omega}
\overline{\psi(\omega)}\varphi(\omega). \tag{2.262}$$

Equation (2.262) is a generic configuration-space construction. The actual local native mote space is the preserved $\mathbb C^2$ of (68.8a--b); it is not replaced by an unspecified ensemble space. A multi-site configuration model still requires its own $\Omega$, inner product and admissibility rules.

## 2.117 Mote closure and admissibility {#section-2-117}

If $C_a$ are closure constraints, the admissible state space is

$$\mathcal H_{\mathrm{phys}}
=\{\psi\in\mathcal H_{\mathrm{mote}}:
\widehat C_a\psi=0\ \text{for all }a\}. \tag{2.263}$$

Equation (2.263) is a constraint schema.

## 2.118 Typed field-to-gravity contract {#section-2-118}

The disciplined chain is

$$(\mathcal F,S,\mathrm{state})
\longmapsto
T_{\mu\nu}
\longmapsto
\big(\rho,q_\mu,p,\pi_{\mu\nu}\big)
\longmapsto
\mathrm{GeometryResponse}. \tag{2.264}$$

It separates field content, action, state, stress tensor, observer decomposition, and gravitational response.

## 2.119 Open stress-energy obligations {#section-2-119}

The phase and chromatic definitions, actions, complete interaction stress, scalar equations and off-shell conservation identity are supplied. The local mote Hilbert space retains its defined domain. Projection instances, extra ER actions, quantum states and renormalized observables require their own assumptions; specialized signals and observations remain to be calculated and tested. These limitations do not erase the action-derived scalar tensor.

## 2.120 Local energy-momentum conservation {#section-2-120}

For a closed covariant matter system,

$$\nabla_\mu T^{\mu\nu}=0. \tag{2.265}$$

Equation (2.265) applies on shell to the complete source, not independently to every interacting summand. For the supplied phase--chromatic action, (2.33) gives its exact off-shell divergence and (78.13c--f) its operative residuals. With additional sectors, only their mutually consistent full equations justify total conservation. This does not manufacture a many-mote Hamiltonian or a continuum source map from the local creation operator.

## 2.121 Observer energy current {#section-2-121}

Given a time-flow vector $\xi^\nu$, define the current

$$J^\mu_{(\xi)}=T^{\mu}{}_{\nu}\xi^\nu. \tag{2.266}$$

Its divergence vanishes when $T^{\mu\nu}$ is conserved and $\xi$ is an appropriate symmetry generator.

For symmetric conserved stress, $\nabla_\mu J^\mu_{(\xi)}=T^{\mu\nu}\nabla_{(\mu}\xi_{\nu)}$. A Killing flow makes this vanish; a general time flow does not. The directed boundary element in (2.267) includes the Lorentzian orientation/sign for each component.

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

The native adjacency, energy assignment, and current law remain required.

## 2.125 Antisymmetric transport {#section-2-125}

If internal transport obeys

$$j_{s\to t}=-j_{t\to s}, \tag{2.270}$$

Then summing (2.269) over a closed finite lattice cancels internal flows. Boundary edges and sources remain visible.

## 2.126 Global lattice energy {#section-2-126}

Define

$$E_{\mathrm{lat}}=\sum_sE_s. \tag{2.271}$$

For a closed lattice with antisymmetric internal currents and $s_s=0$, $dE_{\mathrm{lat}}/dt=0$.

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

The native local operators have instead the domains and partial-isometry identities of (68.8a--b): $G^\dagger G=P_s$ on the full mote space and $GG^\dagger=I_{\mathrm{vac}}$. They are not the bosonic operators above. The quotient in (2.275) requires a nonzero created vector in the Hamiltonian domain. Native local creation is defined; a multi-mote Hamiltonian and continuum transport are separate constructions. In particular, the supplied White-State Core expression $G^\dagger C_k(\mathfrak I_k)$ has a domain mismatch when $C_k$ is a mote ket. A proposed vacuum--mote rank-one coupling resolves its algebraic typing but has not established native dynamical correspondence.

## 2.129 Number operator {#section-2-129}

In that comparison model,

$$N=\sum_s a_s^\dagger a_s. \tag{2.274}$$

A mote-creation event changes number only if the native state space and operator algebra give $[N,a_s^\dagger]=a_s^\dagger$.

## 2.130 Energy cost of creation {#section-2-130}

For Hamiltonian $H$, the energy change induced in a normalized state is

$$\Delta E_s
=\frac{\langle\Psi|a_s H a_s^\dagger|\Psi\rangle}
{\langle\Psi|a_s a_s^\dagger|\Psi\rangle}
-\langle\Psi|H|\Psi\rangle. \tag{2.275}$$

Equation (2.275) is a conditional operator expression. It does not supply the native creation energy.

## 2.131 Creation event as a transition {#section-2-131}

A creation event can be typed abstractly as

$$\mathfrak C_s:
\mathcal H_N\longrightarrow\mathcal H_{N+1}. \tag{2.276}$$

Equation (2.276) is a graded-space schema. The title "Definition 11.2 --- Mote Creation Event" and one definition unit are recovered, but the native map and admissibility conditions are not invented.

## 2.132 Matter identity {#section-2-132}

A mote definition and a creation operator answer different questions:

$$\mathrm{ObjectType}(m)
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

For coupled subsystems,

$$\nabla_\mu T^{\mu\nu}_{\mathrm{mote}}=Q^\nu,
\qquad
\nabla_\mu T^{\mu\nu}_{\mathrm{field}}=-Q^\nu. \tag{2.279}$$

Local mote energy may change while total stress-energy remains conserved; the exchange current must be derived, not assumed.

## 2.135 Typed conservation-and-transport contract {#section-2-135}

The disciplined chain is

$$(\mathcal H_{\mathrm{mote}},H,\mathfrak C)
\longmapsto
T^{\mu\nu}_{\mathrm{mote}}
\longmapsto
J_E^\mu
\longmapsto
\big(\mathrm{local\ balance},\mathrm{boundary\ flux}\big). \tag{2.280}$$

It separates state space, dynamics, creation, stress-energy, current, and transport.

## 2.136 Open conservation obligations {#section-2-136}

The local mote Hilbert space and Genesis creation and annihilation algebra are supplied, as are the known scalar-sector stress and conservation identity. A closed transport realization additionally requires a many-mote Hamiltonian, adjacency, site energies, currents, boundary conditions and exchange laws. A continuum stress map and calibrated transport predictions must follow from that realization. Total conservation is compatible with boundary flux, sector exchange and creation only when the full balance is included.

## 2.137 Coupling as a typed map {#section-2-137}

For state spaces $X$ and $Y$, a coupling rule must at minimum specify a map

$$\mathcal C:X\times Y\longrightarrow Z. \tag{2.281}$$

Equation (2.281) is a typing schema. The construction universal coupling does not become an identity until the domain, codomain, and equivalence notion in $Z$ are declared.

## 2.138 Uncoupled and interacting dynamics {#section-2-138}

For two quantum subsystems, a standard decomposition is

$$H
=H_X\otimes I_Y
+I_X\otimes H_Y
+H_{\mathrm{int}}. \tag{2.282}$$

Coupling resides in $H_{\mathrm{int}}$; a product state space alone does not establish interaction.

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

A coupling need not be commutative,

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

For an encoding $V:\mathcal H_L\to\mathcal H_P$, noise $\mathcal N$, and recovery $\mathcal R$, exact correction satisfies

$$\mathcal R\circ\mathcal N\circ\mathcal V=\mathcal V,\qquad\mathcal V(\rho)=V\rho V^\dagger. \tag{2.293}$$

The source description Error Correction via Core Coupling does not specify a code space, noise channel, or recovery map.

## 2.149 Core-mote coupling {#section-2-149}

A generic coupling between a core variable $w$ and a mote variable $m$ may be typed as

$$\mathcal C_{WM}:W\times M\longrightarrow R_{WM}. \tag{2.294}$$

Its exact native object types and relation must control any substantive interpretation.

The current Core expression has a specific domain problem: $G^\dagger$ maps vacuum to mote states, while $C_k(\mathfrak I_k)=|c_k\rangle$ is already a normalized mote ket. The investigated candidate on $\mathcal H_{\mathrm{vac}}\oplus\mathcal H_{\mathrm{mote}}$ is

$$A_k=|c_k\rangle\langle\Omega|,\quad A_k^\dagger=|\Omega\rangle\langle c_k|,\quad
H_{\mathrm{candidate}}=\sum_k(\lambda_kA_k+\overline{\lambda_k}A_k^\dagger)+H_{\mathrm{self}}. \tag{2.295}$$

For a finite sum and self-adjoint $H_{\mathrm{self}}$, adjunction proves Hermiticity. Normalization gives $\|A_k\|=1$, so $\sum_k|\lambda_k|<\infty$ suffices for norm convergence of an infinite interaction sum. This does not establish native Core dynamics, nucleation or Time-Shell correspondence. The candidate remains proposed and the native $G,G^\dagger$ and full mote space remain unchanged.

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

The disciplined declaration is

$$\mathfrak C
=\big(X,Y,Z,\mathcal C,S_{\mathrm{int}},g,
\mathrm{Sym},\mathrm{Inv},\mathrm{Obs}\big). \tag{2.298}$$

It records spaces, coupling map, interaction, constants, symmetries, invariants, and observables as distinct obligations.

## 2.153 Open coupling obligations {#section-2-153}

A universal coupling claim must specify common input and output spaces, the coupling operation, its action and constants, symmetry and composition laws. Naturality, associativity and cycle stability require their own hypotheses and proofs. The White-State Core candidate remains conditional on native dynamical correspondence; the existence of its finite-dimensional algebra does not supply that correspondence or a universal physical coupling.

## 2.154 A map begins with its domain {#section-2-154}

A mathematical operation is specified by more than a formula,

$$F:X\longrightarrow Y,
\qquad
x\longmapsto F(x). \tag{2.299}$$

The same symbolic expression can define different objects on different domains or codomains.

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

## 2.159 Initial data constraints {#section-2-159}

For an evolution equation $\partial_tu=\mathcal E[u]$, initial data must lie in a declared constraint surface,

$$u(0)=u_0\in\mathcal C,
\qquad
\mathcal C=\{u:C[u]=0\}. \tag{2.304}$$

A consistent evolution must also preserve $\mathcal C$.

## 2.160 Constraint propagation {#section-2-160}

If

$$\frac{d}{dt}C[u(t)]
=A[u(t)]\,C[u(t)], \tag{2.305}$$

Then $C[u(0)]=0$ implies $C[u(t)]=0$ where uniqueness holds. Equation (2.305) is a constraint-propagation schema.

## 2.161 Dimensional admissibility {#section-2-161}

A proposed relation

$$Q=F(Q_1,\ldots,Q_n) \tag{2.306}$$

Is dimensionally admissible only if every additive term has the same dimension as $Q$. Equation (2.306) is a unit-consistency requirement.

## 2.162 Product inputs {#section-2-162}

For a coupling of two sectors,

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

## 2.165 Gauge invariance of a map {#section-2-165}

For $g\in G$, descent to the quotient requires

$$F(g\cdot x)=F(x) \tag{2.310}$$

Or an explicitly covariant transformation in the codomain.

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

The first arrow denotes restriction to an admitted subset, not a canonical projection from every raw input. In the current GR attachment, $\mathcal D$ includes a nondegenerate Lorentzian metric, compatible source fields and boundary/initial data, with the regularity required for each operation. The represented image $L_{\mathcal D}(\mathcal D)$ has inverse readout $\rho_{\mathcal D}$, but this does not give a unique microscopic state for every GR state. The native fixed-point construction additionally needs an invariant domain and its stated existence or convergence hypotheses (the "Linearization of a nonlinear map" section of "Continuity Perturbation").

## 2.171 Open admissibility obligations {#section-2-171}

An admissible coupling instance needs input spaces, constraints, regularity, initial and boundary data, and compatible operator domains. Quotient and image constructions require the chosen equivalence or gauge relation. Existence, uniqueness, constraint propagation and stability are separate results to establish on that domain; the abstract criteria do not select a native realization by themselves.

## 2.172 Operators have domains {#section-2-172}

A linear coupling operator is a map

$$C:D(C)\subseteq\mathcal H_X\longrightarrow\mathcal H_Y. \tag{2.316}$$

The domain is part of the operator; a symbolic rule without $D(C)$ may fail to define a map on relevant states.

## 2.173 Boundedness {#section-2-173}

An operator is bounded when

$$\|C\psi\|_Y\le M\|\psi\|_X
\quad\text{for all }\psi\in\mathcal H_X. \tag{2.317}$$

Bounded operators extend continuously to the full Hilbert space; many differential coupling operators do not.

## 2.174 Adjoint relation {#section-2-174}

The adjoint is defined by

$$\langle C\psi,\phi\rangle_Y
=\langle\psi,C^\dagger\phi\rangle_X. \tag{2.318}$$

Adjointness depends on the inner products and boundary conditions.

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

## 2.178 Composition relation {#section-2-178}

For $A:X\to Y$ and $B:Y\to Z$,

$$B\circ A:X\longrightarrow Z. \tag{2.322}$$

For unbounded operators, composition additionally requires $A(x)\in D(B)$.

## 2.179 Commutator {#section-2-179}

The order sensitivity of two operators is measured by

$$[A,B]=AB-BA. \tag{2.323}$$

Vanishing commutator can express compatible actions, but it is not the same relation as equality or identity.

## 2.180 Intertwining relation {#section-2-180}

An operator $C$ intertwines representations $U_X$ and $U_Y$ when

$$C\,U_X(g)=U_Y(g)\,C
\quad\text{for every }g. \tag{2.324}$$

This is stronger than a graph claim that two objects are associated.

## 2.181 Projection relation {#section-2-181}

A projector obeys

$$P^2=P. \tag{2.325}$$

If $P=P^\dagger$, it is an orthogonal projector; idempotence and self-adjointness are separate conditions.

## 2.182 Isometric embedding {#section-2-182}

An embedding $V:\mathcal H_X\to\mathcal H_Y$ is isometric when

$$V^\dagger V=I_X. \tag{2.326}$$

Surjectivity would additionally require $VV^\dagger=I_Y$.

For the optional native gravitational attachment, $T_g=\Pi_TP_{TT}$ and $T_g^\dagger T_g=P_g$ are supplied conditions. On $\mathcal H_g=\operatorname{im}P_g$, set $S=T_g|_{\mathcal H_g}$ and $Y_g=S\mathcal H_g$. Then $S^\dagger S=I_{\mathcal H_g}$, while $SS^\dagger$ projects onto $Y_g$. For $y=Sx$, $S^\dagger y=x$; the inverse is defined only on this image. An operator $A$ transports as $A_Y=SAS^\dagger$ with domain $S D(A)$, giving $A_YSx=SAx$. This does not supply a trace-out channel, an inverse on every readable state, or a general quantum-to-classical equivalence.

## 2.183 Effective operator {#section-2-183}

For a projection $P$ and complementary projection $Q=I-P$, a formal effective operator is

$$H_{\mathrm{eff}}(z)
=PHP+PHQ\,(z-QHQ)^{-1}QHP. \tag{2.327}$$

It illustrates that eliminating a sector generally produces energy-dependent coupling.

## 2.184 Perturbative response {#section-2-184}

For $H(g)=H_0+gV$, a nondegenerate eigenvalue satisfies at first order

$$E_n(g)=E_n^{(0)}
+g\langle n|V|n\rangle+O(g^2). \tag{2.328}$$

Equation (2.328) holds under standard perturbative hypotheses. It supplies a test of coupling strength rather than a universal law.

## 2.185 Coupled evolution {#section-2-185}

The propagator generated by a self-adjoint Hamiltonian is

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

The disciplined declaration is

$$\mathfrak O_C
=\big(X,Y,D(C),C,C^\dagger,
\mathrm{RelType},\mathrm{Sym},\mathrm{Witness}\big). \tag{2.332}$$

It prevents an operator, its adjoint, a symmetry relation, and a database edge from being collapsed.

## 2.189 Open operator obligations {#section-2-189}

A coupling operator requires a carrier, domain, adjoint and any self-adjoint extension used by the dynamics. Its kernel and constants must have compatible units, and compositions, commutators, projectors and channels must satisfy their defining conditions. Generic operator theory provides tests for a specified native realization; it does not supply an otherwise unspecified kernel, interaction or stability bound.

## 2.190 Coupled sector {#section-2-190}

Let the gravity, matter, phase, and chromatic sectors be represented by

$$\mathcal X_{\mathrm{cpl}}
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

The metric source associated with a matter action is

$$T_{\mu\nu}
=-\frac{2}{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}}. \tag{2.336}$$

It fixes a conventional source interface while leaving the aera-specific realization open.

## 2.194 Gravity response {#section-2-194}

The established metric response may be written

$$G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}. \tag{2.337}$$

A graph dependency involving gravitational self coupling is not a derivation of equation (2.337).

Here $c=1$. The perturbative $\kappa$ in (2.338) is a field normalization, not silently the Einstein coupling in (1.360). That series omits the constant term and assumes the linear term vanishes on an on-shell background. The native nonlinear construction instead retains $q_*=R_C[m+\mathcal F_g(q_*)]$, then $g=\bar g+\Pi_Tq_*$, with the complete source packet and exact geometry of the gravity chapters from "Continuity Perturbation" through "Gravity-Matter Closure". Its Einstein residual is checked for the admitted packet, rather than deduced from a dependency edge.

## 2.195 Self-coupling expansion {#section-2-195}

About a background metric,

$$g_{\mu\nu}=\bar g_{\mu\nu}+\kappa h_{\mu\nu},
\qquad
S_g=\sum_{n\ge 2}\kappa^{n-2}S_g^{(n)}[h]. \tag{2.338}$$

The terms with $n>2$ organize gravitational self-interaction without proving the native meaning of gravitational self coupling.

## 2.196 Covariant exchange constraint {#section-2-196}

For a closed coupled system,

$$\nabla_{\mu}T_{\mathrm{tot}}^{\mu\nu}=0. \tag{2.339}$$

Individual sectors may exchange energy-momentum even when their total is conserved.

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

It is a neutral container, not a recovered definition of Phase--Chromatic Coupling.

## 2.199 Bilinear coupling {#section-2-199}

At quadratic order, a symmetric interaction may be encoded by

$$\mathcal L_{\phi\chi}^{(2)}
=-\frac12\Phi^{\mathsf T}
\begin{pmatrix}m_{\phi}^2&\lambda\\ \lambda&m_{\chi}^2\end{pmatrix}\Phi. \tag{2.342}$$

The source corpus does not establish the matrix entries for Module 6 or the phase-chromatic identifier.

## 2.200 Normal modes {#section-2-200}

The quadratic matrix may be diagonalized by

$$\Phi=R(\theta)\Phi',
\qquad
\tan(2\theta)=\frac{2\lambda}{m_{\phi}^2-m_{\chi}^2}. \tag{2.343}$$

Equation (2.343) holds under its ordinary nondegeneracy assumptions. It supplies a testable template, not a native recovered mixing law.

## 2.201 Nonlinear interaction {#section-2-201}

A higher-order cross term has the generic form

$$\mathcal L_{\mathrm{int}}=-\eta\,\phi^2\chi^2. \tag{2.344}$$

Equation (2.344) is an example. No assigned source declares this term operative.

## 2.202 Geological response channel {#section-2-202}

A chromatic geological response can be typed abstractly as

$$\mathcal R_{\mathrm{geo}}:
\mathcal X_{\chi}\times\mathcal X_{\mathrm{geo}}
\longrightarrow\mathcal Y_{\mathrm{geo}}. \tag{2.345}$$

Equation (2.345) is an interface schema. No recovered native equation.

## 2.203 Linear response {#section-2-203}

Near a reference configuration, the output may be tested through

$$\delta y_{\mathrm{geo}}
=D\mathcal R_{\mathrm{geo}}\big|_{0}
(\delta\chi,\delta x_{\mathrm{geo}}). \tag{2.346}$$

Its derivative, variables, and units remain unspecified at the native construction.

## 2.204 Stability of the coupled block {#section-2-204}

For a linearized system $\dot z=Az$, asymptotic stability requires

$$\max_{\lambda\in\sigma(A)}\operatorname{Re}\lambda<0. \tag{2.347}$$

Stability of a coupled block is additional to the existence of coupling edges.

## 2.205 Typed coupling contract {#section-2-205}

The chapter-level interface is normalized as

$$\mathfrak C_{gm\phi\chi}
=\big(\mathcal X_{\mathrm{cpl}},S_{\mathrm{int}},
\{J_a\},\mathcal R_{\mathrm{geo}},\mathcal P,\mathcal U\big), \tag{2.348}$$

where $\mathcal P$ is provenance and $\mathcal U$ the unresolved typing ledger.

## 2.206 Open coupling obligations {#section-2-206}

The displayed scalar action has the complete variations, mixed stress and off-shell conservation identity derived above. Remaining realization questions concern the specified background and source data, any additional ER action, the geometric attachment and local versus global stability. A response calculation and empirical comparison require those choices; no missing scalar variation is inferred from their absence.

## 2.207 Local equilibrium {#section-2-207}

Let a coupled evolution law be

$$\dot z=F(z;\gamma),
\qquad
F(z_*;\gamma_*)=0. \tag{2.349}$$

The equilibrium and parameter are generic; a concrete native application must specify their types and admissible domain.

## 2.208 Linearization {#section-2-208}

Near the equilibrium,

$$\dot{\delta z}=A_*\delta z+o(\|\delta z\|),
\qquad
A_*=D_zF(z_*;\gamma_*). \tag{2.350}$$

Linear stability is a local statement and cannot establish global persistence.

## 2.209 Spectral criterion {#section-2-209}

For a finite-dimensional autonomous linear system, asymptotic stability follows when

$$\alpha(A_*)
=\max_{\lambda\in\sigma(A_*)}\operatorname{Re}\lambda<0. \tag{2.351}$$

A zero or positive spectral abscissa requires separate analysis.

## 2.210 Lyapunov certificate {#section-2-210}

A sufficient local certificate is a positive function satisfying

$$V(z_*)=0,
\qquad
V(z)>0,
\qquad
\dot V(z)<0
\quad (z\ne z_*). \tag{2.352}$$

This criterion does not identify a Lyapunov function for a particular first-coupling instance.

## 2.211 Quadratic certificate {#section-2-211}

For a Hurwitz matrix, one may solve

$$A_*^{\mathsf T}P+PA_*=-Q,
\qquad
P>0,
\quad Q>0. \tag{2.353}$$

It supplies a method only after a concrete linear operator has been typed.

## 2.212 Coupled block {#section-2-212}

Two interacting sectors have linearization

$$A_*=\begin{pmatrix}A&C\\D&B\end{pmatrix}. \tag{2.354}$$

Stability of A and B separately does not automatically imply stability of the coupled block.

## 2.213 Small-gain condition {#section-2-213}

For compatible stable subsystems, a sufficient feedback condition is

$$\|G_1G_2\|_{\infty}<1. \tag{2.355}$$

Equation (2.355) holds under the usual input-output assumptions. No native gain bound is inferred without specified subsystem operators.

## 2.214 Energy estimate {#section-2-214}

An evolution can be bounded through

$$\frac{dE}{dt}\le -aE+bE^{3/2},
\qquad a>0. \tag{2.356}$$

Equation (2.356) is a local estimate. It yields a basin only after constants and norms are established.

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

## 2.217 Coupling threshold {#section-2-217}

A stability boundary may be defined abstractly by

$$\gamma_c=\inf\{\gamma:\alpha(A(\gamma))\ge 0\}. \tag{2.359}$$

The existence and uniqueness of such a threshold require continuity and domain assumptions.

## 2.218 Bifurcation test {#section-2-218}

A simple eigenvalue crossing is tested by

$$\operatorname{Re}\lambda(\gamma_c)=0,
\qquad
\frac{d}{d\gamma}\operatorname{Re}\lambda(\gamma_c)\ne0. \tag{2.360}$$

It does not identify the resulting branch without additional nonlinear information.

## 2.219 Fixed-point contraction {#section-2-219}

For a coupling update map, local uniqueness follows if

$$\|D\mathcal C(z)\|\le q<1 \tag{2.361}$$

Throughout a complete invariant neighborhood. A first-coupling application requires an explicitly defined update map satisfying this bound.

For current gravitational update $\mathcal U(q,m)=R_C[m+\mathcal F_g(q)]$, an invariant complete domain and contraction constant $r<1$ give a unique fixed point and $\|q_n-q_*\|\le r^n\|q_0-q_*\|$. Differentiation yields

$$(I-A)\delta q=B\delta m,\qquad A=D_q\mathcal U,\quad B=D_m\mathcal U,\qquad\delta q=(I-A)^{-1}B\delta m. \tag{2.362}$$

For $\|A\|<1$, the Neumann series establishes the inverse and $\|(I-A)^{-1}\|\le(1-\|A\|)^{-1}$. Projection gives the metric response in the "Linearization of a nonlinear map" section of "Continuity Perturbation". This theorem is conditional on its actual bounds and does not invent a first-coupling map or prove global stability of all native states.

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

For independent sectors, the reference generator is

$$\mathcal L_0=\bigoplus_{a=1}^{N}\mathcal L_a. \tag{2.365}$$

It supplies the comparison state from which coupling effects may be identified.

## 2.224 Interaction deformation {#section-2-224}

A coupled model is organized as

$$\mathcal L=\mathcal L_0+\sum_{a<b}\lambda_{ab}\mathcal I_{ab}. \tag{2.366}$$

Each interaction term requires a domain, symmetry class, dimensions, and provenance.

## 2.225 Weak-coupling expansion {#section-2-225}

When the deformation is perturbative,

$$\mathcal O(\lambda)
=\mathcal O^{(0)}+\lambda\mathcal O^{(1)}
+\lambda^2\mathcal O^{(2)}+\cdots. \tag{2.367}$$

Convergence, asymptotic validity, and truncation error are separate obligations.

## 2.226 Exact interaction map {#section-2-226}

A mathematically complete coupling must include

$$\mathcal C_{ab}:D_{ab}\subseteq X_a\times X_b\longrightarrow Y_{ab}. \tag{2.368}$$

Equation (2.368) is a typing requirement. A title or dependency edge cannot replace this map.

## 2.227 Composition law {#section-2-227}

Sequential couplings are composable only when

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

An internally exchanging closed system obeys

$$\sum_a J_a=0. \tag{2.371}$$

Equation (2.371) is a balance condition. It becomes physical only after each current and conservation law is typed.

## 2.230 Stable coupling region {#section-2-230}

A parameterized stable region can be defined by

$$\Omega_{\mathrm{stab}}
=\{\lambda:\alpha(A(\lambda))<0\}. \tag{2.372}$$

Its boundary is not known until the native operator is known.

## 2.231 Response kernel {#section-2-231}

Linear response has the form

$$\delta y(t)=\int_{-\infty}^{t}K(t-s)\,\delta x(s)\,ds. \tag{2.373}$$

Causality, memory, regularity, and units belong to the kernel specification.

## 2.232 Effective reduction {#section-2-232}

Eliminating an auxiliary sector may yield

$$\mathcal L_{\mathrm{eff}}
=\mathcal L_{aa}-\mathcal L_{ab}\mathcal L_{bb}^{-1}\mathcal L_{ba}. \tag{2.374}$$

Equation (2.374) holds under invertibility assumptions. An effective coupling is not automatically identical to a fundamental one.

## 2.233 Scale dependence {#section-2-233}

Running parameters are represented by

$$\mu\frac{d\lambda_i}{d\mu}=\beta_i(\lambda). \tag{2.375}$$

Native beta functions must be specified before this renormalization-flow criterion can be applied.

## 2.234 Identifiability {#section-2-234}

For observable map Y, regular first-order local parameter identifiability is certified by

$$\operatorname{rank}\left(\frac{\partial Y}{\partial\lambda}\right)
=\dim\lambda. \tag{2.376}$$

A model may be internally consistent while its coupling parameters remain observationally degenerate.

## 2.235 Prediction residual {#section-2-235}

Comparison with data can be organized by

$$r(\lambda)=Y_{\mathrm{obs}}-Y_{\mathrm{model}}(\lambda). \tag{2.377}$$

No experimental result is created by defining the residual.

## 2.236 Volume IX coupling contract {#section-2-236}

The volume-level structure is normalized as

$$\mathfrak V_9
=\big(\mathcal A,\mathcal D,\mathcal C,\mathcal G,
\mathcal S,\mathcal E,\mathcal P,\mathcal F_{\mathrm{open}}\big), \tag{2.378}$$

where constructions, domains, couplings, graphs, stability, evidence, provenance, and open requirements remain separate.

## 2.237 Interpretation and scope {#section-2-237}

The admitted Genesis--GR representation and typed-operation correspondence are established in the "Typed closure contract" section of "Gravity-Matter Closure". Fixed-point response is specified in the "Fixed-point contraction" section of "Coupling Limits and Stability"; the phase and chromatic actions and sector stresses are supplied in the field-theory chapters. The scalar potential branch and interacting equations follow from the action in the "Derivative interaction" section of "Gravity, Matter, and Field Coupling".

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

The fields denote spacetime, black-hole region, horizons, parameters, equations, assumptions, provenance, and unresolved requirements.

The current native horizon record is $\mathcal B_H=(K_H,\Omega_H,C_H,W_H,R_{\mathrm{out}})$, with information invariant $\mathcal I_{\mathrm{BH}}=(\Omega_H,C_H,W_H,\chi_H,K_H)$. These structural components are not silently the stationary angular velocity $\Omega_H$ of (2.389): the identical historical glyph has different typed roles. The current source retains both the native record and the readable Lorentzian geometry. On an admitted smooth readable domain, the Genesis representation of the "Typed closure contract" section of "Gravity-Matter Closure" carries the complete metric, source and boundary data and reproduces exact curvature, not merely weak-field curvature. This supports evaluating a specified black-hole geometry and its invariants; it does not produce a microscopic preimage, global extension or state count from the name of a solution family.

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

## 2.271 Area-encoding template {#section-2-271}

A conventional horizon-information relation is

$$S_H=\frac{A_H}{4G\hbar}. \tag{2.410}$$

Equation (2.410) holds in semiclassical gravity. It is not a recovered Module 15 encoding law.

Here $c=k_B=1$. The native entropy account uses $k_B\ln N_H$ and the explicit microconfiguration constraint in the "Bekenstein-Hawking entropy" section of "Black-Hole Thermodynamics and Radiation"; it is not inferred solely from the geometric area relation.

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

For a non-null boundary, the Gibbons-Hawking-York term is

$$S_{\mathrm{GHY}}
=\frac{1}{8\pi G}\int_{\partial M}K\sqrt{|h|}\,d^3x. \tag{2.421}$$

Boundary orientation and sign conventions must be stated.

## 2.284 Surface gravity for static roots {#section-2-284}

For a simple root r_h of equation (2.411),

$$\kappa_h=\frac12\left|f'(r_h)\right|. \tag{2.422}$$

Equation (2.422) holds under a standard time normalization.

## 2.285 Null-geodesic potential {#section-2-285}

Equatorial null motion can be organized by

$$\dot r^2+V_{\mathrm{eff}}(r;E,L)=0. \tag{2.423}$$

The potential is solution- and coordinate-dependent, while observable lensing quantities require invariant interpretation.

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

$$\mathrm{TrappedSurface}
+\mathrm{Causality}
+\mathrm{Convergence}
\Longrightarrow\mathrm{GeodesicIncompleteness}. \tag{2.426}$$

Equation (2.426) is a theorem schema. Complete hypotheses, theorem variants, and conclusions must be supplied for a proof claim.

## 2.289 Interpretation and scope {#section-2-289}

For each admitted metric with its complete source and boundary data, the Genesis--GR attachment preserves the geometry and typed horizon and curvature calculations, as shown in the "Typed closure contract" section of "Gravity-Matter Closure". A coordinate pole requires a suitable regular chart before this smooth-domain statement is used. This correspondence does not prove that a native fixed point realizes every charged or rotating family, nor permit a source to be defined retrospectively by a desired metric.

The established solution families provide precise conditional comparisons. Native selection of a particular family and its observational consequences require further dynamical and measurement input.

## 2.290 Thermal signature {#section-2-290}

The stationary semiclassical temperature is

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

Equation (2.430) holds with its horizon normalization and boundary conditions specified.

## 2.294 Horizon restriction {#section-2-294}

A bulk phase field restricts to a horizon by pullback,

$$\phi_H=\iota_H^{*}\phi,
\qquad
\iota_H:\mathcal H\hookrightarrow M. \tag{2.431}$$

## 2.295 Restricted evolution {#section-2-295}

A native horizon dynamics would require an operator

$$U_H(t):\mathcal X_H\longrightarrow\mathcal X_H. \tag{2.432}$$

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

## 2.301 Tidal signature {#section-2-301}

Geodesic deviation obeys

$$\frac{D^2\xi^{\mu}}{D\tau^2}
=-R^{\mu}{}_{\nu\rho\sigma}
u^{\nu}\xi^{\rho}u^{\sigma}. \tag{2.438}$$

It connects curvature to measurable relative acceleration.

## 2.302 Curvature invariant {#section-2-302}

For Schwarzschild geometry,

$$K=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
=\frac{48G^2M^2}{r^6}. \tag{2.439}$$

It distinguishes the curvature singularity from the regular horizon.

## 2.303 Echo-delay template {#section-2-303}

A near-horizon reflecting structure may produce a delay scaling as

$$\Delta t_{\mathrm{echo}}
\sim2\left|r_*(r_{\mathrm{barrier}})-r_*(r_0)\right|. \tag{2.440}$$

Equation (2.440) is a phenomenological template. It is not evidence that echoes or a reflecting surface were observed.

## 2.304 Parameter residual {#section-2-304}

A strong-gravity test may use

$$r_i=d_i-m_i(\vartheta). \tag{2.441}$$

Data, covariance, calibration, and model systematics must accompany the residual.

## 2.305 Likelihood comparison {#section-2-305}

For Gaussian residuals,

$$-2\log\mathcal L(\vartheta)
=r^{\mathsf T}C^{-1}r+\mathrm{constant}. \tag{2.442}$$

It supplies an inference form, not an experiment or result.

The displayed constant is parameter independent only when the covariance is fixed. If $C=C(\vartheta)$, retain $\log\det C(\vartheta)$ and the corresponding normalization in the likelihood. The current native parameter record additionally requires its frozen version to precede opening the target data; later choices are post-hoc and cannot count as primary confirmation. External-data testing has not yet been performed. Exact readable geometry and native spin-2 closure do not change that empirical status.

## 2.306 Interpretation and scope {#section-2-306}

Strong-gravity signatures become testable only after a spacetime solution, source model and observable map have been supplied. The native horizon constructions and conventional geometric comparisons retain their stated assumptions. A proposed signal must still be propagated through an instrument model and compared with competing explanations.
