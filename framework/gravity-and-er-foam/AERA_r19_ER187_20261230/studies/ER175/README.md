# aera · ER175 · RelOrigin and the common marked lift

[Research note](aera_ER175_RelOrigin_and_the_Common_Marked_Lift.pdf) · [Editable study](ER175_decision.md) · [Return paths](return_paths.tsv) · [Verification results](results.txt) · [Hydrogen replay](replay_results.txt)

## Finding

At the registered P1 contact, the reviewed records do not establish a unique completed parent at u or one common outgoing lift through recursive closure. Frozen r19 already gives a constructive way to use a witnessed input and a restricted frame operation that can survive parent ambiguity. ER175 distinguishes these claims.

ER174 page 12 cited the earlier FB-01 proposal. The later canonical GR QMO lines 65989–65999 and 66063–66089 supersede its adoption status. The restricted frame interpretation is adopted. Its physical implementation at P1 remains unverified. ER175 leaves the earlier note and frozen r19 intact.

## Reading the study

- Pages 2–4 separate the registered Fusion event, the host used at R2 and the particular completed parent. The R08 Fusion readout levels have a different meaning from the R stages of Pipeline 2.
- Pages 5–6 give the test for a common operation and the joint transport of two identity witnesses through the actual incoming state and closure.
- Pages 7–9 use the adopted frame law and two original GR QMO test cases. Site names in those tests are local to the examples. The two unmarked records are an explicit diagnostic for preservation. They have no proved identification with the two Genesis occupants.
- Pages 10–11 consider uncertainty about which edges are allowed. The declared original sector is held fixed on page 9. The extra tables on pages 10–11 are exhaustive mathematical alternatives, with no distribution over them. They retain the source kernel and require the same table throughout each path. These assumptions determine which past transitions still supply evidence of permission.
- Page 12 gives the disposition and proposes ER176. A closed return of primitive labels, a sector admitting successors and the actual R61 recursive closure are separate tests.

## Reproduce

Use an extracted copy of ER175, assertions enabled, Python 3.11 or later with SQLite support. The second command requires NumPy. The packaging checks used Python 3.12.16 and NumPy 2.3.5.

    python -I -B -X utf8 verify.py
    python -I -B -X utf8 swap175.py

To compare all indexed lines with complete sources, optionally supply a checkout containing the materialized originals from xApologies/MK-ULTRA at 075e32a6f5307dc493aa98c09cd217384c6545f4.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

All three commands passed from a clean extraction during packaging. The original source files ending in .py.txt are stored as text. The checks load the indicated original modules, fixture declarations, verifier and numerical definitions locally. They perform no remote writes.

## Checks

- verify.py checks source paths and hashes, passage coverage, the R01 record, three numerical files and three read-only QMO databases. The optional full mode checks every excerpt against its original. The included evidence covers 35 original source payloads verified against the publication manifest.
- test175.py runs R08, checks T7 through R4 contract fields, verifies the isolated contact, tests occurrence and parent lookup logic, and compares independent assignment enumeration with pair propagation. The 4,096 transition triples are logical examples. They supply no physics probabilities or Genesis trajectories.
- frame175.py runs both GR QMO test cases with the archived primitives and kernels. It follows 30 and 120 single-step extensions respectively, checks prefix retention and tests transport via the mark. It compares a full History with its endpoint and the event receipts the row makes available. Running the same wrapper with T7 and R2 labels tests the scope declaration only.
- common175.py compares all 343 covering relations on the three-state block and all 512 candidate evidence subsets. It tests additional ambiguous histories, including two origins sharing a two-step continuation even when one never used that complete block. It verifies that an unconstrained next table removes the common first step.
- receipts175.py enumerates the 27 two-block returns. For each of 1,364 compatible path and table pairs, the retained first endpoint, last append and current endpoint define the test view. All three previous blocks remain possible for each last record. It checks every entry of return_paths.tsv. Read the final column across an entire exposed-record group. Entries of a group can share permission tables. Count paths with their tables to obtain the case totals.
- swap175.py executes lines 65–533 of the archived reconstruction on its original inputs. It transposes the list of returned T7 hosts in a separate run for each setting while keeping the environment and parameters fixed. All 216 recorded R-stage values are compared exactly as floats. The disabled control records snapshots too. The permutation tests the calculation and has no independent status as a Genesis realization.

## Source map

ER175_sources.tsv maps the 117 report links to pinned source ranges. ER175_passages.txt contains indexed lines from 11 larger sources. bundled.json maps 18 complete text originals to the repository. github_blobs.json, sql_sources.tsv and array_sources.tsv give source identities. Repository links may require access. frozen_r19_pages.tsv lists physical reader pages. The input receipt in the local companion ZIP records the separately held r19 paper, audits, roadmap, previous studies and the supplied ER174 PDF. audit_map.tsv updates the relevant roadmap items. SHA256SUMS.txt covers every other archive file.

This is the ER175 study and its checks. No changes were published to GitHub.
