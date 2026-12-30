# aera · ER155

Read aera_ER155_Bandwidth_and_the_R09_Parent_Read.pdf for the research report and ER155_decision.md for the extended proofs. This is a standalone increment after ER154. The baseline remains frozen.

## Reproduce the calculations

Use Python 3.11 or newer with assertions and standard sqlite3 support. Run from the extracted ER155 directory.

    python -I -B -X utf8 verify.py

Compare stdout to results.txt. No network or third-party libraries are necessary for this study. When available, verify all other members with the GNU command below.

    sha256sum --check SHA256SUMS.txt

Add the path to a materialized xApologies/MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4 as the sole argument after verify.py to compare full source files, all cited lines and database bytes. This adds one success line. Only indexed paths are needed.

- read155.py runs the pinned R09 verifier and checks every original output line. It tests the reference lookup model and the idempotent closure criterion.
- order155.py checks the exact subword inverse with repeated visits, silent and shared symbol assignments, and the two-segment criterion.
- context155.py tests partial contextual comparisons on seven admitted words.
- closure155.py compares stable refinement against a shortest distinguishing suffix search, then tests literal and reduced append.
- frame155.py checks the fixed-frame identities using the group of permutations on three symbols.
- verify.py checks the pinned sources, opens the four databases read-only and runs the study scripts.

The mathematical examples are conditional observation tests. They assign no physical branch, ordered trajectory, numerical coefficient or P1 field.

## Evidence

ER155_sources.tsv indexes 102 linked references on 12 pages. bundled.json maps 30 complete originals. ER155_passages.txt includes 969 indexed lines from 12 additional chapter and API sources. github_blobs.json tracks the Git identifiers. sql_sources.tsv records four additional databases. The SQL and written equation numbers are cross-referenced in the decision.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

audit_map.tsv preserves the roadmap and scope of earlier audit findings. This study makes no new claim of empirical or ultraviolet completion.
