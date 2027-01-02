"""Differentiate the homogeneous six-site wave and project the signed D2 comparison."""
import csv,hashlib
from pathlib import Path
import sympy as s
def zero(Y):
    for y in Y if isinstance(Y,s.MatrixBase) else [Y]:
        assert s.simplify(s.expand(y)) == 0,y
x=s.Symbol('x',positive=True)
file=Path(__file__).resolve().parent/'input/joint_history.csv'
assert hashlib.sha256(file.read_bytes()).hexdigest()=='34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
with file.open(encoding='utf-8-sig',newline='') as f:
    tab={(int(q['n']),int(q['j'])):q for q in csv.DictReader(f)}
D=s.Matrix(6,6,lambda i,j:int(i==j)-int((i+1)%6==j))
def state(k):
    return s.Matrix([int(tab[k,j]['H_over_h']) for j in range(6)])
def R(k):return s.diag(*[x if tab[k,j]['bond_to_jplus1']=='low' else 1 for j in range(6)])
def lin(k):return -D.T*s.diag(*(D*state(k)))/3
def b(k):
    ang=[(int(tab[k,j]['Z_angle_mod6'])+int(tab[k,(j+1)%6]['Z_angle_mod6']))*s.pi/3 for j in range(6)]
    # Rows are b_j^T divided by the common gain times squared transverse length.
    return s.sqrt(2)*s.Matrix([[s.cos(q),s.sin(q)] for q in ang])
def frame(k):
    return s.Matrix([[s.Integer((2,-1,-1)[(j-k)%3])/s.sqrt(12),
                        s.Rational((0,-1,1)[(j-k)%3],2)] for j in range(6)])
def pair(k):
    return s.Matrix(6,2,lambda j,l:int((j-k)%3==(2,0)[l]))
M=s.Matrix([[-s.sqrt(3),-s.sqrt(3)],[1,-1]])
U=s.Matrix([[-1,s.sqrt(3)],[-1,-s.sqrt(3)]])/(2*s.sqrt(2))
rot=s.Matrix([[-1,s.sqrt(3)],[-s.sqrt(3),-1]])/2
zero(M*U-s.sqrt(s.Rational(3,2))*s.eye(2))
L=M*s.diag(1,x)*M.inv()
zero(L.det()-x)
zero((L.T*L).trace()-2*x-4*(1-x)**2/3)
for n in range(18):
    e=frame(n)
    A=lin(n)
    assert A.rank()==4
    zero(e.T*e-s.eye(2))
    zero(A*pair(n)-(-1)**n*e*M)
    zero(pair(n).T*b(n)/4-U)
    zero(e.T*A*b(n)/2-(-1)**n*M*U)
    zero(A*b(n)/2-(-1)**n*e*M*U)
    if 0<n<17:
        zero(state(n+1)-2*state(n)+state(n-1)+D.T*R(n)**2*D*state(n)/3)
    if n==17:continue
    # Unitless factors, stripping only the common scale in §3 of stress_transfer.md.
    zero(b(n)-b(n+1)*rot)
    weights=R(n+1)*R(n)*b(n)/2
    metric=b(n+1).T*weights
    zero((metric.T*metric).trace()-(2+x)**2-(3*x)**2)
    zero(metric.det()-(2+x)*3*x)
    if n<16:
        output=lin(n+1)*weights
        target=(-1)**(n+1)*s.sqrt(s.Rational(3,2))*L*rot
        zero(output-frame(n+1)*target)
        got=frame(n+1).T*output*rot.T
        zero(got.det()-3*x/2)
        zero((got.T*got).trace()-2*got.det()-2*(1-x)**2)
print('PASS  Four link directions and two orthogonal contrasts at all 18 cuts')
print('PASS  17 metric jumps, 16 two-step field windows. Common scale removed analytically.')
print('PASS  Contrast transfer determinant x and squared singular-value separation 4(1-x)^2/3')


# Silent pair at the observation cut. Strip the common scale only.
def J(d):return s.Matrix([[d[0,1],-d[0,0]]])
def orient(k):
    return s.Matrix(6,3,lambda j,l:int((j-k)%3==(2,0,1)[l]))
B=s.Matrix([[-1,s.sqrt(3)],[-1,-s.sqrt(3)],[2,0]])/2
Q=s.Matrix(3,2,s.symbols('q:6'))
l,r,o=[Q[j,:] for j in range(3)]
def tilde(l,r,o):
    return (2*o-l-r).col_join(s.sqrt(3)*(l-r))
zero(2*B.T*Q-tilde(l,r,o))
for sign in (1,-1):
    row=(l+r+sign*s.sqrt(3)*J(l-r))/2
    H=tilde(l,r,row)
    zero(H*H.T-3*(l-r).dot(l-r)*s.eye(2))
    zero(H.det()-sign*3*(l-r).dot(l-r))
for n in range(18):
    O=orient(n)
    zero(O*B-b(n)/s.sqrt(2))
    zero(O.T*O-2*s.eye(3))
    zero(frame(n).T*lin(n)*O*Q-(-1)**n*M*Q[:2,:])
    if n==0:continue
    rows=O.T/2*R(n)*R(n-1)*b(n-1)*rot.T/s.sqrt(2)
    zero(rows-s.diag(1,x,x)*B)
    l,r,o=[rows[j,:] for j in range(3)]
    new=(l+r+s.sqrt(3)*J(l-r))/2
    zero(new-o+(1-x)*B[1,:])
    zero((l+r-s.sqrt(3)*J(l-r))/2-s.Matrix([[-1-x,0]]))
    zero(tilde(l,r,o)[1,0]+s.sqrt(3)*(1-x)/2)
    zero(tilde(l,r,o).det()-3*x*(2+x))
print('PASS  18 silent-pair projections, both determinant signs and 17 exact transverse residuals')
# Finite signed activation contrasts, including inherited variations and mixed products.
a,ap,p,pp,m,mp,k,kp=s.symbols('a ap p pp m mp k kp')
def act(a,p,m,k):return a+(1-a)*p-a*m+k
zero((act(a,p,m,k)-act(ap,pp,mp,kp))/2-((1-(p+pp+m+mp)/2)*(a-ap)/2+
     (1-(a+ap)/2)*(p-pp)/2-(a+ap)*(m-mp)/4+(k-kp)/2))
def v(i,j,c):return c[0]+i*c[1]+j*c[2]+i*j*c[3]
X=s.symbols('x:4');Y=s.symbols('y:4')
zero(sum(i*j*v(i,j,X)*v(i,j,Y)/4 for i in (-1,1) for j in (-1,1))-sum(X[i]*Y[3-i] for i in range(4)))
print('PASS  Exact signed propensity comparison and doubly odd activation–base product')
