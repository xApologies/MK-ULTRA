"""ER100, layer test on the conditional full-diagonal Mote branch.
Use Python 3.10+ and SymPy. No physical rates, weights or clock specified.
"""
from itertools import product,combinations
import sympy as s

def check(ok,label):
    if not ok:raise AssertionError(label)
    print("PASS",label)

V=list(product((0,1), repeat=3))
U=[v for v in V if sum(v)%2==0]
B=[v for v in V if v not in U]
E=[(v,w) for v,w in combinations(V,2) if sum(x!=y for x,y in zip(v,w))==1]
def edge(v,w):
    return (min(v,w),max(v,w))
def step(v,w):
    return s.eye(len(E))[:,E.index(edge(v,w))]*(1 if v<w else -1)
I=s.eye(8)
d=s.Matrix.hstack(*(I[:,V.index(w)]-I[:,V.index(v)] for v,w in E))
check(len(E)==12 and all((u in U)!=(v in U) for u,v in E) and d.rank()==7,
      'four occupied even sites, twelve occupied/background interfaces, cycle rank five')
pairs=list(combinations(U,2))
mid=lambda v,w:[b for b in B if edge(v,b) in E and edge(b,w) in E]
check(len(pairs)==6 and all(len(mid(v,w))==2 for v,w in pairs),
      'two background paths for each of six occupied endpoint pairs')
check(all(sum(all(edge(v,b) in E for v in T) for b in B)==1 for T in combinations(U,3)),
      'every occupied triangle has one common intermediate')
T=s.Matrix.vstack(*(step(i,j).T for i,j in E if i[2]!=j[2]))
faces=[]
horizontal=[]
for v,w in pairs:
    a,b=mid(v,w)
    f=step(v,a)+step(a,w)-step(v,b)-step(b,w)
    faces.append(f)
    if a[2]==b[2]:horizontal.append(len(faces)-1)
check(len(horizontal)==2 and all((i in horizontal)==(v[2]==w[2]) for i,(v,w) in enumerate(pairs)),
      'the layer projection merges exactly the two horizontal faces')
F=s.Matrix.hstack(*faces)
check(d*F==s.zeros(8,6) and F.rank()==5 and T*F[:,horizontal]==s.zeros(4,2),
      'horizontal differences vanish in all four vertical counts')
def primitive(A):
    r=A.cols
    return any(abs(A[list(J),:].det())==1 for J in combinations(range(A.rows),r))
check(all(primitive(F[:,list(J)]) for J in combinations(range(6),5)),
      'any five face boundaries give a primitive integral cycle basis')
check((T*F).rank()==3 and s.ones(1,4)*T*F==s.zeros(1,6)
      and primitive((T*F)[:,[k for k in range(6) if k not in horizontal][:3]]),
      'vertical counts generate the entire integer zero-sum lattice')
for v in U:
    for w in U:
        for z in range(2):
            received=set()
            for b in mid(v,w):
                if b[2]==z:
                    received.add(tuple(T*(step(v,b)+step(b,w))))
            if len(received)>1:raise AssertionError('layer record ambiguous')
check(True,'all ordered two-step paths including returns determine vertical counts from endpoints and middle layer')
check(all(5-F[:,list(I)].rank()==max(0,5-k) for k in range(7) for I in combinations(range(6),k)),
      'all 64 intermediate erasure patterns have the predicted additive rank')
