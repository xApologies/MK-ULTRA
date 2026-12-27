#!/usr/bin/env python3
"""ER46 | Exact finite checks. Requires Python 3.10+ standard library only.

python aera_ER46_verify.py
python aera_ER46_verify.py --core observations.json
python aera_ER46_verify.py --transport operators.json

Inputs are JSON integers or rational strings, e.g. "1/4". The default tests
use only mathematical controls. No physical S3 identification is assumed.
--core expects an object with "readings": [A2-A0,A4-A0,B2-B0,B4-B0]
where each number is a difference of two core potentials or of their
integrated values. Optional "weights": [rowA,rowB], each 15 positive entries
in order of EDGES below. Default weights one. "storage": [dA,dB] optional
two signed 12-site changes (zero by default), core sites ordered c0,c2,c4
after shell 0..8. The default fourth sites are 1 and 3. Optional "sites":
[a,b]. The core solver uses the specified fixed network, no other drives.
--transport expects {"P":[...],"Q":[...]} with two arrays of 11 invertible
same-size square matrices, already in common frames. Generator order is
four internal loops of A, four of B, then three returns through contact i
against 0. P and Q use the same generator order and matrix product convention.
This checks full-action route independence for a reversible free graph, not
whether every signed total is observable. A fail gives exit 1, bad input 2.

Topology from xApologies/MK-ULTRA at 6acaca5811352b8b0cde277e6c9e309421794ed2
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
All four added contacts are diagnostic. ER43–45 use B->A as positive.
"""
import argparse
import json
from fractions import Fraction as R
from itertools import combinations,product

EDGES=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
SITES=(1,3,5,6,7,8)
ONES=[[1]*15 for _ in range(2)]
EMPTY=[[0]*12 for _ in range(2)]


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def number(v):
    check(type(v) in (int,str),'use integers or rational strings')
    return R(v)


def mat(A,n,m):
    check(isinstance(A,list) and len(A)==n and
          all(isinstance(r,list) and len(r)==m for r in A),'matrix dimensions')
    return [[number(v) for v in r] for r in A]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def mv(A,x):
    return [dot(r,x) for r in A]


def mul(A,B):
    Bt=list(zip(*B))
    return [[dot(r,c) for c in Bt] for r in A]


def sub(x,y):
    return [a-b for a,b in zip(x,y)]


def insert(base,v):
    x=list(map(R,v))
    for k in sorted(base):
        if x[k]:
            x=sub(x,[x[k]*b for b in base[k]])
    i=next((j for j,b in enumerate(x) if b),None)
    if i is None:
        return False
    base[i]=[v/x[i] for v in x]
    return True


def rank(A):
    base={}
    for row in A:
        insert(base,row)
    return len(base)


def inv(A):
    n=len(A)
    aug=[[R(t) for t in row+e] for row,e in zip(A,eye(n))]
    for k in range(n):
        p=next((j for j in range(k,n) if aug[j][k]),None)
        check(p is not None,'singular system')
        aug[k],aug[p]=aug[p],aug[k]
        aug[k]=[x/aug[k][k] for x in aug[k]]
        for j in range(n):
            if j!=k and aug[j][k]:
                aug[j]=sub(aug[j],[aug[j][k]*x for x in aug[k]])
    return [row[n:] for row in aug]


def core_map(weights):
    # Ground the final vertex, solve for Y, return y(c2)-y(c0), y(c4)-y(c0).
    check(len(weights)==15 and all(w>0 for w in weights),'positive conductances')
    L=[[0]*12 for _ in range(12)]
    for (u,v),w in zip(EDGES,weights):
        L[u][u]+=w
        L[v][v]+=w
        L[u][v]-=w
        L[v][u]-=w
    G=inv([row[:-1] for row in L[:-1]])
    G=[row+[0] for row in G]+[[0]*12]
    D=[sub(G[k],G[9]) for k in (10,11)]
    check(mul(D,L)==[sub(eye(12)[i],eye(12)[9]) for i in (10,11)],'core equations')
    return D


