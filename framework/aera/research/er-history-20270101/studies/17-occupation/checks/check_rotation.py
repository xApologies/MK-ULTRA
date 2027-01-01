"""Verify clock and site symmetries, the restricted wave, and its periodic spectrum."""
import csv
from itertools import product
from pathlib import Path
import sympy as sp
if not __debug__: raise RuntimeError("Enable assertions")
root=Path(__file__).resolve().parents[1]/"input"
def read(name):
    with (root/(name+'.csv')).open(newline="") as stream:
        return list(csv.DictReader(stream))
J={(int(e["n"]),int(e["j"])):e for e in read("joint_history")}
D={(int(e["label"]),int(e["n"])):e for e in read("strand_history")}
rules=read("decisions")
assert len(D)==18*36 and len(J)==18*6
data={k:tuple(v for a,v in row.items() if a not in ("n","j","s")) for k,row in J.items()}
group={(d,m) for d,m in product(range(6),range(18)) if all(
       data[n,j]==data[(n+m)%18,(j+d)%6] for n,j in J)}
assert group=={(d,m) for d,m in product(range(6),range(18)) if (d-m)%3==0 and m%2==0}
assert group=={(k%6,4*k%18) for k in range(18)}
assert {d for d,m in group if not m}=={0,3}
assert {(3,0),(0,6),(1,4)} <= group
for rt in range(1,8):
    rule={(int(r['s']),r['past'],int(r['r'])):int(r['next']=='M') for r in rules if int(r['row'])==rt}
    tracks=[]
    for i in range(36):
        j=int(D[i,0]['j'])
        hist=""; path=[]
        for n in range(18):
            path.append(j)
            m=int(D[i,n]["move_or_wait"]=="M") if n<2 else rule[(j-n)%3,hist,(i//2+n)%3]
            if rt==5:
                e=D[i,n]
                assert int(e["j"])==j and int(e["arrival_j"])==(j-m)%6
                assert m==int(e["move_or_wait"]=="M")
                assert int(e["delta_angle_sixths"])==2*m-1
            j=(j-m)%6
            hist=(hist+("M" if m else "W"))[-2:]
        assert j==path[0]
        tracks.append(tuple(path))
    assert len(set(tracks))==36
    for d,m in group:
        out=[tuple((d+t[(n-m)%18])%6 for n in range(18)) for t in tracks]
        assert set(out)==set(tracks)
        p=[tracks.index(t) for t in out]
        assert all((p[i]//2-i//2+m)%3==0 for i in range(36))
print("PASS 18 forward periodic relabelings preserve the signed records and reindexed tracks on seven routes")
print("PASS generator (1,4) changes the initial class by -1. Fixed-clock site shifts 0 and 3 have trivial action")
I=sp.eye(2); R=sp.Matrix([[-1,-sp.sqrt(3)],[sp.sqrt(3),-1]])/2
U=sp.Matrix([[2,0],[-1,sp.sqrt(3)],[-1,-sp.sqrt(3)]])/2
assert R**3==I and U[[1,2,0],:]==U*R.T
assert I+R+R.T==sp.zeros(2)
# B_n maps the angular plane to the repeated mean-zero triple. Build it from the linked file.
V=sp.Matrix.vstack(U,U)
S=sp.Matrix(6,6,lambda i,j:int((i-j-1)%6==0))
assert V.T*V==3*I and S*V==V*R
X=sp.Matrix(36,2,lambda i,k:U[i//2%3,k])
B=sp.Matrix(6,2,lambda j,k:-U[(2-j)%3,k])
for n in range(18):
    C=sp.Matrix(6,36,lambda j,i:int(int(D[i,n]['j'])==j))
    assert C*X==B
    assert S*B==B*R.T
    h=sp.Matrix([int(J[n,j]['H_over_h']) for j in range(6)])
    assert h==(-1)**n*V*R**n*sp.Matrix([2,0])
print("PASS site realization of the class plane, one-site shift and signed mode on every slice")
# a = x^2 is the actual low/high ratio, 0<a<1.
a,r=sp.symbols('a r',real=True)
def simple(M):return M.applyfunc(sp.expand)
beta=(5-2*a)/3
A=sp.diag(1,beta)
inc=sp.eye(6)-S.T
for n in range(3):
    weights=sp.diag(*[(1 if int(J[n,j]['Q']) else a)/sp.Integer(3) for j in range(6)])
    L=inc.T*weights*inc
    assert simple((2*sp.eye(6)-L)*V-V*R**n*A*(R**n).T)==sp.zeros(6,2)
    assert all(J[t,j]['Q']==J[n,j]['Q'] for t in range(n,18,3) for j in range(6))
def eq(v):assert sp.simplify(v)==0,v
T=sp.Matrix.vstack((R.T*A).row_join(-R.T*R.T),I.row_join(sp.zeros(2)))
poly=(r+1)**2*(r**2-(2+a)*r/3+1)
eq(T.charpoly().as_expr().subs(sp.Symbol('lambda'),r)-poly)
eq((r*r*R-r*A+R.T).det()-poly)
assert simple(R+A+R.T)==sp.diag(0,beta-1)
# Explicit secular solution. After removing (-1)^n use (1-beta)*n and sqrt(3).
n=sp.symbols("n")
def y(k):return sp.Matrix([(1-beta)*k,sp.sqrt(3)])
assert simple(-R*y(n+1)-R.T*y(n-1)-A*y(n))==sp.zeros(2,1)
# cos(3 theta) lies strictly between -1 and -23/27 since 0<a<1.
c=(2+a)/6; t=4*c**3-3*c
eq(t+1-(a-1)**2*(a+8)/54)
eq(t+sp.Rational(23,27)-a*(a*a+6*a-15)/54)
assert {sp.cos(sp.pi*k/3) for k in range(6)}=={1,-1,sp.Rational(1,2),sp.Rational(-1,2)}
assert A.subs(a,1)==I
print("PASS restricted characteristic, simple periodic eigenline, explicit secular companion and strict angle bounds")
# Scalar commutant of the two successive restoring matrices and test for permitted intertwiners.
p,q,u,v=sp.symbols('p q u v')
H=sp.Matrix([[p,q],[u,v]])
K=sp.diag(0,1)
assert H*K-K*H==sp.Matrix([[0,q],[-u,0]])
A1=R*K*R.T
eq((H*A1-A1*H).subs({q:0,u:0})[0,1]-sp.sqrt(3)*(p-v)/4)
assert simple((H*R.T-R.T*H)*2/sp.sqrt(3))==sp.Matrix([[-q-u,p-v],[p-v,q+u]])
assert (I-R.T).det()==3
assert simple(sum((R**n*A*(R**n).T for n in range(3)),sp.zeros(2))/3)==(1+beta)*I/2
print("PASS common commutant is scalar. A distinct output factor with a genuine sampled turn permits two real directions")
