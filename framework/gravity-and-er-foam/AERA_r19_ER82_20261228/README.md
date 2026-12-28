# aera · ER76–82 · Gravity and ER foam

Read the [checkpoint](CHECKPOINT.md) for the main results or use the [register](ER76-82.md) for the illustrated notes and code. These records are conditional research alongside frozen r19. No claims or source definitions in r19 have been changed.

The [index](INDEX.tsv) and [page guide](sources/pages.tsv) resolve each document relative to its named snapshot under the common parent. The [cumulative link table](sources/repository_links.tsv) retains every occurrence in original order, including repeats. The [new source table](sources/ER82_sources.tsv) records the exact path, span, pin and payload SHA-256 for each new link. The [metadata](records.json) binds each note and script. SHA256SUMS.txt covers the remaining files, including hidden .gitattributes.

## Replay

From this directory, use Python 3.11 or newer with assertions enabled. The report check uses PyMuPDF. The complete inherited replay also uses NumPy and SciPy with HiGHS. Keep temporary inputs and logs outside the snapshots. Run the following commands in order.

    python -I -B -X utf8 verify.py --new-only
    python -I -B -X utf8 verify.py --full
    python -I -B -X utf8 checks/aera_ER82_verify.py --case examples/shared.json
    python -I -B -X utf8 checks/aera_ER82_verify.py --case examples/independent.json

The full run needs the seven prior snapshots as siblings. Add --reader followed by the matching r19 PDF path to include the historical Figure 6.8 comparison. The PDF is external. The full run checks the ER45 basis on ER76, ER77, ER78 and ER82, the ER78 exhaustive finite search and 18 extra generated cases in addition to the four saved ER82 cases.

## Interpreting the matrix input

Set blocks to a list of nonempty matrices with a common column count. Columns must use the same admitted variation basis in the same order. Each block contains one labelled output's measurements. Use integers or quoted rational numbers. Supply predecessor as the retained-data matrix if known. Use common_output only when the row meanings and units coincide. The isolated dimensions, witnesses and summed rank concern those supplied maps. A test case cannot establish the availability of a physical variation.

[Independent](examples/independent.json) · [Shared](examples/shared.json) · [Coupled](examples/coupled.json) · [Partial retention](examples/partial.json)
