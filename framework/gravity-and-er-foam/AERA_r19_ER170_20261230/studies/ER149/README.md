# aera · ER149

Start with aera_ER149_Parent_Selection_at_the_Shared_Null.pdf. The longer argument and the next question are in ER149_decision.md. This standalone supplement continues ER148. It contains no repository patch and makes no change to frozen r19.

## Reproduce the checks

Unpack the archive, enter the ER149 directory, and run the following command using a standard Python 3 installation with SQLite. The build used Python 3.12.16. No third-party packages or network access are needed for the offline replay. Keep assertions enabled.

    python -I -B -X utf8 verify.py

Compare the output with results.txt. Check portable file integrity on systems with sha256sum by running

    sha256sum -c SHA256SUMS.txt

For the additional source comparison, pass a materialized source root as the only argument to verify.py. The pinned xApologies/MK-ULTRA revision is 075e32a6f5307dc493aa98c09cd217384c6545f4. Only the cited paths are required. The extended check emits one extra line after checking complete source bodies. Both modes were exercised.

## Calculations

- verify.py checks the source index, opens both SQLite files read-only, checks the R43 and R47 tables, tests the contact fiber under reflection and reads the E012 and CE-RW-001 controls. It calls all three new scripts.
- roles149.py reconstructs the two-host and four-host charts using the inherited contact127.py and original registration records. It checks the lower maps, the 128 assignments, preservation of roles, prior information, return around the square and all possible two-choice exit relations.
- gate149.py checks the separate interface tests, basin comparisons, incidence with parallel edges, preservation of the parent link and all rows of exit_tests.tsv. The direct and crossed alternatives refer to the filled roles on the lower faces.
- order149.py compares all 24 total and 219 partial orders of two arrivals and two departures. It verifies the matching formula by direct enumeration for all input and output patterns through six pairs.
- In exit_tests.tsv, 0 means keep the outer role and 1 means reverse it. The string 01 denotes a set containing both labels. A dash denotes the empty set. The parent column refers to b0 among candidates having at least one completed extension. A viable parent can still have the wrong final endpoint. These tables are conditional logical tests, with no probability or physical preference attached.

## Evidence and scope

ER149_sources.tsv maps 96 page references to 40 pinned source files. The qmo and records directories contain 27 full originals, with paths in bundled.json. ER149_passages.txt contains 874 indexed lines from the remaining 13 sources. github_blobs.json gives their Git identifiers and those of the full originals. The two additional original SQLite files in data have separate receipts in sql_sources.tsv. The inherited R07 and R10 registration verifiers are source files stored as text and run by the local replay. The offline index check verifies coverage and the included full source digests. Full source mode also checks every excerpt against the complete source and verifies the two databases against their originals.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

A passing calculation certifies the declared comparison. No operation has been promoted from a structural test to an actual physical event. The finite tests do not supply a physical value for the null, a turn permission or a new coefficient.

