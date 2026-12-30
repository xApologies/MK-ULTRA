"""aera ER187. Validate the cumulative publication offline. See README.md."""
import sys, os, subprocess, csv, hashlib, argparse, collections, html
from pathlib import Path
import fitz

ROOT=Path(__file__).resolve().parent
PARENT=ROOT.parent
ROAD=PARENT/'AERA_r19_ER120_20261229'
OLD=PARENT/'AERA_r19_ER170_20261230'
EARLY='97b4b6cc9476ea427347312d66c4a4512e3d8772'
def check(ok,reason):
    if not ok:raise ValueError(str(reason))
def files(folder):
    return sorted(p for p in folder.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def records(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def hashes(folder):
    f=folder/'SHA256SUMS.txt'
    pairs=[row.split('  ',1) for row in f.read_text(encoding='utf-8').splitlines()]
    names={p:h for h,p in pairs}
    check(len(names)==len(pairs),f)
    actual={p.relative_to(folder).as_posix():sha(p) for p in files(folder) if p!=f}
    check(names==actual,'Inventory mismatch '+str(f)+' '+str(list(set(names.items())^set(actual.items()))[:4]))
def getlinks(doc,rid):
    return [(rid,str(j),u['uri']) for j,page in enumerate(doc,1) for u in page.get_links() if 'uri' in u]
def inventory():
    hashes(ROOT)
    for i in range(171,188):hashes(ROOT/'studies'/('ER'+str(i)))
    for p in ('INDEX.tsv','sources/pages.tsv','sources/repository_links.tsv'):
        check((ROOT/p).read_bytes().startswith((OLD/p).read_bytes()),p)
    idx=records(ROOT/'INDEX.tsv')
    guide=records(ROOT/'sources/pages.tsv')
    links=records(ROOT/'sources/repository_links.tsv')
    pins=records(ROOT/'sources/source_inventory.tsv')
    refs=records(ROOT/'sources/ER187_sources.tsv')
    check([r['id'] for r in idx]==['FO%02d'%i for i in range(1,5)]+['ER%02d'%i for i in range(1,188)],'ID sequence')
    check((len(idx),len(guide),len(links),len(refs),len(pins))==(191,1952,10490,1893,153),'totals')
    check(len({r['snapshot'] for r in idx})==14,'snapshot count')
    check(len({(r['snapshot'],r['document']) for r in idx})==191,'duplicate document')
    pdfs=[];pages=[];sources=[]
    for k,r in enumerate(idx):
        rid=r['id']
        p=PARENT/r['snapshot']/r['document']
        check(sha(p)==r['sha256'],p)
        check((PARENT/r['snapshot']/r['register']).is_file(),r['register'])
        with fitz.open(p) as doc:
            check(len(doc)==int(r['pages']),p)
            pages.extend((r['snapshot'],rid,r['document'],str(i)) for i in range(1,len(doc)+1))
            pdfs.extend(getlinks(doc,rid))
            if k>=174:
                check([(x[1],str(x[2])) for x in doc.get_toc()]==[(g['heading'],g['page']) for g in guide if g['record']==rid],rid)
                sources.extend((rid,x) for x in records(ROOT/'studies'/rid/(rid+'_sources.tsv')))
    check(pages==[(r['snapshot'],r['record'],r['document'],r['page']) for r in guide],'page ledger')
    keys=lambda ls:collections.Counter((r['record'],r['note_page'],r['original_uri']) for r in ls)
    check(collections.Counter(pdfs)==keys(r for r in links if r['note_page']!='HTML'),'PDF URI ledger')
    markup='\n'.join(html.unescape(p.read_text(encoding='utf-8')) for p in (PARENT/idx[0]['snapshot']/'interactive').glob('*.html'))
    anchors=[r['original_uri'] for r in links if r['note_page']=='HTML']
    check(len(anchors)==7 and all(u in markup for u in anchors),'interactive references')
    check(keys(refs)==keys(links[8597:]),'link append')
    lookup={p['repository_path']:p['file_SHA256'] for p in pins}
    check(len(lookup)==len(pins),'duplicate source path')
    check(len(sources)==len(refs),'new references')
    for (rid,row), ref in zip(sources,refs):
        u=row['link']
        PIN=EARLY if int(rid[2:])<=134 else '075e32a6f5307dc493aa98c09cd217384c6545f4'
        check((rid,row[rid+'_page'],u,PIN,row['repository_path'],u.partition('#')[2],row['file_SHA256'])==tuple(ref.values()),u)
        check(row['file_SHA256']==lookup[row['repository_path']] and PIN in u,u)
    roadmap=records(ROAD/'studies/ER98/roadmap/Roadmap_sources.tsv')
    with fitz.open(ROAD/'ROADMAP.pdf') as doc:
        check(len(doc)==8 and len(roadmap)==67,'roadmap')
        check(collections.Counter(getlinks(doc,'R'))==collections.Counter(('R',r['roadmap_page'],r['link']) for r in roadmap),'roadmap URI ledger')
    count=collections.Counter(r['repository_path'] for rid,r in sources)
    check(all(count[p['repository_path']]==int(p['citations']) for p in pins),'citation counts')
    print('PASS 191 reports, 1952 pages, 10483 PDF links and 7 HTML references. Roadmap separate, 8 pages and 67 links.',flush=True)
    return pins

def replay(sources=None):
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONUTF8':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    env.pop('PYTHONPATH',None)
    for i in range(171,188):
        folder=ROOT/'studies'/f'ER{i}'
        args=[sys.executable,'-B','-u','-X','utf8','verify.py']
        if sources:args.append(str(sources.resolve()))
        r=subprocess.run(args,cwd=folder,env=env,stdout=subprocess.PIPE)
        check(r.returncode==0,(i,r.stdout[-500:]))
        ans=r.stdout.replace(b'\r\n',b'\n')
        if sources:
            tag=b'PASS Complete materialized sources supplied separately.\n'
            check(ans.count(tag)==1,'Missing source comparison')
            ans=ans.replace(tag,b'')
        check(ans==(folder/'results.txt').read_bytes().replace(b'\r\n',b'\n'),f'ER{i} output differs from recorded results')
        print('PASS ER%d reproduced'%i,flush=True)
        extra={174:'replay174.py',175:'swap175.py',176:'replay176.py'}.get(i)
        if extra:
            m=subprocess.run([sys.executable,'-I','-B','-X','utf8',extra],cwd=folder,env=env,stdout=subprocess.PIPE)
            check(m.returncode==0 and m.stdout.replace(b'\r\n',b'\n')==(folder/'replay_results.txt').read_bytes().replace(b'\r\n',b'\n'),f'ER{i} auxiliary replay mismatch')
            print('PASS ER%d auxiliary numerical replay'%i,flush=True)
    hashes(ROOT)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--replay',action='store_true',help='Run the 17 ER171-187 verification drivers.')
    ap.add_argument('--reader',type=Path,help='Also replay earlier cumulative audits with the given r19 PDF.')
    ap.add_argument('--sources',type=Path,help='Compare all new source payloads with an LFS-materialized base checkout.')
    a=ap.parse_args()
    if not __debug__:raise RuntimeError('Assertions required')
    pins=inventory()
    if a.sources:
        for r in pins:
            p=a.sources/r['repository_path']
            check(p.stat().st_size==int(r['bytes']) and sha(p)==r['file_SHA256'],p)
        print('PASS 153 materialized source digests.')
        from urllib.parse import unquote
        checked={}
        for f in sorted((ROOT/'studies').glob('ER*/sql_sources.tsv')):
            for r in records(f):
                prefix='https://github.com/xApologies/MK-ULTRA/blob/075e32a6f5307dc493aa98c09cd217384c6545f4/'
                check(r['link'].startswith(prefix),r['link'])
                path=unquote(r['link'][len(prefix):])
                p=a.sources/path
                check(sha(p)==r['sha256'] and p.read_bytes()==(f.parent/r['file']).read_bytes(),path)
                check(checked.setdefault(path,r['sha256'])==r['sha256'],path)
        check(len(checked)==9,'SQL source count')
        print('PASS',len(checked),'additional materialized SQL payloads from the study database ledgers.',flush=True)
        arrays={}
        for f in sorted((ROOT/'studies').glob('ER*/array_sources.tsv')):
            for r in records(f):
                k=r['repository_path']
                p=a.sources/k
                check(sha(p)==r['sha256'] and p.read_bytes()==(f.parent/r['file']).read_bytes(),k)
                check(arrays.setdefault(k,r['sha256'])==r['sha256'],k)
        check(len(arrays)==3,'Numerical inputs')
        print('PASS 3 distinct materialized numerical arrays.',flush=True)
    if a.replay:replay(a.sources)
    if a.reader:
        check(sha(a.reader)=='2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34','wrong r19 reader')
        args=[sys.executable,'-I','-B','-X','utf8',str(OLD/'verify.py'),'--reader',str(a.reader.resolve())]
        if a.replay:args.append('--replay')
        if a.sources:args.extend(['--sources',str(a.sources.resolve())])
        subprocess.run(args,cwd=OLD,check=True)
if __name__=='__main__':main()
