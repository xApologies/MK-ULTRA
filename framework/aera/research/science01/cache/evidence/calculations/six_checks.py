"""New examples in the expanded review, audit p. 3 of 4.
Python 3.9+ standard library. Run python -B six_checks.py > six_checks.json.
Inputs are transcribed from the specified frozen r19 captions. No network or source code required.
"""
from fractions import Fraction as F
from math import cos, cosh, exp, fsum, log, pi, sqrt, tanh
from statistics import NormalDist
import json

def check(condition,message):
    if not condition:
        raise ArithmeticError(message)

def near(x,y,tol):
    check(abs(x-y) <= tol, f"Expected {y} within {tol}, got {x}")

def root(f,left,right,n=120):
    """Bisection on a signed bracket. Accept either sign orientation."""
    check(f(left)*f(right) < 0,"No sign change")
    for _ in range(n):
        center = (left+right)/2
        val = f(center)
        if val == 0 or center in (left,right):
            return center
        if f(left)*val>0:
            left = center
        else:
            right = center
    return (left+right)/2

def fixed_point():
    rho = 0.35
    def step(q,m=.2):
        return m + rho*tanh(q)
    solve=lambda m:root(lambda q:step(q,m)-q,-1.,1.)
    x=solve(.2)
    near(x,.302882,5e-7)
    sensitivity=1/(1-rho/cosh(x)**2)
    near(sensitivity,1.4701,5e-5)
    h=1e-5
    numerical=(solve(.2+h)-solve(.2-h))/(2*h)
    near(sensitivity,numerical,1e-9)
    q=-.8
    first=abs(step(q)-q)
    last=24
    for j in range(last+1):
        err=abs(q-x)
        bound1=rho**j*first/(1-rho)
        bound2=abs(step(q)-q)/(1-rho)
        check(err <= min(bound1,bound2)+2e-15,"Bound (1.177)")
        if j!=last:
            q=step(q)
    return dict(point=x,derivative=sensitivity,finite_difference=numerical,
                final_step=last,iterate=q,abs_error=err,geometric=bound1,residual=bound2)

def response_power():
    sig=.25
    shape=[exp(-((t-.5)/.2)**2)*cos(24*pi*t) for t in (j/256 for j in range(256))]
    norm=sqrt(fsum(u*u for u in shape))
    a=3*sig/norm
    shifted=fsum(a*u*u for u in shape)/(sig*norm)
    near(shifted,3,1e-14)
    normal=NormalDist()
    z=normal.inv_cdf(.99)
    printed=2.326347874
    near(z,printed,.5e-9)
    size=normal.cdf(-printed)
    near(size,.01,2e-11)
    power=normal.cdf(shifted-printed)
    near(power,.7497,5e-5)
    return dict(template_norm=norm,amplitude=a,alternative_mean=shifted,
                exact_quantile_numerical=z,printed_threshold=printed,
                size_printed_threshold=size,power_printed_threshold=power)

def elastic():
    f=lambda x:(x-1)**2/x**3
    g=lambda x:f(x)-.005
    subdomain=root(g,.5,1.)
    low,high=root(g,1.,3.),root(g,3.,200.)
    for found,want in zip((low,high,.01*high), (1.079284627313,197.984744623037,1.979847446230)):
        near(found,want,5e-13)
    a_spacing=.01*160
    check(subdomain<1<low<100<high and f(100)>.005,"Branches")
    check(1<a_spacing<.01*high,"First endpoint")
    return dict(excluded_root=subdomain,entry=low,late=high,f_today=f(100),
                density_crossing=.01*high,first_endpoint=min(a_spacing,.01*high))

def cosmology():
    E=lambda a:sqrt(.00009/a**4+.31/a**3+.68991)
    g=lambda a:1/(a*E(a))
    end=2.4
    def simpson(n):
        h=(end-1)/n
        return (g(1)+g(end)+fsum((4 if j%2 else 2)*g(1+j*h) for j in range(1,n)))*h/3
    a,b=simpson(2048),simpson(4096)
    near(E(1),1.,1e-15)
    near(E(end),.844000877,5e-10)
    near(a,b,5e-14)
    near(b,.982526008,5e-10)
    upper=log(end)/E(end)
    near(upper,1.037284155,5e-10)
    check(b<upper,"Time bound")
    return dict(final_rate_in_H0=E(end),time_in_units_of_inverse_H0=b,simpson_refinement_delta=abs(b-a),upper=upper)

def spectrum():
    native=[0,1,2,3]
    tr=[m+F(m**2,4) for m in native]
    # Multiplicities apply to the eigenvalues. The mode weights already sum over each eigenspace.
    weights=[F(q,9) for q in (1,2,1,5)]
    norm=sum(w*a*a for w,a in zip(weights,tr))
    check(sum(weights)==1 and norm==F(2399,144),"Norm identity")
    u=[1,1j,1,1j,2,-1]
    direct=fsum(abs(complex(c)*float(tr[j])/3)**2 for c,j in zip(u,(0,1,1,2,3,3)))
    near(direct,float(norm),1e-14)
    near(direct,16.6597222,5e-8)
    return dict(eigenvalues=[str(y) for y in tr],weights=[str(y)for y in weights],squared_norm_exact=str(norm),squared_norm_direct=direct)

def density_derivative():
    x,y=.7,-.4
    a,b=.8,.55
    dx,dy=.6,-.2
    da,db=-.15,.35
    # Differentiate each of the three dependencies independently.
    velocity=a*exp(.8*x)*da+b*(1+.6*x*x)*db
    metric=.5*dx*(a*a*.8*exp(.8*x)+b*b*1.2*x)
    potential=(1.1*x+.1*y)*dx+(.1*x+.7*y)*dy
    full=fsum([velocity,metric,potential])
    def evaluate(v,k,u):
        A,B=a+v*da,b+v*db
        X=x+k*dx
        P,Q=x+u*dx,y+u*dy
        return .5*fsum([A*A*exp(.8*X),B*B*(1+.6*X*X),1.1*P*P,.2*P*Q,.7*Q*Q])
    def diff(V,K,U,h=2e-4):
        f=lambda t:evaluate(V*t,K*t,U*t)
        return fsum([f(-2*h),-8*f(-h),8*f(h),-f(2*h)])/(12*h)
    control=[diff(1,0,0),diff(0,1,0),diff(0,0,1),diff(1,1,1)]
    analytic=[velocity,metric,potential,full]
    for val,want,num in zip(analytic,[.0390142999645,.345133296045,.48,.864147596010],control):
        near(val,want,5.01e-13)
        near(val,num,5e-11)
    near(velocity+potential,diff(1,0,1),5e-11)
    return dict(velocity=velocity,kinetic_metric=metric,potential=potential,
                complete=full,control_five_point_v_k_u_all=control,frozen_metric=velocity+potential)

if __name__=="__main__":
    print(json.dumps({
        "reader_sha256":"2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34",
        "scope":"Printed examples with specified inputs, no measured observables.",
        "p112_Fig1.20":fixed_point(),"p719_Fig7.28":response_power(),
        "p730_Fig8.6":elastic(),"p736_Fig8.10":cosmology(),
        "p612_Fig5.5":spectrum(),"p704_Fig7.15":density_derivative()},
        ensure_ascii=False,allow_nan=False,indent=2))

