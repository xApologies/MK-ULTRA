# aera · ER112 offline verification

The research note is aera_ER112_Continuity_Through_B.pdf. The main stress test is on page 6. Pages 9–10 treat the two-step comparison. ER112_decision.md records the outcome and the ER113 task.

## Reproduce

Extract the ZIP and enter ER112. Use standard Python 3.9 or later with assertions enabled. No network or third-party packages are needed. The runner executes the enclosed original R10 verifier after matching its digest to the local source index.

```sh
python -B verify.py
```

The expected output is in results.txt. With GNU core utilities, verify the archive files and compare a clean replay.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
```

## What the checks cover

- contact.json and R10_verifier.py.txt are the R01 witness and the original R10 square calculation. verify.py checks these, all sign-product assignments, threshold clipping by order classes, and ranks of the signed count maps on the path, square and seam graph.
- boundary112.py verifies the R10 orientation, rank and sole ambiguity of signed currents under all 16 edge supports. On the hypothetical internal four-point network it compares cuts with directed paths over all 4,096 supports. This includes hypothetical bypasses that the seed chart does not supply.
- inverse112.py tests the extremal-site argument on all 64 undirected four-site supports crossed with all 75 weak orders of site values. These 4,800 cases concern incidence and order only. The proof for arbitrary finite graphs is on page 6. The script also checks the nine current-sign combinations, symbolic imbalance and stress identities, nonnegative allocation bounds and the strict flip window.
- response112.py compares polynomial expressions with exact integer coefficients and variable inputs. It checks conservation, both B currents, a two-round P1 contrast over 64 formal flip comparisons, and a different initial-content variation. The flip cases include possibilities that further guards might exclude.
- schedule112.py independently tests serial and simultaneous evaluation for two pair maps. It does not assume a selected order.
- The scripts do not assign physical values or test data from a realized ER history. All rank and order labels describe combinatorics. Results apply only under the assumptions stated in the note.

## Sources and integrity

ER112_sources.tsv lists 81 links in page order, with repository paths, line intervals and full source file digests. Paths refer to xApologies/MK-ULTRA at revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Files were matched to the retained manifest when the report was built. Consulting the linked originals requires repository access. The historical source, frozen r19, and ER53 and ER65 comparisons have separate entries. The offline replay checks the index structure and bundled source copies. It does not fetch or authenticate remote files.

inputs.sha256 identifies the external project inputs including the frozen PDF and earlier packages. These are outside the archive. SHA256SUMS.txt covers the contents of this archive apart from the manifest itself.
