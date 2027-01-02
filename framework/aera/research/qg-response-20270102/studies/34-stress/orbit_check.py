"""Test the return theorem in orbit.md, SymPy, no fit or physical parameter assignment."""
from pathlib import Path
import csv
import hashlib
import sympy as s

if not __debug__:
    raise RuntimeError('Enable assertions')
file = Path(__file__).resolve().parent/'input'/'joint_history.csv'
assert hashlib.sha256(file.read_bytes()).hexdigest() == '34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
with file.open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
tab = {(int(d['n']),int(d['j'])): d for d in rows}
assert len(rows)==len(tab)==108
for (n,j),r in tab.items():
    assert int(r["Z_angle_mod6"])==(-2*j-n)%6
    assert int(r["H_over_h"])==(-1)**n*(2,-1,-1)[(j-n)%3]
    assert r['bond_to_jplus1']==('low' if (j-n)%3==1 else 'high')
    assert {k:v for k,v in r.items() if k!='n'} == {k:v for k,v in tab[n%6,j].items() if k!='n'}
print('PASS  108 rows repeat every six cuts. Six triples of returns fit in this record.')

def zero(X):
    assert all(s.cancel(a)==0 for a in X)

def build(x,y,P):
    # q=(H/h, r/u). These rational coordinates are similar to the
    # unit-mass coordinates in the physical interior.
    d=P.rows
    b=(1-x)*(1+2/x-y*(1+x))
    D=s.eye(d)-P.T
    Z=s.diag(*([1,0,-1]*(d//3)))
    L=D.T*s.diag(*([1,x*x,1]*(d//3)))*D/3
    E=s.diag(*([1-x+2*y,2*y*x*x-2*(1-x)/x,1-x+2*y]*(d//3)))
    G=L.row_join(2*D.T*Z).col_join((2*b*Z*D/3).row_join(E))
    M=s.diag(-P,P)
    K=2*s.eye(2*d)-G
    W=s.diag(s.eye(d),b*s.eye(d)/3)
    zero(K*W-W*K.T)
    zero(M*W*M.T-W)
    assert M**6==s.eye(2*d)
    U=K.row_join(-s.eye(2*d)).col_join(s.eye(2*d).row_join(s.zeros(2*d)))
    F=s.diag(M.T,M.T)*U
    J=s.zeros(2*d).row_join(W).col_join((-W).row_join(s.zeros(2*d)))
    zero(F*J*F.T-J)
    return M,K,F

shift=lambda e:s.Matrix([[0,0,e],[1,0,0],[0,1,0]])
x,y=s.symbols('x y')
for e in [1,-1]:
    build(x,y,shift(e))
print('PASS  Symbolic skew pairing on both parity sectors and six-step frame return')

# The algebraic witness of Study 18, checks/check_frequencies.py.
# Outside the physical range. It certifies nonzero polynomials only.
X,Y=s.Integer(2),s.Integer(0)
S=s.eye(6)[:,[1,2,3,4,5,0]]
M,K,F=build(X,Y,S)
z=s.Symbol('z')
for m in (6,18):
    p=(F**m).charpoly(z).as_poly(z)
    reduced=p.exquo(s.Poly((z-1)**2,z))  # free uniform field and velocity
    assert reduced.degree()==22 and reduced.gcd(reduced.diff()).degree()==0
    assert reduced.eval(1)!=0 and reduced.eval(-1)!=0
    print('PASS  Nonzero discriminant certificate for the 22-dimensional return at',m,'steps')

for e,d in [(1,5),(-1,6)]:
    M,K,F=build(X,Y,shift(e))
    # Range of R excludes only the even constant field.
    R=s.diag(s.Matrix([[1,0],[0,1],[-1,-1]]),s.eye(3)) if e==1 else s.eye(6)
    U=(R.T*R).inv()*R.T
    Ops=[]
    for op in [M**2,M.T*K]:
        a=U*op*R
        assert R*a==op*R
        Ops.append(a)
    words=[s.eye(d)]
    for length in range(1,6):
        candidates=words+[op*w for op in Ops for w in words]
        piv=s.Matrix.hstack(*[a.reshape(d*d,1) for a in candidates]).rref()[1]
        words=[candidates[i] for i in piv]
    assert len(words)==d*d
    print('PASS  Exact return-observable algebra on parity',e,'has rank',len(words))

# Saturation of a pure one-frequency vacuum demands a real recurrence,
# including the phase endpoints.
v=s.symbols('v',nonzero=True)
coef=s.Matrix([1,-v-v**(-1),1])
W=s.Matrix(3,3,lambda i,j:v**(i-j))
zero(W*coef)
# Positive part of a single real symplectic rotation block.
J=s.Matrix([[0,1],[-1,0]])
H=-s.I*J
P=(s.eye(2)+H)/2
assert P**2==P==P.adjoint() and P-P.conjugate()==H and P.rank()==1
print('PASS  Pure vacuum recurrence and positive covariance block')
