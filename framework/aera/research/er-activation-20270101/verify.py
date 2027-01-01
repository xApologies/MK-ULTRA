"""Check the 00–32 register and latest four preserved studies with their siblings present."""
import argparse,csv,hashlib,subprocess,sys
from collections import Counter
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
if not __debug__:raise SystemExit('Enable assertions')
root=Path(__file__).resolve().parent
old=root.parent/'er-history-20270101'
middle=root.parent/'er-continuation-20270101'
PIN='0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc'
GROUPS=('29-corridor','30-invariant','31-bandwidth','32-arrivals')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def manifest(p):
    lines=(p/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
    table={s[66:]:s[:64] for s in lines}
    actual={q.relative_to(p).as_posix():digest(q) for q in p.rglob('*') if q.is_file()
            and q!=p/'SHA256SUMS.txt' and '__pycache__' not in q.parts}
    assert len(table)==len(lines) and all(s[64:66]=='  ' for s in lines)
    assert table==actual,(p.name,'digest or file list changed')
    return len(table)+1
def inspect():
    manifest(root)
    stages=rows(root/'archives.csv')
    assert tuple(r['study'] for r in stages)==GROUPS
    assert {p.name for p in (root/'studies').iterdir()}==set(GROUPS)
    merged={};total=0;nref=0
    for z in stages:
        folder=root/'studies'/z['study']
        n=manifest(folder)
        assert n==int(z['files'])
        assert (folder/(Path(z['archive']).stem+'.pdf')).read_bytes().startswith(b'%PDF-')
        total+=n
        for r in rows(folder/'sources.csv'):
            name=r['repository_path']
            assert r['pinned_url']=='https://github.com/xApologies/MK-ULTRA/blob/'+PIN+'/'+name
            record={k:r[k] for k in ('repository_path','git_blob','sha256','pinned_url')}
            assert merged.setdefault(name,record)==record
            nref+=1
    assert total==89 and nref==83 and len(merged)==37
    assert rows(root/'pinned-sources.csv')==[merged[n] for n in sorted(merged)]
    prior=rows(middle/'all-decisions.csv')
    assert len(prior)==178
    for row in prior:
        for k in ('report','evidence'):
            row[k]=' + '.join(v if v.startswith('../'+old.name+'/') else '../'+middle.name+'/'+v
                             for v in row[k].split(' + '))
    recent=rows(root/'decisions.csv')
    assert [r['id'] for r in recent]==[f'{s}-{k:02}' for s in range(29,33) for k in range(1,12 if s==31 else 11)]
    everything=rows(root/'all-decisions.csv')
    assert everything==prior+recent and len({r['id'] for r in everything})==219
    assert {int(r['stage']) for r in everything}==set(range(33))
    assert Counter(r['status'] for r in everything)=={'Established':59,'Conditional':61,'Ruled out':77,'Unresolved':22}
    for r in everything:
        assert all(r.values()) and r['id'].split('-')[0]==r['stage']
        for k in ('report','evidence'):
            for v in r[k].split(' + '):
                f=(root/v).resolve(strict=True)
                assert f.is_file() and any(f.is_relative_to(d) for d in (old,middle,root)),v
    print('PASS 219 decisions with reports and evidence, studies 00–32. Four additions, 89 files, 83 references, 37 distinct source files.',flush=True)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,help='Source directory matching the 37 immutable records. Includes offline tests.')
    ap.add_argument('--full',action='store_true',help='Run the four study verifiers offline')
    args=ap.parse_args()
    inspect()
    if args.full or args.source:
        def run(n):
            d=root/'studies'/n
            cmd=[sys.executable,'-I','-B','-X','utf8','verify.py']
            if args.source:cmd+=['--source',str(args.source.resolve(strict=True))]
            r=subprocess.run(cmd,cwd=d,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if r.returncode:
                print(r.stdout.decode('utf8','replace'),flush=True)
                r.check_returncode()
            print('PASS',n,'with source' if args.source else 'offline',flush=True)
        with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,GROUPS))
        inspect()
if __name__=='__main__':main()
