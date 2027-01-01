# aera • Bandwidth and the ER transfer at site 2

Research continuation, 1 January 2027. Start with [aera_ER_Event.pdf](aera_ER_Event.pdf). The comparison uses the existing six-site History over 18 updates. The scientific baseline remains r19, P1 stays on hold, and the ER200 metric result retains its original conditions. Indefinite nonlinear stability remains open. No fitted coefficient or new activation rule is used.

## Finding

A marked rotation at site 2 can change a quantity read from two neighboring phases by exactly the required amount at sites 2 and 1. The debit and credit are each 3/36 of the total. This statement is conditional on the comparison in the proof. A marked action alone leaves the unmarked recipient's primitive state unchanged. Admissibility of that action does not imply any material delivery.

The opening phase at update 2 gives a particularly sharp test. The historical pair gradient initially vanishes between sites 2 and 1. Receiving from site 3 first creates a gap of three units. An isolated historical transfer then requires the actual effective multiplier to equal one. Applying the resulting swap separately to each identity misses every required individual winding. The original labeled record instead requires 12, 22 and 32 to leave site 2. The two preceding actions distinguish that group. These labels track one mathematical matching and carry no assertion of physical quantization.

## Evidence in reading order

1. [Main proof and native admission test](proof/transfer.md) derives the two-site formula, checks R16 and spells out what the source would still have to supply.
2. [Frame assembly](assembly/assembly.md) derives the rotation, the phase comparison and the extension to overlapping rounds. The count of 423 describes phase profiles only.
3. [Transfer orders](funding/funding.md) checks when enough eligible content is present at each step. [Targets](funding/targets.csv) list the positive transfers.
4. [Historical gradient](origin/origin.md) derives the multiplier and order conditions and tests the identity counterexample. Constraints on alternative couplings there are conditional tests, never selected parameter values.
5. [History and identity](memory/identity.md) proves the two-action result at the target and analyzes longer records elsewhere. [Saved contexts](memory/saved_contexts.csv) give the explicit classifications.
6. [QMO run](qmo/readme.md) separates what was supplied from what the original evaluator returned. The frame tests and the historical gradient tests have distinct premises. The four runs do not certify a joint native solution.

## Reproduction

From an extracted copy with Python and SymPy installed, run the following offline. The recorded environment used Python 3.12.16 and SymPy 1.14.0 with assertions enabled.

~~~sh
python3 -I -B verify.py
~~~

This verifies the package digests and executes six checks including an independent audit of the stored frame trace. The [offline log](verification.txt) omits the initial package digest message. The [QMO receipt](qmo/receipt.txt) records a separate run of the original repository code. To reproduce it with the pinned source files, run the following from the same directory.

~~~sh
python3 -I -B qmo/replay_qmo.py /path/to/MK-ULTRA
~~~

The adapter verifies the bytes of the three modules before importing them. It compares all 432 generated rows with the stored [frame trace](qmo/frame_trace.csv). It does not require a full repository clone. See the QMO run notes for the module location and scope. The positive and silent amounts are computed from the returned frames by our comparison. The flags in the source output do not certify a native instance.

## Provenance

The [repository ledger](source/sources.csv) includes file digests and direct links at [MK-ULTRA revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Line references in these notes use the pinned text. In particular, see r19 (32.183–196) on ER operations and (32.380a–f) on frame actions, Nature (N.7a–c), R16 §§3–4 and 23–25, and canonical GR QMO lines 66063–66104. The index handles for admissible ER restructuring and continuity redistribution point to the larger corpus. Their empty equation fields do not settle the issue. The conclusions here rely on the underlying equations and the restricted executable tests.

[Site record](source/joint_history.csv) and [strand record](source/strand_history.csv) are byte-identical to the respective entries in both preceding archives. The two SHA-256 values identify those inputs.

| Archive | Directory | SHA-256 |
|---|---|---|
| aera_Bandwidth_Transfer.zip | source | c4d6a7876fedd2f8d4f9a7e973dd694e302cd4032fc34968cff1f3a0dfcce1dc |
| aera_Helicon_History.zip | history | 4c8a8db6da3159dc8bb3c7d87ea802b40c2a320bf8fbe7f3939393db8a011c4f |

## Next decision on this same History

At the prefix immediately before the proposed transfer from 2 to 1, exhibit an actually selected generator, a readable phase reference and a native identification of the quantity with continuity. Check that the link meets its activation threshold and the permitted set includes 1/12 in that normalization. Follow the outgoing original identities through receipt and re-resolution. For the historical pair branch also check the prior 3 to 2 receipt and the forced multiplier. A positive result for a single crossing would still require testing all subsequent compositions and the stability of the circulating solution.
