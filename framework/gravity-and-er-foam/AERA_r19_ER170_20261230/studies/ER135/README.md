# aera · ER135 · Helicon passage at P1

Read [the report](aera_ER135_Helicon_Passage_at_P1.pdf) and [the decision for ER136](ER135_decision.md). Pages 1–3 explain what is given and what the native mode rule requires. Pages 4–7 derive the comparison results. Pages 8–10 give the tests on a protected occurrence. Page 11 records the QMO audit and next question.

## Offline replay

Extract the archive, change to its ER135 directory and run the commands below. The Python replay uses the standard library with assertions enabled. Python 3.10 or later is recommended.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second output with [results.txt](results.txt). The original R07 and R10 verifier texts are executed as supplied. [contact127.py](contact127.py) rebuilds the two comparison charts. [mode135.py](mode135.py) checks the fixed ports, parity of each edge, directed supports, leaf neighbors, simple cycles with the specified turn, local flip cases, fresh appends and joins of two middle records. The finite checks supplement the general proofs in the report.

The 128 formal flip patterns include 96 with a common row for the two factors and 22 further patterns with at least four complemented links on the branch where both legs toggle. For the remaining ten patterns this argument gives no quarter bound. The separate proof excluding exact unit transfer uses the simultaneous stress rule. The enumeration makes no assumption that any specified flip pattern occurs.

## Rerun the QMO tests

The offline verifier checks the recorded names, pass flags and source digests in the three receipts. To rerun the original examples, use a local checkout of [xApologies/MK-ULTRA at the audited revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) with the original Git line endings. Run the following command from the extracted ER135 folder, supplying the checkout path.

```sh
python -B -X utf8 replay_qmo.py /path/to/MK-ULTRA
```

The script checks the SHA-256 digests of the three modules and three test programs before copying them to a temporary directory. It runs the original programs and compares each check name and status with the saved results. Expected counts are 71 configuration lift, 231 native configuration correspondence and 144 corridor geometry. These are tests of repository examples. They do not evaluate an inherited physical P1 kernel.

## Source control

[ER135_sources.tsv](ER135_sources.tsv) provides 94 page references into 31 sources at revision `075e32a6f5307dc493aa98c09cd217384c6545f4`. Each row includes a linked line span and the full source digest. [github_blobs.json](github_blobs.json) records Git object IDs checked against the source bytes. Eight full records are included. [ER135_passages.txt](ER135_passages.txt) provides 1,543 distinct numbered lines from the other 23 sources. The PDF links, original file identities and excerpt ranges were checked at build time.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
