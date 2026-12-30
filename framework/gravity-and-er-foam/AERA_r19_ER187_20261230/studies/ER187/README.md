# aera · ER187 · Exact portal and marked departure

[Research note](aera_ER187_Exact_Portal_and_Marked_Departure.pdf) · [Editable text](ER187_decision.md) · [Derivations](ER187_derivations.md) · [Recorded checks](results.txt)

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER186

## Finding

The actual generator presentation can answer the primitive membership question. A complete read of the enabled coarse targets and the current fine state suffices for the eight named R63 edges. Two coarse readings hide direction. A completed parent event extends the retained prefix once. The P1 records reviewed here do not establish a matching generator read at either tile or at u, or a gain or loss of the marked departure through closure.

Pages 2–6 identify sufficient and insufficient observations. Pages 7–9 separate the parent prefix, composition and comparison of arrows. Pages 10–12 give the test for an effect on the next marked class.

## Replay

Run the following commands from this directory with Python 3.11 or later and SQLite. Keep assertions enabled. The second mode requires a materialized [repository source tree](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). Both modes are offline.

    python -I -B -X utf8 verify.py
    python -I -B -X utf8 verify.py /path/to/MK-ULTRA
    sha256sum --check --quiet SHA256SUMS.txt

The last command checks the package manifest with GNU coreutils.

| Files | Purpose |
|---|---|
| decoder187.py | All state and filter pairs, static and sequential reconstruction, source refinements |
| portal187.py | Fine types, coarse classes, History extensions and marked support |
| test186.py, partitions186.py, class186.py, tile_records186.py | Prior finite controls and database tests reused from ER186 |
| verify.py | Source, database and finite replay driver |
| ER187_sources.tsv and ER187_passages.txt | Page references, file digests and numbered extracts |
| qmo, records and data | Whole cited documents, data examples, read-only database payloads and archived code as text |
| sql_sources.tsv, bundled.json and github_blobs.json | Source locations and identifiers |
| frozen_r19_pages.tsv and audit_map.tsv | Baseline page guide and audit scope |
| Prior inputs | The local companion archive holds the external input receipt. |

The actual exercise in the marked-class test uses two abstract classes with two representatives each. It illustrates a general set inclusion proof and assigns no physical multiplicity, filter or coefficient. The full audits, earlier studies and reader are external to the individual ER187 study.

