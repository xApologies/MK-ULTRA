"""Strong-edge angular test on the section used in the exact instability proof."""
import sympy as s
from sympy.polys.matrices import DomainMatrix
if not __debug__:raise RuntimeError("Enable assertions")
x=s.Rational(49,50)
y=s.symbols('y')
c=(2/x+y*x*x-y-1-x)/9
P=s.Matrix([[0,0,-1],[1,0,0],[0,1,0]])
D=s.eye(3)-P.T
g=s.diag(3,0,-3)
R=s.diag(1,x,1)
m=s.diag(-P,P)
J=(2*s.eye(3)-D.T*R**2*D/3).row_join(-2*D.T*g*R/3).col_join((-2*c*R*g*D).row_join(s.diag(1+x-2*y,2/x-2*y*x**2,1+x-2*y)))
L=(m.T*J).row_join(-m.T**2).col_join(s.eye(6).row_join(s.zeros(6)))
H=(s.diag(1,1,-2).row_join(s.zeros(3))).row_join(s.diag(2,-1,-1)*P.T).row_join(s.zeros(3))
N=(D*H)[[0,2],:]
# Shift time origin by two steps without changing rank.
W=L.inv()
A=(N*W**2).col_join(N*W).col_join(N)
M=N
for i in range(3):
    M=(M*L).applyfunc(s.expand)
    A=A.col_join(M)
U=DomainMatrix.from_Matrix(A.applyfunc(s.expand)).to_dense()
d=U.domain.to_sympy(U.det())
center=s.Rational(1170429537620,10**12)
radius=s.Rational(1,10**12)
p=s.Poly(d.subs(y,y+center),y)
margin=abs(p.nth(0))-sum(abs(p.nth(j))*radius**j for j in range(1,p.degree()+1))
assert p.degree()==7 and margin>35000
assert margin>0
print('PASS the 12 odd strong-only rows give full rank throughout the resonance bracket')
from pathlib import Path
import csv,itertools
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open() as f:
    rows={(int(r['n']),int(r['j'])):r for r in csv.DictReader(f)}
count=0
for t in range(1,18):
    for j in range(6):
        a=rows[t,j]
        if (j-t)%3==1:
            assert int(a['F_to_jplus1_units36'])==0
            continue
        assert int(a['F_to_jplus1_units36'])==-3
        count+=1
assert count==68
# Each full transfer swaps the two involved stocks. The reverse order's first gap is zero.
a,b=s.symbols('a b')
def pair(x,y,p):return (x+p*(y-x),y+p*(x-y))
left,mid=pair(8,5,a)
mid2,right=pair(mid,5,b)
assert s.expand(left-5)==3*(1-a)
assert s.expand(right-8).subs(a,1)==3*(b-1)
assert [s.sympify(v).subs({a:1,b:1}) for v in [left,mid2,right]]==[5,5,8]
assert pair(5,5,a)==(5,5)
print('PASS 68 nonzero reference transfers with phase data. Full-gap exchanges force both products to one.')
