# aera · ER187 research checkpoint

[Report](studies/ER187/aera_ER187_Exact_Portal_and_Marked_Departure.pdf) · [Decision](ER187.md) · [Checkpoint](CHECKPOINT.md) · [ER171–187](ER171-187.md) · [Roadmap](../AERA_r19_ER120_20261229/ROADMAP.pdf)

ER187 distinguishes permission for a named portal from a change in the marked departure class. The local P1 realization remains unresolved.

The [index](INDEX.tsv) covers FO01–04 and ER01–187 across fourteen snapshots. The 191 research reports contain 1,952 pages. The [page guide](sources/pages.tsv) locates headings. The [references](sources/repository_links.tsv) include 10,483 PDF links and seven interactive links. The eight-page roadmap is separate. The 17 new studies add 204 pages and [their own source ledger](sources/ER187_sources.tsv). Read the [source qualifications](PROVENANCE.md).

Keep all fourteen snapshot directories as siblings. From this directory, use Python 3.11 or later with PyMuPDF, NumPy, SciPy and SymPy. The second command requires the materialized sources and the frozen r19 reader.

    python -I -B -X utf8 verify.py --replay
    python -I -B -X utf8 verify.py --replay --sources ../../.. --reader ../../aera/reader/aera_r19_Private_Review.pdf

The first command checks the cumulative indexes and replays ER171–187, including the three additional numerical replays. The second extends the replay through earlier cumulative verifiers. The calculations test finite and conditional claims. No physical generator is inferred from their success.
