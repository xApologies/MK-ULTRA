"""Compare a quiescent source or restored tree with the new PUBLIC release index.

Read-only and offline. Requires verify_tree.py, recover.py and paths.jsonl.gz.
The pinned catalog verifies the manifest. This checks the tree itself, not
publication, credentials, timestamps, permissions or release data parts.
"""
import argparse
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import time


def sibling(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


v = sibling("verify_tree")
r = sibling("recover")


def intended(index, catalog):
    digest = hashlib.sha256()
    with r.opensafe(index) as stream, gzip.GzipFile(fileobj=stream) as lines:
        for line in lines:
            digest.update(line)
            name, length, h, _ = json.loads(line)
            parts = name.split("/")
            yield (tuple(parts[:-1]), parts[-1]), "dir" if h is None else "file", length, h
    if "paths_uncompressed_sha256" in catalog:
        r.require(digest.hexdigest() == catalog["paths_uncompressed_sha256"],
                  "Uncompressed index hash mismatch")


def verify(root, catalog, sha256, assets=None, quiet=False):
    path = r.local(catalog)
    pin = sha256.lower()
    c = r.catalog(path, pin)
    r.require(c.get("access") == "PUBLIC", "Catalog must designate PUBLIC access")
    folder = r.local(assets) if assets is not None else path.parent
    r.parents(folder)
    r.inspect(folder, True)
    index = folder / c["assets"][0]["name"]
    index_stamp = v.signature(r.inspect(index, False))
    r.asset(folder, c, 0, online=False)
    r.check_manifest(index, c, "")
    source = v.full(root)
    v.validate_path(source, True)
    stamp = v.signature(v.checked(source))
    counters = dict(missing=0, extra=0, wrong_type=0, wrong_size=0, wrong_hash_same_size=0)
    observed = dict(files=0, directories=0, bytes=0)
    first = hashlib.sha256()
    last = time.monotonic()
    expected = intended(index, c)
    want = next(expected, None)
    for key, kind, n, h in v.walk(source, (), first, True, stamp):
        observed["files" if kind == "file" else "directories"] += 1
        observed["bytes"] += n
        while want is not None and want[0] < key:
            counters["missing"] += 1
            want = next(expected, None)
        if want is None or want[0] != key:
            counters["extra"] += 1
        else:
            if kind != want[1]:
                counters["wrong_type"] += 1
            elif n != want[2]:
                counters["wrong_size"] += 1
            elif kind == "file" and h != want[3]:
                counters["wrong_hash_same_size"] += 1
            want = next(expected, None)
        if not quiet and time.monotonic() - last >= 30:
            print(json.dumps({**observed, **counters}), file=sys.stderr, flush=True)
            last = time.monotonic()
    if want is not None:
        counters["missing"] += 1 + sum(1 for _ in expected)
    if not quiet:
        print("Checking metadata for drift.", file=sys.stderr, flush=True)
    second = hashlib.sha256()
    for _ in v.walk(source, (), second, False, stamp):
        pass
    r.require(first.digest() == second.digest(), "Tree changed between passes")
    r.require(v.signature(r.inspect(index, False)) == index_stamp, "Index changed during scan")
    r.catalog(path, pin)
    match = not any(counters.values()) and all(observed[k] == c[k] for k in observed)
    return dict(match=match, access="PUBLIC", tag=c["tag"], catalog_sha256=pin,
                **observed, **counters)


def main():
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    p.add_argument("--root", required=True)
    p.add_argument("--catalog", required=True)
    p.add_argument("--sha256", required=True, help="Independently pinned catalog SHA-256")
    p.add_argument("--assets", help="Directory with paths.jsonl.gz, defaults to catalog directory")
    p.add_argument("--quiet", action="store_true", help="Suppress progress")
    args = p.parse_args()
    try:
        result = verify(**vars(args))
    except (Exception, KeyboardInterrupt) as exc:
        reason = str(exc) if type(exc) in (ValueError, v.Failure) else type(exc).__name__
        print(json.dumps(dict(match=False, incomplete=True, error=reason)))
        return 2
    print(json.dumps(result))
    return 0 if result["match"] else 1


if __name__ == "__main__":
    sys.exit(main())
