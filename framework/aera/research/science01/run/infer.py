"""Independent detector, current-balance check and blind nuisance removal."""
from pathlib import Path
import sys,json,math,csv,statistics
import numpy as np
from scipy.ndimage import convolve
from scipy.optimize import brentq
root=Path(sys.argv[1]);states=json.loads((root/'design.json').read_bytes())
Y=np.load(root/'means.npy',allow_pickle=False)
# Construct additive nuisance design and compute residual projector by a QR factorization.
X=np.array([[1,1,1],[1,0,1],[1,1,0],[1,0,0]],float)
u=np.linalg.qr(X,mode='complete')[0][:,-1]
u*=np.sign(u[0])
assert np.linalg.norm(u@X)<1e-13
s=.5; w=1/3;sig=.001/8;N=statistics.NormalDist();q=N.inv_cdf(.995)
power=lambda mu:N.cdf(-q-mu)+N.cdf(mu-q)
emin=brentq(lambda e:power(w*s**4*e/sig)-.90,0,.16)
def confidence(p,n):
 k=N.inv_cdf(.975);mid=(p+k*k/(2*n))/(1+k*k/n);rad=k*math.sqrt(p*(1-p)/n+k*k/(4*n*n))/(1+k*k/n)
 return [mid-rad,mid+rad]
# Explicit two-block stencil from its convolution mask, rows ordered by |offset|^2.
kernel=np.zeros((3,)*3);r=np.sum((np.indices((3,)*3)-1)**2,axis=0)
kernel[r==1]=-1/3;kernel[r==2]=-1/6;kernel[1,1,1]=4
lap=lambda a:convolve(a,kernel,mode='wrap')
def D(a):
 b=np.zeros_like(a);b[0,0,0]=a[0,0,0]-a[1,0,0];b[1,0,0]=-b[0,0,0];return b
output=[]
for d,sample in zip(states['rows'],Y,strict=True):
 n=d['n'];e=d['epsilon'];label=d['label']
 a=np.load(root/d['path'],allow_pickle=False)['states']
 peak=0
 for j,state in enumerate(a):
  v=state[0,0];m=np.zeros_like(v);last=m.copy();old=v.copy()
  for t in range(2):
   k=5*v if t==0 and j%2==0 else lap(v)+v
   v,m,old,last=2*v-old-s*s*(k+e*D(m)),2*m-last-s*s*(lap(m)+e*D(v)),v,m
   peak=max(peak,float(np.max(abs(state[t+1]-np.stack([m+v,m-v])))))
 assert peak<2e-12
 y=(a[:,2,:,1,0,0]-a[:,2,:,0,0,0]).sum(axis=1)/4
 delta=float(y@u)
 target=w*s**4*e
 if label=='smooth':
  t=2*np.pi/n;target=s**4*e*(4-(2-2*np.cos(t)))*np.sin(t)
 assert abs(delta-target)<2e-12,(n,label,delta,target)
 if e==0:assert np.max(abs(a[:,1:].mean(axis=2)))<2e-12
 if label=='rival':target=.05/48
 z=sample@u/sig
 # Independent difference of differences on raw sample means.
 assert np.max(abs(z-((sample[:,0]-sample[:,1])-(sample[:,2]-sample[:,3]))/(2*sig)))<2e-12
 expected=power(target/sig);m=len(z);f=np.mean(abs(z)>q);lim=5*math.sqrt(expected*(1-expected)/m)+2/m
 assert abs(f-expected)<=lim,(label,f,expected)
 output.append(dict(n=n,arm=label,epsilon=e,graph=delta,total=target,expected=expected,rejections=int((abs(z)>q).sum()),rate=float(f),wilson=confidence(f,m),mean_z=np.mean(z),sd_z=np.std(z,ddof=1),margin=lim,raw_max_error=peak))
summary=dict(threshold=q,epsilon90=emin,experiments_per_arm=12000,rows=output)
(root/'analysis.json').write_bytes(json.dumps(summary,indent=1).encode())
print(emin,max(x['raw_max_error'] for x in output))
for r in output:print(r['n'],r['arm'],*(round(r[k],6)for k in ('total','expected','rate')))
