# aera · ER153

Start with aera_ER153_Block_Gluing_and_Ordered_Profiles.pdf. ER153_decision.md contains the full proofs and qualifications. This is a standalone research increment following ER152. It changes neither the upstream repository nor frozen r19.

## Replay

In the extracted ER153 directory run the command below with Python 3, its standard sqlite3 module and assertions enabled. No network access or third-party packages are needed.

    python -I -B -X utf8 verify.py

Compare the output with results.txt. Where available, this command checks the integrity of every other file in the package.

    sha256sum --check SHA256SUMS.txt

To check the entire cited files, append a materialized source root to the Python command as its sole additional argument. Use xApologies/MK-ULTRA revision 075e32a6f5307dc493aa98c09cd217384c6545f4. Only the indexed paths with their complete contents are required. This mode emits one extra success line and validates all excerpt lines against the complete chapter and API files.

## What the tests establish

- geometry153.py uses contact127.py and the pinned R07 and R10 records to reconstruct the two-host and four-host graphs and check the two missing square corners.
- descent153.py checks the footprint of the extended block, the minimum extra addresses in the fixed placement, the opposite-face incidences and geometric observations at radii one through three.
- block153.py tests all eight interior placements, both parities, the graph restriction counts and the consequences of an optional pointwise profile requirement across a lower plane.
- order153.py checks all four-arm orders on the full cover, including every pair and triple restriction.
- word153.py compares the minimal chart family with the full set of local comparisons after adding a distinct occurrence at u. Digits 0 and 1 in the log for this script denote the b₀ and b₁ event slots.
- link153.py adds v and checks all 4,096 orientations against 720 possible words.
- witness153.py gives explicit finite symbolic parents. It tests the difference between separate induced graphs and a complete record of the union, checks opposite-face failures and distinguishes local data from a hidden higher-order record.

The symbolic edge fields are placeholders for the exact structure being compared. They are not evidence of an active edge or an observed trajectory. No test sets a basin value, operative coefficient or physical chronology at P1.

## Provenance and scope

ER153_sources.tsv indexes 103 linked report references to 42 pinned files. The qmo and records folders contain 30 complete originals. The original R07 and R10 scripts are stored as text and executed by the geometry replay. bundled.json and github_blobs.json map the full files and source hashes. ER153_passages.txt preserves 1,170 indexed lines from 12 additional chapter and API files.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

audit_map.tsv states the limited scope of this increment. The geometry tests are conditional on the ER152 framing. Graph recovery and History tests have separate explicit hypotheses. The proposed larger parent, operative mixed R34 relation records and the binding of a read at u are unresolved in the actual P1 registration.
