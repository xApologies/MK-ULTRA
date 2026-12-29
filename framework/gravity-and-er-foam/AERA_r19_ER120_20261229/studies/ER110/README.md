# aera · ER110 reproducible checks

The enclosed 12-page research note gives the derivation. ER110_decision.md records the result and the continuation question. These calculations test finite implications and exact identities. They do not supply a physical Bandwidth predicate.

## Reproduce offline

Extract the archive and enter its ER110 folder. Use Python 3.9 or newer with assertions enabled. All tests use the standard library. The runner executes the enclosed R10 reference script after checking its digest against the source index.

```sh
python -B verify.py
```

The expected console output is results.txt. On a system with GNU core utilities the following verifies the files and compares the output.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
```

## Contents and scope

- contact.json and R10_verifier.py.txt are the original R01 witness and R10 verifier. The chart names A, B, C, D follow NW, NE, SE, SW. The host-to-address alignment is inherited from ER107. Port order is P1 = A0–B0, P2 = D0–C0, P3 = A1–D1, P4 = B1–C1.
- prime.py builds the T3 record, tests 2,048 edge subsets, pulls back label membership, checks the alternating lift and tests the either-exit closure. It enumerates all binary discrepancies and hand flips in cycle order P1, P4, P2, P3. The fixed-coordinate template test is stricter than retaining opposite hand labels.
- register110.py builds the quotient maps and verifies the R10 pairs, composition, occupied-site preservation and all 65 ordered construction words. register_words.tsv distinguishes the exact word from its installed set, point count and remaining structural options. “empty” denotes an empty list. Use python -B verify.py --table in a working copy to regenerate this table. Entries are structural possibilities for the fixed diagram.
- frame.py verifies group identities by free reduction without assuming that factors commute. It separately tests exact History examples and the weak orders of the stress thresholds. Integer ranks in this test stand only for comparison order.
- verify.py also checks the first-site test and the criterion for reading a site from a coarser record. The example marks test information content only.
- ER110_sources.tsv lists the 74 linked passages by page, path, source lines, full file digest and repository link. The source pin is xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. All cited source files matched the retained manifest. Reviewing those links requires repository access. Replaying the tests does not.
- inputs.sha256 identifies the separate external inputs from the ER series. The two roadmap copies differ in file encoding and agree in page text and rendering. SHA256SUMS.txt covers the enclosed files apart from itself.

The binary, order and frame comparisons are explicitly conditional. None assigns a numerical parameter to A0–B0.
