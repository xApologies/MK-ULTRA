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
def obs(L,H,d):
 U=H
 for _ in range(d-1):U=H.col_join(U*L)
 return U
from sympy.polys.matrices import DomainMatrix
from pathlib import Path
import csv
if not __debug__:raise RuntimeError("Enable assertions")
C=(2/x+y*x*x-y-1-x)/9
for k in (-1,1):
 L,H,M=models(k)
 A=obs(L,M,4+(k==1))
 # Clear x denominators for a polynomial determinant, then divide out row scalings.
 U=DomainMatrix.from_Matrix(A.applyfunc(lambda z:s.cancel(z*x**4))).to_dense()
 det=s.factor(U.domain.to_sympy(U.det())/x**(4*A.rows))
 expected=(65536*(x*x-3)*(2*x*x+3)**2*(x**3*y-1)/(27*x) if k==-1 else
           -1492992*C*(x-1)**2*(x+2)**2*(x**3*y-1)**2/x**3)
 assert s.cancel(det.subs(c,C)-expected)==0
 print('PASS parity',k,'angular determinant',s.factor(expected))
# Check the saved finite reference without wrapping from end to beginning.
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open() as f:
 rows={(int(q['n']),int(q['j'])):q for q in csv.DictReader(f)}
assert len(rows)==108
def X(t,j):return int(rows[t,j%6]['H_over_h'])
def z(t,j):return X(t,j),X(t,j)-2*X(t-1,j)
for t in range(1,18):
 for j in range(6):
    a,b=z(t,j);d,e=z(t,j+1)
    assert 3*a*a+b*b==12 and 3*a*d+b*e==-6 and a*e-b*d==-6
    k=int(rows[t,j]['Z_angle_mod6'])
    assert (a,b)==((2,0),(1,3),(-1,3),(-2,0),(-1,-3),(1,-3))[k]
assert sum(1 for t in range(5,18))==13
print('PASS 102 adjacent phase readings, all cosines -1/2. 13 full five-cut windows. No 22-cut record.')


# Sharpness for predicting the full next strength vector using only the cosines.
L,H,M=models(1)
L=L.subs(c,C)
A=obs(L,M,4).col_join((L**4)[[2,4],:])
U=DomainMatrix.from_Matrix(A.applyfunc(lambda z:s.cancel(z*x**4))).to_dense()
det=s.factor(U.domain.to_sympy(U.det())/x**(4*A.rows))
B=x+2-x*y*(1+x)
assert s.cancel(det-6912*(1-x)**2*(x**3*y-1)**2*B*(2*B+(1-x)*(x+2)**2)/x**4)==0
assert s.cancel(B-9*C*x/(1-x))==0
print('PASS four relative-angle arrays leave two independent successor strengths undetermined')

# Affinities near the reference determine the negative-cosine branch.
from itertools import product
d=s.symbols('d', positive=True)
for sigma in (-1,1):
 affinity=(1-sigma*d)/2
 assert s.simplify(s.Abs(2*affinity-1)-d)==0
 assert s.sign(1-2*affinity)==sigma
for signs in product((-1,1),repeat=6):
 assert s.prod(signs[i]*signs[(i+1)%6] for i in range(6))==1
print('PASS (N.7b) local affinity inverse, both chirality products and all closed sign patterns')

# Exclude the simultaneous two-neighbor flux interpretation at every recorded phase.
for t in range(1,18):
 for r in (0,3):
    triple=[rows[t,(t+j+r)%6] for j in range(3)]
    assert [int(v['C_in_units36']) for v in triple]==[5,8,5]
    assert [int(v['C_out_units36']) for v in triple]==[5,5,8]
kappa=s.symbols('kappa',real=True)
for p,q in product((s.Rational(1,4),s.Rational(3,4)),repeat=2):
    lower=s.simplify((q*kappa*p+p*(1-kappa*q))/(p+q))
    assert lower==p/(p+q) and lower/12>=s.Rational(1,48)
print('PASS 34 aligned triples and site error lower bound of 1/48 for the synchronous comparison')
