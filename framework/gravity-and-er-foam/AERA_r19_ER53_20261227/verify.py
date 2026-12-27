"""aera cumulative ER53 integrity and offline replay. Use Python 3.10+.
--full requires NumPy and SciPy. --reader additionally checks Figure 6.8
in the supplied frozen r19 PDF with PyMuPDF. Run trusted snapshots only.
"""
import argparse,csv,hashlib,json,os,subprocess,sys,tempfile
from pathlib import Path

root=Path(__file__).resolve().parent
prev=root.parent/'AERA_r19_ER52_20261227'
base=root.parent/'AERA_r19_ER33_20261227'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(ok,why):
    if not ok:raise ValueError(why)
def table(filename):
    with (root/filename).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))
def verify():
    for folder,pin in [(base,"5fda52de6e8b3759f40402ffcc4e18b57e7bd4811ea92ba9701794461d1ec67f"),
                       (prev,"d0a226685e8d9689b3679136a6cf4c63dd3c15caac01dc9fe0e2190d1119a1cd"),(root,None)]:
        m=folder/'SHA256SUMS.txt'
        check(not folder.is_symlink() and (not pin or sha(m)==pin),'Snapshot mismatch '+str(folder))
        files={}
        for p in folder.rglob('*'):
            check(not p.is_symlink() and not (getattr(p.lstat(),'st_file_attributes',0)&0x400),'Link in snapshot')
            if p.is_file() and p!=m:files[p.relative_to(folder).as_posix()]=sha(p)
        items=[v.split('  ',1) for v in m.read_text(encoding='utf8').splitlines()]
        check(len(items)==len(files) and {name:h for h,name in items}==files,'Inventory '+folder.name)
    ids=[f'FO{k:02}' for k in range(1,5)]+[f'ER{k:02}' for k in range(1,54)]
    rows=table('INDEX.tsv')
    check([r['id'] for r in rows]==ids,'Series order')
    pages={}
    for r in rows:
        d=root.parent/r['snapshot']
        check(d in (root,prev,base) and sha(d/r['document'])==r['sha256'] and (d/r['register']).is_file(),'Report '+r['id'])
        for i in range(1,int(r['pages'])+1):pages[r['id'],str(i)]=(r['snapshot'],r['document'])
    guide=table('sources/pages.tsv')
    check(len(guide)==len(pages)==383,'Page count')
    for r in guide:check(pages.pop((r['record'],r['page']))==(r['snapshot'],r['document']) and r['heading'],'Page entry')
    links=table('sources/repository_links.tsv')
    refs=table('sources/ER53_sources.tsv')
    check(len(links)==879 and len(refs)==30,'Source counts')
    check([(x['note_page'],x['original_uri']) for x in refs]==[(x['note_page'],x['original_uri']) for x in links if x['record']=='ER53'],'Links')
    for n in ['INDEX.tsv','sources/pages.tsv','sources/repository_links.tsv']:
        check((root/n).read_bytes().startswith((prev/n).read_bytes()),'Prior index changed')
    rec=json.loads((root/'records.json').read_bytes())['records'][0]
    check(rec['sha256']==rows[-1]['sha256'] and sha(root/rec['script'])==rec['script_sha256'],'ER53 bindings')
    return sha(root/'SHA256SUMS.txt')
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--full',action='store_true')
    p.add_argument('--reader',type=Path)
    a=p.parse_args()
    check(sys.version_info>=(3,10) and __debug__,'Python 3.10+, assertions enabled')
    pin=verify()
    extra=['--full'] if a.full else []
    env={k:v for k,v in os.environ.items() if k.upper() not in ['PYTHONPATH','PYTHONHOME','PYTHONOPTIMIZE']}
    env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
    with tempfile.TemporaryDirectory() as td:
        def run(script,*args):
            return subprocess.run([sys.executable,'-I','-B','-X','utf8',str(script),*map(str,args)],env=env,cwd=td,check=True,capture_output=True,encoding='utf-8').stdout
        print(run(prev/'verify.py',*extra))
        if a.reader:
            s=run(base/'verify.py',*extra,'--reader',a.reader.resolve(strict=True))
            check('Figure 6.8 passed' in s,'Figure check')
            print('PASS. External Figure 6.8 comparison rerun with supplied reader.')
        checker=root/'checks/aera_ER53_verify.py'
        print(run(checker))
        for mode in ['network','loop']:
            result=json.loads(run(checker,'--'+mode,root/'examples'/(mode+'.json')))
            if mode=='loop':check(result=={'B2_to_A2':'1/5','B0_to_A0':'-1/5'},'Stress inversion')
            else:check(result['currents']==['-4/5','-4/5','1/5','6/5','6/5','1/5'],'Network inversion')
    check(pin==verify(),'Snapshot changed during replay')
    print('PASS. 57 reports, 383 pages, 879 reference occurrences, two additional example inputs. Finite controls only.')
if __name__=='__main__':
    try:main()
    except subprocess.CalledProcessError as e:
        sys.exit(str(e)+'\n'+e.stdout[-1200:]+'\n'+e.stderr[-1200:])
