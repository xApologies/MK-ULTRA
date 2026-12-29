# aera · ER114 offline verification

Read the 16-page research note first. The main derivations are on pages 4–5 and 11–12. Pages 6–8 test conditional placements. Pages 13–14 are a separate computational control. The ER115 handoff is in ER114_decision.md.

## Reproduce

Extract the archive, enter its ER114 directory and run Python 3.9 or later with assertions enabled. The scripts use the standard library. They execute the original R10 verifier after checking its digest against the source index. No network connection, simulator or extra package is needed.

```sh
python -B verify.py
```

The expected output is results.txt. With GNU core utilities, check all files and compare a fresh transcript as follows.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > ../replay.txt
diff -u results.txt ../replay.txt
```

## What the checks cover

- registered114.py uses the original R10 quotient. It checks all 24 contact orders, edge differences of the class count, cross-host incidence pairs and the 81 combinations in which each contact is absent, base only or on both layers. Upper equivalences are mathematical tests, never new occupied Fusion operations.
- overlay114.py checks the two placement counts on a single cube. faces114.py tests conditional coordinate-face embeddings of the base with ordered null diagonals and fixed starting vertex. Its period-four control counts only coordinate faces. It chooses no physical dimension.
- rest114.py replays the ER113 rest-field test. gradient114.py checks bit parity, the 28 spatially uniform slices, the vector placeholder, the 256 binary masks and the scalar host loop. activation114.py replays the ER113 common-threshold test.
- source114.py checks polynomial identities for the independent H-v2 example. hcontrol114.py verifies archived inputs and the T0/T1 records. It compares the unscaled analytic source on each of 95,232 edges for each copy count by exact integer cross multiplication of binary32 inputs. It does not rerun the full reconstructed traversal, assign a gain or claim a physical trial.
- The scripts test finite and algebraic claims. They cannot establish that an unidentified physical map exists or prove its absence across all theories.

## Evidence

ER114_sources.tsv lists 103 linked passages at repository revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each has a file digest, page number, source line range and URL. The report build checked the cited bytes against the retained source manifest, checked line ranges and matched the embedded PDF links. Remote originals require repository access. Offline replay checks the index coverage and the included inputs.

The R01 contact and R10 verifier are unmodified. tensor_sources.tsv lists the ten repository locations for the original array, its byte-identical archived copy, vector placeholder and seven H-v2 files. The repeated tensor is stored once. The two archived short names hchi.npy and h4.npy are restored under the original member names from H2/H2.json. The H2 folder contains the index and only the inputs and ledgers needed here.

inputs.sha256 records outside source and predecessor files, including the supplied and working ER113 PDFs. The encodings differ. All 14 pages matched in text and rendered appearance. SHA256SUMS.txt covers this package except itself. No original manuscript or repository was modified.
