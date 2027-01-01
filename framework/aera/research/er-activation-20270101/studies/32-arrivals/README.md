# aera · Arrivals and residents

**Study 32 · Genesis, Vera and Astraeus · 1 January 2027**

[Five-page report](aera_ER_Arrivals_and_Residents.pdf) · [Native derivation](NATIVE.md) · [Matched controls](observer/comparison.md) · [Conditional field inverse](clock/field.md)

**Decision.** On the projected ring, a share's layer counter distinguishes a new arrival from a resident before the silent preparation. After the silent mark the counters coincide. An occurrence-linked record of the previous move retains the distinction. The general r19 composition criterion requires the actual arrival or an authorized equivalent when claiming the same inherited path. The tested R5 reconstruction and QMO projection do not turn this into a change in activation for individual shares.

## What was learned and what failed

| Test | Result | Scope |
| --- | --- | --- |
| 32-01 · [Prefix eligibility](ancestry/readiness.md) | Eight present. Either five or eight ready. A same-layer second move is excluded. | All 636 finite advances, one action per share per layer |
| 32-02 · Flow, winding and return alone | All 56 outgoing triples are possible at the first prepared visit. | Explicit path exchanges, without a fixed key rule |
| 32-03 · [Reversible routing](selection/selection.md) | One arriving key continues after preparation. Four resident pairs survive at a common layer-2 state. | Seven inherited rules. Only one matches the whole named record |
| 32-04 · Motion history | For an identified incoming triple on the recorded route, lag 9 alone identifies the continuing share. Across the seven rules a contiguous window of 12 works and 11 can fail. | Requires enough earlier linked motions. No assumption of a physical memory depth |
| 32-05 · [Matched histories](observer/cuts.csv) | Rules 4 and 6 exchange the arrival status of 18 and 24 at layer 9 and keep the same future payment. | Alternative rules with identical present locations and cumulative turns |
| 32-06 · Two-layer path exchanges | All subsets of the same outgoing triple can have just arrived. | Eight controls at layer 4 with the stationary key constraint relaxed |
| 32-07 · [Implementation checks](observer/comparison.md) | The projections of all 14 distinct transports give equal H2 outputs. Reversing the first stock updates changes its memory. The fixed QMO uses the same frame input for all 14. | Observer and one inherited sector, supplied site schedule |
| 32-08 · [Timing](clock/clock.md) | A post-receipt read needs an update before the next gate. Overlap on the recorded lift is already predictable from earlier phase. | 78 paths, 452 finite lifts, 468 cyclic lifts |
| 32-09 · [Positive-branch inverse](clock/field.md) | The synchronized weights are fixed under the D2 assumptions. Equal current activation and signed gap alone fail to determine the successor. | 64 direct interior inversions, 108 entries after recurrence, 30 bracketed strong pairs |
| 32-10 · Physical conversion | A specific admission test for individual occurrences and its link to the actual pre-firing activation or base remain to be supplied. | Open |

The next controlled test is at marks 23 and 24, with the independent restricted-family check at marks 53 and 54. See [the native analysis](NATIVE.md). P1 remains on hold. The r19 baseline and conditional ER200 metric are preserved. Orientation by itself, native conversion of retained order to physical strength and indefinite nonlinear stability remain open. There is no new physical coefficient, repository edit or push.

## Reproduce

The [ledger](sources.csv) covers 24 files pinned to [MK-ULTRA 0ec86bfbeb1f](https://github.com/xApologies/MK-ULTRA/tree/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc). The three input tables are byte-identical. The language folder retains the [finite projection](language/language.md) and [previous relay calculation](language/relay.md) from study 31. Its 18-layer repetition is a separate conditional extension. The new matched and field controls use the finite record. The [test transcript](verification.txt) records individual runs before packaging.

From the extracted archive using Python 3.12 with assertions enabled, run the first command offline. The optional second command checks repository source digests and executes the pinned H2 functions and QMO controls. NumPy 2.3.5 was used for that run.

~~~sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --source /path/to/MK-ULTRA
~~~

The first command uses only the standard library. The second loads the listed solver definitions from the checked local files. It bypasses the archived H2 top-level setup. Neither command requires network access. The integrity list covers every package file except itself.

Predecessor archive SHA-256 for study 31 is ca29a96742c865ae8a70117d7eda1fca385a99d4ab2486c7003ab2f778f29494.