def boundary(sites,t,d=EMPTY):
    out=[]
    for side,v in enumerate(sites):
        b=[-x for x in d[side]]
        for u,x in zip((0,2,4,v),t):
            b[u]+=x if side==0 else -x
        check(sum(b)==0,'net boundary imbalance')
        out.append(b)
    return out


def read(D,b):
    return mv(D[0],b[0])+mv(D[1],b[1])


def response(D,sites):
    check(len(sites)==2 and all(type(i) is int and i in SITES for i in sites),'fourth sites')
    return [list(c) for c in zip(*(read(D,boundary(sites,[-1]+e)) for e in eye(3)))]


def recover(D,sites,r,d=EMPTY):
    J=response(D,sites)
    q=sum(d[0])
    fixed=read(D,boundary(sites,[q,0,0,0],d))
    target=sub(r,fixed)
    for s in combinations(range(4),3):
        M=[J[k] for k in s]
        if rank(M)==3:
            x=mv(inv(M),[target[k] for k in s])
            check(mv(J,x)==target,'readings inconsistent with specified fixed response')
            return [q-sum(x)]+x
    raise ValueError('paired observations are not injective for these placements and weights')


def relation_test(P,Q):
    """Exact action comparison on the kernel via span of conjugated relators."""
    check(len(P)==len(Q)==11,'need eleven generators each')
    Pi,Qi=[inv(X) for X in P],[inv(X) for X in Q]
    generators=list(zip(P,Q,Pi,Qi))+list(zip(Pi,Qi,P,Q))
    def rels(A,Ai):
        return A[:8]+[mul(mul(A[i],A[j]),mul(Ai[i],Ai[j]))
                      for i,j in combinations((8,9,10),2)]
    seeds=list(zip(rels(P,Pi),rels(Q,Qi)))
    basis={}
    queue=[]
    def add(A,B,label):
        if A!=B:
            return False
        if insert(basis,[x for row in A for x in row]):
            queue.append((A,B,label))
        return True
    for i,(a,b) in enumerate(seeds):
        label='relator '+str(i+1)
        if not add(a,b,label):
            return False,label
    while queue:
        a,b,path=queue.pop(0)
        for k,(p,q,pi,qi) in enumerate(generators):
            label=path+' then conjugate by '+('inverse ' if k>=11 else '')+str(k%11+1)
            if not add(mul(mul(p,a),pi),mul(mul(q,b),qi),label):
                return False,label
    return True,'invariant span dimension '+str(len(basis))


def all_loops():
    edges=EDGES+[(x+12,y+12) for x,y in EDGES]+[(12,0),(14,2),(16,4),(15,1)]
    adj=[set() for u in range(24)]
    idx={}
    for i,(u,v) in enumerate(edges):
        adj[u].add(v)
        adj[v].add(u)
        idx[u,v]=(i,1)
        idx[v,u]=(i,-1)
    def walk(path):
        for v in sorted(adj[path[-1]]):
            if v==path[0] and len(path)>2 and path[1]<path[-1]:
                f=[0]*34
                for u,vv in zip(path,path[1:]+[v]):
                    k,s=idx[u,vv]
                    f[k]=s
                yield f
            elif v>path[0] and v not in path:
                yield from walk(path+[v])
    for root in range(24):
        yield from walk([root])


def divergence(f):
    b=[0]*12
    for (u,v),x in zip(EDGES,f):
        b[u]+=x
        b[v]-=x
    return b


