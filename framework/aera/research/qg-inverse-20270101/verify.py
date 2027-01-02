"""Check the cumulative 00–33 decision register and Study 33 evidence."""
import argparse,csv,hashlib,subprocess,sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
if not __debug__:raise SystemExit("Run with assertions enabled")
root=Path(__file__).resolve().parent
study=root/'studies/33-inverse'
prior=root.parent/'er-activation-20270101'
PIN='e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93'
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def digest(b):return hashlib.sha256(b).hexdigest()
def manifest(d):
    lines=(d/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    expected={r[66:]:r[:64] for r in lines}
    actual={p.relative_to(d).as_posix():digest(p.read_bytes()) for p in d.rglob('*') if p.is_file() and p!=d/'SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert all(r[64:66]=='  ' for r in lines) and len(expected)==len(lines) and expected==actual,d
    return len(actual)+1
def inspect(src):
    manifest(root)
    archive,=rows(root/'archives.csv')
    assert archive['study']==study.name and int(archive['files'])==manifest(study)==19
    assert archive['sha256']=='a8753d0cd4424ff9941932c2112ec298ee01c9c69ef30e52391be930899c22be'
    previous=rows(prior/'all-decisions.csv')
    assert len(previous)==219
    for r in previous:
        for col in ['evidence','report']:
            r[col]=' + '.join(v if v.startswith('../') else '../'+prior.name+'/'+v for v in r[col].split(' + '))
    latest=rows(root/'decisions.csv')
    assert [r['id'] for r in latest]==['33-%02d'%n for n in range(1,17)]
    merged=rows(root/'all-decisions.csv')
    assert merged==previous+latest and len({r['id'] for r in merged})==235
    assert {int(r['stage']) for r in merged}==set(range(34))
    assert Counter(r['status'] for r in merged)=={'Established':64,'Conditional':65,'Ruled out':82,'Unresolved':24}
    for r in merged:
        assert r['id'].split('-')[0]==r['stage'] and all(r.values())
        for field in ['evidence','report']:
            for name in r[field].split(' + '):
                p=(root/name).resolve(strict=True)
                assert p.is_relative_to(root.parent) and p.is_file(),p
    pins=rows(study/'sources.csv')
    assert len(pins)==len({r['repository_path'] for r in pins})==34
    for r in pins:
        path=r['repository_path']
        assert unquote(r['url'])=='https://github.com/xApologies/MK-ULTRA/blob/'+PIN+'/'+path
        if src:
            p=(src/path).resolve(strict=True)
            assert p.is_relative_to(src)
            b=p.read_bytes()
            assert digest(b)==r['sha256'] and hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()==r['git_blob'],path
    print('PASS  235 decisions across 34 studies. All historical decisions, report paths and evidence paths checked.',flush=True)
    if src:print('PASS  34 pinned Git blobs and SHA-256 digests at '+PIN,flush=True)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--source',type=Path,help='Directory of 34 pinned files at repository-relative paths')
    args=parser.parse_args()
    src=args.source.resolve(strict=True) if args.source else None
    inspect(src)
    if args.full or src:
        subprocess.run([sys.executable,'-I','-B','-X','utf8','verify.py'],cwd=study,check=True)
        manifest(root)
if __name__=='__main__':main()
