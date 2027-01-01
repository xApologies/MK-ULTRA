"""Exact checks for the ER200 metric supplement. Run with Python 3.12 and SymPy 1.14.0."""
import csv
from pathlib import Path
import sympy as s

def equal(x, y):
    diff = x-y
    if isinstance(diff, s.MatrixBase):
        ok = all(s.simplify(e)==0 for e in diff)
    else:
        ok = s.simplify(diff)==0
    if not ok:
        raise ArithmeticError("An exact identity failed")

def scalar(m):
    return m[0,0]

def audit_record():
    with Path(__file__).with_name('aera_Graviton_Audit_35.csv').open(
            encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    if [int(r['Item']) for r in rows]!=list(range(1,36)):
        raise ValueError("Incomplete audit register")
    for field,n in [('01 Nov • first',31),('01 Nov • amended',35),
                    ('30 Dec • registry scope',15)]:
        if sum(x[field].startswith('PASS') for x in rows)!=n:
            raise ValueError("Dated ruling changed")
    if sum(x['30 Dec • registry scope']=='PARTIAL' for x in rows)!=19 or rows[11]['30 Dec • registry scope']!='COMPATIBLE':
        raise ValueError("Unexpected December qualifications")
    print('PASS  35 question rows. Initial 31 passes, amended 35, later 15 scoped passes, 19 partials and one compatibility record.')

def metric():
    # This exact, non-diagonal fixture tests algebra. Its integers are not parameters of the model.
    t=s.Symbol('t',real=True)
    A=s.Matrix([[2,1,0],[0,1,1],[1,0,2]])
    C=A.T*A
    E=s.Matrix([[1,2,-1],[2,0,1],[-1,1,-1]])
    if C*E==E*C or C.det()<=0:
        raise ValueError('Expected invertible, noncommuting test data')
    r,dv,n0=s.symbols('r d_v n_0',positive=True)
    a=s.Symbol('alpha',real=True)
    S=dv*r**(-2*a)
    n=(S*C.det())**s.Rational(1,3)
    G=n*C.inv()
    equal(G.det(),S)
    equal(n*G.inv(),C)
    beta=s.Matrix(s.symbols('p:3'))
    b=G*beta
    g00=-n+scalar(beta.T*b)
    equal(-g00+scalar(b.T*G.inv()*b),n)
    # Inverse of the 4x4 metric, including shift. Use a positive independent n for speed.
    G0=n0*C.inv()
    b0=G0*beta
    g=s.Matrix([[-n0+scalar(beta.T*b0)]]).row_join(b0.T).col_join(b0.row_join(G0))
    w=s.Symbol('omega')
    k=s.Matrix(s.symbols('k:3'))
    p=s.Matrix([-w,*k])
    equal(-n0*scalar(p.T*g.inv()*p),(w+scalar(beta.T*k))**2-scalar(k.T*C*k))
    print('PASS  Positive spatial determinant, cone, nonzero shift and four-metric null form.')
    ell=s.Symbol('ell',real=True)
    Ct=C+t*E
    nt=(dv*(r*s.exp(t*ell))**(-2*a)*Ct.det())**s.Rational(1,3)
    dG=(nt*Ct.inv()).diff(t).subs(t,0)
    expected=((C.inv()*E).trace()-2*a*ell)*G/3-G*E*G/n
    equal(dG,expected)
    equal((G.inv()*dG).trace(),-2*a*ell)
    equal(dG-dG.subs(ell,0),-2*a*ell*G/3)
    print('PASS  Noncommuting cone variation, determinant trace and density-only isotropic response.')

def affine():
    # Formal Taylor coefficients of (I+tD)^-1 through order 2 for a general symmetric 3x3 D.
    t=s.Symbol('t')
    d,e,f,g,h,j=s.symbols('d e f g h j',real=True)
    D=s.Matrix([[d,e,f],[e,g,h],[f,h,j]])
    I=s.eye(3)
    inv=I-t*D+t*t*D**2
    equal((I+t*D)*inv,I+t**3*D**3)
    b=s.Matrix(s.symbols('b:3',real=True))
    q=s.Matrix(s.symbols('q:3',real=True))
    x,y=s.symbols('x y',real=True)
    b_t=b+t*q
    n_t=-x-y*t+scalar(b_t.T*inv*b_t)
    n=n_t.subs(t,0)
    dn=s.diff(n_t,t).subs(t,0)
    d2n=s.diff(n_t,t,2).subs(t,0)
    u=q-D*b
    equal(d2n,2*scalar(u.T*u))
    C2=(n_t*inv).diff(t,2).subs(t,0)
    equal(C2,2*scalar(u.T*u)*I-2*dn*D+2*n*D**2)
    # At dn=0, the trace of the sum of positive terms vanishes only for u=D=0.
    equal((C2+2*dn*D).trace(),6*scalar(u.T*u)+2*n*sum(z*z for z in D))
    print('PASS  General symmetric three-axis second derivative and sum-of-squares trace.')
    print('These controls check identities. The proof and physical hypotheses are in README.md.')

if __name__=='__main__':
    audit_record()
    metric()
    affine()
