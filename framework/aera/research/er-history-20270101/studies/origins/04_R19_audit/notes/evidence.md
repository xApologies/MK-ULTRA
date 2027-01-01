# What can be recovered from the observation record

At MK-ULTRA revision **b64366b63976aba49dfb657ad3d87b3bd4ddfe14**, the strongest reproducible observational result is a comparison of **20 phase-deviation distributions** with the shared GR value. A separate horizon prediction and two historical return experiments have traceable records. They answer different questions.

Paths below are relative to [Science01](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/science01) unless indicated. QMO lines refer to [the maintained canonical text](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md). The checks in this note use stored project data and equations. No independent authentication of the external releases or new astronomical fit was performed.

## M6 · A quantitative correction to r19 p. 1042

Section 10.61, p. 916, limits a historical claim. Section 12.7, p. 1042, repeats it without a statistic. The current repository can supply this narrower statement.

> For the branch imposing GR phase evolution, zero falls within each of the ten FTI and ten TIGER combined marginal 90% equal-tail intervals in the archived sample. This comparison cannot distinguish models sharing those phase predictions. We report no fit of an independently derived aera waveform to detector strain.

I verified both file hashes, all 20 vector hashes and 5,000 finite values per vector in **cache/prior/phase_samples.npz** and **phase_results.json**. Linear 5th, 50th and 95th percentiles reproduced all 60 stored values exactly. For FTI Minus2 the interval was $[-0.0001754961,0.0001206509]$. These marginal intervals supply neither 20 independent trials nor a joint confidence region. When two branches share the entire data law, any rejection event has identical probability under both. Greater sample size cannot then give power above the test size.

