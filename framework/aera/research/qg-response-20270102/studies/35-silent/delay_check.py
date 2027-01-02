"""Exact signed D2 impulse response for the physical pair silent at lag one."""
from pathlib import Path
import hashlib, csv
import sympy as s

def zero(z):
    for e in z if isinstance(z, s.MatrixBase) else [z]:
        assert s.cancel(s.expand(e)) == 0,e

path=Path(__file__).resolve().parent/'input/joint_history.csv'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
with path.open(encoding='utf8') as f:
    data={(int(r['n']),int(r['j'])):r for r in csv.DictReader(f)}
x,y,b,a,c=s.symbols('x y b a c')
h=s.sqrt(3)
B=s.Matrix([[-1,h],[-1,-h],[2,0]])/2
D=s.Matrix([[1,-1,0],[0,1,-1],[-1,0,1]])
K=D*D.T
def site(n,j):
    return int(data[n,j%6]['H_over_h'])
def strength(n,j):
    return x if data[n,j%6]['bond_to_jplus1']=='low' else 1
def angle(n,j):
    return int(data[n,j%6]['Z_angle_mod6'])
def block(t):
    X=(-1)**t*s.Matrix([(2,-1,-1)[(j-t)%3] for j in range(3)])
    R=s.diag(*[x if (j-t)%3==1 else 1 for j in range(3)])
    Z=R*s.diag(*(D*X))/3
    P=s.diag(*[c if (j-t)%3==1 else a for j in range(3)])
    return X,R,Z,P
counts=[0]*18
for n in range(17):
    for k in range(18-n):
        counts[k]+=1
        X,R,Z,P=block(k)
        for j in range(6):
            i=n+j
            assert site(n+k,i)==(-1)**n*X[j%3]
            assert strength(n+k,i)==R[j%3,j%3]
            if k%3==1:
                assert (angle(n+k,i)+angle(n+k,i+1))%6==(2,4,0)[j%3]
                for t in range(k+1):
                    assert site(n+t,i)==(-1)**k*site(n+k-t,n+k-j)
                    assert strength(n+t,i)==strength(n+k-t,n+k-j-1)
assert [counts[i] for i in [1,3,4]]==[17,15,14]
assert sum(counts[1::3])==57
print('PASS  17 impulses, 15 lag-three and 14 lag-four windows, 57 silent-pair return geometries')
U=[s.zeros(3,2),block(0)[1]*B]
V=[s.zeros(3,2),s.zeros(3,2)]
for t in (1,2,3):
    X,R,Z,P=block(t)
    U.append(P*U[t]-U[t-1]-2*b*Z*V[t]/3)
    V.append((2*s.eye(3)-K*R**2/3)*V[t]-V[t-1]-2*K*Z*U[t])
zero(U[1][2,:]-B[2,:]);zero(U[2][2,:]-c*B[2,:])
zero(U[3][2,:]-(a*c-1)*B[2,:]-4*b*(-B[0,:]+x*B[1,:])/3)
print('PASS  No neighboring path at lags one and two, lag-three transverse sign')
T=s.Matrix([[1,0,0],[0,0,1],[0,1,0]])
S=2*B[0,:].T*B[0,:]-s.eye(2)
zero(T*B-B*S);zero(S*S-s.eye(2))
H={}
for k in (1,4):
    H[k]=2*B.T*block(k)[1]*U[k]
    zero(H[k]-S*H[k].T*S)
    row=s.Matrix([[H[k][1,1]-H[k][0,0],-H[k][1,0]-H[k][0,1]]])/2
    zero(row-(H[k][0,0]-H[k][1,1])*B[1,:])
zero(H[1][0,0]-H[1][1,1]+1-x)
r=H[4]
F=s.cancel((r[0,0]-r[1,1]).subs({a:1+x-2*y,c:2/x-2*y*x*x,b:(1-x)*(1+2/x-y*(1+x))})/(1-x))
explicit=-9*a*a*c*(1-x)-12*a*b*x*(2*x+1)-9*a*(x-2)+12*b*c*(2*x+1)-4*b*(x**4-2*x**3+6*x*x+5*x-10)-9*c*x
zero(9*(r[0,0]-r[1,1])-explicit)
zero(s.diff(F,y,3)-48*x*x)
zero(s.diff(F,y,2).subs(y,1/x**3)-16*(x-1)*(2*x**4-5*x*x-6*x-6)/(3*x))
t=s.symbols('t')
for endpoint in (1/x**3,(x+2)/(x*(1+x))):
    num,den=s.cancel(s.cancel(-F.subs(y,endpoint)-1).subs(x,t/(1+t))).as_numer_denom()
    for poly in (num,den):
        assert all(a>0 for a in s.Poly(poly,t).coeffs())
print('PASS  Reflection identity, exact cubic convexity and strict lag-four residual bound')
