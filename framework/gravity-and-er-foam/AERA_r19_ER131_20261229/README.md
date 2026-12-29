# aera · ER131 research checkpoint

[Decision](ER131.md) · [Report](studies/ER131/aera_ER131_The_First_Step_and_the_History_at_q.pdf) · [Checkpoint](CHECKPOINT.md) · [ER121–131](ER121-131.md) · [Roadmap](../AERA_r19_ER120_20261229/ROADMAP.pdf)

The central question is whether the registered Genesis contact at P1 can act again and supply a record accepted on the way to v. The quotient establishes a structural change. The active generators and a compatible intermediate record remain undetermined. This work accompanies the frozen r19 manuscript.

## Find a result

The [cumulative index](INDEX.tsv) covers FO01–04 and ER01–131 in twelve snapshots. Combine each row’s snapshot and document fields relative to the parent directory. There are 135 reports and 1,316 report pages. The eight-page roadmap is separate. The [page guide](sources/pages.tsv) gives page headings. The [link table](sources/repository_links.tsv) preserves 5,196 reference occurrences, including seven in the interactive material.

The eleven latest reports add 138 pages and [958 source references](sources/ER131_sources.tsv) across [55 files](sources/source_inventory.tsv). Read the [source qualifications](PROVENANCE.md) and [earlier corrections](../AERA_r19_ER96_20261228/CORRECTIONS.md) alongside the research. Prior instructions for future investigations are historical.

## Verification

Keep all twelve snapshots together. From this directory run the following with Python 3.11 or newer and PyMuPDF. Use a verification environment with NumPy, SciPy and SymPy for the earlier replays.

```sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --replay
```

The first command checks the cumulative reports, pages, links, manifests and inherited index prefixes. The second also runs ER121–131, comparing each output with its archived transcript. Use the following command inside a materialized repository with ROOT set to its absolute path to include earlier verification and both recent sets of source checks.

```sh
python -I -B -X utf8 verify.py --sources "$ROOT" --replay --reader "$ROOT/framework/aera/reader/aera_r19_Private_Review.pdf"
```

For the standalone ER131 comparison only, run `python -B -X utf8 verify.py` from studies/ER131 with assertions enabled. This uses the standard library. Reproduction verifies the stated calculations within their assumptions.
