#!/usr/bin/env python3
"""Exact ER83 controls, Python >=3.10. No dependencies or physical inputs.
Run without options for tests, --example carry|gap|conflict|reverse for
a JSON fixture and --case FILE to solve a signed lineage comparison.
Nodes are already identified contact occurrences. Give a link [a,b,s]
ONLY for a known, nonzero, collinear transported comparison with parity
s = +1 or -1 between the chosen local axis representatives. An anchor
gives the actual sign at that node relative to its local representative.
Unknown links are omitted. A gap is NOT assigned the positive sign.
This solver tests candidate signed histories. It cannot generate lineage,
physical axes, admission, attachment data, transport, or source terms.
"""
import argparse,json
from fractions import Fraction as F
from itertools import product,permutations
from pathlib import Path
def check(ok,message):
    if not ok:raise ValueError(message)
def polarity(x):
    check(type(x)==int and abs(x)==1,'polarity must be an integer +1 or -1')
    return x
def solve(d):
    check(type(d)==dict and set(d)=={'nodes','links','anchors'},'expected nodes, links, anchors')
    ns,edges,A=d['nodes'],d['links'],d['anchors']
    check(type(ns)==list and ns and all(type(n)==str and n for n in ns) and len(set(ns))==len(ns),'node labels')
    check(type(A)==dict and all(x in ns for x in A) and type(edges)==list,'anchors or links')
    g={x:[] for x in ns}
    for x in A: polarity(A[x])
    for edge in edges:
        check(type(edge)==list and len(edge)==3,'link must be [from,to,parity]')
        a,b,s=edge
        check(a in ns and b in ns,'unknown node')
        g[a].append((b,polarity(s)));g[b].append((a,s))
    # Reverse traversal uses the inverse sign constraint, not a reverse event.
    signs={};out={};components=[];free=0
    for root in ns:
        if root in signs:continue
        signs[root]=1;nodes=[root];seed=None
        for a in nodes:
            if a in A:
                t=signs[a]*A[a]
                if seed is not None and seed!=t:return dict(solutions=0,conflict=['anchor',root,a])
                seed=t
            for b,s in g[a]:
                p=s*signs[a]
                if b not in signs:nodes.append(b);signs[b]=p
                elif signs[b]!=p:return dict(solutions=0,conflict=['cycle',a,b])
        free+=int(seed is None)
        components.append(dict(root=root,relative={v:signs[v] for v in nodes},anchored=seed is not None))
        out.update({v:(signs[v]*seed if seed else None) for v in nodes})
    return dict(solutions=2**free,free_components=free,absolute_in_declared_representatives=out,components=components)
def example(name):
    ns=['old.A','old.B','quiet.A','quiet.B','new.A','new.B']
    e=[[0,1,1],[0,2,1],[1,3,1],[2,3,1],[4,5,1]]
    if name!='gap':e.extend([[2,4,-1 if name=='reverse' else 1],[3,5,1 if name=='carry' else -1]])
    return dict(nodes=ns,links=[[ns[i],ns[j],s] for i,j,s in e],anchors={ns[0]:1})
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def mul(q,a):return tuple(q*x for x in a)
def add(a,b):return tuple(x+y for x,y in zip(a,b,strict=True))
def cross(a,b):return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]for i in range(3))
def Q(a,b):
    s,u=a[0],a[1:];t,v=b[0],b[1:]
    return (s*t-dot(u,v),*add(add(mul(s,v),mul(t,u)),cross(u,v)))
def inv(q):return (q[0],*mul(-1,q[1:]))
def rot(q,n):return Q(Q(q,(0,*n)),inv(q))[1:]
def trace_test(q,n):
    N=(0,*n);w=Q(Q(Q(q,N),inv(q)),inv(N))
    d=dot(n,rot(q,n))
    check(w[0]==d==2*(q[0]**2+Q(q,N)[0]**2)-1,'relative trace')
    return d
def outer(a,b):return tuple(mul(x,b)for x in a)
def matprod(A,B):return tuple(tuple(dot(x,y)for y in zip(*B))for x in A)
def trace(A):return sum(x[i] for i,x in enumerate(A))
def cyclic(lines):
    M=None
    for x in lines:
        check(dot(x,x)>0,'axis cannot be zero')
        P=outer(mul(F(1,dot(x,x)),x),x)
        M=P if M is None else matprod(M,P)
    return trace(M)
def brute(d):
    nodes=d['nodes'];out=[]
    for bits in product([-1,1],repeat=len(nodes)):
        b=dict(zip(nodes,bits))
        if all(b[x]==s for x,s in d['anchors'].items()) and all(b[i]*s==b[j]for i,j,s in d['links']):out.append(b)
    return out
