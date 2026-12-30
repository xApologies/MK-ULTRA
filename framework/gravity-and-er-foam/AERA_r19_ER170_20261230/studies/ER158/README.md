# aera · ER158

Read aera_ER158_The_Marked_Frame_and_P1_Transfer.pdf for the research note. ER158_decision.md contains the proof and its scope in editable form.

**Study.** One-factor inverse and cancellation under repeated frame actions at u.

**Disposition.** The pure frame mechanism cannot change transport between unmarked endpoints. The wider realization at P1 remains unresolved.

## Reproduce

Use Python 3.11 or newer with its standard library and assertions enabled. Extract the archive and run the following in ER158.

    python -I -B -X utf8 verify.py

Compare stdout with results.txt. The script uses the local source index, reads the supplied databases in immutable mode and runs test158.py. The finite cases are mathematical controls. They supply no physical parameters or P1 instance. The included QMO files are source records, separate from the new derivation.

From the same directory the optional GNU file check is

    sha256sum --check SHA256SUMS.txt

An optional argument to verify.py can name the root of a materialized xApologies/MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4. With that argument, the check also compares every referenced original, database and excerpt against that checkout and adds one success line. Only indexed paths are needed. The package was checked against materialized pinned sources.

## Evidence

- ER158_sources.tsv gives the PDF page, exact repository file, inclusive line numbers, full source digest and link.
- ER158_passages.txt retains the cited lines of larger files. Original line numbers include blank lines.
- bundled.json maps included complete texts and records to repository paths. github_blobs.json lists Git object identifiers for cited text.
- sql_sources.tsv identifies the original SQLite databases in data and the tables tested. SQL equation IDs are local to the database.
- frozen_r19_pages.tsv gives selected matching page locators in the 3,516-page paper. The PDF source links refer to its edition files.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- audit_map.tsv carries the existing three-audit crosswalk forward. This increment tests a local question in roadmap priority 1. It adds no new judgment on other priorities.

This study is append-only. Frozen r19, the QMO, earlier results and the remote repository remain unchanged.
