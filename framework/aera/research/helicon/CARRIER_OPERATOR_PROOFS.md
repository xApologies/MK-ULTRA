# Focused Helicon carrier and operator recovery — r02

This is a source-recovery and proof proposal, not an amendment to the maintained manuscript or QMO. The source files were read directly and rehashed; exact paths, hashes and numbered full texts are in `EXACT_SOURCE_RECEIPT.json`. Previous scalar-wake and half-turn proofs remain intact. The following distinguishes actual source-defined parameter families from hypotheses that have not been realized in a native instance.

## 1. Recovered objects and their noninterchangeable types

The source locations below use the complete filenames in the receipt.

| Source | Recovered mathematical object | What is actually supplied |
|---|---|---|
| Atlas `52_UNIT_STRING_CONFIGURATION_GRAPH.md`, lines 5–38 | Configuration graph with tuple-valued edge records | An edge must preserve the Unit-String invariant and chirality/persistence/admissibility constraints. Scalarization is explicitly downstream and task-specific. |
| Atlas `57_UNIT_STRING_TO_HELICON_DESCRIPTOR.md`, lines 1–95; `58_HELICON_EQUIVALENCE_AND_QUOTIENT.md`, lines 1–65 | Descriptor J_H and equivalence-class carrier | A source-compatible descriptor construction and quotient; the descriptor-extraction rules remain candidate formalization. |
| Atlas `59_PI_ROTATION_REDUCTION_WITHOUT_CALCULUS.md`, lines 11–75 | Involution r_pi, pullback R_pi, P_± | An exact finite/discrete symmetry construction, conditional on a declared configuration involution and equivariant weights. It is not an initialized continuous evolution. |
| Atlas `64_RECOVERED_ADMISSIBILITY_TRANSITION_OPERATOR.md`, lines 7–103 | Primitive row-normalized admissibility kernel and transition/defect normalizations | A_ij=alpha_ij theta_ij gamma_ij, row sum one, T_A and I−T_A. |
| Atlas `65_CONFIGURATION_LEVEL_ADMISSIBILITY_LIFT.md`, lines 1–59 | Configuration kernel A_U | Its typed constraints and row-normalization are supplied. The actual lift from primitive state/path admissibility is explicitly still an implementation/recovery task. |
| Atlas `66_HELICON_QUOTIENT_OF_ADMISSIBILITY_DYNAMICS.md`, lines 1–81 | Equitable normalized quotient T_H^Q and I−T_H^Q | Exact conditional quotient construction. This does not supply a particular A_U instance. |
| Atlas `67_HISTORICAL_LH_IDENTIFICATION_BOUND.md`, lines 1–73 | Historical L_H(H_alpha)=lambda_alpha H_alpha | No matrix/kernel and no normalization. Its stronger suggested identification is already appropriately qualified in r01 §§32.391–32.404. |
| Atlas `44_ANCHOR_LOCALIZED_HELICON_CONNECTION.md`, lines 9–89 | Static S³ connection A_H=(k_0+alpha eta) theta | A genuinely source-defined parameter family obtained from a screened elliptic equation; no time-dependent evolution is supplied. |
| Atlas `43_HELICON_CURVATURE_DIRECTIONAL_READOUT.md`, lines 31–42 | L_H(p,v)=||i_v F_H||² | A scalar directional load. It is not the historical spectral operator despite reusing the characters L_H. |
| `L08B_ROAD_HELICON_SELECTOR.md`, §§2–8 | Partial set-valued Road-to-Helicon correspondence | Complete admitted Road data are retained, but no unique eigenmode selector, rank, vector-space structure or SU(3) structure is asserted. |
| `ASTRAEUS_HELICON_HERMITIAN_SU2_HACK_R6_20260827.md`, §§3–8 | Spectral pairing versus downstream Hermitian bundle | The pairing symbol does not supply positivity, complex rank or a preserved Hermitian form. The downstream bundle is separately axiomatized. |

The bounded implementation search in the already organized machine-readable corpus found no Python/notebook definition matching a Helicon matrix/kernel/operator implementation. Exact searches for `A_U(c,d)` reach the same Atlas v8 definition, watcher and roadmap, not a later executable lift. This is a search result, not a theorem of global nonexistence. The native-QMO worker independently investigates the maintained registry and later native gravitational checkpoints.

## 2. Internal configuration normalization — complete conditional comparison

