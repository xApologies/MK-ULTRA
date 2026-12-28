"""Run from the trusted installed series with python -I -B -X utf8.
Checks the ER91-96 append and both erratum checks. --full replays the inherited
series. --git-root DIR also checks all original GitHub paths and line bounds.
"""
import sys,csv,argparse,hashlib,json,re,subprocess,functools,urllib.parse
from pathlib import Path
import fitz
root=Path(__file__).resolve().parent
old=root.parent/'AERA_r19_ER90_20261228'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(f):
    with f.open(encoding='utf8',newline='') as fp:return list(csv.reader(fp,delimiter='\t'))[1:]
def check(condition,key):
    if not condition:raise ValueError(key)
def inventory(p):
    man=p/'SHA256SUMS.txt'
    items=[s.split('  ',1) for s in man.read_text('utf8').splitlines()]
    files={x.relative_to(p).as_posix():sha(x) for x in p.rglob('*') if x.is_file() and x!=man and '__pycache__' not in x.parts}
    check(len(items)==len(files) and {f:h for h,f in items}==files,'manifest '+p.name)
    check(not any(x.is_symlink() for x in p.rglob('*')),'unexpected symlink')
def run(p,*a):
    subprocess.run([sys.executable,'-I','-B','-X','utf8',str(p),*a],check=True)
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--full',action='store_true')
    cli.add_argument('--reader',type=Path)
    cli.add_argument('--git-root',type=Path)
    args=cli.parse_args()
    if args.reader and not args.full:cli.error('--reader requires --full')
    check(sha(old/'SHA256SUMS.txt')=='3c855335211f66d287905361f98f708d5dd3c90838aeeceb12951a6bbbaee01e','ER90 pin')
    inventory(old);inventory(root)
    idx='INDEX.tsv';pg='sources/pages.tsv';lk='sources/repository_links.tsv'
    for key,n in [(idx,100),(pg,850),(lk,2276)]:
        check((root/key).read_bytes().startswith((old/key).read_bytes()) and len(read(root/key))==n,key)
    records=json.loads((root/'records.json').read_bytes())['records']
    check([r['id'] for r in records]==['ER'+str(i) for i in range(91,97)],'IDs')
    index=[];pages=[];links=[]
    for r in records:
        k=r['id'];f=root/r['document']
        check(sha(f)==r['sha256'] and sha(root/r['script'])==r['script_sha256'],k)
        index.append([root.name,k,r['title'],r['document'],str(r['pages']),r['register'],r['sha256']])
        with fitz.open(f) as doc:
            check(len(doc)==r['pages'],k)
            for (_,h,n),p in zip(doc.get_toc(),doc,strict=True):
                check(n==p.number+1,k)
                pages.append([root.name,k,r['document'],str(n),h])
                links.extend([[k,str(n),x['uri']] for x in p.get_links()])
    check(index==read(root/idx)[94:] and pages==read(root/pg)[792:] and links==read(root/lk)[2102:],'PDF indexes')
    details=read(root/'sources/ER96_sources.tsv')
    check([x[:3] for x in details]==links,'citation sequence')
    if args.git_root:
        @functools.lru_cache(None)
        def source(c,p):
            check(re.fullmatch('[0-9a-f]{40}',c) and '..' not in Path(p).parts and not p.startswith('/'),'source')
            b=subprocess.check_output(['git','--no-replace-objects','-C',str(args.git_root),'show',c+':'+p])
            return hashlib.sha256(b).hexdigest(),len(b.splitlines())
        n=0
        for j,(r,k,u) in enumerate(read(root/lk)):
            if u=='https://arxiv.org/abs/math/0401153' and r=='ER57':continue
            check(u.startswith('https://github.com/xApologies/MK-ULTRA/blob/'),u)
            c,rest=u.split('/blob/',1)[1].split('/',1)
            p,_,span=rest.partition('#');p=urllib.parse.unquote(p)
            h,lines=source(c,p);n+=1
            if span.startswith('L'):
                nums=[int(t) for t in re.findall('[0-9]+',span)]
                check(1<=min(nums)<=max(nums)<=lines and nums==sorted(nums),u)
            if j>=2102:check(details[j-2102][3:]==[c,p,span,h],u)
        print('GitHub links checked',n,'unique commit/path pairs',source.cache_info().misses,'external citation excluded',flush=True)
    for item in records:run(root/item['script'])
    for filename in ['ER90_domain.py','limits.py']:run(root/'checks'/filename)
    if args.full:run(old/'verify.py','--full',*(['--reader',str(args.reader.resolve())] if args.reader else []))
    print('PASS. ER91-96 plus corrections. Index totals 100 reports, 850 pages, 2276 links. Conditional models only.')
if __name__=='__main__':main()
