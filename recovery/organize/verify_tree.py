"""Read-only _organize file-content and path verifier for the ER200 private inventory.

Use a quiescent local tree or read-only snapshot. This is not a filesystem freeze
or a defense against a malicious process swapping paths between system calls.
No path or original hash is printed. The root directory itself is not counted.
"""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import time
import zipfile

PIN = "531082caed50c37c5492877ba82bc855f806e97e94565f2acbbbdcab2eee5bf7"
TOTALS = (2070304, 102754, 502109945571)


class Failure(Exception):
    """Only constant, path-free messages should be raised here."""


def full(name):
    if ".." in Path(name).parts:
        raise Failure("Use paths without parent traversal.")
    path = os.path.abspath(name)
    if os.name == "nt":
        if path.startswith("\\\\"):
            raise Failure("Use a local drive path, without UNC or device prefixes.")
        path = "\\\\?\\" + path
    return path


def checked(path):
    if os.name == "nt":
        import ctypes
        flags = ctypes.windll.kernel32.GetFileAttributesW(ctypes.c_wchar_p(os.fspath(path)))
        if flags == -1 or flags & (0x400 | 0x1000 | 0x40000 | 0x400000):
            raise Failure("Inaccessible, reparse or offline entry.")
    s = os.lstat(path)
    if stat.S_ISLNK(s.st_mode) or getattr(s, "st_file_attributes", 0) & 0x400:
        raise Failure("Symbolic link or reparse point refused.")
    if not (stat.S_ISREG(s.st_mode) or stat.S_ISDIR(s.st_mode)):
        raise Failure("Special entry refused.")
    return s


def signature(s):
    # Windows can infer executable bits from a path but not an open handle.
    return (s.st_dev, s.st_ino, stat.S_IFMT(s.st_mode),
            0 if os.name=="nt" and stat.S_ISDIR(s.st_mode) else s.st_size, s.st_mtime_ns,
            s.st_birthtime_ns if os.name == "nt" else s.st_ctime_ns)


def validate_path(path, directory):
    for parent in reversed(Path(path).parents):
        if not stat.S_ISDIR(checked(str(parent)).st_mode):
            raise Failure("Invalid ancestor.")
    if stat.S_ISDIR(checked(path).st_mode) != directory:
        raise Failure("Wrong input type.")


def stream(path):
    return open(path, "rb", opener=lambda p, flags: os.open(
        p, flags | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)))


def digest(fp, before):
    initial = os.fstat(fp.fileno())
    if signature(initial) != before:
        raise Failure("File changed before hashing.")
    h = hashlib.file_digest(fp, "sha256").hexdigest()
    final = os.fstat(fp.fileno())
    if signature(final) != before or initial.st_ctime_ns != final.st_ctime_ns:
        raise Failure("File changed while hashing.")
    return h


def expectations(z):
    # The pinned scan lists each directory's children sorted by code point,
    # followed by the subtrees in that order. This allows a streaming merge.
    meta = json.loads(z.read("now/complete.json"))
    previous = None
    files = dirs = size = 0
    for batch in range(meta["batches"]):
        with z.open(f"now/{batch:06}.gz") as raw, gzip.GzipFile(fileobj=raw) as rows:
            for row in rows:
                rel, kind, n, _, _, _, sha, status = json.loads(row)
                parts = rel.split("/")
                key = (tuple(parts[:-1]), parts[-1])
                if previous is not None and key <= previous:
                    raise Failure("Unsorted inventory.")
                previous = key
                if kind == "file" and status == "ok" and len(sha) == 64:
                    files += 1
                    size += n
                elif kind == "dir" and status == "recorded":
                    dirs += 1
                else:
                    raise Failure("Invalid inventory entry.")
                yield key, kind, n, sha
    if (files, dirs, size) != TOTALS:
        raise Failure("Unexpected inventory totals.")


