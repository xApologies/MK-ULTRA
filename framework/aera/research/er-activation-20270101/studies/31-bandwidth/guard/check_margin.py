"""Finite interval certificate for all finite walks with a sample per mark.
The scale is for outward rounding only. The physical ER coefficients are unspecified."""
from collections import defaultdict
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
import csv,hashlib
if not __debug__: raise RuntimeError('Keep assertions enabled')
data=Path(__file__).resolve().parents[1]/'input'/'all_steps.csv'
assert hashlib.sha256(data.read_bytes()).hexdigest()=='1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd'
pre=defaultdict(set)
E={}
with data.open() as handle:
 for r in csv.DictReader(handle):
    q=r['phase_before'];i=int(r['mark'])
    b=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
    pre[b].add(q)
    a=list(map(int,r['stocks_before'].split()))
    w=[a[i]+a[(i+1)%6] for i in range(6)]
    E[q]=[F(t,max(w)) for t in w]
assert len(pre)==63 and set(pre)==set(E) and sum(map(len,pre.values()))==108
emin=min(map(min,E.values()));emax=max(map(max,E.values()))
assert (emin,emax)==(F(5,8),F(1))
# Model-independent integer rounding scale. The multiplier bounds are derived below.
D=10**10
def lower(z):return (z*D).__floor__()
def upper(z):return (z*D).__ceil__()
p,u,m,v,l,b=F(81,100),F(1,10),F(11,100),F(89,100),F(603,1000),F(297,1000)
jmax=u*emax/(1-p)
hmax=(l*m+b)/(1-l*v)
zmax=jmax+m+v*hmax
assert jmax<1 and hmax<1
diff={q:[(lower(u*(x-y)),upper(u*(x-y))) for x,y in combinations(es,2)] for q,es in E.items()}
# M>=Zmin by induction. Use the global upper bound in the lower H recurrence
# to keep the lower bound monotone. Later times may use the same lower bound.
def gain_table(n):
 out={}
 j=h=J=H=F(0)
 for t in range(1,n+1):
    j=p*j+u*emin;J=p*J+u*emax
    z=j+m+v*h;Z=J+m+v*H
    high=b/(2*z);low=b/(2*Z)
    h=l*(m+v*h)+b*(1+z/zmax)/2
    H=l*(m+v*H)+b
    assert 0<z<=Z<=zmax and 0<low<=high
    out[t]=(lower(low),upper(high))
 out[None]=(lower(b/(2*zmax)),out[n][1])
 return out
def join(xs):
 if len(xs)==1:return xs[0]
 return tuple((min(z[0] for z in vals),max(z[1] for z in vals),min(z[2] for z in vals),max(z[3] for z in vals)) for vals in zip(*xs))
def push(x,q,coeff):
 lo,hi=coeff
 out=[]
 gap=-2*D
 for (jl,jh,hl,hh),(a,c) in zip(x,diff[q]):
    jl=81*jl//100+a;jh=-((-81*jh)//100)+c
    zl=jl+89*hl//100;zh=jh-((-89*hh)//100)
    gap=max(gap,zl,-zh)
    # dH' = l*v*dH + b/(2M) * dZ. All intervals are closed.
    hl=(603*89*hl)//100000+min(lo*zl,hi*zl)//D
    hh=-((-603*89*hh)//100000)-((-max(lo*zh,hi*zh))//D)
    assert jl<=jh and hl<=hh
    out.append((jl,jh,hl,hh))
 return tuple(out),gap
def advance(table,gain):
 return {q:push(join(xs),q,gain)[0] for q in E if (xs:=[table[r] for r in sorted(pre[q]) if r in table])}
# Bound the pairwise spread on paths represented by the given table of predecessor sets.
# On undecided endpoints split into predecessor cases. Use the same horizon index
# in the all-later case; there the table is invariant under advance by inclusion.
def certify(t,boxes,gains):
 late=t is None
 seen=0;depth=0;best=D
 todo=[(q,) for q in E if q in boxes[t]]
 while todo:
    path=todo.pop();seen+=1;depth=max(depth,len(path))
    when=None if late else t-len(path)
    xs=[boxes[when][r] for r in pre[path[-1]] if r in boxes[when]]
    assert xs
    state=join(xs)
    for j,q in enumerate(reversed(path),1):
        state,d=push(state,q,gains[None if late else when+j])
    if d>0:
        best=min(best,d)
        continue
    assert len(path)<(32 if late else t),('inconclusive',t,path,d)
    todo.extend(path+(r,) for r in pre[path[-1]] if r in boxes[when])
 return best,depth,seen
T=12
gains=gain_table(T)
boxes={0:{'012012':((0,0,0,0),)*15}}
for t in range(1,T+1):boxes[t]=advance(boxes[t-1],gains[t])
# The unrestricted initial box encloses the entire past. Advance it with
# time-uniform later gains, including one-step evolution from the transient boundary.
base={q:((-D,D,-D,D),)*15 for q in E}
for step in range(36):
 new=advance(base,gains[None])
 for q,x in boxes[T].items():
    new[q]=join([x,new[q]])
 assert all(join([new[q],base[q]])==base[q] for q in E)
 base=new
boxes[None]=base
assert all(join([x,base[q]])==base[q] for q,x in boxes[T].items())
assert all(join([x,base[q]])==base[q] for q,x in advance(base,gains[None]).items())
# All predecessor states are included for the all-later case only when
# propagated through valid later-gain steps. Handle the boundary exactly.
for t in range(T+1,T+33):
 gains[t]=gains[None]
 boxes[t]=advance(boxes[t-1],gains[t])
certs=[]
for t in [*range(1,T+33),None]:
 d,n,k=certify(t,boxes,gains)
 if t is None:assert n<=32
 certs.append((d,n,k))
print('PASS exact enclosure, first',T+32,'cuts and every later cut, including all branches.')
print('PASS scale',D,'maximum split depth',max(x[1] for x in certs),'suffix cases',sum(x[2] for x in certs))
delta=F(min(x[0] for x in certs),D)
assert delta>0
print('PASS uniform lower bound on max Z minus min Z',delta,'and all-vacancy margin',delta/(24*zmax))
