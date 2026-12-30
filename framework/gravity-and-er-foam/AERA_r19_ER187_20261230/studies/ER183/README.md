# aera · ER183 · Route positions and closure witnesses

[Research note](aera_ER183_Route_Positions_and_Closure_Witnesses.pdf) · [Editable text](ER183_decision.md) · [Proofs](ER183_derivations.md) · [Results](results.txt)

30 December 2026 · Following ER182 · Frozen r19 · Roadmap task 1

## Finding

The full Rainbow Road preserves the ordered R47 portal word. Within a specified Road, position i identifies its portal use. An R09 reading can inherit this result if its interpretation or compatible witness chains determine the same answer. The completed (17.5) evidence, the original resident and all independent X writes require additional checks.

A locally preserved b₁ orbit has an empty list of orbit changes at the verified cuts. Its internal evidence would belong to the within-orbit History. The parent and X may also record effects outside that local view. The actual restriction and access at u remain unresolved. No new dynamics or coefficients were added.

## Reading guide

| Report pages | Subject |
|---|---|
| 1–3 | Decision, registered contact, R09 implementation and full portal word |
| 4–5 | Repeated visits, ordered matching and the compatible witness test |
| 6–7 | Scope of the R47 target, composite stages, original occupant and local orbit |
| 8–10 | Independent refreshes, agreement on the full X list, position and quotient limits |
| 11–12 | P1 status, verification and proposed ER184 |

## Reproduce the checks

Extract the package and enter its ER183 folder. With Python 3.11 or newer, assertions enabled and the SQLite standard library module, run the following command. The package was tested with Python 3.12.

    python -I -B -X utf8 verify.py

To verify the indexed passages against complete files from [the pinned MK-ULTRA revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), supply a root containing those paths and their original materialized byte content.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

Both modes run offline. The databases are opened read-only. The R09 Python example is inspected as syntax without executing archived code. The optional second mode checks the original excerpt lines, full payload digests and database copies. SHA256SUMS.txt separately records the package file digests.

| File | Purpose |
|---|---|
| verify.py | Source ranges, file digests, R01 and four QMO database checks |
| decoder183.py | Two-sided route support, ordinal matching and X output agreement |
| test183.py | Source checks and exhaustive comparisons against enumeration |
| layer183.py | Local versus parent orbit comparison |
| ER183_sources.tsv and ER183_passages.txt | Page references, line ranges and source passages |
| qmo, data and records | Complete indexed source files and reference data |
| sql_sources.tsv | Source paths and table names for the four databases |
| github_blobs.json and bundled.json | Source identifiers and local mapping |
| frozen_r19_pages.tsv | One-based locators in the frozen reader, including inherited context |
| Prior inputs | The local companion archive holds the external input receipt. |
| SHA256SUMS.txt | Digests of other files in this archive |

## Comparison domains

The finite cases test implications of observation rules. They supply no missing Genesis occurrence.

- The graph sweep uses every subset of twelve transitions on two states. Each transition consumes one to three copies of one route letter. Compare all words of length zero through four from start zero to each final state. The diagnostic output records a generic X symbol on a state change. This tests the list algorithm on projected symbols. Distinct occurrence and placement questions are tested separately.
- The parent sweep uses every binary parent word of lengths zero through seven and every binary query no longer than that parent. It compares the greedy bounds to all increasing embeddings.
- The mark comparison uses all stay and exchange words of lengths one through ten. The orbit comparison enumerates histories of lengths zero through five with flags for the resident orbit, the other component and an internal label.
- The X test uses a tuple of verified independent occurrence records as output. A missing record uses None, while an empty tuple denotes certified absence. Use actual occurrence payloads and the required comparison before interpreting a result as identification.

This is the ER183 verification package. The frozen paper and repository remain unchanged.
