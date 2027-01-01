import sympy as sy
from pathlib import Path
import csv
Z=list(csv.DictReader((Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open()))
x,y,c=sy.symbols('x y C',positive=True)
X=lambda t:[int(z['H_over_h']) for z in Z if int(z['n'])==t]
def grad(a):return [v-a[(i+1)%6] for i,v in enumerate(a)]
def R(t):return [x if g==0 else sy.S.One for g in grad(X(t))]
def evolve(n):
    dX={n-1:[0]*6,n:[0]*6};dR={n-1:[0]*6,n:[0]*6}
    dR[n][2]=sy.S.Half
    for t in range(n,8):
        g=grad(X(t));u=R(t);a=dX[t];b=dR[t];da=grad(a)
        f=[sy.expand(u[j]**2*da[j]+2*u[j]*b[j]*g[j]) for j in range(6)]
        dX[t+1]=[sy.expand(2*a[j]-dX[t-1][j]-(f[j]-f[j-1])/3) for j in range(6)]
        dR[t+1]=[sy.expand(((1+x if g[j] else 2/x)-2*y*u[j]**2)*b[j]-dR[t-1][j]-2*c*u[j]*g[j]*da[j]) for j in range(6)]
    return dX,dR
a,b=evolve(3)
assert all(grad(a[i])[5]==0 for i in (3,4,5))
assert all(b[i][5]==0 for i in (3,4,5,6))
assert sy.simplify(grad(a[6])[5]-(1+x*x)/9)==0
assert sy.simplify(b[7][5]-2*c*(1+x*x)/3)==0
assert sy.simplify(b[8][5]-4*c*(1+x*x)*(1-x**3*y)/(3*x))==0
print('PASS full 12-variable D2 tangent with both time slices. Seed W2[3]. First change in endpoint gap at 6, amplitude at 7, signed sensitivity at 8.')
z,e,d=sy.symbols('z e d',real=True)
assert [grad(X(i))[2] for i in (3,4)]==[3,0]
assert [grad(X(i))[5] for i in (6,7)]==[-3,0]
assert [R(4)[1],R(4)[3],R(5)[0],R(5)[4]]==[1,1,x,1]
assert [R(i)[5] for i in (6,7,8)]==[1,x,1]
assert sy.expand(-c*((-3+d)**2-9)-c*d*(6-d))==0
K=(2/x+y*x*x-y*z*z-c*e*e)*z-2
diff=2*(1-x**3*y)*(z-x)/x-y*(z+2*x)*(z-x)**2-c*z*e**2
assert sy.expand(K-diff)==0
assert sy.simplify(K.subs(y,1/x**3)+(z+2*x)*(z-x)**2/x**3+c*z*e**2)==0
print('PASS exact returning amplitude identity and strict sign at the critical section, including the square of the perturbed gap.')
