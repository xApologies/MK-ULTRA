#!/usr/bin/env python3
"""ER82. Exact finite checks. Python 3.10+, standard library.
No options runs the controls. --basis FILE checks ER45 ordering. --example
NAME prints a JSON example. Pass JSON to --case FILE. Entries are integers
or rational strings. Each column is the response to the same admitted
variation in every block. A block is one labelled bridge record, with
one or more measured rows. Set "predecessor" to rows of the available
descriptor on those variations to test linear factorization. The rank of
the summed signal is evaluated only on a declared common output space.
These are tests on supplied records, not an admission or completeness proof.
"""
import argparse,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations,combinations_with_replacement

def check(t,msg):
    if not t:raise ValueError(msg)
def val(x):
    check(type(x) in (int,str,Q),'integer or rational string required')
    return Q(x)
def vec(x,n):
    check(type(x)==list and len(x)==n and n>0,'vector shape')
    return [val(a)for a in x]
def matrix(x,n):
    check(type(x)==list and x,'empty matrix')
    return [vec(a,n)for a in x]
def eye(n):return [[Q(i==j)for j in range(n)]for i in range(n)]
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def sub(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def mul(c,a):return [x*c for x in a]
def tr(A):return [list(r)for r in zip(*A,strict=True)]
def mm(A,B):
    T=tr(B)
    return [[dot(x,y) for y in T]for x in A]
def mv(A,x):return [dot(r,x)for r in A]
def flat(rows):return [v for r in rows for v in r]
def red(A,n):
    R=[list(map(Q,r))for r in A];p=[]
    for j in range(n):
        i=len(p);k=next((k for k in range(i,len(R))if R[k][j]),None)
        if k==None:continue
        R[i],R[k]=R[k],R[i]
        R[i]=mul(1/R[i][j],R[i])
        for t,r in enumerate(R):
            if t!=i and r[j]:R[t]=sub(r,mul(r[j],R[i]))
        p.append(j)
    return R,p
def rank(A):return len(red(A,len(A[0]))[1]) if A else 0
def null(A,n):
    R,p=red(A,n);Z=[]
    for j,v in enumerate(eye(n)):
        if j not in p:
            for k,i in enumerate(p):v[i]=-R[k][j]
            Z.append(v)
    return Z
def case(d):
    raw=d['blocks']
    check(type(raw)==list and len(raw)>=2 and type(raw[0])==list and raw[0] and type(raw[0][0])==list,'blocks required')
    n=len(raw[0][0]);B=[matrix(b,n)for b in raw];stack=flat(B);r=rank(stack)
    report={'stack_rank':r,'block_ranks':list(map(rank,B)),'isolated_dimensions':[],
            'witnesses':[],'scope':'Only the supplied linear variation space. No physical bridge assignment.'}
    for i,b in enumerate(B):
        others=flat(B[:i]+B[i+1:])
        k=r-rank(others);report['isolated_dimensions'].append(k)
        witness=next((v for v in null(others,n) if any(mv(b,v))),None)
        check(bool(k)==(witness is not None),'isolator identity')
        report['witnesses'].append(witness)
    report['all_blocks_nonzero_and_fully_independent']=min(report['block_ranks'])>0 and r==sum(report['block_ranks'])
    if 'predecessor' in d:
        P=matrix(d['predecessor'],n)
        report['factors_through_predecessor']=rank(P+stack)==rank(P)
        report['lost_witness']=next((v for v in null(P,n) if any(mv(stack,v))),None)
    if 'common_output' in d:
        check(type(d['common_output'])==bool,'common_output must be Boolean')
        if d['common_output']:
            check(len(set(map(len,B)))==1,'common output shape')
            S=[[sum(col)for col in zip(*rows)]for rows in zip(*B)]
            report['summed_rank']=rank(S)
    return report
def fixture(name):
    A=eye(3)
    if name=='shared':
        return dict(blocks=[A,A,A],predecessor=A,common_output=True)
    if name=='coupled':
        return dict(blocks=[[[1,0]],[[0,1]],[[-1,-1]]],predecessor=eye(2),common_output=True)
    if name=='partial':
        return dict(blocks=[[[1,0,0],[0,0,0]],[[0,1,0],[0,0,0]],[[0,1,0],[0,0,1]]],predecessor=A[:2],common_output=True)
    if name=='independent':return dict(blocks=[[v]for v in A],predecessor=A,common_output=True)
    raise ValueError('unknown example')
base=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
ports=[(12,0),(14,2),(16,4),(15,1)]
edges=base+[(i+12,j+12) for i,j in base]+ports
def graph(mask):
    E=edges[:30]+[e for i,e in enumerate(ports) if mask>>i&1]
    B=[[int(j==k)-int(i==k) for i,j in E]for k in range(24)]
    cycles=null(B,len(E));obs=[z[30:] for z in cycles];m=len(E)-30
    check(len(cycles)==8+max(m-1,0) and rank(obs)==max(m-1,0),'cut dimension')
    for z in cycles:check(sum(z[30:])==0 and not any(mv(B,z)),'closed')
    if m==4:check(rank([z[:3] for z in obs])==3,'free compensator')
def outer(a,b):return [mul(x,b)for x in a]
def Msub(A,B):return [sub(x,y)for x,y in zip(A,B)]
def Madd(A,B):return [add(x,y)for x,y in zip(A,B)]
def Mmul(q,A):return [mul(q,v)for v in A]
def trace(A):return sum(row[i] for i,row in enumerate(A))
def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]for i in range(3)]
def field(x,u,eps):
    w=x[0];r=x[1:]
    return [-dot(r,u)]+add(mul(w,u),mul(eps,cross(u,r)))
