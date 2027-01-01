"""Exact residual, six-step sums and the secular solution on the same prescribed graph."""
from pathlib import Path
import csv
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
H,p,d,x,n=s.symbols('H p d x n',real=True)
l=(1+s.I*s.sqrt(3))/2
def J(a,b):return a*a-a*b+b*b
def ok(a):assert s.expand(a)==0,a
def zero(A):
    for e in A:ok(e)
ok(J(p+d,p-H+d)-J(H,p)-(2*p-H)*d-d*d)
a=H+l**2*p
ok(a*a.conjugate()-J(H,p))
ok((p+d)+l**2*(p-H+d)-l.conjugate()*a-l*d)
ok(l**6-1)
D=s.symbols('D0:6')
ok(sum(l**i*D[i] for i in range(6))-(D[0]-D[3]-D[2]+D[5])-l*(D[1]-D[4]+D[2]-D[5]))
current,previous=H,H-p
for j in range(6):
    current,previous=current-previous+D[j],current
    ok(l**(j+1)*(current+l**2*(current-previous))-a-sum(l**(i+2)*D[i] for i in range(j+1)))
print('PASS exact site increment, phase summation and both six-step block conditions')
f=Path(__file__).resolve().parents[1]/'input'/'joint_history.csv'
with f.open() as stream:
    data={(int(r['j']),int(r['n'])):r for r in csv.DictReader(stream)}
assert len(data)==108
def q(m):return s.Matrix([int(data[j,m%18]['H_over_h']) for j in range(6)])
def w(m):return (q(m)-2*q(m-1))/s.sqrt(3)
def T(m,k):return w(m)+2*(1-x*x)/(3*s.sqrt(3))*k*q(m)
A=s.eye(6)-s.eye(6)[[1,2,3,4,5,0],:]
for m in range(18):
    L=A.T*s.diag(*(x*x if data[j,m]['bond_to_jplus1']=='low' else 1 for j in range(6)))*A/3
    zero(L*q(m)-q(m))
    zero(q(m+1)-q(m)+q(m-1))
    zero(T(m+1,n+1)-2*T(m,n)+T(m-1,n-1)+L*T(m,n))
    assert all(J(v,v-u)==3 for v,u in zip(q(m),q(m-1)))
print('PASS 108 reference values, six-step closure and exact secular companion on prescribed weights')
