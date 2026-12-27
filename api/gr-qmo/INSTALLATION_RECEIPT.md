# Current GR/QMO installation check

The local edition contains 2,397 stable objects, 74,191 active typed connections,
12,355 source occurrences, 14 unchanged checkpoints and 116 current native
definition records. All 28 conditioned integration dependencies remain present.
SQLite and the dependency index agree. The graph has zero dangling endpoints.

Compared with the previous local edition, 116 object rows changed. The active
graph retains its persistent IDs across 28 direction corrections in 14 pairs
and 21 other record metadata updates. The 1,266 retired IDs remain accounted
for in the [review history](registry/REVIEWED_EDGE_CHANGES.json). No new IDs
were introduced. The active graph formerly had 75,457 edges.

[Validation counts](api/GR_QMO_API_FULL_CURRENT/GR_QMO_VALIDATION_REPORT.json)
come from running the local suites, including the clean database reconstruction,
upgrade from the preserved dependency checkpoint, all 116 current definition
queries, the installation tests and the five inherited regression suites.
The regular-completion suite is reference-only. The exact-rational and geometric
fixtures check conditional formulas and their boundaries. They do not attest
physical realization or validate stronger scientific claims.
