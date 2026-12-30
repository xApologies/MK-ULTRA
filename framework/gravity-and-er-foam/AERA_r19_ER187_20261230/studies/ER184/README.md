# aera · ER184 · LayerLog and the independent X refresh

[Research note](aera_ER184_LayerLog_and_the_Independent_X_Refresh.pdf) · [Editable text](ER184_decision.md) · [Proofs](ER184_derivations.md) · [Results](results.txt)

30 December 2026 · Following ER183 · Frozen r19 · Roadmap task 1

## Decision

A complete LayerLog preserves the position and witness of a recorded event. Merge all parent events, restrict the witnessed steps, and classify their effects in each local orbit. When an X write leaves no resident effect, an empty resident contribution is compatible with a nonempty X record. Determining the write at u requires the appropriate permitted evidence. The precise P1 action and read remain open.

Page 4 shows the restriction square. Pages 5–7 distinguish the original b₁ and the three kinds of position. Pages 8–11 test local recovery, the R65 and R66 examples, fixed-endpoint rules and closure. The proof supplement gives an explicit comparison with no orbit change or crossing anywhere. Section 4 derives the two tests for filtering the parent History first.

## Reproduction

Extract the archive, open its ER184 directory and use Python 3.10 or newer with the standard library and SQLite. Run without optimization.

    python -I -B -X utf8 verify.py

The optional full-source comparison needs the materialized payloads at the repository-relative paths of revision [075e32a](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). A file pointer alone cannot substitute for its payload.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

Both modes run offline. The database checks use read-only access. The short mode checks complete bundled sources and coverage of the indexed passages. The full mode additionally checks the passage text against the original files, the full file digests and the database copies. To check the archive contents separately with GNU coreutils, run the following in the same directory.

    sha256sum --check --quiet SHA256SUMS.txt

| File | Purpose |
|---|---|
| verify.py | Source checks and six database comparisons |
| layerlog184.py | Merge and local projection, no-crossing comparison, stage test and error cases |
| test184.py | Source examples, restriction and composition checks, position counts and boundary test |
| ER184_sources.tsv | Report page, source locator, exact lines, digest and repository link |
| ER184_passages.txt | Numbered lines for the r19 and GR QMO excerpts |
| qmo and records | Complete cited reference files and test outputs with original wording |
| data and sql_sources.tsv | Six SQLite sources with table names, repository links and digests |
| bundled.json and github_blobs.json | Mapping from archive names to source paths and payload identifiers |
| frozen_r19_pages.tsv | One-based PDF page numbers, including inherited context |
| Prior inputs | The local companion archive holds the external input receipt. |
| SHA256SUMS.txt | Digests of the other files within ER184 |

The finite comparisons test logical implications of specified restrictions. They do not select a Genesis generator or claim two realized P1 alternatives. The original ER183 attachment, frozen paper, roadmap, audits and preceding research archive are referenced by digest. This companion covers ER184 only. Frozen r19 and the upstream repository are unchanged.

