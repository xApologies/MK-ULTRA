**Black-Hole Microstate and Information Closure v2**

The 2026-11-01 amendment supplies a specific finite-bandwidth realization. Retain the earlier structural state \(\mathcal B_H=(K_H,\Omega_H,C_H,W_H,R_{\rm out})\) and intrinsic invariant \(\mathcal I_{\rm BH}=(\Omega_H,C_H,W_H,\chi_H,K_H)\). The entry \(\Omega_H\) is HorDatum in (2.157), with no angular-velocity identification implied.

**B0 · State counting.** At Planck-horizon Resolution suppose there are \(n_H\) independent two-state cells with distinguishable orthogonal chirality states. Use
\[
 \mathcal H_{\rm cell}={\rm span}\{|+\rangle,|-\rangle\},\qquad
 \mathcal H_H=\bigotimes_{a=1}^{n_H}\mathcal H_{\rm cell},\qquad
 N_H={\rm rank}\,P_{\rm BH}(\mathcal I_{\rm BH})\le 2^{n_H}.
\]
Here the projector selects precisely the configurations compatible with the invariant and horizon constraints. The tensor product supplies an ambient dimension and a rank ceiling. An actual rank needs that projector. Rank zero gives an empty sector, outside the entropy domain. For positive rank set \(S_{\rm micro}=k_B\ln N_H\). This counts the admitted subspace. It agrees with the von Neumann entropy of the uniform mixture on that subspace.

**B1 · Minimal realization.** Assign \(A_H=n_H a_0\) and use \(N_H=2^{n_H}\) on the unconstrained branch. Matching \(k_B n_H\ln2=k_B A_H/(4\ell_P^2)\) for positive \(n_H\) fixes
\[
 a_0=4\ell_P^2\ln2,\qquad S_{\rm micro}=k_B A_H/(4\ell_P^2).
\]
For constraint-only reduction at this same area, \(\Delta S_H=\ln N_H-n_H\ln2\le0\) is dimensionless and
\[
 S_{\rm micro}= k_B A_H/(4\ell_P^2)+k_B\Delta S_H .
\]
Leading semiclassical agreement in this limit requires \(\Delta S_H=o(n_H)\). A rank-one projector at each size satisfies the ceiling but gives zero entropy. Additional boundary correlations require their own correspondence check. No maximal-rank conclusion follows from finite Bandwidth alone.

Retain the matched strong-field geometry, first law, greybody propagation and Hawking branch. A derivative requires thermodynamic interpolation \(1/T_H=(\partial S_{\rm BH}^{\rm th}/\partial E_H)_{J,Q,\ldots}\) at fixed remaining controls. A locally continuous integer count is locally constant. On the readable Schwarzschild branch \(A_H=16\pi G^2M^2/c^4\), \(E_H=Mc^2\) and \(\ell_P^2=\hbar G/c^3\) give \(T_H=\hbar c^3/(8\pi G M k_B)\) from the smooth area term. The discrete rank does not derive this slope.

**B2 · Emission.** The expression
\[
 \mathcal I_{\rm initial}=\mathcal I_{\rm remaining}\oplus\mathcal I_{\rm radiated}
 \oplus\mathcal I_{\rm ER\text{-}correlation}
\]
keeps all three information records. It implies neither entropy additivity nor factorization. The amended realization separately assumes \(\mathcal H_{\rm total}=\mathcal H_{\rm BH}\otimes\mathcal H_{\rm rad}\otimes\mathcal H_{\rm ER}\) with U2 evolution or compatible isometric transfers \(V^\dagger V=I\) between stages. The latter require output capacity at least the admitted input dimension. Since \(V\rho V^\dagger\) has the same nonzero eigenvalues as \(\rho\), total purity is preserved. A partial trace can give approximately thermal radiation. Actual thermality requires a state and dynamics. For complete evaporation the final black-hole factor is a specified vacuum, leaving radiation plus ER correlations. In the residual White-State-Core branch count the core in the remaining or ER record exactly once. Neither alternative supplies the core Hamiltonian.

**B3 · Entropy bound and control.** For global purity, Schmidt decomposition across radiation versus the joint remainder gives
\[
 S({\rm rad})=S({\rm BH+ER})\le
 k_B\ln\min\{\dim\mathcal H_{\rm rad},\dim(\mathcal H_{\rm BH}\otimes\mathcal H_{\rm ER})\}
\]
on finite effective supports. A shrinking joint capacity permits turnover. Shrinkage of the black-hole factor alone need not shrink the joint capacity. For a two-cell Bell state \((|++\rangle+|--\rangle)/\sqrt2\) emitted one cell at a time with trivial ER, the middle radiation density is \(I_2/2\), giving the illustrative sequence \(S_{\rm rad}/k_B=(0,\ln2,0)\). The same transfer on \(|++\rangle\) gives \((0,0,0)\). These examples separate the entropy bound from a particular recovery curve. Residual ER entanglement can keep final radiation mixed.

**Prediction scope.** MK43-P32-BH-AREA-001 freezes \(\Delta A=4\ell_P^2\ln2\) for a resolved one-cell transition on the minimal branch. The test requires that regime and unitary information transfer. Incompatible fundamental spacing there or demonstrable irreversible loss on complete evaporation would defeat the respective claims. No experimental-resolution uncertainty is assigned. This is a branch prediction, with no unique microscopic inference from spacing alone.

**Source passages**

- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/qmo/BLACK_HOLE_INFORMATION_CLOSURE_V2.json` L1–27
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/BLACK_HOLE_INFORMATION_CLOSURE.md` L1–25
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/BLACK_HOLE_INFORMATION_CLOSURE.md` L27–55
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/BLACK_HOLE_INFORMATION_CLOSURE.md` L57–81
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/BLACK_HOLE_INFORMATION_CLOSURE.md` L83–95
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/UV_PARAMETER_REGISTRY.json` L42–51
- QMO `sources/uv_horizon/amendment/closure_30_32_33_35/PREDICTION_FREEZE_2026-11-01.json` L1–18
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L54509–54613
- QMO `api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md` L63536–63542
- Repository `framework/aera/r19/edition/chapters/0002-Gravity.md` L1949–1974
