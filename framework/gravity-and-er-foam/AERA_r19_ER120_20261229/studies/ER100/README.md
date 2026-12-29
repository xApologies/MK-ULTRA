# aera · ER100 · The local ER network and its continuations

Vera with Astraeus for Genesis · 28 December 2026

Begin with the 16-page note. Pages 5–11 give the mote derivation. Pages 12–15 return to the external-corridor and ER99 comparisons. Page 16 and ER100_decision.md identify a specific two-route permission test. All physical conclusions are limited by the hypotheses of the corresponding branch.

## Replay

From this extracted directory, run the following commands with Python 3.10 or later and SymPy available.

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

The archive was tested offline with Python 3.12.16 and SymPy 1.14.0. The run produces 68 PASS lines. See results.txt for the complete output. The checks cover algebra and specified finite models. They do not demonstrate that a given physical realization satisfies the hypotheses.

## Finding a calculation

- circulation.py derives the conserved subspaces and checks the directed returns, including equal-length differences at a common starting site.
- kernel_check.py tests the curvature identity, normalized two-step ambiguity, layer decoder, invisible rows, mismatch and clipping identities.
- weights.py proves the positive symmetric inversion with four indeterminate strengths. It tests the exact decoder with a symmetry-forced special case and a corrupted table.
- recover.py implements recover(rows) for a complete four-by-four table of occupied endpoint weights with exact entries on the page 9 domain. It returns the dimensionless one-step kernel A and W divided by the lower horizontal strength. Supplying data from another model does not establish that model's membership.
- layer.py uses integer minors to check cube cycles, layer observations and all 64 patterns of intermediate erasure.
- masks.py examines all 4,096 reversible supports, including disconnected ones.
- resolution_check.py compares future words for the three ER99 schedules by independent partition and pair searches. It checks all 268 arcs of the alternating model and replays the signed returns.
- wave_check.py checks the generic rank witnesses and provides recover(r,x,y,z) for the separate two-bead comparison. This inverse uses four labeled 24-site profiles and verifies all 48 equations. A failed pivot is inconclusive.

## Provenance

ER100_sources.tsv contains 57 PDF citations with file digests and pinned locations in xApologies/MK-ULTRA at revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each digest covers the entire referenced file. Multiple citations may point to the same file. The source index and PDF links were checked against the recovered local snapshot.

inputs.sha256 lists the exact frozen paper, three audit PDFs, ER97 continuity source and the ER98–99 material used to continue Astraeus’ roadmap. These are provenance records for the original workspace and do not need to be downloaded to run the suite. SHA256SUMS.txt covers the distributed package content except itself. The PDF is included for continuity. No changes were made to r19 or to the repository.

