"""ER120. Conditional environment-address checks, no assignment to the P1 contact.
The anonymous labels in the trial sets test information loss only.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import json

D=Path(__file__).resolve().parent
def check_records(records):
    def registry(name):
        p=Path(records)/('HIGGS_WORK_'+name+'_REGISTRY.json')
        return json.loads(p.read_text(encoding='utf-8'))
    edges=registry('EDGE')['edges']
    obj={entry['canonical_handle']:entry for entry in registry('OBJECT')['objects']}
    eq={entry['equation_handle']:entry for entry in registry('EQUATION')['equations']}
    key='@environment_address_space'
    reads={(v['relation'],v['target']) for v in edges if v['source']==key}
    assert reads=={('READS','@'+name) for name in ('environment','chirality','resolution','bandwidth')}
    assert {(e['source'],e['relation']) for e in edges if e['target']==key}=={('@native_higgs_order_field','DOMAIN')}
    assert 'inherited organization, chirality, Resolution, Bandwidth, and recursive ordering are jointly readable' in obj[key]['definition']
    assert eq['EQ-H001']['expression'].startswith('H_nat : A_E -> N_H')
    assert eq['EQ-H003']['owner']=='@conditioned_lock_selector'
    print('PASS archived Higgs schema. Five jointly readable address roles, four registry READS edges, and an address-to-order field type.')

def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    # Two possible local records. Each of the five named roles could be available
    # in neither, in the first, in the second, or in both. These are formal masks.
    all_roles=set(range(5))
    count=Counter()
    for flags in product(range(4),repeat=5):
        A={i for i,v in enumerate(flags) if v&1}
        B={i for i,v in enumerate(flags) if v&2}
        assert (A|B==all_roles)==(0 not in flags)
        if A|B==all_roles:
            count[int(A==all_roles)+int(B==all_roles)]+=1
    assert count=={0:180,1:62,2:1}
    print('PASS 1,024 abstract pairs of readability masks. Of 243 covering all five roles jointly by union, 180 have no complete individual record, 62 one, 1 both.')
    # Figure 5.9 supplies only a control for a single fixed state. No mass, distance,
    # order value or stabilization is applied to Genesis here.
    status=('vacuum','knot','knot','vacuum')
    assert len({status[i] for i in range(4)})==2
    assert status[1]==status[2] and status[0]!=status[1]
    # Distinct abstract addresses with repeated order permitted by Fig 5.1.
    # Trial map below is not a reconstruction of either figure's actual addresses.
    orders=(0,0,1,2)
    pairs=tuple(product(range(len(orders)),repeat=2))
    diag={p for p in pairs if p[0]==p[1]}
    same_order={p for p in pairs if orders[p[0]]==orders[p[1]]}
    same_result={p for p in pairs if status[orders[p[0]]]==status[orders[p[1]]]}
    assert diag<same_order<same_result<set(pairs)
    false=0
    for flags in product((False,True),repeat=len(pairs)):
        C={p for p,b in zip(pairs,flags) if b}
        possible=[bool(C&K) for K in (diag,same_order,same_result)]
        forced=[bool(C) and C<=K for K in (diag,same_order,same_result)]
        assert possible==sorted(possible) and forced==sorted(forced)
        if not C:assert not any(possible+forced)
        for K,can,must in zip((diag,same_order,same_result),possible,forced):
            assert can==any(p in K for p in C)
            assert must==(bool(C) and all(p in K for p in C))
        if {a for a,b in C}&{b for a,b in C} and not possible[0]:false+=1
    assert false>0
    print('PASS 65,536 abstract joint candidate relations. Equal address implies equal order, which implies equal status at fixed input. Both converses fail in the trial. Marginal intersection alone can mislead.')
if __name__=='__main__':verify()
