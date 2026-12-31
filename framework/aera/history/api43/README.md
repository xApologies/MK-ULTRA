# Historical API 4.3 evidence

This record documents the inactive parent of the [maintained GR/QMO](../../../../api/gr-qmo/00_START_HERE.md). Use the maintained package for current definitions and graph relationships. Earlier directions, missing hypotheses, recovery labels, runtime pointers and provisional verdicts in these records are preserved for historical comparison only. Nothing here changes the active graph or frozen r19.

## Source boundary

The [omission inventory](../../../../api/gr-qmo/registry/OMITTED_HISTORICAL_MATERIAL.json) identifies 42 files. These include one offline ZIP and 41 separate files. The [ledger](ledger.json) preserves the order of 59 files and four directory markers inside that ZIP. The separate files overlap the archive. Their counts cannot be added to obtain a count of distinct results.

- Of the 59 archive files, 18 already have exact repository counterparts. Three earlier canonical texts are exact byte prefixes of the [checkpoint text](../../../../api/gr-qmo/checkpoints/expanded/MK43_Graviton_TimeShell_Handoff_v0_1/evidence/MK43_Ultra_API_CURRENT_CANONICAL.md). The ledger contains 36 other exact source texts, one portable validation record and a binding to a reversible historical index.
- Of the 41 separate files, 38 refer to those member records. The ledger also preserves the two metadata texts and the integration supplement appended to the checkpoint text.
- Replay reproduces the exact bytes of 58 archive files and 40 separate files. Each collection contains the same RP52 validation record. Only the workstation directory prefix of its `source_api` field was removed. Its basename, digest, claims, test values and qualifications remain unchanged. Both digests are recorded. The original ZIP packaging and private directory prefix stay offline.

## Read or check the records

Each ledger entry binds a source name to its byte length, SHA-256 and reconstruction method. Member ordinals and the offsets in the index are zero-based. Original names are historical locators, not instructions to install an earlier system.

The [historical index](historical-index.json) retains the original RP53 data under the inherited RP42 filename. Its array contains 2,384 handles. The stored count field of 2,362 is retained as received. The 75,432 parent records predate the active graph repairs. Their endpoints use offsets into the handle array. Reachability distances preserve the supplied key order. The replay regenerates the four repeated adjacency and incidence views from the original ordered rows and checks the entire serialized index against its original digest.

With the repository available locally, run the [standard-library verifier](replay.py) from the repository root.

```text
python -B framework/aera/history/api43/replay.py
```

The verifier reconstructs the evidence in memory, checks member order and both sets of digests, and writes no registry or archive. It never evaluates the historical instructions, loads older relations into SQLite or tests a physical hypothesis.
