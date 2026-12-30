# aera · ER190 · Parent positions and closure

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER189

[Research note](aera_ER190_Parent_Positions_and_Closure.pdf) · [Editable text](ER190_decision.md) · [Mathematical supplement](ER190_derivations.md) · [Verification results](results.txt)

The full parent records the positions and witnesses it needs. A connector can carry a compatible fragment. In the finite comparison one matched relative order suffices. Access at u and a specific nonfactorized P1 continuation through closure remain unresolved.

## Reading the comparisons

- [ER189_outcomes.tsv](ER189_outcomes.tsv) is a byte-identical copy of the 190 input pairs from ER189. The checker regenerates the pairs from the label constraints.
- [grouped_histories.tsv](grouped_histories.tsv) records 520 ordered groupings. Coordinates are s, t, b₀, b₁. S, T and C denote changes at the first three roles. A vertical bar separates entries in this table. Letters in one entry imply no internal order. The report uses a centered dot for the same separator. Each j column is a one-based position or zero for an absent role. The comparison columns use <, =, > or a dot for no C. A, X, Y and B list resulting changed pairs without indices, with a dash for no change. Each serial refinement is a string of successive single actions.
- [relay_paths.tsv](relay_paths.tsv) is a separate R16 control at the six named anchors. It tests conservative two-edge routes with a returning connector. This comparison permits intermediate changes excluded by the preceding table. It has no physical calibration.

## Reproducing the checks

Run from this extracted directory with Python 3.11 or later, SQLite and assertions enabled. This first command is offline and read-only.

    python -I -B -X utf8 verify.py

For a full comparison with the materialized [repository snapshot](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), supply the checkout path with source line endings preserved.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For a file integrity check using GNU coreutils, run the following command.

    sha256sum --check --quiet SHA256SUMS.txt

The scripts compare the finite cases with regenerated results, check source hashes and examine the specified QMO records. They do not prove the physical interpretation or certify a P1 generator. Use the mathematical supplement for all hypotheses and deductions.

## Provenance

| File | Purpose |
|---|---|
| ER190_sources.tsv and ER190_passages.txt | Report page map to line ranges, Git links, file digests and indexed excerpts |
| qmo and records | Cited originals including source code archived as text |
| data and sql_sources.tsv | Ten QMO databases and source locations |
| bundled.json and github_blobs.json | Source paths and Git blob identifiers |
| test190.py | Enumeration, projection, order, merge and conservative transfer checks |
| verify.py, graph186.py and tile_records186.py | Database and source checks with retained ER186 controls |
| frozen_r19_pages.tsv and audit_map.tsv | Frozen-paper locator guide and carried roadmap scope |
| Receipt in original local ZIP | External baseline, audits and predecessor study receipts |
| SHA256SUMS.txt | Integrity list for this package |

This is the individual ER190 package. The frozen paper, prior studies and audits remain external. No upstream repository or _organize changes were made.
