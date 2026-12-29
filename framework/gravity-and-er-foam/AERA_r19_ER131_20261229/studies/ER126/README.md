# aera · ER126 · Restriction at the shared null

Read aera_ER126_Restriction_at_the_Shared_Null.pdf first. Pages 1–4 establish the scope of the retained Fusion record. Pages 5–7 examine restriction to a region, the two-step evaluation at v and the parent records required by A16. Pages 8–9 check what can be read from local event orders. Pages 10–12 cover repeated updates, identity, the primitive mark and the next question. ER126_decision.md preserves the conclusions for ER127.

## Offline replay

Extract the archive and enter ER126. With Python 3.10 or newer and assertions enabled, run

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second command’s output with results.txt. The replay uses the Python standard library. It checks the indexed hashes for 16 files under records and runs the original R05, R06, R07 and R10 verifiers stored there as text.

| Module | Scope of the additional check |
| --- | --- |
| restrict126.py | Contact chart, source tags, witness support, column lookup and candidate marks |
| boundary126.py | Potential operands of two steps on the comparison graphs and all subsets of first results |
| history126.py | Local compatibility, extension counts, prefixes, positions and readings by region |
| descent126.py | Domain and output consistency for partial actions on two comparison classes |

## Evidence and scope

ER126_sources.tsv maps all 85 PDF references to line ranges and full source hashes at xApologies/MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. The footer links open the pinned sources. The 16 bundled records are sufficient to run the finite checks offline. The full r19 chapters are cited through the index.

SHA256SUMS.txt covers the packaged files except itself. The separate inputs.sha256 records the frozen paper, roadmap and earlier ER materials used for continuity, with paths relative to the original research workspace. Those inputs are external to this ZIP and are unnecessary for offline replay.

The comparisons test information content and conditional mathematical statements. They supply no native ER graph, physical selection rule, transport coefficient or assignment of a primitive mark. Frozen r19 is unchanged.
