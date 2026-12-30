# aera · ER133 · The P1 overlap and horizontal lifts

Read [the report](aera_ER133_The_P1_Overlap_and_Horizontal_Lifts.pdf) and [the decision for ER134](ER133_decision.md). Pages 1–4 derive the formal action and count its domain. Pages 5–8 test r19 against the fixed receiver and History. Pages 9–12 give the joint arrow comparison, mark and Identity Witness conditions, and the proof for joining two different charts.

## Offline verification

Extract the archive. In its ER133 folder use Python 3.10 or later with assertions enabled. The second command uses only the standard library.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second output with [results.txt](results.txt). The replay checks the source index, original R07 and R10 verifier texts, and exact finite comparisons. The unmodified [contact127.py](contact127.py) constructs the two joined charts. [overlap133.py](overlap133.py) computes the shared images, fixed destinations, registration action and its composites, elementary support groups and reflection of ordered records. Enumeration uses the four R10 pairs, one use per pair, in all possible orders. The unit is the empty suffix.

The final three tests use independent mathematical examples. Matching counts are compared against all permutations of equal-length binary lists through length four. In the connector test, two middle representatives are exchangeable. An exit at each can be undefined or give either of two different records. Exactly three of nine tables agree under exchange, including the table with no exit. In the factorization test, over each step of a three-object chain take all four maps of a two-element set. The two permutations act by invertible changes of source. All 32 choices of permutation, candidate and competitor preserve the set of factors. The proof on page 11 applies under its stated categorical hypotheses. The examples assign no dynamics to Genesis.

## Evidence

[ER133_sources.tsv](ER133_sources.tsv) maps 108 PDF references to 22 files pinned at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. The records directory holds 12 complete originals. [ER133_passages.txt](ER133_passages.txt) supplies 1,240 numbered lines from the other 10 sources. Their exact text, the original file digests and the PDF link targets were checked at build time. The offline script checks index coverage and bundled original digests. The archive manifest covers every distributed file except itself.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
