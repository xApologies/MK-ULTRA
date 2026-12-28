# aera · Research through ER96

Begin with the [corrections](CORRECTIONS.md) and [checkpoint](CHECKPOINT.md). The [new register](ER91-96.md) links six preserved reports and their checks. The [index](INDEX.tsv) resolves each document under its named snapshot. Only the new six reports live in this snapshot. The [page guide](sources/pages.tsv) and [link table](sources/repository_links.tsv) preserve the earlier prefixes. The [new source table](sources/ER96_sources.tsv) gives original pins and source digests. ER91 cites the ER82 revision. ER92–96 cite the ER90 revision. The stored results are conditional mathematical research.

Use Python 3.11 or newer with assertions enabled and PyMuPDF. Run from this folder alongside the preserved snapshots. NumPy and SciPy are needed for earlier numerical checks. The second command expects the materialized r19 PDF and full source history.

    python -I -B -X utf8 verify.py
    python -I -B -X utf8 verify.py --full --reader "<absolute r19 PDF path>" --git-root "<git root>"

The first command checks six report scripts, the ER90 domain front end and the rank and ring regressions. The second also checks the older series and pinned GitHub path and line availability. The single external ER57 citation is retained without independent validation. A passing test gives no physical channel measurement.
