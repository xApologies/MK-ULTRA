# Empirical claims in aera · r19 evidence and proposed corrections

**Scope.** This review addresses M5, M6, all three areas in §4 of the supplied audit, and the two cosmological arithmetic checks in §5. It searches the 38,743 indexed r19 passages, including the later chapters, and closely examines the specific sources below. Page numbers refer to the original 3,516-page r19 PDF. Text searches can miss data in images or unavailable archives. The findings describe evidence located in the manuscript. No external dataset was fitted, no independent experimental prediction was established and no frozen source was edited.

## M5 · What would a new measurement tell us?

**The concern stands.** The paper contains quantitative mathematical consequences. I did not locate a numerical prediction that both discriminates aera from the matched reference and has been checked against independent observations.

* **A number one can reproduce.** In §1.14, (1.51)–(1.52), pp. 71–72, apply the supplied rule to the 48-site ring of Fig. 1.5, p. 73. The mode angle around the ring is 2π·3/48. The two neighbor weights give a Laplacian eigenvalue of 0.26939822250 and a phase advance of 0.31269389312 radians per update. Direct substitution at all 48 sites at update zero gives a maximum absolute residual below 1.4 × 10⁻¹⁵. The chosen ring is illustrative. Section 11.48, p. 1013, explicitly requires a calibrated mapping between update depth and physical time. This calculation predicts no LIGO frequency.
* **A number already used in fitting.** Section 8.7, p. 737, (8.31), and Fig. 8.12, p. 738, give the later Frozen Calibration 2.1 tuple. Substitution into (8.26) gives 67.39999999845 km s⁻¹ Mpc⁻¹. Integrating (8.30) gives 13.80000000022 Gyr using the caption’s unit conversions and its mathematical continuation to scale factor zero. Both were fitting targets. Their reproduction checks the implementation.
* **An exact observational degeneracy.** Under (8.26)–(8.29), p. 735, an admissible positive rescaling of the selector paired with reciprocal rescaling of its reference leaves their product unchanged. On the common domain, so does the full expansion curve. Each further quantity computed solely from that curve with the same propagation and external inputs must agree. Under the flat constant-sector case of (8.25), p. 734, dividing the three coefficients by their sum and using the corresponding present rate makes the matched reference curve identical. A better measurement of that curve alone cannot identify this mechanism.

**Proposed insert after §8.7, near Fig. 8.12**

> We chose two targets when setting the numbers. Getting them back checks the calculation. The same expansion curve can come from more than one choice of the two factors in (8.26). To tell those choices apart, we need a second measurement that responds differently to them.

**Test to prepare first.** For gravity, derive one signed, dimensioned difference from the theory, such as a specific frequency-dependent phase residual relative to a reference waveform. Equations (11.20), (11.64)–(11.65) and (11.125) describe possible comparison families. Their coefficients and functions require independent derivation. For one source class, specify the generation and propagation laws, the physical time and length calibration, permitted parameter range, validity limits and uncertainty. Show that refitting nuisance parameters cannot absorb the proposed difference. If the deviation is zero or the coefficient is freely adjustable, record observational equivalence or a parameter constraint, as applicable.

Before seeing the result, record the two numerical predictions and uncertainties, data split, exclusions, instrument response, score, decision threshold, false-positive control and treatment of an inconclusive outcome. Use §§11.33–11.34, p. 1010, (11.52)–(11.53), and §11.109, p. 1024, (11.116). For a prospective test, date the freeze before observation or document equivalent blinding. A retrospective analysis of already examined data must be identified as such. Record test data and model versions, all tuning, replication route and the actual outcome, including a null or contrary result. There is no basis to supply an arbitrary new coefficient to force a difference.

## M6 · LIGO language

**The compatibility statement needs revision.** All four textual LIGO occurrences below were also checked on the original PDF pages. The qualification on p. 916 limits the scope of a claim. It does not establish that the historical comparison was carried out or that the model passed it.

| r19 location | Passage | Action |
|---|---|---|
| §10.61, p. 916 | `Transduction/section-10-61~8` | Keep the distinction between historical source statements and a result in this paper. Link to the test protocol. |
| §11.9, p. 1001 | `Observation/section-11-9~5` | Keep the source title and the detector model (11.16)–(11.18). A template norm alone supplies no detection. |
| §11.21, p. 1006 | `Observation/section-11-21~2` | Keep the historical source name and parameter comparison definitions. This is a method reference. |
| §12.7, p. 1042 | `FormalFoundations/section-12-7~9` | Replace the last two sentences of this paragraph in an authorized scientific revision. Retain the original wording in the provenance archive. |

