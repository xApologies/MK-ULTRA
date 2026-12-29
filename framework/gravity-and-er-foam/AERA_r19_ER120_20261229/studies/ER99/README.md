# aera · ER99 · Space, clock and propagation

Vera with Astraeus for Genesis · 28 December 2026

Read the 14-page PDF and ER99_decision.md. The research note is separate from frozen r19. It records conditional constructions and explicit failures. No native physical clock or propagation coefficient is assigned by the software.

## Reproduce

From the extracted ER99 directory with Python 3.10 or later and SymPy installed, run

```sh
python -B -u verify.py
```

The recorded run used Python 3.12.16 and SymPy 1.14.0. The suite runs offline, produces 66 PASS lines and raises an exception on a discrepancy. Compare with results.txt. Check SHA256SUMS.txt with `sha256sum -c SHA256SUMS.txt` on compatible systems.

## Components

- returns.py reconstructs the exact-length walks on the four named comparisons, checks the 96 site and slot states, tests the clock decomposition and replays positive and negative software controls. walks.tsv contains 28 routes. Columns give the schedule, count convention, signed displacement and all 13 visited sites. The first move uses slot zero.
- winding_check.py verifies a primitive cycle basis, invariance under all vertex phase relifts and the reduction of all 33 edge labels in one full static graph calculation.
- clock_check.py differentiates the inherited pair, verifies the phase obstruction, and checks the cone transformation including its mixed terms for a symbolic symmetric form.
- graph_check.py checks the independent labels and the historical ER90 drops. It also tests the separate normalized operator issue in the decision record.
- cone.py solves the four-slot stationary equations, verifies all 96 rows, checks the full and merged responses and enumerates all simple cycles on the two static four-contact graphs.
- ER99_sources.tsv maps every source link in the report to its file digest and line range or prior ER document. Inputs are identified in inputs.sha256 using the original working paths. These inputs are separate from the files in this package. The repository snapshot is xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772.

## Testing an independent record

The Python functions take exact rational data. Use integers or quoted fraction strings. Do not supply a desired cone as input to a clock or graph reconstruction.

1. Use a word from OOOO, XOXO or XOYO. O denotes closure of the optional contact. X and Y add the partners 15 and 13 at site 1. Only XOYO allows the optional merged count convention. The comparison requires a physical justification for this choice.
2. `returns.arcs(word, merge)` supplies the directed keys (slot, tail, head). Give every such key its independently obtained positive coordinate duration. `returns.test_clock(word, durations, merge)` returns the forced tick, synchronization vector and bounded offsets or an inconsistent arc. The reference offset cancels from all time intervals.
3. `cone.response(word, step_squared, weights, merge)` takes s squared and positive wave weights keyed once per undirected edge by (slot, i, j), using the exact orientations in returns.SUPPORT for each letter. A result outside the sufficient stability domain is withheld. This implementation tests the named four-slot programs and does not insert a winding field.
4. On a justified three-count branch only, pass that matrix, the clock result and an independent symmetric 4-by-4 covariant interval Gram in time-first coordinates to `cone.compare_cone(D, clock, metric)`. It reports both residuals and whether the fixed site is timelike. Agreement tests leading scalar forms alone. The code cannot certify that separate inputs represent the same physical family.

## Limits of the checks

The old unit graphs and the squared step 1/32 are regression data from ER93 and ER90. Synthetic rational clock and metric controls test implementation behavior only. None enters the selection of a physical branch. The proofs of the averaging bound, convergence, time equivalence, hidden translation obstruction and geometric bound are analytical. The checks verify component identities and finite examples. They do not prove the physical premises.
