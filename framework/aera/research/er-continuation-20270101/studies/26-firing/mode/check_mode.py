"""Opposite-site defect, weak gate and resonance projection, exact identities only."""
import runpy
from pathlib import Path
from fractions import Fraction as F
import sympy as s
from sympy.polys.matrices import DomainMatrix
if not __debug__:raise RuntimeError("Enable assertions")
data=runpy.run_path(str(Path(__file__).resolve().with_name('resonance_base.py')))
a,d,c,f,third,mu,nu,B,roots,rec=data['pair_ts']
Z=data['Complex']
X=data['X']
def vel(z,Q,parity):
    return (-z*(Q[0]+Q[1])+z.conj()*(Q[2]+parity*Q[0]))*F(1,2)
odd,KO=rec[-1]
even,KE=rec[1]
v=vel(mu,odd,-1)
w=vel(nu,even,1)
# Pairings and third derivative here are on one triple; the full-cycle ratio is unchanged.
scale=(KO/(2*KE*(third*third.conj()).x)).sqrt()
fac=Z(0,scale)*third.conj()
h1,v1,h2,v2=a[1],v,fac*c[1],fac*w
for q in (h1,v1,h2,v2):
    assert -F(1,10**6)<q.y.l<=q.y.h<F(1,10**6)
assert h1.x.h<-F(7,10)
assert F(6,10**4)<v1.x.l<=v1.x.h<F(7,10**4)
assert F(1,100)<h2.x.l<=h2.x.h<F(1,50)
assert F(7,10**4)<v2.x.l<=v2.x.h<F(8,10**4)
ep=F(1,10**6)
assert F(7,100)-F(1,50)-2*ep>F(1,25)
assert F(6,10**5)-ep>F(1,20000)
assert F(49,50)*F(7,10**4)-F(7,10**5)-2*ep>F(1,2000)
assert F(49,50)*F(1,100)-ep>F(1,125)
print('PASS every angle in the central resonant family forces at least one nonzero weak modal current')
# Six times the edge work expressed in the unit kinetic-metric field coordinates.
m=(B/3).sqrt()
A=-3*(1-X*X)*mu.conj()*a[1]
H=-3*(1-X*X)*a[1]
C=18*m*(d[2]+mu.conj()*d[0])
det=((A-C)*(A+H).conj()).y
assert det.l>F(1,100)
print('PASS the two opposite local work differences separate both real coordinates of the odd resonant mode')
# Linearized 6J at the two strong positions, divided by m.
v0=(-(odd[0]-odd[2])*mu+(odd[1]+odd[2])*mu.conj())*F(1,2)
v2=(-(odd[1]+odd[2])*mu-(odd[0]+odd[1])*mu.conj())*F(1,2)
j0=-9*m*d[0]-F(3,2)*a[0]+3*v0
j2=-9*m*d[2]+F(3,2)*a[2]-3*v2
assert (j0*j2.conj()).y.l>F(1,20)
print('PASS opposite strong current differences detect the resonant plane at each cut')
# Check all product frequencies needed in the long-window exclusion.
z=[Z(t/2,(4-t**2).sqrt()/2) for t in roots]
z=z+[t.conj() for t in z]
count=0
for j,u in enumerate(z):
    for i in range(len(z)):
        for k in range(i,len(z)):
            if i==j==k:continue
            r=u*u-z[i]*z[k]
            assert r.x.nz() or r.y.nz()
            count+=1
assert count==5544
print('PASS all 22 squared frequencies isolated from all other product pairs')
# Finite observations over the entire rational section in field units H/h.
x=s.Rational(X)
y=s.symbols('y')
C=(2/x+y*x*x-y-1-x)/9
center=s.Rational(1170429537620,10**12)
radius=s.Rational(1,10**12)
assert s.Rational(data['Y'].l)==center-radius and s.Rational(data['Y'].h)==center+radius
def margin(d):
    p=s.Poly(d.subs(y,y+center),y)
    return abs(p.nth(0))-sum(abs(p.nth(j))*radius**j for j in range(1,p.degree()+1))
