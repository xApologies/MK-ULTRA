**MK43 Native Finite-Bandwidth UV Completion**

Version 1.0.0. The ruling MK43-UV-CANON-2026-11-01 adopted U0–U3 on 2026-11-01 as constitutive axioms. The high-energy domain is the native ER substrate at fixed Resolution. This supersedes the unconditional ultraviolet proofs of Chapter 87 and Appendix K only. The historical flow argument conflated a moving nullcline with a fixed point and had a stability-sign inconsistency. Its conditional branches remain historical evidence.

**Finite-bandwidth theorem.** For each admitted region, use U0 on the native weights, U1 on the local state spaces, U2 on all interaction terms and U3 on the spectrum and matched readout. U0's positive quadratic form and U3's strict margin give
\[
 0\le c_A^2 L_{\rm ER}\le 2c_A^2D_* I\le(4-\delta_{\rm UV})I,\qquad
 4\sin^2(\omega_\alpha/2)=c_A^2\lambda_\alpha .
\]
The principal phase is below \(\pi\). The zero-frequency branch can retain affine drift. The tensor product has dimension at most \(d_*^{|\Lambda|}\). Thus the restricted generator \(K_\Lambda\) is a finite self-adjoint matrix. Its real spectrum and the U2 commutators give
\[
 U_\Lambda=e^{-iuK_\Lambda/\eta},\qquad U_\Lambda^\dagger U_\Lambda=I,\qquad
 U_\Lambda\ker C\subseteq\ker C,\qquad
 P_{\rm lock}U_\Lambda P_g=P_{\rm forb}U_\Lambda P_g=0 .
\]
For every admitted correction \(A\), \(AP_g=P_g A\) transports the protected zero-mass kernel whenever \(\widehat M_{\rm native}P_g=0\) on the matched carrier. The U2 representative and domain checks apply. U3 separately requires the unshifted kinetic pole, original tensor admissibility, shared coupling and unchanged matched branch. The radiative stability contract specifies what to check. Its presence cannot establish an unexamined correction's membership.

**Volume and parameters.** Keep \(\Theta_{\rm UV}=(\ell_*,D_*,d_*,c_A,R_*,g_1,\ldots,g_m,\text{symmetry and constraint data})\) fixed independently of targets. The scale and dimension bounds are physical hypotheses. The rule alphabet, coupling registry and actual prescription for assigning terms must all be specified before computing effective coefficients. Derived terms depend on that prescription and the coarse graining. This supplies no new fit parameter on the matched GR branch.

The large-volume statement concerns \(U_\Lambda^\dagger O U_\Lambda\) for bounded local \(O\). Use an exhaustion of a common metric graph with compatible local embeddings, a consistent interaction and uniform local summability sufficient for a Lieb–Robinson estimate. For example, on a graph of uniformly bounded valence with uniformly bounded finite-range terms and uniformly bounded incidence, propagation to an exterior interaction requires a chain of overlapping supports reaching the boundary. The time-ordered commutator estimate bounds the tail on bounded time intervals by the tail of an exponential series in chain length, which tends to zero with boundary distance. More generally the locality estimate must give a summable boundary tail. Duhamel comparison of two volumes then bounds the difference by the integral of that tail, giving a norm Cauchy family. Verify the uniform estimate, boundary compatibility and embeddings anew for changing graphs. A weighted degree ceiling by itself bounds neither the number of weak neighbors nor their interaction norms. These limits remove computational volume restrictions while retaining \(\ell_*,d_*,D_*\).

**Field and probability handoff.** With the admitted structured-time pipeline, Primitive, Definition, Axiom and Lemma layers and T1–T3, the output in (12.299a) is
\[
 (M,F,\pi_F,h,\nabla,R_\nabla,\sigma_F,\mathcal A,\mathcal P,\mathcal S).
\]
Use the smooth base and finite-rank complex vector bundle, Hermitian metric, compatible connection \(\nabla h=0\), curvature \(R_\nabla=\nabla^2\), smooth section \(\pi_F\sigma_F={\rm id}_M\), observable algebra, spectral family and action with their stipulated compatibility. T1 supplies the structures, T2 matches the roles, and T3 verifies Definition 4, giving membership in the downstream input class.

