"""ER146 exact conditional CRD checks, 4-host R10 diagram.
No gate, seam effects or costs are assigned to P1. Labels 1,2,3,4 mean
seam numbers. Ranks give weak order only, never physical capacity values.
"""
from collections import Counter
from itertools import combinations,product
if not __debug__:raise RuntimeError('Run without -O')
V=frozenset('ABCD')
edges={1:'AB',2:'DC',3:'AD',4:'BC'}
I=frozenset(edges)
R=frozenset({1,4})
def cut(S):return frozenset(i for i,(a,b) in edges.items() if (a in S)!=(b in S))
def connected(S):
    if not S:return False
    seen={min(S)}
    while True:
        ns={v for e in edges.values() if set(e)&seen for v in e if v in S}
        if ns==seen:return ns==S
        seen=ns
clusters=tuple(frozenset(w) for k in range(1,5) for w in combinations('ABCD',k) if connected(frozenset(w)))
assert len(clusters)==13 and V in clusters
arcs={D:tuple(S for S in clusters if cut(S)==D) for D in map(frozenset,combinations(I,2))}
assert all(len(p)==2 and p[0]^p[1]==V for p in arcs.values())
assert set(arcs[R])=={frozenset('B'), V-{'B'}}
assert all(len(cut(S))%2==0 for k in range(5) for S in map(frozenset,combinations(V,k)))
assert all(cut(S)!={1} for S in clusters)
def strict(r,S,b):
    d=cut(S)
    if not d:return False
    if d<=r:return True
    if d.isdisjoint(r):return False
    (erase,),(create,)=d&r,d-r
    return b[erase]>b[create]

def roads(r,b,word=(),total=frozenset()):
    """All strict paths, terminating if and only if no strict arithmetic choice remains."""
    options=[S for S in clusters if strict(r,S,b)]
    if not options:
        yield word,total,r
        return
    for S in options:
        assert len(word)<(3 if len(r)==1 else 5)
        yield from roads(r^cut(S),b,word+(S,),total^S)

def test():
    proper=tuple(x for x in clusters if x!=V)
    def bits(ll):return sum(1<<proper.index(s) for s in ll)
    clauses=set()
    orders=0
    table=['ranks_P1P2P3P4\tfrom_single_P1_to_P4_prefixes\tP4_minimum\tfirst_choices_at_pair\tlongest_pair_road\tpair_roads_B\tpair_roads_ACD']
    results=['ranks_P1P2P3P4\tinitial\tcluster_word\tnet_hosts\tfinal_residual']
    def put(r,w,h,end):
        results.append('\t'.join((rank,r,'/'.join(''.join(sorted(x)) for x in w),''.join(sorted(h)) or '-', ''.join(map(str,sorted(end))) or 'clear')))
    lengths=Counter();bylength=Counter();single_hist=Counter()
    for ranks in product(range(4),repeat=4):
        if set(ranks)!=set(range(max(ranks)+1)):continue
        rank=''.join(map(str,ranks))
        b=dict(zip(range(1,5),ranks))
        orders+=1
        # Zero is the minimum residual in the even sector.
        # In the odd sector a singleton with minimal cost achieves the minimum.
        # All comparisons of magnitudes involve one-to-one swaps only.
        for j in range(5):
            for r in map(frozenset,combinations(I,j)):
                minimum=not r or (j==1 and b[next(iter(r))]==min(ranks))
                lower=[s for s in proper if strict(r,s,b)]
                assert bool(lower)!=minimum
                if lower:clauses.add(bits(lower))
        # From one defect the target defect P4 can be visited before termination.
        prefixes=set()
        start=frozenset({1})
        for path,t,end in roads(start,b):
            assert len(end)==1 and len(path)<=3 and b[next(iter(end))]==min(ranks)
            h=frozenset();r=start
            for i,s in enumerate(path):
                h=h^s
                r=r^cut(s)
                assert len(r)==1
                if r=={4}:
                    assert h in arcs[R]
                    prefixes.add((path[:i+1],h))
        assert bool(prefixes)==(b[4]<b[1])
        assert len(prefixes)<=18
        for w,h in sorted(prefixes,key=lambda wh:tuple(''.join(sorted(s)) for s in wh[0])):
            put('1',w,h,{4})
            assert (w[:-1]+(V-w[-1],),V-h) in prefixes
        single_hist[len(prefixes)]+=1
        # Every exact road from 14 is paired by complement of its last cluster.
        first=[s for s in proper if strict(R,s,b)]
        assert set(arcs[R])<=set(first)
        assert (set(first)==set(arcs[R]))==(max(b[1],b[4])<=min(b[2],b[3]))
        pairs={}
        for w,h,end in roads(R,b):
            assert not end and h in arcs[R] and 1<=len(w)<=5
            assert w not in pairs
            pairs[w]=h
            put('14',w,h,end)
            bylength[len(w)]+=1
        for w,h in pairs.items():assert pairs[w[:-1]+(V-w[-1],)]==V-h
        longest=max(map(len,pairs));lengths[longest]+=1
        terminals=Counter(pairs.values())
        table.append('\t'.join(map(str,[rank,len(prefixes),int(b[4]==min(ranks)),len(first),longest,
                      terminals[frozenset('B')],terminals[frozenset('ACD')]])))
    assert orders==75 and max(lengths)==5 and sum(bylength.values())==2406 and max(single_hist)==18
    # This last test asks about FIXED subsets over ALL costs and ALL residuals.
    # A dynamic guard must be tested at the actual current prefix instead.
    good=Counter()
    for mask in range(1<<12):
        covers=all(bits(pair)&mask for pair in arcs.values())
        succeeds=all(mask&cc for cc in clauses)
        assert covers==succeeds
        if succeeds:good[mask.bit_count()]+=1
    assert sum(good.values())==3**6 and good[6]==64
    print('75 weak orders. Strict one-defect paths reaching P4 by count of histories:',sorted(single_hist.items()))
    print('From the pair, orders grouped by longest strict road:',sorted(lengths.items()))
    print('All pair histories by length:',sorted(bylength.items()),'total',sum(bylength.values()),'split equally B / ACD in each order and length.')
    print('4096 static guard sets. Universally descent-complete by size:',sorted(good.items()),'total',sum(good.values()))
    return {'orders.tsv':'\n'.join(table)+'\n','roads.tsv':'\n'.join(results)+'\n'}
if __name__=='__main__':
    from pathlib import Path
    for name,val in test().items():assert Path(__file__).with_name(name).read_text()==val

