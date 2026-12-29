# aera · ER129 · Active edges and realized traversal

Start with aera_ER129_Active_Edges_and_Realized_Traversal.pdf. Pages 1–5 trace the registered contact, edge permissions and History. Pages 6–9 derive direction and input-list tests for (7.18). Pages 10–12 test what edge counts remember and what the second read needs. For continuation use ER129_decision.md.

## Replay

Extract this archive and run the following in the ER129 folder with Python 3.10 or newer and assertions enabled.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

The replay uses only the Python standard library. Compare the second command's output to results.txt. The original R07 and R10 verifiers in records run before the comparisons.

| File | Purpose |
| --- | --- |
| contact127.py | Reconstructs the two-host and four-host comparison charts. This file is unchanged from ER127. |
| rows129.py | Tests the one-way permission implication, projected column arrows, host rows and source coverage under a fixed map from tokens to inputs. |
| history129.py | Replays the two illustrated walks, all walks on the comparison star with up to five return excursions, and all 120 orders using the five nonterminal arms once each. |
| verify.py | Checks the index, digests and comparison results. |

A record in the parallel-edge test assigns each eligible token one of three statuses. For d sources and k distinct tokens per source, there are 3^(kd) assignments. For each source, row equality requires all k inactive or at least one used. Thus (1 + 3^k − 2^k)^d assignments give equal lists. Exactly 2^(kd) give equal token sets. The tests use k = 1 and k = 2 to compare a simple graph with a parallel-edge example. Neither is an assumed physical multiplicity.

These finite checks test conditional deductions. They do not instantiate an r19 event, authorize an occupancy carrier or assign a coefficient. The general proofs and their assumptions are in the PDF.

## Provenance

ER129_sources.tsv maps 94 linked references to 18 repository files at xApologies/MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. The records folder supplies eight originals. ER129_passages.txt holds 1,037 distinct cited lines from ten other sources, retaining line numbers with normalized line endings. The source files were checked against their pinned digests during the build. Offline verification checks excerpt coverage and the eight complete files. SHA256SUMS.txt covers every other archive member.

The separate inputs.sha256 identifies the frozen PDF, roadmap and prior ER materials in the research workspace. Those external files are unnecessary for replay. The original edition and repository have not been changed.
