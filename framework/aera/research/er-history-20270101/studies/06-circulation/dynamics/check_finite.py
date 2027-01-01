"""Remainders, permutation frame and current bounds for finite nonlinear persistence."""
import sympy as S
R,g,a,b,r,v,w,K,C,e,N,U=S.symbols('R g a b r v w K C e N U')
def zero(q):
    if isinstance(q,S.MatrixBase):
        for t in q:zero(t)
    else:assert S.expand(q)==0,q
def rem(q):
    z={a:0,b:0}
    return S.expand(q-q.subs(z)-sum(t*q.diff(t).subs(z) for t in (a,b)))
conservative={R:1,g:3,a:r,b:2*r}
zero(rem((R+a)**2*(g+b)).subs(conservative)-(7*r**2+2*r**3))
zero(rem((R+a)*(g+b)**2).subs(conservative)-(16*r**2+4*r**3))
zero(rem((R+a)**3).subs(conservative)-(3*r**2+r**3))
P=S.Matrix(6,6,lambda i,j:int((i-j)%6==1))
D=S.eye(6)-P.T
X=S.Matrix([2,-1,-1]*2)
vel=(-P*X+P.T*X)/2
zero(D*P-P*D)
assert max(map(abs,D*X))==3 and max(map(abs,vel+P.T*vel))<=3
currents=S.diag(1,0,1,1,0,1)*S.diag(*(D*X))*(vel+P.T*vel)/6
zero(currents+P*currents+P**2*currents+S.ones(6,1)*S.Rational(3,2))
zero(sum(currents)/6+S.Rational(1,2))
change=(R+a)**2*(g+b)*(v+w)-R**2*g*v
zero(change.subs({**conservative,v:3,w:2*r})-((2*r+r**2)*(3+2*r)**2+2*r*(3+2*r)+6*r))
zero(2*((2+r)**2-4)-(8*r+2*r**2))
zero((r-K*e-(N+1)*K*C*r**2).subs(e,r/(2*K))-r*(1-2*(N+1)*K*C*r)/2)
M=S.diag(-P,P)
zero(M.T*M-S.eye(12))
zero(M**6-S.eye(12))
print('PASS nonlinear remainder bounds, current tolerances, three-step averages and induction margin')
