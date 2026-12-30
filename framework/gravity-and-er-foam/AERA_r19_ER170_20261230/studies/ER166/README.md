# aera · ER166

Read aera_ER166_Fabric_Incidence_and_Arrival_History.pdf for the 12-page research note. ER166_decision.md gives the editable derivation.

**Disposition.** The registered contact supplies the common-null comparison. A positive PairGate decision on the actual mixed pair remains unresolved. The full ordered generator can identify a realized transfer with a faithful event binding. The local read and its effect on permission need separate evidence.

## Reproduce

Extract the archive and run the following in ER166 using Python 3.11 or newer with assertions enabled. Only the standard library is needed.

    python -I -B -X utf8 verify.py

Compare stdout with results.txt. The optional GNU integrity check on a clean extraction is

    sha256sum --check SHA256SUMS.txt

The script verifies the source index and reads the Closure, R62 and R47 snapshots in immutable mode. It runs test166.py, which replays the three pinned R07, R09 and R10 Python assertion scripts stored as .py.txt. It checks common neighbors, regular six-vertex links, the four-host grid obstruction, arrival references, partial orders and witness validity in declared models. The additional route labels are synthetic inputs to the append operation. The tests do not construct a physical P1 event.

The optional first argument to verify.py is the root of a materialized xApologies/MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4. With this argument, replay also checks each indexed source, excerpt and database against the materialized originals and prints one additional success line. Only the indexed paths are needed.

## Evidence

- ER166_sources.tsv maps each page to the repository, file, lines, digest and pinned link. ER166_passages.txt contains the cited ranges for larger originals. The other indexed texts are included in full in records and qmo.
- bundled.json and github_blobs.json identify original files and Git blob IDs. sql_sources.tsv lists the three SQLite snapshots in data.
- frozen_r19_pages.tsv identifies selected matching equation locators in the frozen 3,516-page reader. The numbered chapter references use the edition sources at the pin.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- audit_map.tsv carries forward the three-audit crosswalk, restricted to the scope of this increment.
- SHA256SUMS.txt covers every other file in this archive. The standalone PDF is identical to the copy here.

All results are append-only. The frozen paper, prior notes and repository are unchanged.

