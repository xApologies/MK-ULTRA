# aera · ER191 · Serial orders and joint admission

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER190

[Research note](aera_ER191_Serial_Orders_and_Joint_Admission.pdf) · [Editable text](ER191_decision.md) · [Derivations](ER191_derivations.md) · [Recorded checks](results.txt)

A joint action with no independently allowed components is possible in the framework. The specific P1 case remains unresolved. Separate pair tests cannot eliminate both intermediate configurations. A conserved square with connectors fixed at every cut rules out the isolated changes. If they may temporarily change, a common static permission on unit edges always allows a relay whenever it supports the net exchange. These are distinct conditional tests.

## Replay

Run from the extracted ER191 directory using Python 3.11 or later, with SQLite and assertions enabled.

    python -I -B -X utf8 verify.py

For the external source comparison, supply a materialized [pinned source tree](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) with original line endings.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For an integrity check with GNU coreutils, run the following command.

    sha256sum --check --quiet SHA256SUMS.txt

The checks replay finite comparisons, source receipts and named QMO assertions. The analytic derivations, contract limits and remaining P1 questions are in the supplement. No calculation chooses a physical edge filter, coupling, clock or generator.

## Tables

The coordinate order throughout is s, t, b₀, b₁. C denotes the b₀ change. The mark u is separate from these roles.

| File | How to read it |
|---|---|
| corners.tsv | The 60 initial and final pairs. The two intermediate columns are the strict single changes. The last flags are closed-sum conservation and exact opposite-slot equality at both endpoints. |
| directed_masks.tsv | All 30 conservative exchanges and 256 static directed edge choices. Bits from left to right are s→t, t→s, t→b₀, b₀→t, s→b₁, b₁→s, b₁→b₀, b₀→b₁. A one permits the direction when unit capacity allows. Read mask as text so leading zeros remain. |
| grid_first, anchor_first columns | S or C identifies the side that can act first in a relay. SC means either can act first. A dash means no completed relay. It does not denote a joint transaction. Full grid uses 0 through 7, named anchors 1 through 6. |
| gate_logic.tsv | The four statuses per serial family are defined in supplement §1. Assumes distinct first classes, no other options and J either absent or available and completable. These logical cases are not P1 frequencies. |
| ER189_outcomes.tsv, ER190_grouped_histories.tsv, ER190_relay_paths.tsv | Predecessor tables verified by digest. In the grouped histories only, SC denotes one reported block. |

## Sources and scope

- ER191_sources.tsv and ER191_passages.txt map report pages to pinned paths, numbered passages and file hashes.
- The qmo and records directories contain the cited source originals and source code as text. The data directory contains ten QMO databases indexed by sql_sources.tsv.
- bundled.json and github_blobs.json give the upstream locations and Git identifiers. The frozen_r19_pages.tsv guide includes earlier ER locators.
- verify.py, graph186.py and tile_records186.py test the source and database records. test191.py regenerates and compares the new tables.
- audit_map.tsv carries forward the roadmap scope. The external receipt in the original local check ZIP records external baseline, audit and predecessor receipts. The supplied ER190 PDF and earlier local edition were checked for equal extracted text on every page.
- SHA256SUMS.txt covers the package payloads.

This is the individual ER191 study. The frozen paper, audits and earlier reports remain external. No changes were made to the repository or _organize.
