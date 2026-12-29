"""ER101. Two full-diagonal words, one-bit steps and occupancy readout.
All tests are algebraic on a fixed frame. This file does not add a transition.
"""
from itertools import combinations, permutations, product
from collections import Counter
import sympy as s

def check(ok,label):
    if not ok:
        raise AssertionError(label)
    print('PASS',label)

V=list(product((0,1),repeat=3))
A=(0,0,0)
C=(1,0,1)
M=[(1,0,0),(0,0,1)]
def value(v,chi):return (1+chi*(-1)**sum(v))//2
def adj(v,w):return sum(x!=y for x,y in zip(v,w))==1
def comp(d):
    return all(d[x,y,0]+d[x,y,1]==1 for x,y in product((0,1),repeat=2))
def layers(d):
    return tuple(sum(d[v] for v in V if v[2]==z) for z in (0,1))
def diag(d):
    return d[0,0,0]==d[1,1,0] and d[0,1,0]==d[1,0,0]
data=[dict(zip(V,b)) for b in product((0,1),repeat=8)]
paired=[d for d in data if comp(d) and layers(d)==(2,2)]
words=[d for d in paired if diag(d)]
check([len(data),len(paired),len(words)]==[256,6,2] and all({v:value(v,c) for v in V} in words for c in (-1,1)),
      'binary configurations, complementary balanced layers, full-diagonal pair')
P={v:value(v,1) for v in V}
U=[v for v in V if P[v]]
B=[v for v in V if not P[v]]
check(set(M)=={v for v in V if adj(A,v) and adj(v,C)} and set(M)<=set(B),
      'the only two intermediates lie in the same background parity class')
def swap(u,b):
    d=P.copy()
    d[u],d[b]=d[b],d[u]
    return d
fail=Counter()
for u in U:
    for b in B:
        if adj(u,b):
            d=swap(u,b)
            fail[(comp(d),layers(d)==(2,2))]+=1
check(fail=={(False,True):8,(True,False):4},'all twelve single swaps violate complement or layer balance')
check(all(d==P or all(d[v]!=P[v] for v in V) for d in words),
      'a changed full-diagonal word flips all bits and its handedness')
# Diagnostic if the entire support change were available: nearest-neighbor
# bijections U to B. No such move is deduced from this enumeration.
match=[dict(zip(U,f)) for f in permutations(B) if all(adj(v,w) for v,w in zip(U,f))]
check(len(match)==9 and all(sum(m[A]==b for m in match)==3 for b in M),
      'nine hypothetical collective matchings, three per first edge')
paths=Counter(m[A] for m in match for n in match if m[A]==n[C])
check(paths=={b:9 for b in M},'nine ordered matching pairs for each possible intermediate, with target held fixed')
I=s.eye(2)
P0=s.diag(1,0)
P1=I-P0
N={v:(P0 if P[v] else P1) for v in V}
def evol(t):return s.Matrix(2,2,s.symbols('u'+str(t)+'_:4'))
L,R=evol(0),evol(1)
def chain(b,first,last):return N[C]*last*N[b]*first*N[A]
check(chain(M[0],L,R)==chain(M[1],L,R)==R[0,1]*L[1,0]*P0,
      'common two-state propagation gives identical structural occupancy tests')
check(all(chain(b,s.diag(L[0,0],L[1,1]),R)==s.zeros(2) and chain(b,L,s.diag(R[0,0],R[1,1]))==s.zeros(2)
          for b in M),'preserving the chirality sectors at either step kills both structural strings')
check(all(I-N[b]==P0 for b in M),'testing for background at either intermediate only repeats the initial chirality test')

# Strengthen the hypothetical unlocked matching test. The two occupancy
# snapshots do not fix the middle address even when the end position of
# EVERY identity is known. These are alternative bijections, not a rate model.
def endpositions(m,n):
    back={v:u for u,v in n.items()}
    return tuple(back[m[u]] for u in U)
routes={}
for m,n in product(match,repeat=2):
    end=endpositions(m,n)
    for i,u in enumerate(U):
        routes.setdefault((end,u),set()).add(m[u])
count=0
for end in permutations(U):
    for i,u in enumerate(U):
        if u==end[i]:continue
        possible={b for b in B if adj(u,b) and adj(b,end[i])}
        if routes.get((end,u))!=possible or len(possible)!=2:
            raise AssertionError((end,u))
        count+=1
check(count==72,'all 72 terminal-permutation and displaced-identity pairs still have both intermediate addresses')
