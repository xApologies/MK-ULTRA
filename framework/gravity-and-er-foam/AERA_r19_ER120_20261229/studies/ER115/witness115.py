"""ER115. Tagged sources, matched incidence, orientation and quotient descent."""
import json
from pathlib import Path
from itertools import product,combinations,permutations
import csv
ROOT=Path(__file__).resolve().parent


def subsets(s):
    for k in range(len(s)+1):
        for vals in combinations(s,k):yield set(vals)


def verify(r):
    if not __debug__:raise RuntimeError("Enable assertions.")
    contact=json.loads((ROOT/'contact.json').read_text())
    assert contact['construction']['fusion_relation_nonempty']
    assert not contact['construction']['empty_set_mutated']
    assert contact['formal_result']['physical_realization']=='NOT_CLAIMED'
    seeds=list(r['s2'].values())
    ep=r['ep']
    assert [e[1:] for e in ep]==[('q11',0,'q12',0),('q21',0,'q22',0),
                                  ('q11',1,'q21',1),('q12',1,'q22',1)]
    assert len({p for _,a,i,b,j in ep for p in ((a,i),(b,j))})==8
    # The numerical names 2 and 3 only enumerate the two E positions.
    # Both are adjacent to each N within its own square.
    inc={((s.name,k),(s.name,i)) for s in seeds for k in (2,3) for i in (0,1)}
    within={(u,v) for u,x in inc for v,y in inc if x==y}
    assert len(within)==16
    seen=0
    for S in subsets(list(range(4))):
        _,classes,labels=r['quotient'](seeds,ep,sorted(S))
        fib={v:frozenset(c) for c in classes for v in c}
        pairs=[c for c in classes if len(c)==2]
        tau={v:next(iter(set(c)-{v})) for c in pairs for v in c}
        assert len(tau)==2*len(S) and all(labels[v]=='N' and v!=tau[v] and
            tau[tau[v]]==v and fib[v]==fib[tau[v]] for v in tau)
        assert all(len(fib[v])==1 for v in labels if labels[v]=='E')
        assert all((fib[x]==fib[y]) == (x==y or tau.get(x)==y)
                   for x,y in product(labels,repeat=2))
        extra={(u,v) for u,x in inc for v,y in inc if tau.get(x)==y}
        after={(u,v) for u,x in inc for v,y in inc if fib[x]==fib[y]}
        assert after==within|extra and not extra&within and len(extra)==8*len(S)
        for idx,(_,a,i,b,j) in enumerate(ep):
            assert ((a,i) not in tau and (b,j) not in tau)==(idx not in S)
            if idx in S:
                assert tau[a,i]==(b,j)
                assert len({(u,v) for u,v in extra if u[0]==a and v[0]==b})==4
        seen+=1
    assert seen==16
    print("PASS 16 R10 subregistries. Matched tags form the unique other-preimage involution. Each join adds 8 projected cross-host pairs.")
    A,B=('q11',0),('q12',0)
    ab={(u,v) for u,x in inc for v,y in inc if (x,y)==(A,B)}
    assert len(ab)==4 and all((v,u) not in ab for u,v in ab)
    occ={h:[h+'['+str(i)+str(j)+']' for i,row in enumerate(contact['input_'+h]['matrix'])
            for j,z in enumerate(row) if z=='E'] for h in 'AB'}
    assert occ==dict(A=['A[00]','A[11]'],B=['B[01]','B[10]'])
    with (ROOT/'P1_pairs.tsv').open(encoding='utf-8') as f:rows=list(csv.DictReader(f,delimiter='\t'))
    assert [(x['entry'],x['exit']) for x in rows]==[p for h,k in ['AB','BA'] for p in product(occ[h],occ[k])]
    for x in rows:
        assert x['same_tag_walk']=='no' and x['quotient_walk']=='yes'
        assert x['middle_comparison']==('R_AB' if x['entry'][0]=='A' else 'converse')
        assert x['operative_permission']=='undetermined'
    print("PASS eight labeled P1 comparisons. R05 ordered token gives 4 structural A-to-B comparisons. The other 4 use its converse.")
    allsets=list(subsets([0,1,2,3]))
    for U,V in product(allsets,repeat=2):
        upper=[Z for Z in allsets if U<=Z and V<=Z]
        lower=[Z for Z in allsets if Z<=U and Z<=V]
        assert U|V==set.intersection(*upper)
        assert U&V==set.union(*lower)
        assert len(U^V)==len(V-U)+len(U-V)
        assert min(len(Z-U)+len(Z-V) for Z in upper)==len(U^V)
        assert min(len(U-Z)+len(V-Z) for Z in lower)==len(U^V)
    print("PASS least common extension and greatest common restriction for all 256 pairs of exit sets.")

