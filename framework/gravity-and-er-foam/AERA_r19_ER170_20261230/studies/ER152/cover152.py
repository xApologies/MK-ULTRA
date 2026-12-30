"""Conditional local parent test. Adds a shared frame and a full sliding cover.
These charts and their admissions are hypotheses. Does not fit a P1 event.
"""
from itertools import product
from collections import Counter

def triples(values):
    return list(product(values,repeat=3))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def cube(a):
    return {add(a,b) for b in triples((0,1))}
def parity(a):
    return sum(a)%2
origins=triples(range(3))
sites=triples(range(4))
for p in range(2):
    L={a for a in origins if parity(a)==p}
    R=set(origins)-L
    F={x for x in sites if parity(x)==p}
    counts=Counter((any(x in cube(a) for a in L),any(x in cube(a) for a in R)) for x in F)
    assert counts=={(True,True):28,(not p,bool(p)):4}
    print('PASS Occupied parity',p,'L charts',len(L),'R charts',len(R),'occupied by L/R membership',dict(counts))
    for i,j,k in L:
        s,t,u=(i,j,k),(i+1,j+1,k),(i,j+1,k+1)
        assert {s,t,u}<=F
        assert {a for a in R if {s,t}<=cube(a)}==({(i,j,k-1)} if k else set())
        assert {a for a in origins if {s,t,u}<=cube(a)}=={(i,j,k)}
print('PASS All 27 possible LEFT origins over both parities. A single other covering byte for s,t is possible only below. Only A contains s,t,u.')
for q in triples((1,2)):
    def pos(x,y,z=0):
        return add(q,(x,y,z))
    # In the global chart, B has range [-1,0] x [0,1] x [-1,0]
    # about q. Its local positive axes are -x,+y,-z.
    a,b=pos(0,-1),pos(-1,0,-1)
    X,Y=pos(-1,-1),q
    s,t,bb,cc=pos(0,-1),pos(1,0),pos(0,1),pos(-1,0)
    u,v=pos(0,0,1),pos(0,0,-1)
    assert all(o in origins for o in [a,b,X,Y])
    assert parity(X)==parity(Y)==parity(b)!=parity(a)
    assert cube(a)&cube(b)=={q} and cube(X)&cube(Y)=={q,u}
    assert cube(a)&cube(X)=={s,q,u,pos(0,-1,1)}
    assert cube(a)&cube(Y)=={t,q,u,pos(1,0,1)}
    assert cube(b)&cube(X)=={cc,q} and cube(b)&cube(Y)=={bb,q}
    assert cube(pos(0,-1,-1))&{s,t,u,v}=={s,t,v}
    assert {o for o in origins if parity(o)==parity(q) and u in cube(o) and o[2]==q[2]}=={X,Y}
    for o,ij in [(X,(cc,s)),(Y,(bb,t))]:
        assert (add(o,(0,1,0)),add(o,(1,0,0)))==ij
    assert add(X,(1,1,1))==u and add(Y,(0,0,1))==u
print('PASS All eight interior q positions. The two RIGHT charts X,Y with u on their upper face supply input positions (B10,s) and (B01,t). Their common column has q and u.')
# Conditional ordered-face convention. X has row 1 at u, Y row 0.
# Equality of 2-label values differs from equality of their parent tags.
def compare(s,t,b,c):
    return (s,t),(s,c),(b,t)
counts=Counter()
for w in product('ROYGBV',repeat=4):
    A,X,Y=compare(*w)
    assert (X==Y)==(X==Y==A)==(w[:2]==w[2:])
    assert (X==Y)==(X[::-1]==Y[::-1])
    counts['ordered']+=int(X==Y)
    counts['relative reversal']+=int(X==Y[::-1])
    counts['unordered']+=int(sorted(X)==sorted(Y))
    counts['A and both reversed relative to A']+=int(A==X[::-1]==Y[::-1])
    assert (X==Y[::-1])==(w[0]==w[1] and w[2]==w[3])
assert counts=={'ordered':36,'relative reversal':36,'unordered':66,'A and both reversed relative to A':6}
assert len(set(compare('s','t','b0','b1')))==3
assert len({frozenset(p) for p in compare('s','t','b0','b1')})==3
print('PASS 1296 label assignments. Matching X,Y at u: 36 common order, 36 relative reversal, 66 either. Exact parent tags never match. A simultaneous reversal changes no equality.')
# Separate global stress test. A rigid square of four literal unit cubes
# meeting only at corners, with incident ports on one face diagonal.
def hamming(a,b):
    return sum(x!=y for x,y in zip(a,b))
steps=triples((-1,1))
for n in (4,6):
    counts=Counter()
    def check(word):
        if len(word)<n:
            for d in steps:
                if not word or hamming(word[-1],d)==1:
                    check(word+[d])
            return
        if hamming(word[-1],word[0])!=1:return
        counts['cyclic']+=1
        if not any(map(sum,zip(*word))):counts['closed']+=1
    check([])
    if n==4:assert counts=={'cyclic':168}
    if n==6:assert counts['closed']==48
    print('PASS Length',n,'cyclic step words with one sign change per turn',counts['cyclic'],'zero net displacement',counts['closed'])
