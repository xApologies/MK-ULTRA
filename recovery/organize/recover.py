"""Recover _organize from pinned MK-ULTRA release assets. Offline by default.

Use trusted, quiescent local directories. Supply the catalog's independently
authenticated SHA-256. On any failure discard the incomplete output tree.
"""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler

BASE = "https://github.com/xApologies/MK-ULTRA/releases/download/"
HEX = re.compile(r"[0-9a-f]{64}")
UNSAFE = re.compile(r'[<>:"|?*\\\x00-\x1f\ud800-\udfff]')
DEVICE = re.compile(r"(?:CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[0-9¹²³]) *($|\.)", re.I)
BLOCK = 1024 * 1024


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def natural(n):
    return type(n) is int and n >= 0


def components(name):
    require(isinstance(name, str) and not UNSAFE.search(name), "Unsafe path")
    parts = name.split("/")
    for part in parts:
        require(part and not part.endswith((" ", ".")),
                "Unsafe path component")
    return parts


def local(name):
    p = Path(name)
    require(".." not in p.parts, "Parent traversal refused")
    p = Path(os.path.abspath(p))
    if os.name == "nt":
        require(not str(p).startswith("\\\\"), "Use local drive paths")
        for part in p.parts[1:]:
            components(part)
            require(not DEVICE.match(part), "Reserved device in local argument")
        p = Path("\\\\?\\" + str(p))
    return p


def inspect(p, directory):
    if os.name == "nt":
        import ctypes
        flags = ctypes.windll.kernel32.GetFileAttributesW(ctypes.c_wchar_p(str(p)))
        require(flags != -1 and not flags & 0x441400, "Reparse, offline or unavailable path")
    s = p.lstat()
    require(not getattr(s, "st_file_attributes", 0) & 0x400 and
            (stat.S_ISDIR if directory else stat.S_ISREG)(s.st_mode),
            "Link, special file or incorrect path type")
    return s


def parents(p):
    for parent in reversed(p.parents):
        inspect(parent, True)


def opensafe(p):
    before = inspect(p, False)
    f = open(p, "rb", opener=lambda name, flags: os.open(
        name, flags | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)))
    try:
        require(os.path.samestat(before, os.fstat(f.fileno())), "Input changed")
        return f
    except BaseException:
        f.close()
        raise


