"""Finite branch checks for ER106.

These utilities test supplied records. None means unknown. No function
generates a physical lift, names a receiver or turns an unknown into an edge.
"""
from itertools import product, permutations
from collections import Counter
from math import prod,factorial
from dataclasses import dataclass,replace
from pushout import mirror,port,SEAMS

def conjunction(xs):
    xs=tuple(xs)
    if not all(x is None or type(x) is bool for x in xs):
        raise TypeError('True, False or None required')
    if False in xs:return False
    return None if None in xs else True

def agree(a,b):
    return None if a is None or b is None else a==b

def verdict(paths,*,exhaustive):
    """Existence, never physical branch selection. Each column belongs to one row."""
    outcomes=[conjunction(row) for row in paths]
    if True in outcomes:return 'witnessed'
    if exhaustive is True and all(x is False for x in outcomes):return 'excluded'
    return 'unresolved'

def matchings(B,C):
    """All record-preserving bijections under literal common-record equality."""
    if len(B)!=2 or len(C)!=2:raise ValueError('two records per seed required')
    if any(x is None for x in (*B,*C)):return None
    return [p for p in permutations(range(2)) if all(B[j]==C[p[j]] for j in range(2))]

@dataclass(frozen=True)
class State:
    port:str
    history:tuple
    origin:object
    chi:object
    residue:object
    identity:object
    context:object

@dataclass(frozen=True)
class Step:
    before:State
    after:State
    event:object
    # These values must be supported by the operative realization.
    inherited_chi:object
    transported_witness_class:object
    typed:bool|None
    available:bool|None
    selected:bool|None
    closure:bool|None
    history_admitted:bool|None

def check_record(start,steps,receiver):
    """One special certificate format, one exact History event per edge.

    Scope: a B0 start and the displayed two-edge internal branch followed
    by a seam event. All records must already be comparable and canonical.
    The explicit before/after equality is the actual-state join convention.
    Alternative representatives and joint events require separate proof.
    Inputs from the caller must establish classes, gates and context validity.
    """
    if len(steps)!=3: raise ValueError('three stages expected')
    if any(any(getattr(s,k) is None for k in State.__annotations__)
           for s in [start]+[t for step in steps for t in (step.before,step.after)]):
        return None
    if any(s.before.context is None or s.after.context is None or s.event is None
           or s.before.history is None or s.after.history is None for s in steps):
        return None
    checks=[start.port=='B0',steps[0].after.port in ('B10','B01'),
            steps[1].after.port=='B1',steps[2].after.port=='C1']
    state=start
    for s in steps:
        out=s.after
        checks.extend([state==s.before,
                agree(out.origin,start.origin),agree(out.residue,start.residue),
                agree(out.chi,s.inherited_chi),
                agree(out.identity,s.transported_witness_class),
                agree(out.identity,start.identity),
                out.history==state.history+(s.event,),
                s.typed,s.available,s.selected,s.closure,s.history_admitted])
        state=out
    if receiver is None:checks.append(None)
    else:
        # Receiver comparison under the supplied common class convention.
        checks.extend([agree(getattr(state,k),getattr(receiver,k)) for k in
                       ('port','origin','chi','residue','identity','context')])
    return conjunction(checks)

