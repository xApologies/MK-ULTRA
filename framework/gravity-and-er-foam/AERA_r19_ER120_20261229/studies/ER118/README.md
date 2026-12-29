# aera · ER118 · Reproducible checks

The research note is aera_ER118_The_First_Interaction.pdf. Pages 1–4 cover formation and R0 registration. Pages 5–7 test R1 and R2. Pages 8–11 examine observability, balanced paths and the two archive comparisons. Page 12 gives the decision. ER118_decision.md preserves the result and next question. The eleven fields in handoff.tsv reproduce the original output names in pipeline order. Their interpretation is an audit judgment.

## Offline replay

Extract the ZIP, enter ER118 and run Python 3.9 or newer with assertions enabled. No third-party imports or network access are required. To check the digests and repeat the run with GNU utilities, use

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > ../replay.txt
diff -u results.txt ../replay.txt
```

## What the code verifies

- verify.py checks page coverage and the two original Fusion inputs, then runs the retained R10 verifier and the finite tests. The older source labels are preserved for provenance.
- reference118.py checks the address permutations with and without retained order or an anchor. It also checks both parity cubes, their connected subsets and the minimum sizes of connected supersets. The latter are graph diagnostics. They authorize no occupancy change.
- surface118.py checks all square isomorphisms retaining adjacency, labels and the designated port. It then enumerates 16 joint relations and 16 fixed gate masks. No additional orientation or physically active patches are assumed.
- records118.py matches nine archived files to the source index, checks handoff.tsv against both pipeline contracts and compares four consecutive cumulative records. It reads the first-cycle H + H ledger with decimal arithmetic and checks selected expressions in the runner text. It never executes that reconstructed runner or copies its coefficients into the proposed family.
- transfer118.py checks the single-join kernel, gross and net algebra, the loss of pair attribution, the strict flip threshold and the simultaneous gradient identity on finite examples. The proofs for general variables are in the report. Finite integer inputs are test coordinates only.
- return118.py enumerates all 128 directed supports retaining A to B and 2,187 support and use combinations. Boolean indicators check existence in the balance equations. They cannot test the actual History of an unresolved physical system.

## Provenance and limits

ER118_sources.tsv lists 78 linked passages from xApologies/MK-ULTRA pinned at commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. Digests and line ranges were checked against the retained originals during the build. PDF hyperlinks were checked against the index. Repository access is needed to view unbundled sources online. The records directory preserves four history files, their archive manifest, two contracts, the separate reconstructed runner as inert text and its metrics. inputs.sha256 records the external predecessors and controls, including frozen r19, the roadmap and the supplied ER117 copy. Use SHA256SUMS.txt to verify the enclosed files.

The tests establish combinatorial and algebraic facts and check the archived records. They cannot establish that a physical T7 input, R1 map or R2 exchange exists at P1. No source document was revised.
