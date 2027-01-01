"""Verify the research supplement with standard Python, independent of the recovery archive."""
from pathlib import Path
import csv,hashlib,json,re,sys,collections
from urllib.parse import unquote
if not __debug__: raise SystemExit('Enable assertions.')
root=Path(__file__).resolve().parent
def inside(k):
 p=(root/k).resolve()
 assert root in p.parents and p.is_file() and not (root/k).is_symlink(),k
 return p
def rows(name):
 with inside('registers/'+name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=set()
for l in (root/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
 h,k=l.split('  ',1);assert k not in manifest and sha(inside(k))==h,k
 manifest.add(k)
found={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
assert found==manifest|{'SHA256SUMS.txt'}, found^(manifest|{'SHA256SUMS.txt'})
print('PASS repository manifest',len(manifest),'files')
d=json.loads(inside('registers/decisions.json').read_text(encoding='utf8'))
s=rows('stages.csv')
assert [r['stage'] for r in s]==['%02d'%j for j in range(19)]
assert s[1]['workflow']=='On hold' and len({r['id'] for r in d})==len(d)==124
assert {r['status'] for r in d}=={'Established','Conditional','Ruled out','Unresolved'}
assert rows('decisions.csv')==[dict(r,evidence=' + '.join(r['evidence'])) for r in d]
history=inside('HISTORY.md').read_text(encoding='utf8')
for r in d:
 assert r['reason'] and r['consequence'] and r['claim'] and r['evidence']
 assert r['claim'] in history and r['reason'] in history and r['consequence'] in history
 assert r['id'].startswith(r['stage']+'-')
 for name in r['evidence']:inside(name)
 assert r['report']==s[int(r['stage'])]['report']
for item in s:
 assert inside(item['report']).read_bytes().startswith(b'%PDF-')
 assert sum(x['stage']==item['stage'] for x in d)==int(item['decisions'])
 if int(item['stage'])<5:continue
 folder=root/item['directory']
 for raw in (folder/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines():
  h,k=raw.split('  ',1);p=inside(item['directory']+'/'+k)
  assert folder in p.parents and sha(p)==h,k
print('PASS 19 stages and 124 decisions',dict(collections.Counter(r['status'] for r in d)))
refs={x['repository_path']:x['sha256'] for x in rows('pinned-sources.csv')}
assert len(refs)==744
uses=rows('source-uses.csv')
assert len(uses)==262 and len({k['repository_path'] for k in uses})==113
for u in uses:
 assert refs[u['repository_path']]==u['sha256']
 inside(u['evidence'])
linkcount=0
for p in root.glob('*.md'):
 for link in re.findall(r'\]\(([^) \n]+)\)',p.read_text(encoding='utf8')):
  k=unquote(link.split('#',1)[0])
  if k and not k.startswith('https://'):
   path=(root/k).resolve()
   assert root in path.parents and path.exists(),(p,k)
   linkcount+=1
print('PASS',linkcount,'local links from the new guides, 744 source references and 262 study links')
histories=[p.read_bytes() for p in (root/'studies').rglob('joint_history.csv')]
assert len(histories)>1 and len(set(histories))==1
assert len(histories[0].splitlines())==109
print('PASS',len(histories),'identical copies of the 108-observation History')
print('Use replay.py for the mathematical checks. P1 is on hold.')

