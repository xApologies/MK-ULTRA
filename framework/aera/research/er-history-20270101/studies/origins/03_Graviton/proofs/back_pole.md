# From the measured response back to the original shell

**Result of this analysis.** The archive specifies the coefficient of a proposed surface response, an induced two-metric and a density law. Using the matched gravitational action, one can derive the *tensor* response for conserved sources on a flat sheet and identify exactly which exchange normalization gives the archived coefficient. A second derivation gives a square-root metric reconstruction if the density law reads that induced two-metric. These are conditional deductions from existing inputs. Neither identification follows from the graph alone.

## 1. What predates the paper

The [original TeX, lines 33–74](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-b194a46690fc55a2be4ff664a321e087__b9bc2b55a44d/peer_review_with_appendices.tex#L33-L74) introduces a local metric determinant, a two-dimensional Time Shell with induced metric, a constitutive relation, an Einstein–Hilbert bulk term and a scalar coupling. [Lines 82–95](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-b194a46690fc55a2be4ff664a321e087__b9bc2b55a44d/peer_review_with_appendices.tex#L82-L95) give the proposed tensor kernel $4\pi G_N/\sqrt{k^2-\omega^2+i0^+}$. [Appendix A, lines 115–130](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-b194a46690fc55a2be4ff664a321e087__b9bc2b55a44d/peer_review_with_appendices.tex#L115-L130) leaves an ellipsis in the TT projector. The [canonical QMO, MATH-0464–0466](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L13966-L13997) and [MATH-0472–0475](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L14059-L14094) preserve corresponding entries. The [ER–Time Shell integration checkpoint, §6](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L187-L232) and [r19 (2.48–50)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L667-L699) establish the scalar trace over one normal momentum. They explicitly retain the tensor question.

There is a source-level issue. On a trace-free pure gauge $h_{\mu\nu}=\partial_\mu\xi_\nu+\partial_\nu\xi_\mu$ with transverse plane-wave $\xi$ and non-null momentum, the operator printed at TeX lines 85–89 gives $\Box h\ne0$. It cannot be the full off-shell gauge-invariant kinetic operator. In [r19 (2.99–101)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L1309-L1336) the divergence terms cancel this variation. Use the complete variation when fixing the normalization. The older expression still acts as a wave operator on its TT restriction.

## 2. Reverse the normalization

Assume the flat matched branch, vanishing cosmological constant, $c=\hbar=1$, signature $(-+++)$, controlled boundaries and orthonormal polarization tensors with unit Frobenius norm. Denote the metric perturbation by $H$. From [r19 (2.91–93)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L1185-L1217), the first variation with respect to the covariant metric carries $-1/(16\pi G_N)$. On TT perturbations $G^{(1)}=-\Box H/2$. The Taylor factor of one half then gives

$$
 S^{(2)}_{TT}=\frac1{64\pi G_N}\int H^{ij}\Box H_{ij},\qquad
 S^{(1)}_m=\frac12\int H_{\mu\nu}T^{\mu\nu}.
$$

Set $H=-\kappa_q h^q$ as in [r19 (3.155–158)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0003-Quantum.md#L2041-L2078). Canonical kinetic coefficient $1/2$ fixes $\kappa_q^2=32\pi G_N$. This fixes the magnitude of the corresponding external scalar soft insertion under matched mode normalization. With an identical polarization convention the metric coefficient in §1.33 is $-\kappa_q$ and changes sign under a simultaneous field reversal.

Two stress vertices give $(\kappa_q/2)^2=8\pi G_N$. In contrast, the metric response to one source in (2.101) has coefficient $16\pi G_N$. This factor of two matters. Here the archived $4\pi G_N/p$ is interpreted as exchange between two distinct sources, retaining the $1/2$ at the receiving stress insertion. We strip overall phase and work at spacelike momenta. The original scalar interaction at TeX lines 70–74 does not itself specify that interpretation.

## 3. An exact tensor completion on one branch

Use an infinite flat sheet at $z=0$. Assume conserved tangential stress tensors $T^{ab},U^{ab}$, no normal components, uniform coupling, point support in z, no extra sheet contact response, and the bulk harmonic solution on both sides. Let $P$ be the tangential spacetime momentum, $P^2=p^2>0$. Tangential conservation implies bulk conservation for every normal momentum $q$. On this subspace the four-dimensional trace-reversal numerator contracts to

$$
 T^{ab}U_{ab}-\tfrac12 T^a{}_a U^b{}_b
 =T^{ab}\mathcal P_{ab,cd}U^{cd},\qquad
 \mathcal P_{ab,cd}=\tfrac12(\theta_{ac}\theta_{bd}+\theta_{ad}\theta_{bc}-\theta_{ab}\theta_{cd}),
 \qquad \theta_{ab}=\eta_{ab}-P_aP_b/P^2 .
$$

Indeed the longitudinal terms vanish separately on both tensors. The image consists of symmetric traceless tensors on the two-dimensional plane transverse to $P$, hence has dimension two. The contracted numerator is independent of $q$ by conservation. The exact exchange is therefore

$$
 \int_{\mathbb R}\frac{dq}{2\pi}
 \frac{8\pi G_N}{q^2+p^2}\,T\mathcal P U
 =\frac{4\pi G_N}{p}\,T\mathcal P U .
$$

This establishes the previously scalar coefficient with its full **conserved-sheet** numerator. Spacelike algebraic rank does not imply a positive Lorentzian norm. For a real bulk null ray $K=(P,q)$ with $q\ne0$, $P^2=-q^2$ is timelike. The tangential plane transverse to $P$ is positive. It maps isometrically onto $K^\perp/\langle K\rangle$ by $u\mapsto[(u,0)]$. Every representative loses its normal component by subtracting a multiple of $K$, uniquely since $q\ne0$. The two unit traceless symmetric polarizations on this plane have the double-angle law. Opposite normal directions can give the same surface data. The grazing case $q=0$ and a causal prescription require separate treatment.

**Why the interpretation matters.** Instead integrate the spatial TT projector first and restrict its spatial indices to the sheet, with unrestricted tangential spatial inputs. Set the spatial momentum to $(k,0,q)$ with $k>0$, take $p>0$, and use the orthonormal output basis $xx,yy,(xy+yx)/\sqrt2$. The restricted polarization vectors are $(b^2,-1,0)/\sqrt2$ and $(0,0,b)$, $b=q/\sqrt{k^2+q^2}$. Their outer products integrated with measure $dq/[2\pi(q^2+p^2)]$ give

$$
 \frac{K_{\rm spatial}}{8\pi G_N}=
 \begin{pmatrix}J_2/2&-J_1/2&0\\-J_1/2&J_0/2&0\\0&0&J_1\end{pmatrix},\qquad
 J_0=\frac1{2p},\quad J_1=\frac1{2(p+k)},\quad J_2=\frac{k+2p}{4(p+k)^2}.
$$

Here $J_j$ integrates $b^{2j}$. Partial fractions give $J_1$ and $J_2=J_1+(k/2)\partial_kJ_1$ at fixed $p$. The determinant of the displayed matrix is $k/[64p(p+k)^3]$. Averaging different propagation directions can span three spatial entries. Each ray still has two helicities. An unrestricted spatial TT integral cannot be replaced by the conserved-sheet expression.

## 4. What a measured surface kernel would force

Suppose a fixed, nonzero normalized exchange channel admits a positive bulk mass measure $d\rho(s)$ with $s$ mass squared, the same tensor numerator, no momentum-dependent vertices or extra contact terms, and the same full normal trace. Assume convergence at the momenta tested. Then

$$
 p K(p)=\frac12\int_{[0,\infty)} \frac{p}{\sqrt{p^2+s}}\,d\rho(s).
$$

For every $s>0$ the integrand is strictly increasing in $p>0$. If $pK(p)=4\pi G_N$ exactly at two distinct positive momenta, subtracting the integrals forces the measure to have no positive-mass support. The massless atom has weight $8\pi G_N$. The conclusion is channel-specific. It does not identify microscopic degrees of freedom, and approximate equality cannot exclude arbitrarily light masses. The finite normal chain in (2.50) gives a *decreasing* $pK(p)$ for fixed nonzero spacing. Its normal dispersion differs from the continuum hypothesis. No measured values were assumed here.

## 5. Which shell determinant enters ER200?

The same [TeX lines 33–47](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-b194a46690fc55a2be4ff664a321e087__b9bc2b55a44d/peer_review_with_appendices.tex#L33-L47) define $m_i=\log(\mu_i/\mu_0)$, $\varphi_i=\tfrac12\log\det g^{(i)}_{ab}$ and $\varphi+\alpha m=\varphi_0$. The paper calls the induced two-metric $h_{ab}$. It does not expressly equate each local $g^{(i)}_{ab}$ with that $h_{ab}$ or with a three-dimensional spatial block. [r19 (4.24–25)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0004-DarkMatter.md#L374-L398) retains a positive shell determinant and the same reference convention. The TeX names $m_i$ log-energy and then discusses density. In §4.10 the variable is explicitly $\mathrm{LogDensity}=\log(\mu/\mu_0)$. The logarithm is already in $m$, so $\Delta m=\log r$ if both $\mu$ values denote densities with a common reference. If $\mu$ instead denotes total energy in a cell of variable physical volume $V$, its log change contains an additional $\log(V_f/V_v)$ relative to log-density. Equality of these readings needs a common volume or a specified conversion. This $m$ is distinct from the scalar mass in §1.33. The $\alpha$ here is the shell coefficient. R19 explicitly separates it from the phase-gradient coupling in the next paragraph. The [density factorization record](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-dd5f2e0f5bcd545bac4217403d326140__ee4819595f94/sources/ATLAS_V36/206_V33_TIME_SHELL_DENSITY_FACTORIZATION.md#L1-L23) also distinguishes structural access from calibration.

At each comparison point assume an independently known cone $C=n\gamma^{-1}$ with $n=N^2>0$, spatial metric $\gamma>0$, fixed clock and charts. If (4.25) reads the three-dimensional block, the [ER200 cube root](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/er200-metric-recovery/README.md) follows. If instead it reads the induced metric of a known **fixed-time spatial patch** with rank-two tangent matrix $E$ in three-space, then $h_\Sigma=E^T\gamma E$. Write $D_{\Sigma,v}$ for its calibrated reference determinant and $r=\mu_f/\mu_v$. Then

$$
 \boxed{n_f=\left[\frac{D_{\Sigma,v}\, r^{-2\alpha}}
 {\det(E_f^T C_f^{-1}E_f)}\right]^{1/2}},\qquad
 \gamma_f=n_f C_f^{-1}.
$$

This is exact because $\det h_{\Sigma,f}=n_f^2\det(E_f^T C_f^{-1}E_f)$. All measured patches at the same point must agree on $n_f$. The embedding and area calibration need independent determination. For a tilted spacetime embedding the full spacetime pullback is required. A shift is still needed to reconstruct the spacetime metric.

**A stronger consistency check.** In one fixed chart write $E=(a,b)$ and $u=a\times b$ using coordinate minors. Then $\det(E^T\gamma E)=u^T\operatorname{adj}(\gamma)u$ by expansion of minors. Readings with $u=e_i$ and $u=e_i+e_j$ for $i<j$ determine all six independent entries of $A=\operatorname{adj}(\gamma)$ by polarization. If $A>0$, $\gamma=\sqrt{\det A}\,A^{-1}$. These are six oriented patch areas at the same point in specified coordinates. Their availability is an experimental or native input.

If those same planes all obey a common density ratio and exponent relative to their own reference areas, then $A_f=r^{-2\alpha}A_v$ and $\gamma_f=r^{-\alpha}\gamma_v$. That extra assumption permits only an isotropic rescaling relative to the reference. One patch alone does not impose it. A shared scalar law for every direction would consequently need qualification to allow shear.

## 6. What the native model must provide

For a fixed Hermitian graph operator $A$, spectral projection $P_\lambda$, and paired input and output $R^\dagger,R$, the coefficient of $(\lambda-z)^{-1}$ in $R(A-zI)^{-1}R^\dagger$ is $RP_\lambda R^\dagger$. This positive matrix is the Gram matrix of the observed eigenspace. For two normalized physical polarizations the coupling on that eigenspace must have two independent singular directions and the required metric normalization in the shared units. This is a direct calculation for the [checkpoint shell resolvent](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L126-L167). At the connected scalar graph zero mode, [r19 already computes a rank-one coefficient](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L2187-L2196). Identifying that graph pole with the full physical tensor response would fail this test. The zero mode of a finite graph and a fixed nonzero radiation momentum are distinct problems.

Another recoverable result is the [Clover R011 spectral protocol](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/clover-live/collections/final-inbox-R011-f4021bb94630/MK43_Native_Renormalization_and_Spectral_Matching_R011/model/STATUS_MATRIX.json) with [coupling](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/clover-live/collections/final-inbox-R011-f4021bb94630/MK43_Native_Renormalization_and_Spectral_Matching_R011/operators/R007_DIMER_READABLE_COUPLING.npy), [IR matrix](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/clover-live/collections/final-inbox-R011-f4021bb94630/MK43_Native_Renormalization_and_Spectral_Matching_R011/operators/R007_DIMER_IR_CORRECTION.npy) and [mode ledger](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/clover-live/collections/final-inbox-R011-f4021bb94630/MK43_Native_Renormalization_and_Spectral_Matching_R011/results/R007_DIMER_READABLE_HIDDEN_MODES.csv). The stored $4\times144$ coupling has singular values $1.39096$ and three below $7\times10^{-16}$. At tolerance $10^{-12}$ it has rank one. The 11 listed positive hidden entries sum in the static correction to trace $0.81081141589654$ along the opposite-chirality antisymmetric line. This formal dimer supplies a test of the inference from many poles to many independent channels. It was never established as the physical graviton carrier.

Finally, [RP28](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L54127-L54176) explicitly leaves the native soft derivation separate. [r19 §1.33](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0001-Graviton.md#L1608-L1630) computes the scalar leg. Suppose a stable external species admits relativistically normalized one-particle poles, a regular forward stress insertion, and the same translation-generating stress charge on every spacelike slice. The charge matrix element gives $u_\mu\langle p,a|T^{\mu\nu}(0)|p,b\rangle=2(u\cdot p)p^\nu\delta_{ab}$ for each timelike normal $u$ after removing the spatial delta function. Since such normals span spacetime, the forward vertex is $2p^\mu p^\nu\delta_{ab}$. With unit external residues, signed hard momentum $\eta_i p_i$ and soft momentum $t k$ with $k^2=0$ and $p_i\cdot k\ne 0$, the neighboring denominator is $(\eta_i p_i+t k)^2-p_i^2=2\eta_i t p_i\cdot k$. Together with the metric vertex this gives the same leading soft coefficient for those species, provided the normalized hard factors agree and the remaining amplitude is $o(1/t)$. Neither these hypotheses nor an interacting graviton self-insertion follow from path composition. They are the precise inputs to find in the native theory.

**Verification.** Run pole_check.py for exact symbolic checks and 55-digit quadrature. Supplying the pinned repository root as its optional argument also verifies the hashes and the numerical dimer test. No original archive program was executed.