Additional evidence outside r19 was subsequently located. The archived September workbook and public posterior samples support a restricted comparison to the GR limit. See phase_evidence.md and ligo_early.md. The edit below requires a direct citation to the LVK release and the recalculation supplied here. If these cannot be cited, remove the historical claim and retain only the test requirement and statement of no native strain fit.

**Proposed replacement for p. 1042**

> Earlier project work compared the general-relativistic limit with published gravitational-wave constraints. In that limit the two descriptions give the same prediction, so agreement cannot identify the underlying mechanism. Sections 11.9–11.10 and 11.123–11.126 describe the tests needed for a distinct signal. We report no fit of a separately derived aera waveform to detector strain here.

This resolves the wording issue if adopted. It confers no empirical support. Section 11.50, p. 1013, §11.61, p. 1015 and §§11.123–11.126, p. 1027 explicitly separate waveform families, calibrated signals and external data. Fig. 32.91 on p. 2073 labels its amplitudes synthetic.

To support an eventual distinct aera compatibility statement, identify the exact event, release, detectors, time intervals, data-quality cuts and checksums. Provide the derived waveform and reference, conditioning, band limits, noise spectrum definition and estimate, calibration uncertainty, nuisance treatment, software and frozen parameters. Report likelihood or residual statistic, null distribution, sensitivity, comparative uncertainty, trial correction, injection recovery and an independent replay. If the two models are observationally indistinguishable, the experiment cannot select between them. A side note cannot override the original sentence while the release is frozen. Use the correction separately until an authorized revision can replace that sentence.

## Audit §4 · Three wider claims

### Dark matter

**There is a real conditional calculation.** The distinction is visible from `DarkMatter/opening~3`, p. 535. Given (4.24), positive densities, common frame and reference, and nonzero coupling, (4.25) in §4.10, pp. 551–552, gives the determinant ratio (μf/μv) raised to −2α. Doubling density at α = 1/2 gives a ratio of 1/2. This checks that the difference survives that chosen readout. It leaves open the distinct task of producing two allowed matched solutions in (4.2), p. 536. A determinant does not fix all tensor components.

Fig. 4.35 on p. 590 supplies network currents. Fig. 4.20 on p. 563 shows why a rotation curve alone cannot establish lensing. Keep the potential driving slow-body acceleration fixed and vary the second potential in the figure. The bending changes. Section 4.106, p. 600, (4.143), explicitly says the native observable map is absent there. Section 11.148, p. 1031, (11.148), gives a conditional response once a radial potential is supplied.

**Proposed text at the chapter opening**

> In the example below, a change in density survives one rule for reading the geometry. To connect the example to a galaxy, we must show how the same source changes both stellar motion and the path of light. This chapter does not identify an observed dark component.

**Resolution test.** Derive the stress and metric response under common boundary, gauge and source conditions. Fix baryonic modeling, galaxy geometry, distance, inclination, selection and environmental uncertainty. Predict the radial residual (4.129) and a lensing signal with one shared parameter set. Compare against a stated alternative on reserved systems with independent lensing information where available. Report scatter, covariance and failures. Do not estimate a free profile at each radius from the same residuals counted as a prediction.

### Higgs and mass

The substantive issue is the missing physical identification and normalization. The presence of a particular number of GeV would settle neither. Section 5.2, Figs. 5.3–5.4, pp. 609–610, illustrates lock selection and order-preserving translation. Section 5.5, p. 617, limits its single-mode realization. Sections 6.20 and 6.89, pp. 652 and 683, explain the missing absolute reference and conversion.

A stronger check follows from Fig. 5.4. Normalize the illustrated translation T_c(a) = a + ca² by T_c(1). At input 2 the ratio T_c(2)/T_c(1) is 2 for c = 0 and 3 for c = 1. Both choices preserve zero and ordering. Even one absolute anchor and those order constraints leave other translated masses ambiguous.

**Proposed text near Fig. 5.4**

> Our rule can rank these examples without telling us their physical masses. Even if we fix one value, two allowed rules can give different values for the next one. We have not identified these examples with measured particles.

**Resolution test.** Identify the physical field content, symmetries, kinetic normalization, interaction and vacuum. Establish the mapping to the relevant mode and a defined mass observable, with units and uncertainties. Distinguish a chosen calibration datum from a second observable such as a held-out mass, coupling or decay rate. Only compare against the particle data once this mapping is fixed.

### Dark energy and cosmology

Equations (8.25)–(8.31) and their calibration are addressed above. Section 9.10, p. 772, (9.33) and Fig. 9.10, p. 774, supply geometric distance relations. They do not derive the drag-epoch sound horizon or execute a baryon acoustic oscillation likelihood. Section 9.99, p. 817, (9.130) distinguishes the proposed transfer from the scalar variations already computed. Section 9.117, p. 829, (9.150), and §11.84, p. 1019, identify remaining inputs. Section 11.138, p. 1029, disclaims external constraints.

