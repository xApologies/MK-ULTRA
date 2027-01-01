"""Exact selector, physical screen and channel tests for the fixed saved History."""
from pathlib import Path
from csv import DictReader
from collections import defaultdict
from itertools import product
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')
root=Path(__file__).resolve().parents[1]/'input'
def data(name):
    with (root/name).open(newline='') as stream:
        return list(DictReader(stream))
def zero(X):
    assert all(S.expand(z)==0 for z in X),X

I=S.eye(2)
J=S.Matrix([[0,-1],[1,0]])
R=(-I+S.sqrt(3)*J)/2
C=S.Matrix([[2,0],[-1,S.sqrt(3)],[-1,-S.sqrt(3)]])/S.sqrt(2)
assert C.T*C==3*I
assert S.eye(3)[[2,0,1],:]*C==C*R
X=S.Matrix(36,2,lambda i,k:C[i//2%3,k])
assert X.T*X==36*I
sites={(int(t['j']),int(t['n'])):int(t['Z_angle_mod6']) for t in data('joint_history.csv')}
triples=defaultdict(list)
for a in data('strand_history.csv'):
    if a['move_or_wait']=='M':
        j,n=int(a['j']),int(a['n'])
        assert (j-1)%6==int(a['arrival_j'])
        triples[j,n].append(int(a['label']))
F=S.Matrix([[int(i in group) for i in range(36)] for group in triples.values()])
assert F.shape==(72,36) and F.to_DM().rank()==34 and F*X==S.zeros(72,2)
# Projector is recovered from the kernel, using no angular weights in the crossing rows.
P=X*X.T/36
assert P*P==P and P==P.T
assert (F.T*F*P)==S.zeros(36)
print('PASS saved rank-34 crossing matrix and two orthogonal null directions')

# Every genuine fixed-background intertwiner either vanishes or has full rank.
a,b,c,d=S.symbols('a b c d',real=True)
M=S.Matrix([[a,b],[c,d]])
for sign in (1,-1):
    sols=S.solve(list(M*R-R**sign*M),[c,d],dict=True)
    assert sols==[{c:-sign*b,d:sign*a}]
    N=M.subs(sols[0])
    assert N.T*N==(a*a+b*b)*I
    assert N.det()==sign*(a*a+b*b)
# On an equivariant endomorphism of the real contrast plane the eigenvalue-1
# defect is a sum of squares. It vanishes iff the whole plane is fixed.
assert S.expand((I-a*I-b*J).det()-(1-a)**2-b*b)==0
print('PASS equivariant two-dimensional map has rank zero or two. Singular homogeneous loop must fix the plane in this restriction')

# Use a symbolic symmetric W to verify the complete screen differential (1.334).
x=S.symbols('x0:6',real=True); y=S.symbols('y0:6',real=True)
E=S.Matrix(2,3,x); dE=S.Matrix(2,3,y)
def sym(u):
    v=S.symbols(u+'0:6',real=True)
    return S.Matrix([[v[0],v[1],v[2]],[v[1],v[3],v[4]],[v[2],v[4],v[5]]])
W=sym('w'); dW=sym('p'); dt=sym('g')[:2,:2]
p=S.Matrix([a,b]); dp=S.Matrix([c,d])
alpha,adj=S.symbols('alpha adj',real=True)
dg=alpha*(p*dp.T+dp*p.T)+dt+adj*(E*dW*E.T+dE*W*E.T+E*W*dE.T)
e=S.Matrix([1,S.I])
z=E.T*e; dz=dE.T*e
ans=alpha*(p.dot(e))*(dp.dot(e))+(e.T*dt*e)[0]/2+adj*((z.T*dW*z)[0]/2+(dz.T*W*z)[0])
zero([(dg[0,0]-dg[1,1])/2+S.I*dg[0,1]-ans])
print('PASS TT differential includes phase, chromatic, weight and both moving basis terms')

columns=S.Matrix(2,3,S.symbols('b0:6'))
D=columns*C
area=(columns[:,1:3]-columns[:,0]*S.ones(1,2)).det()
zero([D.det()-S.sqrt(3)*area])
def axis(f):
    # the input phase angle is measured in pi/3 units
    return S.Matrix([S.cos(S.pi*(f%6)/3),S.sin(S.pi*(f%6)/3)])
def spin(v,w):
    return S.Matrix([v[0]*w[0]-v[1]*w[1],v[0]*w[1]+v[1]*w[0]])
# Same-site frame factors lifted to positive, consistently paired endpoint axes.
# The second case is a sensitivity test on unit directions, not a physical fit.
for (j,n),group in triples.items():
    k=(j-1)%6
    keys=[i//2%3 for i in group]
    assert sorted(keys)==[0,1,2]
    z1=-sites[j,n]; z2=-sites[k,n]
    beta=spin(axis(z1),axis(z2))
    assert beta*S.ones(1,3)*C==S.zeros(2)
    slots=S.Matrix.hstack(*(spin(axis(z1+t),axis(z2+t)) for t in range(3)))
    B=slots*C
    zero(B*R-R*B)
    zero(B.T*B-S.Rational(9,2)*I)
    zero([B.det()-S.Rational(9,2)])
    # Any sign change at just one endpoint for some, but not all, classes
    # destroys the common C3-equivariant turn in these calibrated axes.
    for sign in product((-1,1),repeat=3):
        V=slots*S.diag(*sign)*C
        assert (V*R==R*V)==(len(set(sign))==1)
print('PASS exact area criterion. All 72 crossings give zero for shared directions. Class-lifted unit dyads have rank two subject to the stated extra assumptions')

# Compare transported screen signal with recorded wave and its three-step reversal.
with (root/'joint_history.csv').open(newline='') as stream:
    records={(int(t['j']),int(t['n'])):t for t in DictReader(stream)}
for n,j in product(range(18),range(6)):
    p=(j-n)%3
    t=(n+3)%18
    k=(j-1)%6
    assert (-sites[j,n]-sites[k,n])%6==2*((2*p-1)%3)
    assert (sites[j,t]-sites[j,n])%6==3
    assert int(records[j,n]['H_over_h'])==-int(records[j,t]['H_over_h'])
    assert records[k,n]['Q']==records[k,t]['Q']==str(int(p!=2))
w=(-1+S.I*S.sqrt(3))/2
low=S.Symbol('ell',real=True)
zero([2*(w**2+w+low)-2*(low-1)])
# Symmetric endpoint localization. The half allocation is absorbed into the common output scale.
V=S.Matrix([[1,1,0],[0,1,1],[1,0,1]])
ph=S.diag(w**2,w,1)
target=S.Matrix([2,-w**2,-w])
req=S.Matrix([(1+3*S.I*S.sqrt(3))/4,(1-3*S.I*S.sqrt(3))/4,-S.Rational(1,2)])
zero(V*ph*req-target)
assert S.simplify((V*ph).det())==2
# Even allowing all six edges separately, removing the two weak edges rules out this target.
six=S.Matrix(6,6,lambda j,i:int(i in (j,(j+1)%6)))
strong=[i for i in range(6) if i%3!=2]
pair=six[:,strong]
assert pair.rank()==4 and pair.row_join(target.col_join(target)).rank()==5
print('PASS polarization target reverses after three steps. Repeated dyads miss it. Strong-only symmetric splitting cannot give its site profile')

# A signed covariant graph divergence is a different operation from site splitting.
D=S.eye(6)-S.eye(6)[[1,2,3,4,5,0],:]
def q_at(n):return S.Matrix([int(records[j,n%18]['H_over_h']) for j in range(6)])
def frame(n):return S.diag(*(R**((n-j)%3) for j in range(6)))
def field(n):return frame(n)*S.kronecker_product(q_at(n),I)
for n in range(18):
    k=S.diag(*(1 if int(records[j,n]['Q']) else low for j in range(6)))/3
    L=D.T*k*D
    assert L*q_at(n)==q_at(n)
    A=frame(n)
    B=A*S.kronecker_product(L,I)*A.T
    Y=field(n)
    zero(B*Y-Y)
    zero(A*frame(n+1).T*field(n+1)-2*Y+A*frame(n-1).T*field(n-1)+B*Y)
print('PASS signed divergence equals the saved envelope at all 18 cuts. Both supplied columns obey the frame-transported recurrence')
