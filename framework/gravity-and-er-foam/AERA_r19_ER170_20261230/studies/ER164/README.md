# aera · ER164

Read aera_ER164_Arrival_and_Departure_at_u.pdf for the 12-page research note. ER164_decision.md gives the editable derivation.

**Disposition.** No protected native passage has been established at P1. The amount, origin, triangle and continuity calculations hold in their specified domains. The frame controls validate a conditional comparison on supplied links. No new physical input is assigned.

## Reproduce

Extract the archive and run the following in ER164 using Python 3.11 or newer with assertions enabled. Only the standard library is needed.

    python -I -B -X utf8 verify.py

Compare stdout with results.txt. The optional GNU integrity check on a clean extraction is

    sha256sum --check SHA256SUMS.txt

The script verifies the source index and reads the Closure, R62 and R47 snapshots in immutable mode. It runs test164.py and imports the two included GR QMO modules native_configuration_correspondence.py and configuration_lift.py. These original modules are used for synthetic configurations only. The tests do not assign an actual kernel to P1.

The optional first argument to verify.py is the root of a materialized xApologies/MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4. With this argument, replay also checks each indexed source, excerpt and database against the materialized originals and prints one additional success line. Only the indexed paths are needed.

## Evidence

- ER164_sources.tsv maps each page to the repository, file, lines, digest and pinned link. ER164_passages.txt contains the cited ranges for larger originals. The other indexed texts are included in full in records and qmo.
- bundled.json and github_blobs.json identify original files and Git blob IDs. sql_sources.tsv lists the three SQLite snapshots in data.
- frozen_r19_pages.tsv identifies selected matching equation locators in the frozen 3,516-page reader. The numbered chapter references use the edition sources at the pin.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- audit_map.tsv carries forward the three-audit crosswalk, restricted to the scope of this increment.
- SHA256SUMS.txt covers every other file in this archive. The standalone PDF is identical to the copy here.

All results are append-only. The frozen paper, prior notes and repository are unchanged.

