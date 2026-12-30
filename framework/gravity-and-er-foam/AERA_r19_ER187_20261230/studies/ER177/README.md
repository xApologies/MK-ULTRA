# aera · ER177 · Ordered profiles and coordinated updates

[Research note](aera_ER177_Ordered_Profiles_and_Coordinated_Updates.pdf) · [Editable text](ER177_decision.md) · [Finite comparisons](comparisons.tsv) · [Verification results](results.txt)

## Finding

The native Resolution network attaches records to relations. If A, X and Y are available, their lower profiles belong to different occurrences. Overlap consistency can still coordinate a single change of s. Equating all three ordered pairs is an extra condition. Equating only their downstream colors is another possible condition. Neither follows from sharing the marked address.

A change of the s argument refreshes the mixed row touching b₁ if X is admitted. It can leave both B basin labels fixed. To claim preservation of both occupants requires the same operation to carry both identity witnesses, preserve the protected restrictions and survive actual closure. This remains unresolved on the registered P1 data.

The PDF supplied for ER176 is recorded in the input receipt in the local companion ZIP. Its extracted text agrees with the prior working study. This archive is specific to ER177 and leaves frozen r19 and the repository unchanged.

## How to read the calculations

- Pages 2–4 separate the one-null registration from the larger conditional chart family. The comparison uses ER153’s upper role convention. Reversing the displayed X argument order does not reverse its original event or discard the native role order.
- Page 5 works over the full product of lower basin labels. Only repeated endpoint values are being identified. Actual domains may be smaller and richer observations may distinguish additional cases.
- Pages 6–10 test an extra readout constraint with the archived R61 ordinal convention. The numbers 1 to 6 are used in that test only. No sector width, rate, energy, physical threshold or preferred transition is inferred. The calculated counts are neither probabilities nor simulations of P1.
- Page 11 distinguishes the B slots in the parent from the mixed relations that touch them. Page 12 derives the only different s value in a two-member set. Neither the demand for change nor the availability of its realization was assumed to be native.
- The larger parent, access to realized basin inputs on A, the chart-to-u readout and a common pre-departure view need independent witnesses. The number of admissible physical operations is unknown.

## Reading comparisons.tsv

The file contains all ordered comparisons in the three-chart common-color diagnostic for which s changes to a cyclic neighbor, t stays fixed or changes to a cyclic neighbor and both B labels stay fixed. The values are the archived ordinal test labels. Each row describes two compatible endpoint assignments. No intervening path is presumed.

| Column | Meaning |
|---|---|
| s, t, b0, b1 | Initial four lower labels a, b, c, d |
| s_new, t_new | Final A labels, with the original c, d retained |
| u_read, u_new | Common conditional color at u before and after |
| changed_lower | s for a change at s alone, st for a change of both A roles |
| delta_weight | Change in the sum over the ten distinct filled positions under the page 9 assumptions |

There are 60 s-only rows, 50 joint rows with unchanged u color and 50 joint rows with changed u color. All 160 are comparisons of projected labels. A two-coordinate change at A is outside the four single-coordinate primitive directions. It needs an independently admitted path. The extra charts on page 8 are separate tests.

## Reproduction

Extract the ZIP, enter ER177 and run the following with Python 3.11 or newer, SQLite enabled and assertions on. Python 3.12.16 was used for the packaged run. No additional Python packages are needed.

    python -I -B -X utf8 verify.py

For complete byte and excerpt comparisons, supply the root of a materialized checkout of xApologies/MK-ULTRA at 075e32a6f5307dc493aa98c09cd217384c6545f4.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The offline mode verifies original bundled file hashes, the reference ranges and coverage, four read-only databases, the registered contact and all finite checks. Full mode also checks the 721 indexed lines against the original files. Both modes were tested after extraction.

## Verification files

| File | Checks |
|---|---|
| test177.py | Registered and optional cubes, common observations, the chart extensions, the conditional involution, the two-identity logic test, block thresholds and the comparison table |
| overlap177.py | Connected components for shared reads, local update functions and unconstrained versus strict projected comparisons |
| ordered177.py | Exact lower-role matching, candidate crossings and the proof by parity for the 50 visible changes |
| cuts177.py | Independent counts for the three domains, permissible intermediate labels under each condition and all idempotent self-maps on a two-member set |
| readout177.py | Direct and grouped byte reads, the 22-row test graph and incident changes |

The two-identity test uses distinguishable placeholders for n and m. It verifies that matching each restriction and retaining distinct identities still allows a swap unless the original roles are checked. It does not supply actual witnesses.

## Provenance

ER177_sources.tsv indexes 105 linked ranges. ER177_passages.txt contains line-numbered excerpts from 12 larger texts. bundled.json identifies 19 complete text and JSON originals. github_blobs.json and sql_sources.tsv record source identities. The four SQLite sources cover Closure, R62, R47 and the Resolution Operator. The 35 repository payloads were checked against the publication manifest. frozen_r19_pages.tsv gives physical PDF page locators. the input receipt in the local companion ZIP identifies the separate roadmap, audits, paper and prior studies. audit_map.tsv updates M2 and M7 while carrying other entries forward. SHA256SUMS.txt covers every other file in the archive.
