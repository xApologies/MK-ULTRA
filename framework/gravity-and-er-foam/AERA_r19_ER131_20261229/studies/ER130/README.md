# aera · ER130 · Local continuation and closure

Read aera_ER130_Local_Continuation_and_Closure.pdf first. Pages 1–4 examine the named equations and the exact closure test. Pages 5–6 treat the two source ports. Pages 7–9 compare return paths and successor rows. Pages 10–12 give the operational test and next question. ER130_decision.md records the handoff.

## Reproduce the comparisons

Extract the ZIP and run the following inside the ER130 directory using Python 3.10 or newer with assertions enabled.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second output to results.txt. The replay uses the Python standard library and runs the bundled original R07 and R10 checks first.

| File | Scope |
| --- | --- |
| contact127.py | Unchanged inherited construction of the pair and four-host comparison charts. |
| ports130.py | Tests the partial-map criterion on 640 pairs of operations. Checks every position-preserving map of the two charts, all idempotents, all sections, lost incidences and refinement under the trial target operations. |
| graphs130.py | Tests every possible pair of directed rows on the named supports using maximal completion. Verifies the face cycles, all seven closures and the extra monotonicity test. |
| verify.py | Validates source coverage and the original files, then runs the comparisons. |

AB means the two-host join. ABCD means the four-host square. The split in results.txt reports pairs supporting both reads, only the first, only the second or neither. “Independent stages” leaves the rewrite unconstrained and therefore supplies an upper bound. Each pair counts once regardless of how many graphs realize it. All examples are conditional comparisons. None is a physical admission, assigned coefficient or probability.

## Evidence

ER130_sources.tsv indexes 99 links to 23 repository files at xApologies/MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Eight full originals are in records. ER130_passages.txt contains 1,133 distinct source lines from the other fifteen files with original numbering and normalized line endings. These include frozen r19, the Bridge Core and supporting notes. The supporting notes provide cross-checks only. The full source digests and cited lines were checked during the build.

The package manifest verifies each other file. The offline script checks the eight complete originals and excerpt indexing. The separate inputs.sha256 identifies external research inputs and prior work by workspace path. None is required to run the replay. The attached ER129 PDF and its earlier generated copy differed in file bytes and matched on every page in extracted text and rendered pixels.
