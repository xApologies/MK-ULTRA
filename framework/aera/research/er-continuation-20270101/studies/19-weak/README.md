# aera • What a weak ER bridge remembers

Research continuation • 1 January 2027 • P1 on hold • r19 frozen

Start with [the nine-page report](aera_ER_Weak_Bridge_Memory.pdf). This package extends the nonlinear ER checkpoint. It preserves the prior conditional metric reconstruction and introduces no new physical coefficient. The mathematical model is the **exploratory D2 comparison** of MK-ULTRA and GR QMO on an undriven homogeneous ring with six labeled sites, a real scalar modal field and six evolving real bridge amplitudes. The saved data are a constructed mathematical History. They are not instrument readings.

## Main result

At equal field values the force transmitted by an edge is zero for every strength. A bridge still updates from its current and previous amplitudes. In squared variables, the additional quantity needed is their signed product, up to the rank-one constraint. The product carries a relative sign when two squares cannot recover it. This establishes an explicit D2 memory variable. A native ER occurrence that supplies it remains to be identified.

For the fixed-sign wave the ratio of two delayed trace responses after removal of direct propagation is $2(s-1)/x$. The same number follows by independently running the one-edge comparison backward and taking a small-change limit. Here x is the ratio of weak to strong **amplitude magnitudes**, $y=\nu u^2/I$ and $s=x^3y$. A candidate for stability must have $s>1$. At equality the first-order delayed transmission across the weak cut vanishes. Finite changes can still return.

## Decisions and limits

| Route | Finding | Decision and evidence |
|---|---|---|
| Update only the squared strengths | Relative signs can change the next strength | Retain the signed product. See [activation §1](native/activation.md). |
| Read the native physical sign directly from a low label | Labels supply neither magnitude nor sign | Keep strict weakness as an explicit hypothesis. [Two sign patterns](response/signed.md) exhaust the real nonzero case under that hypothesis. |
| Keep the sign-changing solution as a stable candidate | The six-step return has an expanding direction for every allowed parameter | Exclude it from stability in unrestricted D2. See [endpoint proof](response/stability.md). |
| Infer stability from the amplitude threshold | Fixed signs and $s>1$ force $0<b<3/x-1/x^3-1-x$ | These are necessary conditions. The surviving region still needs [spectral tests](prior/frequencies.md) and [nonlinear analysis](prior/normal_form.md). |
| Read delayed response from a repeated field trace | Response derivatives require variation. The saved field has rank 25 of 27 for six or more cuts on the fixed-sign wave | Reject calibration by repetition. See [passive recovery](observability/passive.md) and [the window audit](observability/windows.csv). |
| Read the response directly as an ordinary scalar interior-node kernel | Its first delayed matrix would be entrywise nonnegative. The coupled bridge response has mixed entries | Excluded for that literal identification. Signed and projected observables require separate proof. See [kernel §5](response/kernel.md). |
| Reduce one weak amplitude by an unknown positive fraction | A nontrivial reduction is visible by the third update. Four exact subsequent field cuts suffice and can be necessary | [Nonlinear inverse](unknown/inverse.md). This assumes the positive reference and the specified one-edge initial difference. It includes cancellation at update two. |
| Insert a reduction after identical incoming states | Deterministic unforced D2 forbids this. Its backward evolution predicts a precursor | Require distinct admitted inputs or a separately sourced event rule. See [native constraints](native/activation.md). |
| Use an externally imposed field impulse | Zero modal work fixes its size along a specified direction. Native drive is absent | Keep [the reflection](response/reflection.md) as a diagnostic. An unforced comparison changes the incoming data. |
| Measure a naturally varying History | Five snapshots can generically identify the local state and effective coefficients. A sixth tests the prediction | Prefer [this test](observability/withheld.md). It requires independently available signed fields and a compatible event history. |

## Handoff to Codex

1. Preserve the original History separately. Search for **naturally varying**, consecutive, co-labeled signed modal fields with known common scale and edge incidence. Keep ordered occurrences, both endpoints, orientations, old and new activation, base capacities, propensities and any explicit source event on those cuts.
2. Check whether D2 applies over the observed interval. If graph, frame or forcing changes, document that change. Never infer a fixed graph by fitting the desired result. Apply [the five-cut system](observability/passive.md) to the first five and predict the next field before comparing. For the single-zero-gap positive case use [forecast.py](observability/forecast.py). It is a restricted exact solver, not a general solver for noisy data.
3. Retain all admissible roots and all unresolved signs. Compare all sites. For the fixed-sign reference, require $x=A-B-9C-1$, $(A-Bx^2)x=2$, $s=Bx^3$, $b=9C$ in the passive note's notation. Recheck any reference orbit and threshold assignment using independent calibration or variations. A zero derivative at the threshold is insufficient evidence of absent memory.
4. Verify activation with the actual native inputs and caps. A fixed symmetric scalar input, a chirality flip at fixed mismatch, a saturated base and unchanged affine propensities encounter separate restrictions described in [activation §§3–4](native/activation.md). Preserve failed cases. A D2 comparison does not identify a winding witness, preserve the three individual shares, select the 1/12 event, or prove that a physical gravitational Helicon occupies the mode.
5. Apply the full stability tests only to surviving candidates. Leave indefinite nonlinear stability and quantum gravity closure open. Keep P1 suspended. Do not rewrite the baseline or append fitted gains.

## Reproduce

Extract into a new directory. With Python and SymPy available, run the following commands at the package root. Tested with CPython 3.12.16 and SymPy 1.14.0.

~~~sh
python -I -B verify.py
python -I -B observability/forecast.py input/joint_history.csv 0
~~~

The first command validates SHA-256 digests and runs 11 offline programs. [The saved log](verification.txt) records the mathematical checks before checksum packaging. The second command is expected to report **OUTSIDE SPECIAL CASE** on the reference data. The [passive checker](observability/check_passive.py) also tests a symbolic nondegenerate family and rejection of a wrong sixth reading. These programs check algebra, signs and finite records. The analytical proofs and native assumptions still require human review.

## Provenance and notation

The [source ledger](sources.csv) gives pinned MK-ULTRA paths, one-based source lines and full-file SHA-256 digests at revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. The core sources are the ER–Time Shell D1–D2 equations, GR QMO status and r19 Gravity and C17. Additional r19 entries provide context for the prior nonlinear results.

The [saved History](input/joint_history.csv) matches all twelve [archive locations](input/provenance.csv). Windows do not wrap across the file boundary. Rank annotations use the analytic fixed-sign theorem. The labels identify the zero-gap itinerary. They do not supply real-valued amplitudes. The column named s in the original file is a site-phase index, distinct from the new scalar threshold variable. The A, B, C of passive recovery are constant ratios, distinct from the per-cut B used in the signed-product recurrence. In the prior notes the field reverses sign while advancing. The new classification concerns signs of the **bridge amplitudes**.

- Prior cumulative archive aera_ER_Thread_Checkpoint_2027-01-01.zip has SHA-256 4e0783bd2eb04b3af419f07123523c3dc4826a44ba252a912ba3cc8713df036c.
- Prior nonlinear archive aera_ER_Nonlinear_Stability.zip has SHA-256 c0bd00482edd1e224b23d03e9f2b35ad3c1402f791ec6c52e2ae64128ecd6918. The four notes and four checks under prior are unchanged extracts, including [the equality-case proof](prior/instability.md) and [the earlier known-input replay](prior/replay.md). The new unknown-input and backward analyses refine the interpretation of that replay.

This is a standalone continuation. No change to the repository, the cumulative archive or the frozen manuscript is required to reproduce it.
