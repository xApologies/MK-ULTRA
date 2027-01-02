"""Exact two-source check for source.md. Python 3 + SymPy. No numerical fit."""
import sympy as s


def zero(v):
    entries = v if isinstance(v, s.MatrixBase) else [v]
    for y in entries:
        assert s.simplify(s.expand(y)) == 0, y


if not __debug__:
    raise SystemExit("Enable assertions")
A, p, k, w, GN, t = s.symbols("A p k w G_N t", positive=True)
a, b, C = s.symbols("dplus dcross cosPhi", real=True)
r3 = s.sqrt(3)
eta = s.diag(-1, 1, 1, 1)
directions = [(1, 0), (-s.S.Half, r3/2), (-s.S.Half, -r3/2)]
dplus = s.Matrix([2, -1, -1])/s.sqrt(6)
dcross = s.Matrix([0, -1, 1])/s.sqrt(2)
d = a*dplus + b*dcross
zero(sum(d))
zero(d.dot(d) - a**2 - b**2)
Ep = s.diag(0, 1, -1, 0)/s.sqrt(2)
Ex = s.zeros(4)
Ex[1,2] = Ex[2,1] = 1/s.sqrt(2)
zero(s.Matrix(2,2,lambda i,j: ((Ep,Ex)[i]*(Ep,Ex)[j]).trace())-s.eye(2))
phi, psi = s.symbols("phi psi", real=True)
pair = lambda q: s.Matrix([s.cos(q),s.sin(q)])
zero(s.trigsimp(pair(phi).dot(pair(psi)) - s.cos(phi-psi)))
zero(s.trigsimp(pair(phi).diff(phi).dot(pair(psi).diff(psi)) - s.cos(phi-psi)))
R = sum( A**2 + q**2 + 2*A*q*C for q in d )
zero(R - (3*A**2 + a**2 + b**2))
G = s.zeros(4)
on = {w**2:k**2+4*p**2}
for (x, y), q in zip(directions, d):
    k1, k2 = [s.Matrix([-sign*w/2,p*x,p*y,sign*k/2]) for sign in [1,-1]]
    for v in [k1,k2]:
        zero(s.expand(v.dot(eta*v)).subs(on))
    G += A**2*k1*k1.T + q**2*k2*k2.T + A*q*C*(k1*k2.T+k2*k1.T)
zero(s.expand((eta*G).trace()).subs(on))
T = G - eta*(eta*G).trace()/2
Tvac = T.subs({a:0,b:0})
zero((Tvac[0,0]-3*A**2*w**2/4).expand().subs(on))
zero((T[0,0]-R*w**2/4).expand().subs(on))
expected = r3*A*p**2*C*(a*Ep+b*Ex)
zero((T-T.subs({a:-a,b:-b}))/2-expected)
for q,E in [(a,Ep),(b,Ex)]:
    U = T.diff(q).subs({a:0,b:0})
    zero(U-r3*A*p**2*C*E)
    zero(U.diff(A).subs(A,0)-r3*p**2*C*E)
    zero(U.subs(A,0))
    zero(U*s.Matrix([w,0,0,k]))
    zero((eta*U).trace())
    zero(U[0,:])
    zero(U[3,:])
print("PASS  Full six-field norm, individual wave equations, kinetic trace, background energy")
print("PASS  Both conserved TT derivatives, finite opposite-sign difference, energy blindness")

# Normalized cosine projection on a periodic cell with axial length 4*pi/k.
z, area = s.symbols("z area",real=True,positive=True)
V = area*4*s.pi/k
f = s.sqrt(2/V)*s.cos(k*z)
zero(area*s.integrate(f**2,(z,0,4*s.pi/k))-1)
zero(area*s.integrate(f*s.cos(k*z-w*t),(z,0,4*s.pi/k))-s.sqrt(V/2)*s.cos(w*t))

# Causal initial-value calculation, w != k. Kinematic inversion uses no fitted gain.
Y = 16*s.pi*GN*(s.cos(k*t)-s.cos(w*t))/(w**2-k**2)
zero(Y.subs(t,0))
zero(Y.diff(t).subs(t,0))
zero(Y.diff(t,2)+k**2*Y-16*s.pi*GN*s.cos(w*t))
antideriv = 16*s.pi*GN*(s.sin(k*t)/k-s.sin(w*t)/w)/(w**2-k**2)
zero(antideriv.diff(t)-Y)
zero(antideriv.subs(t,0))
zero(Y.diff(t)+w**2*antideriv-16*s.pi*GN*s.sin(k*t)/k)
print("PASS  Normalized finite-volume source, forced solution and causal deconvolution")