**Source premises.** Atlas52 supplies admissible configuration edges and task-specific scalarization; Atlas60 uses W and D−W; Atlas64–66 supply row-normalized transition and defect conventions. Let V be a finite selected configuration sector. Suppose an admitted scalarization supplies W_ij≥0 with finite row sums d_i=Σ_j W_ij>0 on this sector. Define D=diag(d_i) and T=D^{-1}W. This last identification is a declared comparison of the two constructions, **not** a recovered formula deriving the native A_U from primitive paths.

Then

\[
L_{\rm conf}=D-W=D(I-T),\qquad
L_{\rm conf}f=\lambda Df\ \Longleftrightarrow\ (I-T)f=\lambda f.
\]

**Proof.** Multiply I−D^{-1}W on the left by D. Since each d_i is positive, multiplication by D is invertible, proving the generalized-eigenvalue equivalence. In particular, ordinary eigenvalues of D−W and I−T are not generally equal. If D=dI, they differ by the common factor d; otherwise the eigenvector identification needs proof and cannot be assumed.

**The source-normalized case.** When the actual supplied scalarized kernel is W=A_U and its rows sum to one, D=I and the equality L_conf=I−T_U is exact. This is an internal identity of that declared normalized sector. It does not prove that this W arose from the unsupplied configuration lift, or that either operator equals historical L_H. No edge, self-loop or transition is added.

**Isolated configurations.** Atlas65 conditions its normalization on a nonempty successor set. A zero row has d_i=0, so D^{-1} is not defined there. The comparison applies only to a sector whose included rows have positive internal degree. A directed restriction also requires that the intended normalized rows be computed on the chosen sector; simply discarding outgoing successors changes the kernel. An absorbing self-loop is not supplied here and must not be inserted as a normalization convenience.

**Weighted self-adjointness.** If additionally W=W^T, work over C^V with the declared positive inner product <f,g>_D=Σ_i d_i conjugate(f_i)g_i. Then T is self-adjoint in this inner product, and

\[
\langle f,(I-T)f\rangle_D
=\frac12\sum_{i,j}W_{ij}|f_i-f_j|^2\ge0,
\quad
S=D^{1/2}(I-T)D^{-1/2}
=D^{-1/2}(D-W)D^{-1/2}.
\]

Indeed DT=W=W^*, which proves self-adjointness. Expanding the squared difference and using symmetry gives the energy identity. The displayed conjugation is an exact similarity, so S and I−T share spectra. Jensen's inequality gives

\[
\|Tf\|_D^2
\le\sum_i d_i\sum_jT_{ij}|f_j|^2
=\sum_jd_j|f_j|^2,
\]

where Σ_i d_i T_ij=Σ_i W_ij=d_j. Thus Spec(T)⊆[−1,1] and Spec(I−T)⊆[0,2]. Positivity here is an operator statement on the stipulated finite scalarized sector, not a physical energy assertion or a derivation of a native complex Hilbert carrier. Complexification is a mathematical option; the same proof works over R.

**Rotation compatibility.** If a permutation r of V preserves W, W_{ri,rj}=W_{ij}, it preserves d_i. For (Rf)_i=f_{ri}, direct index substitution yields RW=WR and RD=DR, hence RT=TR and R(I−T)=(I−T)R. For r²=id, R is a self-adjoint isometry in the D inner product and P_±=(I±R)/2 are orthogonal projections onto invariant sectors. This proves that normalization preserves the source's finite half-turn symmetry under its explicit equivariance condition; it does not prove a dynamically selected angular-calm state.

**Diagnostic irregular-degree check, not a native instance.** On the three-vertex path with unit edge weights, D=diag(1,2,1). For f=(1,−1,1), Tf=−f and (I−T)f=2f, whereas (D−W)f=(2,−4,2), not a scalar multiple of f. This exact counterexample prevents an unjustified ordinary-eigenvector identification. It does not choose the missing native W or A_U.

**Units and update parameter.** T and I−T are dimensionless under row normalization. If W has a common weight unit, D and L_conf carry that unit and the generalized eigenvalue λ above is dimensionless. None of these constructions identifies an iteration index with physical time.

Suggested insertion: the normalization discussion near r01 §§32.378–32.390, with a concise link from §32.395. The historical-identification qualification remains unchanged.

## 3. An exact test that separates transition and defect normalization

For every nonempty row-normalized quotient from Atlas66,

\[
T_H^Q\mathbf1=\mathbf1,\qquad
(I-T_H^Q)\mathbf1=0.
\]

Consequently T_H^Q and I−T_H^Q are different operators even though every T_H^Q eigenvector is an eigenvector of the latter with eigenvalue 1−μ. A native identification that mapped a historical constant mode to the quotient constant vector would still need the historical eigenvalue: 1 selects the transition value and 0 selects the defect value on that vector. This is a discriminating requirement, not evidence that either historical eigenvalue is known. Without the carrier map, even this test cannot be applied to historical L_H.

