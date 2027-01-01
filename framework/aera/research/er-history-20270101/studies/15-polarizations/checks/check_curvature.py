"""Exact algebra for curvature.md. No physical parameters are assigned."""
import sympy as s

if not __debug__:
    raise RuntimeError("Enable assertions")

def zero(value):
    terms = list(value) if isinstance(value, s.MatrixBase) else [value]
    for entry in terms:
        assert s.cancel(s.expand(entry)) == 0, entry

def tf(Q):
    return Q - Q.trace() * s.eye(3) / 3

def load0(Q):
    return (8*s.pi/3)*Q.trace()

def load2(Q):
    return -(8*s.pi/15)*tf(Q)

def cross(g):
    x, y, z = g
    return s.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])

# Unit-sphere area moments through degree four.
x, y, z = s.symbols('x y z', real=True)
dvec = s.Matrix([x, y, z])
def sphere(expr):
    ans = 0
    for powers, coeff in s.Poly(expr, x, y, z).terms():
        assert sum(powers) <= 4
        if any(i % 2 for i in powers):
            continue
        num = s.prod(s.factorial2(i-1) for i in powers)
        ans += 4*s.pi*coeff*num / s.factorial2(1+sum(powers))
    return s.expand(ans)

A, B, C = s.symbols('A B C', positive=True)
D, E, F = s.symbols('D E F', real=True)
Q = s.Matrix([[A,D,E],[D,B,F],[E,F,C]])
load = Q.trace() - dvec.dot(Q*dvec)
zero(sphere(load) - load0(Q))
zero(((dvec*dvec.T-s.eye(3)/3)*load).applyfunc(sphere) - load2(Q))
print('PASS full Lie-valued Gram moments with unit-sphere area 4 pi.')

# Pure TT shifts at fixed M0. The square root on the Cholesky diagonal
# is positive on the positive-definite domain in the proof.
u, v = s.symbols('u v', real=True)
T = s.Matrix([[u, v, 0], [v, -u, 0], [0, 0, 0]])
normal = s.eye(3)[:, 2]
H = -15*T/(8*s.pi)
zero(load0(Q+H)-load0(Q))
zero(load2(Q+H)-load2(Q)-T)
def upper(G):
    a = s.sqrt(G[0,0])
    b, c = G[0,1]/a, G[0,2]/a
    d = s.sqrt(G[1,1]-b*b)
    f = (G[1,2]-b*c)/d
    g = s.sqrt(G[2,2]-c*c-f*f)
    return s.Matrix([[a,b,c],[0,d,f],[0,0,g]])

# Order n first, leaving the first Gram column unchanged by the shift.
P = s.eye(3)[:, [2,0,1]]
for target in [Q, Q+H]:
    gram = P.T*target*P
    U = upper(gram)
    zero(U.T*U-gram)
    zero(U[:,0]-s.Matrix([s.sqrt(C),0,0]))
# Rank-two case with kernel n.
G = s.diag(Q[:2,:2],0)
for target in [G,G+H]:
    U = upper(target)
    zero(U.T*U-target)
    zero(U*normal)
# Infinitesimal inverse. Orthogonal changes of internal frame cover
# general invertible B from this upper-triangular representation.
B0 = s.Matrix([[A,D,E],[0,B,F],[0,0,C]])
dB = (B0.T).inv()*H/2
zero(dB*normal)
zero(B0.T*dB+dB.T*B0-H)
print('PASS nonlinear Gram factorization, rank-two kernel case and both TT variations.')

# Screen rank for the round branch and the pure-TT obstruction.
a, b, t, r, w = s.symbols('a b t r w', real=True)
g = dvec
K = a*s.eye(3) + t*cross(g)
zero(K.T*K - ((a*a+t*t*g.dot(g))*s.eye(3) - t*t*g*g.T))
zero(K.det()-a*(a*a+t*t*g.dot(g)))
zero(load2(K.T*K)-(8*s.pi/15)*t*t*tf(g*g.T))
# Coefficients of cos(2 angle), sin(2 angle) in the screen load.
pair = t*t*s.Matrix([(x*x-y*y)/2,x*y])
zero(pair.jacobian([x,y]).det()-t**4*(x*x+y*y))
g = s.Matrix([r,0,b])
dg = s.Matrix([u,v,w])
constraint = tf(g*dg.T+dg*g.T)*normal
zero(constraint-s.Matrix([r*w+b*u,b*v,(4*b*w-2*r*u)/3]))
zero(constraint.jacobian([u,v,w]).det()-2*b*(2*b*b+r*r)/3)
zero(constraint.subs(b,0)-s.Matrix([r*w,0,-2*r*u/3]))
zero(constraint.subs({b:0,r:0}))
# Active rotations fixing the point give dg = rotation_generator x g.
zero((-cross(g))[:2,:2].det()-b*b)
print('PASS round k-theta screen determinant and unprojected TT dimension bound.')

# Small loops with retained area normals. A second independent screen
# projection plus its mixed entry fixes both TT directions.
p, q = s.symbols('p q', real=True)
other = s.Matrix([p,q,0])
row = dvec.dot(T*dvec)
mixed = dvec.dot(T*other)
zero(row-u*(x*x-y*y)-2*v*x*y)
zero(s.Matrix([row,mixed]).jacobian([u,v]).det() -
     (x*x+y*y)*(x*q-y*p))
zero(s.Matrix([row,other.dot(T*other)]).jacobian([u,v]).det() -
     2*(x*p+y*q)*(x*q-y*p))
print('PASS distinction between fixed infinitesimal loop transports and scalar loads.')

# One arbitrary internal component. The connection perturbation vanishes
# at the address or on the curve, so all bracket changes vanish there.
G2 = cross(dvec)
X = s.Matrix(s.symbols('X0:3', real=True))
def exterior(alpha):
    J = alpha.jacobian(X)
    return J.T-J
alpha = G2.T*X/2
zero(alpha.dot(X))
zero(exterior(alpha)-G2)
f, h, j = [s.Function(name)(X[0]) for name in ('f','h','j')]
tube = s.Matrix([-X[1]*f-X[2]*h,-X[2]*j/2,X[1]*j/2])
axis = {X[1]:0, X[2]:0}
zero(tube.subs(axis))
zero(exterior(tube).subs(axis) - s.Matrix([[0,f,h],[-f,0,j],[-h,-j,0]]))
# First variation of the Chern-Simons density, after graded trace cyclicity.
# a_dA = tr(a wedge dA), A_da = tr(A wedge da), a_AA = tr(a wedge A wedge A).
a_dA, A_da, a_AA = s.symbols('a_dA A_da a_AA')
var = a_dA + A_da + s.Rational(2,3)*3*a_AA
exact = a_dA - A_da
zero(var + exact - 2*(a_dA+a_AA))
print('PASS point and curve connection derivatives, radial contraction and CS variation algebra.')
