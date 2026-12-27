"""Locked synthetic experiment. Produce raw four-channel sample means independently of the test."""
import hashlib,json,sys,itertools
from pathlib import Path
import numpy as np
p=Path(__file__).parent
lock=json.loads((p/'checkpoints/000003.json').read_bytes())
dig=hashlib.sha256((p/'protocol.md').read_bytes()).hexdigest()
assert lock['task']=='P1' and lock['evidence']['protocol.md']==dig
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(731906)
def advance(x,x0,route,eps):
 lap=.5*(x-x[::-1])
 for vec in itertools.product((-1,0,1),repeat=3):
  r=sum(map(abs,vec))
  if r not in (1,2):continue
  other=np.roll(x,vec,(1,2,3))
  if route=='B':other=.5*(other+other[::-1])
  lap+=(x-other)/(3*r)
 for a,si in enumerate((1.,-1.)):
  flux=eps*si*(x[a,0,0,0]-x[a,1,0,0])
  lap[a,0,0,0]+=flux;lap[a,1,0,0]-=flux
 return 2*x-x0-.25*lap
def run(n,eps,smooth=False):
 init=np.zeros((2,n,n,n))
 if smooth:init[0]=np.sin(2*np.pi*np.arange(n)/n)[:,None,None]
 else:init[0,0,0,0]=1
 init[1]=-init[0]
 checks=[];ys=[]
 for sign in (1,-1):
  for route in 'BA':
   x=init*sign
   t=advance(x,x,route,eps)
   z=advance(t,x,'A',eps)
   np.save(out/'scratch.npy',np.empty(0)) if False else None
   mu=z.mean(axis=0)
   ys.append((mu[1,0,0]-mu[0,0,0])/2)
   checks.append(np.stack([x,t,z]))
 return np.array(ys),np.stack(checks)
rows=[];raw=[]
for n in (9,17,33):
 for label,e in [('clean',0.),('bias',0.),('weak',.01),('design',.025),('high',.05),('reverse',-.05),('rival',0.),('smooth',.05)]:
  y,traces=run(n,e,label=='smooth')
  # Preserve every microscopic field, not just the reduced detector.
  filename=f'{n}-{label}.npz'
  np.savez_compressed(out/filename,states=traces)
  r=np.array([1,-1,1,-1]);sgn=np.array([1,1,-1,-1])
  if label=='rival':y=y+r*sgn*(.05/96)
  dat=y+(.001/8)*rng.standard_normal((12000,4))
  if label!='clean':
   dat+=.03+.002*r-.004*sgn
   dat+=.002/8*(rng.standard_normal((12000,3))@np.array([np.ones(4),r,sgn]))
  raw.append(dat)
  rows.append(dict(n=n,label=label,epsilon=e,path=filename,detector=y.tolist()))
np.save(out/'means.npy',np.asarray(raw),allow_pickle=False)
(out/'design.json').write_bytes(json.dumps(dict(plan=dig,rows=rows),indent=1).encode())
