"""Finite checks of the symbolic fixed-frame calculation.
Uses the permutation group of three formal symbols only as a noncommutative
algebra test. No primitive step, numerical weight or P1 field is assigned.
"""
from itertools import permutations,product
G=list(permutations(range(3)))
I=G[0]
def mul(a,b):return tuple(a[j] for j in b)
def inv(a):return tuple(a.index(i) for i in range(3))
def move(edge,a,b):return mul(mul(b,edge),inv(a))
for r,t in product(G,repeat=2):
    g=mul(t,inv(r))
    assert mul(g,r)==t
    assert [a for a in G if mul(a,r)==t]==[g]
for g,e,f in product(G,repeat=3):
    assert move(e,I,I)==e
    assert mul(move(f,g,I),move(e,I,g))==mul(f,e)
    assert mul(move(f,I,g),move(e,g,I))==move(mul(f,e),g,g)
print('PASS Fixed-frame identities on 36 orientation pairs and 216 triples. Unmarked edges and transport across an internal marked site are unchanged.')

