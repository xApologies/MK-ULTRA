"""Small exact checks of ER168. Synthetic controls do not instantiate a P1 transport."""
import json, io, runpy, contextlib
from pathlib import Path
from itertools import product, permutations, combinations
from collections import Counter
from dataclasses import dataclass
base=Path(__file__).resolve().parent
def all_maps(n):
    return product(range(n), repeat=n)
def masks(n,nonempty=False):
    for k in range(int(nonempty),1<<n):
        yield frozenset(i for i in range(n) if (1<<i)&k)
def partitions(n):
    # Restricted growth strings with their first class numbered zero.
    def visit(p):
        if len(p)==n:
            yield p
            return
        for k in range(max(p,default=-1)+2):
            yield from visit(p+(k,))
    yield from visit(())
def supports():
    seed=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    B=seed['input_B']['matrix']
    A=seed['input_A']['matrix']
    assert B==[['N','E'],['E','N']] and A==[['E','N'],['N','E']]
    v=list(product(range(2),repeat=2))
    edges=[(i,j) for i,a in enumerate(v) for j,b in enumerate(v) if sum(x!=y for x,y in zip(a,b))==1]
    b0,b1=v.index((0,1)),v.index((1,0))
    assert (b1,b0) not in edges
    mid={j for i,j in edges if i==b1 and (j,b0) in edges}
    assert mid=={0,3}=={i for i,(r,c) in enumerate(v) if B[r][c]=='N'}
    assert not [(i,j) for i,j in edges if i not in mid and j not in mid]
    print('PASS R01. Fixed lower B has two occupied positions, no occupied side edges and two null intermediates.')
    # Recompute the source R17 enumeration in integer units of 1/7.
    report=(base/'qmo/ASTRAEUS_R17_R21_EXECUTION_UNTIL_FAILURE_20260827.md').read_text(encoding='utf8')
    assert '71680' in report and '1024' in report and '7' in report
    n=act=diag=stays=0
    def exact(z):return z[0]==z[3] and z[1]==z[2] and z[0]!=z[1]
    for z in all_grid():
        active=False
        for i,j in edges:
            for d in range(1,min(z[i],7-z[j])+1):
                y=list(z);y[i]-=d;y[j]+=d
                active=True;n+=1
                assert 0<=min(y)<=max(y)<=7 and sum(z)==sum(y)
                assert min(y[j],7-y[i])>=d
                if exact(z):
                    diag+=1;stays+=int(exact(y))
        act+=active
    assert (n,act,diag,stays)==(71680,4094,1024,0)
    print('PASS R17 White grid. 4,096 states, 71,680 directed moves, 4,094 active states, 1,024 departures from nonneutral exact diagonals, none stays diagonal.')
    # R16 scalar labels on an independently granted directed pair.
    count=switches=0
    for a,b in product(range(8),repeat=2):
        for d in range(min(a,7-b)+1):
            assert ((a-d,b+d)==(b,a))==(d==a-b)
            count+=d>0
            switches+=d==a-b and d>0
    assert (count,switches)==(140,28)
    for n in range(2,7):
        for perm in permutations(range(n)):
            if perm[1]!=0:continue
            cycle=[1];k=perm[1]
            while k!=1:
                assert k not in cycle
                cycle.append(k);k=perm[k]
            assert cycle[1]==0 and len(cycle)>=2 and (n!=2 or perm[0]==1)
    print('PASS R16 conditional label exchange. 28 of 140 positive grid moves exchange the labels. Permutation cycle control on two through six sites.')
def all_grid():
    yield from product(range(8),repeat=4)

def word_logic():
    cap=io.StringIO()
    with contextlib.redirect_stdout(cap):
        r09=runpy.run_path(str(base/'qmo/R09_ROUTE_HOLONOMY_VERIFIER.py.txt'))
    assert 'R09 VERIFIER PASS' in cap.getvalue()
    # Six basin labels. Profiles are ordered, never treated as physical IDs.
    alphabet='ROYGBV'
    names=list(product(alphabet, repeat=2))
    assert sum(pair==pair[::-1] for pair in names)==6
    for a,b in names:
        # Fixed labels carried by a swap vs a change at both stationary occupants.
        after_by_move=tuple({'m':a,'n':b}[i] for i in ('n','m'))
        after_by_label=tuple({'m':b,'n':a}[i] for i in ('m','n'))
        assert after_by_move==after_by_label==(b,a)
    print('PASS R34 ordered profile control. 30 unequal and 6 equal reversals. After-labels alone cannot identify which occupants moved.')
    # Feed distinct artificial occurrence references into the original R09 appender.
    # No physical admission or source binding is inferred from the appender.
    z=r09['x'];app=r09['transport_prov']
    n=0
    for size in range(9):
        for w in product((0,1),repeat=size):
            tokens=tuple(f'test-event-{i}-action-{v}' for i,v in enumerate(w))
            z1=app(z,tokens)
            assert r09['read_R3'](z)==r09['read_R3'](z1)
            assert r09['read_RH'](z1)[-1]==tokens
            assignment=('m','n') # order b1, b0
            for bit in w:
                if bit:assignment=assignment[::-1]
            assert (assignment[1]=='m')==bool(sum(w)%2)
            for i in range(size+1):
                assert app(app(z,tokens[:i]),tokens[i:])==z1
                assert sum(w)%2==(sum(w[:i])%2)^(sum(w[i:])%2)
                if sum(w[:i])%2:
                    stayed=all(sum(w[:j])%2 for j in range(i,size+1))
                    assert stayed==(not any(w[i:]))
            n+=1
    assert n==511
    # All nonempty sets of possible four-step actions, including correlated cases.
    ws=list(product((0,1),repeat=4))
    n=unique=0
    for subset in masks(len(ws),True):
        assumed={sum(ws[j])%2 for j in subset}
        ends={finish_pair(ws[j]) for j in subset}
        assert (len(ends)==1)==(len(assumed)==1)
        assert (ends=={0})==(assumed=={1})
        n+=1;unique+=len(ends)==1
    assert n==65535 and unique==510
    print('PASS R09 append and parity controls on 511 words, all prefix cuts and 65,535 nonempty families of four-stage placements. 510 families determine the final slot.')
