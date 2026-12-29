"""ER123. Test the return-of-norm theorem without fitting any rate.

Generate symmetric stochastic supports as unions of symmetrized permutations.
For finite matrices exhaustiveness follows by peeling a positive permutation
at its smallest entry and iterating. A permutation exists because column sums
bound the mass reachable by any set of rows (Hall's condition). Symmetrization
does not introduce new positions when applied within a symmetric support.
The general proof in the note uses only row variance and the stress rule.
"""
from itertools import product,permutations,combinations

def supports(S):
    family={frozenset()}
    for p in permutations(S):
        atom=frozenset(zip(S,p))|frozenset(zip(p,S))
        family|={k|atom for k in family}
    return family-{frozenset()}

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    for n in (3,4):
        S=tuple(range(n))
        edges=set(combinations(S,2))
        family=supports(S)
        rows_tested=equality=moving=patterns=0
        for K in family:
            assert K=={(j,i) for i,j in K}
            src=[tuple(j for j in S if (i,j) in K) for i in S]
            assert all(src)
            for C in product(S,repeat=n):
                # C is a word of symbolic level names, not numerical data.
                rows_tested+=1
                Y=tuple(C[r[0]] for r in src)
                if any(Y[i]!=C[j] for i,j in K):continue
                equality+=1
                moving+=int(Y!=C)
                assert all(Y[j]==C[i] for i,j in K)
                changed={i for i in S if C[i]!=Y[i]}
                assert all((i,i) not in K for i in changed)
                # If the row is constant in input level, kappa times
                # stress is |Y_i-C_i|. Group weights by unordered level pair.
                # Distinct pairs are allowed independent flips, an overtest
                # of a common cutoff and any coincident absolute differences.
                kind=[frozenset((C[i],Y[i])) if i in changed else frozenset() for i in S]
                labels=set(kind)
                assert all(kind[i]==kind[j] for i,j in K)
                for f in product((0,1),repeat=len(labels)):
                    sigma=dict(zip(labels,f))
                    flips=[sigma[t] for t in kind]
                    patterns+=1
                    assert all(flips[i]==flips[j] for i,j in K)
                    # An actual new edge would have to start at zero and
                    # have opposite flips. At least one end is already full.
                    possible={(i,j) for i,j in edges if flips[i]!=flips[j]}
                    assert all((i,j) not in K and ({i,j}&changed) for i,j in possible)
                # Distinct levels alternate on a connected changing component.
                # Symmetric unit row and column sums force equal part sizes.
                todo=set(changed)
                while todo:
                    a=todo.pop()
                    comp={a}
                    while True:
                        more={j for i in comp for j in src[i]}-comp
                        if not more:break
                        comp.update(more)
                        todo.difference_update(more)
                    assert comp<=changed
                    A={i for i in comp if C[i]==C[a]}
                    B=comp-A
                    assert len(A)==len(B) and {C[i] for i in B}=={Y[a]}
                    assert all((i in A)!=(j in A) for i in comp for j in src[i])
        if n==3:assert (len(family),rows_tested,equality)==(21,567,177)
        print(f'PASS feedback on {n} sites. {len(family)} supports, {rows_tested} level words, {equality} equality cases including {moving} changing cases. All {patterns} flip patterns preserve active links. Any new link would exceed a full row.')

if __name__=='__main__':verify()

