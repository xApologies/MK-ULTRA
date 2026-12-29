# aera · Research through ER120

Read the [checkpoint](CHECKPOINT.md), [ER120 paper](studies/ER120/aera_ER120_Sites_Organization_and_T4.pdf) and [decision for ER121](ER120.md). The [ER97–120 register](ER97-120.md) gives each result and links its calculation. The [roadmap](ROADMAP.pdf) follows ER98. The [ER96 corrections](../AERA_r19_ER96_20261228/CORRECTIONS.md) remain in force. The frozen r19 edition is unchanged.

## Finding a study

The [cumulative index](INDEX.tsv) covers FO01–FO04 and ER01–ER120. Resolve each document under its named snapshot, starting from the parent of this folder. The [page guide](sources/pages.tsv) has 1,178 entries. The [citation ledger](sources/repository_links.tsv) has 4,238 rows, including seven HTML references. The eight roadmap pages and [their 67 references](studies/ER98/roadmap/Roadmap_sources.tsv) are separate. See [source coverage and exceptions](PROVENANCE.md) before comparing releases.

## Verification

Use Python 3.11 or later with PyMuPDF, NumPy and SymPy for the new studies. Use SciPy for the older numerical checks as well. Keep assertions on. From this directory with all eleven snapshots present, run the following.

```sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --replay
```

The first command checks the new manifests, original index prefixes, report digests, page sequence and citation ledgers, including the roadmap. The second also replays ER97–120 and compares the output with every recorded result. It executes the supplied verification programs. Individual study instructions remain with each report.

From a checkout of the reviewed revision with the original Git LFS payloads materialized, also run the following.

```sh
python -I -B -X utf8 verify.py --sources ../../.. --reader ../../aera/reader/aera_r19_Private_Review.pdf
```

This checks the 196 distinct referenced source files for the new studies and auxiliary evidence. It also invokes ER96's full earlier replay with the frozen reader. The calculations check specified models. Passing them does not establish a physical ER realization.
