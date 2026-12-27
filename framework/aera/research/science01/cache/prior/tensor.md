# What r19 establishes about the tensor and the wave

*Technical response to findings M1 and M2. Numbers refer to physical PDF pages of the frozen r19 reader. The new checks below are separate from the manuscript. Their local variables are confined to this note.*

The short audit correctly identifies two missing inferences. Why should this particular gravitational sector arise from the underlying rules? Why should its graph update give a wave moving at a known speed in physical space? It misses several results between those questions. In particular, aera already derives the update by varying a specified discrete action. A result conditional on an action can be a valid theorem even when the choice of action remains a physical hypothesis.

## M1 · Where does the tensor come from?

Imagine following one wave on a graph. One number at each site could describe its height. A gravitational polarization asks a different question. How does the change act along two directions at once, and how does that description change when we turn the axes? Specifying a rule for the heights alone leaves that question unanswered.

| Source in r19 | Premises and conclusion |
|---|---|
| §1.8, p. 63, (1.20)–(1.21) | For a nonzero Fourier vector, the projected symmetric gradient of a vector vanishes. Each term contains one projected wave vector, which is zero. This rules out that specific shortcut from a one-form. |
| §§1.19–1.21, pp. 79–86, (1.71), (1.81)–(1.89) | Native feedback uses specified response maps. The gravitational record includes the tensor restriction. A compatible zero-preserving readout sends the native constraint kernel into the readable kernel. This implication alone gives neither a preimage for every readable state nor equality of gauge orbits. |
| §1.24, p. 88 and §1.29, pp. 93–95, (1.122)–(1.131) | The spin-two sector is adopted. In the flat vacuum radiative setting, the wave equation, gauge freedom and permitted boundary transformations give a transverse, traceless (TT) tensor with two components. Rotation of the transverse basis gives phases with twice the rotation angle. |
| §2.7, pp. 207–209, (2.16)–(2.19) and §2.23, pp. 228–229, Fig. 2.13 | The graph contribution to a metric is constructed from symmetric weights contracted with supplied spacetime covectors. The inverse is exact on the specified image under rank, coupling and admissibility conditions. The example realizes a curved metric. The covectors and background already bring geometric data into the calculation. |
| §§2.30–2.34, pp. 234–239, (2.91), (2.97), (2.103) | The paper adopts the Einstein–Hilbert action and matter terms. The linearized Einstein tensor evaluated on a Lie derivative of the metric equals the Lie derivative of the background Einstein tensor. On a sourced solution one must transform the entire residual, including matter. |
| §3.46, p. 409, (3.121) and §12.251, p. 1205, (12.325) | A map descends to equivalence classes if it respects equivalence. Applying the TT projector requires an actual tensor, a spatial metric and a nonzero mode. Both are usable tests for a proposed microscopic realization. |
| §§34.1824–34.1827, pp. 3504–3507, (34.2451)–(34.2460) and §34.1832, pp. 3512–3513, (34.2468)–(34.2469) | Given unit directions and nonnegative diagnostic weights, the paper constructs a symmetric moment, removes its trace and determines exact directional TT properties. Selecting the direction that maximizes geometric power still requires independent physical admission tests. |

**Verdict.** There are constructive tensor results in the manuscript. The stronger claim that the underlying aera rules by themselves force a physical massless gauge field with two helicities remains unsupported by the identified results. The difference matters because the field representation, its gauge redundancy and its actual dynamics are separate questions.

### A worked example connecting Chapters 1 and 34

This proposed teaching example combines the existing edge moment and projector. Take the viewing direction along the third axis. In its perpendicular plane let four unoriented unit edges point along the two coordinate axes and the two diagonals. Give them respective nonnegative weights \(w_1,w_2,w_3,w_4\), with the positive-slope diagonal third. For edge direction \(n_e\), the moment is \(C_2=\sum_e w_e n_e n_e^T\). Project and remove the two-dimensional trace. Subtracting an isotropic three-dimensional trace first has no effect on this final TT projection.

The resulting two-by-two block is

