"""Cross-check sampled binary64 arithmetic separately from the exact archived comparisons."""
import sys, math, runpy, json, platform, numpy as np, scipy, decimal as de, hashlib
from pathlib import Path
import portable
assert __debug__ and type(np.log)==type(np.exp)==portable.Dispatcher
root=Path(sys.argv[1])
a=runpy.run_path(str(root/'studies/ER174/replay174.py'))
md=a['definitions']()[0]
summ=[]
def same(x,y,k):
 p=float(x); q=float(y)
 assert math.isfinite(p) and p==q,(k,p.hex(),q.hex())
 summ.append((k,p.hex(),q.hex()))
for flag in [True,False]:
 H,E,t,_=md['run_T'](2,flag,flag)
 out,end,r,edge,snap=a['run_observed'](md,H,E,flag)
 assert edge==flag and len(t)==8 and len(r)==108
 for row,(x,y) in enumerate(zip(t,a['table']('T0_T7_stage_metrics.csv' if flag else 'PAIR_CLOSURE_ABLATION_T0_T7.csv'),strict=True),2):
  assert x.keys()==y.keys() and x['stage']==y['stage'] and x['temporal_category']==y['temporal_category']
  for k in sorted(x.keys()-{'stage','temporal_category'}):same(x[k],y[k],[flag,'T',row,k])
 for row,(x,y) in enumerate(zip(r,a['table']('R0_R7_three_cycle_metrics.csv' if flag else 'PAIR_CLOSURE_ABLATION_R0_R7.csv'),strict=True),2):
  assert (x['stage'],x['cycle'],x['metric'])==(y['stage'],int(y['cycle']),y['metric'])
  same(x['value'],y['value'],[flag,'R',row,x['metric']])
assert len(summ)==424
print('Exact binary64 archived comparisons',len(summ),'T',sum(x[0][1]=='T'for x in summ))
de.getcontext().prec=85
observations={}
for label,fn,xs in [('log',np.log,np.r_[np.linspace(.5,1,2049),np.geomspace(1.e-12,.5,2049),np.nextafter(1.,0.)]),('exp',np.exp,np.r_[np.linspace(-28,0,4097),np.nextafter(0.,-1.)])]:
 ys=fn(xs)
 nearby=[]
 for a,b in zip(xs,ys,strict=True):
  x=de.Decimal.from_float(float(a))
  ref=float(x.exp() if label=='exp' else x.ln())
  if b!=ref:
   assert float(b)==math.nextafter(ref,float(b)),(a,b,ref)
   nearby.append([float(a).hex(),float(b).hex(),ref.hex()])
 observations[label]={'tested':len(xs),'exact_rounded':len(xs)-len(nearby),'one_step':nearby}
 print(label,len(xs),'nearest',len(xs)-len(nearby),'adjacent',len(nearby))
with Path(sys.argv[2]).open('x',encoding='utf8') as f:
 json.dump(dict(numpy=np.__version__,scipy=scipy.__version__,platform=platform.platform(),module_sha256=hashlib.sha256(portable.library.read_bytes()).hexdigest(),archived_comparisons=summ,kernel_samples=observations),f,indent=2)
