**U3 · Spectral and Readout Compatibility**

For the native propagation coefficient \(c_A\) (GraphSpeed) require \(2c_A^2D_*\le 4-\delta_{\rm UV}\) with positive margin. The registry takes the full slack \(\delta_{\rm UV}=4-2c_A^2D_*\). By U0 the dimensionless step variable \(x=c_A^2\lambda_\alpha\) is in \([0,4-\delta_{\rm UV}]\). Keep exactly
\[
 4\sin^2(\omega_\alpha/2)=x,\qquad
 \omega_\alpha=2\arcsin(\sqrt{x}/2)\in[0,\pi),\qquad
 \omega_\alpha^2=x+O(x^2)\quad(x\downarrow0).
\]
There is no additive native mass term. An admitted \(\lambda_\alpha=0\) has principal frequency zero. The expansion follows by Taylor expansion of arcsine at zero at fixed \(c_A\).

For fixed real symmetric \(G=c_A^2 L_{\rm ER}\) and unforced data \(h_{n+1}-2h_n+h_{n-1}=-Gh_n\), the roots of \(r^2-(2-x)r+1=0\) are distinct unit phases in the open band. The upper double root is excluded. At zero an affine solution \(a+bn\) is possible. With \(d=h_{n+1}-h_n\) and \(m=(h_{n+1}+h_n)/2\), the invariant is
\[
 \tfrac12\langle d,(I-G/4)d\rangle+\tfrac12\langle m,Gm\rangle
 \ \ge\ \tfrac{\delta_{\rm UV}}8\|d\|^2+\tfrac12\langle m,Gm\rangle .
\]
The adjacent difference pairs the recurrence residual with \((h_{n+1}-h_{n-1})/2\). This controls differences even at zero. A changing graph requires its own estimate. For example, the scalar step matrix \(T(x)=\left(\begin{smallmatrix}2-x&-1\\1&0\end{smallmatrix}\right)\) gives trace \(-3\) and determinant 1 for \(T(3)T(1)\). Both steps lie in the open band but the product has an expanding eigenvalue. This is a scope check only.

Keep the radiative TT projection within its own sector. For admitted native input \(N\) with Time-Shell output \(P_{\rm MK}(N)\) in the matched smooth domain, set \(I(N)=L_D(P_{\rm MK}(N))\). Evaluation gives \(\rho_D I(N)=P_{\rm MK}(N)\). In this representation \(\rho L=L\rho={\rm id}\) on the respective carriers and \(\rho_{\rm out} C_G=C_{\rm GR}\rho_{\rm in}\) for the admitted operations. The same fields, independent stress source, boundaries and conventions, smooth invertible frame, metric compatibility and torsion restrictions are required. Composition and reflection of zero then transport the typed residual systems of (2.83) in both directions. This recovers neither the entire microscopic state nor missing matter data. Explicit native ER variation terms in (2.233) still apply.

For an infrared-transparent readable correction require \(f(0)=0\) for the equation-changing factor. A scalar kinetic multiplier \(e^{H(z)}\) entire, zero-free and equal to one at zero leaves \(1/(ze^{H(z)})\) with the same simple pole and residue. A compatible action example adds
\[
 \tfrac12\langle\mathcal E,F(\mathcal D/\Lambda_*^2)\mathcal E\rangle+O(\mathcal E^3)
\]
for the complete residual \(\mathcal E\), including sources. With regular variations, a differentiably higher-order remainder and controlled boundary terms every first-variation term vanishes on \(\mathcal E=0\). This preserves the original branch. It proves neither uniqueness of the branch nor ultraviolet finiteness by itself.

**Source passages**

- QMO `sources/uv_horizon/UV/CANONICAL_RULING.md` L31–52
- QMO `sources/uv_horizon/UV/REPORT.md` L142–163
- QMO `sources/uv_horizon/UV/REPORT.md` L203–219
- QMO `sources/uv_horizon/UV/REPORT.md` L394–429
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/UV_PARAMETER_REGISTRY.json` L41–47
- Repository `framework/aera/r19/edition/chapters/0002-Gravity.md` L79–103
- Repository `framework/aera/r19/edition/chapters/0002-Gravity.md` L1099–1105
- Repository `framework/aera/r19/edition/chapters/0002-Gravity.md` L2913–2915
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L63330–63343
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L63388–63415