def tests():
    E_AC=((0,0),(1,1))
    E_B=((0,1),(1,0))
    subsets=[{q for q,bit in zip(E_AC,bits) if bit} for bits in product((0,1),repeat=2)]
    tally=Counter()
    for U,V in product(subsets,repeat=2):
        reachable={mirror(a) for a in U}
        good={u for u in E_B if u in reachable and mirror(u) in V}
        assert len(good)==len(U&V)
        assert {mirror(u) for u in good}==U&V
        tally[len(good)]+=1
    assert tally=={0:9,1:6,2:1}
    assert {mirror((0,0))}.isdisjoint({mirror((1,1))})
    print('PASS 16 entry/receiver subsets, 9 incompatible, 6 unique, 1 ambiguous under mirror passage')
    # Equal-value fiber counts and preservation on 4 interacting seeds.
    n=t=0
    for labels in product(range(3),repeat=8):
        rec=[labels[k:k+2] for k in range(0,8,2)]
        tables=[matchings(rec[i],rec[(i+1)%4]) for i in range(4)]
        for i,T in enumerate(tables):
            a,b=map(Counter,(rec[i],rec[(i+1)%4]))
            expected=0 if a!=b else prod(factorial(k) for k in a.values())
            assert len(T)==expected
        for maps in product(*tables):
            for v in range(2):
                end=v
                for m in maps:end=m[end]
                assert rec[0][end]==rec[0][v]
                if rec[0][0]!=rec[0][1]:
                    assert end==v
                    t+=1
        n+=1
    assert matchings((None,'v'),('u','v')) is None
    assert len(matchings(('E','E'),('E','E')))==2 and t==96
    print('PASS',n,'four-seed record assignments,',t,'separated return tests, ambiguous and missing cases')
    # Frozen §31.144, on the two abstract marks only.
    arcs={('00','10'):(0,1),('00','01'):(0,1),('10','11'):(1,0),('01','11'):(0,1)}
    for start in (0,1):
        arrived=[arcs[v,'11'][arcs['00',v][start]] for v in ('10','01')]
        assert arrived==[1-start,start]
        for receiver in (0,1):
            assert sum(x==receiver for x in arrived)==1
    print('PASS both inputs and receiving marks on the frozen directed-square counterexample')
    # B0 and B1 are fixed by transpose, occupied corners exchanged.
    flip=lambda xy:xy[::-1]
    assert all(flip(u)==u for u in ('00','11'))
    assert all(flip(u)!=u for u in ('10','01'))
    def act(pair):
        s,xy=pair
        return (s,flip(xy) if s=='B' else xy)
    assert act(('B',(1,0)))==('B',(0,1))
    for word in permutations(SEAMS):
        assert tuple(tuple(map(act,e)) for e in word)==word
    print('PASS reduced B symmetry exchanges corners while fixing all 24 seam orders')
    # Enumerate the two B histories and every partial permission and output
    # on each. None is missing, X is explicitly excluded, 0/1 are results.
    possible=(None,'X',0,1)
    for x,y in product(possible,repeat=2):
        descends=(x==y)
        assert descends==any(x==v and y==v for v in possible)
    assert verdict([(True,False),(False,True)],exhaustive=True)=='excluded'
    assert verdict([(True,None),(False,True)],exhaustive=True)=='unresolved'
    assert verdict([(False,)],exhaustive=False)=='unresolved'
    assert verdict([(True,True),(False,None)],exhaustive=False)=='witnessed'
    print('PASS same-record join, counterexample to mixing gates, and partial information')
    # Symbolic controls. No physical issuer is implied. All successful
    # assertions are stipulated solely for this certificate checker test.
    x=State('B0',('entry',),'origin','hB','rho','id','pre')
    for mid in ('B10','B01'):
        edges=[]
        a=x
        for i,u in enumerate([mid,'B1','C1']):
            e=(a.port,u)
            b=State(u,a.history+(e,),'origin','hC' if i==2 else 'hB','rho','id',u)
            edges.append(Step(a,b,e,b.chi,'id',True,True,True,True,True))
            a=b
        target=State('C1',(),'origin','hC','rho','id','C1')
        assert check_record(x,edges,target) is True
        assert check_record(x,edges,None) is None
        assert check_record(x,edges,replace(target,identity='other')) is False
        for i in range(3):
            e=edges[i]
            for k in ('available','selected','closure','typed','history_admitted'):
                for bit in (False,None):
                    test=edges.copy();test[i]=replace(e,**{k:bit})
                    assert check_record(x,test,target) is bit
            for k in ('origin','residue','identity','history','chi'):
                test=edges.copy()
                edit=replace(e.after,**{k:('altered',) if k=='history' else 'altered'})
                test[i]=replace(e,after=edit)
                if i<2:test[i+1]=replace(test[i+1],before=edit)
                assert check_record(x,test,target) is False
        # A fresh representative at B1 with different context cannot be spliced.
        test=edges.copy()
        test[2]=replace(test[2],before=replace(test[2].before,context='different'))
        assert check_record(x,test,target) is False
    print('PASS forward witness-chain controls on both turns, wrong receiver, prefix defects and substituted arrival')

if __name__=='__main__':tests()
