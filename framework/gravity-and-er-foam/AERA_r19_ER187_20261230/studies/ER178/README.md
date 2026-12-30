# aera · ER178 · Overlap access and X retention

[Research note](aera_ER178_Overlap_Access_and_X_Retention.pdf) · [Editable text](ER178_decision.md) · [Trace groups](traces.tsv) · [Verification results](results.txt)

## Decision

The shared s–u face can carry an ordered s argument when a suitable relation and its use at u are authorized. The other endpoint of X lies outside this face. A current parent read or a sufficiently complete and synchronized pair of local histories could supply more. The registered P1 contact alone fails to establish the mixed chart, these reads or the actual transport.

A successful gluing witness for the actual updated family excludes a stale X row to the extent that the declared comparison protects the changed field. The original occupant at b₁ needs its own identity chain. Status under (31.32) remains UNRESOLVED. The archived R61 color calculation is conditional and supplies no new physical law. No data were fitted, no generator was chosen and no coefficient was added.

This package continues ER177. It leaves the frozen r19 baseline and repository unchanged.

## Where to look

| Pages | Result | Scope |
|---|---|---|
| 1–3 | A and X share s and u in the larger grid. B and X share b₁. | The registered product graph alone contains neither proposed mixed square. Grid overlap gives possible support. |
| 4 | Joining aligned local event lists covers endpoint-triggered X updates. | Require both relations, readable role changes, common event identities and order. Reconstruction of a complete X row also needs the initial row and each effect. |
| 5–7 | One overlap reading and a history of readings give different information. | Conditional three-chart R61 toy comparison only. An earlier and a current read can inform a later decision. |
| 8 | Every common function of B and X pairs separately factors through d on the 121 assignments. | Additional inputs such as authorized identity, transaction origin or History may distinguish more. The A-only branch is separate. |
| 9–11 | Local recovery, strict idempotent closure and witness transport answer different questions. | The actual closed realization, its recovery and an independent B receiver remain to be identified. |
| 12 | The pre-departure check, the completed append and the next decision have different input records. | ER179 asks whether a native common transaction order covers the required X effects. |

## Reproduce the checks

Extract the ZIP, enter ER178 and run with Python 3.11 or newer including SQLite. Use the standard library with assertions enabled. The packaged checks ran on Python 3.12.

    python -I -B -X utf8 verify.py

For byte comparisons against the materialized source files, pass the root of xApologies/MK-ULTRA revision 075e32a6f5307dc493aa98c09cd217384c6545f4 containing the indexed paths.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The offline run checks the bundled originals, four SQLite files in read-only mode, the reference index, the registered Fusion contact and the finite comparisons. The second mode adds original Git blob, SHA-256 and excerpt comparisons. Both modes were run after extraction. The checks test the stated deductions and source entries. They do not establish an active P1 operation.

## Reading the finite tests

- **event178.py** considers all 2,801 words of length zero through four over the seven nonempty subsets of s, b₁ and u. Each subset describes the affected roles of one event. Restrict each event to the two local rows. Read the s changes on one side and b₁ changes on the other. Use an index in the common word solely to test the hypothesis of aligned transactions. The check reconstructs the exact ordered list of affected endpoints. Among those words, 2,020 contain a joint s and b₁ change. Summing the two list lengths then overcounts. The projection that loses alignment identifies opposite orders and the joint event in the explicit example. This tests endpoint coverage only. Separate relationship effects and the identity action require their own evidence.
- **views178.py** enumerates all 1,296 lower label assignments, filters 121 with a common toy read and tests six views. A direction means the unique changed s label if other labels stay fixed. A blocked result means that no such label satisfies this comparison. Neither verdict is a Bandwidth decision.
- **test178.py** checks the contact geometry, remainders, fixed-partner History theorem, repeatable ambiguity, comparisons, common observations on B and X, and abstract closure tests. It invokes the two modules above. The six schematic states combine three local versions with two possible witness classes. There are 46,656 self-maps. Exactly 1,057 are idempotent. The independent receiver test uses distinct placeholders for the two B occupants.
- **verify.py** checks the inputs and runs all three modules. The source databases are indexed in sql_sources.tsv. Their entries distinguish structural closure, toy comparisons and unrealized operations.

### Tables

**comparisons.tsv** reproduces ER177’s 160 ordered comparisons. The labels a,b,c,d correspond to s,t,b₀,b₁. Both B labels stay fixed. A cyclic neighbor change at s is required. The t label may stay fixed or change to a neighbor. The columns u_read and u_new give the common toy colors. The final column carries the earlier sum difference over the ten fills under ER177’s upper-color convention. It plays no part in the inference rule.

**traces.tsv** groups those comparisons by their observed s and u values before and after the completed comparison. For each group, b1_fixed gives the unique label d under the fixed-partner assumption. The next three columns count all comparisons, those changing s alone and those changing both s and t. The final column lists all possible answers for the next s-only test. A single up or down is a common changed target. A single none means every current state blocks the comparison. Two entries indicate ambiguity. These are counts of observation groups, with no probability measure attached.

### Source trail

ER178_sources.tsv maps 110 linked ranges to report pages. ER178_passages.txt gives 920 indexed lines from 11 larger sources. bundled.json maps the 20 complete text and JSON originals. github_blobs.json and sql_sources.tsv identify the pinned inputs. The 35 repository files were checked against the publication manifest. frozen_r19_pages.tsv lists reader page numbers. the input receipt in the local companion ZIP gives the external paper, roadmap, audits and earlier-study fingerprints. audit_map.tsv updates M2 and M7. SHA256SUMS.txt covers all other packaged files.
