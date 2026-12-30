# aera · ER140 · The parent records and the connection

Start with **aera_ER140_The_Parent_Records_and_the_Connection.pdf**. The searchable proof is in ER140_decision.md. Frozen r19 and the repository remain unchanged.

## Offline replay

Run `python -B -X utf8 verify.py` from this directory with Python 3.10 or newer, standard sqlite3 and assertions enabled. Compare with results.txt. On systems with sha256sum run `sha256sum -c SHA256SUMS.txt`. No network access or additional modules are needed for this study.

- The runner executes the original R07, R08 and R10 mathematical checks, rebuilds the contact chart with contact127.py and checks QMO statements with read-only SQLite queries.
- The merge test compares all 4,225 pairs of nonrepeating words over four event IDs with direct enumeration. The result gives 2,292 incompatible, 1,489 unique and 444 nonunique structural cases. A separate check compares 1,024 pairs of finite partial orders with existence of a linear extension.
- The prefix test replays 1,024 traces of five event supports and checks both argument orders on 2,592 six-basin transitions. The tests distinguish an unchanged mark from a growing word. These are mathematical tests on stated hypotheses. They supply no physical P1 event.
- ER140_sources.tsv locates 100 references across 12 pages at [revision 075e32a6f530](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). github_blobs.json retains the 40 cited file IDs. Complete bytes were checked at preparation. The excerpt ledger records 1,645 original lines from 32 files in addition to eight full records.
- qmo/ and qmo_sources.json retain 23 full text sources and the closure database. The replay checks their file digests and compares the 23 supplied texts against their cited excerpts. SQL and written ledger numbering differ, so the comparison uses expressions and object handles.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
