# aera · ER activation, orientation and ordered History

Research checkpoint, 1 January 2027. Begin with the [nine-page report](aera_ER_Activation_History.pdf). This is an additive research record. The r19 baseline stays frozen, the ER200 metric reconstruction remains conditional and P1 stays on hold. No new physical coefficient is used.

**Decision.** Order distinguishes two histories that end with the same local data in the tested frame calculation. The examined ER update has no evaluated rule taking that distinction to a change of effective strength on this History. The archived wave gives no independent strength change from which to recover the nonlinear response. There is an exact recovery test if such a change is found. No claim of indefinite nonlinear stability, a physical realization of this six-site system or quantum gravity closure follows.

## Evidence and boundaries

| Question | Result and scope | Derivation |
|---|---|---|
| What does order add? | Twenty ways to interleave two chains give one endpoint arrangement. A four-site comparison distinguishes the two opposite bridges in every order if the complete record is locally readable. Of 366 distinct six-snapshot fields passing the first balance check under the specified phase projection, only the six shifts of the original wave survive the bridge tests. | [History and phase](occurrence/history.md) |
| Does the implementation keep the distinction? | The original pinned frame routines kept distinct events through 240 continuations. The tested orientation updates preserve the transported mismatch. The schedules and allowed moves were supplied to the routines. | [QMO replay](frame/retained.md) and [run record](frame/receipt.txt) |
| Do existing activation and simultaneous transfer select the response? | r19 gives a necessary difference of rates at a fixed base. The historical simultaneous scalar rule loses a current of 3/36 per directed edge even when loads agree. Fixed mismatch blocks the next load update. | [Activation and current](activation/rule.md) |
| Could a delayed reading work? | Under isolated pair exchanges, the flip conditions and proportionality to earlier opening affinity, the label delay must be one round modulo three. Taking the recorded angle directly fails the necessary stability bound. The proportionality is unproved. | [Opening and firing order](order/lag.md) |
| Could the unused contact vary? | Under the proposed one-round reading, seven partially constrained snapshots isolate the reference locally for the same undriven D2 law, after removing the uniform field and its drift. This tests the delayed hypothesis only. | [Local uniqueness](order/rigidity.md) |
| What strength variation is informative? | One row off the reference line determines the missing ratio with the signed readings and calibration specified in the note. All 96 interior reference rows lie on that line identically. | [Test and exact calculator](weight/contrast.md) |
| Must opposite bridges differ? | No. A common change across time can suffice. Generic local recovery in the opposite-site symmetric sector takes seven field snapshots with three unknown effective coefficients, or six with independently known wave relations. Exact repeats fail. | [Paired recovery and rank proof](symmetry/paired.md) |

The fixed-sign stability condition used here is necessary. Prior derivations are in the weak-bridge checkpoint under response/stability.md and prior/instability.md. The published source of D2 within the repository classifies it as exploratory. D2 is used throughout as a comparison under stated assumptions. Symbols are local to each note. In particular, historical affinity, an activation, a binary label, a base weight, a signed amplitude and its squared strength have separate meanings.

## Next test on the native rules

1. Trace the first activation whose accessible prior History can contain the completed event order. Check whether order survives the actual equivalences and whether the relevant addresses are admissible inputs. If both are allowed, compare $(1,4,0,3,2,5)$ and $(4,1,0,3,2,5)$ from the same opening. Both finish at site 5. The only exchange is which donor acts first. These are controlled tests of the reader, not evidence of two admissible physical outcomes.
2. For each directed contact keep the prior activation, the evaluated opening and closing propensities, the neighbor or reconnection term, the proposed increment, the clipped result and the base weight. Keep the actual orientation mismatch and its update time. Derive the read from a source equation. If it is absent, preserve the missing evaluation explicitly. Do not convert the order comparison into a selector, fit a gain or use a future event.
3. Compare the two directed activation-times-base products. Verify any map to a symmetric D2 strength. On a single admitted trajectory keep consecutive signed fields, relative bridge signs and three-cut amplitude readings. Never infer a numerical amplitude from the high and low labels. Apply the test in [weight/contrast.md](weight/contrast.md) and check the full field and bridge recurrences. A naturally occurring common change on opposite edges can be tested across time even if the donor comparison is erased.
4. For field-only observations check the rank and branch conditions in [symmetry/paired.md](symmetry/paired.md). For a generic seven-cut recovery reserve the eighth cut for prediction. If an exact cancellation uses the eighth for recovery, reserve a ninth. Keep the same law, scale and sign conventions. A change in the law, external drive or graph requires separate evidence.

## Reproduce the work

Run from the extracted root with assertions enabled. The checks were run with Python 3.12.16 and SymPy 1.14.0. The six checks run offline with the included CSV files and replay receipt.

~~~sh
python -I -B verify.py
~~~

The verifier checks the package digests and runs the six programs. Compare the output after the digest line with [verification.txt](verification.txt). The offline frame check verifies the counts. To rerun the actual repository code use an existing checkout at the pinned revision.

~~~sh
python -I -B frame/replay.py /path/to/MK-ULTRA
~~~

Compare its output with [frame/receipt.txt](frame/receipt.txt). The adapter checks the three imported module digests before replay. The [source ledger](sources.csv) gives the paths, line ranges, full-file SHA-256 digests and revision links for 13 sources at [MK-ULTRA revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Repository files are external to the archive.

## Input provenance

All three included input tables match the source directory of the D4 archive byte for byte. The joint History also matches the previous weak-bridge input. The joint and strand histories match the ER Event source tables. The latter checkpoint supplies the earlier isolated pair comparison. These are mathematical records, without experimental calibration.

| Prior archive | SHA-256 |
|---|---|
| aera_D4_Witness.zip | 6db2d275ab0e8b7ccdfa8d6c7c08a6d9d2fb686983e1d6b7776fc136395d3567 |
| aera_ER_Weak_Bridge_Memory.zip | 4792c07c427a9ecbd3e2176e628a61bc273615b8f4a2437333824a76fea570dd |
| aera_ER_Event.zip | f416001a93c0d5cfe53999006af2f945598043364e84bed945ac2dd2696003c3 |
