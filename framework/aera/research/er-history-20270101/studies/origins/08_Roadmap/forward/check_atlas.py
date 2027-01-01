"""Exact checks for the round Atlas branch. Run with Python 3 and SymPy."""
from itertools import product
import sympy as s

I=s.eye(3)
indices=range(3)
eps=s.LeviCivita
def cross(i):
    return s.Matrix(3,3,lambda a,b:eps(a,i,b))
J=[cross(i) for i in indices]
def zz(m):return m.applyfunc(s.expand)==s.zeros(*m.shape)
def tf(m):return m-s.trace(m)*I/3
k,r,t=s.symbols('k r t')
X=s.Matrix(3,3,s.symbols('x:9'))
def skew(v):return sum((v[i]*J[i] for i in indices),s.zeros(3))
v=s.Matrix(s.symbols('v:3'))
S=X+X.T
S=tf(S)
M=k*I+t*S
B=r*r*(M.cofactor_matrix()-M)
dB=B.diff(t).subs(t,0)
assert zz(dB+r**2*(1+k)*S)
B0=r*r*k*(k-1)*I
assert zz((B.T*B).diff(t).subs(t,0)-2*r*r*k*(k-1)*dB)
D=B0+r*skew(v)
assert zz(tf(D.T*D)+r*r*tf(v*v.T))
# Direct polynomial integration, normalized surface measure, using parity
def sphere(p):
    total=0
    for a,b in s.Poly(s.expand(p),*v).terms():
        if all(i%2==0 for i in a):
            total+=b*s.prod(s.factorial2(i-1) for i in a)/s.factorial2(sum(a)+1)
    return s.expand(total)
G=X.T*X
L=s.trace(G)-v.dot(G*v)
assert s.expand(sphere(L)-2*s.trace(G)/3)==0
assert zz(((v*v.T-I/3)*L).applyfunc(sphere)+2*tf(G)/15)
print("Maurer-Cartan variation, scalar-gradient anisotropy and both moments verified.")
P=s.diag(1,-1,0)
C=s.Matrix([[0,1,0],[1,0,0],[0,0,0]])
assert P*J[2]-J[2]*P==-2*C and C*J[2]-J[2]*C==2*P
print("Passive screen generator sends plus to -2 cross and cross to 2 plus.")
# E_i q = q i, q j, q k for q on the unit quaternion sphere, R=1
# on functions, [E_i,E_j]=2 eps_ijk E_k. Homogeneous polynomials
# restrict injectively to the unit sphere; each degree is a separate test.
q=s.Matrix(s.symbols('w x y z'))
U=s.Matrix([q[i] for i in (1,2,3)])
fields=[s.Matrix([-U[i]]).col_join(q[0]*I[:,i]-J[i]*U) for i in indices]
def brackets(i,j):return fields[j].jacobian(q)*fields[i]-fields[i].jacobian(q)*fields[j]
assert all(zz(brackets(i,(i+1)%3)-2*fields[(i+2)%3]) for i in indices)
for n in (0,1,2,3,4):
    powers=[a for a in product(range(n+1),repeat=4) if sum(a)==n]
    f=s.Matrix([s.prod(z**d for z,d in zip(q,a)) for a in powers])
    count=len(f)
    def coefficients(poly):
        p=s.Poly(poly,*q)
        return s.Matrix([p.coeff_monomial(a) for a in powers])
    E=[s.Matrix.hstack(*(coefficients(p) for p in f.jacobian(q)*field)) for field in fields]
    Id=s.eye(count)
    kron=s.kronecker_product
    def sum_op(ms):return sum(ms,s.zeros(9*count))
    # covariant derivative on both tensor slots and curl on the second
    nabla=[kron(I,I,E[i])+kron(J[i],I,Id)+kron(I,J[i],Id) for i in indices]
    curl=sum_op(kron(I,J[i],Id)*nabla[i] for i in indices)
    rough=sum_op(a*a for a in nabla)
    # trace, antisymmetric entries and divergence on a symmetric tensor
    trace=kron(s.Matrix([list(I)]),Id)
    anti=kron(s.Matrix([list(a) for a in J]),Id)
    div=sum((kron(I,I.row(i),Id)*nabla[i] for i in indices),s.zeros(3*count,9*count))
    constraints=s.Matrix.vstack(trace,anti,div)
    V=s.Matrix.hstack(*constraints.nullspace())
    assert constraints*curl*V==s.zeros(constraints.rows,V.cols)
    assert (curl*curl+rough-3*s.eye(9*count))*V==s.zeros(V.rows,V.cols)
    # direct d(delta A)+[A,delta A] contribution in coframe
    dc=sum_op(kron(I,J[i],E[i]) for i in indices)
    br=sum_op(kron(J[i],J[i],Id) for i in indices)
    assert br*V==-V
    assert (dc-curl)*V==3*V
    lap0=kron(I,I,sum((a*a for a in E),s.zeros(count)))
    assert ((curl+2*s.eye(V.rows))**2+lap0-s.eye(V.rows))*V==s.zeros(V.rows,V.cols)
    rows=V.T.rref()[1]
    restricted=V[rows,:].inv()*(curl*V)[rows,:]
    spectrum=restricted.eigenvals()
    assert all(abs(a)>=3 for a in spectrum)
    assert sum(spectrum.values())==V.cols
    print(f"degree {n}: {V.cols} TT dimensions, R curl eigenvalues/multiplicities {dict(sorted(spectrum.items()))}")
a,b,ap,bp,w=s.symbols('a b ap bp w',real=True)
gain=(b*ap-a*bp)/((a+b)*(a+b-s.I*w))
assert s.simplify(s.re(gain)-(b*ap-a*bp)/((a+b)**2+w**2))==0
assert s.simplify(gain.subs(w,0)-s.diff((a+ap*t)/(a+b+(ap+bp)*t),t).subs(t,0))==0
print("ER gain at zero frequency and its real part verified.")
