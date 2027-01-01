"""Exact co-moving linearization of the two six-site rotating solutions of D2.
This test has no numeric fit. Compute determinants and the limiting polynomials.
"""
import sympy as S
x,y,t,m,z=S.symbols('x y t m z')
def check(q):
    v=S.factor(q)
    assert v==0,v
gap=(1-x)*(1+2/x-y*(1+x))
F=x**2*y+x*y-x-2
def frame(sign,parity):
    # normalized perturbations of sites and of edges, latter multiplied by sqrt(I).
    P=S.Matrix([[0,0,parity],[1,0,0],[0,1,0]])
    D=S.eye(3)-P.T
    U=S.Rational(2+sign,3)
    A=U*D.T*S.diag(1,x*x,1)*D
    C=S.diag(1-x+2*y,2*y*x*x-2*(1-x)/x,1-x+2*y)
    J=2*S.sqrt(U)*m*D.T*S.diag(1,0,-1)
    G=A.row_join(J).col_join(J.T.row_join(C))
    M=S.diag(sign*P,P)
    assert M.T*M==S.eye(6) and G.T==G
    Q=z*M+M.T/z+G-2*S.eye(6)
    R=S.Poly(S.expand(Q.det(method='berkowitz')*z**6*M.det()),z)
    assert R.degree()==12 and R.LC()==1
    def cf(j):return S.factor(R.nth(j).subs(m**2,gap))
    for i in range(6):check(cf(i)-cf(12-i))
    a=[2,t]
    for _ in range(5):a.append(S.expand(t*a[-1]-a[-2]))
    f=S.cancel(cf(6)+sum(a[i]*cf(6+i) for i in range(1,7)))
    if parity==1:
        check(f.subs(t,2*sign))
        f=S.cancel(f/(t-2*sign))
        check(f.subs(t,2)-48*U**2*(x-1)**3*(x+2)**2*(x**3*y-1)*F/x**3)
        target=(t-2)*(t+1)*(t+2*y-2)*(t**2-2*t*y+2*t+4*y**2-8*y+1)
    elif sign==1:
        check(f.subs(t,2)-128*(x-1)**3*(x+1)*(x**3*y-1)*F**2/x**3)
        check(S.cancel(f.subs(t,2)/(x-1)**3).subs(x,1)-256*(y-1)*(2*y-3)**2)
        check(f.diff(t).subs({t:2,x:1}))
        check(f.diff(t,x).subs({t:2,x:1})+16*(y-2)*(2*y-1)*(6*y-11))
        check(f.diff(t,2).subs({t:2,x:1})/2+6*(y-2)*(2*y-1)**2)
        target=(t-2)**2*(t+1)*(t-2*y+2)*(t**2+2*t*y-2*t+4*y**2-8*y+1)
    else:
        target=(3*t-2)*(t-2*y+2)*(9*t**2+15*t-2)*(t**2+2*t*y-2*t+4*y**2-8*y+1)/27
    check(f.subs(x,1)-target)
    assert S.Poly(f,t).LC()==1
    if sign==-1:
        # Locate all collisions in the open y range by exact factor division.
        discriminant=S.discriminant(target,t)
        expected=(-15552*y**5*(y-2)*(2*y-3)**10*(2*y-1)**2
          if parity==1 else -45056*y*(y-2)*(2*y-3)**2*(2*y-1)**2*(3*y-4)**2
          *(6*y-11)**4*(18*y**2-21*y+2)**4*(36*y**2-60*y+1)**2/387420489)
        check(discriminant-expected)
    print('PASS shift sign',sign,'half-turn parity',parity,'reciprocity, reduced polynomial, limit and sign tests')
    return f
if __name__=='__main__':
    for sign in (1,-1):
        for parity in (1,-1):frame(sign,parity)