def finish_pair(w):
    slot=1
    for a in w:
        if a:slot=1-slot
    return slot


def closure():
    # Every equivalence partition as protected fields and every two-valued locator.
    count=0
    for n in range(1,6):
        states=range(n)
        closures=[C for C in all_maps(n) if all(C[C[i]]==C[i] for i in states)]
        if n==2:assert set(closures)=={(0,0),(0,1),(1,1)}
        for d in partitions(n):
            allowed=[C for C in closures if all(d[C[i]]==d[i] for i in states)]
            for L in product(range(2),repeat=n):
                bad=[(i,j) for i,j in combinations(states,2) if d[i]==d[j] and L[i]!=L[j]]
                invariant=all(all(L[C[i]]==L[i] for i in states) for C in allowed)
                assert invariant==(not bad)
                if bad:
                    i,j=bad[0]
                    witness=tuple(j if k==i else k for k in states)
                    assert witness in allowed and L[witness[i]]!=L[i]
                count+=1
    print('PASS Idempotent closure theorem on all one- to five-state domains with every protection partition and binary locator.',count,'queries.')
def graph():
    # Use the actual scope of this predicate, no automatic equivalence of tokens.
    n=3;sub=list(masks(n))
    count=0
    for nu in partitions(n):
        for T,S in product(sub,repeat=2):
            vblocks=[({x for x in T if nu[x]==v},{y for y in S if nu[y]==v}) for v in set(nu)]
            union={(i,j) for i in T for j in S if nu[i]==nu[j]}
            assert all(i==j for i,j in union)==all(not A or not B or (A==B and len(A)==1) for A,B in vblocks)
            for J in range(1<<(n*n)):
                good=lambda a,b:bool(J&(1<<(n*a+b)))
                sound=all(good(i,j) for i,j in union)
                assert sound==all(all(good(i,j) for i in A for j in B) for A,B in vblocks)
                count+=1
    assert count==163840
    print('PASS Graph joins. All 163,840 combinations on three tokens over vertex partitions, target and source subsets and allowed interfaces.')
@dataclass(frozen=True)
class Site:
    context:str
    slot:int
    identity:str
    trail:tuple
    version:int
def source_cases():
    # These diagnostic records compare literal source keys without asserting a native event.
    # Equality is the strict-interface branch only. No native connector is assigned.
    b1=Site('B1',1,'m',(),0)
    raw=Site('B0',0,'m',(),1)
    closed=Site('B0',0,'m',('B',),2)
    other=Site('B1',1,'m',('B',),2)
    assert b1.identity==closed.identity==other.identity
    assert closed!=raw and closed!=other and closed.slot==raw.slot
    assert {s for s in [raw,closed,other] if s==closed}=={closed}
    for c in (closed,other):
        assert tuple(i for i,x in enumerate((closed,other)) if x.context==c.context)==(c.slot,)
    # Vertical closure of a host that guarantees only class and history.
    hosts=[Site('B',s,'m',('B',),2) for s in (0,1)]
    view=lambda o:(o.context,o.identity,o.trail,o.version)
    assert len(set(map(view,hosts)))==1
    assert len({x.slot for x in hosts})==2
    for z in hosts:
        guard=tuple(z.slot==i for i in (0,1))
        assert sum(guard)==1 and guard[z.slot]
    # Two equal-looking arrivals for which only the actual ordered one matches.
    alias=Site('B0',0,'m',('another B',),2)
    assert alias.slot==closed.slot and alias.identity==closed.identity and alias!=closed
    # Simulate a relation-level join with independently keyed restrictions.
    # Empty intersection means there is no common event at the considered stage.
    sources={('A',1,0),('B',1,1)}
    witnesses={('A',1,1),('B',1,0)}
    assert not sources & witnesses
    assert {r[-1] for r in sources}&{r[-1] for r in witnesses}=={0,1}
    stale={(e,v-1,s) for e,v,s in sources}
    assert not stale & sources
    assert {(e,s) for e,v,s in stale}=={(e,s) for e,v,s in sources}
    assert sources & (stale|{('B',1,1)})=={('B',1,1)}
    matches=list(masks(2))
    possible=0
    for S in masks(len(matches)):
        sets=[matches[i] for i in S]
        available=set().union(*sets)
        common=set.intersection(*[set(u) for u in sets]) if sets else set()
        assert (available==common=={0})==(bool(sets) and all(s=={0} for s in sets))
        possible+=1
    assert possible==16
    print('PASS Closed vs raw target, host vs tile, two histories at one location, mismatched versions of records and all 16 families of candidate source sets.')
if __name__=='__main__':
    supports()
    word_logic()
    closure()
    graph()
    source_cases()

