"""Verify the fourteen pinned MK-ULTRA source files in a supplied checkout without writing to it."""
from pathlib import Path
import csv,hashlib,sys
if not __debug__:raise RuntimeError("Enable assertions")
repo=Path(sys.argv[1]).resolve()
rows=list(csv.DictReader((Path(__file__).parent/'sources.csv').open()))
assert len(rows)==14
for r in rows:
    p=(repo/r['repository_path']).resolve()
    assert repo in p.parents
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==r['sha256'],p
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==r['git_blob'],p
print("PASS 14 source digests and Git blob identities")

