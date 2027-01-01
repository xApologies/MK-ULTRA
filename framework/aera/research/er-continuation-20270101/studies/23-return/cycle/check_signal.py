"""Exact arithmetic checks. Polynomial tests below are outside the physical domain.
No simulation parameter is picked. Run with Python 3 and SymPy."""
from pathlib import Path
import csv
from fractions import Fraction as Q
from itertools import permutations
import sympy as S
if not __debug__: raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
data=list(csv.DictReader((here.parent/'input'/'joint_history.csv').open()))
f={(int(r["n"]),int(r["j"])):int(r["H_over_h"]) for r in data}
count=0
for r in data:
    n,i=int(r["n"]),int(r["j"])
    if n==0 or n==17:continue
    j=(i+1)%6
    u=sum(Q(f[n+1,k]-f[n-1,k],2) for k in (i,j))
    g=f[n,i]-f[n,j]
    J=Q(int(r['F_to_jplus1_units36']),4)
    assert 6*J==g*u
    if r['Q']=='1':
        assert 6*J/(g*u)==1 and J==-Q(3,4)
        count+=1
    else:assert J==g==u==0
print("PASS current scale on all 96 two-sided reference rows. Strong rows read",count)
A,y,C,g0,S0,L0,H0,a,x,s,Rm,Rp,gm,gp,Rold,Rnext,t,X,Y=S.symbols("A y C g S L H a x s Rm Rp gm gp Rold Rnext t X Y")
def law(R,g):return R*(A-y*R**2-C*g**2)
assert S.expand(law(Rm,gm)-Rold-(law(Rp,gp)-Rnext)
        -(A*(Rm-Rp)-y*(Rm**3-Rp**3)-C*(Rm*gm**2-Rp*gp**2)-(Rold-Rnext)))==0
# Previous crossing reflection and exact sign constraint.
T=lambda v:(1-S0)*v+t
sol=S.solve([T(H0)-L0,T(L0)-H0],[S0,t])
assert sol=={S0:2,t:H0+L0}
assert S.factor(T(H0*x*x*a*a).subs(sol).subs(L0,H0*x*x)-H0*(1+x*x*(1-a*a)))==0
q=2*a-1+s*a*(1-a*a)
smax=x*x*(x+2)/(x+1)
assert S.factor(x*x-2*(smax-1)-(1-x)*(x*x+4*x+2)/(x+1))==0
B=s*a*(4*a+6-s*a*(1+a)**2)+2*(s-1)
assert S.expand(2*(s-1)*(1-a*a)-(q*q-1)-(1-a)**2*B)==0
assert S.expand(q-1-(1-a)*(s*a*(1+a)-2))==0
assert S.factor(S.diff((law(X,g0)-Y)**2,Y)+2*(law(X,g0)-Y))==0
# Endpoint velocity cancellation and the sensitivity at a stationary bridge coordinate.
i,j,h,u=S.symbols('i j h u')
curr=Y**2*g0*((i+Y**2*g0/6)+(j-Y**2*g0/6))/6
assert S.simplify(S.diff(curr,Y)-2*curr/Y)==0
a1=u*(law(X,g0)-Y)**2
assert S.simplify(S.diff(a1,Y)/S.diff(curr,Y)+u*(law(X,g0)-Y)*Y/curr)==0
print("PASS previous current sensitivity, cancellation and forced activation derivative")
print("PASS elimination of central weak reading, reflected update, strict deficit factorization, required derivative")
# Exact nonzero determinant test over a prime field. No physical values or re-entry.
P=1000003
assert all(P%k for k in range(2,1001))
def inv(z):return pow(z,-1,P)
def det(M):
    return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1))
           *M[0][p[0]]*M[1][p[1]]*M[2][p[2]] for p in permutations(range(3))) % P
def solve(M,b):
    return [det([[b[i] if j==k else v for j,v in enumerate(row)] for i,row in enumerate(M)])
            *inv(det(M)) %P for k in range(3)]
def check():
    # Identity specialization with x outside 0<x<1. Mean-free field on two cuts.
    x=2
    y=0
    A=(2*inv(x)+y*x*x)%P
    C=((A-y-1-x)*inv(9))%P
    F={-3:[-2,1,1]*2,-2:[-1,2,-1]*2}
    R={-3:[1,x,1]*2,-2:[1,1,x]*2}
    R[-2][1]+=2
    i=1
    def gap(n,j=i):return (F[n][j]-F[n][(j+1)%6])%P
    for n in range(-2,57):
        D=[gap(n,k) for k in range(6)]
        phi=[v*v*g for v,g in zip(R[n],D)]
        F[n+1]=[(2*v-F[n-1][j]-(phi[j]-phi[j-1])*inv(3))%P for j,v in enumerate(F[n])]
        R[n+1]=[((A-y*v*v-C*D[j]**2)*v-R[n-1][j])%P for j,v in enumerate(R[n])]
    for d in (3,6,18):
        centers=[0,d,2*d]
        M=[]; rhs=[]
        for n in centers:
            for k in (n-2,n-1,n+1,n+2):
                den=gap(k)*sum(F[k+1][j]-F[k-1][j] for j in (i,i+1))
                assert den%P and R[k][i]%P
            a,b=R[n-1][i],R[n+1][i]
            M.append([a-b,b**3-a**3,b*gap(n+1)**2-a*gap(n-1)**2])
            rhs.append(R[n-2][i]-R[n+2][i])
        par=solve(M,rhs)
        assert par==[A,y,C]
        print("PASS nonzero determinant at spacing",d,"mod",P,det(M))
        # Later target was not used in any of the three equations.
        n=3*d
        u,v=R[n-2][i],R[n-1][i]
        for k in (n-1,n):
            u,v=v,((par[0]-par[1]*v*v-par[2]*gap(k)**2)*v-u)%P
            assert v==R[k+1][i]
check()

