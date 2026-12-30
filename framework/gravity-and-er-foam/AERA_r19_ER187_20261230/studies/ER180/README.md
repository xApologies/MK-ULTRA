# aera · ER180 · The prior X record and joint changes

[Research note](aera_ER180_The_Prior_X_Record_and_Joint_Changes.pdf) · [Editable text](ER180_decision.md) · [Proofs](ER180_derivations.md) · [Replay results](results.txt)

30 December 2026 · Frozen r19 · Following ER179 · Roadmap task 1

## Result

If the relation X between b₁ and s is active, changing s requires an incident refresh. The preceding closed output is current. The rules examined do not establish that choosing the s action requires a specific X record. A full composite witness can identify its inputs and a joint path. A concrete read of that evidence at u after closure remains unverified for the registered P1 contact.

Two ranks can replace a separate shared-membership flag in the model on page 6. Page 7 and the supplement derive exactly what remains inferable if X can also refresh separately. Membership in a common block is weaker than proof of a coordinated, nonfactorized event. No physical coefficient, underlying path, clock, forced attachment or additional P1 field was supplied. The note leaves r19 and the repository unchanged.

## Reading guide

| Pages | Content |
|---|---|
| 1–3 | Registered contact, the current source, operative dependence and actual use |
| 4–5 | What a faithful append must retain and how a joint witness identifies active roles |
| 6–7 | Rank reconstruction, its coverage conditions and possible X-only writes |
| 8–10 | Missing parent boundaries, unchanged labels, the R16 midpoint and finite checks |
| 11–12 | Authorized recovery at u, occupant continuity and the proposed ER181 investigation |

The supplement contains the full count for each possible prior role word and shared change, with explicit conditions on the cuts. Every ambiguity is relative to an observation and an admitted comparison family. The illustrative paths do not establish P1 admissibility.

## Replay

Extract the package and enter the ER180 directory. Run Python 3.11 or later with SQLite support and assertions enabled. The checks were run with Python 3.12.

    python -I -B -X utf8 verify.py

For an additional byte comparison against materialized files from [xApologies/MK-ULTRA](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), supply the root containing the indexed paths.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The offline replay checks the source index, original bundled payloads, the excerpt line sets and the four read-only SQLite databases. The optional source mode also compares the excerpt contents with the pinned materialized files. The package contains no code that fetches sources or modifies the repository.

| File | Use |
|---|---|
| verify.py | Reference and payload integrity, R01 registration, Closure, R62, R47 and Resolution records |
| test180.py | Source roles, decision dependence, append, rank reconstruction, exact multiplicities, hidden cuts and unchanged labels |
| endpoint_checks.py | Independent finite return and placement tests |
| ER180_sources.tsv | Per-page source references, original locations and SHA-256 digests |
| ER180_passages.txt | Indexed passages of the r19 chapters, the GR QMO and the archived R16 source |
| bundled.json and github_blobs.json | Source path assignments and Git blob identifiers |
| sql_sources.tsv | Database identities and the tables used in the checks |
| frozen_r19_pages.tsv | Locator map for the frozen reader, using one-based PDF pages |
| audit_map.tsv | Roadmap scope, including the audit results carried forward from ER179 |
| Prior inputs | The local companion archive holds the external input receipt. |
| SHA256SUMS.txt | Checksums of all other files in this distribution |

The rank counts are exhaustive for the finite word families stated. The tests establish consequences of specified observations. They do not instantiate a native connection, a P1 physical transition or a completed quantum gravity model.