**Proof.** Each row sums to one, so T1=1; subtraction gives (I−T)1=0. Since 1≠0 on a nonempty carrier, the two images differ. The affine eigenvalue rule follows by subtraction. No new native function or chosen numerical parameter is used.

This sharpens §§32.393–32.395 without relabeling an operator candidate as the historical operator.

## 4. A recovered static connection family and its actual closure

**Source family.** Atlas44 specifies a finite anchor set on a smooth compact connected S³ with a smooth Riemannian metric, a smooth normalized anchor kernel K_sigma, real anchor weights q_a, a nonnegative localization scale μ_H and

\[
(-\Delta_3+\mu_H^2)\eta=\rho,
\quad \rho(p)=\sum_aq_aK_\sigma(d_3(p,p_a)),
\quad A_H=(k_0+\alpha\eta)\theta.
\]

Take the source's **smooth-kernel branch**: p↦K_sigma(d_3(p,p_a)) must actually be smooth at the anchor and cut locus, not merely K_sigma smooth as a one-variable function. The finite anchor sum then gives ρ∈C∞. No anchor, charge, scale or profile is assigned a convenient value. The physical interpretation of these parameters is not established by their mathematical existence.

**Unique parameterized solution when μ_H>0.** Fix a geometric length unit for the analytic norm estimates and express the metric and μ_H in that unit; physical dimensions are restored below. With Δ=div grad, the bilinear form

\[
a(u,v)=\int(\nabla u\cdot\nabla v+\mu_H^2uv)\,dV
\]

is coercive on real H¹(S³): a(u,u)≥min(1,μ_H²)||u||²_H¹. The functional v↦∫ρv is bounded. The coercive variational existence theorem therefore supplies a unique weak H¹ solution; elliptic regularity gives a smooth solution because the coefficients and ρ are smooth. Alternatively, the complete orthonormal eigenbasis −Δe_j=λ_j e_j gives the same solution by η_j=ρ_j/(λ_j+μ_H²); all denominators are strictly positive. The spectral series converges in H¹ and bootstraps to smoothness. This is a proof of the source's uniqueness assertion, not an added evolution law.

The energy identity yields

\[
\|\eta\|_{L^2}\le\mu_H^{-2}\|\rho\|_{L^2},
\qquad
\int\eta\,dV=\mu_H^{-2}\sum_aq_a.
\]

For the first bound, multiply the equation by η and integrate, discard the nonnegative gradient term, and apply Cauchy–Schwarz; handle η=0 separately. For the second, integrate the equation and use compactness without boundary and the declared kernel normalization. Replacing ρ by a difference gives the same bound for differences of solutions, so the parameter-to-field map is controlled in L² while μ_H remains bounded away from zero.

**The μ_H=0 boundary.** Integrating forces Σ_aq_a=0. Conversely, for a smooth zero-mean source, the spectral formula η_j=ρ_j/λ_j for j>0 gives a solution, unique only after fixing its mean. An arbitrary constant remains otherwise. In particular, nonnegative charges with at least one strictly positive charge do not admit an unscreened solution on compact S³. This is a precise admissibility restriction of the supplied source equation.

**Curvature.** In the source's S³≅SU(2) branch, θ is the Maurer–Cartan form satisfying dθ+θ∧θ=0. Let k=k_0+alpha eta. Then

\[
d(k\theta)+(k\theta)\wedge(k\theta)
=dk\wedge\theta+k(k-1)\theta\wedge\theta.
\]

The proof is the product rule and the Maurer–Cartan equation. The family produces smooth connection and curvature data for every admissible parameter packet. It does not prove unique physical localization, a historical spectral operator, a Time-Shell map, feedback, or temporal stability. In particular, static elliptic uniqueness is not a stability theorem for an unspecified dynamical system.

The source's nonuniform-amplitude implication requires nonconstant total ρ and alpha≠0. If eta were constant, the equation would make ρ=μ_H²eta constant, a contradiction; hence k is nonconstant and dk is nonzero somewhere on the connected base. Merely nonuniform anchor positions do not preclude cancellations in their total source, and alpha=0 leaves the connection homogeneous. This conditional departure from homogeneity does not itself establish a quantitative localization bound, compact support or a physical halo profile.

