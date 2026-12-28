# aera · ER83–90 · Gravity and ER foam

Read the [checkpoint](CHECKPOINT.md), [register](ER83-90.md) and [ER90 derivation](ER90.md). This work extends the research archive alongside the frozen r19 manuscript. The [index](INDEX.tsv) and [page guide](sources/pages.tsv) resolve document paths from the common snapshot parent. The [new sources](sources/ER90_sources.tsv) preserve both original commits and the [cumulative link table](sources/repository_links.tsv) keeps each occurrence in order.

## Replay the evidence

Use Python 3.11 or later with assertions, PyMuPDF, NumPy and SciPy with HiGHS. Run from this directory. Keep logs and temporary files outside the snapshots.

    python -I -B -X utf8 verify.py --new-only
    python -I -B -X utf8 verify.py --full
    python -I -B -X utf8 checks/aera_ER90_verify.py --case examples/alternate.json

The second command needs the eight earlier sibling snapshots. To include the inherited Figure 6.8 comparison, append --reader followed by the path to the matching materialized r19 reader. Full replay checks 19 further generated cases, three ER45 topology comparisons and three floating-point diagnostics. Numerical checks illustrate the analysis and do not establish the theorems.

## Use the cone test

The four JSON examples are synthetic. To test real input supply a symmetric 4 by 4 cone matrix in the order step phase, return phases 1, 2 and 3. Supply rational values as quoted fractions or integers. Use the per-step time coordinate, converting from four-step cycle phase before forming the matrix. The optional step_squared is an independently established GraphSpeed squared. No empirical tolerance is assumed. An input outside the supported signature or block convention needs a different treatment.

A leading_match only reports equality of scalar quadratic forms under these hypotheses. Mode admission, the physical clock, tensor generation and nonzero radiative response must be established independently. The .gitattributes entry preserves exact bytes.
