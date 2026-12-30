# aera · ER163

Read aera_ER163_One_History_at_P1.pdf for the illustrated report. ER163_decision.md is the editable mathematical derivation.

The inheritance test remains unresolved for a protected P1 execution. The results include a restricted direction theorem, a serial factorization theorem, a conditional geometric separator and a counterexample for closure schedules.

## Replay

Extract the archive, enter ER163 and use Python 3.11 or newer with its standard library and assertions enabled.

    python -I -B -X utf8 verify.py

Compare stdout with results.txt. To verify file integrity using GNU coreutils on a clean extraction, run

    sha256sum --check SHA256SUMS.txt

The replay verifies the source index and archived SQLite records, then executes test163.py. The tests import the included pinned GR QMO modules configuration_lift.py and native_configuration_correspondence.py from qmo. They call the original frame validator, assembly and path transport on synthetic graphs. The tests use exact integers, counts and rational rotations. No probability kernel, physical angle, time step or generator is fitted. The R07 and R10 records in records/ are text references. The geometric reconstruction is independent.

An optional argument to verify.py may be the root of a materialized MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4. This adds a comparison against the complete pinned originals of all referenced excerpts, files and databases. It emits one additional success line. Only the paths in the source indices are needed.

## Evidence and limits

- ER163_sources.tsv maps each report page to the pinned repository links, file hashes and exact line ranges.
- ER163_passages.txt contains the cited lines of larger originals, with original line numbers. The other indexed texts are included in full in records and qmo. See bundled.json and github_blobs.json.
- sql_sources.tsv identifies the three included database snapshots and tables. The replay opens them in immutable mode.
- frozen_r19_pages.tsv gives selected matching equation locators in the frozen 3,516-page reader.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- audit_map.tsv retains the three-audit crosswalk. This increment is limited to the first roadmap task.
- SHA256SUMS.txt covers the other files in this archive. The PDF here matches the standalone report.

ER162 page 8 is clarified on ER163 page 5 using the later GR QMO adoption statement. This is a new research note. The frozen paper, QMO, prior ER deliverables and repository remain unchanged.

