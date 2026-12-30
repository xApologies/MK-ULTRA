"""ER136 finite consequences of the stated hypotheses. No input to a physical law."""
from itertools import product, permutations
from collections import Counter
from math import comb

def partitions(n):
    def extend(seq):
        if len(seq)==n:
            yield seq
        else:
            for v in range(2+max(seq)):
                yield from extend(seq+(v,))
    yield from extend((0,))

def factors(obs,val):
    d={}
    return all(d.setdefault(o,v)==v for o,v in zip(obs,val))

def closure():
    # Universe of possible predecessor labels. 0 is the distinguished input u.
    # The other entries of the protected record are kept common in this comparison.
    N=tuple(range(6))
    target=tuple(x==0 for x in N)
    all_parts=tuple(partitions(6))
    assert len(all_parts)==203
    assert sum(factors(p,target) for p in all_parts)==52
    # A bijective matched exit determines the entire incoming label.
    assert sum(factors(p,N) for p in all_parts)==1
    # A held control setting with two initially distinct records.
    # The first readout retains history, its visible projection forgets the incoming edge.
    assert factors([(0,'u-q'),(0,'v-q')],['u','v'])
    assert not factors([0,0],['u','v'])
    print('PASS 203 partitions of six possible arrivals. 52 preserve the u test. Only the discrete partition preserves a full bijective matching.')
    # Idempotent C plus a decoder tested for all binary distinctions.
    n=0
    for c in product(N,repeat=6):
        if not all(c[c[i]]==c[i] for i in N):continue
        n+=1
        for f in product(range(2),repeat=6):
            out=tuple(f[c[i]] for i in N)
            assert factors(c,f)==(out==f)
            assert out!=tuple(1-x for x in f)
    assert n==sum(comb(6,k)*k**(6-k) for k in range(1,7))==1057
    print('PASS 1057 idempotent maps and 64 binary distinctions each. Recoverability agrees with invariance. No universal sign flip.')
    # Every possible subset of six available exits, indexed 0 for u and 3 for v.
    rows=list(product((0,1),repeat=6))
    surviving=[row for row in rows if not row[0]]
    assert len(surviving)==32 and sum(row[3] for row in surviving)==16
    assert sum(row[3] and sum(row)==1 for row in surviving)==1
    print('PASS 32 subsets excluding immediate return. 16 contain v. Exactly one contains only v.')

def signed():
    # A plane action, tangential part of the height image and its sign.
    # Variables here classify zero vs nonzero and signs, never fitted magnitudes.
    diff=Counter()
    for A,B,normal in product((-1,1),repeat=3):
        if -normal*A*B!=1:continue
        for s in product((-1,0,1),repeat=2):
            T=lambda d:(d[0]+s[0]*d[2],-d[1]+s[1]*d[2],normal*d[2])
            a=((1,0,0),(0,-1,0),(0,0,1))
            b=((1,0,0),(0,1,0),(0,0,1))
            rays=tuple(map(T,a))+b
            incoming=T((0,0,-1))
            exact=[n for n,r in enumerate(rays) if r==incoming]
            assert exact==([5] if A==B and s==(0,0) else [])
            diff[A==B,bool(exact)]+=1
    assert diff=={(True,True):2,(True,False):16,(False,False):18}
    print('PASS 36 oriented sign and shear cases. Only v matches, exactly when chart hands agree and shear vanishes.')
    # Distinct controls can carry mirror-related, reciprocal proper tables.
    I=(0,1,2)
    pg=[]
    for p in permutations(I):
        if sum(p[i]>p[j] for i in I for j in I if i<j)%2:continue
        r=tuple(p.index(i) for i in I)
        Y=(p,r)
        mirrored=(r,p)
        for (f,g),(F,G) in ((Y,mirrored),(mirrored,Y)):
            assert all(g[f[i]]==i for i in I) and f==G and g==F
        pg.append(p[2])
    assert sorted(pg)==list(I)
    print('PASS family covariance with distinct controls permits every B target across the three even permutations.')
    # Arbitrary integer coefficients of a test 2-form. Only evenness under reversal
    # is tested. The proof by linearity in the report covers the general case.
    axes=[(1,0,0),(0,1,0),(0,0,1)]
    for a,b,c in product((-1,0,1),repeat=3):
        F=((0,a,b),(-a,0,c),(-b,-c,0))
        def load(v):
            w=tuple(sum(v[i]*F[i][j] for i in I) for j in I)
            return sum(x*x for x in w)
        for v in axes:assert load(v)==load(tuple(-x for x in v))
    print('PASS reversal leaves the squared directional load unchanged on all 81 signed basis comparisons.')

def check():
    closure()
    signed()

