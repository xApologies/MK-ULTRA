"""Sampled circulating mean and aliasing identities. Requires Python 3 and SymPy."""
from pathlib import Path
import csv
import sympy as s
if not __debug__:
    raise SystemExit('Enable assertions')
src=Path(__file__).parent/'input/joint_history.csv'
with src.open(encoding='utf-8-sig',newline='') as f:
    X={(int(row['j']),int(row['n'])):int(row['H_over_h']) for row in csv.DictReader(f)}
assert len(X)==108
r=(1+s.I*s.sqrt(3))/2
def phase(k):
    return s.expand(r**(k%6))
def zero(A):
    for x in A if isinstance(A,s.MatrixBase) else [A]:
        assert s.expand(x)==0,x
assert s.expand(r**6)==1 and len({phase(j) for j in range(6)})==6
for (j,n),y in X.items():
    zero(phase(2*j+n)+phase(-2*j-n)-y)
print('PASS all 108 site means and exact six-phase order')
p=s.Matrix([abs(X[k,0])/s.sqrt(12) for k in range(6)])
zero(p.dot(p)-1)
U=s.diag(*[phase(j) for j in range(6)])
A=s.zeros(6)
for k in range(6):
    A[(k+1)%6,k]=p[(k+1)%6]/p[k]
zero(A*p-p)
zero(U.H*A*U-phase(-1)*A)
f=(A.H-s.eye(6))*p
zero(p.dot(f))
zero(f.dot(f)-s.Rational(15,8))
vec=[]
for n in range(18):
    h=phase(-n)*A+phase(n)*A.H
    zero((p.H*h*p)[0]-X[0,n])
    v=h*p-X[0,n]*p
    zero(v-phase(n)*f)
    vec.append(v)
for n in range(18):
    for m in range(18):
        zero((vec[n].H*vec[m])[0]-s.Rational(15,8)*phase(m-n))
print('PASS aliasing example, 18 cuts and all 324 covariance entries')
for step in (1,2):
    for j in range(6):
        assert [k for k in range(6) if (k-j)%6==(-step)%6]==[(j-step)%6]
for L in range(1,9):
    t,m=s.symbols('t m')
    zero((t-m)*sum(t**j*m**(L-1-j) for j in range(L))-(t**L-m**L))
print('PASS one predecessor per phase and telescoping identities through order eight')