\[
\begin{pmatrix}a&b\\ b&-a\end{pmatrix},
\qquad a=(w_1-w_2)/2,\quad b=(w_3-w_4)/2.
\]

The diagonal directions each contribute half their weight to both diagonal entries and opposite signs to the off-diagonal entry. This proves the formula. The choice \((3,1,4,2)\) gives \((a,b)=(1,1)\). Four equal weights give zero. Under the passive basis rotation in (1.130), direct multiplication gives \(a'+ib'=e^{-2i\psi}(a+ib)\). The positive weights allow both independent components to vary near an equal positive baseline.

This builds a tensor with the double-angle law from **supplied geometric directions and weights**. The same law can hold for a static pattern. Establishing a propagating gravitational mode requires more. In particular, a pure screen trace and a longitudinal symmetric gradient both have zero TT projection. For a wave vector along the third axis, any symmetric gradient of that Fourier form has zero transverse block, whereas a nonzero screen trace has a nonzero transverse block. Thus the projector alone cannot identify exactly which discarded components are gauge.

### What would answer the remaining objection?

Identify a specific rule from the native source that supplies the directions or replaces them with a defined intrinsic construction. Derive the weights and channel selection without using the required gravitational answer as input. Show that the resulting field has nonzero physical modes, the correct transformation law and consistent evolution. Specify which native configurations are equivalent, prove that the readout respects that equivalence, and show how the required gauge transformations and physical degrees of freedom arise on the stated image. Test the zero, degenerate and forbidden cases. An effective theory may instead declare these inputs as postulates and state exactly what it derives from them. That route changes the scope of the claim.

## M2 · Which wave law is derived?

The graph recurrence is stated in §1.14, pp. 70–72, (1.46)–(1.54). The later §2.3, pp. 201–203, (2.2)–(2.7), explains its discrete variational origin. Section 12.50, pp. 1078–1080, (12.90) and Fig. 12.26, repeats its gravitational specialization. The dependency starts at the **chosen discrete action**. The audit should acknowledge this part of the derivation.

For local notation let \(u_n\) denote the real GravMode vector at update \(n\), \(s\) the positive GraphSpeed coefficient, \(L\) the finite symmetric weighted ERLap and \(f_n\) the optional GraphForce. Equation (2.5) uses

\[
 S_d=\sum_n\left(\tfrac12\|u_{n+1}-u_n\|^2
 -\tfrac12s^2u_n^TLu_n+f_n^Tu_n\right).
\]

At an interior step with fixed endpoints, variation gives \(2u_n-u_{n-1}-u_{n+1}-s^2Lu_n+f_n=0\). Reorder terms and set the probe force to zero. This gives (1.48) exactly. The action fixes the particular kinetic and restoring terms. A scalar can satisfy the same recurrence. The derivation alone neither selects the action from aera's primitive rules nor fixes the spin of its amplitude.

**Zero mode.** Section 1.34, p. 105, especially its final paragraph following (1.165), supplies a substantive sufficient condition. If a twice continuously differentiable restoring potential is invariant under small uniform shifts for every nearby configuration, differentiation gives \(D^2E(x)\mathbf1=0\). Smooth edge-difference potentials have that symmetry. A constant mode in the admitted sector then retains zero restoring stiffness under such Hessian corrections. Section 1.136, p. 152, supplies the opposite test. Adding positive stiffness proportional to the sector projector can preserve sector membership and avoid leakage while shifting the eigenvalue. The fuller branch condition excludes that change by assumption. An all-orders calculation would have to establish the symmetry or its replacement for the full correction class.

**Continuum.** Section 2.14, pp. 219–221, (2.48)–(2.50), already proves a fixed-positive-parameter scalar surface-propagator limit for a specified chain. Its static scalar result does not recover a tensor numerator, a clock or a causal prescription. Section 1.30, pp. 96–97, (1.133)–(1.137), separates a calibrated speed bound from null rays in an assumed readable metric. Section 12.53, pp. 1083–1084, (12.96)–(12.98), correctly asks for a specified family, maps and mode of convergence.

