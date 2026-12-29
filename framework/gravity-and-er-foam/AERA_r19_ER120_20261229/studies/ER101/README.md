# aera · ER101 · Background traversal

Vera with Astraeus for Genesis · 28 December 2026

Begin with the 15-page report. Pages 2–5 decide the protected occupancy question and specify the permission test. Pages 6–11 derive the conditional transfer and field results and test varying permissions. Pages 12–14 follow what is recorded and readable. Page 15 and ER101_decision.md give the precise next question.

## Replay

Use Python 3.10 or later with SymPy installed. From this extracted directory run

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

Tested offline with Python 3.12.16 and SymPy 1.14.0. Compare the 57 PASS lines and the class counts with results.txt. The checks establish algebraic identities, exhaustive finite comparisons on specified domains and properties of the stated event logic. They cannot supply missing physical inputs.

## Calculations

- structural.py enumerates the occupancy tables and tests the isolated moves, the two-state filters and a relaxed matching model.
- matching_check.py independently tests the collective alternatives, the signed orientation rule, final assignments and route erasure.
- permission.py supplies Witness and verdict for joined continuations. Use complete=True only with a certified exhaustive list. It also checks serial balances, address retention and the reconstruction of 2,916 six-step walks.
- hel_wave.py derives the first response and the positive four-weight inverse using symbolic entries. It checks all 4,096 edge supports and the background cancellation condition. The inverse returns algebraic candidates. Check the domain and remaining readings before interpreting them.
- schedules.py tests the 25 ER100 supports and all 625 ordered pairs under the phase and step rule on page 10.
- retention.py checks all 5,460 occupied endpoint sequences of lengths one through six on the full reversible cube. It also checks longer repetitions of the square.

## Sources

ER101_sources.tsv indexes the 64 linked citations in the report. Links point to xApologies/MK-ULTRA at revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. The file digest on each row covers the complete referenced source. The index and PDF links were checked against the recovered snapshot.

inputs.sha256 identifies the frozen paper, three audits, ER97 thread archive, roadmap, and ER98–100 reports and checks in the originating workspace. These provenance inputs are separate from the offline suite. SHA256SUMS.txt covers every distributed file except itself. No edits were made to r19 or to the repository.
