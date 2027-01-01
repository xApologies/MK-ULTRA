"""Validate the cited MK-ULTRA files, then run the preserved checkout controls."""
import argparse
import hashlib
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CONTROLS = {
    '20-activation': ('frame/replay.py',),
    '21-preresolution': ('exposure/replay_all.py',),
    '22-provenance': ('replay.py',),
    '23-return': ('audit_sources.py',),
    '24-energy': ('audit_sources.py',),
    '25-cases': ('audit_sources.py',),
    '26-firing': ('audit_sources.py', 'retention/check_retention.py'),
    '27-silent': ('replay.py',),
    '28-neighbor': ('replay.py',),
}


def validate_sources(repo, v):
    records = v['rows'](ROOT / 'pinned-sources.csv')
    for r in records:
        name = r['repository_path']
        data = v['file_at'](repo, name).read_bytes()
        v['need'](hashlib.sha256(data).hexdigest() == r['sha256'], 'SHA-256 ' + name)
        git_data = b'blob ' + str(len(data)).encode('ascii') + b'\0' + data
        oid = hashlib.sha1(git_data, usedforsecurity=False).hexdigest()
        v['need'](oid == r['git_blob'], 'Git blob ' + name)
    print(f"PASS {len(records)} source files match SHA-256 and Git blob IDs at {v['PIN']}.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path, help='trusted repository root with all pinned files')
    args = parser.parse_args()
    repo = args.checkout.resolve(strict=True)
    v = runpy.run_path(str(ROOT / 'verify.py'))
    v['inventory']()
    validate_sources(repo, v)
    print('PASS 19-weak (source identities only)', flush=True)
    for stage, scripts in CONTROLS.items():
        base = ROOT / 'studies' / stage
        for name in scripts:
            script = v['file_at'](base, name)
            result = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(script), str(repo)],
                                    cwd=base, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if result.returncode:
                print(result.stdout.decode('utf-8', 'replace'), flush=True)
                raise SystemExit('FAIL ' + stage + '/' + name)
            print('PASS ' + stage + '/' + name, flush=True)
    validate_sources(repo, v)
    v['inventory']()
    print('PASS all ten checkout commands across nine studies.')


if __name__ == '__main__':
    main()
