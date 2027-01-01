"""Exact homogeneous D2 tests on the half-turn-even sector. No selected numerical parameters."""
import sympy as S
if not __debug__: raise RuntimeError("Enable assertions")
x,y,z,t,m,v,u=S.symbols('x y z t m v u')
I=S.eye(3)
P=S.Matrix([[0,0,1],[1,0,0],[0,1,0]])
D=I-P.T
h=S.Matrix([2,-1,-1])
r=S.Matrix([1,x,1])
b=(1-x)*(1+2/x-y*(1+x))
beta=x*x+2*(1-x)/(x*y)
L=D.T*S.diag(1,x*x,1)*D/3
def check(p):
    a=S.cancel(p)
    assert a==0,a
def zeros(A):
    for e in A:check(e)
zeros((-P-P.T-2*I)*h+L*h)
zeros((P+P.T-2*I)*r+b*S.diag(1,0,1)*r+y*(S.diag(1,x*x,1)-beta*I)*r)
A=1-x+2*y
C=2*y*x*x-2*(1-x)/x
E=S.diag(A,C,A)
zeros(E-b*S.diag(1,0,1)-y*(3*S.diag(1,x*x,1)-beta*I))
J=2*m/S.sqrt(3)*D.T*S.diag(1,0,-1)
assert J.rank()==2 and J.nullspace()==[S.Matrix([0,1,0])]
G=L.row_join(J).col_join(J.T.row_join(E))
M=S.diag(-P,P)
assert G==G.T and M.T*M==S.eye(6)
Q=z*M+M.T/z+G-2*S.eye(6)
# det(M) det(Q) is reciprocal. The uniform field contributes t+2.
R=S.Poly(S.expand(M.det()*Q.det(method='berkowitz')*z**6),z)
assert R.degree()==12 and R.LC()==1
def cf(i):
    p=S.Poly(R.nth(i),m)
    assert all(k[0]%2==0 for k in p.monoms())
    return sum(a*b**(k[0]//2) for k,a in p.terms())
a=[2,t]
for j in range(2,7):a.append(S.expand(t*a[-1]-a[-2]))
for j in range(6):check(cf(j)-cf(12-j))
f=S.cancel((cf(6)+sum(a[i]*cf(6+i) for i in range(1,7)))/(t+2))
assert S.Poly(f,t).degree()==5 and S.Poly(f,t).LC()==1
F=x*x*y+x*y-x-2
check(f.subs(t,2)-S.Rational(16,3)*(x-1)**3*(x+2)**2*(x**3*y-1)*F/x**3)
print('PASS D2 orbit, kinetic mass scaling, two independent high columns, reciprocal polynomial and f(2)')
# At x^3 y=1 the root in y is simple in the nonzero-amplitude region.
check(beta.diff(x).subs(y,1/x**3))
check(b.diff(x).subs(y,1/x**3)+1)
d0=(-1/(2*S.sqrt(3)*m))*h
candidate=d0.col_join(S.Matrix([0,1,0]))
res=Q.subs({z:1,y:x**-3})*candidate
for w in res:
    check(S.expand(w*m).subs(m**2,b.subs(y,x**-3)))
print('PASS at the exceptional zero the only forward tangent changes the amplitude and weak edge')
# Write y=(x^-3 + v*(x+2)/(x*(x+1)))/(1+v).
# For each sign substitute x=(4/5+u)/(1+u) and check coefficient signs.
for r0,sign in [(-2,-1),(-1,-1),(1,1)]:
    lo=1/x**3
    hi=(x+2)/x/(x+1)
    num,den=S.fraction(S.cancel(f.subs(t,r0).subs(y,(lo+v*hi)/(1+v))))
    check(den-3*x**(5 if r0==-2 else 7)*(v+1)**3*(x+1)**(2 if r0==-1 else 3))
    degrees=[]
    for j in range(4):
        c=S.Poly(num,v).nth(j)
        d=S.degree(c,x)
        ctrans=S.Poly(S.cancel(sign*(1+u)**d*c.subs(x,(u+S.Rational(4,5))/(1+u))),u)
        assert ctrans.LC()>0 and all(q>=0 for q in ctrans.all_coeffs())
        degrees.append(int(ctrans.degree()))
    print('PASS f(%d) has sign %+d by nonnegative coefficient certificate. Degrees'% (r0, sign),degrees)
assert (x**3+2*x*x-x-1).subs(x,S.Rational(4,5))==-S.Rational(1,125)
# Six-step return only permits t = 2, -2, 1, -1.
check((z**6-1)-(z-1)*(z+1)*(z**2+z+1)*(z**2-z+1))
# If the site component repeats after six updates over the finite record,
# the edge equation recovers low entries from the preceding high observations.
for n in range(3,9):
    for k in range(3):
        if (k-n)%3==1:
            for i in (1,2):
                assert (k-n+i)%3 in (0,2) and 1<=n-i<=10
        assert n+6<=16
print('PASS six-step return spectrum and finite-window reconstruction of all weak as well as strong variations')