**Proposed text near Fig. 9.10**

> The figure shows how distance information is combined. To compare with measured acoustic features, we also need an independently specified length for the ruler and the uncertainties of the observations. The example here tests the geometry of that calculation.

**Resolution test.** Supply the early-time sectors and consistently calculate the sound horizon, or declare and propagate an external calibration. Solve the chosen perturbation and transfer problem with initial data. Predict the measured vector in the release’s own convention, for example transverse and radial distances divided by the sound horizon. Use its full covariance, redshift windows, overlapping-sample treatment and nuisance parameters. A matched background and matched ruler give identical geometric ratios. Seek a derived perturbation, growth or other observable outside that degeneracy before claiming discrimination.

## Audit §5 · Reproducible checks

Run `python -B data_test.py` with Python 3.10 or later. It needs only the standard library. The values below are internal checks.

* Section 8.3, p. 726. For x ≥ 1, (8.11) gives 4x³ − 27(x − 1)² = (x − 3)²(4x − 3) ≥ 0. Dividing by 27x³ gives the stated bound. Equality occurs only at x = 3. This restriction matters because the bound fails near zero.
* Section 8.7. With H_ref = 73, C_r = 0.0000783820114168425, C_m = 0.2678818747 and C_DE = 0.5844998671, the present expansion rate is H_ref times the square root of their coefficient sum. Integrate a / √(C_r + C_m a + C_DE a⁴) from 0 to 1 and multiply by 3.0856775814913673 × 10¹⁹ / (73 × 31557600 × 10⁹) for Gyr. Composite Simpson quadrature gives 13.800000000210, 13.800000000221 and 13.800000000222 Gyr with 65,536, 131,072 and 262,144 intervals. This extrapolation follows the caption’s mathematical convention.
* The script also checks the example ring, exact rescaling, five sample values of the matched expansion curve, the density contrast and both translation ratios. These calculations cannot substitute for an independently calibrated comparison.

## A historical source check for M2, M3, M4 and M6

The earlier mathematical archive in the frozen PDF provides a way to check what particular source records claimed. It does not establish what all later editions or unpublished work contain. The independent reader script `source_trace.py` accepts the r19 PDF with PyMuPDF installed, or its original r04 ZIP with standard-library Python. It checks the exact digests and selected statements without running code from the archives. The result for the original r19 PDF is in `source_trace.json`.

Follow the attachment `AERA_Publication_QMO_AuthorProof_r04.zip` through `mathematical/AERA_Publication_QMO_r03.zip`, `legacy/aera_Publication_QMO.zip` and `seed/MK_Ultra_Tome_QMO_r04a.zip`. Read `revision_math/GR_QMO_CURRENT_r04a.md` with line numbers starting at one.

| Audit | Historical lines | What the archive establishes |
|---|---|---|
| M2 | 53670–53725 | The update is supplied. Its missing additive mass term and its frequency convention are explicit. |
| M3 | 53930–54015, 55047 and 63121–63122 | The probability-preservation argument takes an optional quantized representation and a norm condition as input. The readable spin-2 entry is separately catalogued. The later curved-spacetime recovery limits itself to semiclassical backreaction. Those particular records do not supply an interacting quantization of gravity. |
| M4 | 23112–23179, 25563, 25740–25848 and 25948–26072 | Axiom A14 gives the stationary-action condition. L13 precedes the theorem layer. The only two occurrences of L14 in this record are uses in T1 and T2. A separate archived file, `complete_baseline/sources/_mass 2(4).md`, lines 3578–3580, has a different L14 concerning composite mass accounting. |
| M6 | 54747–54756 | The RP-28 record explicitly disclaims a LIGO, Virgo or KAGRA compatibility result for that recovery pass. It documents comparison methods and says data are required. That record cannot support the positive compatibility language on p. 1042. |

The same seed contains the 987-page historical PDF `complete_baseline/sources/MK Ultra(10).pdf`. Page 12 explicitly distinguishes the earlier audit from a later program-level claim and supplies no numerical fit statistic for release. On p. 801, §116.11 distinguishes the number of indexed records from evidence of a completed analysis. Section 116.12 identifies a test target without a result. On p. 802, §116.15 flags the missing predictive catalogue. Thus the positive statement has a historical source, and the earlier RP-28 limitation cannot rule out a later campaign. What is missing is an identifiable result for that later campaign with data, method, statistics and a reproducible outcome. Run the trace with the r19 PDF to check the selected historical page text, or with the attached ZIP for digest checks and the Markdown trace alone.
