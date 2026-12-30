"""Conditional same-type History comparison and definedness test.

Examples use abstract symbolic words. They do not supply a P1 trajectory.
All strings below are in execution order, including the empty word.
"""
from itertools import product

# All histories have one formal type. Admissibility can still depend on
# the current prefix. Every substring is admitted when a word is admitted.
W = ('','a','b','c','t','at','ct')
V = set(W)
assert all(w[i:j] in V for w in W for i in range(len(w)+1) for j in range(i,len(w)+1))
def compose(a,b):
    return a+b if a is not None and b is not None and a+b in V else None
assert all(compose(compose(a,b),c)==compose(a,compose(b,c)) for a,b,c in product(W,repeat=3))
contexts = list(product(W,repeat=2))

def test(h):
    # A distinction appears only for one of two possible extensions.
    return h=='ct'
def observe(h):
    # The symbol None records an unavailable context, distinct from False.
    return tuple(test(l+h+r) if l+h+r in V else None for l,r in contexts)
tables={w:observe(w) for w in W}
def common(h,k):
    return all(x==y for x,y in zip(tables[h],tables[k]) if x is not None and y is not None)
assert common('a','b') and common('b','c') and not common('a','c')
assert len(set(tables[w] for w in ('a','b','c')))==3
for u,v in product(W,repeat=2):
    if tables[u]!=tables[v]:continue
    for l,r in contexts:
        x,y=l+u+r,l+v+r
        assert (x in V)==(y in V)
        if x in V:assert tables[x]==tables[y]
print('PASS Common-context comparison alone can fail transitivity in the associative partial word example. Including unavailable contexts separates all three test prefixes.')

# Check both-sided contextual stability and maximality on every Boolean
# test over this example, omitting no definedness failures.
def partitions(collection):
    if not collection:
        yield ()
        return
    head=collection[0]
    for blocks in partitions(collection[1:]):
        yield ((head,),)+blocks
        for i,b in enumerate(blocks):
            yield blocks[:i]+((head,)+b,)+blocks[i+1:]
def stable(P):
    # Suffices to compare left and right multiplication by each word.
    def sig(x):
        return tuple((P.get(compose(w,x)),P.get(compose(x,w))) for w in W)
    return all(sig(x)==sig(y) for x,y in product(W,repeat=2) if P[x]==P[y])
partitions7=[{w:i for i,b in enumerate(p) for w in b} for p in partitions(W)]
assert len(partitions7)==877
congruences=[p for p in partitions7 if stable(p)]
for values in product((False,True),repeat=len(W)):
    test=dict(zip(W,values)).__getitem__
    tables={w:observe(w) for w in W}
    assert stable(tables)
    for p in congruences:
        pairs=[(x,y) for x,y in product(W,repeat=2) if p[x]==p[y]]
        if not all(test(x)==test(y) for x,y in pairs):continue
        assert all(tables[x]==tables[y] for x,y in pairs)
print('PASS All 877 partitions and 128 Boolean tests on the seven-word example. The definedness-aware quotient is coarsest among compositional, test-sufficient signatures.')
