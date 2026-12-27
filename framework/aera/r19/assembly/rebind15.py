"""Reconcile persistent r15 identities against the r16 browser's measured ledger."""
from blocks11 import *
import difflib,copy,subprocess
P=J/'flow'
def sec(v):
 s='';a=[]
 for x in v:
  if x['kind'].startswith('H'):s=x['key']
  a.append(s)
 return a
def older():return json.loads(gzip.decompress((B/'assembly/final_boundaries.json.gz').read_bytes()))
def gather():
 w={}
 for r in read(E/'chapter_manifest.json'):
  ch=r['id'];folder=F/'volumes'/r['group']
  q=read(folder/(ch+'-discovery.json'))
  assert q['source']==sha(folder/(ch+'-001.json'))
  assert q['engine']==sha(F/'render_engine.js')
  w[ch]=q['blocks']
  if q['math']['remainingOverflow']:print('Overflow',ch,q['math']['remainingOverflow'])
 archive(A/'discovery_boundaries.json.gz',w)
 return w
def bind(current,apply=False):
 old=older()
 orig=read(B/'edition/build/r15_flow.json')
 assert set(old)==set(orig)==set(current)
 book=copy.deepcopy(orig)
 overrides=read(A/'overrides16.json')if(A/'overrides16.json').exists()else {}
 mapping={};audit=[];pending=[];edits=[];units=[];styled=[];special={};extra=[]
 for c,l in old.items():
  new=current[c];os=sec(l);ns=sec(new)
  assert [x['key']for x in l if x['kind'].startswith('H')]==[x['key']for x in new if x['kind'].startswith('H')]
  def seq(arr,secs):return [(s,v['stamp'],v['tail'])for s,v in zip(secs,arr)]
  before=seq(l,os);after=seq(new,ns)
  def shape(x):return x['kind'],x['key']
  matches=difflib.SequenceMatcher(None,before,after,autojunk=False)
  for role,i,z,j,k in matches.get_opcodes():
   if role!='equal':edits.append(dict(chapter=c,old_range=[i,z],new_range=[j,k],old=[v['stamp']for v in l[i:z]],current=[v['stamp']for v in new[j:k]]))
   same=(z-i)==(k-j) and [(shape(v),s)for v,s in zip(l[i:z],os[i:z])]==[(shape(v),s)for v,s in zip(new[j:k],ns[j:k])]
   if not same and j<k:extra.append([c,i,z,j,k])
   for u in range(i,z):
    key=f'{c}:{u}';a=l[u]
    if key in overrides:
     rev=overrides[key];t=rev['ordinal'];why=rev['reason']
     assert rev['stamp']==new[t]['stamp'] and rev['section']==ns[t] and why
    elif role=='equal':
     t=j+u-i;why='Exact section, browser stamp and final words'
    elif same:
     t=j+u-i;why='Source revision between exact unchanged anchors. Section and ordered block types and persistent keys agree across this interval.'
    else:
     pending.append(key);continue
    b=new[t]
    mapping[key]=t
    special[key]=dict(ordinal=t,stamp=b['stamp'],section=ns[t],reason=why)
    audit.append(dict(old=key,new=t,old_section=os[u],section=ns[t],old_stamp=a['stamp'],stamp=b['stamp'],reason=why))
 if pending:
  dump(A/'binding_pending.json',dict(pending=pending,changed=edits,structural=extra))
  print('Manual review needed',len(pending),extra[:30]);return False
 for c,plan in book.items():
  def target(i):return mapping[c+':'+str(i)]
  v=current[c]
  for m in plan['boundary']:
   prior=m['ordinal'];a=old[c][prior]
   assert a['stamp']==m['stamp']
   t=target(prior)
   styled.append(dict(chapter=c,r15=prior,r16=t,original=m['stamp'],current=v[t]['stamp'],styles=m['styles'],reasons=m['reasons']))
   m.update(ordinal=t,stamp=v[t]['stamp'])
  union={}
  for r in plan['boundary']:
   i=r['ordinal']
   if i not in union:union[i]=copy.deepcopy(r);continue
   p=union[i]
   assert p['stamp']==r['stamp']
   for k,x in r['styles'].items():
    assert p['styles'].get(k,x)==x,(c,i,r,p)
    p['styles'][k]=x
   p['reasons'].extend(r['reasons'])
   if r.get('nextList'):p['nextList']=True
  plan['boundary']=list(union.values())
  for r in plan['readingUnits']:
   i=r['first'];j=r['last']
   assert old[c][i]['stamp']==r['start']and old[c][j]['stamp']==r['end']
   a=target(i);b=target(j);assert a<=b
   units.append(dict(chapter=c,old=[i,j],current=[a,b],old_length=j-i+1,length=b-a+1,reasons=r['reasons']))
   r.update(first=a,last=b,start=v[a]['stamp'],end=v[b]['stamp'])
  order=[target(i)for i in range(len(old[c]))]
  assert order==sorted(order),c
 assert len(units)==sum(len(x['readingUnits'])for x in orig.values()) and len(styled)==sum(len(x['boundary'])for x in orig.values())
 assert sum(len(v)for v in old.values())==len(mapping)
 inherited=read(B/'edition/build/bound.json')
 out={}
 for k,ref in inherited['B'].items():
  c=k.split(':')[0];i=ref['i'];x=old[c][i]
  assert x['stamp']==ref['stamp'],(k,i,x['stamp'],ref['stamp'])
  t=special[c+':'+str(i)];u=current[c][t['ordinal']]
  if i!=t['ordinal'] or x['stamp']!=t['stamp'] or x['tail']!=u['tail']:
   out[k]=t
   ref.update(i=t['ordinal'],stamp=t['stamp'],section=t['section'])
 dump(A/'binding_overrides.json',out)
 dump(A/'binding_support.json',dict(source=sha(E/'chapter_manifest.json'),r15_boundaries=sha(B/'assembly/final_boundaries.json.gz'),engine=sha(F/'render_engine.js'),entries=len(mapping),unmatched_new=sum(map(len,current.values()))-len({(k.split(':')[0],v)for k,v in mapping.items()}),distinct_after_merge=sum(len(l['boundary'])for l in book.values()),all_changed_intervals=edits,updated_anchors=len(out),inherited_styles=styled,inherited_units=units))
 csvout(A/'old_to_new.csv',audit)
 if apply:
  dump(F/'r16_flow.json',book)
  dump(F/'bound.json',inherited)
  print('Rebound inherited constraints',sha(F/'r16_flow.json'),len(mapping),len(units),len(styled),len(out))
 return True
if __name__=='__main__':
 os.environ['AERA_LAYOUT']=str(F/'bound.json')
 os.environ['AERA_TRIALS']=json.dumps(dict(discover=True))
 if '--apply-only' not in sys.argv:
  subprocess.run([sys.executable,'-B','-X','utf8',str(A/'volumes.py')],check=True)
 sys.exit(0 if bind(gather(),True)else 2)
