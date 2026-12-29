# ER108 supplementary check · H2 numerical reconstruction

Run `python -B check_h2.py` with Python 3.9+ and NumPy. This optional script is independent of the main calculation. The inputs are unchanged project records. H2_sources.tsv identifies the six local data files and the historical runner by repository path, exact SHA-256, byte count, commit and URL. The archived runner is a source reference only. No external code is loaded.

The calculation checks the numerical support of the historical twin-manifold run. Five observables at each of T1 and T2 are compared with the primary ledger. Tiny floating tolerances apply only to these ledger comparisons. Support is tested by strict positivity, without an assigned cutoff. The original T1 and T2 parameters, normalization, clipping and memory adjustment are replayed only to examine the existing calculation. None are assigned to Genesis.

For the two identical manifolds, the weighted environmental source is twice the common chirality times the load, divided by one plus twice the load. The T1 tensor gain uses operator index 0 at persistence 0. For either fixed sign that gain is positive and spatially constant. The clipped geometric mean and nonnegative increment give positive adjacency. A positive multiplier on the environmental gate preserves its zero set. The effective conductivity therefore vanishes at just one site, the corner (31,31,31) of the 32³ grid in zero-based coordinates.

The T2 coefficient carrying a neighbor's load into a site is the archived local strength times the arithmetic mean of the two endpoint conductivities divided by six. No exterior edge is added at a finite boundary. Every existing link has a positive coefficient since even the one zero site has positive neighbors. Equal loads can still give zero net exchange.

T2 is a single synchronous update. On an elementary square, the comparison of two routes via an intermediate corner assumes composition of two such edge actions with the coefficients held fixed. It tests support. It does not describe a second observed T2 step. A History update can alter the next operation, and a coarse update can realize a coordinated event. The log contains no map identifying this array with the Genesis contact.

## Original locations

- Historical runner, lines 14–23, 61–91, 109–146, 163–194, 199–245, 256–274 and 538. Lines 567–568 refer to two whole manifold states by the names A0 and B0.
- phase3_ready_pipeline.json, lines 46–75. The reconstruction uses the stated amplification and local adjacency strength. Other configuration fields are not additional tests in this T2 step.
- hydrogen_v2_manifest.json, lines 31–68 and 115. The source describes the input as a numerical topology projection and explicitly limits its physical interpretation.
- T0_T7_stage_metrics.csv, lines 1–4. The recorded inventory and mean observables are aggregate quantities.
