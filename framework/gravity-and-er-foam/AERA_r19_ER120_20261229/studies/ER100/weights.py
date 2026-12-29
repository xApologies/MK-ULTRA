"""Exact verification of equations 11c-11e with indeterminate strengths.
Python 3.10+ with SymPy. No numerical coefficients are chosen.
"""
import sympy as s
from itertools import product

def check(ok,msg):
    if not ok:raise AssertionError(msg)
    print('PASS',msg)

def eq(a,b):
    return s.cancel(a-b)==0

V=list(product((0,1),repeat=3))
H=s.symbols('H0 H1',positive=True)
C=s.symbols('V_E V_O',positive=True)
def W(a,b):
    if sum(i!=j for i,j in zip(a,b))!=1:return 0
    if a[2]==b[2]:return H[a[2]]
    return C[sum(a[:2])%2]
w=s.Matrix(8,8,lambda i,j:W(V[i],V[j]))
d=w*s.ones(8,1)
A=s.diag(*(1/x for x in d))*w
check(w==w.T and all(eq(x,1) for x in A*s.ones(8,1)),'symmetric strengths give unit row sums')
p=[C[z]/(2*H[z]+C[z]) for z in range(2)]
r=[C[1-z]/(2*H[z]+C[1-z]) for z in range(2)]
def odds(x):return x/(1-x)
for i,v in enumerate(V):
    z=v[2]
    rate=(p if sum(v)%2==0 else r)[z]
    for j,u in enumerate(V):
        if W(v,u)!=0 and not eq(A[i,j],rate if z!=u[2] else (1-rate)/2):
            raise AssertionError((i,j))
check(True,'all 24 directed entries agree with the symmetry parametrization')
k=s.factor(odds(p[0])*odds(p[1]))
check(eq(k,odds(r[0])*odds(r[1])) and eq(k,C[0]*C[1]/(4*H[0]*H[1])),
      'both odds products coincide identically')
B=A*A
U,F={},{}
for z in (0,1):
    a,b=[i for i,v in enumerate(V) if v[2]==z and sum(v)%2==0]
    U[z]=s.factor(2*B[a,b])
    F[z]=s.factor(B[a,a]-B[a,b])
    if not (eq(B[a,b],B[b,a]) and eq(B[a,a],B[b,b]) and eq(U[z],(1-p[z])*(1-r[z]))
            and eq(F[z],p[z]*r[1-z])):raise AssertionError(z)
check(True,'two-step summaries extracted from the occupied rows of the literal 8 by 8 square')
root=s.sqrt(s.factor(F[0]*F[1]/(U[0]*U[1])))
check(eq(root,k),'positive root of endpoint data equals the common product of odds')
P,R=[],[]
for z in (0,1):
    f=F[1-z]
    P.append(s.factor(root*(1-U[z]-f)/(f+root*(1-f))))
    R.append(s.factor(1-U[z]/(1-P[z])))
check(all(eq(P[z],p[z]) and eq(R[z],r[z]) for z in (0,1)),
      'closed inverse recovers both layer parameters for all positive strengths')
check(eq(odds(P[0])/odds(R[1]),H[1]/H[0]) and eq(2*odds(P[0]),C[0]/H[0])
      and eq(2*odds(R[0]),C[1]/H[0]),'all three independent strength ratios recovered')
scale=s.Symbol('common_scale',positive=True)
check(all(eq(x.subs({v:scale*v for v in H+C}),x) for x in A),'common strength scale is invisible')


# A software check using the fully permutation-invariant special case.
# Symmetry and normalization force each exit to equal the reciprocal degree.
from recover import recover, occupied
neigh=lambda a:{b for b in V if W(a,b)!=0}
rows={v:{u:s.Rational(len(neigh(v)&neigh(u)),len(neigh(v))*len(neigh(u))) for u in occupied} for v in occupied}
decoded=recover(rows)
check(all(decoded['W_over_H0'][i,j]==int(v in neigh(u)) for i,v in enumerate(V) for j,u in enumerate(V)),
      'exact decoder inverts the special case of complete edge symmetry')
# Corrupt a single row while preserving its sum and positivity.
a,b,c0,_=occupied
rows[c0][a],rows[c0][c0]=rows[c0][c0],rows[c0][a]
try:recover(rows)
except ValueError:
    check(True,'the inverse rejects an inconsistent occupied endpoint table')
else:raise AssertionError('decoder should reject the corrupted table')
