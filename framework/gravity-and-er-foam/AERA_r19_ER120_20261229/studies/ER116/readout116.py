"""Structural population and permission comparisons for ER116.
No constraint on the physical realization is inferred.
"""
from itertools import product, combinations
from pathlib import Path
import csv

def rows(r):
    joins=r['ep']
    seeds=list(r['s2'].values())
    labels=range(4)
    def show(S):return ' '.join('P'+str(i+1) for i in S) or '-'
    for k in range(5):
        for S in combinations(labels,k):
            _,classes,lab=r['quotient'](seeds,joins,list(S))
            assert all(len({lab[t] for t in c})==1 for c in classes)
            quotient=[lab[next(iter(c))] for c in classes]
            assert (quotient.count('N'),quotient.count('E'))==(8-k,8)
            assert all(lab[t]==quotient[j] for j,c in enumerate(classes) for t in c)
            used={(s,p) for i in S for _,a,n,b,m in [joins[i]] for s,p in [(a,n),(b,m)]}
            free=[i for i,(_,a,n,b,m) in enumerate(joins) if {(a,n),(b,m)}.isdisjoint(used)]
            assert set(free)==set(labels)-set(S)
            yield (show(S),str(8-k),'8',show(free), ' '.join('A'+str(i) for i in (0,1) if ('q11',i) not in used) or '-')

def verify(r):
    data=list(rows(r))
    with Path(__file__).with_name('R10_registers.tsv').open(encoding='utf-8') as f:
        tab=list(csv.reader(f,delimiter='\t'))
    assert data==[tuple(row) for row in tab[1:]]
    for k in range(1,4):
        options=[set(t[3].split()) for t in data if t[1]==str(8-k)]
        assert set.union(*options)=={'P1','P2','P3','P4'} and not set.intersection(*options)
    assert [('P1','7','8','P2 P3 P4','A1'),('P3','7','8','P1 P2 P4','A0')]==[t for t in data if t[0] in ('P1','P3')]
    pair=list(r['s2'].values())[:2]
    for order,expected in [([],(4,4)),([0],(3,4))]:
        _,cl,lab=r['quotient'](pair,r['ep'][:1],order)
        counts=tuple(sum(lab[next(iter(c))]==k for c in cl) for k in ('N','E'))
        assert counts==expected
    print('PASS pair (4,4) to (3,4), 16 registers with exact label pullback. No named registration is decided by the population at 1, 2 or 3 joins.')

    # Verify the universal claims without assuming independent matched pairs.
    # At one action, a comparison records only the pre/post permission values.
    pairs=list(product((False,True),repeat=2))
    for subset in range(1,16):
        C=[p for i,p in enumerate(pairs) if subset>>i&1]
        old,new=zip(*C)
        assert all(b and not a for a,b in C)==(all(new) and not any(old))
        assert all(a and not b for a,b in C)==(all(old) and not any(new))
    print('PASS all 15 nonempty sets of paired permission values, including dependent comparisons.')

