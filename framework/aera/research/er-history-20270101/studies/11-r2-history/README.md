# aera • Can R2 select the transfer and recover the three arrivals?

1 January 2027 • Follow-up to aera_ER_Selection.pdf • Scientific baseline r19

Start with [aera_R2_History.pdf](aera_R2_History.pdf). P1 stays on hold. ER200 retains its conditional metric reconstruction. Indefinite nonlinear stability is open. No coefficient was added or fitted. The archived example’s own exposure appears only in tests of that example.

## Decision

The reconstructed H2 routine computes the R2 exchange from current continuity and the R1 surface. Earlier preparation can carry past effects into these inputs. The routine does not directly consult the signed phase or ordered event History to decide the amount. The controlled example fails the required three-unit exchange under a direct identification. A general native R2 selection rule remains unestablished.

There is a positive conditional result. In the earlier six-site traveling comparison, the two present holdings and the proposed site, together with a record of where silent phase changes occurred, determine the local decision. The fixed-frame QMO replay preserves enough information to reconstruct it. The frame test by itself also accepts every excluded mark. Whether the material exchange reads this distinction is a separate question.

From the synchronized start of update 2, every sequence that can continue indefinitely under the stated comparison rules first supplies site 2 from site 3 and then sends three from site 2 to site 1 by the sixth marked advance. Other marks may intervene. The phase-to-stock comparison already constrains the amount. The timing bound and the information needed to recognize the transfer are new deductions within that comparison. No physical duration, site priority or probability is inferred.

The three arrivals 12, 22 and 32 can be recognized as a group in the saved trajectories. Their recorded phase and motion data through receipt allow six assignments of the three origins. A preserved cyclic order among these very arrivals and one independently recognized member would suffice. Neither has been established at every stage. Loss of individual identifiability from these readings does not imply physical destruction of identity.

## Where to find the arguments

| Question | Derivation and record |
|---|---|
| What does the reconstructed operator actually use? | [Archived exchange and reverse test](runtime/runtime.md) and [runner receipt](runtime/receipt.txt) |
| How are the 63 continuing profiles and 14 first-crossing sequences obtained? | [Forward proof and hypotheses](dynamics/causal.md) |
| How much History suffices, and why is a positive-transfer ledger insufficient? | [History proof](readout/history.md), [observer](readout/observer.py) and [all 108 enabled transitions](readout/all_steps.csv) |
| Can acceptance of a marked frame certify the selector? | [QMO replay](readout/replay_qmo.py) and [QMO receipt](readout/qmo_receipt.txt) |
| Which symmetry must re-resolution break or record? | [Identity proof and recovery conditions](identity/identity.md) |

## Source distinctions and next test

The R2 studied here is the controlled exchange of r19 Nature §§N.16–17 and Pipeline 2 v0.4. A different stage bearing the same name in an earlier construction is not evidence for this operator. The R1 compatibility check precedes the exchange. The R2 exchange record follows it. The E033 History-conditioned connection result allows prior History to affect which connections are active. It does not identify which silent advance the present R2 can read. The separate R2_history_manifold.json example gives aggregate records without establishing the three correspondences. See the [29 source entries](source/sources.csv) for paths, scope, byte digests and links.

1. For one native event, trace the pre-exchange read from the ordered mark or its live phase equivalent into the actual R1 surface and R2 operation. Use the two prefixes in the History proof as a discriminating test. Their holdings agree. A site-2 proposal must give different answers.
2. At synchronized update 2 check that the source gate excludes an early site-2 advance and permits the receipt from 3. Check the admitted gain and actual flux without choosing a coupling to fit the answer. Verify all remaining native alternatives before claiming selection.
3. At the same receipt, trace each original occurrence through transport, re-resolution and closure. The reverse review in (N.31–32) goes from R7 through R3 and tests the declared ancestry equivalence. Show that the protected data include these three occurrences individually, with an admissible correspondence back through R2. A later split cannot supply the missing earlier evidence.

## Reproduction

Extract the archive. From its root with Python 3.12 and assertions enabled, run the four standard-library tests.

~~~sh
python3 -I -B verify.py
~~~

The first line verifies the package digests. The rest should match [verification.txt](verification.txt). For the two source replays use a local copy of [MK-ULTRA at b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14) with original file bytes. Replace the example path with the checkout root.

~~~sh
python3 -I -B readout/replay_qmo.py /path/to/MK-ULTRA
python3 -I -B runtime/replay_runner.py /path/to/MK-ULTRA
~~~

The first command uses three original GR QMO modules. The second uses NumPy (tested with 2.3.5) and only eight reviewed function definitions from the archived reconstruction. Both adapters verify their source inputs. The QMO configurations and H2 controls are separate diagnostics. The six-site wave is not an archived H2 simulation. No source files are modified.

The [site](source/joint_history.csv) and [strand](source/strand_history.csv) data are byte-identical to their counterparts in aera_ER_Selection.zip, SHA-256 7af7bb57bb619fef0b43edacd564b2da86b0af5a75d57ebcae5d43b0434b4947. Original labels are used to evaluate recovery. They are hidden when comparing the identifying power of other records.
