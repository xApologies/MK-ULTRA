#!/usr/bin/env python3
"""ER80 | Conditional transfer, amplitude and frame tests. Python 3.10+, standard library.

Run with no options for exact tests. --example dipole|quadratic|mixed|constant
emits a diagnostic JSON case. --case FILE checks it or your own data.
"point_gram" = normalized S3 dot products in endpoint order 12,0,14,2,16,4.
"degrees" = nonzero full S3 degrees of the common kernel, including degree 0
for normalization when complete. "complete" means no degrees omitted.
Use integers or rational strings. Results are conditional on transfer of
anchor weight, fixed addresses, fixed round operator and nonzero conversion.
No calibration, source identification, physical permission or radiation test.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse, json

def check(v, msg):
    if not v: raise ValueError(msg)
def val(x):
    check(type(x) in (str,int,Q),'use rational strings or integers')
    return Q(x)
def dot(x,y): return sum(a*b for a,b in zip(x,y,strict=True))
def add(x,y): return [a+b for a,b in zip(x,y,strict=True)]
def times(a,x): return [a*b for b in x]
def sub(x,y): return add(x,times(-1,y))
def unit(n,i): return [Q(i==j) for j in range(n)]
def mat(n,fn): return [[fn(i,j) for j in range(n)] for i in range(n)]
def gram(rows): return [[dot(x,y) for y in rows] for x in rows]
def is_psd(H):
    if H!=list(map(list,zip(*H))): return False
    while H:
        q=H[0][0]
        if q<0 or (q==0 and any(H[0])):return False
        row=H[0][1:]
        H=[sub(r[1:],times(Q(r[0],q),row)) if q else r[1:] for r in H[1:]]
    return True
def rank(H):
    r={}
    for row in H:
        z=list(row)
        for i in range(len(z)):
            if not z[i]:continue
            if i in r: z=sub(z,times(z[i],r[i]))
            else:
                r[i]=times(Q(1,z[i]),z)
                break
    return len(r)
def zonal(n,t):
    p,q=Q(1),2*t
    if n==0:return p
    for j in range(2,n+1):p,q=q,2*t*q-p
    return Q(q,n+1)
def diff_gram(H,n):
    S=mat(6,lambda i,j:zonal(n,H[i][j]))
    return mat(3,lambda i,j:sum((-1)**(u+v)*S[2*i+u][2*j+v]
                                  for u,v in product(range(2),repeat=2)))
def analyze(data):
    H=data['point_gram']
    check(type(H)==list and len(H)==6 and all(type(r)==list and len(r)==6 for r in H),'6 x 6 required')
    H=[[val(x) for x in r]for r in H]
    check(all(H[i][i]==1 for i in range(6)) and is_psd(H) and rank(H)<=4,'invalid round positions')
    ns=data['degrees'];full=data.get('complete',False)
    check(type(full)==bool and type(ns)==list and ns and all(type(n)==int and n>=0 for n in ns)
          and len(set(ns))==len(ns),'distinct nonnegative degrees and Boolean complete required')
    check(not full or 0 in ns,'normalized kernel needs its constant component')
    total=mat(3,lambda i,j:Q(0));rs={}
    for n in ns:
        P=diff_gram(H,n);check(is_psd(P),'Gram positivity')
        rs[n]=rank(P)
        total=[add(a,b)for a,b in zip(total,P)]
    r=rank(total);out=[]
    for i in range(3):
        v=H[2*i][2*i+1];seen=total[i][i]>0
        if v==1:status='same address, no amplitude difference'
        elif abs(v)<1 and any(n>0 for n in ns):status='nonzero, distinct internal gauge class'
        elif full:status='nonzero, distinct internal gauge class' if seen else 'no amplitude difference'
        elif seen:status='nonzero, check exceptional gauge profile'
        else:status='unresolved with listed degrees'
        out.append(status)
    separate_axes=all(abs(H[i][j])<1 for i in range(6)for j in range(i))
    return dict(rank_or_lower_bound=r,rank_exact=full or r==3,rank_by_degree=rs,
        all_three_separate_up_to_gauge=True if r==3 and (full or separate_axes)
                                      else False if r<3 and full else None,
        per_pair_in_0_2_4_order=out,support_gram_only=total,
        scope='Conditional round test only. No assertion of anchor transfer, registered addresses or TT output.')
def fixture(name):
    pts=[[1,1,0],[1,-1,0],[0,1,1],[0,1,-1],[1,0,1],[-1,0,1]]
    if name=='mixed':pts[5]=times(-1,pts[4])
    H=gram(pts)
    return dict(point_gram=mat(6,lambda i,j:Q(H[i][j],2)),complete=True,
                degrees={'dipole':[0,1],'constant':[0],'quadratic':[0,2],'mixed':[0,2]}[name])

def chirality():
    # Fixed orientation choices. Positive inventories mirrored about their mean.
    count=0
    for signs in product((-1,1),repeat=3):
        for cos in product((-1,0,1),repeat=3):
            for threshold in (Q(0),Q(1,2),Q(1),Q(3)):
                def step(C):
                    stress=[Q(0)]*3;curr=[]
                    for i in range(3):
                        j=(i+1)%3; a=Q(1+signs[i]*signs[j]*cos[i],2)
                        f=a*(C[j]-C[i]);curr.append(f)
                        stress[i]+=abs(f);stress[j]+=abs(f)
                    return curr,stress,[s*(-1)**(t>threshold)for s,t in zip(signs,stress)]
                c=[Q(1),Q(3),Q(5)]; a=step(c);b=step([6-x for x in c])
                check(a[0]==times(-1,b[0]) and a[1:]==b[1:],'sign and stress')
                count+=1
    print(count,'mirrored chirality controls passed.')
def paths():
    # Incoming minus outgoing on the 24 ER45 sites. All contacts are tested
    # separately, including the fourth graph contact as a routing control.
    first=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    links=first+[(i+12,j+12)for i,j in first]+[(0,12),(2,14),(4,16),(1,15)]
    count=0
    for a,b in links:
        for mid in range(24):
            x=[Q((i-13)**3,7)for i in range(24)]
            def end(i,j):return sub(unit(24,j),unit(24,i))
            J=add(end(a,mid),end(mid,b))
            check(J==end(a,b) and dot(J,x)==x[b]-x[a] and not any(add(J,end(b,a))),'route')
            count+=1
    print(count,'endpoint and return identities passed (algebraic routes only).')
def smooth():
    # Evaluate infinitesimal transport of zonal profiles by skew rotations.
    count=0
    e=[unit(4,i) for i in range(4)]
    for p in e:
        for v in e:
            if dot(p,v): continue
            for x in e+[[Q(s,2)for s in signs]for signs in product((-1,1),repeat=4)]:
                Z=sub(times(dot(x,p),v),times(dot(x,v),p))
                check(dot(Z,x)==0 and dot(Z,p)==-dot(x,v),'skew transport')
                for n in range(1,5):
                    deriv=n*dot(x,p)**(n-1)
                    check(deriv*(dot(v,x)+dot(Z,p))==0,'transported kernel')
                    count+=1
    print(count,'pointwise kernel transport tests passed.')
def cross(x,y):
    return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3]for i in range(3)]
def qm(x,y):
    a,u=x[0],x[1:];b,v=y[0],y[1:]
    return [a*b-dot(u,v)]+add(add(times(a,v),times(b,u)),cross(u,v))
def gauges():
    # At a unit S3 point choose H, grad H. Use the unnormalized quaternion
    # h=(sqrt(1+H^2), -grad H); its norm is constant on each height field.
    count=0
    for t in [Q(i,6) for i in range(-5,6)]:
        z=2*t/(1-t*t); W=(1+t*t)/(1-t*t); d=z/W
        for g in product((-1,0,1),repeat=3):
            g=list(g); k=(1-d)/2; l=(1+d)/2
            h=[W]+times(-1,g)
            check(dot(h,h)==1+z*z+dot(g,g),'normalization')
            for i in range(3):
                X=unit(3,i); xi=[Q(0)]+X
                # D_X V = nabla_X V - X cross V in left components.
                dh=[d*g[i]]+add(times(z,X),cross(X,g))
                check(dot(h,dh)==0 and dh==sub(times(l,qm(h,xi)),times(k,qm(xi,h))),'gauge PDE')
                count+=1
    print(count,'quaternion derivative identities passed.')
def curvature():
    count=0
    for t in range(-4,7):
        k=Q(t,4)
        for w in product(range(-1,2),repeat=3):
            def B(x,u):
                return [add(times(2*x*(x-1),unit(3,i)),cross(unit(3,i),u))for i in range(3)]
            P=B(k,w);D=B(1-k,times(-1,w))
            check(gram(P)==gram(D),'complementary Gram')
            for j in range(3):
                u=unit(3,j)
                a=gram(B(k,add(w,u)));b=gram(B(k,sub(w,u)))
                # Cross response of the Gram when the value of k at the sample is held fixed.
                X=mat(3,lambda i,j:Q(a[i][j]-b[i][j],2))
                tr=sum(X[i][i]for i in range(3))
                norm=sum((X[i][j]-(tr/3 if i==j else 0))**2 for i,j in product(range(3),repeat=2))
                check(norm==2*dot(w,w)*dot(u,u)+Q(2,3)*dot(w,u)**2,'signed moment')
                count+=1
    print(count,'complement and signed moment checks passed.')
def spectral():
    for name,r in [('constant',0),('mixed',2),('dipole',3),('quadratic',3)]:
        d=analyze(fixture(name));check(d['rank_or_lower_bound']==r,'fixture rank')
        if r==3:
            scale=Q(2) if name=='dipole' else Q(8,3)
            check(d['support_gram_only']==mat(3,lambda i,j:scale*(i==j)),'reference Gram')
        print(name,'amplitude rank',r)
    for n in range(33):
        check(zonal(n,Q(1))==1 and zonal(n,Q(-1))==(-1)**n,'zonal parity')
    for m2,n in product((0,1,4),(1,2,3,4)):
        x=Q(3,5); t=zonal(n,x)
        q=2*(1-t)
        check(q>0 and q/(n*(n+2)+m2)>0,'signed response')
    print('Zonal endpoint and resolvent signs passed.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    options=p.add_mutually_exclusive_group()
    options.add_argument('--example',choices=['dipole','quadratic','mixed','constant'])
    options.add_argument('--case',type=Path)
    args=p.parse_args()
    if args.example: print(json.dumps(fixture(args.example),default=str,indent=2))
    elif args.case:print(json.dumps(analyze(json.loads(args.case.read_bytes())),default=str,indent=2))
    else:
        chirality();paths();smooth();gauges();curvature();spectral()
        print('PASS. Exact finite checks, conditional mathematics. No physical source assignment.')
