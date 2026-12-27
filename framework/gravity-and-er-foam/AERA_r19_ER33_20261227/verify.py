"""Local integrity and finite replay checks for the frozen ER33 research snapshot.
Python 3.10+. --full adds NumPy and SciPy. Optional --reader needs PyMuPDF.
No network calls. Keep the archive read only. Always run without -O.
"""
import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parent
S=ROOT/'sources'
C=ROOT/'checks'

def require(ok, why):
    if not ok:
        raise ValueError(why)

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):
            h.update(chunk)
    return h.hexdigest()

def get(p):
    return json.loads(p.read_text(encoding='utf-8'))

def tab(p):
    with p.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def check_files():
    m=ROOT/'SHA256SUMS.txt'
    actual=set()
    for p in ROOT.rglob('*'):
        require(not p.is_symlink() and not(getattr(p.lstat(),'st_file_attributes',0)&0x400),'Unexpected link')
        require(p.is_file() or p.is_dir(),'Unexpected filesystem entry')
        if p.is_file() and p!=m:
            actual.add(p.relative_to(ROOT).as_posix())
    hashes={}
    for line in m.read_text(encoding='utf8').splitlines():
        h,rel=line.split('  ',1)
        require(rel in actual and rel not in hashes and re.fullmatch('[0-9a-f]{64}',h),'Unknown or malformed entry '+rel)
        hashes[rel]=h
    require(hashes.keys()==actual,'Unexpected files '+repr(actual-set(hashes)))
    for rel,h in hashes.items():
        require(sha(ROOT/rel)==h,'Checksum failed for '+rel)
    return hashes

def index(hashes):
    rows=get(ROOT/'records.json')
    wanted=['FO%02d'%i for i in range(1,5)]+['ER%02d'%i for i in range(1,34)]
    require([r['id'] for r in rows]==wanted,'Research sequence mismatch')
    require(rows[:20]==get(S/'ER16_records.json'),'ER16 data changed')
    require({r['document'] for r in rows}=={n for n in hashes if n.startswith('notes/') and n.endswith('.pdf')},'Notes inventory')
    idx=tab(ROOT/'INDEX.tsv')
    require(len(idx)==len(rows),'Index length')
    pages=tab(S/'pages.tsv')
    expected=[]
    for r,j in zip(rows,idx):
        require(all(str(r[k])==j[k] for k in ('id','title','document','pages','sha256')),'Index mismatch')
        require(r['sha256']==hashes[r['document']] and r['amends_r19'] is False,'Changed note or scope')
        require(j['register'] in hashes,'Missing register')
        if r.get('interactive'):
            require(r['interactive'] in hashes,'Missing HTML example')
        expected.extend((r['id'],r['document'],str(i+1)) for i in range(r['pages']))
    require(len(pages)==180 and [(r['record'],r['document'],r['page']) for r in pages]==expected,'Page index mismatch')
    require(all(p['heading'].strip() for p in pages),'Blank title')
    links=tab(S/'repository_links.tsv')
    valid={(x,z) for x,y,z in expected}
    valid.update((r['id'],'HTML') for r in rows if r.get('interactive'))
    require(len(links)==257 and all((x['record'],x['note_page']) in valid for x in links),'Reference index')
    selection=get(S/'H2.json')['members']
    require(len(selection)==13 and all(hashes[x['path']]==x['sha256'] for x in selection.values()),'H2 member mismatch')
    print('PASS. 37 notes, 180 indexed pages, 257 URI occurrences, four interactive examples and 13 selected H2 members.')
    return selection

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--full',action='store_true')
    ap.add_argument('--reader',type=Path,help='external frozen r19 PDF for optional Figure 6.8 check')
    args=ap.parse_args()
    require(sys.version_info >= (3,10) and __debug__ and not os.environ.get('PYTHONOPTIMIZE'),'Use Python 3.10+ with assertions enabled.')
    print('aera ER33 • Python',sys.version.split()[0], '•', 'full replay' if args.full else 'standard replay')
    hashes=check_files()
    print('PASS.',len(hashes),'payload digests. Manifest SHA-256',sha(ROOT/'SHA256SUMS.txt'))
    selection=index(hashes)
    if args.full:
        for lib in ('numpy','scipy'):
            print(lib,importlib.metadata.version(lib))
    jobs=[(f,[]) for f in ['bandwidth/check.py','access.py','addresses.py','registration.py','loops.py','ER17_18_20_supplement.py']]
    with tempfile.TemporaryDirectory(prefix="aera-replay-") as t:
        path=Path(t)/'H2_selected.zip'
        if args.full:
            with zipfile.ZipFile(path,'w') as z:
                for k,v in selection.items():
                    z.write(ROOT/v['path'],k)
        for i in [19]+list(range(21,34)):
            if not args.full and i in (19,21,22):
                continue
            paths=[]
            if args.full and i in (19,21,22,29):
                paths=[path]
            if i==28:
                paths=[S/'H2'/'LEDGER'/s for s in ('R0_R7_three_cycle_metrics.csv','PAIR_CLOSURE_ABLATION_R0_R7.csv')]
            jobs.append(('aera_ER%d_verify.py'%i,paths))
        if args.reader:
            reader=args.reader.resolve(strict=True)
            require(sha(reader)==get(S/'baselines.json')['sources'][0]['sha256'],'Reader does not match frozen r19')
            jobs.append(('compare_reader.py',[reader]))
        for name,inputs in jobs:
            print('\n---',name,'---',flush=True)
            subprocess.run([sys.executable,'-B','-X','utf8',str(C/name),*map(str,inputs)],cwd=t,check=True)
        for label,n in [('i',2),('j',3)]:
            y=json.loads(subprocess.check_output([sys.executable,'-B','-X','utf8',str(C/'aera_ER33_verify.py'),str(ROOT/'examples'/('ER33_'+label+'.json'))],cwd=t))
            require((y['NeedSites'],y['IndSites'],y['ReadRad'])==(n,n,str(n)),'ER33 example '+label)
            print('PASS. ER33 example',label,'NeedSites and IndSites',n)
    require(check_files()==hashes,'Payload changed during replay')
    print('PASS.',len(jobs)-int(bool(args.reader)),'bundled checks plus two ER33 example inputs. Payload intact.')
    if not args.full:
        print('SKIPPED. ER19, ER21, ER22 and ER29 numerical replay. ER29 symbolic checks still ran.')
    print('External reader comparison:', 'Figure 6.8 passed' if args.reader else 'not requested, skipped')
    print('Scope: finite checks and internal consistency. No certification of a physical law or a manuscript-wide proof.')

if __name__=='__main__':
    try:
        main()
    except (OSError,KeyError,ValueError,subprocess.CalledProcessError,importlib.metadata.PackageNotFoundError) as e:
        sys.exit('FAILED. '+str(e))
