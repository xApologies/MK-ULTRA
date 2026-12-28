#!/usr/bin/env python3
"""ER81 | Exact conditional checks, Python 3.10+ standard library.
No options: run finite controls. --example NAME writes a JSON example.
--case FILE reads exact Gram data, integers or rational strings only.
gram = inner products of anchor contrast templates, paired = inner
products of the templates with the signed target field, squared_norm =
the squared norm of the same target. For ER78 order the pairs are 0->12,
2->14, 4->16. The basis and signed carrier must be common to all records.
For templates K_b-K_a the output coordinates are anchor changes.
For rotated baseline differences the output coordinates are fractions of
the common nonzero baseline weight. No choice of field scale is made.
Optional "transfers" = independent signed continuity record J in exactly
the template order. The common-factor check tests F = factor * sum(J_i D_i)
on these fields alone. With rotated reference templates the factor is
in fractions of the reference weight per continuity unit. Zero target
and invisible input do not determine the factor.
Finite samples establish equality only on the tested sample space.
"""
import argparse,json
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations

def require(t,msg):
    if not t: raise ValueError(msg)
def parse(x):
    require(type(x) in (int,str,F),'expected integer or rational string')
    return F(x)
def vec(v,n):
    require(type(v)==list and len(v)==n,'vector length')
    return list(map(parse,v))
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def scale(q,v):return [q*x for x in v]
def add(v,w):return [a+b for a,b in zip(v,w,strict=True)]
def sub(v,w):return add(v,scale(-1,w))
def eye(n):return [[F(i==j) for j in range(n)]for i in range(n)]
def rref(A,n):
    rows=[list(map(F,row)) for row in A]
    piv=[]
    for j in range(n):
        k=len(piv)
        m=next((u for u in range(k,len(rows)) if rows[u][j]),None)
        if m is None:continue
        rows[m],rows[k]=rows[k],rows[m]
        rows[k]=scale(1/rows[k][j],rows[k])
        for i,row in enumerate(rows):
            if i!=k and row[j]:rows[i]=sub(row,scale(row[j],rows[k]))
        piv.append(j)
    return rows,piv
def null(A,n):
    R,p=rref(A,n);out=[]
    for j in range(n):
        if j in p:continue
        v=eye(n)[j]
        for i,k in enumerate(p):v[k]=-R[i][j]
        out.append(v)
    return out
def psd(G):
    if G!=list(map(list,zip(*G))):return False
    while G:
        q=G[0][0];u=G[0][1:]
        if q<0 or (not q and any(u)):return False
        G=[sub(x[1:],scale(F(x[0],q),u)) if q else x[1:] for x in G[1:]]
    return True
def recover(d):
    require(type(d)==dict,'expected a JSON object')
    raw=d['gram']
    require(type(raw)==list and raw,'nonempty Gram matrix required')
    n=len(raw)
    G=[vec(row,n)for row in raw];b=vec(d['paired'],n)
    f2=parse(d['squared_norm'])
    A=[r+[z]for r,z in zip(G,b,strict=True)]
    require(psd(A+[b+[f2]]),'inconsistent inner products')
    rows,p=rref(A,n)
    x=[F(0)]*n
    for i,k in enumerate(p):x[k]=rows[i][-1]
    require([dot(row,x)for row in G]==b,'inconsistent Gram system')
    rem=f2-dot(x,b);require(rem>=0,'negative squared residual')
    ker=null(G,n)
    ans={'rank':len(p),'squared_residual':rem,'nullspace':ker,
         'scope':'Exact on supplied inner products. Verify sign, units, field completeness and physical mapping separately.'}
    if 'transfers' in d:
        J=vec(d['transfers'],n)
        s2=dot(J,[dot(row,J) for row in G]);p=dot(J,b)
        if s2:
            r=f2-p*p/s2
            require(r>=0,'invalid scale residual')
            test={'status':'incompatible','squared_residual':r} if r else {
                'status':'unique_on_this_record','factor':p/s2,'squared_residual':r}
        else:
            test={'status':'incompatible' if f2 else 'undetermined','squared_residual':f2}
        ans['common_factor']=test
    if rem:
        ans.update(status='outside_span')
    elif ker:
        ans.update(status='nonunique',fixed_coordinates=[None if any(v[j]for v in ker)
                                                            else x[j] for j in range(n)])
    else:ans.update(status='unique',coordinates=x)
    return ans
def record(G,q,extra=0):
    b=[dot(g,q)for g in G]
    return dict(gram=G,paired=b,squared_norm=dot(q,b)+extra)
