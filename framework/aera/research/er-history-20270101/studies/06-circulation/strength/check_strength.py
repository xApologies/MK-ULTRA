"""Exact checks of strength reconstruction and the independent pulse test."""
import sympy as S

def zero(y):
    if isinstance(y,S.MatrixBase):
        for x in y:zero(x)
    else:assert S.factor(y)==0,y

def ring(u,v):
    return S.Matrix([[0,u,0,v],[u,0,v,0],[0,v,0,u],[v,0,u,0]])
def lap(M):return S.diag(*list(M*S.ones(M.rows,1)))-M

u,v,p,l,w0,k,x,t=S.symbols('u v p l w0 k x t',positive=True)
a,b,c,d=S.symbols('a b c d',real=True)
q=1-p
W=ring(u,v)
L=lap(W)
T=W/(u+v)
P=S.eye(4)-k*L
zero(P-(S.eye(4)-k*(u+v)*(S.eye(4)-T)))
zero((P*S.ones(4,1))-S.ones(4,1))
C=S.Matrix([a,b,c,d])
def departure(W):
    T=W/sum(W.row(0))
    return S.cancel(C.dot(k*lap(W)*C)/C.dot(C-T*C))
zero(departure(ring(p,q))/departure(ring(p,p))-1/(2*p))
# A nonregular case where normalizing destroys counting-measure symmetry.
WP=S.Matrix([[0,u,0],[u,0,v],[0,v,0]])
D=S.diag(u,u+v,v)
TP=D.inv()*WP
assert S.simplify(TP[0,1]-TP[1,0])!=0
zero(D*TP-WP)
zero(D*(S.eye(3)-TP)-lap(WP))
# Binary occupancy scale across two edges, no independent-edge assumption.
pa,pb=S.symbols('pi_a pi_b',positive=True)
A=pa*u**2+pb*v**2
za,zb=pa*u/t,pb*v/t
zero(A/(za**2/pa+zb**2/pb)-t**2)
zero(za*t/pa-u)
zero(zb*t/pb-v)
print('PASS stay term, conditional movement, scalar distinction and mean scale')

# Effective resistance via grounded, reduced Laplacian.
G=L[:3,:3]
P0=G.inv()
def eff(i,j):
    h=(S.eye(4)[:,i]-S.eye(4)[:,j])[:3,:]
    return S.factor(h.dot(P0*h))
R=S.Matrix(4,4,eff)
zero(R[0,1]-(2*u+v)/(2*u*(u+v)))
zero(R[1,2]-(2*v+u)/(2*v*(u+v)))
zero(R[0,2]-(u+v)/(2*u*v))
zero(S.diff(G.det(),u)/G.det()-R[0,1]-R[2,3])
J=S.eye(4)-S.ones(4,4)/4
Lp=-J*R*J/2
zero(Lp*L-J)
zero(L*Lp-J)
# With two opposite ports the contrast sign is not observed.
D=L.extract([0,2],[0,2])
E=L.extract([1,3],[1,3])
B=L.extract([0,2],[1,3])
zero(D-B*E.inv()*B.T-S.Matrix([[1,-1],[-1,1]])/R[0,2])
assert R[0,2].xreplace({u:v,v:u})==R[0,2]
A=S.factor((R[1,2]-R[0,1])/R[0,2])
r=R[0,2]*w0
zero(A-(u-v)/(u+v))
zero((R[0,1]+R[1,2])/R[0,2]-(3-A**2)/2)
zero(u/w0-1/(r*(1-A)))
zero(v/w0-1/(r*(1+A)))
print('PASS independent resistance readings, inverse, grounding and opposite ports')

X=S.Matrix([a,b,-a,-b])
X0=S.Matrix([c,d,-c,-d])
X2=2*X-X0-l*L*X/w0
Z=(X2+X0-2*(1-l)*X)[:2,:]
zero(Z-2*l*((1-1/(r*(1-A**2)))*S.Matrix([a,b])+A/(r*(1-A**2))*S.Matrix([b,a])))
def det(f,g):return f[0]*g[1]-f[1]*g[0]
zero(det(X,X2)-det(X0,X)-2*l*A*(a**2-b**2)/(r*(1-A**2)))
raw={u:w0,v:w0*q/p}
norm={u:2*w0*p,v:2*w0*q}
for spec,ratio in [(raw,1/(2*q)),(norm,1/(4*p*q))]:
    zero(A.subs(spec)-(2*p-1))
    zero(r.subs(spec)-ratio)
zero(Z.subs(raw)-l*(2*p-1)*(a+b)*S.ones(2,1)/p)
zero(Z.subs(norm)-2*l*(2*p-1)*S.Matrix([b,a]))
det_diff=(Z.subs(raw)-Z.subs(norm)).jacobian([a,b]).det()
zero(det_diff-(l*(2*p-1)/p)**2*4*p*q)
print('PASS exact pulse response and signed conversion, including equal-square blind directions')