def check(k):
    P=s.Matrix([[0,0,k],[1,0,0],[0,1,0]])
    D=s.eye(3)-P.T
    g=s.diag(3,0,-3)
    R=s.diag(1,x,1)
    m=s.diag(-P,P)
    J=(2*s.eye(3)-D.T*R**2*D/3).row_join(-2*D.T*g*R/3).col_join((-2*C*R*g*D).row_join(s.diag(1+x-2*y,2/x-2*y*x**2,1+x-2*y)))
    L=(m.T*J).row_join(-m.T**2).col_join(s.eye(6).row_join(s.zeros(6)))
    rows=s.eye(12)
    H=rows[:3,:]
    weak=D[1,:]*H
    sel=s.Matrix([[0,1,1]])
    velocity=sel*(-P*H*L+P.T*rows[6:9,:])/2
    A=-3*(1-x*x)*D[1,:]*rows[6:9,:]
    B=-3*(1-x*x)*weak
    G=18*(rows[5,:]-k*rows[9,:])
    # Differentiate the edge works independently.
    e=s.symbols('e')
    state=s.Matrix(s.symbols('w:12'))
    g0=s.Matrix([3,0,-3])+e*D*state[:3,:]
    gm=s.Matrix([0,3,-3])-e*D*P.T*state[6:9,:]
    R0=s.Matrix([1,x,1])+e*state[3:6,:]
    Rm=s.Matrix([x,1,1])+e*P.T*state[9:12,:]
    for j,row in enumerate([A,B,G]):
        z=(R0[j]**2-Rm[j]**2)*gm[j]*g0[j]
        assert s.expand(z.diff(e).subs(e,0)-(row*state)[0])==0
    work=(A+k*G).col_join(A+B)
    if k==1:
        V=s.Matrix([[1,0],[0,1],[-1,-1]])
        E=s.diag(V,s.eye(3),V,s.eye(3))
        T=s.diag(s.eye(3)[:2,:],s.eye(3),s.eye(3)[:2,:],s.eye(3))
        L=T*L*E
        weak=weak*E;velocity=velocity*E;work=work*E
    basis=rows if k==-1 else E
    dv=(-P*basis[:3,:]*L+P.T*basis[6:9,:])/2
    sums=(s.eye(3)+P.T)*dv
    h=D*basis[:3,:]
    Jt=-9*basis[3:6,:]+s.diag(-s.Rational(3,2),0,s.Rational(3,2))*h+s.diag(3,0,-3)*sums
    for name,O in [('gap',weak),('velocity',velocity),('site work',work),('strong current',Jt[[0,2],:]),('donor current',Jt[0,:]),('relay current',Jt[2,:])]:
        A=O
        for i in range(L.rows//O.rows-1):
            O=(O*L).applyfunc(s.expand)
            A=A.col_join(O)
        U=DomainMatrix.from_Matrix(A).to_dense()
        d=U.domain.to_sympy(U.det())
        assert margin(d)>0
        print('PASS parity',k,name,'full rank',A.rows,'over the whole resonance bracket')
check(1);check(-1)
import csv
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open() as file:
    hist={(int(r['n']),int(r['j'])):r for r in csv.DictReader(file)}
def field(n,j):return int(hist[n,j%6]['H_over_h'])
for n in range(1,17):
    for j in range(6):
        diff=field(n,j)-field(n,j+1)
        vel2=sum(field(n+1,k)-field(n-1,k) for k in (j,j+1))
        strong=(j-n)%3!=1
        assert int(hist[n,j]['Q'])==int(strong)
        if strong:
            assert F(diff*vel2,108)==F(int(hist[n,j]['F_to_jplus1_units36']),36)==-F(1,12)
        else:
            assert diff==vel2==int(hist[n,j]['F_to_jplus1_units36'])==0
print('PASS 16 consecutive interior cuts satisfy the opposite current equalities at all strong addresses')
