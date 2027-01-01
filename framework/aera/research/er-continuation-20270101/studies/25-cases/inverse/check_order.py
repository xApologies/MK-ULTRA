"""Differential of temporal phase comparisons in laboratory coordinates.
Polynomial tests only. The prime and evaluation point are not physical data."""
import numpy as n
P=1000003
def cell(z):return int(z)%P
def inv(z):
    z=cell(z)
    if not z:raise ValueError
    return pow(z,-1,P)
def det_rank(M):
    a=n.asarray(M,dtype=n.int64)%P
    k=0;d=1
    for j in range(a.shape[1]):
        rows=n.flatnonzero(a[k:,j])
        if rows.size==0: continue
        l=k+rows[0]
        if l!=k:a[[k,l]]=a[[l,k]];d=-d
        d=cell(d*int(a[k,j]))
        a[k]=a[k]*inv(a[k,j])%P
        a[k+1:]=(a[k+1:]-a[k+1:,j,None]*a[k])%P
        k+=1
    return k,d
class V:
    def __init__(self,z,d=0):self.z=cell(z);self.d=d%P
    def __add__(self,b):
        if not isinstance(b,V):return V(self.z+b,self.d)
        return V(self.z+b.z,self.d+b.d)
    __radd__=__add__
    def __neg__(self):return V(-self.z,-self.d)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,V):return V(self.z*b,self.d*b)
        return V(self.z*b.z,self.z*b.d+self.d*b.z)
    __rmul__=__mul__
def jets(ref=False,m=26):
    eye=n.eye(24,dtype=n.int64)
    # Algebraic witness outside physical domain
    x=V(2,eye[22]);y=V(3,eye[23])
    A=2*V(inv(x.z),-inv(x.z)**2%P*x.d)+y*x*x
    C=(A-y-1-x)*inv(9)
    def line(z,k):return [V(a,eye[k+j]) for j,a in enumerate(z)]
    def meanfree(z,k):
        u=line(z,k)
        return u+[-sum(u)]
    a=meanfree([1,1,-2,1,1] if ref else [1,2,3,4,5],0)
    b=meanfree([2,-1,-1,2,-1] if ref else [2,3,1,2,1],5)
    r=line([2,1,1,2,1,1] if ref else [1,1,2,1,3,5],10)
    t=line([1,2,1,1,2,1] if ref else [1,2,3,1,2,4],16)
    D=lambda z:[z[j]-z[(j+1)%6] for j in range(6)]
    out=[];logs=[]
    for _ in range(m):
        # theta derivative up to a common nonzero factor
        aux=[(u.z*v.d-v.z*u.d)*inv(v.z*v.z-u.z*v.z+u.z*u.z)%P for u,v in zip(a,b)]
        for i in range(6):
            j=(i+1)%6
            assert (a[i].z*b[j].z-b[i].z*a[j].z)%P
        out.append(n.asarray(D(aux))%P)
        g=D(b);p=[z*z*h for z,h in zip(t,g)]
        h=[2*v-u-inv(3)*(p[j]-p[j-1]) for j,(v,u) in enumerate(zip(b,a))]
        w=[(A-y*z*z-C*h0*h0)*z-u for z,u,h0 in zip(t,r,g)]
        logs.append(n.asarray([v.d for v in b[:5]+a[:5]+t+r]))
        a,b,r,t=b,h,t,w
    return n.asarray(out),n.asarray(logs)
def solve(A,B):
    m=len(A)
    Q=n.hstack((A,B))%P
    for j in range(m):
        l=j+n.flatnonzero(Q[j:,j])[0]
        Q[[j,l]]=Q[[l,j]]
        Q[j]=Q[j]*inv(Q[j,j])%P
        Q[:j]=(Q[:j]-Q[:j,j,None]*Q[j])%P
        Q[j+1:]=(Q[j+1:]-Q[j+1:,j,None]*Q[j])%P
    return Q[:,m:]
if not __debug__:raise RuntimeError("Enable assertions")
from sympy import isprime
assert isprime(P)
o,ss=jets(True,23)
future=ss[-1,10:16,:22]
o=o[:22];ss=ss[:22]
o4=o[:4].reshape(-1,24)[:,:22]
assert det_rank(o4)[0]==20 and det_rank(o[:5].reshape(-1,24))[0]==22
print('PASS exact rank 22 at reference with ratios free (two null directions)')
for j in range(6):
    A=o[:,j,:22]
    assert det_rank(A)==(22,(526841,526841,735636)[j%3])
    I=n.eye(22,dtype=n.int64)
    B=solve(A,I)
    assert n.array_equal(A@B%P,I)
    assert n.all((future@B%P)[:,0])
    J=ss[-1,:,:22]@B%P
    for l in [17,21]:
        first=(J[:,1:l]-J[:,:l-1])%P
        # Hold 10 current/preceding field coordinates except one, fixed by last angle.
        # Keep 6 current amplitudes plus one predecessor or 5 predecessor rows.
        target=([*range(16),16+j] if l==17 else [k for k in range(22) if k!=16+(j+3)%6])
        omitted=min(k for k in range(5) if k in (j,(j+1)%6))
        target.remove(omitted)
        assert det_rank(first[target])[0]==l-1
        # The most recent angular read recovers the omitted field locally.
        assert (o[-1,j,:22]@solve(ss[-1,:,:22],I)%P)[omitted]!=0
    print('PASS edge',j,'22 observations and two ordered-word inverse tests')
# Unknown admissible ratios. Extra state witness outside modeled range.
o,ss=jets(False,25)
o=o[:24]
F=o[:5].reshape(-1,24)
assert det_rank(F)[0]==24
for j in range(6):
    assert det_rank(o[:,j])[0]==24
    assert n.all((ss[-1,10:16,:]@solve(o[:,j],n.eye(24,dtype=n.int64))%P)[:,0])
print('PASS earliest sample affects every next amplitude at the 22- and 24-sample thresholds')
print('PASS generic local rank 24 using five full cuts or 24 single-edge readings')
# Skip both weak sites at every cut. Keep the chronological order of strong visits.
for ref in [True,False]:
    o,_=jets(ref,36)
    for j in range(6):
        keep=[i for i in range(36) if (j-i)%3!=1]
        assert len(keep)==24 and keep[21]<33
        if ref: assert det_rank(o[keep[:22],j,:22])==(22,(109103,109103,593221)[j%3])
        else: assert det_rank(o[keep,j])[0]==24
print('PASS generic single-edge observation on 22 or 24 strong visits when the weak visits are unavailable')