def test():
    for k,m in [('carry',1),('gap',2),('reverse',1),('conflict',0)]:
        d=example(k);r=solve(d)
        check(r['solutions']==m==len(brute(d)),'two-bead comparisons')
        if m:check(r['absolute_in_declared_representatives']['new.A']=={'carry':1,'reverse':-1,'gap':None}[k],'post gap')
    print('Two-bead carry, gap, reversal and inconsistent route checks passed.')
    count=0
    for ls in product((-1,0,1),repeat=4):
        for a,b in product((-1,0,1),repeat=2):
            v=list('abcd')
            d=dict(nodes=v,links=[[v[i],v[(i+1)%4],s]for i,s in enumerate(ls) if s],anchors={n:s for n,s in zip('ac',[a,b]) if s})
            y=brute(d);r=solve(d);check(len(y)==r['solutions'],'count')
            if y:
                for n in v:
                    t={x[n]for x in y}
                    check((y[0][n] if len(t)==1 else None)==r['absolute_in_declared_representatives'][n],'sign')
            count+=1
    print(count,'signed square records checked against exhaustive assignment.')
    x=(1,0,0);y=(0,1,0);z=(0,0,1)
    for lines,truth in [([x,(1,1,0),y,(-1,1,0)],-1),([x,(1,1,0),y,(1,1,0)],1)]:
        for flips in product((-1,1),repeat=4):
            check(cyclic([mul(s,a)for a,s in zip(lines,flips)])==F(truth,4),'projector parity')
    check(cyclic([x,y])==0,'orthogonal sample')
    print('Both axis loops, 32 representative choices and the orthogonal ambiguity passed.')
    # M0/(8 pi), 15 M2/(8 pi) in orthonormal coordinates, single component.
    count=0
    for a in product(range(-2,3),repeat=3):
        if not any(a):continue
        c=F(dot(a,a),3)
        m=[[c*(i==j)-a[i]*a[j] for j in range(3)]for i in range(3)]
        C=tuple(tuple(c*(i==j)-m[i][j] for j in range(3))for i in range(3))
        check(C==outer(a,a)==outer(mul(-1,a),mul(-1,a)),'axis')
        for i in range(3):
            if a[i]:check(mul(F(1,a[i]),C[i])==a,'signed recovery')
        count+=1
    print(count,'nonzero moment reconstructions and opposite signs passed.')
    qs=[tuple(s*int(i==j)for i in range(4))for j in range(4)for s in (-1,1)]
    qs.extend(tuple(F(i,2)for i in a)for a in product((-1,1),repeat=4))
    qs.extend([(F(3,5),F(4,5),0,0),(F(4,5),0,F(3,5),0)])
    count=0
    for q,n in product(qs,(x,y,z,(0,F(3,5),F(4,5)))):
        check(dot(q,q)==dot(n,n)==1,'unit inputs')
        d=trace_test(q,n)
        check(d==trace_test(mul(-1,q),n)==trace_test(q,mul(-1,n)),'lift invariance')
        for u in qs:
            check(trace_test(Q(Q(u,q),inv(u)),rot(u,n))==d,'frame dependence')
            count+=1
    check([trace_test((0,*i),x) for i in (x,y)]==[1,-1],'same trace counterexample')
    print(count,'joint frame changes passed, including preservation versus reversal at equal trace.')
    # Conservative scalar comparison, distinct from a physical torsion rule.
    good=fix=0
    for perm in permutations(range(4)):
        for sign in product((-1,1),repeat=4):
            cols=[tuple(int(i==j)-int(i==3) for i in range(4)) for j in range(3)]
            moved=[tuple(sign[i]*v[perm[i]]for i in range(4))for v in cols]
            good+=all(sum(a)==0 for a in moved);fix+=cols==moved
    check((good,fix)==(48,1),'balanced contrasts')
    print('384 signed contact permutations. 48 preserve the balanced space. One fixes it pointwise.')
    print('PASS. ER83 finite comparisons only. No physical identification, dynamics or quantum-gravity claim.')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);g=p.add_mutually_exclusive_group()
    g.add_argument('--example',choices=['carry','gap','conflict','reverse'])
    g.add_argument('--case',type=Path)
    args=p.parse_args()
    if args.example:print(json.dumps(example(args.example),indent=2))
    elif args.case:print(json.dumps(solve(json.loads(args.case.read_bytes())),indent=2))
    else:test()
