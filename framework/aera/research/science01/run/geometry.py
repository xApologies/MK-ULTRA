"""D1–D2. Anonymous probe columns in, adjacency and coordinate certificate out."""
import sys,math,json,itertools,collections
from pathlib import Path
import numpy as np
from scipy.special import ive
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import shortest_path
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
def probes(n,d,rng):
 # Transmit only the nonzero off-diagonal wave responses to impulses, histories (0,e_j).
 N=n**d
 lab=rng.permutation(N);g=lab.reshape([n]*d)
 return [(int(i),int(j),.25) for k in range(d)for i,j in zip(lab,np.roll(g,1,k).ravel()) for i,j in [(i,j),(j,i)]]
def decode(records):
 nb=collections.defaultdict(set)
 for i,j,w in records:
  if w>0: nb[i].add(j)
 assert all(i in nb[j] for i in nb for j in nb[i])
 return nb
def develop(nb):
 n0=len(nb[0]);d=n0//2
 if n0%2 or len({len(v) for v in nb.values()})!=1:raise ValueError('nonuniform or odd valence')
 # Neighbors opposite iff only the center is common.
 def opp(x,i):
  y,=(j for j in nb[x]-{i} if nb[j]&nb[i]=={x})
  return y
 basis=[];coords={0:(0,)*d}
 for i in sorted(nb[0]):
  if i not in basis:basis.extend([i,opp(0,i)])
 frames={0:basis};q=collections.deque([0]);period=None
 while q:
  x=q.popleft()
  for k,y in enumerate(frames[x]):
   if y in frames:continue
   b=[]
   for a,z in enumerate(frames[x]):
    if a==(k^1):b.append(x)
    elif a==k:b.append(opp(y,x))
    else:
     w,=(nb[z]&nb[y])-{x};b.append(w)
   assert set(b)==nb[y]
   frames[y]=b;q.append(y)
   v=list(coords[x]);v[k//2]+=1-2*(k%2);coords[y]=tuple(v)
 assert len(coords)==len(nb)
 laps=[]
 for k in range(n0):
  s=0
  for t in range(1,len(nb)+1):
   s=frames[s][k]
   if not s:break
  laps.append(t)
 assert len(set(laps))==1
 n=laps[0]
 C=np.array([coords[i] for i in range(len(nb))])%n
 assert len(np.unique(C,axis=0))==n**d==len(C)
 for k in range(2*d):
  assert np.all((C[[frames[i][k] for i in range(len(C))]]-C-(1-2*(k%2))*np.eye(d,dtype=int)[k//2])%n==0)
 return C,d,n
def bfs(nb):
 dist={0:0};q=collections.deque([0])
 while q:
  i=q.popleft()
  for j in nb[i]:
   if j not in dist:q.append(j);dist[j]=dist[i]+1
 return np.array([dist[k]for k in range(len(dist))])
def spec(n,d):
 a=np.array([0.])
 for k in range(d):a=np.add.outer(a,4*np.sin(np.pi*np.arange(n)/n)**2).ravel()
 return a
def heat(vals):
 return [float(2*t*np.average(vals,weights=np.exp(-t*vals))) for t in times]
rng=np.random.default_rng(3901);times=[.001,1,2,4,400];results={'times':times,'grids':[]}
for dd in (2,3,4):
 r=probes(13,dd,rng);rng.shuffle(r);nb=decode(r)
 coord,d,n=develop(nb);assert (d,n)==(dd,13)
 dist=bfs(nb);assert np.array_equal(dist,np.minimum(coord,n-coord).sum(axis=1))
 balls=[int((dist<=k).sum())for k in (2,5)]
 assert balls==[sum(2**j*math.comb(d,j)*math.comb(k,j)for j in range(1+min(d,k)))for k in (2,5)]
 row={'d':d,'period':n,'counts':balls,'slope':math.log(balls[1]/balls[0])/math.log(2.5),'finite':heat(spec(n,d)),'no_wrap':[4*d*t*(1-ive(1,2*t)/ive(0,2*t))for t in times]}
 if d==2:
  def eig():
   m=np.zeros((len(nb),)*2)
   for a,b in nb.items():m[a,list(b)]=-1;m[a,a]=len(b)
   return np.linalg.eigvalsh(m)
  assert np.max(abs(eig()-np.sort(spec(n,d))))<5e-13
  v=int(dist.argmax());nb[0].add(v);nb[v].add(0)
  try:develop(nb);raise AssertionError
  except ValueError as exc:row['chord_rejected']=str(exc)
  row['chord_counts']=[int((bfs(nb)<=k).sum()) for k in (2,5)];row['chord_spectrum']=heat(eig())
 results['grids'].append(row)
 np.save(out/('embedding%d.npy'%d),coord,allow_pickle=False)
# Same low-order counts, same spectrum and different adjacency up to relabeling.
vs=list(itertools.product(range(4),repeat=2));cc=[]
for rook in (True,False):
 def adj(i,j):
  a,b=(np.array(i)-j)%4
  return i!=j and ((a*b==0) if rook else ((a,b) in {(0,1),(0,3),(1,0),(3,0),(1,1),(3,3)}))
 A=np.array([[int(adj(i,j))for j in vs] for i in vs])
 assert np.array_equal(A@A,4*np.eye(16)+2*np.ones_like(A))
 cc.append(sum(all(A[i,j]for i,j in itertools.combinations(ix,2))for ix in itertools.combinations(range(16),4)))
assert cc==[8,0];results['cliques4']=cc
# S^0 injection, finite and reciprocal charts, fiber ambiguity, suspension poles.
for root in (1,1j):
 q=np.array([root,1])/2
 assert (q[0]/q[1])**2==root**2 and abs(np.vdot(q,q)-.5)<1e-14
worst=0
for i in range(256):
 z=complex(*rng.normal(size=2));e=np.exp(1j*rng.uniform(-np.pi,np.pi));nu=rng.uniform(-1,1)
 a,b=e*np.array([z,1])/np.sqrt(1+abs(z)**2)
 xy,zw=np.sqrt(1-nu*nu)*np.array([a,b])
 inv=e*z/abs(z)*np.array([1,1/z])/np.sqrt(1+abs(1/z)**2)
 worst=max(worst,abs(xy/zw-z),abs(zw/abs(zw)-e),abs(abs(xy)**2+abs(zw)**2+nu*nu-1),np.linalg.norm(inv-[a,b]),abs(2*a*b.conjugate()-2*z/(1+abs(z)**2)))
assert worst<1e-13;results['chart_errors']=float(worst)
# Finite torus, step phase positive. Test exact group gradient by independent finite differences.
def offsets(edge):
 return [(np.array(a), (1/3 if sum(map(abs,a))==1 else 1/6) if edge else 1.) for a in itertools.product((-1,0,1),repeat=3) if 0<sum(map(abs,a))<=1+int(edge)]
def symbol(q,edge):
 b=np.cos(q);return 2*sum(1-b) if not edge else 4-2/3*sum(b)-2/3*(b[0]*b[1]+b[1]*b[2]+b[2]*b[0])
s=.5;results['dispersion']=[]
for edge in (False,True):
 off=offsets(edge)
 assert np.allclose(sum(w*np.outer(v,v)for v,w in off),2*np.eye(3))
 for f in ((1,0,0),(1,1,0),(1,1,1),(1,2,3)):
  k=2*np.pi*np.array(f);kn=np.linalg.norm(k);unit=k/kn
  for N in (16,32,64,128):
   h=1/N;q=k*h;tau=h*s
   lam=sum(w*(1-np.cos(v@q))for v,w in off)
   assert abs(lam-symbol(q,edge))<4e-14
   theta=lambda x:2*np.arcsin(s*np.sqrt(symbol(x,edge))/2)
   th=theta(q);vel=s*sum(w*v*np.sin(v@q)for v,w in off)/(2*np.sin(th))
   fd=np.array([(theta(q+u*2e-6)-theta(q-u*2e-6))/(4e-6*s) for u in np.eye(3)])
   assert np.linalg.norm(vel-fd)<3e-8
   # amplitude initialized at t=0 and t=dt at the positive standing-wave phase
   a,b=1,1-s*s*lam/2
   for t in range(1,2*N):a,b=b,(2-s*s*lam)*b-a
   assert abs(b-np.cos(th*2*N))<5e-11
   q4=sum(w*(v@q)**4/24 for v,w in off)
   # lambda <= |q|², R2 <= q4. Bound arcsin(x)-x via its derivative.
   y=s*np.linalg.norm(q)/2
   bound=(q4/np.linalg.norm(q)+s*s*np.linalg.norm(q)**3/(12*np.sqrt(1-y*y)))/h
   assert abs(b-np.cos(kn))<=bound+5e-11 and abs(th/tau-kn)<=bound
   results['dispersion'].append(dict(stencil=18 if edge else 6,mode=f,N=N,phase_error=abs(th/tau-kn),field_error=abs(b-np.cos(kn)),bound=bound,radial=float(vel@unit),transverse=np.linalg.norm(vel-unit*(vel@unit)),gradient_check=np.linalg.norm(vel-fd)))
# fixed-value vs cyclic endpoint, local readout, constant mode
L=np.diag(np.full(15,2.))-np.diag(np.ones(14),1)-np.diag(np.ones(14),-1)
assert np.allclose(np.linalg.eigvalsh(L),4*np.sin(np.pi*np.arange(1,16)/32)**2)
results['ends']={'dirichlet_low':np.linalg.eigvalsh(L)[0],'periodic_low':0,'pair_blur_nyquist':abs((1+np.exp(1j*np.pi))/2)}
(out/'geometry.json').write_text(json.dumps(results,indent=1,default=float)+'\n',encoding='utf8',newline='\n')
print(results['grids']);print(results['dispersion'][-4:])
