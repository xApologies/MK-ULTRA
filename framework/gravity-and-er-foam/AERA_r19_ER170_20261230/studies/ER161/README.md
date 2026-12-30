# aera · ER161

Read aera_ER161_The_P1_Response_Test.pdf for the research note. ER161_decision.md contains the proof and its scope in editable form.

**Study.** A restricted obstruction, a simultaneous affinity opening and a gauge-invariant mismatch test.

**Disposition.** The History-to-input change or a different admitted joint operation at P1 remains unproved. Stop before ER162.

## Reproduce

Use Python 3.11 or newer with its standard library and assertions enabled. Extract the archive and run the following in ER161.

    python -I -B -X utf8 verify.py

Compare stdout with results.txt. The script uses the local source index, reads the supplied databases in immutable mode and runs test161.py. The finite cases are mathematical controls. They supply no physical parameters or P1 instance. The included QMO files are source records, separate from the new derivation.

From the same directory the optional GNU file check is

    sha256sum --check SHA256SUMS.txt

An optional argument to verify.py can name the root of a materialized xApologies/MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4. With that argument, the check also compares every referenced original, database and excerpt against that checkout and adds one success line. Only indexed paths are needed. The package was checked against materialized pinned sources.

## Evidence

- ER161_sources.tsv gives the PDF page, exact repository file, inclusive line numbers, full source digest and link.
- ER161_passages.txt retains the cited lines of larger files. Original line numbers include blank lines.
- bundled.json maps included complete texts and records to repository paths. github_blobs.json lists Git object identifiers for cited text.
- sql_sources.tsv identifies the original SQLite databases in data and the tables tested. SQL equation IDs are local to the database.
- frozen_r19_pages.tsv gives selected matching page locators in the 3,516-page paper. The PDF source links refer to its edition files.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- audit_map.tsv carries the existing three-audit crosswalk forward. This increment tests a local question in roadmap priority 1. It adds no new judgment on other priorities.

This study is append-only. Frozen r19, the QMO, earlier results and the remote repository remain unchanged.
