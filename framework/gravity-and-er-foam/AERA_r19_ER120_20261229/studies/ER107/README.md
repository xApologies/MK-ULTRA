# aera · ER107 companion

Start with aera_ER107_Corner_Selection.pdf. The first four pages show both original drawings, the two paths and the address calculation. Pages 5–8 compare possible rules and seam maps. Pages 9–12 derive the invariant and test its loss under Resolution. Pages 13–15 state the decision against frozen r19 and the next test.

## Reproduce the finite checks

Extract the entire ER107 folder and open it in a terminal. Use Python 3.9 or newer with assertions enabled. The checker uses only the standard library. It requires no network access. The two source images are compared by digest against R01 receipts. Their interpretation as clockwise and counterclockwise is an explicit human transcription also supported by the canonical API, not automated image recognition.

```sh
python -B verify.py
```

On a system with GNU core utilities, these optional commands verify the files and compare the output.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
```

## Reading the data

- assignments.tsv contains all 256 combinations for the proposed directed lap A to B to C to D to A. Read digit strings as text, including initial zeroes. The first mask lists seams AB, BC, CD, DA. A 1 chooses the other occupied site after comparison with the column mirror. The second lists hosts A, B, C, D. A 1 opposes that host's pictured order. The next four fields give the visited sites, then 1 means all matches close. Every row is recomputed by verify.py.
- roles.py enumerates local choices with and without an incoming mark. charts.py tests every square permutation. incidence.py checks ordered displacements, determinant signs and the directed quotient. arrows.py reads the two cycles, checks the choices and adds an optional comparison using a common planar tiling. That additional drawing assumption plays no part in the main conclusion. verify.py also tests all port alignments, both circuit directions and both extensions of the direction observable.
- originals contains byte-identical R01 images and their source receipt list. The R01 witness and R10 verifier are included as contact.json and R10_verifier.py.txt. The verifier is reference text only. The checker independently reconstructs the registered incidence order.
- ER107_sources.tsv maps each PDF source link to the path, line interval if applicable and complete file digest at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Reference to the API or a historical work layer is limited to the specific claim identified in the PDF.
- inputs.sha256 records the 24 prior project inputs checked in the working environment. These prior files are outside this archive. SHA256SUMS.txt covers the contents included here, apart from the manifest itself.
- ER107_decision.md gives the continuation record and proposed ER108 question.

The finite tests establish mathematical implications for the stated records. They do not instantiate a physical transition, measure a coefficient or verify the full theory.