**Scope.** [phase_evidence.md, lines 7–27](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/science01/cache/prior/phase_evidence.md#L7-L27) identifies the LVK GWTC-5.0 GR tests release v1, [DOI 10.5281/zenodo.21454847](https://doi.org/10.5281/zenodo.21454847), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the project's labelled, compressed subset. The earlier Audit12A GW150914 software check used synthetic fixtures (**cache/prior/ligo_early.md**, line 24). QMO lines 54720–54731 and 63296–63303 preserve the historical restriction. Checklist 12, lines 331–370, requires a prior freeze covering ten channels across events. The [ER200 ledger, row 12](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/er200-metric-recovery/aera_Graviton_Audit_35.csv#L13) also flags 23 of 77 fitting-factor differences above $10^{-5}$. Those separate discrepancies were not reanalysed here.

## M5 and review 3, step 5 · Two distinct prediction records

* **Horizon.** The [freeze record, lines 2–17](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/sources/uv_horizon/amendment/closure_30_32_33_35/PREDICTION_FREEZE_2026-11-01.json#L2-L17) gives an observable, regime, comparators and defeat conditions. It carries November 1 internally. Its [repository restoration](https://github.com/xApologies/MK-ULTRA/commit/dd107ad4f5a41e318a337f4e95d8774765a0def0) records December 31 UTC. The repository date cannot independently establish a November freeze. On the full-rank independent $q$-state branch, equating $k_B n\ln q$ with $k_B n a_0/(4\ell_P^2)$ fixes $a_0=4\ell_P^2\ln q$. A one-cell transition for $q=2$ gives the recorded spacing. The area law and state multiplicity are inputs. The model assigns no experimental resolution and supplies no observed spectrum. Restore the forecast with its assumptions, retaining the test as pending. See QMO lines 66489–66540 and checklist 32, lines 853–887.
* **Propagation.** [Reverse audit §3, lines 81–113](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/reverse-audit-r19/derivations.md#L81-L113) supplies a negative quartic dispersion correction under the periodic scalar assumptions and strict U3 margin. I obtain $\Omega(2k)/(2\Omega(k))=0.938474828125$ at benchmark $s=1/2$, $k=\pi/4$ in lattice units, versus 1 for a linear dispersion. Identifying that mode with physical tensor radiation and fixing its length, time and detector coupling before comparison remain essential. The horizon forecast does not supply that link.

## M8 · Which measurements survive

I checked the manifest hashes and read both source PDFs in **inputs/history/**.

| r19 | Source and result |
|---|---|
| p. 32 | **MK43U_Persistent_Recursive_Topology_13_Page_Report.pdf**, §5 p. 6. One $11\times32^3\times2$ array. Forward correlation 0.9892750057, return 0.9999839380, RMS 0.0019193722. |
| pp. 860, 1810 | **Pipeline Report.pdf**, pp. 1–2. Both citations refer to one return, correlation 0.9631099269 and MSE 0.08520533. |

If errors and ordinary Pearson correlation use the same entries, completing the square gives $\mathrm{MSE}=(\mu_x-\mu_y)^2+(\sigma_y-r\sigma_x)^2+\sigma_x^2(1-r^2)$. The input SD ceilings are 0.338646145 and 1.084691692 from the printed numbers. This can exclude incompatible inputs. It cannot identify an implementation. **run/recover/results.md**, lines 20–52, shows that different decoder access can reproduce the summaries. A decisive replay needs the original input, forward and returned arrays, exact executable versions and allowed history, followed by exchanged endpoints and a restricted decoder. Continuous identity needs stage witnesses even with perfect return.

## Wider claims in reviews 1 and 2

**Cosmology.** I obtain $H_0=67.39999999845$ km/s/Mpc and $t_0=13.80000000021$ Gyr from r19 p. 738. [Calibration 2.1, lines 20–37](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/dark-energy/collections/src-fa77616e603257f8a3f73218533ef9f1__bb73dcda61f1/Rainbow_Deck_Calibration_2_1/CALIBRATION_2_1.md#L20-L37) identifies both targets as fitted. On p. 735 simultaneous changes $W\mapsto aW$, $C_{\rm ref}\mapsto C_{\rm ref}/a$ preserve the whole background curve for admissible $a>0$. More precise distances alone cannot identify the pair.

The [November 2 records](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/dark-energy/collections/src-a48d5659f8e75a34ad8e116345c1e7c4__029d4640fd8c/MK43_RAINBOW_DECK_MATHEMATICAL_CHECKPOINT_2026-11-03/05_PRIOR_WORK) include **MK43_BAO_Baseline_Audit.md**, lines 6–33. I reproduced all 13 **model** entries to three decimal places, using $\Omega_m=0.315$ and assumed $r_d=147.09$ Mpc. The archive reports approximate $\chi^2$ of 25.09 diagonal and 31.23 with within-bin correlations. This earlier background differs from 2.1. The same folder records 32 chronometers (**MK43_Observational_Test_Chronometers_2026-11-02.md**, lines 4–14) and 1,580 Pantheon+ rows (**MK43_Pantheon_Initial_Observational_Audit.md**, lines 7–29) with diagonal errors and an exploratory evolution coefficient. These recover comparisons beyond p. 774. They leave the full covariance, physical drag horizon and a distinctive held-out prediction unresolved.

**Mass.** QMO line 66366 gives a scalar mass increment and additional correspondence requirements. In Fig. 5.4, p. 610, $T_c(a)=a+ca^2$ for $c\ge0$ preserves order and zero. Normalizing $T_c(1)$ to one still gives 2 or 3 at input 2 for $c=0$ or 1. An absolute anchor alone cannot fix the map.

**Dark matter.** The same November folder's **MK43_DM_DE_Cosmological_Closure.md**, lines 5–44, gives a partial density map, perturbation equations and a useful invariance proof. Pressureless matter with zero exchange and unchanged mean contributes the same term to the background. A distinguishing prediction needs the nonuniform profile or constitutive law. Pages 536, 590 and 600 require independently sourced solutions and a stress and metric response.

## New consequence of the ER200 reconstruction

Combine the [metric supplement §1](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/er200-metric-recovery/README.md) with r19 §4.10, p. 551, and §4.17, pp. 562–563. Use the nonzero shell coefficient of (4.24), distinct from the phase coupling in (4.26). Work in one static weak scalar chart with zero shift, $x^0=ct$, $n=N^2=1+2\Phi/c^2$, $\gamma=(1-2\Psi/c^2)I$ to first order. Let $\Delta$ mean full minus reference, $u=\ln(\det C_f/\det C_v)$ and $b=\ln(\mu_f/\mu_v)$. Under the common spatial determinant hypothesis,

$$
3\ln(n_f/n_v)=u-2\alpha b\quad\text{exactly}.
$$

Taking the spatial determinant and expanding the lapse separately gives

$$
\frac{\Delta\Psi}{c^2}\simeq\frac{\alpha b}{3},\qquad
\frac{\Delta\Phi}{c^2}\simeq\frac{u-2\alpha b}{6}.
$$

Hence in the Born approximation, with matched lens geometry, constant $\alpha$ and controlled gradients,

$$
\Delta\widehat{\boldsymbol\alpha}-\frac{1}{c^2}\int\nabla_\perp\Delta\Phi\,dz
\simeq \frac{\alpha}{3}\int\nabla_\perp b\,dz .
$$

The left side subtracts the slow-motion potential contribution from the change in physical deflection. The right side uses a native density ratio. Identifying that density with a measured mass density would need another derivation. With equal potential changes, $u\simeq4\alpha b$. For Fig. 4.20 relative to a flat reference with $\Psi=s\Phi$, the residual is $s$ times the slow-motion contribution, as required. A practical test needs independent density and coefficient calibration, a common reference, and a justified line-of-sight dynamical model. Solving for the density from the same lensing data would only verify an identity. This conditional calculation proposes a test. It supplies no halo fit or independent stress law.

