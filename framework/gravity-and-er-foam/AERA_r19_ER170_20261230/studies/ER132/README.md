# aera · ER132 · Horizontal lifts at P1

Read [the report](aera_ER132_Horizontal_Lifts_at_P1.pdf) and [the decision for continuation](ER132_decision.md). Pages 1–4 build a formal lift for registrations. Pages 5–9 test admission, update and factorization. Pages 10–12 test the two lower roles at P1 and the fixed receiver v.

## Offline replay

Use Python 3.10 or newer with assertions enabled. From the extracted ER132 folder, run the following commands. The second command uses the Python standard library only.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second output with [results.txt](results.txt). The script checks the 12 original records and the excerpt coverage. It runs the original R07 and R10 verifier texts and uses the unmodified ER127 construction in contact127.py for the two-host join AB and the four-host square ABCD.

The independent calculations in lifts132.py check all position classes and exact words on that square, every prefix split, the change to subset inclusions, the two-role test and the composition-closed support patterns. For the optional two-stage comparison a schedule is an ordered pair of support patterns with f initially present. Nested support also requires every retained arrow at the second stage to have been present at the first. No pattern is assigned to P1.

## Evidence and scope

[ER132_sources.tsv](ER132_sources.tsv) indexes 107 linked references to 21 source files at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. The records folder contains 12 complete originals. [ER132_passages.txt](ER132_passages.txt) contains 1,353 distinct numbered lines from the remaining nine files. The original digests, lines and PDF references were checked at build time. Original supporting records retain their narrower formal or comparison scope.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

These controls establish conditional mathematical implications. They give no measured rates, physical admission, newly selected coefficient or metric response.
