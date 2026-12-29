# aera · ER111 offline verification

Read the enclosed research note and ER111_decision.md for the findings and their scope. The finite tests use comparisons, exact integer counts, rational ranks and symbolic identities. No physical calibration is used.

## Reproduction

Extract the archive, enter ER111 and use Python 3.9 or newer with assertions enabled. No network or external packages are needed. The runner executes the enclosed original R10 script after matching its digest against the source index.

```sh
python -B verify.py
```

The expected output is results.txt. On a system with GNU core utilities these commands verify all enclosed files and compare a new run.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
```

## Files

- contact.json and R10_verifier.py.txt are original R01 and R10 inputs. The four hosts A,B,C,D are NW,NE,SE,SW. Use the ER107 chart alignment. The seam order is P1 = AB, P2 = DC, P3 = AD and P4 = BC.
- incidence111.py compares counts from actual sets of chart neighbors to Dᵀ P D, including all 16 registers and 32 additions. Matrix entries are counts. Ranks are over the rationals. The four ordered role combinations are separated as an information test.
- descent.py compares exact pairwise projection against retaining a relation if any or if every representative passes. The total test refers to chart adjacency, with no guessed physical permissions.
- partition111.py enumerates all 4,140 partitions of eight occupied positions. It intersects available target classes for every member of each source class. Common support is only necessary in general. In the surviving cases the destination at each site is unique. An independent construction in verify.py checks the same 16 return patterns and writes local_returns.tsv with the --table option. A label such as B01 means the tagged B[01] site. The plus sign groups an equivalence class. Entries are conditional on the local normalized model on page 6.
- response.py compares the historical single-step stress decisions and the resulting parity pattern. Integer ranks encode the order of unknown quantities, including ties. verify.py separately checks P1’s complement rule when the incoming affinity differs, the local dependency bound and the effect of retaining a distinguishing input.
- ER111_sources.tsv indexes 70 linked passages in the PDF. It includes page numbers, revision-pinned paths, line ranges, full file digests and repository links at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Source files were checked against the retained manifest. Reviewing them requires access to the repository. The historical phase and relaxation documents are distinguished from the frozen paper in the report.
- inputs.sha256 identifies separate external research inputs. The roadmap copies have different file encodings with matching text and rendered pages. SHA256SUMS.txt covers the archive contents apart from the manifest itself.

Use python -B verify.py --table only in a working copy if you want to rewrite the table. Default replay is read-only.