def mat(u,eps):return tr([field(x,u,eps) for x in I])
def image(A,J):return Msub(mm(J,A),mm(A,J))
def quad(A,x):return dot(x,mv(A,x))
def plane(A,o):
    P=Msub(I,outer(o,o));N=mm(P,mm(A,P))
    return Msub(N,Mmul(trace(N)/3,P))
I=eye(4);h=I[0];axes=eye(3)
def templates():
    return [Madd(outer(h,u),outer(u,h))for u in I[1:]]
def checks_round():
    X=I+[[Q(i,2)for i in s]for s in product((-1,1),repeat=4)]
    S=templates();count=0
    for eps in (-1,1):
        J=[mat(u,eps)for u in axes]
        for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
            check(mm(J[i],J[i])==Mmul(-1,I),'quarter turn')
            check(Msub(mm(J[j],J[i]),mm(J[i],J[j]))==Mmul(-2*eps,J[k]),'frame bracket')
            a=sub(h,I[i+1]);b=add(h,I[i+1])
            check(mv(J[i],a)==b,'quarter arc')
            check(image(outer(h,h),J[i])==S[i],'dyad')
            for x in X:
                v=mv(J[i],x)
                check(-8*x[0]*v[0]==2*(dot(b,x)**2-dot(a,x)**2)==4*quad(S[i],x),'profile')
                count+=1
        # The equation imposes a linear condition on the 9 independent
        # trace-free quadratics in one common H and 3 endpoint coefficients.
        sym=[Madd(outer(I[i],I[j]),outer(I[j],I[i])) for i,j in combinations_with_replacement(range(4),2)]
        stacked=[flat([flat(image(A,L))for L in J])for A in sym]
        def isolated(L):
            return [flat([flat(Mmul(int(i==j),L[i]))for i in range(3)])for j in range(3)]
        equator=[Madd(outer(I[i],I[j]),outer(I[j],I[i]))for i,j in [(2,3),(3,1),(1,2)]]
        dims=[rank(stacked)+3-rank(stacked+isolated(L))for L in (equator,S)]
        check(dims==[0,1],'joint target dimensions')
        check(all(rank([flat(image(A,L)) for A in sym for L in two])==9 for two in combinations(J,2)),'two factors')
    print(count,'pointwise quadratic comparisons. Both frame signs give joint dimensions 0,1. Two fields span 9 quadratics.')
    for o,want in [(h,0),(I[1],2),([Q(3,5),Q(4,5),0,0],3)]:
        check(rank([flat(plane(A,o))for A in S])==want,'projected rank')
    print('Projected slice ranks 0, 2, 3 passed.')
    # For antipodally even quadratic kernels consider only address lines.
    # The four consecutive ER45 sites 9,10,11,9 form a triangle.
    check(all(e in edges for e in [(9,10),(10,11),(11,9)]),'triangle')
    check(not any(a!=b and b!=c and c!=a for a,b,c in product((0,1),repeat=3)),'alternating triangle')
def test():
    for mask in range(16):graph(mask)
    print('All 16 contact masks passed. Cut dimensions by open count: 0 0 1 2 3.')
    for name,r,iso,factor in [('shared',3,[0]*3,True),('coupled',2,[0]*3,True),
                              ('partial',3,[1,0,1],False),('independent',3,[1]*3,True)]:
        ans=case(fixture(name))
        check((ans['stack_rank'],ans['isolated_dimensions'],ans['factors_through_predecessor'])==(r,iso,factor),'response')
    checks_round()
    print('PASS. ER82 finite controls only. No physical drift, admission or TT identification.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--basis',type=Path);g.add_argument('--case',type=Path)
    g.add_argument('--example',choices=['independent','shared','coupled','partial'])
    a=p.parse_args()
    if a.basis:
        check(json.loads(a.basis.read_bytes())['edges']==list(map(list,edges)),'edge order')
        print('Exact ER45 edge order matched.')
    elif a.example:print(json.dumps(fixture(a.example),default=str,indent=2))
    elif a.case:print(json.dumps(case(json.loads(a.case.read_bytes())),default=str,indent=2))
    else:test()
