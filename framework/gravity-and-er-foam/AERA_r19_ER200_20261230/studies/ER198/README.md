# aera · ER198 · The candidate action

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER197

[Report](aera_ER198_The_Candidate_Action.pdf) · [Editable text](ER198_decision.md) · [Derivations](ER198_derivations.md) · [Verification log](results.txt)

The candidate can expose its effect if the appropriate action data are available to the marked reader. R45 does not establish that assignment at P1. The study derives an exact signed transfer test and distinguishes a preserved label from preservation of the original occupant.

## Reproduce the checks

Extract the ZIP and run inside ER198 using Python 3.11 or later with standard SQLite. The default check uses the bundled inputs. It needs no earlier ZIP, network, or third-party Python package.

    python -I -B -X utf8 verify.py

The optional source check compares all 45 pinned payloads, including 14 SQLite inputs, to an original-line-ending checkout of [the project revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4).

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

To verify the extracted files against the internal integrity manifest with GNU coreutils run

    sha256sum --check --quiet SHA256SUMS.txt

## Input and result map

Use slot order s,t,b₀,b₁ and edge order A,B,X,Y. The reference directions are s→t, b₁→b₀, s→b₁ and t→b₀. ER197 binary support entries reverse direction together for starts with s lower than b₀. Signed amounts record this reversal. The upper X view is ordered (s,b₁).

| File | Meaning |
|---|---|
| registration.tsv, conditional_charts.tsv, records/contact.json | Registered contact and conditional chart test. |
| supports.tsv, same_input.tsv, ordered_contrast.tsv, proposal_tests.tsv | Inherited controls, replayed with inherited.py. |
| actions.tsv, readers.tsv, local_views.tsv | Ordered changes and exact knowledge available for different stipulated readers. |
| R17_grid.tsv | Independent reproduction of the four-address R17 White comparison. Amounts are integer numerators of sevenths. |
| word_tests.tsv, word_views.tsv | All 1,322 serial descriptions. A dash represents the empty word. The view statistics use only orders staying in the six-level range. |
| closure_bias.tsv | Three-valued sign controls for later slot corrections. The proof is independent of the example values. |
| witness_interfaces.tsv | Three consecutive abstract relations. Bits in each integer mask follow 00, 01, 10, 11 from least to most significant. The starting paired node is 0. |
| test198.py, verify.py | Recompute the tables in memory and verify the source index and QMO evidence. |

## Provenance

ER198_sources.tsv links 100 passages across 31 project files. The qmo and records directories bundle 19 complete originals. ER198_passages.txt contains numbered extracts from the other 12 sources. sql_sources.tsv indexes 14 source databases, including R45, R46 and R68. The source comparison mode uses all of these. The offline replay checks bundled payloads and extract coverage. The receipt in the original local check ZIP retains the historical records for the frozen baseline and prior studies. The uploaded ER197 differs in file hash from the previous working PDF. All 12 pages agree in extracted text and default rendering. The page index and audit map retain roadmap context.

The finite comparisons are conditional information tests. They do not assign a generator, choose a lift, assume a simultaneous action is serial, or create P1 identity certificates. This individual ER198 package leaves r19, earlier studies, the repository and _organize unchanged.
