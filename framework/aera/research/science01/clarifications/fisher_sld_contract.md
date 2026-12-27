# SLD information geometry — scoped author clarification

This candidate clarification applies to current Module 12 and its information-geometry contract. It preserves the original package and historical formula record MATH-0285. The author has explicitly selected the real symmetric SLD metric and retained the ordered complex tensor separately. This does not change the source state family, stable QMO IDs, or graph edges.

For real parameters \(\theta^i\), a differentiable normalized positive density operator \(\rho(\theta)\), and Hermitian symmetric logarithmic derivatives satisfying
\[
\partial_i\rho=\tfrac12(L_i\rho+\rho L_i),
\]
use the following three distinct, parameter-space covariant rank-two tensors:
\[
\begin{aligned}
g^{\mathrm{SLD}}_{ij}&=\tfrac12\operatorname{Tr}\!\left(\rho\{L_i,L_j\}\right),\\
\mathsf Q^{\mathrm{SLD}}_{ij}&=\operatorname{Tr}(\rho L_iL_j),\\
\mathsf B^{\mathrm{SLD}}_{ij}&=\tfrac1{2i}\operatorname{Tr}\!\left(\rho[L_i,L_j]\right),\\
\mathsf Q^{\mathrm{SLD}}_{ij}&=g^{\mathrm{SLD}}_{ij}+i\mathsf B^{\mathrm{SLD}}_{ij}.
\end{aligned}
\]
Here \(g^{\mathrm{SLD}}\) is real symmetric, \(\mathsf B^{\mathrm{SLD}}\) is real antisymmetric, and \(\mathsf Q^{\mathrm{SLD}}\) is Hermitian. There is no extra factor of one quarter in the metric. The antisymmetric tensor is not identified with Berry curvature, a magnetic field, bandwidth, or the historical scalar-Hessian flux. No closedness or symplectic nondegeneracy of \(\mathsf B^{\mathrm{SLD}}\) is asserted.

Semantic display macros are `\aeraSLDMetric`, `\aeraSLDOrderedTensor`, and `\aeraSLDAntisymmetricTensor`, with ASCII names `sld_metric`, `sld_ordered_tensor`, and `sld_antisymmetric_tensor`. The SLD superscript remains explicit at every use. These are scoped display roles under the existing Module 12 object, not newly invented QMO identities. The old generic \(F_{ij}\) is retained only in identified historical source witnesses.

## Positivity, domains, and normalization

In finite dimension, all stated products and traces exist. For complex coefficients \(z^i\), put \(A=\sum_i z^iL_i\). Then
\[
\overline z^{\,i}\mathsf Q^{\mathrm{SLD}}_{ij}z^j
=\operatorname{Tr}(\rho A^\dagger A)
=\|A\sqrt\rho\|_{\mathrm{HS}}^2\ge0.
\]
For real coefficients \(v^i\), \(L_v=\sum_i v^iL_i\) is Hermitian and
\[
v^ig^{\mathrm{SLD}}_{ij}v^j
=\operatorname{Tr}(\rho L_v^2)\ge0.
\]
Thus the metric is positive semidefinite; strict positivity requires the parameter tangent map to be nondegenerate on the supported state family. Null or redundant parameter directions must not be promoted to invertible metric directions. Complex conjugation and trace cyclicity give \(\overline{\mathsf Q_{ij}^{\mathrm{SLD}}}=\mathsf Q_{ji}^{\mathrm{SLD}}\), proving the real/imaginary decomposition above.

In a spectral basis \(\rho=\operatorname{diag}(p_a)\), the SLD equation gives
\[
(L_i)_{ab}=\frac{2(\partial_i\rho)_{ab}}{p_a+p_b}\quad(p_a+p_b>0).
\]
When both eigenvalues vanish, existence requires the corresponding derivative block to vanish. A Hermitian kernel block may then be chosen without changing the weighted tensors, but the displayed equation does not determine that block. Rank-changing limits and boundary derivatives require separate analysis; division by zero, finiteness, and continuity are not assumed. Infinite-dimensional extensions require common operator domains and convergence/trace-class conditions; they are not established by the finite-dimensional checks here.

For a normalized commuting family with positive probabilities, the diagonal SLD gives the classical normalization
\[
g^{\mathrm{SLD}}_{ij}=\sum_a\frac{(\partial_i p_a)(\partial_jp_a)}{p_a},\qquad \mathsf B^{\mathrm{SLD}}_{ij}=0.
\]
A normalized pure-state rotation \(|\psi(\theta)\rangle=(\cos(\theta/2),\sin(\theta/2))^T\) has \(g^{\mathrm{SLD}}_{\theta\theta}=1\) with the minimal SLD; this checks the stated normalization rather than choosing a one-quarter-rescaled convention.

For the explicitly supplied product-state approximation, and only within that approximation, sector SLDs act on their respective factors. Since \(\operatorname{Tr}(\rho_sL_i^{(s)})=\partial_i\operatorname{Tr}\rho_s=0\), independent-factor cross terms vanish and same-parameter sector contributions add. This is not a claim that an arbitrary entangled state factorizes.

If \(\rho\) is dimensionless and \(\theta^i\) has unit \(u_i\), then \(L_i\) has unit \(u_i^{-1}\) and each displayed tensor component has unit \(u_i^{-1}u_j^{-1}\). The sources do not supply absolute parameter units or a universal conversion to spacetime length. For real coordinate changes, all three transform covariantly by the parameter Jacobian; this preserves positive semidefiniteness.

## Downstream interpretation boundary

The current metric-only pipeline consumes \(g^{\mathrm{SLD}}\). Ordered operator information is retained by \(\mathsf Q^{\mathrm{SLD}}\); a consumer requiring an expected commutator must request \(\mathsf B^{\mathrm{SLD}}\), not infer it from the real metric. No executable numerical Fisher consumer was found in the reviewed supplied package text/code frontier. The normal API exposes the definitions and conditions, not an invented evaluator.

The source's proposed proportionality to spacetime geometry remains an unproved readout contract. A real pullback or real scalar multiple of a positive semidefinite metric cannot itself acquire nondegenerate Lorentzian signature. A supported map, its domains, normalization, signature treatment, and treatment of null directions must be supplied before a spacetime identification is claimed. Geometric deformation information is therefore conditional, not an established isometry or an inverse of a trace-out operation. This does not reopen the separately supplied native spin-2 or sector-based stress-energy closures.

The historical curvature-phase \(\mathcal F_{ab}=[\nabla_a,\nabla_b]\Theta\) belongs to a different source variant. It is not renamed to any of the three SLD tensors and supplies no Berry identification. Historical API copies, source files, MATH-0285, graph-derived comparison edges, and their provenance remain verbatim.

## Evidence and authority

Original COMPLETE canonical SHA-256: `f55ed9ccc72e177ab7969fac42fef1a5a32d8422b91c599213bbcf2198084c4c`, Module 12 lines 3976–3996; sector contract lines 703–720; historical MATH-0285 lines 12212–12219. Original chapter `chapters_16_20_with_part.tex`, SHA-256 `cbbee8ad7c0f5b54355e2b7ce805cb1b5f14a98a3716bf54e16f17b0f4130964`, lines 66–96. The metric/tensor distinction is the author's explicit subsequent clarification; the positivity and normalization statements above are independently derived conditional consequences, not newly recovered historical formulas.
