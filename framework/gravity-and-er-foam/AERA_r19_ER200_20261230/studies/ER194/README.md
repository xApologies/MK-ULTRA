# aera · ER194 · Parent generators and mixed transfers

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER193

[Research note](aera_ER194_Parent_Generators_and_Mixed_Transfers.pdf) · [Editable text](ER194_decision.md) · [Proofs](ER194_derivations.md) · [Verification results](results.txt)

An active incident relation must update. This leaves open whether it acts independently. If every shared step conserves the four-slot sum and changes at most one slot per row, two diagonal sums are invariant. This excludes both isolated mixed endpoints for any finite sequence under those hypotheses. The examined P1 records do not establish that those restrictions apply together or decide the actual History test in an enlarged parent.

## Reproduction

Extract the ZIP and run from the ER194 directory with Python 3.11 or later, SQLite and assertions enabled. The offline checks use the standard library and the included files.

    python -I -B -X utf8 verify.py

With a checkout of the [pinned repository revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) and original line endings, the optional second command also compares the full texts and numbered excerpts.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For an integrity check with GNU coreutils, run the following command.

    sha256sum --check --quiet SHA256SUMS.txt

## Reading the tables

Slot order is s, t, b₀, b₁. Row order in ER194 is A, B, X, Y with ordered pairs (s,t), (b₀,b₁), (b₁,s), (b₀,t). In the inherited supports.tsv the refreshed column and the printed distance columns retain ER193 order A, Y, B, X. The verifier reads the distance columns by name. H is the higher of s and b₀, L is the other. ER193 flow columns are H→t, t→L, H→b₁, b₁→L in that order. A dash denotes an unavailable comparison, an out-of-range endpoint or an absent compatible grouping, as appropriate.

| File | Content |
|---|---|
| corners.tsv | Inherited comparison. The 30 rows with balance_holds equal to one supply the starts. |
| supports.tsv | All 480 inherited forward supports. The 368 entries with named equal to one stay within levels 1 through 6. |
| registration.tsv | Common side neighbors of the four lower pairs in the complementary bytes glued only at q. |
| same_input.tsv | J is the balanced endpoint, C the connector exchange. X and Y are separate proposed mixed changes evaluated at the same start. |
| two_crossings.tsv | The two shortest orders per in-range isolated mixed proposal and each intermediate sum defect. |
| reachability.tsv | Component and distance summaries for four sets of row limits, with and without cyclic seam changes. |
| mixed_distances.tsv | All 400 shortest-distance queries for the 50 in-range mixed targets across eight graphs. |
| endpoint_audit.tsv | Minimum steps for each of the 368 named support records under all four row limits without wraps. |
| projection_domains.tsv | Visible pairs grouped by capacity verdict on the full comparison cube. The mixed column counts groups where the same visible input both passes and fails across different parents. |
| word_order.tsv | All 16 local ordering choices for the two-leg example. Conserved positions are stage indices in slot order starting at zero. |
| independent_masks.tsv | Four entries per seed mask give first slot up, first down, second up, second down. The donor column gives the orientation by naming the high endpoint of J. Boolean products are evaluated before bounds and other gates. |

## Sources and scope

- ER194_sources.tsv gives all 100 page references. ER194_passages.txt includes numbered excerpts for the ten longer sources. The qmo and records directories contain 24 source originals. bundled.json and github_blobs.json record paths and identifiers.
- sql_sources.tsv identifies ten databases. verify.py, graph186.py and tile_records186.py check source records and inherited comparisons. test194.py reconstructs the new tables and checks the conditional results. The two inherited tables are retained unchanged.
- The tests examine finite label changes, logical permissions under stated assumptions and source fidelity. They do not generate a P1 Bandwidth filter or physical transfer. No parameter is fitted.
- frozen_r19_pages.tsv is a locator guide with inherited entries. audit_map.tsv carries forward the roadmap and marks ER194's limited contribution. The external receipt in the original local check ZIP refers to external predecessor files. SHA256SUMS.txt applies to this archive.
- This individual study leaves the frozen paper, previous reports, repository and _organize unchanged.
