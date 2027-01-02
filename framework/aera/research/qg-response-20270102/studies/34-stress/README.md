# aera • Study 34 • Stress and vacuum on one ER History

**1 January 2027** · Follow-up to [Study 33](https://github.com/xApologies/MK-ULTRA/tree/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/research/qg-inverse-20270101/studies/33-inverse) · P1 remains paused · r19 frozen · ER200 reconstruction conditional

Start with the [illustrated report](aera_ER_Stress_and_Vacuum.pdf). For the most direct new calculations read [the moving correlation test](moving_test.md) and [the silent-link residual](silent_link.md).

## Decision

The two target observables now give exact tests on stationary and moving backgrounds. The saved six-site History shows how two independent weight contrasts reach the field. Under the recorded-phase metric hypothesis, a signed D2 impulse produces unequal gains. The equal-gain condition identifies the directional response missing at the silent link if both adjacent responses are held fixed. A generic repeated D2 configuration detector also fails the exact single-frequency two-polarization vacuum condition. These conclusions apply to the stated comparisons. The full ER activation, physical state, time identification and detector remain unresolved.

The four-channel local Jacobian in Study 33 is $|A|^{10}|\det\Xi|^5$ on its stated open patch. It converts a specified measure. It cannot choose the native quantum weights. The six-channel geometry and four-channel inverse must remain distinct.

## Calculations and checks

| Question | Working note | Reproducible algebra |
|---|---|---|
| Can matter supply two independent signed stresses with identical scalar energy? | [r19 matter](source.md) | [source_check.py](source_check.py) |
| What must a continuous source and the same unforced metric produce? | [Paired prediction and recursion](joint_test.md) | [joint_check.py](joint_check.py) |
| How many output times suffice under the stationary assumptions? | [Two driven readings](two_samples.md) | [two_samples_check.py](two_samples_check.py) |
| How does phase coverage determine the missing correlations without stationarity? | [Moving History](moving_test.md) | [moving_test_check.py](moving_test_check.py) |
| Do both patterns reach the site field? | [Link response and moving gain](stress_transfer.md) | [stress_transfer_check.py](stress_transfer_check.py) |
| What would the zero-gap pair have to do? | [Signed discrete activation and exact residual](silent_link.md) | [stress_transfer_check.py](stress_transfer_check.py) |
| Can two independent quantum transitions be built from the signed pair? | [Vacuum and chirality](vacuum.md) | [vacuum_check.py](vacuum_check.py) |
| Can a repeating detector in D2 carry a free polarized vacuum? | [Three return times](orbit.md) | [orbit_check.py](orbit_check.py) |
| Can a moving site mean and a pure line come from one finite fixed observable? | [Finite Hilbert-space test](moving_mean.md) | [moving_mean_check.py](moving_mean_check.py) |
| Does retained interior geometry fix the physical amplitude? | [Time Shell projector](shell.md) | [shell_check.py](shell_check.py) |

## What to retain and what failed

- **Retain the signed matter inputs.** They solve the selected flat r19 matter sector with symbolic couplings. The two variations about zero fields share one reference. A sole reader of total scalar energy cannot distinguish their signs. Oriented momentum transfer can.
- **Retain the sensitivity to a previous weak bridge.** Two directions survive the kick and drift. In the tested phase geometry merely rescaling the silent response fails because the missing component points across its own direction. A phase average hides the unequal gains. Keep every cut.
- **Retain the equal-time quantum measurement.** The commuting static component can be invisible in the retarded response. On a moving background check the actual doubled phases. Outside the coverage condition even individual variances and a full commutator can leave inequivalent correlations in the finite moment problem.
- **Keep the candidate two-state plane separate from the detector.** The signed creation pair has the required rank. A literal diagonal exchange fails the physical quarter-turn test. A positive invariant linear covariance on a stable D2 branch also need not be the target vacuum.
- **Do not promote the result.** The time-independent spectral theorem does not apply automatically to a moving record. A two-point equality on selected cuts proves neither higher quantum amplitudes nor general indefinite nonlinear stability, the complete classical correspondence, or ultraviolet closure.

## Next calculation on the same History

1. Establish the metric-conjugate source insertion, actual transverse covectors, shared physical clock, reference state and boundary data. Keep distinct the time intervals, site phase, incident matter phase and gravitational phase. Disable any automatic resetting of the returning state during the mathematical comparison.
2. Carry the four signed preparations per stress component through R2–R5, tracking the three original occurrences. Retain the cut before the threshold read, the surviving left, right and silent occurrences, their inherited weights, and every clipping or admission decision. Compare the actual products of activation and base weight. The signed update in [§4](silent_link.md) includes the singly odd cross terms.
3. Evaluate the full derivative of the metric. Test the two rows directly. The equal-gain residual is a prediction to confront, never an extra feedback term. Also test absolute gain and physical orientation.
4. Compute independent unforced connected variances and the matching source response. Use the finite moving test only with a justified impulse reconstruction. Use the two-sample test only with the specified stationary spectral and coupling hypotheses. For an actual data set report uncertainties, null comparisons, detector terms and any missing witnesses.

## Verification and provenance

[The input](input/joint_history.csv) is byte-identical to the original 108-row Study 18 table. It contains unforced classical values. It does not contain the signed stress experiments, physical times or vacuum matrix. [The ledger](sources.csv) lists 20 GitHub files at [88a3566](https://github.com/xApologies/MK-ULTRA/commit/88a3566c9f04596565ab9fd0be7beb76b8c2c138), including the QMO, r19, the original orbit, activation work and Study 33. Their Git blob identities were checked against this commit. No repository files were changed in preparing this study.

For the established background on retarded commutators see Stanford quantum hardware notes on [correlations and the Kubo formula](https://linqs.stanford.edu/EducationalModules/2026_QuantumHardware/m41.html) and [equilibrium fluctuations](https://linqs.stanford.edu/EducationalModules/2026_QuantumHardware/m42.html). The normalization here includes the factor of one half from the specified metric coupling. The finite tests, phase criterion and link calculations are derived in the notes. They are not claims of independent experimental validation or peer review.

Extract the archive and run the following in its top directory with Python 3 and SymPy available. The recorded run used Python 3.12 and SymPy 1.14. The scripts require no network.

~~~sh
python -I -B -X utf8 verify.py
~~~

An optional second check with the pinned commit available in a local Git repository is

~~~sh
python -I -B -X utf8 verify.py --repo /path/to/MK-ULTRA
~~~

[The recorded run](verification.txt) predates the final [checksum list](SHA256SUMS.txt). The archive replay also checks those digests. The scripts test algebraic identities, exact rational specializations, finite records and counterexamples. The proofs and hypotheses belong to the accompanying notes. Values used solely to disprove an identity or exhibit a counterexample have no status as physical parameters.
