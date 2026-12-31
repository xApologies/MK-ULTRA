# Read the current GR/QMO from a chat

This is a read-only text view of the [maintained registry](../../../api/gr-qmo/00_START_HERE.md). Its [source hashes](source.json) identify the exact version. The reconstruction attached to r19 belongs to an older edition.

1. Find a handle in [handles.tsv](handles.tsv). Its file and one-based line locate the full object, the maintained revision where present, and the IDs of its incoming and outgoing connections. Canonical line numbers refer to the [canonical text](../../../api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md).
2. For an edge ID n, read file number floor((n − 1) / 500) in [edges](edges/), padded to three digits. Search for the exact ID. For example, ID 522 is in [001.jsonl](edges/001.jsonl). Retired IDs leave gaps. An ID is never a line number.
3. Preserve source, relation, target, origin and metadata together. Conditions on an integration edge apply to the stated use. A graph connection by itself does not prove an implication.

All 2,403 objects, 122 maintained revision records, 74,229 active typed connections and 12,439 source occurrences were checked against the public inputs. The text view allows direct reading without retrieving the large Git LFS dependency file. For programmatic execution, use the native package with Git LFS.

## November restoration

The [source record](../../../api/gr-qmo/registry/constructions/UV_HORIZON_RESTORATION.json) gives the domains, hypotheses, derivations and unresolved correspondences. Only the earlier Chapter 87 and Appendix K UV arguments are superseded. The November 1, 2026 adoption and the later [repository restoration](../../../provenance/publication/qmo_restoration.json) are separate events. This revision leaves the frozen r19 text and its archived r04 reconstruction unchanged.

| Handle | Text record |
|---|---|
| `@planck_horizon_er_bound` | [objects/120.jsonl line 1](objects/120.jsonl#L1) |
| `@finite_native_bandwidth` | [objects/119.jsonl line 19](objects/119.jsonl#L19) |
| `@uv_admissible_interaction_algebra` | [objects/120.jsonl line 2](objects/120.jsonl#L2) |
| `@uv_spectral_readout_compatibility` | [objects/120.jsonl line 3](objects/120.jsonl#L3) |
| `@native_uv_completion` | [objects/119.jsonl line 20](objects/119.jsonl#L20) |
| `@black_hole_information_closure_v2` | [objects/119.jsonl line 18](objects/119.jsonl#L18) |

Read the finite-bandwidth conclusion under U0–U3. Large-volume passage has its own hypotheses. Protection of a mass kernel and existence of a readable pole are separate conditions. Applying the construction to physical History-dependent dynamics still requires a justified identification. The horizon argument counts admissible ranks. The minimal two-state specialization and the evaporation example have narrower scopes.

Two names in the adoption record have restricted correspondences. For `@genesis_gr_equivalence`, consult the matched roundtrip, Time-Shell and source entries. For `@canonical_quantum_field_handoff`, consult the admitted field input, spectral projection and probability preservation entries. Their [precise target sets and limits](source.json) keep the wider assertions open. Neither name is a global alias.

## Audit history

The [first ruling](../../../api/gr-qmo/registry/gravity_audit/first.json) and [amendment](../../../api/gr-qmo/registry/gravity_audit/amended.json) recorded 31/35 and 35/35 respectively. The [four promotions](../../../api/gr-qmo/registry/gravity_audit/promotions.json) cover 30, 32, 33 and 35. Read the [parameter registry](../../../api/gr-qmo/registry/gravity_audit/parameters.json), [prediction MK43-P32-BH-AREA-001](../../../api/gr-qmo/registry/gravity_audit/prediction.json), [model matrix](../../../api/gr-qmo/registry/gravity_audit/comparators.json) and [evidence digests](../../../api/gr-qmo/registry/gravity_audit/evidence.json) with the separate [35-item assessment](../../../api/gr-qmo/registry/gravity_audit/assessment.json).

Item 12 remains **COMPATIBLE** through identical GR predictions on the matched domain. Its scope does not establish observational discrimination. Preserve the qualifications on prospective documentation, full scattering, physical mass protection and quantitative model selection. Installing the records gives no new scientific certification.

From the public API directory, use `python -B mk43.py audit first`, `python -B mk43.py audit amended` or `python -B mk43.py audit assessment --item 12`. For the full object and directed connections, use `python -B mk43.py object @native_uv_completion`.
