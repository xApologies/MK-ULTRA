# aera · ER197 · Before selection

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER196

[Report](aera_ER197_Before_Selection.pdf) · [Editable text](ER197_decision.md) · [Technical derivations](ER197_derivations.md) · [Verification log](results.txt)

The three cited rules allow declared conditioning. They do not establish that the same P1 candidate supplies both proposed restrictions at u. The positive reconstruction theorems have explicit hypotheses. The report distinguishes a shared proposal, an endpoint family and two original identities surviving one completed event.

## Replay

Extract the ZIP and run from the ER197 folder under Python 3.11 or later with standard SQLite support. No third-party packages, network or previous archive are needed for the offline check.

    python -I -B -X utf8 verify.py

Optionally compare all source files and line extracts against a checkout of [the pinned project revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) with original line endings.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

To compare the files with the internal integrity manifest using GNU coreutils run

    sha256sum --check --quiet SHA256SUMS.txt

## Reading the checks

The slot order is s,t,b₀,b₁. The ABXY order names four edges, with positive directions s→t, b₁→b₀, s→b₁ and t→b₀ when s is higher. Reverse all four directions at opposite starts. In the inherited lower X row b₁ comes first. The upper X read at u uses s first. All finite supports and subsets are diagnostic inputs only.

| File | Contents |
|---|---|
| supports.tsv, same_input.tsv, ordered_contrast.tsv, registration.tsv | Inherited comparison controls. A dash denotes an out-of-range endpoint. |
| proposal_tests.tsv, conditional_charts.tsv | ER196 inputs rederived by inherited.py. |
| aligned.tsv, A_classes.tsv | Same-candidate changes, Boolean tests, and groups at fixed start and proposed A. |
| quotient.tsv | All subsets of distinct endpoints per start and the number saturated under four truncated pair means. |
| pairings.tsv, joins.tsv | All same-start upper X and Y combinations with conservation, A and actual support counts. |
| intervals.tsv | Each of 81 independent edge-domain choices per start. An asterisk allows zero and one. |
| coupled.tsv | Even and odd controls. The suffix gives the held A amount when present. For XY both A and B are zero. |
| mask_census.tsv | All 65,536 subsets of binary supports, grouped by chart histograms at (2,2,3,2). |
| address_maps.tsv, identity_controls.tsv | Incidence permutations and abstract labels through three stages. These do not model P1 dynamics. |
| test197.py, verify.py | Regenerate the table contents in memory and compare with the saved files. Check the pinned source index and native QMO evidence. |

## Provenance

ER197_sources.tsv indexes 103 linked passages across 29 pinned project files. The qmo and records directories contain 18 complete source files. ER197_passages.txt contains numbered passages from the other 11. sql_sources.tsv lists eleven SQLite inputs checked by the replay. The source comparison mode also verifies original file hashes and extracts. The receipt in the original local check ZIP is a historical ledger of external research inputs, including the predecessor and frozen paper. Those external files are unnecessary for the offline check. The frozen page index and audit map retain the project context. The archive contains ER197 and its checks. It does not modify earlier reports, the repository, frozen r19 or _organize.
