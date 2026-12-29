# aera · ER131 · The first step and the History at q

Open aera_ER131_The_First_Step_and_the_History_at_q.pdf. Pages 1–6 derive the admission, composition and identity tests. Pages 7–10 work through the four-seam comparison. Pages 11–12 return to P1 and the receiver at v. ER131_decision.md records the result for the next investigation.

## Reproduce the checks

From the extracted ER131 directory use Python 3.10 or newer with assertions enabled.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second output with results.txt. The offline replay uses the standard library. It checks the source index and runs the original R07 and R10 checks. The unchanged contact127.py reconstructs the pair and square. The file history131.py enumerates ordered registrations, compares their actual R10 quotients, tests which records agree and refines the predictive classes to stability. Its last two-record example illustrates the composition condition. The comparison uses no rates or fitted values.

## Evidence

ER131_sources.tsv lists 101 links to 20 files in xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. Nine complete source records are in records. ER131_passages.txt gives the other eleven sources in 884 distinct cited lines, with original numbering and normalized line endings. The original file digests and cited lines were checked during preparation. The offline check verifies the nine original files and excerpt coverage. SHA256SUMS.txt checks the distributed files. The original companion includes inputs.sha256 as a receipt for external working inputs. Those inputs are unnecessary for this replay.
