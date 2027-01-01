"""Exact paired inverse and passive rank calculations on the symmetric subspace of D2."""
from pathlib import Path
import csv
import sympy as S
if not __debug__: raise RuntimeError('Enable assertions')

def eq(expr,rhs=0):
    diff=expr-rhs
    for e in list(diff) if isinstance(diff,S.MatrixBase) else [diff]:
        assert S.cancel(e)==0,e

def triple(a,b,c):
    return S.Matrix([a,b,c]*2)

E=S.eye(6)
D=E-E[[1,2,3,4,5,0],:]
d=triple(0,1,-1)
x,y,a,q,v,w,Q,M,p,m=S.symbols('x y a q v w Q M p m',real=True)
s=x**3*y
A=2/x+y*x*x
b=A-1-x-y
C=b/9

def field(F,Fprev,R):
    return 2*F-Fprev-D.T*S.diag(*[r**2 for r in R])*D*F/3

def bridge(F,R,Rprev):
    return S.Matrix([(A-y*r*r-C*g*g)*r-old for g,r,old in zip(D*F,R,Rprev)])

def ref(n):
    return S.Matrix([(-1)**(n%2)*(2 if (j-n)%3==0 else -1) for j in range(6)])

R={-2:triple(1,1+M,x),-1:triple(x,1,1),0:triple(1,x*a,1),
   1:triple(1,q,x),2:triple(x,v,1),3:triple(1,w,1)}
eq(bridge(ref(-1),R[-1],R[0]),R[-2].subs(M,x*(1-a)))
eq(field(ref(-1),ref(0),R[-1]),ref(-2))
eq(field(ref(-2),ref(-1),R[-2]),ref(-3)-M*(2+M)*d)
eq(field(ref(0),ref(-1),R[0]),ref(1))
qcalc=2*a-1+s*a*(1-a*a)
eq(bridge(ref(0),R[0],R[-1]),R[1].subs(q,qcalc))
F2=ref(2)+p*d
eq(field(ref(1),ref(0),R[1]),F2.subs(p,q*q-1))
vcalc=q*(1+x-y*p)-x*a
eq(bridge(ref(1),R[1],R[0]),R[2].subs(v,vcalc).subs(p,q*q-1))
F3=field(F2,ref(1),R[2])
eq(3*(F3[0]-ref(3)[0]),(x*x-1)*p)
eq(F3[1],2*p-x*x*p/3+v*v*(1-2*p/3))
eq(F3[:3,:],F3[3:,:])
eq((F3[1]-2*p+x*x*p/3)/(1-2*p/3),v*v)
eq((qcalc-2*a+1)/(x**3*a*(1-a*a)),y)
print('PASS paired field and bridge updates at all six sites, precursor, return and inversion')

# Sign ambiguity and denominator bounds.
yp=(Q+1-2*a)/(x**3*a*(1-a*a))
ym=(-Q+1-2*a)/(x**3*a*(1-a*a))
vp= Q*(1+x-yp*p)-x*a
vm=-Q*(1+x-ym*p)-x*a
eq(vp-vm,Q*(2+2*x-p*(yp+ym)))
eq(vp+vm,2*((-p)*Q*Q/(x**3*a*(1-a*a))-x*a))
eq(yp-ym,2*Q/(x**3*a*(1-a*a)))
bound=x*x*(x+2)/(x+1)
eq(bound-s,b*x**3/(1-x*x))
eq(S.diff(bound,x),x*(2*x*x+5*x+4)/(x+1)**2)
eq(2*x*x-bound,x**3/(1+x))
assert bound.subs(x,1)==S.Rational(3,2)
# a(1-a^2)<=2/(3 sqrt(3)), hence q<1+1/sqrt(3) and p<3/2.
eq(S.Rational(2,3)/S.sqrt(3)-a*(1-a*a),(a-1/S.sqrt(3))**2*(a+2/S.sqrt(3)))
assert (1+1/S.sqrt(3))**2-1<S.Rational(3,2)
print('PASS recovery of the returned amplitude sign and admissible parameter bounds')