def fixture(name):
    # Unit-mass sphere measure, affine K=1+t or quadratic K=4t^2.
    v=F(1,2) if name=='dipole' else F(8,3)
    G=[scale(v,r) for r in eye(3)]
    if name=='antipodal':G[2][2]=F(0)
    data=record(G,[F(1,3),F(-2,5),F(1,7)],int(name=='outside'))
    data['transfers']=[35,-42,15]
    return data

base=[(i,(i+1)%9)for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
contacts=[(12,0),(14,2),(16,4),(15,1)]
def graph(mask):
    return base+[(i+12,j+12)for i,j in base]+[p for i,p in enumerate(contacts)if mask>>i&1]
def gain_test(mask):
    E=graph(mask);n=len(E)
    B=[[F(int(i==b)-int(i==a)) for a,b in E]for i in range(24)]
    Z=null(B,n)
    constraints=[]
    for z in Z:
        require(all(dot(z,row)==0 for row in B),'invalid cycle')
        constraints.extend([[a*b for a,b in zip(z,row)]for row in B if any(a*b for a,b in zip(z,row))])
    require(all(sum(row)==0 for row in constraints),'common gain failed')
    return len(Z),len(null(constraints,n))
def graph_checks():
    table=[(8,2),(8,3),(9,1),(10,1),(11,1)]
    for m in range(16):
        require(gain_test(m)==table[m.bit_count()],'cycle gain counts')
    print('16 contact masks passed. Cycle and gain dimensions:',table)
    # 11 independent sign holonomies after a spanning tree is fixed.
    good=0
    for sig in product((-1,1),repeat=11):
        good+=len(null([[s-1]for s in sig],1))
    require(good==1,'sign holonomy')
    for size in [3,4]:
        rows=[]
        for axis in (0,1):
            for j in range(3):
                if j!=axis:rows.append(scale(-2,eye(size)[j]))
        require(len(null(rows,size))==size-3,'invariant scalar count')
    print('2048 sign patterns checked. Only the all-positive loop pattern preserves a nonzero signed linear scalar.')
def kernel_checks():
    for name,status in [('dipole','unique'),('quadratic','unique'),('antipodal','nonunique'),('outside','outside_span')]:
        a=recover(fixture(name))
        require(a['status']==status,'template recovery')
        if status=='unique':require(a['coordinates']==[F(1,3),F(-2,5),F(1,7)],'weights')
        if status=='nonunique':require(a['fixed_coordinates']==[F(1,3),F(-2,5),None],'partial recovery')
        if status=='outside_span':require(a['squared_residual']==1 and 'coordinates' not in a,'residual')
    d=fixture('quadratic')
    for orient in (1,-1):
        t=recover({**d,'transfers':scale(orient,d['transfers'])})['common_factor']
        require(t['factor']==F(orient,105),'signed factor')
    for js in [[35,42,15],[0,0,0]]:
        require(recover({**d,'transfers':js})['common_factor']['status']=='incompatible','bad transfer record')
    d=fixture('antipodal')
    d.update(paired=[0,0,0],squared_norm=0,transfers=[0,0,2])
    require(recover(d)['common_factor']['status']=='undetermined','invisible source')
    d['transfers']=[1,0,0]
    require(recover(d)['common_factor']['factor']==0,'true zero')
    print('Six common conversion controls passed, including reversed sign, true zero and invisible source.')
    # Same field for different normalized kernels, including sign reversal.
    count=0
    for x,y in product((F(i,6)for i in range(-6,7)),repeat=2):
        if x*x+y*y>1:continue
        for slope,weight in [(F(1,2),2),(F(1,4),4),(F(-1,2),-2)]:
            require(weight*((1+slope*x)-(1+slope*y))==x-y,'kernel ambiguity')
            count+=1
    print(count,'kernel ambiguity identities and four full-field Gram controls passed.')
    # Rotated reference template = M times the raw template.
    count=0
    raw=[F(1,5),F(-2,3),F(7,4)]
    for M,gain in product((F(-2),F(1,3),F(5)),(F(-1),F(1,6),F(7,4))):
        for name in ('dipole','quadratic'):
            G=[scale((M*gain)**2,row)for row in fixture(name)['gram']]
            b=[M*gain*gain*dot(row,raw) for row in fixture(name)['gram']]
            sol=recover(dict(gram=G,paired=b,squared_norm=dot(raw,b)/M))
            require(scale(M,sol['coordinates'])==raw,'signed baseline calibration')
            count+=1
    print(count,'rotated baseline controls passed.')
def zonal(n,t):
    if n==0:return F(1)
    a,b=F(1),2*t
    for k in range(2,n+1):a,b=b,2*t*b-a
    return F(b,n+1)
points=[[1,1,0,0],[1,-1,0,0],[0,1,1,0],[0,1,-1,0],[1,0,1,0],[-1,0,1,0]]
def harmonic(n,pole=False):
    G=[[zonal(n,F(dot(a,b),2))for b in points]for a in points]
    if pole:
        for r in G:r.append(zonal(n,0))
        G.append([zonal(n,0)]*6+[F(1)])
    require(psd(G),'zonal Gram')
    return G
def calibration_checks():
    for n in [1,2]:
        for pole in [False,True]:
            S=harmonic(n,pole);K=null(S,len(S))
            require(len(S)-len(K)==(3+int(pole) if n==1 else 6),'degree rank')
            require(all(sum(v)==0 for v in K)==(n==2 and not pole),'total rank')
    Z=harmonic(2,True)
    require(all(dot(z,[1]*6+[2])==0 for z in Z),'seven-center obstruction')
    # Recover coefficients from inner products then use their sum to cancel kernel scale.
    S=harmonic(2)
    q=[1,2,1,3,2,4];dq=[1,-1,-2,2,3,-3]
    for beta in [F(1,7),F(3),F(-1,5)]:
        r=recover(record(S,scale(beta,q)))['coordinates']
        z=recover(record(S,scale(beta,dq)))['coordinates']
        require(scale(F(sum(q),sum(r)),z)==dq,'one degree')
    print('Full S3 degree-one and degree-two controls, seven-center ambiguity and calibration passed.')
def cross(u,v):
    return [u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3] for i in range(3)]
