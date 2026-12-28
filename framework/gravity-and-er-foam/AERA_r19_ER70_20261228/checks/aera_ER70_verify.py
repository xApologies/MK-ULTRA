#!/usr/bin/env python3
"""aera ER70 | Conditional shape derivatives in an incoming orthonormal triad.

No arguments: finite controls. --example NAME prints a JSON record. --case FILE
reads one. Integers and quoted fractions only. 'readings' are HelLoad on axes
1,2,3, then on normalized bisectors 12,13,23. 'chir_gram' is the covariant
chirality derivative Gram matrix. 'strain' is one symmetric trial variation
of the incoming metric divided by two. 'volume' is the incoming cell weight.
'fiber_dim' bounds curvature Gram rank. A list of cells uses a common pair
of spatially constant but unknown positive sector coefficients. Return the
two unweighted work coefficients, not a combined physical pressure.
"""
from fractions import Fraction as F
from itertools import product, combinations
import argparse, json
from pathlib import Path

I = range(3)
pairs = list(combinations(I,2))


def require(test, msg):
    if not test:
        raise ValueError(msg)


def number(v):
    require(type(v) in (int,str,F),'Use integers or quoted rational numbers.')
    return F(v)


def matrix(g):
    return [[F(g(i,j)) for j in I] for i in I]


def ident(d):
    return matrix(lambda i,j: d if i==j else 0)


def swap(a):
    return matrix(lambda i,j:a[j][i])


def scale(a,s):
    return matrix(lambda i,j:a[i][j]*s)


def add(a,b,k=1):
    return matrix(lambda i,j:a[i][j]+k*b[i][j])


def dot(a,b):
    return sum((u*v for u,v in zip(a,b)),F(0))


def mul(a,b):
    bt=swap(b)
    return matrix(lambda i,j:dot(a[i],bt[j]))


def inner(a,b):
    return sum(dot(x,y) for x,y in zip(a,b))


def trace(a):
    return sum(a[i][i] for i in I)


def determinant(a):
    return sum(a[0][i]*(a[1][(i+1)%3]*a[2][(i+2)%3]-a[1][(i+2)%3]*a[2][(i+1)%3]) for i in I)


def symmetric(x):
    require(type(x)==list and len(x)==3 and all(type(t)==list and len(t)==3 for t in x),'Expected 3 by 3 matrix.')
    r=matrix(lambda i,j:number(x[i][j]))
    require(r==swap(r),'Nonsymmetric input.')
    return r


def gram_rank(a):
    m1=[a[i][i] for i in I]
    m2=[a[i][i]*a[j][j]-a[i][j]**2 for i,j in pairs]
    d=determinant(a)
    require(a==swap(a) and min(m1+m2+[d])>=0,'Gram matrix fails positive semidefiniteness.')
    return 3 if d else 2 if any(m2) else int(any(m1))


def read(M):
    return [M[i][i] for i in I]+[(M[i][i]+M[j][j])/F(2)+M[i][j] for i,j in pairs]


def invert(vals,dim):
    require(type(vals)==list and len(vals)==6,'Expected six ordered readings.')
    v=list(map(number,vals))
    Q=ident(0)
    for i in I:
        Q[i][i]=v[i]
    for r,(i,j) in zip(v[3:],pairs):
        Q[i][j]=Q[j][i]=r-(v[i]+v[j])/2
    U=trace(Q)/2
    G=add(ident(U),Q,-1)
    rank=gram_rank(G)
    require(type(dim)==int and dim>=1 and rank<=dim,'Curvature fiber dimension is inconsistent.')
    return U,Q,G,rank


def classify(a,b):
    if not a and not b: return 'zero'
    if min(a,b)>=0: return 'positive'
    if max(a,b)<=0: return 'negative'
    return 'depends on relative weights'


def analyze(data):
    require(type(data)==dict and set(data)=={'cells'} and type(data['cells'])==list and data['cells'],'Need cells only.')
    out=[]
    workF=workX=F(0)
    traceless=True
    for row in data['cells']:
        require(set(row)=={'volume','readings','fiber_dim','chir_gram','strain'},'Unexpected or missing inputs.')
        vol=number(row['volume'])
        require(vol>0,'Volume must be positive.')
        U,Q,G,rank=invert(row['readings'],row['fiber_dim'])
        P,H=map(symmetric,(row['chir_gram'],row['strain']))
        gram_rank(P)
        A=add(ident(U),G,-2)
        C=add(scale(P,2),ident(trace(P)),-1)
        x,y=vol*inner(A,H),vol*inner(C,H)
        workF+=x
        workX+=y
        traceless &= trace(H)==0
        out.append(dict(curvature_norm_sq=U,dual_gram_rank=rank,work_F=A,work_chir=C,
                        unit_work_F=scale(A,1/U) if U else None,
                        curvature_coefficient=x,chirality_coefficient=y,
                        potential_coefficient=-vol*trace(H)))
    return dict(cells=out,curvature_coefficient=workF,chirality_coefficient=workX,
                sign_if_both_weights_positive=classify(workF,workX) if traceless else 'potential term needs independent evidence',
                scope='fixed covariant forms and metric-independent potential; virtual response only')


def table(*d):
    return [[x if i==j else 0 for j in I] for i,x in enumerate(d)]


