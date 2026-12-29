# aera · ER125 · Can v use the receipt?

Read aera_ER125_Can_v_Use_the_Receipt.pdf first. Pages 1–4 separate address recovery, premise authority and event identification. Pages 5–6 compare the registered square and its local readings. Pages 7–10 give the provenance, admission, occupancy and History tests. Pages 11–12 cover the identity contract, primitive mark and the next question. ER125_decision.md records the mathematical result for continuation.

## Offline replay

Extract the archive and enter ER125. With Python 3.10 or newer and assertions enabled, run

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second command’s output with results.txt. The replay uses the Python standard library. It checks the embedded source hashes, runs the unmodified R07–R10 verifiers stored as text and applies three further checks.

| Module | What it tests |
| --- | --- |
| receiver125.py | R01 and R07 alignment, R02 restricted inverse, complementary column pairing, R08 and R09 readouts |
| square125.py | All 65 distinct prefixes and 24 full orders of the R10 seam registry, exact structural futures, local event lists, order questions and swap classes |
| admission125.py | Domain saturation, factorization of a partial answer, joint information, admission-only restrictions and provenance collisions |

## Interpretation

The four seams are assigned before ordering, as in R10. The comparison adds each once. Names A, B, C and D refer respectively to q11, q12, q22 and q21. The order of each list is the order of execution, left to right. P4 names the second contact on B. It has a different role from an occupancy update at the filled partner v. The local lists retain incident order only. Exact History stays available in the separate full record.

The partition checks vary logical readings and possible outcomes. In the 1,215-case check each of four inputs can be refused or produce one of two defined values. With k reading classes, exactly 3ᵏ answers are constant on those classes. Summing over the 15 partitions gives 3 + 7 × 9 + 6 × 27 + 81 = 309. These counts carry no probability model. The checks supply neither a physical admission rule nor a numerical weight.

## Provenance

ER125_sources.tsv gives 84 page-specific references to xApologies/MK-ULTRA at commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each SHA-256 digest covers the entire referenced source file. Its line range identifies the relevant passage. The report footers link to the same ranges. The nine files under records are byte-preserving copies of the indexed inputs. Other references identify sources outside the archive.

inputs.sha256 identifies the external frozen paper, roadmap and earlier work by their preparation paths. SHA256SUMS.txt covers the extracted archive except for the manifest itself. The original manuscript and the PDF layout software are unnecessary for rerunning the tests.