### A controlled wave limit for the illustrated weights

This is an **additional conditional calculation**, supplied here for evaluation. It generalizes the one-dimensional rings in Figures 1.5 (p. 73) and 2.1 (p. 203) by a choice of refinement. A periodic three-dimensional product is a sensitivity check. The manuscript does not require that product to represent physical space.

Take a periodic box in \(d=1\) or \(3\) dimensions of fixed side length \(\ell\). Use \(N\ge5\) sites on each axis with spacing \(h=\ell/N\), a clock step \(\tau>0\) and fixed ratio \(h/\tau\). Give neighbors one and two steps away along each axis weights 1 and 0.2 on both sides, with no other edges. This independently supplies spatial coordinates and a clock. The mesh spacing is an auxiliary choice and is not automatically the edge length defined by (N.2a).

For fixed nonzero continuum wave vector \(k=2\pi m/\ell\) with integer vector \(m\), use its sampled Fourier mode. A shift by one step in direction \(j\) multiplies that mode by \(e^{ihk_j}\). Opposite shifts add to twice the cosine. Thus

\[
 \lambda_h(k)=\sum_{j=1}^d[4\sin^2(hk_j/2)+0.8\sin^2(hk_j)]
 =\tfrac95 h^2 |k|^2-\tfrac7{20}h^4\sum_j k_j^4+O(h^6|k|^6).
\]

On the principal oscillatory branch of (1.51),

\[
 \omega_h=\frac{2}{\tau}\arcsin\!\left(\frac{s\sqrt{\lambda_h}}{2}\right)
 =s\sqrt{9/5}\,\frac h\tau |k|+O(h^2)
 \quad\text{for fixed } k.
\]

For a fixed finite Fourier sum with the same branch amplitudes, the interpolated mode phases therefore converge uniformly on bounded time intervals. Indeed \(|e^{it\omega_h}-e^{it\omega}|\le |t|\,|\omega_h-\omega|\), and the number of terms is fixed. The limiting scalar wave speed is \(s\sqrt{9/5}\,h/\tau\). This is a restricted mode limit. It does not establish a general initial-value limit on irregular ER graphs. It also exposes the calibration freedom. Choosing a different clock changes the speed without changing the graph or its dimensionless recurrence.

**A countertest for extrapolation.** With \(y=\sin^2(hk_j/2)\in[0,1]\) the per-axis symbol is \(7.2y-3.2y^2\), increasing to 4. For even \(N\) the corner attains \(4d\). The strict upper stability condition for every nonzero mode is \(ds^2<1\). Both illustrated coefficients work on the rings. Copying 0.6 to this three-dimensional product yields \(s^2\lambda_{\max}=4.32\) and a root of magnitude about 1.748. Copying 0.52 yields 3.2448. The discrepancy is a property of the proposed extension. Neither original figure fails its stated one-dimensional test. At zero frequency the repeated root permits a linear solution unless its slope is excluded.

### What to carry forward

Add direct references from §1.14 to §§1.34, 1.136, 2.3, 2.14 and 12.53. Identify which of the wave law, graph weights, kinetic action, shift symmetry, tensor representation and measurement maps are axioms, source models or consequences. For a stronger physical claim, supply the actual native family, link its metric and clock to the measurement scheme independently of the desired speed, establish the convergence range and constraint propagation, and show how its causal behavior and polarizations match the same geometry used by the detectors. A successful test on the illustrative family would remain an example.

## Reproduction

Run `python -B tensor_test.py` with Python 3.10 or newer. `tensor_results.json` records the checks. Exact rational arithmetic verifies the example's two TT components, their balanced cancellation, stationarity, perturbation response and the shift test. Floating-point checks cover 23 rotated bases, both rings, the three-axis stability countertest and the refinement sequence. Maximum absolute recurrence residuals for 25 updates at every site were approximately \(1.36\times10^{-15}\) and \(9.09\times10^{-16}\). These are numerical residuals for synthetic examples. They carry no observational significance.
