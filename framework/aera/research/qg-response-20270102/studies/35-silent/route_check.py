"""Independently check the two-screen inverse and the local activation alternatives."""
from pathlib import Path
import csv
from itertools import permutations
import sympy as s
def zero(a):
    for v in a if isinstance(a,s.MatrixBase) else [a]:
        assert s.simplify(s.expand(v))==0,v
x,k=s.symbols('x k',positive=True)
B=s.Matrix([[-1,s.sqrt(3)],[-1,-s.sqrt(3)],[2,0]])/2
S=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
P=s.eye(3)-s.ones(3)/3
Bm=S.T*B
Q=s.Matrix([[-1,s.sqrt(3)],[-s.sqrt(3),-1]])/2
zero(B*Q-Bm);zero(B.T*B-3*s.eye(2)/2);zero(B*B.T-3*P/2)
K=s.Matrix(3,3,s.symbols('K:9'))
H=2*B.T*K*Bm
zero(B*(H-k*s.eye(2))*Bm.T-s.Rational(9,2)*(P*K*P-k*S*P/3))
def circ(G):return ((S-S.T).T*G).trace()
zero(circ(K)-circ(P*K*P));zero(circ(k*S*P/3)-k)
zero(circ(K+K.T))
pms=[s.eye(3)[list(ind),:] for ind in permutations(range(3))]
assert len(pms)==6 and [U for U in pms if 2*B.T*U*Bm==3*s.eye(2)]==[S]
D=s.diag(1,1,x);E=s.diag(1,x,1)
A=2*B.T*D*E*Bm
zero(A[1,0]+s.sqrt(3)*(s.S.Half+x))
zero(2*B.T*D*S*E*Bm-s.diag(1+2*x*x,3))
q=s.Matrix([-1-x,x,x])
p=2*B.T*D.inv()*q/3;v=2*Bm.T*E.inv()*q/3
zero(D*B*p-q);zero(E*Bm*v-q)
zero(p.dot(v)-2*(1-2*x-2*x**2)/3)
zero((p.T*(2*B.T*D*K*E*Bm)*v-2*q.T*K*q))
zero((1-2*x-2*x*x).subs(x,(s.sqrt(3)-1)/2))
zero(s.Rational(31,25)*s.Rational(4,5)-1+s.Rational(1,125))
print('PASS  Exact inverse, six permutations, oriented circulation and positive-drift obstruction')
with (Path(__file__).parent/'input/joint_history.csv').open(encoding='utf-8-sig') as f:
    T={(int(t['n']),int(t['j'])):t for t in csv.DictReader(f)}
assert len(T)==108
def z(n,j):return int(T[n,j%6]['Z_angle_mod6'])
def w(n,j):return x*x if T[n,j%6]['bond_to_jplus1']=='low' else s.S.One
def b(n,j):
    h=s.pi*(z(n,j)+z(n,j+1))/3
    return s.Matrix([[s.cos(h),s.sin(h)]])
for n in range(1,18):
    c=n%3
    for i,j in enumerate(range(c-1,c+5)):
        assert (z(n,j)-z(n-1,j-1))%6==3
        zero(b(n,j)-B[i%3,:]);zero(b(n-1,j)-Bm[i%3,:])
        assert w(n,j)==w(n-1,j-1)==D[i%3,i%3]**2
        assert w(n-1,j)==E[i%3,i%3]**2
        flag=(int(T[n-1,j%6]['C_in_units36'])==5 and int(T[n-1,(j+1)%6]['C_in_units36'])==5)
        assert (i%3==2)==flag
        alt=w(n-1,j)+w(n-1,j-1)-w(n-1,j+1) if flag else w(n-1,j-1)
        zero(alt-w(n,j))
        if n>=2 and flag:
            zero(s.sqrt(w(n-2,j-1))-s.sqrt(w(n-1,j-1))-(1-x))
print('PASS  102 forward tensor copies, two finite proposal controls and 32 pre-cut amplitude contrasts')
# In observation order L,R,O, the silent row O gets R, or R+O-L.
Alt=S.copy();Alt[2,:]+=s.Matrix([[-1,0,1]])
zero((Alt-S)*s.Matrix([1,x**2,1]))
zero((Alt-S)[2,:]*Bm-Bm[2,:]+Bm[0,:])
zero(2*B.T*Alt*Bm-3*s.eye(2)-2*B[2,:].T*(Bm[2,:]-Bm[0,:]))
assert (2*B.T*Alt*Bm)[0,1]!=0
U,F=s.symbols('U F',positive=True)
zero((U-U*x*x)/(U*(1+x))-(1-x))
zero((1-x*x)/(1+x)-(1-x))
zero((1-x)-x*(1-x)-(1-x)**2)
print('PASS  Distinct silent derivatives despite identical unforced orbit, exact difference of squares')
