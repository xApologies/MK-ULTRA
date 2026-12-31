# ER134 review and UV reconciliation

This is a historical review of the frozen r19 reader, the November gravity archive and the research through ER134. The registration check used [the earlier published tree](https://github.com/xApologies/MK-ULTRA/commit/075e32a6f5307dc493aa98c09cd217384c6545f4). The [subsequent restoration](../../../provenance/publication/qmo_restoration.json) supersedes the old API availability findings. Consult the [current public inventory](../../../api/gr-qmo/PUBLICATION_EDITION.json) for installed definitions. The review changes neither the paper nor the status of subsequent work.

## Reading order

Start with the [nine-page reconciliation](ER134_reconciliation.txt) and [supporting arguments](derivations.md). The accompanying [references](sources.tsv) retain the source revision and original links. The three December 26 assessments were produced by Claude on overlapping samples. They are historical objections to compare with the response, with their stated methods and limits. They carry no independent peer-review status.

| Reading record | Subject | Original pages |
|---|---|---:|
| [First assessment](Assessment_1.txt) | Scope and initial technical objections | 3 |
| [Expanded assessment](Assessment_2.txt) | Claim checks, examples, numerical and editorial observations | 4 |
| [Focused assessment](Assessment_3.txt) | Graviton, ER foam and Time Shell chain | 2 |
| [Response](ER134_reconciliation.txt) | UV premises, examples, observational limits and research priorities | 9 |

The transcriptions retain the extracted text by page. Personal credits and intake references were removed from the headers. Layout and table lines are not reproduced. The argument note generalizes two internal document names. The [archived results](checks/CHECK_RESULTS.json), [historical registration table](checks/registration.tsv), [comparison](checks/comparison.txt) and [replay notes](checks/replay.txt) refer to the recorded run. The 35-item score records a decision under the amended assumptions. The 52 construction checks are finite examples. Neither establishes a unique physical substrate.

## Run the checks

Use Python 3.11 or later, NumPy, SciPy and SymPy. Git and local history through the pinned revision are needed for the optional historical comparison. From this folder run

```sh
python -I -B -X utf8 verify.py --replay --diagnostics
python -I -B -X utf8 verify.py --repo ../../..
```

[The verifier](verify.py) tests the ER134 word counts. With `--replay` it checks the digest of the [original construction code](checks/check_completion.py.txt), runs it in a fresh temporary directory and compares the recorded tests and their order. The original tests keep their own assertions. The driver reports exact byte identity separately from agreement on pass status.

With Python 3.12.14 on Windows, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 all 52 passed. Eight numeric fields differed from the archived output. The largest absolute difference was below 9 × 10⁻¹⁶. The fixture parameters and test decisions were unchanged. With `--diagnostics` the verifier separately tests the rank and spectral comparisons under the stated assumptions. With `--repo` it reads the three historical Git blobs and the two preserved UV declarations. The two unmatched targets in that earlier check remain historical observations, without an inferred alias.

The [recorded phase intervals](checks/phase_intervals.tsv) and [original comparison procedure](checks/phase_method.txt) document an earlier assessment. The current verifier runs no detector analysis or fitting. The [active ER series](../AERA_r19_ER200_20261230/CHECKPOINT.md) records later research.

## Source identifiers

The hashes identify the four original reading records, distinct from the public transcriptions. No raw input bundle is included.

| Source | SHA-256 |
|---|---|
| First assessment | `624ed3cae06222039546d25181be5ba896dcc69eaaed202cfab42bd9660007ef` |
| Expanded assessment | `ce50243606080dd3529258b84402e2c66891c6b00602dcfd5221f135a5dcceb9` |
| Focused assessment | `5d2a80b1eb32a8f2169528694e050b5daab685c4cc7e7774d90fa10f51f745bc` |
| Response | `edbca7558178788132591063e5937259b19af5ef49e8cd84ac5d035a7ecaf65d` |