def example(name):
    d=dict(volume=1,readings=[1,1,0,1,'1/2','1/2'],fiber_dim=1,
           chir_gram=table(0,0,1),strain=table(1,0,-1))
    if name=='aligned': d['chir_gram']=table(1,0,0)
    if name=='flat': d.update(readings=[0]*6,chir_gram=table(0,0,0))
    if name=='round': d.update(readings=[4,3,3,'7/2','7/2',3],fiber_dim=3,chir_gram=table(1,0,0))
    if name=='dilation': d.update(strain=table(1,1,1))
    return dict(cells=[d])


def check_variation(B,P,H):
    # B columns are spatial Hodge duals, P columns are chirality one-forms.
    # Independent differentiation in the covariant basis:
    # quadratic two-form density = tr(B^T h B) / sqrt(det h)
    # one-form density = tr(P^T h^-1 P) sqrt(det h).
    # Compute exact coefficients of t in numerator and volume separately.
    G=mul(B,swap(B))
    Q=add(ident(trace(G)),G,-1)
    U,Q2,G2,r=invert(read(Q),3)
    assert Q2==Q and G==G2 and U==trace(G)
    Pgram=mul(P,swap(P))
    A=add(scale(Q,2),ident(U),-1)
    C=add(scale(Pgram,2),ident(trace(Pgram)),-1)
    # Calculate by explicitly transforming the covariant anti-symmetric forms.
    def form(col):
        x,y,z=col
        return [[0,z,-y],[-z,0,x],[y,-x,0]]
    Fs=[form(col) for col in swap(B)]
    dFinv=scale(H,-2)
    # Original squared norm = 1/2 sum <F, h^-1 F h^-1>
    diffF=sum(inner(T,add(mul(dFinv,T),mul(T,dFinv))) for T in Fs)/2
    diffP=inner(P,mul(dFinv,P))
    assert inner(A,H)==-(diffF+trace(H)*U)
    assert inner(C,H)==-(diffP+trace(H)*trace(Pgram))
    assert trace(A)==U and trace(C)==-trace(Pgram)
    if U:
        # Angular averages via fourth moments <v_i^4>=1/5 and <v_i^2 v_j^2>=1/15.
        m0=trace(Q)/3
        def second(i,j):
            vv=sum(Q[k][k]*F(3 if k==i else 1,15) for k in I) if i==j else 2*Q[i][j]/15
            return vv-(m0/3 if i==j else 0)
        assert add(ident(F(1,3)),scale(matrix(second),10/m0))==scale(A,1/U)
    else:
        assert A==ident(0)


def controls():
    if not __debug__: raise RuntimeError('Run without -O.')
    labels=['opposed','aligned','flat','round','dilation']
    ans=[analyze(example(k)) for k in labels]
    assert [(t['curvature_coefficient'],t['chirality_coefficient']) for t in ans]==[(2,-2),(2,2),(0,0),(2,2),(1,-1)]
    assert ans[2]['cells'][0]['unit_work_F'] is None
    assert ans[3]['cells'][0]['work_F']==table(3,1,1)
    assert [a['sign_if_both_weights_positive'] for a in ans[:4]]==['depends on relative weights','positive','zero','positive']
    print('Five local cases and the zero-load exception passed.')
    seen=0
    for x,y,z,k in product(range(-2,3),repeat=4):
        S=[[0,-z,y],[z,0,-x],[-y,x,0]]
        D=add(ident(k),S)
        G=mul(D,swap(D))
        w=[x,y,z]
        assert add(ident(trace(G)),G,-2)==matrix(lambda i,j:2*w[i]*w[j]+(k*k if i==j else 0))
        seen+=1
    print(seen,'round-connection Gram identities passed.')
    count=0
    for b in product(range(-1,2),repeat=6):
        x,y,z,u,v,w=b
        B=[[x,u,0],[y,v,0],[z,w,0]]
        P=[[z,y,x],[w,v,u],[x,y,z]]
        H=[[1,u,y],[u,z,-1],[y,-1,v]]
        check_variation(B,P,H)
        count+=1
    check_variation(ident(1),ident(1),ident(1))
    print(count+1,'metric variations, six-reading inversions and moment checks passed.')
    n=0
    for z in product(range(-2,3),repeat=3):
        a,b,c=z
        H=[[a,b,c],[b,c,a],[c,a,b]]
        f=table(1,1,-1)
        g=table(-1,-1,1)
        for k in (F(1,4),F(1,3),F(2,5)):
            work=k*inner(f,H)+(1-k)*inner(g,H)
            flip=(1-k)*inner(f,H)+k*inner(g,H)
            assert work==-flip
            n+=1
    print(n,'fixed-total weight swaps passed.')
    for patch in [dict(readings=[1,0,0,0,0,0]),dict(readings=[1]*6),dict(volume=0),dict(strain=[[1,0,0]]),
                  dict(chir_gram=table(1,1,-1)),dict(fiber_dim=0),dict(final_density=1)]:
        d=example('opposed')
        d['cells'][0].update(patch)
        try: analyze(d)
        except ValueError: continue
        raise AssertionError('Rejected-input test failed.')
    print('PASS. ER70 conditional response, inversion and seven rejection checks.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--case',type=Path)
    g.add_argument('--example',choices=['opposed','aligned','flat','round','dilation'])
    a=p.parse_args()
    try:
        if a.case: ans=analyze(json.loads(a.case.read_text(encoding='utf-8-sig')))
        elif a.example: ans=example(a.example)
        else:
            controls()
            raise SystemExit(0)
        print(json.dumps(ans,indent=2,default=str))
    except (ValueError,KeyError,TypeError,ZeroDivisionError,OSError) as exc:
        p.error(str(exc))
