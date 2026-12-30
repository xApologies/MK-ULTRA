"""Visible, witness and execution checks for the scoped ER143 recovery criteria."""
import json
from itertools import product
from pathlib import Path
base=Path(__file__).resolve().parent/"qmo"

def data(name):
    return json.loads((base/name).read_text(encoding="utf-8"))
objects=data('QMO_OBJECT_REGISTRY.json')['objects']
ledger=data('QMO_LEDGER_REGISTRY.json')['entries']
keys=[r['ledger_id'] for r in ledger]
refs=[p.split('#',1)[1] for r in objects for p in r['provenance'] if p.startswith('QMO_LEDGER_REGISTRY.json#')]
assert len(refs)==99 and len(set(refs))==79
assert all(keys.count(k)==1 for k in refs)
print('99 S37 ledger references resolve to 79 entries. These describe model provenance.')
ce=data('COUNTEREXAMPLE_CE_RW_001.json')
a,b=ce['fine_lineages'].values()
assert {k for k in a if a[k]!=b[k]}=={'history','history_token'}
assert set(a)==set(b)
print('CE-RW-001. Same formal endpoints, readout, identity class, witness class, residue and root. Distinct History and History token.')
# Three matched records. The empty context has identical answers.
# g is a single typed extension. It may have two outcomes or be unavailable.
def eq_pair(i,j,T):
    return None in (T[i],T[j]) or T[i]==T[j]
def eq_fix(i,j,T):
    return T[i]==T[j]
def transitive(T,eq):
    return all(not (eq(i,j,T) and eq(j,k,T)) or eq(i,k,T) for i,j,k in product(range(len(T)),repeat=3))
T=('a',None,'c')
assert eq_pair(0,1,T) and eq_pair(1,2,T) and not eq_pair(0,2,T)
for n in range(1,4):
    ts=list(product(('a','c',None),repeat=n))
    counter=[t for t in ts if not transitive(t,eq_pair)]
    assert len(counter)==(6 if n==3 else 0)
    assert all(transitive(t,eq_fix) for t in ts)
    assert all(transitive(t,eq_pair) for t in ts if None not in t)
print('Shared-only comparison. Of 27 partial single-extension assignments to 3 histories, 6 violate transitivity. No violations at 1–2 histories. Domain-aware comparison passes all 39.')

# Concrete typed composition including identities. A pair (source,word) has
# its target determined by the word, or by its source for an empty word.
objects=('X','Y','Z')
edges={'a':('X','Y'),'b':('X','Y'),'c':('X','Y'),'g':('Y','Z')}
def src(p):return p[0]
def dst(p):return edges[p[1][-1]][1] if p[1] else p[0]
E={(x,'') for x in objects}|{(x,k) for k,(x,y) in edges.items()}|{('X','ag'),('X','cg')}
def compose(u,v):
    if u is None or v is None or dst(u)!=src(v):return None
    z=src(u),u[1]+v[1]
    return z if z in E else None
for u,v,w in product(E,repeat=3):
    assert compose(compose(u,v),w)==compose(u,compose(v,w))
for u in E:assert compose((src(u),''),u)==compose(u,(dst(u),''))
def answer(h):
    if h is None:return None
    return {'ag':'alpha','cg':'gamma'}.get(h[1],'same')
def answers(h):
    return {(l,r):answer(compose(compose(l,h),r)) for l,r in product(E,repeat=2) if dst(l)==src(h) and dst(h)==src(r)}
def shared(x,y):
    a,b=answers(x),answers(y)
    assert a.keys()==b.keys()
    return all(a[k]==b[k] for k in a if None not in (a[k],b[k]))
a,b,c=[('X',q) for q in 'abc']
assert shared(a,b) and shared(b,c) and not shared(a,c)
assert len(answers(a))==2 and answers(a)!=answers(b)!=answers(c)
# Every total context answer includes execution. Substitution must preserve it.
def congruent(x,y):
    if None in (x,y):return x==y
    return (src(x),dst(x))==(src(y),dst(y)) and answers(x)==answers(y)
for x,y,z in product(E,repeat=3):
    if congruent(x,y):
        assert congruent(compose(z,x),compose(z,y))
        assert congruent(compose(x,z),compose(y,z))
print('PASS Typed counterexample with 9 records including identities. Both partial bracketings agree on all 729 triples. The guarded test respects substitution on both sides.')

