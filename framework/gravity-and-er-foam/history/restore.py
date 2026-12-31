"""Materialize three inactive ER checkpoints in a new directory. No study is run here."""
from pathlib import Path
import argparse
import hashlib
import json
import re

HOME = Path(__file__).resolve().parent
PN = 'framework/gravity-and-er-foam'
ANCHORS = {
    "ER16": (70, "df44434fdea0df9b0dd69d14a32a39e8e50da840e5c1c0a966a31c86eea156e9"),
    "ER142": (363, "29edda0f2dcd333aab994da3aca8dbe19ef3b7c3e01c857bd5344698e42b1f7f"),
    "ER155": (981, "734f7cb6f1abe08f0c132fdc56d549cad068abc099e6a48bfe513f4019dc616b"),
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def child(base, name):
    parts = name.split("/")
    require(all(s and s not in (".", "..") and not set(s).intersection("\\:\r\n")
                for s in parts), name)
    p = base.joinpath(*parts)
    require(p.resolve().is_relative_to(base), name)
    return p


def build(source, spec):
    if "repository" in spec:
        return child(source, spec["repository"]).read_bytes()
    if "text" in spec:
        return spec["text"].encode("utf-8")
    if "lines" in spec:
        lines = child(source, spec["lines"]).read_bytes().splitlines(keepends=True)
        return b"".join(part.encode("utf-8") if isinstance(part, str)
                        else b"".join(lines[part[0]:part[1]]) for part in spec["parts"])
    require(spec == {"early_index": True}, "Unknown operation")
    columns = ["id", "pages", "document", "title", "anchors", "interactive"]
    p = source / PN / "AERA_r19_ER33_20261227/sources/ER16_records.json"
    records = json.loads(p.read_bytes())
    rows = ["id\tpages\tpath\ttitle\tr19_and_earlier_sources\tinteractive\n"]
    for item in records:
        rows.append("\t".join(str(item.get(k, "")) for k in columns) + "\n")
    return "".join(rows).encode("utf-8")


def recover(repo, out):
    require(not out.exists() and not out.is_relative_to(repo), "Use a new directory outside the checkout")
    pending = {}
    for key, (count, pin) in ANCHORS.items():
        recipe = json.loads((HOME / (key + ".json")).read_bytes())
        names = recipe["inventory"]
        checksum = "".join(names).encode("utf-8")
        require(sha(checksum) == pin and len(names) + 1 == count, key)
        folder = child(out, recipe["folder"])
        pending[folder / "SHA256SUMS.txt"] = checksum
        for row in names:
            digest, name = row.rstrip("\r\n").split("  ", 1)
            require(re.fullmatch(r"[0-9a-f]{64}", digest), key)
            dest = child(folder, name)
            require(dest not in pending, name)
            spec = recipe["changes"].get(name, {"repository": recipe["basis"] + "/" + name})
            data = build(repo, spec)
            require(sha(data) == digest, (key, name))
            pending[dest] = data
    out.mkdir(parents=True)
    for path, data in pending.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(data)
        require(path.read_bytes() == data, path)
    print("Verified", len(pending), "files in three historical ER checkpoints")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", type=Path, required=True)
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    recover(args.repo.resolve(strict=True), args.out.resolve())
