# aera · ER71–75 · Fixed attachments and internal transport

Can the event list grow while relative orientation stays fixed? Yes, in the admitted retained-frame family. The [ER75 illustrated derivation](notes/aera_ER75_Fixed_Attachments.pdf) proves the exact comparison and tests both ends of a bridge. See the [text version and controls](ER75.md), [research register](ER71-75.md) and [decision checkpoint](CHECKPOINT.md).

## Follow the records

The [index](INDEX.tsv) covers FO01–04 and ER01–75 in 79 reports and 624 pages. Resolve snapshot/document relative to the parent of this folder. The six previous snapshots retain their original files. See the [page guide](sources/pages.tsv), [1,648 cumulative source occurrences](sources/repository_links.tsv), [220 new source occurrences](sources/ER75_sources.tsv) and [five records](records.json). The 220 occurrences comprise 163 distinct linked spans across 23 commit and path pairs. Historical links retain their original commits.

## Replay

Run from this folder with Python 3.11 or newer, assertions enabled and PyMuPDF installed. The cumulative checks also use NumPy, SciPy including HiGHS and the earlier snapshots' dependencies. The ER75 checker uses the standard library alone.

    python -I -B -X utf8 checks/aera_ER75_verify.py
    python -I -B -X utf8 checks/aera_ER75_verify.py --case examples/anchored_return.json
    python -I -B -X utf8 verify.py --new-only
    python -I -B -X utf8 verify.py --full
    python -I -B -X utf8 verify.py --full --reader ../../aera/reader/aera_r19_Private_Review.pdf

New-only checks the five new reports, their controls, five stored schedules and the preserved index prefixes. Full mode adds the earlier six snapshots, the ER45 basis checks and thirteen generated example round trips. The reader option adds a historical Figure 6.8 comparison with the matching materialized reader. [Checksums](SHA256SUMS.txt) cover every other file in this folder.

These research records preserve the r19 freeze. No revision to the manuscript, QMO, notation, protected source questions or pagination is implied. The finite examples exercise the algebra and carry no claim of physical calibration.
