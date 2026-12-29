"""ER120. Conditional cube tests only. No proposed ER support or weights."""
from collections import Counter
from itertools import product,combinations
from pathlib import Path
import json

def subsets(S):
    for k in range(len(S)+1):
        for t in combinations(sorted(S),k):
            yield set(t)

def components(S,edges):
    remaining=set(S)
    sizes=[]
    while remaining:
        cluster={remaining.pop()}
        while True:
            more=cluster|{v for u,v in edges if u in cluster and v in remaining}
            if more==cluster:break
            cluster=more
        remaining-=cluster
        sizes.append(len(cluster))
    return sorted(sizes)

def verify(r10):
    if not __debug__: raise RuntimeError("Enable assertions")
    names=dict(q11='A',q12='B',q22='C',q21='D')
    hosts='ABCD'
    data=json.loads((Path(__file__).resolve().parent/'contact.json').read_text())
    signs={}
    vertices=set()
    F=set()
    for s in r10['s2'].values():
        h=names[s.name]
        mat=data['input_'+dict(L='A',R='B')[s.chirality]]['matrix']
        signs[h]=(int(mat[0][0]=='E')*int(mat[1][1]=='E')-
                  int(mat[0][1]=='E')*int(mat[1][0]=='E'))
        for i,j,z in product((0,1),repeat=3):
            p=h,i,j,z
            vertices.add(p)
            if (mat[i][j]=='E')!=bool(z):F.add(p)
    assert signs==dict(A=1,B=-1,C=1,D=-1)
    lower={p for p in vertices if p[-1]==0}
    ports={h:sorted(p for p in lower-F if p[0]==h) for h in hosts}
    pairs={e:(ports[names[a]][i],ports[names[b]][j]) for e,a,i,b,j in r10['ep']}
    assert len(set(sum(pairs.values(),())))==8
    assert pairs['p1']==(('A',0,1,0),('B',0,0,0))
    def quotient(reg):
        q={v:v for v in vertices}
        for e in reg:
            a,b=pairs[e]
            q[b]=a
        return q
    for R in subsets(pairs):
        q=quotient(R)
        base={q[p] for p in lower}
        refined={(q[p],signs[p[0]]) for p in lower}
        assert len(base)==16-len(R) and len(refined)==16
        assert (len(base)==len(refined))==(not R)
    print('PASS equation (7.10) signs. Across all 16 subregistries, only the empty one allows a single lower host sign per class. Each contact requires one additional role in the minimal sign refinement.')
    edges={(p,v) for p in vertices for v in vertices if p[0]==v[0] and sum(a!=b for a,b in zip(p,v))==1}
    assert len(edges)==96 and not any(p in F and v in F for p,v in edges)
    q=quotient({'p1'})
    a,b=pairs['p1']
    U={q[p] for p in vertices if p[0] in 'AB'}
    E={(q[p],q[v]) for p,v in edges if p[0] in 'AB'}
    S=U&F
    assert len(U)==15 and len(S)==8 and components(S|{a},E)==[1,1,7]
    good=[H for H in subsets(U-S) if components(S|H,E)==[len(S|H)]]
    assert all(a in H for H in good) and len(good)==49
    least=[H for H in good if len(H)==min(map(len,good))]
    assert len(least)==9 and all(len(H)==3 and {p[0] for p in H-{a}}==set('AB') for H in least)
    assert sum(all(p[-1] for p in H-{a}) for H in least)==4
    print('PASS P1 conditional cube. Testing all 128 supersets of the eight filled marks gives 49 connected sets. The smallest have 11 vertices, with 9 choices or 4 if further lower marks are forbidden.')
    q=quotient(pairs)
    E={(q[p],q[v]) for p,v in edges}
    J={q[a] for a,b in pairs.values()}
    for H in subsets(J):
        assert (len(components(F|H,E))==1)==(H==J)
    print('PASS R10 fixed square. Among 16 possible subsets of registered null classes added to all 16 fills, only all four give connected induced support on the cube edges.')
