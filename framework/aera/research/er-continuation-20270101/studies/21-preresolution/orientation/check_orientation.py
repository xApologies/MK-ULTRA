"""Exact symbolic checks for orientation.md. No activation or trajectory is prescribed."""
import sympy as s

if not __debug__:
    raise RuntimeError('Enable assertions')

x,y,w,e,h,c0,cf=s.symbols('x y w e h c0 cf', real=True)
A=2/x+y*x**2
b=A-y-1-x
C=b/9
def eq(a,b=0):
    assert s.cancel(a-b)==0,(a,b)
eq(3/x-1/x**3-1-x-b,(y-x**-3)*(1-x**2))
eq(2-3/x+1/x**3,(x-1)**2*(2*x+1)/x**3)
eq((3/x-1/x**3-1-x)*x**3,(1-x)*(x**3+2*x**2-x-1))
eq((x**3+2*x**2-x-1).subs(x,s.Rational(4,5)), -s.Rational(1,125))
eq((cf-c0).subs({cf:e*(2*h-1),c0:e*(2*h*w-1)}),2*e*h*(1-w))
print('PASS donor mismatch identity and coefficient inequalities on the necessary stability region')

a,M,p,Q=s.symbols('a M p Q')
q=2*a-1+x**3*y*a*(1-a**2)
v=Q*(1+x-y*p)-x*a
eq(((A-y*(x*a)**2)*x*a-1),q)
eq((A-y*Q**2-9*C)*Q-x*a-v,y*Q*(p+1-Q**2))
eq(v.subs({Q:1,p:0,a:1-M/x}),1+M)
eq(A-y-C*(3-p)**2-x,1+C*p*(6-p))
assert (1+1/s.sqrt(3))**2-1 < s.Rational(3,2)
assert 1-s.Rational(7,45)>0
assert (1-2)%3==(2-3)%3==2
print('PASS paired weak reduction. Either the donor at cut 2 or the donor at cut 3 must depart')

# Check the six-cycle split, normalized field and bridge derivatives and reflection.
z,X,k,H,c=s.symbols('z X k H c',nonzero=True,real=True)
I=s.eye(3)
full=s.eye(6)[[5,0,1,2,3,4],:]
J=I[[2,1,0],:]
N=s.diag(1,0,-1)
V=s.diag(1,X,1)
M=s.diag(H,k,H)
B0=s.Matrix([1,x,1])
g=s.Matrix([3,0,-3])
r=s.Matrix(s.symbols('r:3'))
d=s.Matrix(s.symbols('d:3'))
u=s.symbols('u')
W=(B0+u*r)
G=(g+u*d)
force=s.Matrix([W[i]**2*G[i] for i in range(3)])
step=s.Matrix([(A-y*W[i]**2-C*G[i]**2)*W[i] for i in range(3)])
def zero(T):
    assert all(s.cancel(el)==0 for el in T)
zero(force.diff(u).subs(u,0)-V.subs(X,x*x)*d-6*N*r)
zero(step.diff(u).subs(u,0)-M.subs({H:1+x-2*y,k:2/x-2*y*x*x})*r+6*C*N*d)
for t in (1,-1):
    S=s.Matrix([[0,0,t],[1,0,0],[0,1,0]])
    lift=I.col_join(t*I)
    assert full*lift==lift*S and full.T*lift==lift*S.T
    D=I-S.T
    assert D.rank()==(2 if t==1 else 3)
    assert (D*D.T)==2*I-S-S.T
    assert J*S*J==S.T and J*N*J==-N and J*V*J==V and J*M*J==M
    # For unit z, conjugating replaces z with its inverse. Check the intertwiner.
    Z=z*S+S.T/z
    L=2*I-S-S.T
    P=(3*(2*I+Z)-L*V).row_join(-6*L*N).col_join((6*c*N).row_join(Z-M))
    R=s.diag(-J,J)
    zero(P*R-R*P.subs(z,1/z))
    # r2=0 and reflection force r0=0. Then r1 and strong gaps vanish.
    Q=P*s.Matrix([*d,0,r[1],0])
    eq(Q[4],-k*r[1])
    eq(Q[3].subs(r[1],0),6*c*d[0])
    eq(Q[5].subs(r[1],0),-6*c*d[2])
    eq(Q[1].subs({r[1]:0,d[0]:0,d[2]:0}),(6-2*X)*d[1])
    assert 2*(D.rank()+3)==(10 if t==1 else 12)
print('PASS field and bridge derivatives, reflection of the twisted sectors and exclusion of an invisible simple unit mode')
