"""Exact small tests for compatible passage. No transition probabilities chosen."""
from itertools import product,permutations
from collections import Counter


def multiply(a,b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[2+j] for i in range(2) for j in range(2))


def trace_returns(tables):
    """Row-major order (00,01,10,11) in A→B,B→C,C→D,D→A order.
    Each entry must be observed true/false. Unknown is not a zero.
    No History-dependence or further incompatibilities are permitted here.
    """
    if len(tables)!=4 or any(len(m)!=4 or any(e not in (0,1) for e in m) for m in tables):
        raise ValueError('four fully specified binary two-by-two relations required')
    c=(1,0,0,1)
    for mat in tables:
        c=multiply(c,mat)
    return c[0]+c[3]


def check():
    hist=Counter()
    tags=list(product((0,1),repeat=4))
    for tables in product(tags,repeat=4):
        n=trace_returns(tables)
        a,b,c,d=tables
        brute=sum(1 for i,j,k,h in tags if a[i*2+j] and b[j*2+k] and c[k*2+h] and d[h*2+i])
        assert n==brute
        hist[n]+=1
    assert hist[16]==1 and sum(hist.values())==65536
    print('PASS all 65536 four-seam binary relation tables against explicit marked laps')
    print('Counts by returning choices, no probabilities',dict(sorted(hist.items())))
    try:
        trace_returns([(None,0,0,1)]+[(1,0,0,1)]*3)
    except ValueError:
        print('PASS an unknown permission leaves the trace test unevaluated')
    else:
        raise AssertionError
    # Equitable partitions compatible with the equality classes of a half-turn
    # mode with nonzero current. A merge can only involve two antipodes.
    results=[]
    for bits in tags:
        classes=[j%4 if bits[j%4] else j for j in range(8)]
        neighbors=[Counter((classes[j-1],classes[(j+1)%8])) for j in range(8)]
        if all(neighbors[j]==neighbors[j+4] for j in range(4) if bits[j]):
            results.append(bits)
    assert results==[(0,)*4,(1,)*4]
    print('PASS exactly two antipodal subpartitions satisfy the uniform equitable test')
    # An exact noncommutative control using S3, the permutation group on three
    # objects. This is a check on cancellation only, not a physical group choice.
    perms=list(permutations(range(3)))
    unit=perms[0]
    def after(a,b):
        return tuple(a[x] for x in b)
    for base in product(perms,repeat=4):
        first=unit
        for m in base:
            first=after(m,first)
        for j,replace in product(range(4),perms):
            second=unit
            for i,m in enumerate(base):
                second=after(replace if i==j else m,second)
            assert (second==first)==(replace==base[j])
    print('PASS equality of fixed ordered products under 31104 one-factor replacements')


if __name__=='__main__':check()