def hopf(x,i,eps):
    r=x[:3];w=x[3];e=eye(3)[i]
    return add(scale(w,e),scale(eps,cross(e,r)))+[-r[i]]
def vector_tests():
    X=eye(4)+[[F(i,2)for i in z]for z in product((-1,1),repeat=4)]
    count=0
    for x in X:
        for eps in (-1,1):
            for i in range(3):
                v=hopf(x,i,eps)
                require(dot(x,v)==0 and dot(v,v)==1 and hopf(v,i,eps)==scale(-1,x),'Hopf')
                for c,s in [(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5))]:
                    # Oriented great circle with starting point x, sampled at y.
                    p=add(scale(c,x),scale(s,v));dp=hopf(p,i,eps)
                    for y in X:
                        require(dot(hopf(y,i,eps),p)==-dot(y,dp),'kernel advection sign')
                        count+=1
    print(count,'Hopf transport dot-product checks passed.')
    for eps in (-1,1):
        dims=[]
        for mode in ('aligned','path','quadratic'):
            rows=[]
            for x in X:
                for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
                    V=[hopf(x,a,eps)for a in range(3)]
                    require(sub(hopf(V[i],j,eps),hopf(V[j],i,eps))==scale(-2*eps,V[k]),'bracket')
                    def value(t):
                        a,b=(t+1)%3,(t+2)%3
                        if mode=='quadratic':return x[a]*x[b]
                        return x[t] if mode=='aligned' else x[b]
                    def der(t,v):
                        a,b=(t+1)%3,(t+2)%3
                        if mode=='quadratic':return v[a]*x[b]+x[a]*v[b]
                        return v[t] if mode=='aligned' else v[b]
                    u=[F(0)]*3;u[j]=der(j,V[i]);u[i]=-der(i,V[j]);u[k]=2*eps*value(k)
                    rows.append(u)
            dims.append(len(null(rows,3)))
            if mode=='aligned':require(all(sum(row)==0 for row in rows),'aligned')
        require(dims==[1,0,0],'shared scalar')
        print('Handedness',eps,'shared-scalar coefficient dimensions (aligned, path, quadratic):',dims)
def run():
    graph_checks();kernel_checks();calibration_checks();vector_tests()
    print('PASS. Exact finite identities only. No native drift, anchor assignment or TT prediction.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    opt=p.add_mutually_exclusive_group()
    opt.add_argument('--example',choices=['dipole','quadratic','antipodal','outside'])
    opt.add_argument('--case',type=Path)
    args=p.parse_args()
    if args.example:print(json.dumps(fixture(args.example),indent=2,default=str))
    elif args.case:print(json.dumps(recover(json.loads(args.case.read_bytes())),indent=2,default=str))
    else:run()
