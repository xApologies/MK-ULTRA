"""Check the inactive 4.3 evidence against repository bytes. Reads data only.
No API registration, archive extraction, network calls or local fallbacks.
"""
from pathlib import Path
import argparse
import hashlib
import json


HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parents[3]
PARENT = "api/4.3_ORIGINAL_UNCHANGED.zip"
DECLARATIONS = "api/gr-qmo/registry/OMITTED_HISTORICAL_MATERIAL.json"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(ok, label):
    if not ok:
        raise ValueError(label)


def read_under(base, path):
    candidate = (base / path).resolve()
    check(candidate.is_relative_to(base), "Escaped source reference")
    return candidate.read_bytes()


def historical_index(data):
    """Restore exact ordering and duplicated views without executing any rule."""
    record = json.loads(data)
    index = record["fields"]
    keys = index["handles"]
    rows = index["edge_records"]
    columns = record["columns"]
    check(len(keys) == len(set(keys)), "Duplicate handle")
    for i, row in enumerate(rows):
        row[0] = keys[row[0]]
        row[2] = keys[row[2]]
        rows[i] = dict(zip(columns, row, strict=True))
    for direction, a, b in [("out", "source", "target"), ("in", "target", "source")]:
        groups = {k: [] for k in keys}
        for row in rows:
            groups[row[a]].append(row)
        index["edge_records_" + direction] = groups
        index["adjacency_" + direction] = {
            k: sorted({row[b] for row in group}) for k, group in groups.items()
        }
    for field in ("reachability_upstream", "reachability_downstream"):
        index[field] = {
            keys[i]: {keys[k]: v for k, v in entries} for i, entries in index[field]
        }
    return json.dumps(index, ensure_ascii=False, indent=2).encode("utf8")


def verify(root=DEFAULT):
    root = root.resolve()
    book = json.loads(read_under(HERE, "ledger.json"))
    inventory = json.loads(read_under(root, DECLARATIONS))
    original = {r["path"]: r for r in inventory["files"]}
    check(len(original) == len(inventory["files"]) == 42, "Omission list changed")
    check(inventory["active"] is False and inventory["import_into_active_graph"] is False,
          "The evidence must remain inactive")
    check(original[PARENT]["sha256"] == book["container_sha256"], "Parent mismatch")
    check(book["active"] is False, "Unexpected activation")
    members = book["members"]
    expansion = book["expansion"]
    check(len(expansion) == len(original) - 1, "Omitted file cardinality")
    check({r["name"] for r in expansion} == set(original) - {PARENT}, "Omitted file set")
    check([r["ordinal"] for r in members] == list(range(len(members))), "Member order")
    check(len({r["name"] for r in members}) == len(members) == 63, "Member list")
    metadata = next(r for r in expansion if r["name"].endswith("/BASE_API_MEMBERS.json"))
    metadata_bytes = metadata["text"].encode("utf8")
    check(sha(metadata_bytes) == original[metadata["name"]]["sha256"], "Metadata mismatch")
    refs = json.loads(metadata_bytes)
    elements = [r for r in members if r["method"] != "directory"]
    check([x["member"] for x in refs] == [x["name"] for x in elements], "File order or member mismatch")
    for item, anchor in zip(elements, refs, strict=True):
        check((item["sha256"], item["bytes"]) == (anchor["sha256"], anchor["bytes"]), item["name"])
    for item in expansion:
        anchor = original[item["name"]]
        check((item["sha256"], item["bytes"]) == (anchor["sha256"], anchor["bytes"]), item["name"])
    seen = {}
    delta = {}
    for rec in elements + expansion:
        kind = rec["method"]
        if kind in ("repository", "slice", "append"):
            data = read_under(root, rec["repository_path"])
            check(sha(data) == rec["repository_sha256"], rec["repository_path"])
            if kind == "slice":
                data = data[:rec["bytes"]]
            elif kind == "append":
                data += rec["text"].encode("utf8")
        elif kind in ("text", "portable"):
            data = rec["text"].encode("utf8")
        elif kind == "reference":
            key = rec["member"]
            check(rec["sha256"] == members[key]["sha256"], "Cross-reference digest mismatch")
            data = seen[key]
        elif kind == "index":
            packed = read_under(HERE, "historical-index.json")
            check(sha(packed) == rec["representation_sha256"], "Index digest")
            data = historical_index(packed)
        else:
            raise ValueError("Unknown representation")
        changed = "portable_sha256" in rec
        if changed:
            check(rec["name"].endswith("/VALIDATION_REPORT_RP52.json"), "Unexpected redaction")
            check(sha(data) == rec["portable_sha256"], "Portable validation digest")
            check(len(data) == rec["portable_bytes"], "Portable validation length")
            delta[rec["name"]] = rec["sha256"]
        else:
            check((len(data), sha(data)) == (rec["bytes"], rec["sha256"]), rec["name"])
        if "ordinal" in rec and kind != "index":
            seen[rec["ordinal"]] = data
    check(len(elements) == 59 and len(delta) == 2 and len(set(delta.values())) == 1, "Scope mismatch")
    return dict(active=False, checked_files=len(expansion), checked_members=len(elements),
                exact_files=40, exact_members=58, removed_workstation_prefixes=len(delta),
                archive_container="not distributed", graph_imported=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path, default=DEFAULT)
    args = parser.parse_args()
    print(json.dumps(verify(args.repository), indent=2))

