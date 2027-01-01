"""Exact identities used by orientation.md. No assigned physical parameter."""
import sympy as s

if not __debug__:
    raise RuntimeError("Use assertions")
def zero(v):
    assert s.cancel(s.expand(v)) == 0, v

def compare(v, target):
    assert len(v) == len(target)
    for l,r in zip(v, target):
        zero(l-r)

t,phi,XX,XY,YY=s.symbols('t phi XX XY YY',real=True)
L=XX*s.cos(phi)**2+2*XY*s.cos(phi)*s.sin(phi)+YY*s.sin(phi)**2
zero(L.subs(s.sin(phi)**2, 1-s.cos(phi)**2)-s.expand_trig(
    (XX+YY)/2+(XX-YY)*s.cos(2*phi)/2+XY*s.sin(2*phi)))
lo,mid,hi=-s.cos(t),s.cos(s.pi/3+t),s.cos(s.pi/3-t)
for q in [lo+mid+hi,mid+s.cos(t-2*s.pi/3),hi+s.cos(t+2*s.pi/3),
          mid-lo-s.sqrt(3)*s.cos(t+s.pi/6),
          hi-mid-s.sqrt(3)*s.sin(t)]:
    zero(s.expand_trig(q))
assert mid.subs(t,0)==hi.subs(t,0)==s.Rational(1,2)
assert mid.subs(t,s.pi/3)==lo.subs(t,s.pi/3)
assert 2*s.pi/3<s.pi
print("PASS quadratic load, ordered three-direction input, shared middle/maximum boundary")

x,y,M=s.symbols("x y M",positive=True)
A=2/x+y*x**2
C=(A-y-1-x)/9
S=x**3*y
a=1-M/x
m=M*(2+M)
q=2*a-1+S*a*(1-a*a)
w=(1+M)*(1+x-y*m)-1
z=(A-y*w*w-4*C*m*m)*w-1-M
rp1=(1,q,x)
r0=(1,x-M,1)
rm1=(x,1,1)
rm2=(1,1+M,x)
rm3=(1,w,1)
rm4=(x+C*m*(6-m),z,1-C*m*(6+m))
f0=(2,-1,-1)
fm1=(1,1,-2)
fm2=(-1,2,-1)
fm3=(-2,1-m,1+m)
def gap(f):
    return tuple(f[j]-f[(j+1)%3] for j in range(3))
def field(f,r,fother):
    flow=[v**2*d for v,d in zip(r,gap(f))]
    return tuple(2*f[j]-s.Rational(1,3)*(flow[j]-flow[j-1])-fother[j] for j in range(3))
def bridge(f,r,rother):
    return tuple((A-y*R**2-C*G**2)*R-O for R,G,O in zip(r,gap(f),rother))

compare(field(fm1,rm1,f0),fm2)
compare(field(fm2,rm2,fm1),fm3)
compare(bridge(f0,r0,rm1),rp1)
compare(bridge(fm1,rm1,r0),rm2)
compare(bridge(fm2,rm2,rm1),rm3)
compare(bridge(fm3,rm3,rm2),rm4)
zero(q-1-(1-a)*(S*a*(1+a)-2))
assert s.Rational(3,2)*s.Rational(3,4)*s.Rational(7,4)<2
print("PASS paired signature, two field centers and four bridge centers including cut -4")

Y=(x+2)/(x*(1+x))
P=x**3+2*x**2-x-1
zero(9*C-(1-x*x)*(Y-y))
zero((x**3*Y-1)*(x+1)-P)
assert P.subs(x,s.Rational(4,5))<0
zero(2-3/x+1/x**3-(x-1)**2*(2*x+1)/x**3)
zero(s.Rational(3,2)-x**3*Y-(1-x)*(2*x**2+6*x+3)/(2*(x+1)))
H=2*y-1-x
rho=2*(S-1)/x
k=H+y*M*(3+M)
zero(x-rho.subs(y,Y)-(1-x)*(x*x+4*x+2)/(x*(x+1)))
zero(H-rho-(2*y*(1-x*x)+(1-x)*(x+2)/x))
zero(1-(rho*H).subs(y,Y)-(1-x)**2*(x+2)*(2*x**3+8*x*x+11*x+4)/(x*x*(x+1)**2))
zero(s.Rational(10,3)-k.subs({y:Y,M:x/4})-(5*x-4)*(9*x*x+50*x+48)/(48*x*(x+1)))
zero(x-w-M*k)
zero(z-1-M*(rho*k-1)+y*M**2*k*k*(3*x-M*k)+4*C*m*m*w)
zero(s.diff(t*t*(3*x-M*t),t)-3*t*(2*x-M*t))
zero(rho*(k-H)-rho*y*M*(3+M))
assert s.Rational(1,3)-s.Rational(4,270)-s.Rational(1,4)>0
assert s.Rational(9,16)*(6+s.Rational(9,16))<9
print("PASS branch inequalities, factorized contraction and exact middle-entry expansion")

# A reference transition compares equal current strong values.
theta=s.symbols("theta",real=True)
zero(s.expand_trig(s.cos(theta)-s.cos(theta+2*s.pi/3)-s.sqrt(3)*s.sin(theta+s.pi/3)))
# Fixed edge at indices -1,0,1 versus 2,3,4. Q is the returned amplitude.
Q=s.symbols("Q",real=True)
P=Q**2-1
fp1=(1,-2,1)
fp2=(-1,-1+P,2-P)
rp2=(x,Q*(1+x-y*P)-x*a,1)
compare(field(f0,r0,fm1),fp1)
compare(field(fp1,(1,Q,x),f0),fp2)
compare(bridge(fp1,(1,Q,x),r0),rp2)
zero(bridge(fp2,rp2,(1,Q,x))[2]-(1+C*P*(6-P)))
assert (1+1/s.sqrt(3))**2-1<s.Rational(3,2)
assert 1-7*s.Rational(1,45)>0
fp2c=(-1,-1,2)
rp2c=(x,1+M,1)
fp3c=(-2,1+m,1-m)
compare([s.sympify(v).subs(Q,1) for v in rp2],rp2c)
compare(field(fp2c,rp2c,fp1),fp3c)
rp3c=bridge(fp2c,rp2c,(1,1,x))
zero(rp3c[2]-1)
zero(bridge(fp3c,rp3c,rp2c)[2]-x-C*m*(6-m))
print("PASS strong-input sinusoid, repeated directed input, first and delayed contradictions")
compare((rm3[2],rm2[2],rm1[2]),(r0[2],rp1[2],rp2[2]))
compare((rm3[2],rm2[2],rm1[2],r0[2]),(r0[2],rp1[2],rp2c[2],rp3c[2]))
for first,second,v,r0val in [(fm1,fp2,P,1),(f0,fp3c,m,x)]:
    delta=-C*(gap(second)[2]**2-gap(first)[2]**2)
    zero(delta-C*v*(6-v))
    B=s.symbols('B',real=True)
    zero((r0val+B)**2-r0val**2-B*(2*r0val+B))
print("PASS matched three- and four-amplitude histories and local squared-gap contrast")
