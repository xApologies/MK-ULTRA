# aera · ER154

Read aera_ER154_Fabric_Incidence_and_Readable_History.pdf for the 12-page research note. ER154_decision.md gives the expanded proofs, exact hypotheses, counterexamples and next decision. This is a standalone research increment continuing the uploaded ER153. It leaves the upstream repository and frozen r19 unchanged.

## Reproduce the checks

Extract the ZIP. From the ER154 directory run the following using Python 3.10 or newer with its standard sqlite3 module and assertions enabled. No network or third-party packages are required.

    python -I -B -X utf8 verify.py

The output should match results.txt. To check hashes of all other package members with GNU coreutils, run

    sha256sum --check SHA256SUMS.txt

To verify excerpts directly against full source files, append the path of a materialized xApologies/MK-ULTRA checkout at revision 075e32a6f5307dc493aa98c09cd217384c6545f4 to the Python command. Only indexed paths are required. This mode adds one success line. It was tested against the cited source files, with the original line endings.

## What the replay does

- geometry153.py uses contact127.py and the two original pinned verifier scripts in records, stored as text, to check the inherited AB and ABCD product graphs.
- incidence154.py compares neighborhood lists, individual edges, observation radii, frame assignments and the additional cover-generation hypothesis. Its local symbols c and d mean b₀ and b₁.
- witness154.py tests all subsets of 14 additional sides, the two-representative criterion and the mirror obstruction.
- seams154.py tests the CRD control, all 256 whole-byte complement fields and all eight interior placements of q. No complement operation is assigned to P1.
- scope154.py tests the minimum scope for an induced record query. It compares all 27 unit subwords to the eight pair logs across every placement. It also checks the inverse from a retained branch trace.
- edgewords154.py enumerates 120 and 5,040 event words, checks the gap formulas and verifies the minimum endpoint inventories.
- merge154.py independently counts linear extensions, including impossible observations and repeated visits. It checks missing and duplicate IDs.
- verify.py checks the source index, original file hashes and four read-only SQLite sources, then runs the replays.

These tests check stated mathematical implications. None assigns an actual History, occupied basin, physical coefficient, admission predicate value or R47 transaction to the P1 contact.

## Evidence map

ER154_sources.tsv indexes 111 page references to 45 source files. The qmo and records folders contain 33 complete originals. bundled.json maps them to their source paths. github_blobs.json lists the 45 Git blob identifiers. ER154_passages.txt preserves 1,152 numbered lines from 12 further r19 and GR QMO API sources. The four additional databases under data are indexed by sql_sources.tsv.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

audit_map.tsv records how this increment affects the prior audit reconciliation. The result advances the first roadmap question only. Pending questions include the actual larger parent and current mixed R34 admissions, followed by the operative History restriction at u.

