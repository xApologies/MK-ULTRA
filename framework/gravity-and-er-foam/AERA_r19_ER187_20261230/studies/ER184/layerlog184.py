"""A conditional finite LayerLog check on witnessed serial events.

The example assumes a supplied parent occurrence interval, exact stage records
and fixed comparisons. It neither admits a new X operation nor fills a missing
record from endpoint values. Portal ranks here use single-portal events.
"""
from dataclasses import dataclass, replace
from itertools import product

@dataclass(frozen=True)
class Event:
    index: int
    orbit_in: tuple
    orbit_out: tuple
    portal: object
    b: tuple  # b1 effects (can be certified empty)
    x: tuple  # X effects (can be certified empty)
    other: tuple

def change(e):
    return e.orbit_in!=e.orbit_out
def crossing(e):
    # The first component of the diagnostic parent orbit names the stratum.
    return e.orbit_in[0]!=e.orbit_out[0]

def split(events):
    return (tuple(e for e in events if not change(e)),
            tuple(e for e in events if change(e)),
            tuple(e for e in events if crossing(e)))

def restore(parts,n):
    """Here indices 1..n are certified. The duration and physical scale are absent."""
    inside,moves,crosses=parts
    if any(any(a.index>=b.index for a,b in zip(row,row[1:])) for row in parts):
        raise ValueError("a ledger is out of order")
    events=tuple(sorted(inside+moves,key=lambda e:e.index))
    if tuple(e.index for e in events)!=tuple(range(1,n+1)):
        raise ValueError("position duplicated or missing")
    if any(a.orbit_out!=b.orbit_in for a,b in zip(events,events[1:])):
        raise ValueError("incompatible parent cuts")
    if split(events)!=parts:
        raise ValueError("layer, witness or crossing annotation disagrees")
    return events

def restrict(events):
    """All local b1 effects here are within its orbit. Do not filter the parent first."""
    b,x,road=[],[],[]
    for e in events:
        if e.b is None or e.x is None:raise ValueError("unknown local coverage")
        if e.portal is not None:
            road.append((e.index,len(road)+1,e.portal))
        for target,items in ((b,e.b),(x,e.x)):
            for j,(stage,role) in enumerate(items,1):
                if stage is None:raise ValueError("unknown stage")
                target.append((e.index,j,stage,role))
    return tuple(b),tuple(x),tuple(road)

def example(word):
    # Same local b1 orbit throughout. M and C also affect another component.
    # P,M,C include b1 activity that refreshes the incident X row.
    # E is stipulated X-only. O is elsewhere. T and K test placement of an
    # X effect inside an outer portal, without inferring independence.
    a=d=0
    for i,letter in enumerate(word,1):
        before=(a,d)
        if letter=='M':d^=1
        if letter=='C':a^=1
        b=(('transport','b1'),) if letter in 'PMC' else ()
        if b:x=(('transport','incident'),)
        elif letter=='E':x=(('separate','X-only'),)
        elif letter in 'TK':x=(('transport' if letter=='T' else 'closure','X'),)
        else:x=()
        other=(letter,) if letter in 'MCO' else ()
        yield Event(i,before,(a,d),'p' if letter in 'PMCTK' else None,b,x,other)

def test():
    nwords=failures=copied=0
    for n in range(6):
        for w in product('PMCEOTK',repeat=n):
            h=tuple(example(w))
            parts=split(h)
            r=restore(parts,n)
            assert r==h
            b,x,road=restrict(r)
            assert [i for i,_,_,_ in b]==[i for i,c in enumerate(w,1) if c in 'PMC']
            assert [i for i,_,_,_ in x]==[i for i,c in enumerate(w,1) if c!='O']
            assert [i for i,_,_ in road]==[i for i,c in enumerate(w,1) if c in 'PMCTK']
            assert [i for i,_,_,k in x if k=='X-only']==[i for i,c in enumerate(w,1) if c=='E']
            assert (restrict(parts[0])[0]==b)==(not any(c in 'MC' for c in w))
            nwords+=1
            failures+=restrict(parts[0])[0]!=b
            copied+=len(parts[2])
    print('PASS',nwords,'decorated parent words through length five,',copied,'crossing annotations matched and counted once.',failures,'fiber-first projections miss a b1 effect.')
    h=tuple(example('PEC'))
    b,x,road=restrict(h)
    assert [i for i,j,s,k in b]==[1,3] and [i for i,j,s,k in x]==[1,2,3]
    assert [(i,j) for i,j,_ in road]==[(1,1),(3,2)]
    g=tuple(example('POC'))
    assert restrict(g)[0]==b and restrict(g)[2]==road and restrict(g)[1]!=x
    with_x,without_x=(tuple(example(w)) for w in ('PEP','POP'))
    for seq in (with_x,without_x):
        assert split(seq)==(seq,(),())
    a,y,r=restrict(with_x)
    c,z,s=restrict(without_x)
    assert (a,r)==(c,s) and y!=z
    assert [i for i,_,_,_ in y]==[1,2,3] and [i for i,_,_,_ in z]==[1,3]
    t,k=(restrict(tuple(example(w))) for w in ('PTP','PKP'))
    assert t[0]==k[0] and t[2]==k[2] and t[1]!=k[1]
    assert [v[:2]+v[3:] for v in t[1]]==[v[:2]+v[3:] for v in k[1]]
    inside,moves,crosses=split(h)
    bad=[(inside,moves,()),(inside[:-1],moves,crosses),(inside+moves,moves,crosses),
         (inside,moves,(replace(crosses[0],portal='wrong'),)),
         (inside[::-1],moves,crosses)]
    for obs in bad:
        try:restore(obs,len(h))
        except ValueError:continue
        raise AssertionError('accepted a defective log')
    for e in (replace(h[1],x=None),replace(h[1],b=None),replace(h[1],x=((None,'X'),))):
        try:restrict((e,))
        except ValueError:continue
        raise AssertionError('accepted unknown coverage or stage')
    print('PASS P,E,C versus P,O,C and P,E,P versus P,O,P. Same portal positions and b1 entries, different X. Stage alternatives and eight invalid/incomplete inputs checked.')
if __name__=='__main__':test()
