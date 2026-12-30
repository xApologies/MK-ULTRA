# aera · ER200 research checkpoint

[Report](studies/ER200/aera_ER200_The_Next_Ordered_Values.pdf) · [Decision](ER200.md) · [Checkpoint](CHECKPOINT.md) · [ER188–200](ER188-200.md) · [Roadmap](../AERA_r19_ER120_20261229/ROADMAP.pdf)

ER200 tests whether the marked occurrence can read each proposed continuation before selection. Keeping the ordered responses separate can recover signed transfer under explicit hypotheses. The native authorization and the paired witness chain remain open.

The [index](INDEX.tsv) covers FO01–04 and ER01–200 across fifteen snapshots. The 204 reports have 2,108 pages. The [page guide](sources/pages.tsv) locates headings. The [references](sources/repository_links.tsv) cover 11,882 PDF link occurrences and seven interactive links. The eight-page roadmap is separate. The thirteen new reports add 156 pages and [1,399 references](sources/ER200_sources.tsv). See [source qualifications](PROVENANCE.md).

Keep the fifteen snapshot directories as siblings. From this directory use Python 3.11 or later with PyMuPDF, NumPy, SciPy and SymPy. The first command checks the cumulative index and replays the new studies. The second compares source material and invokes earlier cumulative verifiers with the frozen reader from the repository.

    python -I -B -X utf8 verify.py --replay
    python -I -B -X utf8 verify.py --replay --sources ../../.. --reader ../../aera/reader/aera_r19_Private_Review.pdf

The calculations test conditional claims. No physical permission follows from successful replay.
