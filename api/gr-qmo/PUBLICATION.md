# GR/QMO research edition

This checkout follows the maintained revision `aera-native-corridor-geometry-r01`. Its 2,397 objects have 74,191 active typed connections and 12,355 source occurrences. The 14 research checkpoints retain their original scope.

The public copy removes workstation prefixes from source locations. A path starting with `_organize` or `_inbox` identifies original evidence retained offline. The export updates package checksums and rebuilds SQLite from the same definitions and relationships. [Source and public digests](../../provenance/publication/current_delta.json) distinguish these files. Original validation and migration records describe the maintained inputs. Public verification uses the current manifest and a clean database rebuild. Keep all hypotheses, including the conditions on the 28 integration edges, when using the graph.

The optional historical migration test requires the exact private predecessor database and its review. The comparison checks the original SHA-256 digests before comparing records with workstation prefixes removed. A clean build needs neither historical file.

## Work offline

Use Python with SymPy and NumPy installed. From this directory run

```text
python -B mk43.py status
python -B mk43.py verify
python -B mk43.py object @native_graviton_dispersion --limit 5
python -B mk43.py object @unit_string --limit 5
python -B mk43.py object @mass --limit 5
python -B tests/test_installation.py
python -B tools/run_regressions.py
```

The full dependency index must be present as file content, including in a
checkout using Git LFS. On Windows, use a short local temporary directory for
the regression suites if the inherited checkpoint paths exceed the system limit.

## Provenance and preservation

[Edition bindings](PUBLICATION_EDITION.json) identify the source and prior
manifest hashes. The [previous edition records](registry/history/complete-v1/)
retain the earlier acquisition history. The [nested recovery reports](registry/history/recovery-05/)
are historical snapshots. The active API has its own refreshed release manifest,
checksums, validation report and member list. The top-level manifest seals
this research copy. Source locations in the evidence may refer to inputs retained offline.

As in the preceding repository edition, [42 inactive API 4.3 files](registry/OMITTED_HISTORICAL_MATERIAL.json)
remain in the original source archive and workspace. The local source list
and verifier use the ten installed source documents and the omission record.
The 14 preserved research checkpoints are independent of this omission.
