"""ER182. Inference tests on declared observations only, with no P1 admissions."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
import ast,json
import returns182,excursion182,witness182

base=Path(__file__).resolve().parent
C=range(1,7)

def source_checks():
    contact=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    assert contact['construction']['fusion_relation_nonempty'] is True
    assert contact['construction']['empty_set_mutated'] is False
    assert contact['input_A']['matrix']==[['E','N'],['N','E']]
    assert contact['input_B']['matrix']==[['N','E'],['E','N']]
    def cube(c):return {tuple(x+y for x,y in zip(c,v)) for v in product((0,1),repeat=3)}
    q,s,b,u=(0,0,0),(0,-1,0),(-1,0,0),(0,0,1)
    A,B,X=map(cube,(s,(-1,0,-1),(-1,-1,0)))
    assert A&B=={q} and not ({s,b}<=A or {s,b}<=B)
    assert {b,s,u}<=X
    lift=(base/'qmo/08_CHROMATIC_SET_LIFT.md').read_text(encoding='utf8')
    assert 'History is lifted simultaneously' in lift and 'a,b,R[a,b],R[b,a]' in lift
    print('PASS Registered contact, conditional placement, and ordered slots with simultaneous History lift.')
    # Inspect the published example without executing any archived module.
    t=ast.parse((base/'qmo/R09_ROUTE_HOLONOMY_VERIFIER.py.txt').read_text(encoding='utf8'))
    def ret(name):
        fn,=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name==name]
        assert len(fn.body)==1 and isinstance(fn.body[0],ast.Return)
        return ast.unparse(fn.body[0].value)
    assert ret('transport_prov')=='Augmented(x.F, x.history + route)'
    assert ret('read_RH')=='(read_R3(x), x.history)'
    assert ret('read_R3')=='(x.F.carrier, x.F.ordered_sources, x.F.chirality, x.F.seam, x.F.opposition, x.F.balance, x.F.content)'
    routes={v.targets[0].id:ast.literal_eval(v.value) for v in t.body if isinstance(v,ast.Assign)
            and isinstance(v.targets[0],ast.Name) and v.targets[0].id in ('p1','p2','loop')}
    assert routes['p1']!=routes['p2'] and len(routes['p1'])==len(routes['p2'])==2 and routes['loop']==('U_to_V','V_to_U')
    f='F_AB'
    projected=[(f,word) for word in (routes['p1'],routes['p2'],routes['loop'],())]
    assert len(set(projected))==4 and len({r[0] for r in projected})==1
    print('PASS R09 archived read and transport signatures. Two route words, the loop and empty word differ at RH, agree on the common Fusion projection.')

def swap_checks():
    def flip(p):return p[1],p[0]
    def swap(w):return tuple(map(flip,w))
    pairs=list(product(C,repeat=2))
    assert len(set(map(flip,pairs)))==36
    assert sum(flip(p)==p for p in pairs)==6
    assert all(flip(flip(p))==p for p in pairs)
    assert len({tuple(sorted(p)) for p in pairs})==21
    for x,y,z in product(pairs,repeat=3):
        w=(x,y,z)
        assert swap(swap(w))==w
        assert swap(w)==swap((x,))+swap((y,z))
        assert tuple(f[1] for f in swap(w))==tuple(f[0] for f in w)
    print('PASS Swap on all 36 ordered profiles. Six diagonal, 30 off diagonal. Order preserved for all 46,656 three-snapshot words.')

def words():
    # A label-only read deletes the token, position and stage.
    # The fully decorated reverse view in this test preserves those fields.
    records=[]
    for origin,idx,stage,kind in product(('X','parallel'),(0,1),('transport','closure'),('return','only-X')):
        d=(4,5,4) if kind=='return' else (4,4,4)
        trace=tuple((z,2) for z in d)
        records.append((origin,idx,stage,kind,trace))
    def flip(record):
        return record[:-1]+(tuple((a,d) for d,a in record[-1]),)
    assert all(flip(flip(r))==r for r in records)
    full=list(map(flip,records))
    assert len(set(full))==16
    assert len({r[-1] for r in full})==2
    assert len({(r[-1][0],r[-1][-1]) for r in full})==1
    for row in full:
        slots=[d for a,d in row[-1]]
        assert (len(set(slots))>1 and slots[-1]==slots[0])==(row[3]=='return')
    print('PASS Diagnostic projections. 16 occurrence/position/stage/path records, two value words, one endpoint pair.')

def charts(a,b,c,d):
    return ((a,b),(a,d),(c,b))
def common(a,b,c,d):
    return (a+b)//2==(a+d)//2==(c+b)//2
def recover_bag(bag):
    # A repeats its first coordinate with X and its second coordinate with Y.
    first,second=map(Counter,zip(*bag))
    a=next(x for x,n in first.items() if n>=2)
    b=next(x for x,n in second.items() if n>=2)
    c,=(first-Counter({a:2})).elements()
    d,=(second-Counter({b:2})).elements()
    return a,b,c,d

def anonymous():
    for limited in (False,True):
        groups=defaultdict(list)
        bags=set()
        for r in product(C,repeat=4):
            if limited and not common(*r):continue
            triple=charts(*r)
            bag=tuple(sorted(triple))
            assert recover_bag(bag)==r
            assert bag not in bags
            bags.add(bag)
            groups[frozenset(triple)].append(r)
        census=Counter((len(s),len(v),len({r[3] for r in v})) for s,v in groups.items())
        assert census==Counter({(1,1,1):36,(2,2,1):15,(2,2,2):15,(3,1,1):25} if limited else
                               {(1,1,1):36,(2,2,1):90,(2,2,2):90,(3,1,1):900})
        print('PASS', 'common toy readout' if limited else 'full six-basin assignments',
              len(bags),'multisets,',len(groups),'sets,',census[2,2,2],'sets ambiguous for d.')
    # When b is fixed, equality of the set of second coordinates tests equality of d.
    for b,x,y in product(C,repeat=3):assert ({b,x}=={b,y})==(x==y)
    # Test a variable-b counterexample under the three common color constraints.
    arr=[[(2,4,2,d) for d in (4,5,4)],[(2,b,2,4) for b in (4,5,4)]]
    assert all(common(*r) for seq in arr for r in seq)
    def projected(z):return tuple(frozenset(charts(*r)) for r in z)
    assert projected(arr[0])==projected(arr[1])
    assert [len({r[3] for r in seq}) for seq in arr]==[2,1]
    print('PASS Fixed-t set test and variable-t counterexample with equal sets at all cuts.')

def verify():
    source_checks()
    swap_checks()
    words()
    witness182.run()
    anonymous()
    excursion182.verify()
    returns182.run()
    print('PASS Conditional information results. No identification of a P1 generator, causality, closure action or authorized read inferred.')
if __name__=='__main__':verify()
