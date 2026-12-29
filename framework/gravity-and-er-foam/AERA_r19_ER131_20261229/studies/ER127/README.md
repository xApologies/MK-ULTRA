# aera · ER127 · Neighborhood input at the shared null

Begin with aera_ER127_Neighborhood_Input_at_the_Shared_Null.pdf. Pages 1–4 distinguish the ordered site rule, the two source roles and the point, seed and mote interpretations. Pages 5–7 derive the operand requirements on the full and induced graphs. Pages 8–9 test a change in the result separately from a change in incidence. Pages 10–12 cover provenance, identity, the mark and the next test. ER127_decision.md is the record for continuation.

## Evidence

ER127_sources.tsv maps the PDF’s 91 linked references to source line ranges and SHA-256 hashes of the complete files at xApologies/MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Eight originals are in records. ER127_passages.txt contains the 827 referenced lines from the other 13 sources, ordered by repository path and line number with line endings normalized. It preserves the original notation. Both the PDF and these excerpts can be read offline. The site neighborhood definition is in Phase_I_III_master.txt, lines 506–544.

## Offline replay

Extract the archive and enter ER127. With Python 3.10 or newer and assertions enabled, run

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second command’s output to results.txt. The standard-library replay checks original file hashes, passage index coverage and the original R07 and R10 verifiers. SHA256SUMS.txt covers all archived files except itself. inputs.sha256 records external continuity inputs under their original workspace paths. The paper, roadmap and earlier reports are unnecessary for the replay.

| Module | Checks |
| --- | --- |
| contact127.py | Recover the contact, layer signs, tagged quotient and two comparison graphs. |
| domain127.py | Enumerate domain choices, subsets of registered contacts and possible first and second neighbor lists. |
| rows127.py | Compare formal expressions, preserve source multiplicity, check missing versus omitted inputs and reduce formal frame words. |

Only the inputs of each expression are compared formally. Distinct expressions may have equal projected outputs. The finite counts carry no probability. Neither graph has been adopted as a physical ER realization. All original coefficients remain symbolic.
