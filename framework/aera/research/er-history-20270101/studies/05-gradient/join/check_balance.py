"""Exact one-step feasibility check. Run directly for verification. No external input required."""
from fractions import Fraction as F
from collections import deque
from itertools import combinations, product

def solve(rho,b,links):
    """rho, b are incoming densities and net exports. links maps undirected active
    pairs (i,j), i<j, to nonnegative capacities or None. Use ints or Fractions.
    Return (True, directed flows) or (False, violating set or 'total').
    """
    rho,b=list(map(F,rho)),list(map(F,b))
    n=len(b)
    assert n==len(rho)
    if sum(b):return False,'total'
    demand=sum(x for x in b if x>0)
    s,t=n,n+1
    adj=[[] for _ in range(n+2)]
    residual={}
    def add(i,j,u):
        adj[i].append(j)
        adj[j].append(i)
        residual[i,j]=u
        residual[j,i]=F(0)
    for i,x in enumerate(b):
        if x>0:add(s,i,x)
        if x<0:add(i,t,-x)
    arcs=[]
    for (i,j),u in links.items():
        assert 0<=i<j<n and (u is None or u>=0)
        if rho[i]==rho[j]:continue
        if rho[i]<rho[j]:i,j=j,i
        add(i,j,demand if u is None else min(F(u),demand))
        arcs.append((i,j))
    total=F(0)
    while total<demand:
        q=deque([s])
        parent={s:None}
        while q and t not in parent:
            i=q.popleft()
            for j in adj[i]:
                if j not in parent and residual[i,j]>0:
                    parent[j]=i
                    q.append(j)
        if t not in parent:return False,sorted(i for i in parent if i<n)
        j=t
        path=[]
        while j!=s:
            i=parent[j]
            path.append((i,j))
            j=i
        f=min(residual[e] for e in path)
        for i,j in path:
            residual[i,j]-=f
            residual[j,i]+=f
        total+=f
    return True,{(i,j):residual[j,i] for i,j in arcs}

def run():
    import sympy as sp
    # Independent all-cut oracle. Also validate every returned certificate.
    pairs=list(combinations(range(4),2))
    cases=0
    for rho in ((4,3,2,1),(1,2,2,4)):
        for mask in range(64):
            links={e:[None,F(1,2),F(1)][j%3] for j,e in enumerate(pairs) if mask>>j&1}
            for b in product((-1,0,1),repeat=4):
                if sum(b):continue
                def bad(S):
                    bound=F()
                    for (i,j),u in links.items():
                        if rho[i]<rho[j]:i,j=j,i
                        if i in S and j not in S and rho[i]>rho[j]:
                            if u is None:return False
                            bound+=u
                    return sum(b[i] for i in S)>bound
                ok,res=solve(rho,b,links)
                assert ok==all(not bad([i for i in range(4) if z>>i&1]) for z in range(16))
                if ok:
                    div=[0]*4
                    for (i,j),f in res.items():
                        bound=links[tuple(sorted((i,j)))]
                        assert rho[i]>rho[j] and f>=0 and (bound is None or f<=bound)
                        div[i]+=f
                        div[j]-=f
                    assert tuple(div)==b
                else:assert bad(res)
                cases+=1
    assert solve([1,2],[0,1],{})==(False,'total')
    print('Verified',cases,'finite event tests by independent cut enumeration')
    a,b,c,u,v,w,x,y,z=sp.symbols('a b c u v w x y z',positive=True)
    B=sp.Matrix([[1,0,1],[-1,1,0],[0,-1,-1]])
    J=sp.Matrix([x,y,z])
    U=sp.Matrix([a,b,c])
    V=sp.diag(u,v,w)
    mu=V.inv()*U
    div=B*J
    def spread(H):
        return (H.T*V.inv()*H)[0]/2-sum(H)**2/(2*(u+v+w))
    assert sp.simplify(spread(U-div)-spread(U)+mu.dot(div)-div.dot(V.inv()*div)/2)==0
    assert sp.expand(v*((b/v)-(a/u))-(b-a)+(a/u)*(v-u))==0
    q,h=sp.symbols('q h',positive=True)
    assert sp.simplify(1-(1-q)**2-(2/h-1)*q**2-2*q*(h-q)/h)==0
    print('Variable volumes, finite-step cost and minimum-increment bound verified')
if __name__=='__main__':run()
