"""Exact observation test with either opening donor. Modular proof of nonvanishing only."""
import numpy as np
if not __debug__: raise RuntimeError("Enable assertions")
import sympy as s
x,y,c=s.symbols('x y c')
def models(k):
 P=s.Matrix([[0,0,k],[1,0,0],[0,1,0]])
 D=s.eye(3)-P.T
 g=s.diag(3,0,-3)
 R=s.diag(1,x,1)
 m=s.diag(-P,P)
 J=(2*s.eye(3)-D.T*R**2*D/3).row_join(-2*D.T*g*R/3).col_join((-2*c*R*g*D).row_join(s.diag(1+x-2*y,2/x-2*y*x**2,1+x-2*y)))
 L=(m.T*J).row_join(-m.T**2).col_join(s.eye(6).row_join(s.zeros(6)))
 if k==1:
  V=s.Matrix([[1,0],[0,1],[-1,-1]])
  E=s.diag(V,s.eye(3),V,s.eye(3)); T=s.diag(s.eye(3)[:2,:],s.eye(3),s.eye(3)[:2,:],s.eye(3))
 else:E=T=s.eye(12)
 H=(s.diag(1,1,-2).row_join(s.zeros(3))).row_join(s.diag(2,-1,-1)*P.T).row_join(s.zeros(3))
 return T*L*E,H*E,(D*H*E)[:(2 if k==1 else 3),:]
S=s
X=s.Rational(49,50)
C=(2/x+y*x*x-y-1-x)/9
t=s.symbols('t')
def charpol(L):
 z=S.symbols('z')
 p=S.Poly(L.charpoly(z).as_expr(),z)
 j=p.degree()//2
 assert p.degree()==L.rows and p.LC()==1 and all(p.nth(i)==p.nth(2*j-i) for i in range(j))
 C=[2,t]
 for i in range(j-1):C.append(S.expand(t*C[-1]-C[-2]))
 return S.Poly(S.expand(p.nth(j)+sum(C[i]*p.nth(j+i) for i in range(1,j+1))),t,y)
p=2147483647
a=1681849730
assert s.isprime(p)
def residue(v):
   u,v=s.fraction(v)
   return (int(u)*pow(int(v),-1,p))%p
ps=[]
msa=[]
for k in (1,-1):
   L,H,M=models(k)
   A=L.subs(c,C).subs(x,X)
   ps.append(charpol(A).as_expr())
   B=A.subs(y,a)
   N=M[0,:]
   O=s.Matrix.vstack(*[N*B**r for r in range(22)])
   R=np.array(O.applyfunc(residue).tolist(),dtype=np.int64)
   assert s.Matrix(R[:B.rows]).det()%p!=0
   msa.append(R)
F,G=ps
f=S.Poly(S.resultant(F.subs(t,t*t-2),G,t),y).clear_denoms(convert=True)[1].primitive()[1]
assert f.degree()==39 and f.is_irreducible
assert f.eval(a)%p==0 and f.LC()%p!=0
assert f.eval(s.Rational(1170429537619,10**12))*f.eval(s.Rational(1170429537621,10**12))<0
print("PASS degree 39 irreducible resonance condition, finite-field root and donor observability in both sectors")
E,O=msa
D=np.stack([np.hstack([E,O]),np.hstack([E,(-O)%p])],axis=1)
# Power tests over the field only. Remaining columns are eliminated without division.
def full(mats):
   # A batch contains the remaining pairs of candidate rows for each current prefix.
   size=mats.shape[-1]
   assert mats.shape[1:]==(size,2,size)
   if size==1:
       assert np.all(mats[:,0,:,0]!=0)
       return mats.shape[0]*2
   if len(mats)>4096:
       u=len(mats)//2
       return full(mats[:u])+full(mats[u:])
   return full(np.concatenate([eliminate(mats,0),eliminate(mats,1)]))
def eliminate(mats,b):
   r=mats[:,0,b,:].copy()
   w=mats[:,1:,:,:].reshape(len(r),-1,r.shape[1]).copy()
   bad=np.flatnonzero(r[:,0]==0)
   if bad.size:
       z=np.argmax(r[bad]!=0,axis=1)
       assert np.all(z>0)
       r[bad,0],r[bad,z]=r[bad,z],r[bad,0]
       w[bad,:,0],w[bad,:,z]=w[bad,:,z],w[bad,:,0]
   # The two products are each less than p^2, so their difference fits int64.
   out=(r[:,0,None,None]*w[:,:,1:]-w[:,:,0:1]*r[:,None,1:])%p
   return out.reshape(len(r),r.shape[1]-1,2,r.shape[1]-1)
count=full(eliminate(D[None],0))
assert count==2**21
print("PASS",count,"independent full-rank schedules. Opposite exchange covers all",count*2,"choices.")
from itertools import product
from pathlib import Path
import csv
z=s.symbols('z')
for eps in product((-1,1),repeat=4):
    Q=s.Matrix([[e*z**k,e*z**(-k),z**(2*k),z**(-2*k)] for k,e in enumerate(eps)])
    d=s.cancel(z**7*Q.det())
    common=(z*z-1)*(z*z+1)*(z*z+z+1)*(z*z-z+1)*(z**4+z**3-2*z**2+z+1)*(z**4-z**3-2*z**2-z+1)
    assert d!=0 and s.rem(common**6,d,z)==0
a0=s.Rational(670138023,10**9)
assert 0<a0-s.Rational(1,10**9)<a0+s.Rational(1,10**9)<1
for sign in (-1,1):
    assert s.cancel((z**4+sign*z**3-2*z**2+sign*z+1)/z**2-((z+1/z)**2+sign*(z+1/z)-4))==0
print('PASS all 16 four-round sign patterns exclude the narrow growing resonant cone')
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open() as f:
    r={(int(q['n']),int(q['j'])):q for q in csv.DictReader(f)}
for k in range(1,18):
    for j in (k%6,(k+3)%6):
        def row(n,i):return r[n,i%6]
        assert int(row(k,j)['C_in_units36'])==5 and int(row(k,j+1)['C_in_units36'])==8
        assert int(row(k,j)['F_to_jplus1_units36'])==-3
        v,w=[int(row(k,i)['H_over_h']) for i in (j,j+1)]
        u,b0=[int(row(k-1,i)['H_over_h']) for i in (j,j+1)]
        assert 3*v*w+(v-2*u)*(w-2*b0)==-6
        assert 3*v*v+(v-2*u)**2==3*w*w+(w-2*b0)**2==12
print('PASS 34 candidate initial donors in 17 reference rounds. Each cosine is -1/2.')
N=s.zeros(1,12);N[0,3]=1;N[0,5]=1
rows=np.array(s.Matrix.vstack(*[N*B**r for r in range(12)]).applyfunc(residue).tolist(),dtype=np.int64)
assert s.Matrix(rows).det()%p!=0
# Put 11 ratio observations before the donor block, eliminate from both alternatives.
fixed=np.hstack((np.zeros((11,10),dtype=np.int64),rows[:11]))
T=np.vstack((np.stack((fixed,fixed),axis=1),D[:11]))[None]
for _ in range(11):T=eliminate(T,0)
assert full(T)==2**11
print('PASS all 2048 choices of 11 first donors together with 11 center-ratio constraints')
