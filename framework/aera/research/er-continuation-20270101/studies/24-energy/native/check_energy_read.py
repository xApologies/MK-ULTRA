"""Exact tests of the optional additive relation and one missing scalar. No calibration."""
import sympy as s
if not __debug__: raise RuntimeError("Enable assertions")
assert sum((2,-1,3))==sum((1,2,1))==4
p=s.symbols("p:6",positive=True); m=s.symbols("m:6",positive=True)
def star(p,m):
    return s.Matrix(6,6,lambda i,j: p[i] if j==i else m[j] if j==(i-1)%6 else 0)
assert s.expand(star(p,m).det(method='berkowitz')-s.prod(p)+s.prod(m))==0
b=s.symbols("b:6",positive=True)
pt=[m[i]*b[(i+1)%6]/b[i] for i in range(6)]
v=[s.S.One]
for i in range(1,6):v.append(-m[i-1]*v[-1]/pt[i])
assert (star(pt,m)*s.Matrix(v)).applyfunc(s.cancel)==s.zeros(6,1)
assert star(pt,m)[:5,:5].det()==s.prod(pt[:5])
print("PASS directed determinant and rank-five obstruction with telescoping ratios")
D=s.Matrix(6,6,lambda i,j: int(i==j)-int(j==(i+1)%6))
X=s.Matrix([2,-1,-1]*2)
Xm=s.Matrix([1,1,-2]*2)
g,gm=D*X,D*Xm
a=g.multiply_elementwise(gm)
assert list(a)==[0,0,9]*2
d=b[:3]*2; v=s.Matrix([(-1)**i/d[i] for i in range(6)])
assert star(d,d)*v==s.zeros(6,1)
local=star([1]*6,[1]*6)*a.multiply_elementwise(-v)/12
assert s.simplify(a.dot(v))==0 and sum(local)==0
assert local[2]==-9*v[2]/12 and local[5]==-local[2]
assert g[1]==0 and a[1]==0
other=s.Matrix([1,0,-1,0,0,0])
assert sum(other)==0 and other.multiply_elementwise(other).dot(v)==1/b[0]+1/b[2]
assert (D.T*s.diag(*gm)*v)[1]==3*v[1]
print("PASS matched address totals and total graph work, opposite local work, past acceleration")
lam=s.symbols('lam',real=True)
t=s.symbols('t:6')
def work(z,w,pp):return pp.dot(z-w)/6
z=s.Matrix(s.symbols('z:6',positive=True))
w=s.Matrix(t); w1=w+lam*v
assert s.cancel((work(z,w,other.multiply_elementwise(other))-work(z,w1,other.multiply_elementwise(other)))*6/(v[0]+v[2]))==lam
back=s.Matrix(2*Xm-X-D.T*s.diag(*gm)*w1/3)
assert s.cancel((3*(2*Xm-back-X)-D.T*s.diag(*gm)*w)[1]/(3*v[1]))==lam
k,Z,V=s.symbols('k Z V',positive=True)
assert s.expand((k*s.sqrt(Z)-s.sqrt(V+lam*v[1]))**2-(k*s.sqrt(Z)-s.sqrt(V))**2-lam*v[1]+2*k*s.sqrt(Z)*(s.sqrt(V+lam*v[1])-s.sqrt(V)))==0
print("PASS global-work and earlier-field inverses where nonsingular, fixed-base activation contrast")
