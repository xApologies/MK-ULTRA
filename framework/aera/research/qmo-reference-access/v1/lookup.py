"""Retrieve pinned source evidence, including qualifications, for two scoped GR QMO references."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

VERSION = "ccfff658b4ffd7012e458d74c519c951481fd401c8a3638bbcac08e67e7c1fce"
REGISTRY = "api/gr-qmo/registry/constructions/UV_HORIZON_RESTORATION.json"


def require(test, message):
    if not test:
        raise ValueError(message)


def retrieve(root, index_bytes):
    require(sha256(index_bytes).hexdigest() == VERSION, "unexpected v1 index hash")
    index = json.loads(index_bytes)
    lines = {}
    for rel, binding in index["files"].items():
        path = (root / rel).resolve()
        require(path.is_relative_to(root), "path outside checkout")
        require(path.is_file(), f"missing source {rel}")
        data = path.read_bytes()
        require(len(data) == binding["bytes"] and sha256(data).hexdigest() == binding["sha256"],
                f"file mismatch {rel}")
        lines[rel] = data.decode("utf-8-sig").splitlines()

    def extract(span):
        start, end = span["lines"]
        rows = lines[span["file"]]
        require(0 < start <= end <= len(rows), "invalid span")
        text = "\n".join(rows[start-1:end])
        require(sha256(text.encode()).hexdigest() == span["span_utf8_lf_sha256"],
                f"span mismatch {span['file']} {start}-{end}")
        return dict(span, text=text)

    registry = json.loads("\n".join(lines[REGISTRY]))
    source = registry["restricted_references"]
    require(registry["revision"] == index["revision"], "wrong revision")
    require(set(source) == set(index["references"]), "reference set differs")
    edges = {e["id"]: e for e in registry["edges"]}
    result = {}
    for name, record in index["references"].items():
        registered = source[name]
        require(all(registered[k] == record[k] for k in ("status", "meaning", "open")), "scope differs")
        require([b["target"] for b in record["bindings"]] == registered["targets"], "target mismatch")
        spans = [extract(s) for s in record["evidence"]]
        expected = [("api/gr-qmo/" * (s["scope"] == "qmo") + s["path"], s["lines"], s["span_utf8_lf_sha256"])
                    for s in registered["sources"]]
        observed = [(s["file"], s["lines"], s["span_utf8_lf_sha256"]) for s in spans if s["role"] == "source"]
        require(observed == expected, "citation map differs")
        bindings = []
        for b in record["bindings"]:
            row = lines[b["object_file"]][b["line"] - 1]
            require(sha256(row.encode()).hexdigest() == b["line_sha256"], "object row mismatch")
            obj = json.loads(row)
            edge = edges[b["edge_id"]]
            require(obj["object"]["handle"] == b["target"] and edge["id"] in obj["incoming"],
                    "object and edge disagree")
            require(edge["source"] == "@native_uv_completion" and
                    all(edge[k] == b[k] for k in ("target", "relation", "condition")), "edge scope differs")
            witness = extract(b["witness"])
            require(witness["text"] == f"{edge['source']} {edge['relation']} {edge['target']}\n{edge['condition']}",
                    "canonical condition differs")
            bindings.append(dict(b, object=obj["object"], witness=witness))
        result[name] = dict(record, evidence=spans, bindings=bindings)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", nargs="?")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[5])
    parser.add_argument("--check", action="store_true", help="verify both references and print a short receipt")
    args = parser.parse_args()
    if args.check == bool(args.reference):
        parser.error("select one quoted reference or --check")
    try:
        results = retrieve(args.root.resolve(), Path(__file__).with_name("INDEX.json").read_bytes())
        if args.check:
            response = {name: {"status": r["status"], "targets": len(r["bindings"]),
                               "sources": sum(s["role"] == "source" for s in r["evidence"]),
                               "checkpoints": sum(s["role"] == "checkpoint" for s in r["evidence"])}
                        for name, r in results.items()}
        else:
            require(args.reference in results, "unknown reference")
            response = {args.reference: results[args.reference]}
    except (ValueError, OSError, IndexError, KeyError) as error:
        parser.error(str(error))
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(response, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
