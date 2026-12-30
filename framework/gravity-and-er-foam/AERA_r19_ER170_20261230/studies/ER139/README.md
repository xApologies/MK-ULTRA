# aera · ER139 · Ordered basin inheritance at u

Read **aera_ER139_Ordered_Basin_Inheritance.pdf** for the result. **ER139_decision.md** contains the searchable derivation and ER140 question. This archive covers ER139 only. No changes were made to r19 or to the repository.

## Offline replay

Extract the archive and enter the ER139 directory. Run `python -B -X utf8 verify.py` with Python 3.10 or newer, assertions enabled and the standard sqlite3 module. No external packages or network access are needed. The output should match results.txt. On systems with sha256sum, run `sha256sum -c SHA256SUMS.txt` to verify the included bytes.

The runner executes the R07 and R10 Python snapshots under records/. The inherited contact127.py reconstructs the two-host and four-host charts. The new source139.py checks the two QMO databases in read-only mode, compares the cited excerpts against the bundled Markdown originals, checks the graph and tests the mathematical consequences of the stated hypotheses. The replay does not decide physical admission.

## Scope

- The coordinate test enumerates all 16 orders on the four possible diagonal and complementary-address inputs. Exactly two assignments commute with the independent bit flips. The graph reflection test deliberately forgets factor order and orientation.
- The dyadic check uses rational arithmetic through depth eight. The induction in the note covers any finite depth, within the specified operations only.
- The reconstruction test uses three synthetic vertices with three possible directed edges in a cycle. Each edge is missing or has one of 36 labels. All 37³ test records are compared with an independently constructed table of all six-label vertex assignments and edge masks. These graphs do not assert native P1 incidence.
- The source test uses two test profiles, two representatives each and two output classes plus undefined. It checks the factorization criterion and includes the case of a nowhere-defined readout.

## Source trail

The pinned [MK-ULTRA revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) supplies frozen chapter sources, the GR QMO, Fusion records and the Chirality Fabric materials.

- ER139_sources.tsv maps 97 PDF references to original paths, line intervals, SHA-256 digests and source links. github_blobs.json records the 37 indexed file identifiers. Complete source files were compared to the manifest and Git blob identifiers during preparation.
- records/ holds eight full contact, square and lift records. ER139_passages.txt preserves 1,992 distinct cited lines from the remaining 29 sources, with original line numbers and normalized line endings. The excerpt check verifies the coverage of the source index. Complete external sources can be checked against the pinned revision.
- qmo/ holds 22 original Markdown records and two original databases. qmo_sources.json gives each path and both digests. The R62 database records the tile and color statuses. The later closure database records the current structural lift as E016. The written ledger calls that lift E019.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

The report and decision distinguish source statements, conditional interpretations and new calculations. No coefficient, color assignment, route or first event is selected.
