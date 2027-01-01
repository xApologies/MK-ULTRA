"""Direct derivatives of three spatial modes plus the discrete angular check."""
import sympy as s
import itertools
I=s.eye(3)
def J(v):
 x,y,z=v
 return s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
def check(x):
 assert all(s.simplify(t)==0 for t in x) if isinstance(x,s.MatrixBase) else s.simplify(x)==0,x
# Unit radius only fixes a length unit. Differentiate the two indices in the invariant frame.
w,x,y,z=s.symbols('w x y z',real=True)
q=s.Matrix([w,x,y,z])
V=s.Matrix([x,y,z])
fields=[s.Matrix([-V[i]]).col_join(w*I[:,i]-J(I[:,i])*V) for i in range(3)]
def cov(X,i):
 A=J(I[:,i])
 return (X.reshape(9,1).jacobian(q)*fields[i]).reshape(3,3)+A*X-X*A
def curl(X):
 return sum((cov(X,i)*J(I[:,i]).T for i in range(3)),s.zeros(3)).applyfunc(s.expand)
mu,U=s.symbols('mu U',positive=True)
Z={}
for j in (3,4,5,6):
 u=s.Matrix([1,s.I,0])
 X=(w-s.I*z)**(j-3)*u*u.T
 check(X-X.T)
 check(s.trace(X))
 check(sum((cov(X,i)[:,i] for i in range(3)),s.zeros(3,1)))
 # Differentiate the gauge-fixed equation independently of the curl identity
 H=-sum((cov(cov(X,i),i) for i in range(3)),s.zeros(3))+2*(X+X.T-I*s.trace(X))
 h=s.cancel(H[0,0]/X[0,0])
 check(H-h*X)
 Y=2*mu*X/(mu+h)
 dB=curl(Y)
 dG=-dB-dB.T
 out=-8*s.pi*(dG-I*s.trace(dG)/3)/15
 signed=s.cancel(out[0,0]/X[0,0])
 check(out-signed*X)
 check(signed+32*s.pi*j*mu/(15*(mu+j*j+1)))
 Z[j]=s.cancel(-j/(U*signed))
 print('mode',j,'Hessian coefficient',h,'signed moment ratio',signed)
check(7*(Z[5]-Z[4])-9*(Z[4]-Z[3]))
check(7*(Z[6]-Z[5])-11*(Z[4]-Z[3]))
check(19/s.Integer(12)-Z[4]/Z[3]-7*(mu-2)/(12*(mu+10)))
check(Z[4]/Z[3]-1-7/(mu+10))
print('Cross-harmonic and threshold inequalities checked with symbolic coefficients')
A,D,a,d=s.symbols('A D a d')
h,l,t,u,v=s.symbols('h l t u v')
T=s.Matrix([[h,t,u],[t,l,v],[u,v,-h-l]])
E=I.columnspace()
H0,H1,Q=s.zeros(3),s.zeros(3),0
for W,g,bonds in [(A,a,E),(D,d,[p+sign*q for p,q in itertools.combinations(E,2) for sign in (1,-1)])]:
 for b in bonds:
  H0+=W*b*b.T
  H1+=g*b*b.T*b.dot(T*b)/b.dot(b)
  Q+=W*b.dot(V)**4
diag=s.diag(*T.diagonal())
check(H0-(A+4*D)*I)
check(H1-(a+d)*diag-2*d*(T-diag))
check(Q-(A+4*D)*(x**4+y**4+z**4)-12*D*(x*x*y*y+y*y*z*z+z*z*x*x))
check(Q.subs(A,2*D)-6*D*V.dot(V)**2)
check((H1[0,0]/h/(H1[0,1]/t)).subs(a,2*d)-s.Rational(3,2))
print('18-neighbor moment derivative and rotation mismatch 3/2 verified')
