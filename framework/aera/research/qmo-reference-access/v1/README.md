# GR QMO source lookup v1

Use [INDEX.json](INDEX.json) and [lookup.py](lookup.py) to read the evidence behind two historical reference names. Each lookup returns the source text, three object records, the conditions on their graph edges, and the questions that remain open. It runs offline in a checkout of this repository. It reads only the tracked text files. No historical database or alternate source directory is required.

Run from the repository root with Python 3.12. Quote each handle so the shell passes it literally.

    python -I -B framework/aera/research/qmo-reference-access/v1/lookup.py '@genesis_gr_equivalence'
    python -I -B framework/aera/research/qmo-reference-access/v1/lookup.py '@canonical_quantum_field_handoff'
    python -I -B framework/aera/research/qmo-reference-access/v1/lookup.py --check

## Genesis and general relativity

The three records are `@integration_genesis_gr_roundtrip`, `@integration_genesis_gr_time_shell` and `@integration_matched_source`. Edges 75469–75471 preserve these results on their stated domains.

The Time Shell must be defined on the admitted input and return data in the matched smooth domain. Assume an invertible smooth frame, metric compatibility and the stated torsion restriction. Retain the original matter fields, an independently specified source, boundary data, units and conventions. Evaluation and lifting then undo each other on the represented objects. They commute with the admitted operations, so zero of a represented residual is preserved and reflected as in r19 (2.83). This gives no inverse of the entire native state and no construction of missing sources or unmatched histories. At (2.233) the explicit variation can cancel the metric term. An integral constraint tested on a finite set of variations need not imply local stationarity.

Read the [translation proof](../../../../../api/gr-qmo/checkpoints/expanded/Genesis_GR_Translation_Closure/DERIVATION.md), [Time Shell report](../../../../../api/gr-qmo/checkpoints/expanded/MK43_Graviton_TimeShell_Handoff_v0_1/REPORT.md) and [r19 gravity chapter](../../../r19/edition/chapters/0002-Gravity.md).

## Quantum field handoff

The three records are `@field_level_handoff_theorem`, `@spectral_measurement_projection` and `@native_probability_preservation`. Edges 75472–75474 record compatibility under their individual premises.

T1–T3 and the prior layers supply the ten entries, types and compatibility required by Definition 4. This gives membership in the field input class. Under A12 a self-adjoint observable on a Hermitian fiber has the required orthogonal spectral projections. For a normalized state the assigned probability is the squared projected norm. In the optional quantized representation, norm preservation requires the sector isometry. Reduction requires a specified physical channel preserving trace. The latter two registry objects leave their equation fields empty. Their actual statements appear in the cited source spans.

These results do not construct a common interacting state, its observable map, a vacuum, compatible dynamics, asymptotic channels or universal scattering. The [r19 graviton chapter](../../../r19/edition/chapters/0001-Graviton.md) discusses the optional Fock realization. The [r19 quantum chapter](../../../r19/edition/chapters/0003-Quantum.md) states the Born rule and its requirements at (3.231).

## What the check verifies

Version 1 binds the [source register](../../../../../api/gr-qmo/registry/constructions/UV_HORIZON_RESTORATION.json), [canonical text](../../../../../api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md) and [object view](../../../native/README.md) from [the ER200 comparison baseline](https://github.com/xApologies/MK-ULTRA/commit/e0f122e8ec0455d3c88760ef0ca9913a1984c966). The command checks both names, all eleven registered source spans, four supporting checkpoint passages and six object and edge bindings. File hashes use the original bytes. Span hashes use one-based inclusive lines joined with LF between lines after UTF-8 decoding.

The two names remain scoped references in the historical registry. This reader leaves the canonical graph, registry and r19 unchanged. A successful check confirms retrieval and identity. It does not establish additional physical results.
