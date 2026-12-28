# aera · Research through ER70

[Checkpoint](CHECKPOINT.md) · [ER66–70](ER66-70.md) · [Derivation](ER70.md) · [12-page ER70 note](notes/aera_ER70_Shell_Loading.pdf)

What does the inherited record say about a trial stretch? When a smooth incoming patch carries the curvature data of (32.338), three labelled plane norms suffice to determine one signed curvature contribution under a stated material variation. A competing chirality contribution can reverse it. No final shell, fitted physical coupling or atomic profile enters this result.

## Follow the evidence

The [cumulative index](INDEX.tsv) covers FO01–04 and ER01–70 in 74 reports across 564 pages. Resolve the snapshot column from the parent directory, then use the document column. Five previous snapshots remain byte-for-byte intact. Browse [page headings](sources/pages.tsv), [all 1,428 source occurrences](sources/repository_links.tsv), [the 172 occurrences in ER66–70](sources/ER70_sources.tsv) and [five machine-readable records](records.json).

## Reproduce

From this directory use Python 3.11 or newer with PyMuPDF. Full replay also uses SciPy with HiGHS, NumPy and the Python dependencies of the preceding snapshots. Use an isolated environment with assertions enabled.

    python -I -B -X utf8 verify.py --new-only
    python -I -B -X utf8 verify.py --full
    python -I -B -X utf8 verify.py --full --reader ../../aera/reader/aera_r19_Private_Review.pdf

The third command adds the optional historical comparison and requires the matching materialized reader. The second command traverses the archived controls without that external comparison. The first checks only ER66–70 and the inherited index prefixes. Original notes and checkers from ER66–69 are retained. The new checker's cases and limitations are documented in [ER70](ER70.md). [Checksums](SHA256SUMS.txt) cover all other files here.

These are follow-up research records. The r19 manuscript, notation registry, GR/QMO and pagination are unchanged. No physical loading law, propagation rate or quantum gravity closure follows solely from these checks.
