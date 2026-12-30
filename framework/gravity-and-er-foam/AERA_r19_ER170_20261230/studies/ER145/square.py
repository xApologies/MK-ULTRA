"""Ordinal checks only. Integer ranks code ties and strict order, never stress values."""
from itertools import product
from pathlib import Path
from collections import Counter
def audit():
    sites='ABCD'
    edges=['AB','DC','AD','BC']
    pairs=Counter(); weak=feasible=cuts=0
    words=set()
    table=['weak_order_low_to_high\tabove_threshold\todd_seams']
    for rank in product(range(4),repeat=4):
        n=max(rank)+1
        if set(rank)!=set(range(n)): continue
        weak+=1
        R=dict(zip(sites,rank))
        # Expand S_A + S_C - S_B - S_D in independent strictly positive
        # gaps of the ordered levels. Constant term cancels. A zero sum is
        # possible exactly for all-zero coefficients or both signs.
        co=[sum(sign*(rank[j]>=k) for j,sign in enumerate((1,-1,1,-1))) for k in range(1,n)]
        if any(co) and not (min(co)<0<max(co)): continue
        feasible+=1
        # The order of the two independent edge differences is read from
        # B-C and B-A. Their sum is B-D. No numerical D is set.
        assert (R['B']>max(R['A'],R['C'],R['D']))==(R['B']>R['C'] and R['B']>R['A'])
        assert (R['B']<min(R['A'],R['C'],R['D']))==(R['B']<R['C'] and R['B']<R['A'])
        for k in range(n+1):
            cuts+=1
            f={i:R[i]>=k for i in sites}
            words.add(tuple(f.values()))
            odd=tuple(j+1 for j,(u,v) in enumerate(edges) if f[u]!=f[v])
            assert len(odd) in [0,2]
            assert (1 in odd and 4 in odd)==(f['A']==f['C']==f['D']!=f['B'])
            if 1 in odd:
                high,low=('A','B') if f['A'] else ('B','A')
                assert R[high]>R[low]
                assert (R['D']>R['C']) if high=='A' else (R['C']>R['D'])
                mate=2 if f['D']!=f['C'] else (3 if f['D']==f['B'] else 4)
                assert odd==(1,mate)
                pairs[mate]+=1
            order='<'.join('='.join(i for i in sites if R[i]==j) for j in range(n))
            table.append('\t'.join((order,''.join(i for i in sites if f[i]) or '-',','.join(map(str,odd)) or '-')))
    assert weak==75 and len(words)==14
    print('Square order audit:',weak,'weak orders,',feasible,'compatible with balance,',cuts,
          'ordinal cuts,',len(words),'flip patterns. P1 partner counts by cut:',sorted(pairs.items()))
    # Classify affinity by whether it is zero, one, one half, or another interior value.
    # For fixed incoming affinities, compare every pair of site flip patterns.
    bits=list(product((False,True),repeat=4))
    def parity(b):return tuple(b[sites.index(i)]!=b[sites.index(j)] for i,j in edges)
    def observe(tag,o):
        if not o:return tag
        return dict(z='u',u='z',h='h',x='y')[tag]
    count=0
    for tags in product('zuhx',repeat=4):
        for a,b in product(bits,repeat=2):
            d=parity([s!=t for s,t in zip(a,b)])
            vals=[[observe(t,f) for t,f in zip(tags,parity(v))] for v in (a,b)]
            assert (vals[0]==vals[1])==all(not f or t=='h' for f,t in zip(d,tags))
            assert ([x!='z' for x in vals[0]]==[x!='z' for x in vals[1]])==all(not f or t in 'hx' for f,t in zip(d,tags))
            count+=1
    print('Fixed-affinity comparisons:',count,'ordered pairs across all four edge types. Agreement of value and support verified separately.')
    return '\n'.join(table)+'\n'
if __name__=='__main__':assert audit()==Path(__file__).with_name('square.tsv').read_text()
