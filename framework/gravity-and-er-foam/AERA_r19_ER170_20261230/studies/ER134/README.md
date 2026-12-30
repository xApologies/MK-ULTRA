# aera · ER134 · The decorated states at P1

Read [the report](aera_ER134_The_Decorated_States_at_P1.pdf) and [the continuation decision](ER134_decision.md). Pages 1–5 distinguish the source roles, registered record and History. Pages 6–9 derive the connector and marked-frame tests. Pages 10–12 apply the witness conditions and identify the next physical input.

## Reproduce the checks

Extract this archive. From the ER134 directory, with assertions enabled, run the following commands. The replay uses Python 3.10 or later with the standard library.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

The second result should match [results.txt](results.txt). The two R07 and R10 verifier texts are executed as supplied. The inherited [contact127.py](contact127.py) reconstructs both comparison charts.

[join134.py](join134.py) checks the following finite statements.

- On the eight lower A and B sites exactly 128 of 256 external binary decorations agree at the common port. No binary field is imposed on the physical null.
- Enumerate all words on the four distinct R10 seams with P1 installed, including the word containing P1 alone. Compute the exact forward extensions and compare every pair. The tagged construction is a mathematical groupoid of equal decoded records.
- For the two-start and one-target example, test all 16 tables allowed after fixing the diagonal and the proposed dependency types. Check transitivity and the declared swap. A separate example uses ordinary maps between finite sets. The two-label arrow example uses addition modulo two over one common base object. It checks every postcomposition for each family of bijections.
- The frame test uses the permutations of three elements on a chain of three sites. With normalized starting frames there are six choices each for the two original edges, the changed middle frame and the two target edges. The test compares direct multiplication against equality of relative edges on all 7,776 cases. A separate comparison tests the inferred multipliers on 46,656 ordered pairs of frame triples. The general group proof is on page 9. These tests make no physical group choice.

## Source control

[ER134_sources.tsv](ER134_sources.tsv) indexes 98 references to 20 files at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Twelve complete originals are in the records directory. [ER134_passages.txt](ER134_passages.txt) contains 1,398 distinct numbered lines from the other eight sources. The full original digests, excerpt text and PDF link targets were checked at build time. The offline replay checks source index coverage and bundled original digests. The manifest covers every distributed file apart from itself.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
