"""ER121. Stationary Schur comparison. No numerical edge weights are assigned."""
from collections import Counter
from itertools import product,combinations
from pathlib import Path
import json

def square_identity(n):
    """Compare monomial coefficients after multiplication by S.
    S sum_i w_i(t-x_i)^2 = (S t-sum_i w_i x_i)^2
                         + sum_{i<j} w_i w_j(x_i-x_j)^2.
    The dimensionless integers here count polynomial terms.
    """
    # Use formal variable names only. K is the index of the central field t.
    K=n
    def mon(i,j,r,s):
        return tuple(sorted((i,j))),tuple(sorted((r,s)))
    lhs=Counter()
    rhs=Counter()
    for i,j in product(range(n),repeat=2):
        for r,sgn_r in ((K,1),(i,-1)):
            for s,sgn_s in ((K,1),(i,-1)):
                lhs[mon(i,j,r,s)]+=sgn_r*sgn_s
            for s,sgn_s in ((K,1),(j,-1)):
                rhs[mon(i,j,r,s)]+=sgn_r*sgn_s
    for i,j in combinations(range(n),2):
        for r,sgn_r in ((i,1),(j,-1)):
            for s,sgn_s in ((i,1),(j,-1)):
                rhs[mon(i,j,r,s)]+=sgn_r*sgn_s
    assert all(lhs[m]==rhs[m] for m in set(lhs)|set(rhs))

def verify(r10,folder=None):
    if not __debug__:raise RuntimeError('Enable assertions.')
    for n in (3,6):square_identity(n)
    print('PASS formal weighted variance identities. Cleared denominators agree coefficient by coefficient for the three-arm and six-arm stars.')
    folder=Path(folder or Path(__file__).resolve().parent)
    data=json.loads((folder/'contact.json').read_text(encoding='utf-8'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    seeds={names[s.name]:data['input_'+dict(L='A',R='B')[s.chirality]]['matrix'] for s in r10['s2'].values()}
    V={(h,i,j,z) for h in seeds for i,j,z in product(range(2),repeat=3)}
    F={(h,i,j,z) for h,i,j,z in V if (seeds[h][i][j]=='E')!=bool(z)}
    ports={h:sorted(p for p in V-F if p[0]==h and p[3]==0) for h in seeds}
    seams={e:(ports[names[a]][i],ports[names[b]][j]) for e,a,i,b,j in r10['ep']}
    assert seams['p1']==(('A',0,1,0),('B',0,0,0))
    assert len(set(sum(seams.values(),())))==8

    def compare(hosts,register):
        vertices={v for v in V if v[0] in hosts}
        filled=vertices&F
        empty=vertices-F
        p={v:v for v in vertices}
        for e in register:
            x,y=seams[e];p[y]=x
        # Cube edges at each eliminated (unfilled) vertex.
        nb={p[v]:set() for v in empty}
        for x,y in combinations(vertices,2):
            if x[0]!=y[0] or sum(a!=b for a,b in zip(x,y))!=1:continue
            assert (x in filled)!=(y in filled)
            n,f=(x,y) if x in empty else (y,x)
            nb[p[n]].add(f)
        h,k=len(hosts),len(register)
        expected={3:4*h-2*k}
        if k:expected[6]=k
        assert Counter(map(len,nb.values()))==Counter(expected)
        # Positive weights and diagonal interior block force a reduced pair
        # exactly when two retained vertices share a removed neighbor.
        contributions=Counter(pair for ns in nb.values() for pair in combinations(sorted(ns),2))
        same={xy:c for xy,c in contributions.items() if xy[0][0]==xy[1][0]}
        cross={xy:c for xy,c in contributions.items() if xy[0][0]!=xy[1][0]}
        assert len(same)==6*h and all(c==2 for c in same.values())
        assert len(cross)==9*k and all(c==1 for c in cross.values())
        for e in register:
            x,y=seams[e]
            ns=nb[p[x]]
            left=sorted(v for v in ns if v[0]==x[0])
            right=sorted(v for v in ns if v[0]==y[0])
            assert len(left)==len(right)==3
            assert x[:3]+(1,) in left and y[:3]+(1,) in right
            # Formal numerator of each cross pair, one variable per arm.
            # The positive denominator is common; products are monomials.
            def term(a,b):return Counter([a,b])
            for a,b in combinations(left,2):
                for c,d in combinations(right,2):
                    assert term(a,c)+term(b,d)==term(a,d)+term(b,c)
        return len(contributions)
    assert compare('AB',['p1'])==21
    for flags in product((False,True),repeat=4):
        reg=[e for e,b in zip(seams,flags) if b]
        assert compare('ABCD',reg)==24+9*len(reg)
    print('PASS static free-interior cube comparison. All 16 R10 seam subsets. Elimination of all unfilled vertices gives 21 filled pairs at P1, 60 for the square. Each seam produces nine cross pairs with vanishing two-by-two minors.')

if __name__=='__main__':
    from contextlib import redirect_stdout
    import io,runpy
    folder=Path(__file__).resolve().parent
    with redirect_stdout(io.StringIO()):
        r10=runpy.run_path(str(folder/'R10_verifier.py.txt'))
    verify(r10)
