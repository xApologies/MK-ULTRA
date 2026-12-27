"""Independent challenge: exact backwards paths, rational quadratic samples.
Usage from Science01 with assertions on: python -B -X utf8 run/challenge/test.py OUTPUT
Only Python standard library. No generator, estimator, array or trial file is read.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from pathlib import Path
import math, json, sys

assert __debug__ and len(sys.argv)==2
dest=Path(sys.argv[1])
dest.mkdir(exist_ok=True,parents=True)
i=(0,0,0)
j=(1,0,0)
signs=(1,-1)
def neighbors(pos,spin,route,eps,n):
    # Edge list with parallel channels. The defect modifies the total same-spin weight.
    yield (pos,-spin),F(1,2)
    for d in product(range(-1,2),repeat=3):
        dist=d.count(0)
        if dist not in (1,2):continue
        q=tuple((r+t)%n for r,t in zip(pos,d))
        outputs=(spin,) if route=='A' else signs
        for spin2 in outputs:
            weight=(F(1,3) if dist==2 else F(1,6))/len(outputs)
            if spin==spin2 and {pos,q}=={i,j}:
                weight+=spin*eps
            assert weight>0
            yield (q,spin2),weight

def retract(row,route,eps,n,diagonal):
    # Multiply a sparse row covector from the left by diagonal*I - L_route/4.
    answer=defaultdict(F)
    for state,value in row.items():
        answer[state]+=diagonal*value
        for other,w in neighbors(*state,route,eps,n):
            answer[state]-=value*w/4
            answer[other]+=value*w/4
    return {p:v for p,v in answer.items() if v}

def detector(route,eps,n):
    read={(p,spin):factor for p,factor in [(i,F(-1,4)),(j,F(1,4))] for spin in signs}
    row=retract(retract(read,'A',eps,n,2),route,eps,n,1)
    # Undo the explicit subtraction of the initial state in step 2.
    for state,val in read.items():
        row[state]=row.get(state,0)-val
    hidden=defaultdict(F)
    for (pos,spin),v in row.items():
        hidden[pos]+=spin*v
    return {p:v for p,v in hidden.items() if v}
def pulse(n,eps):
    B,A=[detector(route,eps,n) for route in 'BA']
    full=[B.get(i,F(0)),A.get(i,F(0))]
    full+= [-f for f in full]
    diff={p:B.get(p,F(0))-A.get(p,F(0)) for p in set(B)|set(A)}
    diff={p:v for p,v in diff.items() if v}
    contrast=(full[0]-full[1]-full[2]+full[3])/2
    assert contrast==eps/48 and diff.get(i,F(0))==contrast
    assert not diff if not eps else sum(diff.values())==0
    # Explicit pair relabeling on each microscopic row incident to the special edge.
    for v,s,r in product((i,j),signs,'AB'):
        forward={(q,-k):val for (q,k),val in neighbors(v,s,r,eps,n)}
        backward=dict(neighbors(v,-s,r,-eps,n))
        assert forward==backward
    x=defaultdict(F)
    for (u,v,w),val in diff.items():
        x[u]+=val
    x={u:val for u,val in x.items() if val}
    assert x==({n-1:-eps/16,0:-eps/16,1:eps/16,2:eps/16} if eps else {})
    angle=math.tau/n
    smooth=math.fsum(float(v)*math.sin(u*angle) for u,v in sorted(x.items()))
    assert abs(smooth-float(eps)*(2+2*math.cos(angle))*math.sin(angle)/16)<1e-15
    return dict(N=n,eps=str(eps),shots=list(map(str,full)),contrast=str(contrast),
                hidden_support=len(diff),smooth=round(smooth,14))
cases=[pulse(n,e) for n in (9,17,33) for e in (F(0),F(1,100),F(1,40),F(1,20),F(-1,20))]
high=list(map(F,cases[3]['shots']))
rival=[sgn*F(1,1920) for sgn in (1,-1,-1,1)]
remainder=[x-y for x,y in zip(high,rival)]
assert remainder==[sgn*remainder[0] for sgn in (1,1,-1,-1)] and remainder[0]!=0
assert all(abs(F(-4,1000)+delta)<F(4,100) for delta in (remainder[0],-remainder[0]))

# Compute analytic design power by normal tail integration via erfc and bisection.
tail=lambda z:math.erfc(z/math.sqrt(2))/2
def solve(fn,lo,hi):
    assert fn(lo)<=0<=fn(hi)
    for _ in range(70):
        mid=(lo+hi)/2
        if fn(mid)<0:lo=mid
        else:hi=mid
    return (lo+hi)/2
cut=solve(lambda x:.005-tail(x),0.,5.)
prob=lambda eps:tail(cut-eps*8000/48)+tail(cut+eps*8000/48)
limit=solve(lambda x:prob(x)-.9,0.,.1)
assert abs(prob(0)-.01)<1e-15 and prob(.025)>.9

# Restriction of a quadratic form to a plane, evaluated only on a unisolvent set.
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
indices=range(5)
def rays(normal):
    p=next(k for k in indices if normal[k])
    base=[tuple(normal[p]*(k==i)-normal[i]*(k==p) for k in indices) for i in indices if i!=p]
    pts=base+[tuple(x+y for x,y in zip(u,v)) for u,v in combinations(base,2)]
    assert all(dot(normal,r)==0 for r in pts)
    return pts
def evaluate(r):
    return [r[i]*r[j]*(1 if i==j else 2) for i in indices for j in range(i,5)]
def rank(samples):
    pivots={}
    for point in samples:
        row=list(map(F,evaluate(point)))
        for c in range(len(row)):
            if not row[c]:continue
            if c in pivots:
                row=[x-row[c]*y for x,y in zip(row,pivots[c])]
            else:
                pivots[c]=[v/row[c] for v in row]
                break
    return len(pivots)
a=(1,2,-1,1,2)
b=(0,1,3,4,-2)
c=tuple(u+v for u,v in zip(a,b))
d=(3,1,0,0,2)
same=tuple(-2*v for v in a)
def chain(*normals):
    counts=[]
    samples=[]
    for normal in normals:
        samples.extend(rays(normal))
        counts.append(rank(samples))
    return counts
ranks=dict(dependent=chain(a,b,c),independent=chain(a,b,d),repeated=chain(a,same,b))
assert ranks['dependent']==ranks['independent']==[10,14,15]
assert ranks['repeated']==[10,10,14]
H=[[a[i]*b[j]+b[i]*a[j] for j in indices] for i in indices]
delta=F(1,100)
assert any(H[i][j] for i in indices for j in indices)
W=[[F(1+2*(i==j)) for j in indices] for i in indices]
W2=[[W[i][j]+delta*H[i][j] for j in indices] for i in indices]
measure=lambda w,r:dot(r,[dot(row,r) for row in w])
assert min(map(min,W2))>0
assert W!=W2 and all(measure(W,r)==measure(W2,r) for r in rays(a)+rays(b))
separation=[abs(measure(W,r)-measure(W2,r)) for r in rays(c)]
assert max(separation)>0
# A third, nearly repeated plane has exact rank but poor inversion stability.
# First and second normals are e0,e1, third is e0 + h e1.
e0=(1,0,0,0,0)
e1=(0,1,0,0,0)
near=[]
for h in [F(1,10),F(1,100),F(1,10000)]:
    dn=(1,h,0,0,0)
    assert chain(e0,e1,dn)==[10,14,15]
    # On the third plane, x0=-h*x1, so H=e0 e1^T+e1 e0^T compresses to -2h*x1^2.
    assert max(abs(2*r[0]*r[1]) for r in rays(dn))==2*h
    near.append(dict(h=str(h),orthonormal_compression_norm=str(2*h/(1+h*h))))
output=dict(paths=cases,sign_bias_increment=str(remainder[0]),critical=round(cut,13),
            power025=round(prob(.025),13),epsilon90=round(limit,13),
            plane_ranks=ranks,min_weight=str(min(map(min,W2))),third_plane_max_gap=str(max(separation)),
            nearly_repeated=near)
(dest/'checks.json').write_bytes((json.dumps(output,sort_keys=True,indent=2)+'\n').encode())
