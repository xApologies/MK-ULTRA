"""Verify the checked-out public edition, including its separate provenance scope.
Use a clean Git checkout with all LFS content present. No downloads or source imports.
"""
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import hashlib
import os
import sys

if not __debug__:
    raise SystemExit("Run without optimization")
root = Path(__file__).resolve().parent.parent
if os.name == 'nt' and not str(root).startswith('\\\\?\\'):
    root = Path('\\\\?\\' + str(root))
prov = root / 'provenance'


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def load(name):
    return json.loads((prov/name).read_bytes())


def loadrows(name, key):
    rows = list(map(json.loads, (prov/name).read_bytes().splitlines()))
    ret = {row[key]: row for row in rows}
    assert len(ret) == len(rows)
    return ret


def check_item(item):
    n, row = item
    p = root/n
    assert not p.is_symlink() and p.resolve().is_relative_to(root.resolve())
    assert p.stat().st_size == row['bytes'] and digest(p) == row['sha256'], n


def checksums(top, name):
    data = (top/name).read_text(encoding='utf-8').splitlines()
    rows = {line[66:]: line[:64] for line in data}
    found = {f.relative_to(top).as_posix() for f in top.rglob('*') if f.is_file() and f != top/name}
    assert set(rows) == found and len(rows) == len(data)
    for n, h in rows.items():
        assert digest(top/n) == h, n
    return len(rows)


def verify():
    catalog = checksums(prov, 'catalog.sha256')
    idx = load('publication_index.json')
    payload = loadrows('file_manifest.jsonl', 'path')
    occ = loadrows('source_occurrences.jsonl', 'public_path')
    disk = set()
    for base, dirs, files in os.walk(root):
        if Path(base) == root:
            dirs[:] = [n for n in dirs if n not in ('.git', 'provenance')]
            files = [n for n in files if n not in ('.git','.gitignore','.gitattributes')]
        for name in files:
            disk.add((Path(base)/name).relative_to(root).as_posix())
    assert disk == set(payload), sorted(disk ^ set(payload))[:10]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(check_item, payload.items()):
            pass
    for k, row in occ.items():
        assert all(payload[k][i] == row[i] for i in ('sha256','bytes')), k
    assert len(payload) == idx['payload_file_count']
    assert sum(x['bytes'] for x in payload.values()) == idx['payload_bytes']
    assert len(occ) == idx['source_occurrence_count']
    dom = load('domain_index.json')['domains']
    assert dom == idx['framework_domains']
    for item in dom:
        prefix = 'framework/' + item['domain'] + '/'
        rows = [n for n in payload if n.startswith(prefix) and n != item['entry']]
        assert len(rows) == item['files'] and sum(payload[n]['bytes'] for n in rows) == item['bytes']
        if item['domain'] == 'aera':
            assert dict(Counter(n.split('/')[2] for n in rows if n.count('/') > 2)) == item['groups']
    assert load('large_files.json')['files'] == [
        dict(x,ordinary_git_limit_exceeded=x['bytes']>100*2**20)
        for x in payload.values() if x['bytes'] >= 50*2**20]
    for x in ('research','sources'):
        checksums(root/'framework/aera'/x, 'SHA256SUMS.txt')
    for name, h in json.loads((root/'framework/aera/CURRENT.json').read_bytes())['sha256'].items():
        assert digest((root/'framework/aera'/name).resolve()) == h, name
    report = load('publication/recovery.json')
    for n, row in report['added'].items():
        assert row == payload[n]
    hist = root/'framework/aera/sources/runtime/history'
    runtime = json.loads((hist/'sources.json').read_bytes())
    for h, r in runtime.items():
        b = (root/r['repository_path']).read_bytes()
        assert hashlib.sha256(b).hexdigest() == r['sha256']
        assert b.count(b'original-inputs') == r['marker_count']
        assert hashlib.sha256(b.replace(b'original-inputs', b'/'+b'mnt'+b'/data')).hexdigest() == h
    guides = json.loads((root/'framework/aera/sources/foundations/historical-guides.json').read_bytes())['guides']
    for h, row in guides.items():
        b = row['text'].encode('utf8') if 'text' in row else (root/row['repository_path']).read_bytes()
        assert len(b) == row['bytes'] and hashlib.sha256(b).hexdigest() == h
    print(json.dumps(dict(guides=len(guides), payload=len(payload), occurrences=len(occ), catalog_excluding_self=catalog,
                          public_additions=len(report['added']), runtime_texts=len(runtime),
                          scope="public catalog only"), sort_keys=True))


if __name__ == '__main__':
    verify()
