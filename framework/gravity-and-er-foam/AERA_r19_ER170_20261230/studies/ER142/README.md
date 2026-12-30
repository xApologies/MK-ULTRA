# aera · ER142 · Cradle inheritance and the first byte

Start with **aera_ER142_Cradle_Inheritance_and_the_First_Byte.pdf**. ER142_decision.md gives the searchable proof and its assumptions. This is a study following ER141. No repository or frozen-paper edits are included.

## Replay

Extract the package. In the ER142 directory use `python -B -X utf8 verify.py` with Python 3.10 or newer, the standard sqlite3 module and assertions enabled. Compare the output with results.txt. With GNU coreutils use `sha256sum -c SHA256SUMS.txt` for the file check. No network or third-party dependencies are required.

- contact127.py rebuilds the two-host and four-host charts from the registered source records. verify.py runs the original R07 and R10 verifiers. source142.py runs the R08 display verifier, checks the QMO in read-only mode and replays the finite arguments.
- boundary_relations.tsv enumerates all 15 nonempty directed selections of the four pairs over the ordered outer boundary. The two indicator columns report inclusion of the filled pair and equality to the two square crossings.
- first_byte.tsv has two rows per crossing. The model parent e0 has a stipulated map to e1 in the first record. In the second record it supplies ancestry for the formation of e2. Both have the same endpoints and both are available before the tested label change. These event IDs are examples only. No proposed operation is executed on the P1 system.
- The six labels follow cyclic order R, O, Y, G, B, V. A two-letter string denotes an ordered profile. The old and new outer columns assume outer-first placement at u. The inner columns give the reverse reading. Both readings are compared, with no choice of physical assignment.
- The synthetic comparison distinguishes source reference, event kind and edge derivation. The 72 states of the finite model form 36 stable label classes. A negative control disables one move on one copy to check that the computation preserves definedness. The 256 four-state cases test the feature criterion against a direct search of all binary decoders.

## Sources

ER142_sources.tsv maps 119 references on 12 pages to 46 files at [revision 075e32a6f530](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). github_blobs.json lists the cited Git IDs. The original source bytes were checked against the pinned Git blob IDs and repository SHA-256 manifest during preparation. Eight full originals are in records/. ER142_passages.txt includes 2,265 indexed lines from the other 38 cited sources.

The qmo directory contains 26 complete texts among those 38 plus the closure database, indexed in qmo_sources.json. The offline verifier checks all 27 files, compares their cited passages and checks coverage of the other excerpts. Rechecking the full hashes of the excerpt-only chapters and canonical API requires the pinned originals.

Within the supplied database, object 12 describes the primitive Cradle. Object 21 depends on ordered shared Resolution (9) and produces the relational byte (15). The database has no row linking object 12 in its 30-row dependencies table. This finding concerns this database only. It does not rule out a mathematical relation elsewhere. SQL labels E016, E022 and E023 correspond respectively to E019, E025 and E026 in the written ledger. The checks use expressions to identify these entries.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
