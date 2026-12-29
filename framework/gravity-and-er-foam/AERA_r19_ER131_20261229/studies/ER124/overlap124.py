"""ER124. Finite verification of the chart-local agreement obstruction.
An edge is a jointly admissible pair of complete chart inputs. No such
admissibility graph or nonconstant physical signal is presumed at P1.
"""
from itertools import product
from collections import Counter

def verify(*_):
    if not __debug__: raise RuntimeError('Enable assertions.')
    for n in (2,3):
        edges=tuple(product(range(n), range(n,2*n)))
        masks=Counter()
        total=valid=varies=0
        for flags in product((0,1), repeat=n*n):
            relation=[e for e,b in zip(edges,flags) if b]
            if not relation: continue
            # Retain exactly the attained inputs on each side.
            active=sorted(set(i for edge in relation for i in edge))
            comp={i:i for i in active}
            for i,j in relation:
                a,b=comp[i],comp[j]
                comp={v:(a if c==b else c) for v,c in comp.items()}
            k=len(set(comp.values()))
            masks[k]+=1
            messages=set()
            for values in product((0,1), repeat=len(active)):
                total+=1
                M=dict(zip(active, values))
                agree=all(M[i]==M[j] for i,j in relation)
                by_comp=all(M[i]==M[j] for i in active for j in active if comp[i]==comp[j])
                assert agree==by_comp
                if not agree:continue
                valid+=1
                messages.add(tuple(M[i] for i,j in relation))
                # Two admitted contexts differing only at the first input,
                # with identical second input, cannot change the shared read.
                assert all(M[i]==M[ii] for i,j in relation for ii,jj in relation if j==jj)
            assert len(messages)==2**k
            varies+=int(k>1)
        print(f'PASS {n} by {n} comparison. {sum(masks.values())} nonempty compatibility graphs, {total} binary chart assignments, {valid} compatible pairs of local functions. Components {dict(sorted(masks.items()))}. {varies} graphs permit a nonconstant shared read. No unilateral change with the opposite input fixed changes that read.')
if __name__=='__main__':verify()
