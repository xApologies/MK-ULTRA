# aera | ER97 | Closed network calculation

This is the reproducibility companion to aera_ER97_Closed_Network.pdf. The note is separate from frozen r19. Nothing here updates a repository, selects a History, fits a coefficient or evaluates a physical metric from a chosen target.

## Run locally

Use Python 3.10 or later with SymPy. The recorded run used Python 3.12.16 and SymPy 1.14.0. From the extracted ER97 directory run

```sh
python -B -u verify.py
python -B forecast.py --case ER96_example.json
```

The programs use local files only. The first command runs component_checks.py in a separate process, checks the forecast and compares the fixture against the two marked linear responses reconstructed from the graph. A failed check raises an exception. The second command predicts the two edge blocks using only the supplied JSON. See results.txt for the recorded checks. SHA256SUMS.txt contains digests of the other files within this directory.

## The interface

The two basis directions are X₁ and X₂. A triple [a,b,c] stores bilinear entries [11,12,22]. It means a x² + 2b xy + c y² on x X₁ + y X₂. The middle entry is half the polynomial coefficient. Keep the same ordered, oriented marks, common gain and physical units everywhere. Use exact integers or quoted fractions such as "5/7". JSON floating point numbers are rejected.

| Key | Input needed before opening |
| --- | --- |
| 1-2, 2-14, 14-15, 14-13 | Each key supplies a closed ER edge triple. Include the gain, the weight and both orderings. Currents and single-direction readings are insufficient. |
| rho_X | Positive ratio w′(1,15) w(2,14) / [w(1,2) w(14,15)] |
| rho_Y | Positive ratio w′(1,13) w(2,14) / [w(1,2) w(14,13)] |
| closed_ER | Optional triple of the entire closed ER block for A. A total with phase, background or other unseparated contributions is unsuitable. |

Output P_X is the added 1–15 metric block and P_Y the alternative added 1–13 block. L evaluates P_X on Z = 2X₁ + X₂. The scalar h is the mixed entry of P_Y minus P_X. It is only the ER contribution in this convention. Without closed_ER the program omits A.

The calculator requires real linear readings on a four-edge tree. It factors the central form, checks the neighboring factors in both possible orders, and divides the polynomial products exactly. An identically zero central form calls for more data and the alternate walk test on p. 9. The local test does not check extension to a larger graph, consistency of the optional total with the four terms, physical units, causality, signature, admissibility or persistence through the actual event. The two proposed links are alternatives. If the old readings change, use the full endpoint contractions on p. 7.

## Reproduced historical example

The supplied fixture replays the ER96 site-potential example per common gain. It uses the earlier unit conductances and weights, zero common mean and a passive permanent contact 0 on both marks. For each basis direction the two bead offsets are +1/2 and −1/2, obtained from zero added drive on contact 0. The two candidate weight ratios are one only in this example. The optional contact is idle, which allows a nonzero applied drive.

The reconstructed (A,L,h) per gain is (1129483/2178, −16043/726, 305/363). No switched measurement is present in the fixture. The direct endpoint calculation is used only for validation.

## Scope of the tests

- Arbitrary symbolic linear readings and independent weights test the local factor cancellation, mixed term and basis transformation. The contact matrix check verifies the common term cancels from work.
- component_checks.py tests the reference transformation for A, L and h. An independent symbolic calculation tests the free changes of covectors on p. 12. Those changed covectors are outside the extra site-potential law. The code also compares 132 internal distances in each of the three configurations.
- An independent elimination on the earlier unit graph tests the ER96 ratios, completed square and both exact endpoints of the range on p. 13. These offsets range over a diagnostic family, including distinct complete applied drives.
- Every possible vanishing-row pattern for the two ER96 profiles is exercised. There are 13 choices per bead, consisting of no zero or a single zero among 12 sites. The code uses exact integer representatives and tests two gain signs and both partners. Out of 676 checks, 100 have a zero endpoint. The remaining 576 use nonzero odd walks of lengths 3, 5, 7 or 9. The algebra on p. 9 explains why the check extends to every allowed offset. This is a finite graph test, with no count of native physical histories.
- Seven inconsistent or malformed inputs test error handling. The forecast is conditional even if every test passes.

## Provenance

Use source_map.tsv for the note's 108 citation locations. Each row gives the page of ER97, the cited label, repository path, one-based inclusive line span where applicable, SHA-256 of the entire source file in the handoff, and the pinned GitHub link. Report references use their own internal page numbers. See SOURCES.md for the scope of the provenance checks. The cited earlier reports remain subject to the ER96 corrections.