def walk(path, parents, fingerprint, hash_files, stamp):
    if signature(checked(path)) != stamp:
        raise Failure("Directory changed before visit.")
    with os.scandir(path) as listing:
        names = sorted(item.name for item in listing)
    children = []
    for name in names:
        child = os.path.join(path, name)
        s = checked(child)
        before = signature(s)
        fingerprint.update(repr((parents, name, before)).encode("utf-8", "surrogatepass"))
        if stat.S_ISDIR(s.st_mode):
            children.append((name, before))
            yield (parents, name), "dir", 0, ""
        else:
            sha = ""
            if hash_files:
                with stream(child) as fp:
                    sha = digest(fp, before)
                if signature(checked(child)) != before:
                    raise Failure("File changed after hashing.")
            yield (parents, name), "file", s.st_size, sha
    del names
    for name, child_stamp in children:
        yield from walk(os.path.join(path, name), parents + (name,),
                        fingerprint, hash_files, child_stamp)
    if signature(checked(path)) != stamp:
        raise Failure("Directory changed during scan.")


def verify(inventory, root, quiet=False):
    inventory, root = full(inventory), full(root)
    validate_path(inventory, False)
    validate_path(root, True)
    stamp = signature(checked(root))
    pin_stamp = signature(checked(inventory))
    result = dict(files=0, directories=0, bytes=0, extra=0, missing=0,
                  wrong_type=0, wrong_size=0, wrong_hash_same_size=0)
    fingerprint = hashlib.sha256()
    last = time.monotonic()
    with stream(inventory) as fp:
        if digest(fp, pin_stamp) != PIN:
            raise Failure("Incorrect part 03 checksum.")
        fp.seek(0)
        with zipfile.ZipFile(fp) as z:
            expected = expectations(z)
            want = next(expected, None)
            for key, kind, n, sha in walk(root, (), fingerprint, True, stamp):
                result["files" if kind == "file" else "directories"] += 1
                result["bytes"] += n
                while want is not None and want[0] < key:
                    result["missing"] += 1
                    want = next(expected, None)
                if want is None or want[0] != key:
                    result["extra"] += 1
                else:
                    if kind != want[1]:
                        result["wrong_type"] += 1
                    elif kind == "file":
                        if n != want[2]:
                            result["wrong_size"] += 1
                        elif sha != want[3]:
                            result["wrong_hash_same_size"] += 1
                    want = next(expected, None)
                if not quiet and time.monotonic() - last >= 30:
                    print(json.dumps(result), file=sys.stderr, flush=True)
                    last = time.monotonic()
            if want is not None:
                result["missing"] += 1 + sum(1 for _ in expected)
        if signature(os.fstat(fp.fileno())) != pin_stamp:
            raise Failure("Inventory changed during scan.")
    if signature(checked(inventory)) != pin_stamp:
        raise Failure("Inventory path changed.")
    if not quiet:
        print("Checking metadata for changes.", file=sys.stderr, flush=True)
    second = hashlib.sha256()
    for _ in walk(root, (), second, False, stamp):
        pass
    if fingerprint.digest() != second.digest():
        raise Failure("Metadata changed between passes.")
    result["match"] = (result["files"], result["directories"], result["bytes"]) == TOTALS and not any(
        result[k] for k in ("extra", "missing", "wrong_type", "wrong_size", "wrong_hash_same_size"))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", required=True, help="Original part 03 ZIP")
    parser.add_argument("--root", required=True, help="Directory equivalent to _organize")
    parser.add_argument("--quiet", action="store_true", help="Suppress progress")
    args = parser.parse_args()
    try:
        result = verify(args.inventory, args.root, args.quiet)
    except (Exception, KeyboardInterrupt) as exc:
        msg = str(exc) if isinstance(exc, Failure) else type(exc).__name__
        print(json.dumps({"match": False, "incomplete": True, "error": msg}))
        return 2
    print(json.dumps(result))
    return 0 if result["match"] else 1


if __name__ == "__main__":
    sys.exit(main())
