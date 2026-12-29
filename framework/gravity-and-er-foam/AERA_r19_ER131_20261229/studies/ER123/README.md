# aera · ER123 · Identity and location

Read aera_ER123_Identity_and_Location.pdf first. Pages 2–5 define the occupancy and witness tests. Pages 6–7 cover the fixed primitive mark and History. Pages 8–12 distinguish a local response from exact scalar relocation. Pages 13–14 delimit the result and specify ER124. ER123_decision.md gives the continuation record.

## Offline reproduction

Extract the archive and enter ER123. With Python 3.10 or newer and assertions enabled, run

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare standard output with results.txt. No downloads or third-party packages are needed. The driver verifies the included source hashes against the index, replays the original R07 and R10 scripts stored as text, checks the R01 and R10 inputs and runs the five modules.

| File | Scope |
| --- | --- |
| identity123.py | Occupant ambiguity, permutation words, cycle condition, witness prefixes and shell support |
| frame123.py | Exact matrix cancellation, History multiplicity and endpoint input requirements |
| contact123.py | Alignment of ports, cube coloring, local dependence, detour lengths and sign parity |
| flux123.py | Exhaustive three-site averaging supports and independent-step control |
| feedback123.py | Structural equality cases with the common stress rule on three and four sites |

## How to interpret the checks

The finite tests supplement the proofs. The support enumerations use possible nonzero positions in a symmetric stochastic matrix. They impose no numerical weights on the contact. The independent-step comparison allows schedules that the feedback calculation excludes. The feedback checks allow every assignment of equal flips to equal stress classes, an overestimate of what a single physical cutoff could produce.

No probability follows from the number of formal cases. The PDF distinguishes binary occupancy, organizational identity, physical support, historical continuity, ER strength and a measured propagation speed.

## Sources

ER123_sources.tsv indexes all 82 page references to xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each reference uses the full source file digest and a line range. Local source copies were checked against the pinned digest inventory. inputs.sha256 records the external baseline, roadmap and prior reports, which are unnecessary for replay. SHA256SUMS.txt covers all archive files except itself. The manuscript and repository remain unchanged.
