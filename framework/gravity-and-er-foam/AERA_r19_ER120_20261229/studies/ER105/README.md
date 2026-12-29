# aera · ER105 · The four-seed circulation

Vera with Astraeus for Genesis · 28 December 2026

Start with aera_ER105_Four_Seed_Circulation.pdf. Pages 1–5 recover the square, internal paths and the distinct counts. Pages 6–9 give the transfer obstruction, an alternative boundary test, History and orientation. Pages 10–12 test a phase representation and what survives Resolution. Pages 13–14 examine a separate shared-inventory hypothesis. Pages 15–16 apply the Helicon conditions and specify the next calculation. ER105_decision.md is the continuation note.

## Reproduce the calculations

From the extracted ER105 folder, with Python 3.11 or later and SymPy installed, run

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

The reference run used Python 3.12.16 and SymPy 1.14.0 with assertions enabled. No network access is needed. Expect 26 PASS lines plus intermediate counts and a completion message. The reference transcript is results.txt. The hashes in SHA256SUMS.txt cover every distributed file except the manifest itself.

## What is checked

- registered.py verifies the original R08–R10 outputs, matches R01 and R10 to the independent chart, checks the 24 static gluing orders and computes the incidence ranks. It examines all 65,536 subsets of the 16 internal square edges. Each seed retains a complete two-edge route in seven of its 16 masks. Thus 7⁴ = 2,401 subsets connect all four port pairs. These are possible edge sets in a graph test, without probabilities.
- seed_graph.py enumerates every simple circuit both before and after identifying each seam. It verifies the two coordinate orders, the lack of realized-to-realized elementary edges, the failure of a global exchange of local ports, the common-chart counts, all 16 bijection tables and all 256 changes of corner convention across those tables.
- relations.py checks the trace formula on all 65,536 combinations of four binary two-by-two seam relations. This enumeration concerns the occupied witness choices and is separate from the internal edge test. Of these tables, 33,159 admit no returning choice. Unknown entries cannot be supplied as exclusions. This file also tests the equitable partitions and invertible cancellation using a finite permutation example.
- halfturn.py checks the 384 relabelings of seeds and ports, the shift modes and all 6,561 directed support patterns on the fixed eight-cycle. The two shifts are the only cases meeting the exact two-step sign constraint.
- modes.py checks the spectral criterion against an independent characteristic discriminant for 20,736 integer controls. It verifies the two independent real vectors, nonzero phase current and rejection of deliberately broken repetition. The proof for arbitrary positive real weights is on p. 11.
- lap.py checks the historical averaging identities symbolically. It also checks marginal bounds and a joint difference bound for two marked routes starting at A only. These additional controls use free inventories without universal origin return. If a marked route has successive sends aᵢ and intermediate stocks Mᵢ, the smallest possible surviving amount is max(0, Σaᵢ − ΣMᵢ) and the largest is min aᵢ. At each step use the overlap interval of two subsets of the current inventory, then iterate. The joint control compares 7,934 attainable pairs on 1,136 integer ledgers.
- origin.py adds the simultaneous return of every portion to its starting seed. It enumerates 84 closed walks of four steps including waits and checks 2,256 exact allocations including every intermediate store and directed send. Its F and R cover all starting seeds together.

The integer controls, symbolic variables and choice of route orientation are mathematical checks. They supply no physical coefficient, permission, mode or phase interpolation. The positive-weights hypotheses have separate roles in each comparison.

## Sources

ER105_sources.tsv indexes all 91 pinned references by PDF page, line range, whole-file SHA-256 digest and URL. The repository is xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. The records folder contains 24 unchanged archival files indexed by records.tsv. The eight original Fusion inputs in fusion are covered by fusion.sha256. The full paper, audits and earlier ER files are identified in inputs.sha256. These 20 paths belong to the originating workspace and are unnecessary for offline replay. No changes have been made to the frozen paper or repository.
