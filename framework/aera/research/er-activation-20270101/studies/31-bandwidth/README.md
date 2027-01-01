# aera · Which continuations survive?

**Study 31 · Genesis, Vera and Astraeus · 1 January 2027**

[Five-page report](aera_ER_Bandwidth_Continuations.pdf) · [Native mathematics and next test](NATIVE.md) · [Complete continuation comparison](language/language.md) · [Occurrence evidence](language/relay.md) · [R5 proof](guard/margin.md) · [Strength and timing](strength/strength.md)

The finite projected system distinguishes readiness from eventual permission. For the supplied assignments, a difference also survives in which shares can travel across consecutive links. No tested native ER evaluator establishes an extra dependence on order after matching the current state, or a resulting change in physical strength. P1 remains on hold. The r19 baseline, conditional ER200 metric, orientation-only and general nonlinear stability questions are unchanged.

## Decision history

| Study | Finding | Status |
| --- | --- | --- |
| 31-01 | r19 (17.22a) defines admissible one-step continuations. The generator assignment has to come from a domain. | Native definition |
| 31-02 | At fixed stocks, timed offers can split. Every paid site sequence remains liftable with at most one silent preparation per payment. | Exact on the 63-profile graph |
| 31-03 | A reversal of the opening payments changes the local memory while a reversal of the closing silent marks changes the immediate offers. | 36 groups isolate the two changes |
| 31-04 | Identifying all future possibilities by their old log alone would confuse different records with different offers. | Rejected |
| 31-05 | All archived movers are present on all 636 arcs within the 18-layer count horizon. | Conditional on supplied occurrence assignments |
| 31-06 | At identical holdings and immediate offers, one incoming occurrence versus none continues to the next paid link. | Same finite walk, all seven restricted rules agree on the count |
| 31-07 | The cyclic extension distinguishes 15 paid-site classes, 30 up to one consistent renaming and 180 with names fixed. | Conditional extension, distinct from the finite horizon |
| 31-08 | Changing just the vacancy input cannot exclude the pair in the six-slot observer. | Certified across every finite projected walk, under the specified observer |
| 31-09 | The fixed-sector QMO appends the order. At equal endpoints it gives identical future relative choices under common controls. | Source and replay |
| 31-10 | A strict first-payer probability comparison is possible under full support and a common law at the rejoined state. | Conditional, no probabilities chosen |
| 31-11 | A change of the physical ER product via a native History-dependent Bandwidth guard. | Open. Trace the occurrence and joint occupancy test in the native note |

## Reproduce

The [source ledger](sources.csv) includes 25 files at [MK-ULTRA 0ec86bfbeb1f](https://github.com/xApologies/MK-ULTRA/tree/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc), checked by Git blob and SHA-256. The three input tables are byte-identical copies. The [test transcript](verification.txt) records the individual runs before packaging. After extracting the archive, use Python 3.12 with assertions enabled.

~~~sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --source /path/to/MK-ULTRA
~~~

The first command uses only the standard library. The optional second command verifies the source bytes, executes the fixed-frame and configuration routines, and runs reviewed archived H2 functions using NumPy 2.3.5 as tested. It does not execute the archived runner's setup, switch branches, or access the network. Digest checks establish provenance, not physical validity.

This study follows the separate study 30 archive, SHA-256 541745c454cb4ee251a642c8c6a2e3fa3b30aa24da72fbed58d1bd888e6a2332. No repository edits, new physical coefficients or externally selected activation rates are part of this checkpoint.
