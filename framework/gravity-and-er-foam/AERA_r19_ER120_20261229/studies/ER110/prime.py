"""Finite ER110 checks. Only the first graph encodes the supplied R01 tuple.
Other graphs implement conditional tests, with no dynamics or tie-break added.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import json

def reach(edges, start):
    seen={start}
    while True:
        new=seen|{b for a,b in edges if a in seen}
        if new==seen:return seen
        seen=new

def relation_check(witness):
    d=json.loads(Path(witness).read_text())
    # A field is an argument, including a compound host-and-port field.
    a,b=(f"({x['name']},{x['interface_locus']})" for x in (d['input_A'],d['input_B']))
    fields=('q',a,b,d['relative_orientation']['symbol'],'FUSE')
    assert d['construction']['fusion_relation']=='eta_star=('+','.join(fields)+')'
    assert d['construction']['fusion_relation_nonempty']
    # T3. One tuple constructor, five typed arguments, five positions, one statement.
    pos=tuple('arg'+str(i) for i in range(1,6))
    relation='tuple_relation'
    statement='eta_star'
    edges=[*zip(fields,pos),*((x,relation) for x in pos),(relation,statement)]
    verts=set().union(*map(set,edges))
    assert (len(verts),len(edges))==(12,11)
    assert tuple(next(x for x,y in edges if y==p) for p in pos)==fields
    assert reach(edges,statement)=={statement}
    assert len(set(edges))==11
    assert all(statement in reach(edges,x) for x in verts)
    assert all(not (reach(edges,x)-{x})&set(fields) for x in fields)
    # Test every on/off subgraph even though no concrete activation is supplied.
    # General filters on words can only remove more paths.
    for active in product((False,True), repeat=len(edges)):
        sub=[e for e,k in zip(edges,active) if k]
        assert b not in reach(sub,a)
        assert a not in reach(sub,b)
        assert reach(sub,statement)=={statement}
    print('PASS T3 five-field encoding: 12 nodes, 11 incidences. No port-to-port path or statement exit in any of 2048 subgraphs.')

def lift_check():
    # Grant two directions for comparison, with distinct names. Use both only
    # in the conditional test. The projection of a path does not prove admission.
    arrows={'+':('A0','B0'),'-':('B0','A0')}
    register={'A0':'q','B0':'q'}
    coarse={k:(register[a],register[b]) for k,(a,b) in arrows.items()}
    def run(edges,start,word):
        x=start
        for e in word:
            if edges[e][0]!=x:return None
            x=edges[e][1]
        return x
    for n in range(1,9):
        words=list(product(arrows,repeat=n))
        assert all(run(coarse,'q',w)=='q' for w in words)
        lifted=[w for w in words if run(arrows,'A0',w)]
        assert lifted==[tuple(('+-'*n)[:n])]
        assert run(arrows,'A0',lifted[0])==('B0' if n%2 else 'A0')
    print('PASS conditional two-direction comparison through length 8. All quotient words are loops. Exactly one alternating word per length lifts from A0.')

def closure_check():
    # Minimal required extensions to an otherwise fixed contact graph.
    # Here the two labels denote extra hypotheses, not admitted generators.
    exits=[frozenset(s for s,b in zip('uv',bits) if b) for bits in product((0,1),repeat=2)]
    admissible=[x for x in exits if x]
    minimal=[x for x in admissible if not any(y<x for y in admissible)]
    assert len(minimal)==2 and not frozenset.intersection(*admissible)
    assert not any(all(x<=y for y in admissible) for x in admissible)
    print('PASS D10 example. An either-exit requirement has two minimal solutions and no least one.')

def membership_check(witness):
    # T5 applied to the two labels, before lifting back to addresses.
    d=json.loads(Path(witness).read_text())
    N=frozenset()
    labels={'N':N,'E':frozenset([N])}
    pure={(x,y) for x in labels for y in labels if labels[x] in labels[y]}
    assert pure=={('N','E')}
    B=d['input_B']['matrix']
    lab={str(i)+str(j): B[i][j] for i,j in product((0,1), repeat=2)}
    present={(x,y) for x in lab for y in lab if (lab[x],lab[y]) in pure}
    pred={y:frozenset(x for x,z in present if z==y) for y in lab}
    assert len(present)==4
    assert {y for x,y in present if x=='00'}=={'01','10'}
    assert pred['01']==pred['10']==frozenset({'00','11'})
    assert pred['00']==pred['11']==frozenset()
    assert len(set(pred.values()))==2
    print('PASS conditional pure membership: one N-to-E label edge, two targets in B above q. The four-site pullback has two predecessor profiles and fails extensionality.')

def cycle_check(witness):
    # Conditional diagnostic of r19 §§34.13–16 on the R10 C4, not C01.
    # Seed order A,B,C,D. Edge order AB,BC,CD,DA. Copied hands L,R,L,R.
    bits=list(product((0,1),repeat=4))
    def delta(x):
        return tuple(x[i]^x[(i+1)%4] for i in range(4))
    n=Counter(delta(x) for x in bits)
    assert all(n[f]==(2 if sum(f)%2==0 else 0) for f in bits)
    hands=(0,1,0,1)
    preserve=[x for x in bits if delta(tuple(xi^hi for xi,hi in zip(x,hands)))==(1,)*4]
    assert preserve==[(0,)*4,(1,)*4]
    assert {delta(x) for x in preserve}=={(0,)*4}
    # Additional condition: change hands only by exchanging the two R01
    # templates in their current charts. Keep all old seam loci in place.
    # A,C have N at 01,10. B,D have N at 00,11 in the inherited register.
    d=json.loads(Path(witness).read_text())
    templates=(d['input_A']['matrix'],d['input_B']['matrix'])
    def nulls(matrix):
        return {(i,j) for i,j in product((0,1),repeat=2) if matrix[i][j]=='N'}
    slots=tuple(nulls(templates[h]) for h in hands)
    assert slots==({(0,1),(1,0)},{(0,0),(1,1)})*2
    def kept(x):
        return sum(len(slots[i]&nulls(templates[h^x[i]])) for i,h in enumerate(hands))
    fixed=[x for x in bits if kept(x)==8]
    assert fixed==[(0,)*4]
    assert kept((1,)*4)==0
    assert Counter(kept(x) for x in bits)=={8:1,6:4,4:6,2:4,0:1}
    assert sum(1 for x in bits if x[0]==x[1]==0)==4
    hard=[x for x in bits if delta(x)[0]]
    soft=Counter(delta(x)[1:] for x in hard)
    assert soft=={(1,0,0):2,(0,1,0):2,(0,0,1):2,(1,1,1):2}
    print('PASS conditional C4 seam test. Eight even patterns have two fillings each. Keeping every old mirror pair forces zero coboundary. A hard AB permits each singleton soft violation or all three.')

    print('PASS conditional template exchange with fixed loci: only no swaps retain all eight original N slots. A global swap retains zero.')

def verify(witness=None):
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    if witness is None:
        witness=Path(__file__).with_name('contact.json')
    relation_check(witness)
    membership_check(witness)
    lift_check()
    closure_check()
    cycle_check(witness)
if __name__=='__main__':verify()
