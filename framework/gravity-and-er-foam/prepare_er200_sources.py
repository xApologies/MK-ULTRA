"""Materialize ER200 study inputs from the active repository without changing the checkout.

See ER200_REPLAY.md. Run under Python 3.11 or newer. No fetching, imports of
project modules or execution of the studies occur here.
"""
from pathlib import Path, PurePosixPath, PureWindowsPath
from urllib.parse import unquote, urlsplit
import argparse
import csv
import hashlib
import json
import os
import re

HISTORY = "0d67fad8e0a94ae091d23935a94f77f383888861"
API = "api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md"
NATIVE = "framework/aera/native/"
REPAIRS = {
    API: "canonical prefix",
    NATIVE + "edges/150.jsonl": "edge shard prefix",
    NATIVE + "objects/077.jsonl": "remove two appended incidence entries",
    NATIVE + "README.md": "restore previous closing paragraph",
}
GUIDE_END = (
    b"All 2,397 objects, 116 maintained revision records, 74,191 active typed connections "
    b"and 12,355 source occurrences were checked against the public inputs. The text view "
    b"allows direct reading without retrieving the large Git LFS dependency file. "
    b"For programmatic execution, use the native package with Git LFS.\n"
)
INVENTORIES = {
    "AERA_r19_ER120_20261229": "b93e2ae2d620a6fb80537a35019f5d1c0e20e7b0098c07acc080ba29834cc5d9",
    "AERA_r19_ER131_20261229": "c692c54780a4ef4d25ed20503593a6f2ddd3018e4a99dca35d581743c83fda5b",
    "AERA_r19_ER170_20261230": "ab3bc156fd57340af686f221664ab9931d44d511eafc198ea2b260057be42668",
    "AERA_r19_ER187_20261230": "240485b5f17893e8cf55d9a73c6e906b9b3e0f40310b43facfac9373b940ed85",
    "AERA_r19_ER200_20261230": "92cbb96459821340bd00bd1355115d1aa882d73f9a553d302caaa38273c4ec41"
}

def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, label):
    if not ok:
        raise ValueError(label)


def wide(p):
    s = str(p.absolute())
    if os.name == "nt" and not s.startswith("\\\\?\\"):
        s = "\\\\?\\UNC\\" + s[2:] if s.startswith("\\\\") else "\\\\?\\" + s
    return Path(s)


def path_of(root, name):
    posix = PurePosixPath(name)
    windows = PureWindowsPath(name)
    require(name and posix.as_posix() == name and not windows.anchor and
            ".." not in posix.parts and "\\" not in name and ":" not in name,
            "unsafe path " + name)
    p = root / name
    require(p.resolve().is_relative_to(root), "outside root " + name)
    return p


def records(p):
    with p.open("r", encoding="utf-8-sig", newline="") as fp:
        yield from csv.DictReader(fp, delimiter="\t")


def collect(base):
    pins = {}
    rows = 0
    for snapshot, seal in INVENTORIES.items():
        folder = base / "framework/gravity-and-er-foam" / snapshot
        inventory = folder / "sources/source_inventory.tsv"
        require(digest(inventory.read_bytes()) == seal, str(inventory))
        for row in records(inventory):
            name = row["repository_path"]
            key = (row["file_SHA256"], int(row["bytes"]))
            require(pins.setdefault(name, key) == key, "conflicting pins " + name)
            rows += 1
        for filename in ("sql_sources.tsv", "array_sources.tsv"):
            for t in sorted((folder / "studies").glob("ER*/" + filename)):
                for row in records(t):
                    u = urlsplit(row["link"])
                    prefix = "/xApologies/MK-ULTRA/blob/"
                    require(u.netloc == "github.com" and u.path.startswith(prefix), str(t))
                    ref, _, path = u.path[len(prefix):].partition("/")
                    require(re.fullmatch(r"[0-9a-f]{40}", ref), "missing revision")
                    name = unquote(path)
                    require(name == row.get("repository_path", name), "path mismatch")
                    sample = path_of(t.parent, row["file"]).read_bytes()
                    key = (digest(sample), len(sample))
                    require(key[0] == row["sha256"] and pins.setdefault(name, key) == key,
                            "conflicting database or array pin " + name)
    require(rows == 763 and set(REPAIRS) <= pins.keys(), "source inventory incomplete")
    return pins


def historical(name, raw, size):
    if name == API or name == NATIVE + "edges/150.jsonl":
        return raw[:size]
    if name == NATIVE + "objects/077.jsonl":
        lines = raw.splitlines(keepends=True)
        obj = json.loads(lines[-1])
        require(obj["canonical_lines"][-1] == 66570 and obj["incoming"][-1] == 75464,
                "unexpected incidence structure")
        lines[-1] = lines[-1].replace(b",66570]", b"]", 1).replace(b",75464]", b"]", 1)
        return b"".join(lines)
    if name == NATIVE + "README.md":
        return b"".join(raw.splitlines(keepends=True)[:8]) + GUIDE_END
    raise ValueError("unrecognized mismatch " + name)


def materialize(repo, out):
    root = wide(repo).resolve(strict=True)
    dest = wide(out).resolve()
    require(not dest.is_relative_to(root) and not dest.exists(), "use a fresh folder outside the checkout")
    pins = collect(root)
    pending, changed = {}, {}
    for name, (expected, size) in sorted(pins.items()):
        raw = path_of(root, name).read_bytes()
        if digest(raw) != expected:
            historic = historical(name, raw, size)
            changed[name] = dict(method=REPAIRS[name], active=digest(raw), historical=expected)
        else:
            historic = raw
        require(len(historic) == size and digest(historic) == expected, "unmatched payload " + name)
        pending[name] = historic
    dest.mkdir(parents=True)
    for name, body in pending.items():
        path = path_of(dest, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as fp:
            fp.write(body)
        require(digest(path.read_bytes()) == pins[name][0], name)
    print(json.dumps(dict(pinned_files=len(pins), source_revision=HISTORY, reconstructed=changed),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", type=Path, required=True, help="verified repository root")
    cli.add_argument("--out", type=Path, required=True, help="new private input directory")
    args = cli.parse_args()
    materialize(args.repo, args.out)
