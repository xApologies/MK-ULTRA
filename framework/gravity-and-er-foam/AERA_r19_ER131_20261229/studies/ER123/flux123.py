"""ER123. Conditional closed symmetric averaging, no assigned physical rates.

This is the simultaneous nonnegative comparison of (N.7b). We classify
positive supports only. No Genesis position is promoted to an ER site,
no scalar tracer is assumed to be a source identity, and the matrices
need not arise on any particular inherited chirality history.
"""
from itertools import product, combinations

def verify(*_):
    if not __debug__: raise RuntimeError('Enable assertions.')
    # Indices are u, q and v. Every symmetric three-site stochastic matrix
    # has off-diagonal entries x,y,z. Let t=min(x,y,z). Decompose into
    # the zero-diagonal triangle with coefficient 2t, the three swaps with
    # coefficients x-t,y-t,z-t, and the identity with coefficient
    # 1-x-y-z+t (minimum diagonal). These are nonnegative and sum to one.
    # Its support is thus a nonempty union of the five supports below,
    # and every such union is attained by some convex combination.
    u,q,v = S = (0,1,2)
    diag=frozenset((i,i) for i in S)
    def swap(i,j): return (diag-{(i,i),(j,j)}) | {(i,j),(j,i)}
    atoms=[diag]+[swap(i,j) for i,j in combinations(S,2)]+[frozenset(product(S,S))-diag]
    supports={frozenset.union(*t) for n in range(1,6) for t in combinations(atoms,n)}
    path=[K for K in supports if (u,v) not in K]
    assert len(path)==7 # all nonempty unions of identity, swap(u,q), swap(q,v)
    def move(K,J): return frozenset(i for i,j in K if j in J)
    def equality(K,C):
        # Row variance is zero iff all source values used by a row agree.
        rows=[{C[j] for i,j in K if i==r} for r in S]
        if any(len(row)>1 for row in rows):return None
        return tuple(next(iter(row)) for row in rows)
    checks=preserve=0
    for K in supports:
        assert K=={(j,i) for i,j in K}
        assert move(K,S)==set(S)
        # Test every equality pattern on three sites (values are names).
        for C in product(S,repeat=3):
            checks+=1
            Y=equality(K,C)
            if Y is None:continue
            preserve+=1
            assert all(C[j]==Y[i] and C[i]==Y[j] for i,j in K)
            assert sorted(C)==sorted(Y)
            assert equality(K,Y)==C
            assert all((i,i) not in K for i in S if C[i]!=Y[i])
        # No support shrinkage. A single occupied source can remain a
        # singleton only by staying at an isolated site or swapping places.
        for n in range(1,4):
            for J in combinations(S,n):
                out=move(K,J)
                assert len(out)>=n
                if n==len(out)==1:
                    assert move(K,out)==set(J)
    assert (len(supports),checks,preserve)==(21,567,177)
    print(f'PASS symmetric three-site averaging. {len(supports)} possible positive supports, {checks} tests of level assignments, {preserve} equality cases. Every equality case returns in two applications of its fixed matrix.')
    counts=[]
    for n in range(1,5):
        crossed=0
        for word in product(path,repeat=n):
            J={u}
            for K in word:
                J=move(K,J)
            if J!={v}:continue
            crossed+=1
            J={u}
            for K in word:
                out=move(K,J)
                assert len(out)==1 and move(K,out)==J
                J=out
            assert len(set(word))>1
            if n==2:assert word==(swap(u,q),swap(q,v))
        counts.append(crossed)
    # Independent counting by the surviving position. The endpoint can
    # wait at any of three supports. The middle waits only at identity.
    a,b,c=1,0,0
    for total in counts:
        a,b,c=3*a+b, a+b+c, b+3*c
        assert total==c
    assert counts==[0,1,7,36]
    print(f'PASS path u-q-v without a direct endpoint edge. {len(path)} possible one-step supports. Exact single-packet transfers over one through four independently varying supports: {counts}. In two steps only the consecutive isolated swaps work. This does not authorize that word.')
if __name__=='__main__':verify()