# Cancellation: both sides must predict the changed later field.
eq(qcalc-1,(a-1)*(2-s*a*(1+a)))
eq(vcalc.subs({p:0,q:1}),1+x*(1-a))
eq(F3.subs(p,0),ref(3)+(v*v-1)*d)
wc=v*(1+x-y*m)-1
eq(bridge(ref(2),R[2],R[1].subs(q,1)),R[3].subs(w,wc).subs(m,v*v-1))
eq(field(ref(3)+m*d,ref(2),R[3]),ref(4)+m*(5-2*w*w)*d/3)
eq(bridge(ref(-2),R[-2].subs(M,v-1),R[-1]),R[3].subs(w,wc).subs(m,v*v-1))
eq(field(ref(-3)-m*d,ref(-2),R[3]),ref(-4)-m*(5-2*w*w)*d/3)
Y=2/(x*(x-M)*(2*x-M))
eq(Y.subs(M,x*(1-a)),2/(x**3*a*(1+a)))
eq(S.diff(Y,x),-Y*(1/x+1/(x-M)+2/(2*x-M)))
assert S.Rational(3,4)*(1+S.Rational(3,4))<S.Rational(4,3)
assert 2-S.Rational(4,5)**3>0 and bound.subs(x,S.Rational(4,5))<1
assert S.Rational(4,5)*(1+S.Rational(4,5))*2>2+S.Rational(4,5)
assert 1-(2*S.Rational(9,4)-S.Rational(4,5))/4>0
print('PASS paired cancellation, reversal and monotone recovery on the exceptional branch')

# Check linearized eliminations for the passive inverse. Unobserved field variation
# forces zero changes on all nonzero-gap edges in each center through cut 1.
L,Z,W,T,K,H,U,J=S.symbols('L Z W T K H U J')
# L=dA-dB-9dC, Z=dA-x^2 dB, W=dB, T=xa. K is the derivative at x,
# H the derivative at T. U=delta R_10, J stands for x^2-T^2.
ell=S.symbols('ell')
dr2m,dr0m,dr21=S.symbols('dr2m dr0m dr21')
dr02,dr12,dr22=S.symbols('dr02 dr12 dr22')
rminus=[dr0m,0,0]
rzero=[0,U,0]
rone=[0,0,dr21]
rtwo=[dr02,dr12,dr22]
pre=[0,0,dr2m]
Sstrong=S.Symbol('Sstrong')
def row(prev,cur,nxt,info):
    return [prev[j]+nxt[j]-info[j][0]*cur[j]-info[j][1] for j in range(3)]
strong=(Sstrong,L)
weak=(K,x*Z)
left=row(pre,rminus,rzero,[weak,strong,strong])
center=row(rminus,rzero,rone,[strong,(H,T*(Z+J*W)),strong])
right=row(rzero,rone,rtwo,[strong,(Sstrong,q*(L-p*W)),weak])
last=[-x*p*dr02-ell,(-3+2*p)*v*dr12-ell,(3-p)*dr22-ell]
unknown=[dr2m,dr0m,U,dr21,dr02,dr12,dr22,ell,L,Z,W]
# The sign of q and nonvanishing of v are unnecessary in this particular minor,
# but q must be nonzero to justify the initial zero-variation constraints.
eqs=left+center+right+last
sel=[r for i,r in enumerate(eqs) if i!=10]
mat=S.Matrix(sel).jacobian(unknown)
det=S.factor(mat.det(method='berkowitz'))
assert S.cancel(det**2-(x*x*p*T*J)**2)==0,det
known=[r.subs(Z,-K*L/x) for r in center+right+last]
mat=S.Matrix(known).jacobian(unknown[1:9]+[W])
det=S.factor(mat.det(method='berkowitz'))
target=x*p*(2*p-3)*v*(T*J-H*q*p)
eq(det**2,target**2)
expr=(T*J-H*q*p).subs({T:x*a,J:x*x*(1-a*a),H:A-3*y*x*x*a*a,p:qcalc*qcalc-1,q:qcalc})
eq(-S.diff(expr,a).subs(a,1),2*x**3+8*(s-1)**2/x)
print('PASS 7-cut unrestricted and 6-cut orbit-calibrated rank witnesses in half-turn symmetry')

# Archival data are synthetic and aligned. Check every nonwrapping seven-cut window,
# moving indices and the field sign together to put each center at phase zero.
source=Path(__file__).resolve().parents[1]/'input'/'joint_history.csv'
with source.open(encoding='utf-8-sig') as f:
    data={(int(r['n']),int(r['j'])):S.Rational(r['H_over_h']) for r in csv.DictReader(f)}
assert len(data)==108
tested=0
for k in range(3,15):
    obs=lambda n:S.Matrix([(-1)**k*data[k+n,(j+k)%6] for j in range(6)])
    for n in range(-3,4):eq(obs(n),ref(n))
    assert (ref(-3)-obs(-3))[1]==0 and (obs(2)-ref(2))[1]==0
    tested+=1
assert tested==12
print('PASS 12 aligned archived seven-cut windows. No nonzero precursor or return.')
