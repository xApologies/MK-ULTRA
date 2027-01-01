# aera • Does the native ER generator choose 1/12?

1 January 2027 • Continuation of aera_ER_Event.zip • Scientific baseline r19

Start with [aera_ER_Selection.pdf](aera_ER_Selection.pdf). P1 is paused. The ER200 metric reconstruction retains its conditions. Indefinite nonlinear stability remains open. No model coefficient has been introduced or fitted.

## Decision

The earlier result fixes a **required** debit of 3/36 on one wave History. The source rules examined here do not imply that the actual ER generator selects this debit or that it transports the three individual occurrences through re-resolution. There are explicit obstructions to interpreting the simultaneous gradient, the always-on live pair rule, or the archived shell routine as that generator. These limits leave open richer native dynamics.

On the conditional isolated pair branch, the historical gain must be one at the positive contacts. For a specified direction, mark and live phase comparison, the recipient's advance record separates the positive and silent cases even at identical holdings. A phase measurement can therefore distinguish the required decisions. Establishing that the native generator uses it requires an authorized exchange rule. R5 can filter and read a prior exchange, with ties retained. It does not by itself supply the missing R2 decision.

At the chosen step the saved opening group comprises shares 12, 17, 22, 27 and 32. Taking the whole class that waited twice picks the three recorded movers if the selector must treat equal recent records identically. All three movers still have identical motion records. Individual recovery through Transport, ReReadMap and PathClosure needs a separate match.

## Evidence

| Question | Proof or data |
|---|---|
| Which native rule could select a transfer, and which other flow has the same balances? | [Selector and signs](generator/selector.md) |
| What distinguishes the silent step, and which concrete exchange laws fail? | [Live phase, activation and R2](tests/gate.md) |
| What ran in the unmodified QMO, and which choices were supplied? | [Run notes](qmo/readme.md), [432 step records](qmo/trace.csv), [receipt](qmo/receipt.txt) |
| Can the other nine triples keep every individual winding? | [Counting proof](forward/forward.md), [all ten witnesses](forward/continuations.csv) |
| Which data must survive to distinguish the three after receipt? | [Identity test](identity/identity.md) |

All comparisons preserve the specified past through the decision. Alternative labeled paths differ afterward, even when the frame readings and scalar transfers coincide. The tests do not treat these different full Histories as one. Counts of continuations are not physical probabilities. The tests of the historical flux, the original R2 shell example and the restricted QMO frame implementation use different hypotheses. Their results cannot be combined into an unconditional joint law.

## How to resolve an actual native instance

1. At the prefix after the proposed receipt from site 3, verify the actual Unit-String and ER correspondence, eligible marked continuation, incoming occurrence inventory, and whether the local History admits that earlier receipt. Establish the site-continuity normalization independently.
2. Evaluate the actual R1 and R2 operations on that prefix. Check activity, the permitted transfer magnitude, stress and chirality, and which original occurrences are eligible. Derive the transfer and the silent cases from inputs available before the decision.
3. Retain all permitted alternatives under the applicable selection rule. If the ER/Time-Shell R5 score applies, perform the minimum first, read the ledger and only then intersect with the energy–gravity class. Under (8.3–5) check the admitted continuation class and representative independence. An empty family, a tied family and missing data have different meanings.
4. Require 1/12 on every surviving realization for a forced amount. Verify the three claimed origins separately. Check that the same three remain recoverable at the receiver through each intermediate map, with no substitution or merger. The first behavioral distinction is at the next update. Do not use that later action to choose the earlier one.

## Reproduction and provenance

Use Python 3.12 or compatible with assertions enabled. The six offline programs use the standard library. From an extracted copy run

~~~sh
python3 -I -B verify.py
~~~

The first line checks all package digests. The remainder should match [verification.txt](verification.txt). A second command reruns the original repository evaluator with the three original modules in a local pinned checkout.

~~~sh
python3 -I -B qmo/replay.py /path/to/MK-ULTRA
~~~

The [source ledger](source/sources.csv) gives paths, roles, byte digests and direct links at [xApologies/MK-ULTRA revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). The [site](source/joint_history.csv) and [strand](source/strand_history.csv) inputs are byte-identical to the corresponding entries in the preceding aera_ER_Event.zip, SHA-256 f416001a93c0d5cfe53999006af2f945598043364e84bed945ac2dd2696003c3. That archive also supplies the earlier phase-pair derivation. The sector, source checks, interval comparisons and counterexamples here are supplemental research. No source or previously saved handoff was revised.
