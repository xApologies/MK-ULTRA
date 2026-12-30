# aera · ER182 · Reverse profile and returning excursions

[Research note](aera_ER182_Reverse_Profile_and_Returning_Excursions.pdf) · [Editable text](ER182_decision.md) · [Derivations](ER182_derivations.md) · [Test results](results.txt)

30 December 2026 · Frozen r19 · Following ER181 · Roadmap task 1

## Decision

The structural seed lift E016 includes both ordered profiles with History. The lower X relation has order (b₁,s), so the reverse view puts b₁ in the second slot. A witnessed path of that same role distinguishes a return at its represented depth. A separate X write requires its own evidence, including what caused it. The original occupant and the stage of each effect require more than the latest pair.

The registered P1 case remains unresolved. The source audit does not establish the admitted mixed attachment, a common link to each stage and the authorized post-closure read at u. The comparisons introduce no physical coefficient, generator, incidence or independent refresh at P1.

## Reading guide

| Pages | Contents |
|---|---|
| 1–4 | Decision, contact, ordered lift, relation identity and stage retention |
| 5–6 | R09 and R47, movement test, meaning of an empty b₁u increment |
| 7–8 | Returning motion versus a separate refresh, and the three-chart test with and without repeated values |
| 9–10 | Cyclic paths, within-sector motion, Resolution depth and History order |
| 11–12 | Local answer criterion, original occupant, roadmap decision and proposed ER183 |

The supplement gives the all-length arguments and the exact counting proofs. All finite families are diagnostic observation tests. A counterexample to a readout does not establish two physically permitted histories.

## Reproduction

Extract the archive and enter the ER182 directory. Use Python 3.11 or newer with the standard library, SQLite and assertions enabled. The package was checked using Python 3.12.

    python -I -B -X utf8 verify.py

Optional verification against [the pinned repository](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) requires its indexed files, materialized with their original byte content. Supply the root of those paths as the argument.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The verifier runs offline. It opens four SQLite sources read-only and inspects the archived R09 example as syntax without executing the archived code. Offline checks cover bundled originals, source indexing, database evidence and finite comparisons. Full-source mode additionally checks the excerpt text against the complete source payloads. The supplied manifest can be checked separately with a SHA-256 file verifier.

| File | Purpose |
|---|---|
| verify.py | Source index, original payloads, R01 and four QMO databases |
| test182.py | Registration, R09 statements, swap, occurrence projections and three-chart enumeration |
| witness182.py | Occurrence, movement, stage and dependency distinctions, including missing versus empty reads |
| excursion182.py | Two-label words, every interior sampling pattern and every three-stage split through length ten |
| returns182.py | Six-cycle words with separate writes through length ten and sampling masks through length seven |
| ER182_sources.tsv and ER182_passages.txt | Page links, exact source line ranges and chapter excerpts |
| bundled.json and github_blobs.json | Repository path assignments and Git blob identities |
| sql_sources.tsv | Four database sources and relevant tables |
| frozen_r19_pages.tsv | One-based reference pages in the frozen r19 reader |
| audit_map.tsv | Roadmap scope and audit dispositions carried forward from ER181 |
| Prior inputs | The local companion archive holds the external input receipt. |
| SHA256SUMS.txt | Digests of every other file in this package |

This archive accompanies ER182. It leaves the frozen paper and the repository unchanged.
