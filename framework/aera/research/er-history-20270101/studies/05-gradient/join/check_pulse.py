"""Derive the pulse identities from the four-site equations."""
import sympy as s
p,k,a,b,A,B,l,u,v,z,h,g=s.symbols('p k a b A B ell U V z h g',real=True)
q=1-p
def zero(x):
    if isinstance(x,s.MatrixBase):
        assert all(s.simplify(t)==0 for t in x)
    else:assert s.simplify(x)==0,x
def lap(r,t):
    R=s.Matrix([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1],[-1,0,0,1]])
    return R.T*s.diag(r,t,r,t)*R
def edges(chi):
    return [(1+chi[j]*chi[(j+1)%4]*(2*p-1))/2 for j in range(4)]
for ch,expected in [([1]*4,[p]*4),([-1,-1,1,1],[p,q,p,q]),([1]*4,[p]*4)]:
    for m,n in zip(edges(ch),expected):zero(m-n)
x=s.Matrix([A,-A,-B,B])
y=x-k*lap(p,v)*x
H=2*p*A+v*(A-B)
L=2*p*B+v*(A-B)
zero(y-s.Matrix([A-k*H,-A+k*H,-B+k*(2*p*B-v*(A-B)),B-k*(2*p*B-v*(A-B))]))
R=s.Matrix.eye(4)-k*lap(p,p)
shift=s.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,0,0,0]])
zero(R*shift-shift*R)
x0=s.Matrix([1,-1,0,0])
x1=(R*x0).subs(k,z/p)
zero(x1-s.Matrix([1-3*z,-1+3*z,-z,z]))
x2=(s.eye(4)-z*lap(p,q)/p)*x1
half=s.Rational(1,2)
zero(x2[0].subs(p,half)-(1-6*z+10*z**2))
zero(x2[3].subs(p,half)-(2*z-6*z**2))
zero((x2[0]-x2[3]).subs(p,half)-(1-4*z)**2)
h1=H.subs({A:x1[0],B:x1[3],v:q})
lo1=L.subs({A:x1[0],B:x1[3],v:q})
h2=H.subs({A:x2[0],B:x2[3],v:p})
zero(h1.subs(p,half)-half*(3-10*z))
zero(lo1.subs(p,half)-half*(1-2*z))
zero((h1-h2).subs(p,half)-half*z*(10-36*z))
print('PASS threshold pattern and strict open window from full historical update')
field=s.Matrix([a,b,-a,-b])
old=s.Matrix([h,g,-h,-g])
N=2*s.eye(4)-lap(u,v)
nxt=N*field-old
def det(x,y):return x[0]*y[1]-x[1]*y[0]
zero(nxt[0]+nxt[2])
zero(nxt[1]+nxt[3])
zero(det(field,nxt)-det(old,field)-(u-v)*(a*a-b*b))
residual=nxt+old-2*(1-u)*field
zero(residual-(u-v)*(a+b)*s.Matrix([1,1,-1,-1]))
back=(2*s.eye(4)-lap(u,u))*nxt-field
zero(det(nxt,back)-det(field,nxt))
vel=(back-field)/2
zero(sum(u*(nxt[i]-nxt[(i+1)%4])*(vel[i]+vel[(i+1)%4])/2 for i in range(4))-2*u*det(field,nxt))
pulse=lap(u,v)-lap(u,u)
zero(pulse-(v-u)*lap(0,1))
zero(lap(0,1)**2-2*lap(0,1))
standing={h:l*a,g:l*b}
work=(old.dot(pulse*field)-field.dot(pulse*nxt))/2
zero(work.subs(standing)-2*(v-u)*(a+b)**2*(l-1+v))
zero(det(field,nxt).subs(standing).subs(v,u*q/p)-u*(2*p-1)*(a*a-b*b)/p)
print('PASS signed conversion, preserved current, incoming phase and two-step graph work')
