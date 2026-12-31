"""Pinned anonymous third-party retrieval. No installation or execution. Python 3.12+."""
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import urllib.parse
import urllib.request
import zipfile

_PIN = "5fbeb9fb0b29041eed173bcd2c80cf1fb58fc0abc73bc6ff35885f64df7b4852"


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _manifest():
    p = Path(__file__).resolve().with_name("external.json")
    obj = json.loads(p.read_text(encoding="utf-8-sig"))
    canonical = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()
    if _sha(canonical) != _PIN:
        raise ValueError("External dependency map is not the reviewed version")
    return obj


def _host(url):
    u = urllib.parse.urlsplit(url)
    if (u.scheme != "https" or u.netloc not in
            {"files.pythonhosted.org", "github.com", "release-assets.githubusercontent.com"}
            or u.fragment):
        raise ValueError("Disallowed external origin")
    return u.netloc


class _Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if (_host(req.full_url) != "github.com" or
                _host(newurl) != "release-assets.githubusercontent.com"):
            raise ValueError("Unexpected external redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _read(stream, size, digest):
    out = io.BytesIO()
    while out.tell() < size:
        chunk = stream.read(min(1024 * 1024, size - out.tell()))
        if not chunk:
            raise ValueError("Truncated external content")
        out.write(chunk)
    if stream.read(1):
        raise ValueError("Oversized external content")
    data = out.getvalue()
    if len(data) != size or _sha(data) != digest:
        raise ValueError("External SHA-256 mismatch")
    return data


def _download(src, digest):
    url = src["url"]
    _host(url)
    if not (0 < src["bytes"] <= 70000000):
        raise ValueError("External archive size outside policy")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _Redirect())
    try:
        with opener.open(url, timeout=90) as res:
            _host(res.geturl())
            size = res.headers.get("Content-Length")
            if (res.status != 200 or (size is not None and int(size) != src["bytes"])
                    or res.headers.get("Content-Encoding", "identity") != "identity"):
                raise ValueError("Unexpected external response")
            return _read(res, src["bytes"], digest)
    except OSError as exc:
        code = getattr(exc, "code", type(exc).__name__)
        raise OSError(f"External request failed for {src['name']} ({code})") from None


def _safe_path(path):
    for p in (path, *path.parents):
        try:
            s = p.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(s.st_mode) or getattr(s, "st_file_attributes", 0) & 0x400:
            raise ValueError("Unexpected symlink or reparse point in the cache path")


def _payload(digest, src, cache, online):
    cache = Path(cache).absolute()
    if ".." in cache.parts:
        raise ValueError("Use an absolute normalized cache directory")
    p = cache / digest
    _safe_path(p)
    try:
        s = p.lstat()
    except FileNotFoundError:
        if online is not True:
            raise FileNotFoundError(f"Missing external cache entry {digest}") from None
    else:
        if not stat.S_ISREG(s.st_mode) or s.st_size != src["bytes"]:
            raise ValueError("Invalid external cache entry")
        with p.open("rb") as stream:
            return _read(stream, src["bytes"], digest)
    cache.mkdir(parents=True, exist_ok=True)
    _safe_path(p)
    data = _download(src, digest)
    # Exclusive creation preserves all existing cache entries. Interruptions
    # leave a partial file which will fail closed on the next read.
    try:
        with p.open("xb") as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
    except FileExistsError:
        return _payload(digest, src, cache, False)
    return data


def _member(data, src, record, digest):
    i = record["ordinal"]
    if i is None:
        if (digest != record["archive"] or record["member"] is not None
                or len(data) != record["bytes"]):
            raise ValueError("Invalid external archive binding")
        return data
    if not (0 <= i < src["entries"] and 0 <= record["bytes"] <= 241000000):
        raise ValueError("Invalid external member bounds")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        entries = z.infolist()
        if len(entries) != src["entries"]:
            raise ValueError("External ZIP member count changed")
        info = entries[i]
        if (info.filename != record["member"] or info.file_size != record["bytes"]
                or info.CRC != record["crc32"] or info.compress_size != record["compressed"]
                or info.flag_bits & 1 or info.is_dir()
                or info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)):
            raise ValueError("External ZIP member binding changed")
        with z.open(info) as stream:
            return _read(stream, record["bytes"], digest)


def supply(digest: str, cache: Path, online: bool) -> bytes:
    """Return an exact authorized payload. Unknown digests raise KeyError.

    Cache is a dedicated operator-controlled directory. The default failure
    path never downloads. Pass the literal boolean True to authorize a cache
    miss. Existing bad cache entries always fail closed, including online.
    """
    spec = _manifest()
    record = spec["files"][digest]
    origin = record["archive"]
    src = spec["archives"][origin]
    data = _payload(origin, src, cache, online)
    return _member(data, src, record, digest)

