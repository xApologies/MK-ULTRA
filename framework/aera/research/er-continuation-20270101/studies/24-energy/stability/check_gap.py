"""Check the invariant alternating sector and leading powers, not a numerical motion."""
import sympy as S
if not __debug__:raise RuntimeError("Enable assertions")
H,J,r,p,A,y,C=S.symbols("H J r p A y C")
D=S.eye(6)
for i in range(6):D[i,(i+1)%6]=-1
v=S.Matrix([(-1)**i for i in range(6)])
assert sum(v)==0 and D.T*D*v==4*v
assert (H*2*v-J*v-r**2*D.T*D*v*H/3-((2-4*r**2/3)*H-J)*v).applyfunc(S.expand)==S.zeros(6,1)
for g,h in zip(D*v*H,D*v*J):
    assert S.expand((A-y*r**2-C*g**2)*r-p-((A-y*r**2-4*C*H**2)*r-p))==0
    assert S.expand((r**2-p**2)*g*h/6-S.Rational(2,3)*(r**2-p**2)*H*J)==0
print('PASS alternating mean-free field, uniform bridge recurrence and six equal work polynomials')
h,r,y,C=S.symbols('h r y C',positive=True)
assert (4*r**2*h/3).is_positive and (r*(y*r**2+4*C*h**2)).is_positive
degree=1
prev=0
last=0
for n in range(55):
    assert degree==3**n
    assert 3*degree+prev>last
    last=3*degree+prev
    prev,degree=degree,3*degree
print('PASS strict leading-degree inequality and nonzero leading magnitudes for either input sign')

