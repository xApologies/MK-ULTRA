# Read the current GR/QMO from a chat

This is a read-only text view of the [maintained registry](../../../api/gr-qmo/00_START_HERE.md). Its [source hashes](source.json) identify the exact version. The reconstruction attached to r19 belongs to an older edition.

1. Find a handle in [handles.tsv](handles.tsv). Its file and one-based line locate the full object, the maintained revision where present, and the IDs of its incoming and outgoing connections. Canonical line numbers refer to the [canonical text](../../../api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md).
2. For an edge ID n, read file number floor((n − 1) / 500) in [edges](edges/), padded to three digits. Search for the exact ID. For example, ID 522 is in [001.jsonl](edges/001.jsonl). Retired IDs leave gaps. An ID is never a line number.
3. Preserve source, relation, target, origin and metadata together. Conditions on an integration edge apply to the stated use. A graph connection by itself does not prove an implication.

All 2,397 objects, 116 maintained revision records, 74,191 active typed connections and 12,355 source occurrences were checked against the public inputs. The text view allows direct reading without retrieving the large Git LFS dependency file. For programmatic execution, use the native package with Git LFS.
