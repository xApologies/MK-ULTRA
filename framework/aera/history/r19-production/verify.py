"""Verify historical software records. Never import, write or run a recovered member."""
import argparse, csv, hashlib, json
from collections import Counter
from pathlib import Path


def sha(blob):
    return hashlib.sha256(blob).hexdigest()


def require(test, label):
    if not test:
        raise ValueError(label)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("r19", type=Path, help="Path to the frozen r19 public source export")
    root = parser.parse_args().r19.resolve()
    meta = Path(__file__).with_name("production.json").read_bytes()
    require(sha(meta) == "88aa02c1ea122079e7e0c40091564a3fec9d8325ab7f155892e28b0485cc88af", "production.json")
    doc = json.loads(meta)
    members = doc["members"]
    index = root / "SOURCES.csv"
    require(sha(index.read_bytes()) == doc["preprint_map_sha256"], "preprint map")
    with index.open(encoding="utf-8", newline="") as f:
        files = {r["relative_path"]: r["sealed_sha256"] for r in csv.DictReader(f)}
    require(len(files) == 7598, "preprint inputs")
    delta = doc["preprint_delta"]
    source = dict(files=files, verified_predecessor=delta["verified_predecessor"], delta=delta["delta"],
                  retained=sorted(set(files) - set(delta["delta"])), changed=delta["changed"],
                  preflight_templates=delta["preflight_templates"])
    derived = {"source.json": json.dumps(source, ensure_ascii=False, indent=1).encode(),
               "source.sha256": "".join(f"{files[k]}  {k}\n" for k in sorted(files)).encode()}
    counts = Counter()
    for name, row in members.items():
        if name in derived:
            payload = derived[name]
        elif "r19" in row:
            ref = (root / row["r19"]).resolve()
            require(ref.is_relative_to(root), name)
            payload = ref.read_bytes()
        elif "same_as" in row:
            original = members[row["same_as"]]
            require(row["sha256"] == original["sha256"], name)
            payload = original["text"].encode()
        elif "text" in row:
            payload = row["text"].encode()
        else:
            require(row["method"] == "requires private predecessor data", name)
            counts["external_data_references"] += 1
            continue
        require(sha(payload) == row.get("recorded_sha256", row["sha256"]), name)
        if sha(payload) == row["sha256"]:
            require(len(payload) == row["bytes"], name)
            counts["byte_exact"] += 1
        else:
            require(row["method"].startswith(("browser paths", "remove fallback", "prefix only")), name)
            counts["path_adaptations_or_excerpt"] += 1
    require(counts == {"byte_exact": 54, "path_adaptations_or_excerpt": 6, "external_data_references": 4},
            "record coverage")
    print(json.dumps(counts, sort_keys=True))


if __name__ == "__main__":
    main()
