"""Exact tests for vacuum.md. Run with python -I -B -X utf8 vacuum_check.py and SymPy."""
import sympy as sp

def zero(x):
    for e in x if isinstance(x, sp.MatrixBase) else [x]:
        assert sp.simplify(sp.expand(e)) == 0, e

def real(x):
    return x.applyfunc(sp.re)

def imag(x):
    return x.applyfunc(sp.im)

if not __debug__:
    raise SystemExit("Run with assertions enabled")

e0, plus, minus = [sp.eye(3)[:,j] for j in range(3)]
bright, dark = (plus + minus)/sp.sqrt(2), (plus - minus)/sp.sqrt(2)
Z = sp.diag(0,1,-1)
Gd = bright*e0.T
G = Gd.T
X, Y = Gd+G, sp.I*(Z*Gd-G*Z)
F = (X*e0).row_join(Y*e0)
zero(Gd*G-bright*bright.T)
zero(G*Gd-e0*e0.T)
zero(G*dark)
zero(F.H*F-sp.eye(2))
zero((X+sp.I*Y)*e0/sp.sqrt(2)-minus)
zero((X-sp.I*Y)*e0/sp.sqrt(2)-plus)
zero(X-X.H)
zero(Y-Y.H)
u, v, a, b = sp.symbols("u v a b", real=True)
f1=((u+sp.I*v)*bright).row_join((a+sp.I*b)*bright)
zero((f1.H*f1).det())
print("PASS corrected Genesis algebra, rank-one bright-only bound, two orthogonal signed transitions")
angle=sp.Symbol("angle",real=True)
c,s=sp.cos(2*angle),sp.sin(2*angle)
U=sp.diag(1,c+sp.I*s,c-sp.I*s)
zero(U*X*U.H-c*X-s*Y)
zero(U*Y*U.H+s*X-c*Y)
pq=sp.Matrix([[0,sp.exp(sp.I*a)],[sp.exp(sp.I*b),0]])
zero(pq.H*pq-sp.eye(2))
assert pq.trace()==0 and U.subs(angle,sp.pi/2)[1:,1:].trace()==-2
rot=lambda p:(1-p[1],p[0])
assert {rot(z)for z in [(0,0),(1,1)]}=={(0,1),(1,0)}
print("PASS candidate double angle, literal square and phased-swap quarter-turn obstruction")

D2=sp.Matrix([[a,u+sp.I*v],[u-sp.I*v,b]])
swap=sp.Matrix([[0,1],[1,0]])
def comm(x,y):return x*y-y*x
eqs=[]
for symmetry in [Z[1:,1:],swap]:
    for q in comm(D2,symmetry):
        eqs.extend([sp.re(q),sp.im(q)])
assert sp.linsolve(eqs,[a,b,u,v])==sp.FiniteSet((b,b,0,0))
fp,fm=sp.symbols('f_plus f_minus')
zero(F.H*sp.diag(1,fp,fm)*F-sp.Matrix([[fp+fm,sp.I*(fp-fm)],[-sp.I*(fp-fm),fp+fm]])/2)
zero((bright*bright.T)*dark)
zero(comm((bright*bright.T)[1:,1:],swap))
print("PASS gap degeneracy under both symmetries, exchange-only counterexample and unequal-gap correlations")

d,w,h,t=sp.symbols('d w h t',positive=True)
# One arbitrary complex transition row. Sum over the gaps for the full response.
f=sp.Matrix([[a+sp.I*b,u+sp.I*v]])
A=f.H*f
R=real(A)
J=imag(A)
W=sp.exp(-sp.I*d*t)*A
chi=-imag(W)/h
def deriv(n):return chi.diff(t,n).subs(t,0)
m1,m3,m5=deriv(1),-deriv(3),deriv(5)
zero(deriv(0)+J/h)
zero(deriv(2)-d**2*J/h)
zero(m1-d*R/h)
zero(m3-d**3*R/h)
zero(m5-d**5*R/h)
zero(m5-2*w**2*m3+w**4*m1-d*(d**2-w**2)**2*R/h)
zero(R-h*(3*m1/(2*w)-m3/(2*w**3))-(d/w-1)**2*(d/w+2)*R/2)
print("PASS all source derivative signs and both spectral squares for a general complex transition at arbitrary gap")

C=sp.symbols('C',positive=True)
norm2=C*h/w
F0=sp.sqrt(norm2)*F
W0=F0.H*sp.diag(1,sp.exp(-sp.I*w*t),sp.exp(-sp.I*w*t))*F0
zero(W0-norm2*sp.exp(-sp.I*w*t)*sp.eye(2))
zero(-imag(W0)/h-C*sp.sin(w*t)/w*sp.eye(2))
Fhidden=F0.col_join(sp.Matrix([[a,b]]))
Wextra=Fhidden.H*sp.diag(1,sp.exp(-sp.I*w*t),sp.exp(-sp.I*w*t),1)*Fhidden
zero(Wextra-W0-sp.Matrix([[a*a,a*b],[a*b,b*b]]))
zero(imag(Wextra-W0))
print("PASS target normalization and response-invisible real covariance from an orthogonal ground partner")

