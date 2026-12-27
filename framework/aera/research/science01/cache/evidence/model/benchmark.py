"""From a six-neighbor wave to a paired, periodically switched graph.
Run with Python 3.11+, NumPy. No external files, network or random data downloads.
The tests concern an expressly specified mathematical model. No detector fit is performed.
"""
from pathlib import Path
from itertools import product,combinations_with_replacement
from collections import Counter
import math,sys,json,csv
import numpy as np
from numpy import sin,cos,sqrt,pi
if not __debug__:raise RuntimeError('Use Python without optimization')
rng=np.random.default_rng(26122026)
U=np.eye(3,dtype=int)
edges=np.array([d for d in product([-1,0,1],repeat=3) if 0<sum(map(abs,d))<=2])
one=np.array([d for d in edges if next(i for i in d if i)>0])
unit=one/np.linalg.norm(one,axis=1)[:,None]
def weight(d):return (1/3 if np.sum(abs(d))==1 else 1/6)
def save(folder,n,rows):
 with (folder/(n+'.csv')).open('x',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def norm(v):return np.linalg.norm(v)
def error(v):return float(np.max(np.abs(v)))
def nearest(q):return 4*np.sum(sin(q/2)**2,axis=-1)
def symbol(q):
 # Cancellation-safe expression in terms of y = sin²(q/2)
 y=sin(q/2)**2
 return 4*np.sum(y,axis=-1)-(8/3)*np.sum(y*np.roll(y,1,axis=-1),axis=-1)
def phase(lam,s):
 y=s*sqrt(lam)*.5
 if np.any((y<=0)|(y>=1)):raise ValueError("Strict oscillatory branch required")
 return 2*np.arcsin(y)
def velocity(q,s,new=False):
 lam=(symbol if new else nearest)(q)
 grad2=sin(q)
 if new:
  co=cos(q)
  grad2=grad2*(1+np.roll(co,1,axis=-1)+np.roll(co,-1,axis=-1))/3
 return grad2/sqrt(lam*(1-s*s*lam/4))[...,None]
def toy(out):
 s=.5;z=.05;c=299792458.; k=2*pi*100/c
 rows=[]
 for key,v in [('axis',[1.,0,0]),('body',[1.,1.,1.]),('oblique',[1.,2.,3.])]:
  n=v/norm(v);q=z*n;A=sum(n**4)
  vg=velocity(q,s)
  radial=vg@n;lead=1-z*z*(A-s*s)/8
  fd=(phase(nearest(q+1e-6*n),s)-phase(nearest(q-1e-6*n),s))/(2e-6*s)
  assert abs(radial-fd)<3e-9 and abs(lead-radial)<1e-6
  rows.append(dict(direction=key,quartic=A,exact_radial=radial,speed_norm=norm(vg),approximation=lead,
    transverse=norm(vg-radial*n),error=abs(radial-lead),finite_difference=fd,illustrative_limit_m=sqrt(8*3e-15/(A-s*s))/k,
    planck_length_deficit=(A-s*s)*(1.616255e-35*k)**2/8))
 save(out,'toy',rows)
 dirs=rng.normal(size=(4096,3));dirs/=np.linalg.norm(dirs,axis=1,keepdims=True)
 tests=[]
 for x in [.2,.1,.05,.025,.0125]:
  for j in [0,1]:
   A=np.sum(dirs**4,axis=1)
   v=velocity(x*dirs,s,j)
   proj=np.sum(dirs*v,axis=1);leading=1-x*x*((1 if j else A)-s*s)/8
   tests.append(dict(ka=x,scheme=['nearest','isotropic4'][j],max_radial_error=error(proj-leading),
    observed_direction_range=np.ptp(proj),max_transverse=np.max(np.linalg.norm(v-proj[:,None]*dirs,axis=1))))
 save(out,'directions',tests)
 for i in [0,1]:
  a=tests[i::2]
  assert all(13<w['max_radial_error']/v['max_radial_error']<19 for w,v in zip(a,a[1:]))
  assert 2**(3.9 if i else 1.9)<a[-2]['observed_direction_range']/a[-1]['observed_direction_range']<2**(4.1 if i else 2.1)
 return dict(probes=4096,radial=rows,spread_at_005=tests[4:6])
def shift(f,d):return np.roll(f,tuple(-int(i) for i in d),axis=(0,1,2))
def lap(f):
 v=np.zeros_like(f)
 for d in edges:v+=weight(d)*(f-shift(f,d))
 return v
def full(f,step,unbalance=0.):
 # f axes (x,y,z,2,channels), internal conductance 1/2.
 v=.5*(f-np.flip(f,axis=3))
 for d in edges:
  other=shift(f,d)
  if step%2:other=other.mean(axis=3,keepdims=True)
  v+=weight(d)*(f-other)
 if unbalance:
  # Increase one undirected macro-edge between plus sites only.
  i=(0,0,0,0);j=(1,0,0,0);t=unbalance*(f[i]-f[j]);v[i]+=t;v[j]-=t
 return v
def topology():
 # Strip coordinates and edge weights from the macrograph. Recover an axial frame.
 N=9;ids=rng.permutation(N**3).reshape((N,)*3)
 neighbors={int(i):set() for i in ids.flat}
 for d in edges:
  for i,j in zip(ids.flat,shift(ids,d).flat):neighbors[int(i)].add(int(j))
 A={i:{j for j in row if len(row&neighbors[j])==8}for i,row in neighbors.items()}
 counts=Counter(len(row&neighbors[j])for i,row in neighbors.items()for j in row)
 assert all(len(row)==6 for row in A.values())and set(counts)=={6,8}
 root=0;unpaired=A[root].copy();init=[]
 while unpaired:
  j=min(unpaired);unpaired.remove(j)
  opp=[k for k in unpaired if A[k]&A[j]=={root}];assert len(opp)==1
  init+=[j,opp[0]];unpaired.remove(opp[0])
 # Transport the frame by axial squares. Recover all coordinates and check every loop.
 F={root:init};C={root:(0,0,0)};queue=[root];disps=[q*sg for q in U for sg in (1,-1)]
 for i in queue:
  for a,j in enumerate(F[i]):
   g=[]
   for b,k in enumerate(F[i]):
    if b==a:g.append(next(t for t in A[j] if A[t]&A[i]=={j}))
    elif b==a^1:g.append(i)
    else:
     z=A[j]&A[k]-{i};assert len(z)==1
     g.append(next(iter(z)))
   cc=tuple((C[i]+disps[a])%N)
   if j not in F:queue.append(j);F[j]=g;C[j]=cc
   assert F[j]==g and C[j]==cc
 assert len(set(C.values()))==N**3
 for i,row in neighbors.items():assert {C[j]for j in row}=={tuple((C[i]+d)%N)for d in edges}
 # Rank of the dyadic records with one record per unoriented axis or face line.
 tri=list(combinations_with_replacement(range(3),2))
 basis=np.array([[v[i]*v[j]*(1 if i==j else 2)for i,j in tri]for v in unit])
 assert np.linalg.matrix_rank(basis)==6
 z=rng.normal(size=(6,128));b=basis@z;pinv=np.linalg.pinv(basis)
 assert error(pinv@b-z)<1e-13
 bad=b[:,0].copy();bad[0]+=.1;defect=norm(bad-basis@pinv@bad)
 assert defect>1e-3
 return dict(permuted_vertices=len(C),directed_neighbor_counts=dict(counts),all_oriented_steps_checked=len(C)*6,
  coordinate_assignment_bijective=True,dyad_rank=6,coefficient_recovery=error(pinv@b-z),inconsistent_input_norm=defect)
def direct(out):
 N=9; s=.5; x=rng.normal(size=(N,N,N,2,3)); x-=x.mean((0,1,2,3),keepdims=True)
 y=rng.normal(size=x.shape);y-=y.mean((0,1,2,3),keepdims=True)
 a=x.mean(3);b=y.mean(3);peak=0.;rows=[];mismatch=0.
 for step in range(240):
  z=full(x,step);peak=max(peak,error(z.mean(3)-lap(a)))
  if step==0:mismatch=error(full(x,step,.07).mean(3)-lap(a))
  x,y=2*x-y-s*s*z,x
  a,b=2*a-b-s*s*lap(a),a
  rows.append(dict(step=step+1,cell_rms=np.mean(a**2)**.5,hidden_rms=np.mean((x[...,0,:]-x[...,1,:])**2)**.5/2,projected_difference=error(x.mean(3)-a)))
 save(out,'paired_run',rows)
 err=max(r['projected_difference']for r in rows)
 assert err<3e-12 and peak<2e-11 and mismatch>1e-6
 return dict(vertices=2*N**3,channels=3,steps=len(rows),largest_mean_error=err,largest_operator_error=peak,
             unequal_edge_countertest=mismatch)
def floquet(out):
 rows=[];cases=[]
 for s in [.5,.6]:
  N=33;q=np.array([16,16,0])*2*pi/N;l=symbol(q)
  xe=s*s*(1+l);xo=s*s*5
  M=lambda x:np.array([[2-x,-1],[1,0]])
  F=M(xo)@M(xe);tr=(2-xe)*(2-xo)-2
  assert abs(tr-np.trace(F))<1e-12 and max(xe,xo,s*s*l)<4
  radius=max(abs(np.linalg.eigvals(F)))
  assert (s==.5 and abs(radius-1)<1e-12)or(s==.6 and radius>1.1)
  v=np.array([1.,0.])
  for j in range(81):
   rows.append(dict(s=s,period=j,steps=2*j,history_norm=norm(v)))
   v=F@v
  cases.append(dict(s=s,lambda_macro=l,x_even=xe,x_odd=xo,trace=tr,radius=radius,final_norm=rows[-1]['history_norm']))
 save(out,'switching',rows)
 return cases

# Symbols in the gauge sector carry lower indices. p=(-time,spatial), metric (-,+,+,+).
metric=np.diag([-1.,1.,1.,1.])
def gauge(p,x):
 return np.outer(p,x)+np.outer(x,p)
def fix(p,h):
 if p[0]==0:raise ValueError('The radiative gauge does not apply to static sources')
 x0=h[0,0]/(2*p[0])
 x=(h[0]-p*x0)/p[0]
 return h-gauge(p,x)
def E(p,h):
 # 1/2 times [p² h - p v - v p + pp tr(h) + metric (pp:h - p² tr(h))]
 u=metric@p;v=h@u;tr=np.sum(metric*h);s=p@u
 return .5*(s*h-gauge(p,v)+np.outer(p,p)*tr+metric*(u@v-s*tr))
def unpack(v,n=4):
 a=np.zeros((n,n),dtype=np.result_type(v,float))
 for s,(i,j) in zip(v,combinations_with_replacement(range(n),2)):a[i,j]=a[j,i]=s
 return a
def pack(h):return h[np.triu_indices(len(h))]
def M(p):return np.stack([pack(E(p,unpack(e)))for e in np.eye(10)],axis=1)
def rank(A):return int(np.linalg.matrix_rank(A,tol=1e-9))
def waves(p):
 op=M(p)
 z=np.linalg.svd(op)[2][4:]
 assert rank(op)==4
 f=np.stack([pack(fix(p,unpack(v))) for v in z])
 assert rank(f)==2
 return z
def strain(p,h):
 return .5*(p[0]**2*h[1:,1:]+np.outer(p[1:],p[1:])*h[0,0]-p[0]*gauge(p[1:],h[0,1:]))
def gauge_checks():
 err=np.zeros(7)
 for n in range(128):
  q=rng.uniform(-1.7,1.7,3);u=q/norm(q)
  freq=sqrt(symbol(q));p=np.r_[-freq,u*freq]
  z=waves(p);ym=p.copy();ym[0]*=.7
  X=np.stack([pack(gauge(p,v)) for v in np.eye(4)])
  assert rank(X)==4 and rank(M(ym))==6
  h=unpack(z.T@rng.normal(size=6));f=fix(p,h)
  k=unpack(rng.normal(size=10)+1j*rng.normal(size=10))
  v=[error(M(p)@X.T),error((metric@ym)@E(ym,k)),error(f[0]),abs(np.trace(f)),
    error(f[1:,1:]@u),error(strain(p,h)-strain(p,f)),error(E(p,h))]
  err=np.maximum(err,v)
 assert error(err)<1e-10
 return dict(directions=128,null_operator_rank=4,off_shell_operator_rank=6,gauge_rank=4,null_kernel=6,
  physical_rank=2,errors=dict(zip(['gauge','bianchi','temporal','trace','transverse','tidal','field_equation'],err.tolist())))
def chain(out):
 # Begin with the null space of the field equation, without any prior TT projection.
 N=9; s=.5;m=np.array([1,-2,1]);q=2*pi*m/N;d=q/norm(q)*sqrt(symbol(q))
 p=np.r_[-norm(d),d];theta=phase(symbol(q),s)
 basis=waves(p)
 # An orthogonal projector onto the null space is independent of the SVD basis.
 h=unpack(basis.T@(basis@(rng.normal(size=10)+1j*rng.normal(size=10))))*1.e-5
 perturb=gauge(p,rng.normal(size=4)+1j*rng.normal(size=4))*1.e-5
 amp=fix(p,h)[1:,1:]
 assert norm(amp)>1.e-7
 rec=np.array([[v[i]*v[j]*(1 if i==j else 2)for i,j in combinations_with_replacement(range(3),2)]for v in unit])
 inv=np.linalg.pinv(rec)
 # 9 spatial records plus 4 independently supplied temporal records, propagated
 # on the same oscillatory branch. Each input and its gauge-shifted copy use distinct hidden data.
 xyz=np.indices([N]*3).transpose(1,2,3,0);alpha=xyz@q
 def encode(H):return np.r_[rec@pack(H[1:,1:]),H[0,:]]
 def decode(v):
  H=unpack(np.zeros(10,dtype=complex)); H[0]=v[9:];H[:,0]=v[9:]
  H[1:,1:]=unpack(inv@v[:9],3)
  return H
 b=np.r_[encode(h),encode(h+perturb)]
 def ideal(step):return (np.exp(1j*(alpha-step*theta))[...,None]*b).real
 def initial(step):
  visible=ideal(step);hidden=rng.normal(size=visible.shape)*2.5e-6
  return np.stack([visible+hidden,visible-hidden],axis=3)
 x=initial(0);prev=initial(-1);rows=[]
 for it in range(101):
  A=x.mean(3)
  # Exact real-signal quadrature for one known harmonic with distinct conjugate.
  coef=2*np.mean(A*np.exp(-1j*alpha)[...,None],axis=(0,1,2))
  obs=coef*np.exp(1j*it*theta)
  got,alt=decode(obs[:13]),decode(obs[13:])
  terr=error(fix(p,got)[1:,1:]-amp)/norm(amp)
  realerr=error(A-ideal(it))/norm(b)
  rows.append(dict(step=it,relative_channel_error=realerr,relative_TT_error=terr,relative_gauge_error=error(fix(p,got)-fix(p,alt))/norm(amp),
   relative_tidal_error=error(strain(p,alt)-strain(p,h))/norm(strain(p,h))))
  x,prev=2*x-prev-s*s*full(x,it),x
 save(out,'tensor_packet',rows)
 peak={k:max(v[k]for v in rows)for k in rows[0]if k!='step'}
 assert max(peak.values())<1.e-10
 return dict(mode=m.tolist(),side=N,channels_per_copy=13,gauge_copies=2,steps=100,initial_temporal_norm=norm(h[0]),tt_norm=norm(amp),peak=peak)
def solve_contrast(rho,a):
 if abs(np.mean(rho))>1e-12*max(error(rho),1.e-50):raise ValueError("Nonzero mean violates periodic solvability")
 N=rho.shape[0]
 q=np.stack(np.meshgrid(*([np.fft.fftfreq(N)*2*pi]*3),indexing='ij'),axis=-1)
 l=symbol(q);rhs=4*pi*np.fft.fftn(rho)*a*a;l[0,0,0]=1.;rhs[0,0,0]=0.
 return np.fft.ifftn(-rhs/l).real
def matter(out):
 # Dimensionless c=G=1. Static source T00 is a periodic zero-mean density contrast.
 rows=[]
 for N in [9,17,33,65]:
  a=2*pi/N;grid=np.indices((N,)*3)*a
  eps=1.e-5
  rho=eps*(cos(grid[0])+0.35*sin(grid[1]+2*grid[2]))
  try:solve_contrast(rho+.1*eps,a)
  except ValueError:pass
  else:raise AssertionError("Allowed nonzero mean")
  phi=solve_contrast(rho,a)
  exact=-4*pi*eps*(cos(grid[0])+.35*sin(grid[1]+2*grid[2])/5)
  residual=error(-lap(phi)/a**2-4*pi*rho)/error(4*pi*rho)
  assert error(2*phi)<.0003
  rows.append(dict(N=N,spacing=a,relative_potential_error=norm(phi-exact)/norm(exact),relative_Poisson_residual=residual,max_abs_h00=2*error(phi)))
  assert residual<1e-9
 save(out,'poisson',rows)
 orders=[math.log(x['relative_potential_error']/y['relative_potential_error'])/math.log(y['N']/x['N'])for x,y in zip(rows,rows[1:])]
 assert abs(orders[-1]-2)<.03
 rho=.00001;d=np.array([1,2,-1.])*0.4;p=np.r_[0.,d]
 phi=-4*pi*rho/(d@d)
 h=-2*phi*np.eye(4);expected=np.zeros((4,4));expected[0,0]=8*pi*rho
 r=error(E(p,h)-expected)/expected[0,0];assert r<1.e-12
 bad=np.diag([0,1.,0,0]);assert norm((metric@p)@bad)>0
 return dict(orders=orders,full_static_E_relative_error=r,nonconserved_defect=norm((metric@p)@bad),offset_tests_rejected=len(rows),zero_mode_operator_vanishes=bool(error(M(np.zeros(4)))==0))
def limit(out):
 modes=np.array([p for p in product(range(-2,3),repeat=3) if np.any(p)])
 amplitudes=(1+np.sum(modes**2,axis=1))**(-1.5)
 w=np.linalg.norm(modes,axis=1);s=.5;rows=[]
 for N in [11,21,41,81,161,321]:
  a=2*pi/N;dt=a*s;Om=phase(symbol(a*modes),s)/dt
  f=np.exp(-1j*Om);g=np.exp(-1j*w)
  err=norm((f-g)*amplitudes)/norm(amplitudes)
  # Upper bound on mismatch of the normal-ordered free unitary for <= 3 total quanta.
  bound=3*error(Om-w)
  rows.append(dict(N=N,ka_max=max(w)*a,relative_L2_at_t1=err,three_quanta_bound=min(2,bound),
   worst_single_particle_error=error(f-g),max_abs_frequency_error=error(Om-w)))
 save(out,'refinement',rows)
 order=math.log(rows[-2]['relative_L2_at_t1']/rows[-1]['relative_L2_at_t1'])/math.log(321/161)
 assert abs(order-2)<.01
 return dict(modes=len(modes),observed_order=order,rows=rows)
def operators():
 # Four self-adjoint coefficients after tying the two trace-mixing terms.
 # Check the kernel of the gauge substitution at many momenta.
 rows=[]
 for q in [[2.,1.,0.,0.],[1.,1.,1.,0.],[-1.,2.,3.,4.],[0.,0.,1.,1.]]:
  p=np.asarray(q);u=metric@p;z=p@u
  for xi in np.eye(4):
   h=gauge(p,xi);v=h@u;tr=np.sum(metric*h)
   rows.extend(np.stack([pack(z*h),pack(gauge(p,v)),pack(np.outer(p,p)*tr+metric*(u@v)),pack(metric*z*tr)],axis=1))
 r=np.stack(rows)
 assert rank(r)==3 and error(r@np.array([1.,-1.,1.,-1.]))<1.e-12
 return dict(gauge_constraints_rank=rank(r),normalized_coefficients=[1,-1,1,-1])
def spectral(out):
 # Dimensionless diffusion clock, even/odd graph switching not a diffusion process.
 # This is the heat trace of the autonomous coarse Laplacian only.
 rows=[]
 for N in [9,17,33,65,129]:
  q=np.fft.fftfreq(N)*2*pi
  yy=sin(q/2)**2
  a,b,c=np.meshgrid(yy,yy,yy,indexing="ij",sparse=True)
  l=4*(a+b+c)-(8/3)*(a*b+a*c+b*c)
  for time in [0.01,.1,1.,3.,10.,30.,100.,1000.]:
   he=np.exp(-time*l)
   rows.append(dict(N=N,diffusion=time,return_prob=np.mean(he),spectral_dimension=2*time*np.sum(l*he)/np.sum(he)))
 save(out,'heat',rows)
 mid=next(r for r in rows if r['N']==129 and r['diffusion']==30.)
 assert abs(mid['spectral_dimension']-3)<.1 and rows[-1]['spectral_dimension']<2.5
 return dict(intermediate=mid,late=rows[-1])
def main(out):
 out.mkdir(exist_ok=False,parents=True)
 results=dict(version='conditional research benchmark 1',seed=26122026,toy=toy(out),
  geometry=topology(),heat=spectral(out),coefficient_test=operators(),dynamic=direct(out),switching=floquet(out),gauge=gauge_checks(),
  tensor_run=chain(out),static=matter(out),refinement=limit(out))
 (out/'benchmark.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n',encoding='utf8')
 print('All benchmark checks passed in',out)
if __name__=='__main__': main(Path(sys.argv[1])if len(sys.argv)>1 else Path('new_run'))

