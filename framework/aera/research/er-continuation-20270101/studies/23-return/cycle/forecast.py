"""Single-edge D2 test with independent scaled currents and endpoint fields.
Use exact data (integers, Fractions or exact SymPy expressions). Keep units fixed.
X[t] is a pair of endpoint fields in units h in directed order.
J[t] is the signed modal current in units h^2 in that direction.
The caller is responsible for the time order, coupling, same-address and positivity assumptions.
"""
import sympy as s

def _num(x):
    q=s.sympify(x)
    if q.is_real is not True or not q.is_number or q.has(s.Float):
        raise ValueError("Require exact real numbers")
    return q

def _g(X,k):
    i,j=X[k]
    return _num(i)-_num(j)

def read(X,J,k):
    den=_g(X,k)*sum(_num(p)-_num(m) for p,m in zip(X[k+1],X[k-1],strict=True))/2
    if s.simplify(den).is_zero is not False: raise ValueError("Unavailable current denominator")
    w=s.simplify(6*_num(J[k])/den)
    if w.is_positive is not True: raise ValueError("Positive branch failed")
    return s.sqrt(w)

def _step(coeff,g,r,old):
    A,y,C=map(_num,coeff)
    if not all(z.is_positive for z in [A-2,y,C]): raise ValueError("Fixed-sign reference coefficients required")
    return s.simplify((A-y*r**2-C*g**2)*r-old)

def _amp(X,J,n,coeff):
    a,b=read(X,J,n-2),read(X,J,n-1)
    c=_step(coeff,_g(X,n-1),b,a)
    d=_step(coeff,_g(X,n),c,b)
    if not c.is_positive or not d.is_positive:raise ValueError("Outside nearby positive branch")
    return c,d

def predict(X,J,n,coeff):
    """Return W[n]/u^2 and W[n+1]/u^2 without any right-hand readings."""
    return tuple(s.simplify(z*z) for z in _amp(X,J,n,coeff))

def infer(X,J,centers):
    """Use exactly three *completed* windows. Never combine independent trajectories."""
    if len(centers)!=3 or sorted(set(centers))!=list(centers):
        raise ValueError("Three distinct ordered previous centers required")
    rows=[];rhs=[]
    def B(t):
        r=read(X,J,t)
        return s.Matrix([r,-r**3,-r*_g(X,t)**2])
    for t in centers:
        rows.append(list(B(t-1)-B(t+1)))
        rhs.append(read(X,J,t-2)-read(X,J,t+2))
    mat=s.Matrix(rows)
    det=s.simplify(mat.det())
    if det.is_zero is not False:raise ValueError("Not independently determined")
    coeff=tuple(s.simplify(z) for z in mat.inv()*s.Matrix(rhs))
    for t in centers:
        c,d=_amp(X,J,t,coeff)
        if s.simplify(d-read(X,J,t+1))!=0 or s.simplify(_step(coeff,_g(X,t+1),d,c)-read(X,J,t+2))!=0:
            raise ValueError("Inconsistent central bridge equation")
    return coeff,det