def catalog(p, sha):
    require(HEX.fullmatch(sha), "Invalid catalog SHA-256")
    parents(p)
    with opensafe(p) as f:
        raw = f.read(16 * BLOCK + 1)
    require(len(raw) <= 16 * BLOCK and hashlib.sha256(raw).hexdigest() == sha,
            "Catalog checksum mismatch or oversized catalog")
    c = json.loads(raw)
    require(c["format"] == 1 and re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*", c["tag"]),
            "Unsupported format or tag")
    for k in ("files", "directories", "unique", "bytes", "unique_bytes", "part_bytes"):
        require(natural(c[k]), "Bad catalog count")
    part = c["part_bytes"]
    remain = c["unique_bytes"]
    require(part and len(c["assets"]) == 1 + (remain + part - 1) // part, "Bad part count")
    for i, a in enumerate(c["assets"]):
        name = f"data-{i:04}.bin" if i else "paths.jsonl.gz"
        require(a["name"] == name and HEX.fullmatch(a["sha256"]) and natural(a["bytes"]),
                "Invalid asset descriptor")
        if i:
            require(a["bytes"] == min(part, remain), "Bad part length")
            remain -= a["bytes"]
    return c


class GitHubOnly(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        url = urlsplit(newurl)
        require(url.scheme == "https" and url.netloc in {
            "github.com", "release-assets.githubusercontent.com",
            "objects.githubusercontent.com", "github-releases.githubusercontent.com"},
            "Untrusted release redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(p, tag, a):
    url = BASE + tag + "/" + a["name"]
    h, n = hashlib.sha256(), 0
    dst = tempfile.NamedTemporaryFile(dir=p.parent, delete=False)
    tmp = Path(dst.name)
    try:
        with dst, build_opener(GitHubOnly()).open(url, timeout=120) as src:
            require(src.status == 200, "Failed asset request")
            while buf := src.read(BLOCK):
                n += len(buf)
                require(n <= a["bytes"], "Oversized download")
                dst.write(buf)
                h.update(buf)
            dst.flush()
            os.fsync(dst.fileno())
        require(n == a["bytes"] and h.hexdigest() == a["sha256"], "Download verification failed")
        # Same-directory hard link is atomic and never replaces an existing file.
        os.link(tmp, p)
    finally:
        tmp.unlink(missing_ok=True)


def asset(cache, c, i, online):
    a = c["assets"][i]
    p = cache / a["name"]
    inspect(cache, True)
    if not os.path.lexists(p):
        require(online, "Missing local asset " + a["name"])
        require(all(k.casefold() != ".git" for k in p.parts)
                and all(not os.path.lexists(parent / ".git") for parent in p.parents),
                "Use a download cache outside Git working trees")
        fetch(p, c["tag"], a)
    with opensafe(p) as f:
        require(os.fstat(f.fileno()).st_size == a["bytes"] and
                hashlib.file_digest(f, "sha256").hexdigest() == a["sha256"],
                "Asset verification failed for " + a["name"])
    return p


def rows(manifest):
    with opensafe(manifest) as stream, gzip.GzipFile(fileobj=stream) as g:
        for line in g:
            yield json.loads(line)


def selected(name, prefix):
    return not prefix or name == prefix or name.startswith(prefix + "/")


def external_ranges(c):
    rows = c.get("external_ranges", [])
    require(type(rows) == list, "Invalid external records")
    if not rows:
        require("external_sha256" not in c, "Missing external ranges")
        return {}
    require(c.get("extension") == "verified-upstream-v1", "Unknown source rule")
    mapping = Path(__file__).resolve().with_name("external.json")
    raw = mapping.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == c["external_sha256"], "Changed software map")
    manifest = json.loads(raw)["files"]
    found = {}
    last = 0
    for row in rows:
        h, off, n = row["sha256"], row["offset"], row["bytes"]
        require(HEX.fullmatch(h) and h in manifest and h not in found and
                natural(off) and natural(n) and 0 < n == manifest[h]["bytes"] and
                last <= off and off + n <= c["unique_bytes"], "Invalid upstream range")
        found[h] = (off, n)
        last = off + n
    require(set(found) == set(manifest), "Missing upstream record")
    return found


def external_content(c, cache, prefix, manifest, online):
    wanted = external_ranges(c)
    if not wanted:
        return {}
    import importlib.util
    location = Path(__file__).resolve().with_name("external.py")
    spec = importlib.util.spec_from_file_location("recovery_external", location)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    found = {}
    for name, n, h, off in rows(manifest):
        if h in wanted and h not in found and selected(name, prefix):
            require(wanted[h] == (off, n), "External index mismatch")
            require(all(k.casefold() != ".git" for k in cache.parts)
                    and all(not os.path.lexists(p / ".git") for p in (cache, *cache.parents)),
                    "Use a software cache outside Git")
            blob = module.supply(h, cache, online)
            require(len(blob) == n and hashlib.sha256(blob).hexdigest() == h,
                    "Official file failed its original hash")
            found[h] = blob
            if len(found) == len(wanted):
                break
    return found


def check_manifest(manifest, c, prefix, windows=False):
    dirs, unique, needed = set(), {}, set()
    sources = external_ranges(c)
    last = None
    size = files = count = 0
    part = c["part_bytes"]
    for name, n, h, off in rows(manifest):
        bits = components(name)
        key = (tuple(bits[:-1]), bits[-1])
        require(last is None or last < key, "Duplicate or unsorted manifest")
        last = key
        require(len(bits) == 1 or name.rpartition("/")[0] in dirs, "Missing parent")
        require(natural(n), "Invalid length")
        if h is None:
            require(n == 0 and off is None, "Invalid directory")
            dirs.add(name)
        else:
            require(HEX.fullmatch(h) and natural(off) and off+n <= c["unique_bytes"],
                    "Invalid digest or offset")
            require(unique.setdefault(h, (off, n)) == (off, n), "Inconsistent duplicates")
            files += 1
            size += n
        if selected(name, prefix):
            if windows and any(DEVICE.match(b) for b in bits):
                raise ValueError("Selected names require restoration on a POSIX filesystem")
            count += 1
            if n and h not in sources:
                needed.update(range(off // part + 1, (off + n - 1) // part + 2))
    require(all(unique.get(h) == value for h, value in sources.items()),
            "External binding outside path index")
    end = 0
    for off, n in sorted(unique.values()):
        if n:
            require(off == end, "Non-contiguous payloads")
            end += n
    require((files, len(dirs), len(unique), size, end) ==
            (c["files"], c["directories"], c["unique"], c["bytes"], c["unique_bytes"]),
            "Manifest count mismatch")
    require(count or not prefix, "No matching path")
    return sorted(needed)


def restore(manifest, c, prefix, out, paths, upstream=None):
    out.mkdir(mode=0o700)
    if prefix:
        ancestor = out
        for bit in components(prefix)[:-1]:
            ancestor = ancestor / bit
            ancestor.mkdir(mode=0o700)
    handles = {}
    count = size = folders = 0
    try:
        for name, n, h, off in rows(manifest):
            if not selected(name, prefix):
                continue
            dest = out.joinpath(*components(name))
            inspect(dest.parent, True)
            if h is None:
                dest.mkdir(mode=0o700)
                folders += 1
                continue
            with dest.open("xb") as f:
                left = n
                if upstream and h in upstream:
                    require(f.write(upstream[h]) == n, "Short upstream write")
                    left = 0
                while left:
                    i, offset = divmod(off, c["part_bytes"])
                    i += 1
                    if i not in handles:
                        if len(handles) >= 32:
                            handles.pop(next(iter(handles))).close()
                        handles[i] = opensafe(paths[i])
                    src = handles[i]
                    src.seek(offset)
                    buf = src.read(min(BLOCK, left, c["part_bytes"] - offset))
                    require(buf, "Truncated payload")
                    f.write(buf)
                    left -= len(buf)
                    off += len(buf)
            with opensafe(dest) as f:
                require(os.fstat(f.fileno()).st_size == n and
                        hashlib.file_digest(f, "sha256").hexdigest() == h, "Restored file failed")
            count += 1
            size += n
    finally:
        for f in handles.values():
            f.close()
    return dict(files=count, directories=folders, bytes=size)


def run(args):
    prefix = args.path
    if prefix:
        components(prefix)
    c = catalog(local(args.catalog), args.sha256.lower())
    cache = local(args.assets)
    parents(cache)
    inspect(cache, True)
    if not args.list:
        require(Path(args.out).is_absolute(), "Output must be absolute")
        out = local(args.out)
        parents(out)
        require(all(p.casefold() != ".git" for p in out.parts)
                and all(not os.path.lexists(a / ".git") for a in out.parents),
                "Restore outside Git directories and working trees")
        require(not os.path.lexists(out), "Output must not exist")
    manifest = asset(cache, c, 0, args.online)
    needed = check_manifest(manifest, c, prefix, os.name == "nt" and not args.list)
    if args.list:
        for name, _, _, _ in rows(manifest):
            if selected(name, prefix):
                print(name)
        return
    paths = {i: asset(cache, c, i, args.online) for i in needed}
    upstream = external_content(c, cache, prefix, manifest, args.online)
    print(json.dumps(restore(manifest, c, prefix, out, paths, upstream)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ("catalog", "sha256", "assets"):
        p.add_argument("--" + key, required=True)
    p.add_argument("--path", default="", help="Exact relative file or directory, with / separators")
    p.add_argument("--online", action="store_true", help="Fetch missing assets anonymously from GitHub")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out", help="Fresh absolute output directory")
    mode.add_argument("--list", action="store_true", help="List paths only")
    args = p.parse_args()
    try:
        if args.list and hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        run(args)
    except (Exception, KeyboardInterrupt) as exc:
        msg = str(exc) if isinstance(exc, ValueError) else type(exc).__name__
        print("Recovery failed. " + msg, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
