# aera · ER124 · The null and the witness

Read aera_ER124_The_Null_and_the_Witness.pdf first. Pages 1–4 distinguish the registered contact, a partial Void interpretation and two independent host computations. Pages 5–7 derive the conditional two-step response. Pages 8–10 test whether a response identifies the source. Pages 11–14 cover parent records, witness composition, the fixed primitive mark and the next question. ER124_decision.md records what can be carried forward.

## Reproduce the checks offline

Extract the ZIP, enter the ER124 directory and use Python 3.10 or newer with assertions enabled. The checks use only the standard library.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second command’s output with results.txt. The driver checks the included source documents against the source index, runs the unmodified R07 and R10 verifiers stored as text, checks the contact and square inputs, then runs these four comparisons.

| File | Test |
| --- | --- |
| arms124.py | Two-step dependencies on two and four joined cubes, plus all 4,140 partitions of eight input words |
| overlap124.py | Equality of independent host results over all nonempty compatibility graphs of sizes 2 × 2 and 3 × 3 |
| relay124.py | Recoverable distinctions, effects of shared History and local information, three receivers and 1,024 witness queries |
| symbol124.py | Formal expansion using the contributing neighbor’s weight, the common linear projection and cancellation in the sum |

## Scope and source trail

The tests check finite implications of declared assumptions. The joined cubes supply a comparison neighborhood. The words used in the partition count represent possible witness distinctions over filled positions. The counts have no associated probabilities. No coefficient, projection, clock or physical transition has been chosen for P1.

ER124_sources.tsv contains 81 page-specific links into xApologies/MK-ULTRA at commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each digest refers to the entire source file. The line ranges specify the passages. The PDF uses the same links in its footers. The source index includes references to larger works outside the ZIP. Connectivity is only needed to follow those links.

inputs.sha256 is the provenance log of the external baselines, including the prior and uploaded ER123 files. Their bytes differ, but all 14 rendered pages and the 82 link targets matched during comparison. SHA256SUMS.txt covers every bundled file except the manifest itself. The ZIP contains the finished report and the checks for its claims. It does not require the original paper or a rendering environment to rerun them.
