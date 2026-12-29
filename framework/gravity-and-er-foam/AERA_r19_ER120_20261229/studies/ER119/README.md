# aera · ER119 · Offline checks

The 13-page report is aera_ER119_Lock_and_Retained_Boundary.pdf. Pages 2–4 set out the T4 tests, pages 5–7 distinguish joint and separate formation, pages 8–10 evaluate the shell and retention criteria, and pages 11–12 compare archived numerical records. ER119_decision.md gives the result and next research question.

## Replay

Extract the archive and enter ER119. Use Python 3.9 or newer with assertions enabled. The checks require only the standard library. They operate without repository access, a network or a simulation package.

```sh
python -B verify.py
```

For file integrity and an exact output comparison with GNU utilities, run

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > ../replay.txt
diff -u results.txt ../replay.txt
```

## Reading the data

- port_counts.tsv enumerates the conditional model on page 9. A position [ij,k] gives row, column and height. The word none indicates no core on that side of the joint object. The A0, A1, B0 and B1 columns count shell neighbors on the indicated host. q_sum adds A0 and B0. These are derived incidence counts only. The source does not say that these 24 configurations are actual T5 traversals.
- verify.py checks coverage of all report pages and reruns the supplied R10 verifier on the four-host square. The R01 input, ordered port labels, contact and chirality roles are checked before the new tests.
- identity119.py verifies the seven indexed text files in records, the earlier C03 binary equations on the relevant subgraphs, a sample of independent recurrence periods, all subsets of the four count coordinates and the uniform bit contrast of each raw cube.
- support119.py tests the column projections, connected subsets and the two orders of lift and gluing. It also enumerates hypothetical supersets of the filled vertices. These graph tests do not add physical organization to any null.
- root119.py checks the full and restricted symmetry groups in the conditional singleton proof. boundary119.py reconstructs and checks every row of port_counts.tsv and compares the two families after merging at P1.
- controls119.py compares the three deposited T0–T7 ledgers. It uses exact rational arithmetic on the written gains to test the sign of a repeated fixed-target update. No archived gain is used for Genesis. The reconstructed runner and the older scaffold are included as source text and are never executed.
- array119.py reads the original archived T5 tensor directly from its NumPy ZIP representation and recomputes all neighbor contrasts. It checks every entry against the stored field. This tests that array and that rule only.

## Provenance

ER119_sources.tsv contains 94 page-linked passages pinned to xApologies/MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. The build checked each line range and digest against the pinned sources and compared PDF links with the resulting index. array_source.tsv identifies the binary source independently. Unbundled online passages require repository access. The original record names and historical terms are preserved for comparison. inputs.sha256 identifies the external predecessors, including the roadmap, frozen r19 and ER118. For the enclosed files use SHA256SUMS.txt. No part of r19 or the repository has been edited.
