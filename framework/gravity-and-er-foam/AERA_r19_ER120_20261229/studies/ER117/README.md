# aera · ER117 · Reproducible checks

The report is aera_ER117_Realized_Occupancy.pdf. Pages 2–3 derive the registration constraints. Pages 4–7 distinguish the structured update from the closure and identity tests. Pages 8–11 test the environmental readings and the implications for Bandwidth. ER117_decision.md contains the findings and the next roadmap question.

## Replay

Extract the archive and enter the ER117 directory. Run Python 3.9 or newer with assertions enabled. No network or third-party packages are required for verification.

```sh
python -B verify.py
```

To verify integrity and compare the expected result using GNU utilities, use

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > ../replay.txt
diff -u results.txt ../replay.txt
```

## Interpretation

- verify.py checks report page coverage, the digests of the bundled R01 and R10 files, the original contact matrices and the R10 joins. It executes the retained R10 source with its own assertions.
- structure117.py compares the finite R10 equivalence relation, raw patterns, count information, occupied subsets and host reachability. It checks all 65,536 tagged subsets for each of eight available P1 extensions and rebuilds registers117.tsv. Its internal indices 0 to 3 correspond to P1 to P4.
- registers117.tsv uses four digits in P1–P4 order for join membership and A–D order for the four degrees. Read these as text to preserve leading zeros. A dash denotes no labels. The unfixed column temporarily drops the inherited hand assignments for the null-constraint test on page 2. With inherited hands fixed there is one raw assignment in every row. Reachability includes each host itself and allows ordinary undirected walks for this test only.
- updates117.py checks exterior paths using symbolic host traversals, with no metric weights assigned. It tests the projection statements on a finite additive group of three elements, including all functions from it to itself, and checks corridor inclusion and the conditional feedback argument. These finite examples check proofs. They are not proposed physical actions.
- tile117.py reads all 224 words of the stored tensor as bit patterns. It checks each selection of the seven channels on every ordered pair of the four chirality and persistence slices. The file is the original tensor without a new hand encoding or coefficient.

## Source record

ER117_sources.tsv gives 84 pinpoint references to xApologies/MK-ULTRA at commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Source file digests and line ranges were compared to the retained materials at build time. PDF hyperlinks were compared to the resulting index. Opening the unbundled sources requires repository access. tensor_sources.tsv records the original tensor and its identical archived copy. inputs.sha256 identifies external predecessors and controls, including ER56, ER62, ER88 and ER116. SHA256SUMS.txt covers the enclosed files other than the checksum list itself. Frozen r19 remains unchanged.