For a self-adjoint observable on the Hermitian fiber with complete spectral resolution, \(\wp_\lambda\wp_\mu=\delta_{\lambda\mu}\wp_\lambda\) and \(\sum\wp_\lambda=I\). With the A12 rule and a unit vector, \(p_\lambda=\|\wp_\lambda\psi\|^2\) sums to one by orthogonality. Use the spectral measure for a continuous spectrum and the correct domains for unbounded operators. More generally a positive normalized outcome measure gives \(p(X|\rho)={\rm Tr}(\rho E(X))\) for \(\rho\ge0\), \({\rm Tr}\rho=1\), \(E(\Omega)=I\).

On the optional matched gravitational sector require \(\mathcal T_g=\Pi_T P_{\rm TT}\) with \(\mathcal T_g^\dagger\mathcal T_g=P_g\). Thus \(\|\mathcal T_g\psi_g\|^2=\|\psi_g\|^2\). For operators on that sector inserting this identity transports products and matrix elements to its image by \(A_{\rm read}=\mathcal T_g A\mathcal T_g^\dagger\). Tracing out inaccessible factors requires a specified physical reduction channel. Trace preservation alone cannot ensure positivity. The represented GR round trip further requires all matched-source and smooth-domain conditions of U3.

An optional positive-frequency bosonic representation uses \(\bigoplus_{n\ge0}{\rm Sym}^n\mathfrak h_g\) and canonically normalized modes with \([a_r,a_s^\dagger]=\delta_{rs}\). Exact canonical commutators cannot hold on a finite matrix space since the trace of a commutator vanishes. A representation or limiting map is therefore indispensable. In finite volume, inserting the complete physical basis gives
\[
 \langle f|U_2 U_1|i\rangle=\sum_a\langle f|U_2|a\rangle\langle a|U_1|i\rangle .
\]
Only for an independently established unitary scattering map \(S=I+iT\) on complete channels does expansion give \(-i(T-T^\dagger)=T^\dagger T\). Neither identity constructs the required multiparticle channels or proves a universal soft amplitude. The matched radiative two-helicity result and the scoped soft limit retain their assumptions.

**Boundary of application.** Internal adoption does not demonstrate nature's realization. Identifying the unitary updates with History-dependent ER propagation and the measured Time-Shell field requires a common admitted state, candidate-specific ordered witnesses through closure, the actual generator and its observable map, clock, directions, conserved source and compatible dynamics. At ER200 a pooled response can mask opposite actions. Preselection readability and persistence of both original B witnesses remain essential. No microscopic rotation action, unique vacuum, independent quantum coupling, White-Core Hamiltonian or fitted native coefficient follows from this theorem.

**Source passages**

- QMO `sources/uv_horizon/UV/qmo/NATIVE_UV_COMPLETION_QMO.json` L1–55
- QMO `sources/uv_horizon/UV/qmo/CANONICAL_API_PATCH.json` L1–63
- QMO `sources/uv_horizon/UV/CANONICAL_RULING.md` L3–82
- QMO `sources/uv_horizon/UV/SUPERSESSION.md` L5–25
- QMO `sources/uv_horizon/UV/REPORT.md` L10–28
- QMO `sources/uv_horizon/UV/REPORT.md` L55–61
- QMO `sources/uv_horizon/UV/REPORT.md` L249–283
- QMO `sources/uv_horizon/UV/REPORT.md` L433–457
- QMO `sources/uv_horizon/UV/REPORT.md` L486–512
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/UV_PARAMETER_REGISTRY.json` L1–59
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L20968–21080
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L22870–22885
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L25238–25322
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L53913–53998
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L64103–64109
- Repository `framework/aera/r19/edition/chapters/0012-FormalFoundations.md` L4319–4329
- Repository `framework/aera/r19/edition/chapters/0001-Graviton.md` L1454–1480
- Repository `framework/aera/r19/edition/chapters/0001-Graviton.md` L1491–1565
- Repository `framework/aera/r19/edition/chapters/0001-Graviton.md` L1721–1724
- Repository `framework/aera/r19/edition/chapters/0003-Quantum.md` L3103–3112
- Repository `framework/gravity-and-er-foam/AERA_r19_ER200_20261230/CHECKPOINT.md` L5–14