def tests():
    D=[core_map(row) for row in ONES]
    sites=(1,3)
    M=response(D,sites)
    N=[[32,20,16],[20,40,10],[-32,-20,-26],[-20,-40,-30]]
    check([[132*x for x in r] for r in M]==N,'exact unit matrix')
    check([rank(M[:2]),rank(M[2:]),rank(M)]==[2,2,3],'paired ranks')
    check(mv(M[:2],[-1,0,2])==[0,0] and mv(M[2:],[-1,-1,2])==[0,0],'blind lines')
    print('132 times relative response:',N)
    print('Ranks A, B, joint: 2, 2, 3')
    n=active=0
    for f in all_loops():
        # Read actual INTERNAL route currents before comparing contact totals.
        b=[divergence(f[:15]),divergence(f[15:30])]
        r=read(D,b)
        t=recover(D,sites,r)
        check(t==f[30:] and b==boundary(sites,t),'simple cycle')
        check(t[3]==-R(66,5)*(r[0]+r[2]),'fourth contact')
        check(t[2]==-3*r[0]+R(24,5)*r[1],'third contact')
        check(t[1]==R(63,5)*r[0]-3*r[1]+R(33,5)*r[2],'second contact')
        check(r[1]+r[3]==2*(r[0]+r[2]),'fourth reading consistency')
        n+=1
        active+=any(t)
    check((n,active)==(471,443),'graph inventory')
    print('Cycles decoded:',n,'with contacts:',active,'internal only:',n-active)
    full=0
    for a,b in product(SITES,repeat=2):
        k=rank(response(D,[a,b]))
        check(k==(2 if a==b else 3),'placement control')
        full+=k==3
    print('Unit placements rank three:',full,'of 36')
    # Change weights on the same arc to align two different fourth sites.
    w=[1]*15
    w[4]=w[5]=2
    w[6]=w[7]=w[8]=R(3,4)
    check(rank(response([D[0],core_map(w)],(5,6)))==2,'coincident split')
    # Open crossings from a known core site to another. Storage is essential.
    storage=[eye(12)[11],[-x for x in eye(12)[10]]]
    for t in eye(4):
        b=boundary(sites,t,storage)
        check(recover(D,sites,read(D,b),storage)==t,'single crossing')
    print('4 fixed-endpoint open transfers decoded. Same-arc rank loss detected.')
    # Left multiplication by quaternion units, a real matrix representation.
    I=eye(4)
    i=[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]]
    j=[[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]]
    P=[i]+[I]*10
    Q=P[:]
    check(relation_test(P,Q)[0],'trivial agreement')
    Q[8]=i
    check(relation_test(P,Q)[0] and mul(mul(i,i),mul(i,i))==I,'periodic blind example')
    Q[8]=j
    ok,why=relation_test(P,Q)
    check(not ok and 'conjugate' in why,'hidden mismatch')
    print('Initial relators miss a failure:',why)
    # Unwrapped translation example, with a shared nontrivial internal memory.
    U=[eye(4) for _ in range(11)]
    for s in range(3):
        U[8+s][s][3]=1
    U[0][0][3]=1
    V=[U[0]]+[I]*10
    check(relation_test(U,V)[0],'linear translation control')
    print('PASS. Graph identities and algebra controls only. No physical S3 input.')


def main():
    parser=argparse.ArgumentParser(description='ER46. See file header for exact input formats.')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--core',metavar='FILE')
    group.add_argument('--transport',metavar='FILE')
    opt=parser.parse_args()
    if not (opt.core or opt.transport):
        tests()
        return
    try:
        with open(opt.core or opt.transport,encoding='utf-8') as stream:
            A=json.load(stream)
        if opt.core:
            D=[core_map(row) for row in mat(A.get('weights',ONES),2,15)]
            t=recover(D,A.get('sites',(1,3)),mat([A['readings']],1,4)[0],
                      mat(A.get('storage',EMPTY),2,12))
            print('Signed totals t0, t1, t2, t3:',*[str(x) for x in t])
        else:
            n=len(A['P'][0])
            check(n>0,'empty matrix')
            ok,why=relation_test(*[[mat(X,n,n) for X in A[k]] for k in ('P','Q')])
            print('Full relative action is route independent:',ok,why)
            if not ok:
                raise SystemExit(1)
        print('Check source, frame, domain and physical interpretation separately.')
    except (KeyError,IndexError,ValueError,ZeroDivisionError,OSError,TypeError,AttributeError) as exc:
        parser.error(str(exc))


if __name__=='__main__':
    main()