**Explicit original-panel correction.** The proposed section32.300 replaces the old schematic equation32.353, “nonuniform anchor data → nonuniform connection amplitude → localized Helicon curvature”, by the source-proved chain “ρ nonconstant, alpha≠0, μ_H>0 ⇒ k nonconstant ⇒ dk not identically zero on the connected base.” The persistent equation identity is preserved, the exact old panel is recorded in `SECTION_PROPOSALS.json`, and the immutable r01 baseline retains the original. The correction removes an unsupported localization inference rather than asserting new physics.

If the base metric has a geometric length unit L and eta has unit E, then [μ_H]=L^-1, [K_sigma]=L^-3, [q_a]=E L, [alpha]=E^-1 and k is dimensionless. These are consistency requirements of this source family, not an absolute physical calibration.

## 5. Why the connection family cannot silently fill the AH wake input

The recovered AH representation is a scalar one-form H=H_i dx^i with F=dH (Clover V04_C01 §§33.5–33.6 and V04_C03 §§35.1–35.4; parent independently recovers AH in the operative source). Atlas44 instead supplies an su(2)-valued connection with curvature dA+A∧A. Atlas22 defines only a candidate transduction socket from the global connection carrier to a local Helicon carrier. It gives no formula identifying those two fields.

This is a substantive type distinction. Even a proposed constant linear scalarization ell:su(2)→R does not automatically preserve the curvature formula:

\[
d\ell(A)=\ell(dA),\qquad
\ell(F_A)=d\ell(A)+\ell(A\wedge A).
\]

If ell were required to preserve curvature for **all** members of the source's Maurer–Cartan connection family, then for any admitted nonzero k the values of θ span su(2), and ell([X,Y])=0 for every X,Y∈su(2). The brackets span su(2), so ell=0. Thus a fixed nonzero linear scalarization cannot supply a universal curvature-preserving identification of this family with the scalar AH one-form. This does not rule out a separately specified local reduction, component readout, nonlinear map or restricted branch. None is recovered here; each would need its own source and compatibility conditions. The zero scalarization is not a useful native identification and is not adopted.

Likewise, the source's scalar L_H(p,v)=||i_vF_H||² is a directional load, while historical L_H is an operator on modes. A shared notation is not a map between these types.

## 6. Finite rotation is not a completed angular evolution

The source-defined involution satisfies R_pi²=I and gives P_+=(I+R_pi)/2. Under equivariance it commutes with the relevant finite configuration operator. These already proved r01 results remain valid. They do not select a sequence, a continuous flow, a starting state or a relation between the angular wake G and the configuration H. Neither Atlas59 nor Atlas68 supplies such a law. Atlas69 supplies a mode-conditioned update **relation**, not a unique next-state function or an angular relaxation equation.

The one-form and connection families above also do not provide the missing initialized angular evolution. Their availability removes the inaccurate blanket claim that no scoped carrier constructions exist; it does not prove the intended native calm limit. A parameterized family may be mathematically valid while a particular cross-representation correspondence is still unestablished.

## 7. Road and Hermitian boundaries

The fully read L08B source types R_adm ⇉ H_Hel and explicitly prohibits choosing an eigenmode when multiple allowed modes remain. Source records carry terminal chirality/ER realization and the complete Road witness; a unique source-defined selector is missing. This is a recoverable partial multivalued structure, not a universal carrier or an eigenbasis construction.

The R6 SU(2) report records a later quantum/residue bundle with positive Hermitian metric and connection as independent axioms. It does not derive them from the Helicon pairing. A positive finite-graph inner product used in §2 is therefore a declared mathematical realization, not proof that Helicon selects SU(2), a particular complex rank, or the downstream quantum bundle.

## 8. Disposition for the focused repair

- **Closed as source-supported conditional mathematics:** internal D−W versus normalized transition comparison, its weighted symmetric realization and rotation compatibility; exact transition/defect constant-mode discriminator; smooth screened static connection family with uniqueness, bounds and its unscreened compatibility condition.
- **Recovered existing scoped structures:** descriptor quotient, finite half-turn, equitable normalized quotient, partial Road selector and static connection/readout family. Do not count these again as new r01 proofs.
- **Still unresolved at the native correspondence boundary:** actual A_U lift from primitive admissibility; historical L_H carrier and intertwiner, followed by normalization; the map from global su(2) connection to AH scalar one-form; unique Road selector; positive Hermitian/rank selection; initialized angular dynamics and continuous limit.
- **No universal carrier required:** the unresolved item is a documented map between the particular source-defined representations required by a claimed composite. A single common universal space is not imposed.

All original sections1.55–1.59 and native gravitational-sector closures remain unchanged by these proposals. No operator names, figure examples, or historical “open” labels are used as proof of native failure or success.
