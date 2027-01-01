"""Spectral transport, normalized obstruction, time recurrence and admissible comparison."""
import sympy as S
a=S.symbols('a',positive=True)
I=S.eye(3)
P=S.Matrix([[0,0,1],[1,0,0],[0,1,0]])
D=I-P.T
L=D.T*S.diag(1,a,1)*D
d=S.diag(*L.diagonal())
N=d.inv()*L
ones=S.ones(3,1)
u=S.Matrix([2,-1,-1])
w=S.Matrix([0,1,-1])
def zero(t):
    if isinstance(t,S.MatrixBase):
        for el in t:zero(el)
    else:assert S.factor(t)==0,t
zero(L*u-3*u)
zero(L*w-(1+2*a)*w)
zero(N*u-S.Matrix([3,-3/(1+a),-3/(1+a)]))
mu=S.cancel((ones.T*d*u)[0]/(ones.T*d*ones)[0])
zero(mu-(1-a)/(2+a))
zero(N*(u-mu*ones)-(2+a)/(1+a)*(u-mu*ones))
zero((I-ones*ones.T/3)*N*u-(2+a)/(1+a)*u)
zero(((P+P.T+I)*u))
W=S.Matrix([1,a,1,1,a,1])
P6=S.Matrix(6,6,lambda i,j:int((i-j)%6==1))
D6=S.eye(6)-P6.T
Q=I.col_join(I)
zero(P6*Q-Q*P)
L6=D6.T*S.diag(*W)*D6
zero(L6*Q-Q*L)
zero(D6.T*S.diag(*(P6*W))*D6-P6*L6*P6.T)
def line(n):
    p=P**n*u
    return p*p.T/6
def wave(n):return (-1)**n*P**n*u
B=I-ones*ones.T/3
zero((L-(1+2*a)*B)-(2-2*a)*line(0))
for n in range(6):
    M=line(n)
    zero(M*M-M)
    zero(wave(n).dot(wave(n+1))-3)
    zero(2*line(n+1)*wave(n)-wave(n+1))
    zero(wave(n+2)-wave(n+1)+wave(n))
    zero(line(n+3)-line(n))
    zero(wave(n+3)+wave(n))
    # Spatial phase recovered from oriented spectral axis, temporal sign retained.
    e=u/S.sqrt(6)
    f=w/S.sqrt(2)
    z=lambda t:S.simplify((e.dot(t)+S.I*f.dot(t))/S.sqrt(6))
    for j in range(3):
        phi=(wave(n)[j]+S.I*(2*wave(n+1)[j]-wave(n)[j])/S.sqrt(3))/2
        zero(phi-z(wave(n))*z(P**j*u)**2)
zero(8*line(3)*line(2)*line(1)*line(0)+line(0))
print('PASS spectral projection transport, sign return, phase reconstruction, normalized defect, labeled isometry')
