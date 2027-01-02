"""Verify the cumulative records, study bytes and optionally a pinned source tree."""
import argparse,hashlib,csv,sys,subprocess
from pathlib import Path
from collections import Counter
if not __debug__:raise SystemExit('Enable assertions')
here=Path(__file__).resolve().parent
base=here.parent/'qg-inverse-20270101'
pin='88a3566c9f04596565ab9fd0be7beb76b8c2c138'
def digest(b):return hashlib.sha256(b).hexdigest()
def rows(f):
    with f.open('r',encoding='utf-8-sig',newline='') as fp:return list(csv.DictReader(fp))
def check(d):
    lines=(d/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    files={p.relative_to(d).as_posix():digest(p.read_bytes()) for p in d.rglob('*') if p.is_file() and p!=d/'SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert len(lines)==len(files) and all(l[64:66]=='  ' for l in lines)
    assert {l[66:]:l[:64] for l in lines}==files,d
    return len(lines)+1
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full',action='store_true')
    ap.add_argument('--source',type=Path)
    args=ap.parse_args()
    check(here)
    prior=rows(base/'all-decisions.csv')
    assert len(prior)==235
    for r in prior:
        for key in ('evidence','report'):
            r[key]=' + '.join(v if v.startswith('../') else '../'+base.name+'/'+v for v in r[key].split(' + '))
    added=rows(here/'decisions.csv')
    assert [r['id'] for r in added]==['34-%02d'%i for i in range(1,11)]+['35-%02d'%i for i in range(1,16)]
    ledger=rows(here/'all-decisions.csv')
    assert prior+added==ledger and len(set(r['id'] for r in ledger))==260
    assert set(int(r['stage']) for r in ledger)==set(range(36))
    assert Counter(r['status'] for r in ledger)==dict(Established=70,Conditional=72,Unresolved=27,**{'Ruled out':91})
    for r in ledger:
        assert r['id'].split('-')[0]==r['stage'] and all(r.values())
        for key in ('evidence','report'):
            for path in r[key].split(' + '):
                p=(here/path).resolve(strict=True)
                assert p.is_file() and p.is_relative_to(here.parent)
    archive=rows(here/'archives.csv')
    assert [r['study'] for r in archive]==['34-stress','35-silent']
    assert archive[0]['sha256']=='5db90007ed2198628479dff4b938fc02e314822e17efc8d6bfaece0db8bfe1c4'
    refs={}
    for r,n,m in zip(archive,(26,17),(20,21)):
        d=here/'studies'/r['study']
        assert check(d)==int(r['files'])==n
        src=rows(d/'sources.csv')
        assert len(src)==len(set(s['repository_path'] for s in src))==m
        for t in src:
            path=t['repository_path']
            assert t['url']=='https://github.com/xApologies/MK-ULTRA/blob/'+pin+'/'+path
            identity=t['git_blob'],t['sha256']
            assert refs.setdefault(path,identity)==identity
            if args.source:
                f=(args.source/path).resolve(strict=True)
                assert f.is_relative_to(args.source.resolve())
                data=f.read_bytes()
                assert digest(data)==identity[1] and hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest()==identity[0],path
        if args.full or args.source:
            subprocess.run([sys.executable,'-I','-B','-X','utf8','verify.py'],cwd=d,check=True)
    assert len(refs)==27
    check(here)
    print('PASS  Studies 00–35, 260 decisions with evidence and reports, two new studies and 27 distinct sources')
    if args.source:print('PASS  All source objects at '+pin)
if __name__=='__main__':main()
