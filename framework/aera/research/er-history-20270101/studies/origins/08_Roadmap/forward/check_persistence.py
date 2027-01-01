"""Independent symbolic Hessian checks, including homogeneous anisotropy."""
import sympy as q
s,k,t,a,b,V,x,y,z,m,H,J=q.symbols("s k t a b V x y z m H J",real=True)
def sq(A):return q.trace(A.T*A)
def zero(x):assert q.factor(x)==0
X=q.Matrix([[x,y,z],[y,-x,0],[z,0,0]])
M=k*q.eye(3)+t*X
B=s*s*(M.cofactor_matrix()-M)
F=a*sq(B)
# A constant trace-free matrix has curl -3s/2.
d=s*(q.S.Half-k)
c=-3*s/2
zero(F.diff(t,2).subs(t,0)-2*a*s**2*((c+d)**2-s**2*k*(k-1))*sq(X))
half=q.S.Half
D=B.T*B
moment=-8*q.pi*(D-q.eye(3)*q.trace(D)/3)/15
M2=moment.diff(t).subs({t:0,k:half})
zero(sq(M2)/F.diff(t,2).subs({t:0,k:half})-8*q.pi**2*s**4/(225*a)*q.Rational(9,10))
print("Direct constant tensor cofactor Hessian and normalized m=3 response verified.")
c=m*s/2
zero(((c+d)**2-(-c+d)**2)-m*s*s*(1-2*k))
zero((16*q.pi*s**3/60)**2*c**2/(2*a*s**2*(c*c+s*s/4))-8*q.pi**2*s**4/(225*a)*m*m/(m*m+1))
E=3*a*s**4*V*k*k*(k-1)**2
zero(E.diff(k).subs(k,half))
zero(E.diff(k,2).subs(k,half)+3*a*s**4*V)
Z=E.subs(k,half+t)-E.subs(k,half)+b*(2*t*J+t*t*H)
zero(Z-2*b*J*t-(b*H-3*a*s**4*V/2)*t*t-3*a*s**4*V*t**4)
zero((2*k**3-3*k**2).diff(k).subs(k,half)+3*half)
print("Equal-gain criterion, all-mode norm ratio, scalar instability and exact quartic threshold verified.")
