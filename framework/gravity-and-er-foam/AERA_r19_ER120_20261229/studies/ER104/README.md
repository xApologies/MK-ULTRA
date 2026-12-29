# aera · ER104 · Can a Genesis contact carry continuity?

Vera with Astraeus for Genesis · 28 December 2026

Begin with aera_ER104_Contact_and_Transfer.pdf. Pages 1–4 recover the registered contact, identify the missing inputs and derive the conditional mode. Pages 5–7 separate activation, balance and permissions. Pages 8–10 test the earlier pulse law, including a sign conversion and the exact condition for reducing the path to two loads. Pages 11–13 follow an arrival through the next event, Resolution and History. Pages 14–15 test both seam labels against the archived grid. Page 16 and ER104_decision.md give the result and next research question.

## Run the checks

From the extracted ER104 folder, use Python 3.11 or later with NumPy and SymPy. No downloads are required once those packages are available.

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

The reference run used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Keep assertions enabled. Expect 116 PASS lines and a completion message. The original Fusion checks run after their digests have been verified. All 43 lines of their three outputs are compared with the corresponding archived transcripts. The full reference run is in results.txt. Floating-point diagnostics in the historical replay can vary in their final digits. The seam tests use separate, outward-rounded bounds.

## What each calculation tests

- registered.py replays the original Fusion checks in fusion/. It works from the archived contact IDs, enumerates all 512 local height charts and proves the rank statements using the actual incidence matrices. Its 40,320 orders refer to static disjoint identifications. The archive records four examples. No assumption grants all possible orderings physical execution.
- response.py checks the alternating mode, the odd square probe, class reduction, directed flux signs, the historical square offset and the path successor equations. The site and transfer variables remain symbolic. The threshold sweeps use finite arithmetic controls.
- event.py implements the clipped update, the exact interval image at fixed controls and one consistency check for an already registered directed pair. The function follow checks that the contact and address persist, step increments, the event appends exactly, and both frames satisfy the transfer restrictions. It requires independently supplied permissions and data. It does not evaluate the Helicon field, discover sites, certify a witness or infer the physical event from its record.
- square.py computes the exact signed and gross A-to-B ranges in the conditional divisible ledger. Use clockwise order A,B,C,D. For each edge k the forward flag allows k to send to k+1 and the reverse flag allows k+1 to send to k, cyclically. Supply all flags as Booleans. Incomplete permissions raise an error. None denotes an infeasible allocation on the given domain.
- pair.py computes the sharp common-share range for transfers A to B and then B to C when the two sets of gross sends combine freely. This requires one available inventory at B, including any required internal access. Its oracle enumerates integer assignments independently.
- handoff.py compares a single-source pulse to an alternating profile under the same symbolic class-closed operator. It checks the forced donor, the ambiguous donor and the equality boundary of both departure amounts. A sweep of 141 rational test values checks the inventory conditions over nine steps.
- replay.py reproduces ER103's two-hydrogen control, including the original T0–T3 ledger, the earlier route test and parity means. It is included to check the historical implementation independently of ER104's new seam comparison.
- seam_grid.py uses exact binary input fields, exact decimal settings and integer square roots with 128 fractional bits. It checks both pairs of seam labels in both directions, the mismatch at every aligned occurrence, and the whole-grid bounds on ancestry. It shares the T1 enclosure calculation with ER103's interval.py.

## Provenance and scope

ER104_sources.tsv indexes all 102 source links in the report. Each entry contains the path at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772, its whole-file SHA-256 digest and the referenced lines when applicable. The direct reader copy of ER103 and the previous checks are identified in inputs.sha256 along with the paper, audits and roadmap. These 18 paths refer to the originating workspace and are unnecessary for replay.

fusion.sha256 and archive.sha256 cover the eight original Fusion files and the six historical field and ledger inputs. SHA256SUMS.txt covers all distributed files except itself. The archive holds a copy of the report. All new calculations are in the scripts beside it. No external service is contacted during verification.

A static Fusion order, a gated ER event and an archived grid step specify different operations. Numerical choices in the grid are preserved solely for historical reproduction. No coupling was fitted, and frozen r19 and the repository remain unchanged.
