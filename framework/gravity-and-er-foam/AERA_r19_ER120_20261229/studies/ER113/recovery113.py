"""ER113. Conditional recovery in the directed four-host projection.

A first A->B action is assumed completed. No one of the subsequent supports
is chosen. This finite projection would need a source justification before
it could replace the fully decorated History graph. The diagnostic concerns
traversability of a tagged step, not the amount or ancestry of a payload.
"""
from collections import Counter
from itertools import permutations,product


def backward(V,E,T):
    W=set(T)
    while True:
        new=W|{u for u,v in E if v in W}
        if W==new:return W
        assert len(W)<len(new)<=len(V)
        W=new


def via_simple_path(V,E,s,T):
    # Deleting loops from a shortest witness is valid on this fixed graph.
    for k in range(len(V)):
        for suffix in permutations(sorted(set(V)-{s}),k):
            path=(s,)+suffix
            if path[-1] in T and all(x+y in E for x,y in zip(path,path[1:])):
                return True
    return False


def verify(ep=None):
    if not __debug__: raise RuntimeError('Enable assertions.')
    V='ABCD'
    forward=('AB','DC','AD','BC')
    if ep is not None:
        names={'q11':'A','q12':'B','q22':'C','q21':'D'}
        assert [(p,names[x]+names[y],i,j) for p,x,i,y,j in ep]==[
            ('p1','AB',0,0),('p2','DC',0,0),('p3','AD',1,1),('p4','BC',1,1)]
    arcs=forward+tuple(e[::-1] for e in forward)
    assert len(set(arcs))==8
    cases=Counter()
    targets=0
    for keep in product((False,True),repeat=len(arcs)):
        E={e for e,b in zip(arcs,keep) if b}
        for subset in product((False,True),repeat=len(V)):
            T={v for v,b in zip(V,subset) if b}
            W=backward(V,E,T)
            assert W=={s for s in V if via_simple_path(V,E,s,T)}
            starts={v for u,v in E if u=='B' and v in W}
            assert ('B' in W)==('B' in T or bool(starts))
            targets+=1
        # Scoped claim with sole recovery target A, no waits or extra actions.
        W=backward(V,E,{'A'})
        options={u+v for u,v in E if u=='B' and v in W}
        direct='BA' in E
        outer={'BC','CD','DA'}<=E
        can_return='B' in W
        via_p4='BC' in options
        forced=options=={'BC'}
        assert can_return==(direct or outer)
        assert via_p4==(outer or {'BC','CB','BA'}<=E)
        assert forced==(not direct and outer)
        assert forced==(not direct and can_return)
        if not can_return:cases['no_return']+=1
        elif forced:cases['P4_only']+=1
        elif via_p4:cases['both']+=1
        else:cases['reverse_only']+=1
    assert targets==4096
    assert dict(cases)==dict(no_return=112,P4_only=16,both=40,reverse_only=88)
    print('PASS reverse reachability against direct path search, 256 supports x 16 target sets.')
    print('PASS sole recovery target A, admissible first moves of returning walks.',sorted(cases.items()))
    print('Scope: fixed complete four-host projection, with no other moves. No physical graph or recovery assumed.')


if __name__=='__main__':verify()
