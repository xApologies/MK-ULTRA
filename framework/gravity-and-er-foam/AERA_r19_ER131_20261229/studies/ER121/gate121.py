"""ER121. Recover the R10 upper partner relation and test which data could
encode exactly its four members. A matching is not a physical gate decision.
"""
from itertools import product,permutations
from pathlib import Path
from contextlib import redirect_stdout
import io,json,runpy

def verify(r10=None):
    if not __debug__:raise RuntimeError('Enable assertions.')
    root=Path(__file__).resolve().parent
    source=json.loads((root/'contact.json').read_text(encoding='utf-8'))
    if r10 is None:
        with redirect_stdout(io.StringIO()):
            r10=runpy.run_path(str(root/'R10_verifier.py.txt'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    assert {names[s.name]:s.chirality for s in r10['s2'].values()}==dict(A='L',B='R',C='L',D='R')
    indices=(0,1)
    mats={h:source['input_'+('A' if h in 'AC' else 'B')]['matrix'] for h in 'ABCD'}
    lower={h:[(h,i,j,0) for i,j in product(indices,repeat=2) if mats[h][i][j]=='N'] for h in 'ABCD'}
    def m(x):
        h,i,j,z=x
        return (h,i,j,1-z)
    def filled(x):
        h,i,j,z=x
        return (mats[h][i][j]=='E')!=bool(z)
    def port(x):
        return lower[x[0]].index(m(x))
    marks={k:(lower[names[a]][i],lower[names[b]][j]) for k,a,i,b,j in r10['ep']}
    upper={k:(m(x),m(y)) for k,(x,y) in marks.items()}
    assert upper['p1']==(('A',0,1,1),('B',0,0,1))
    assert all(not filled(x) and not filled(y) for x,y in marks.values())
    assert all(filled(x) and filled(y) for x,y in upper.values())
    assert {k:(m(x),m(y)) for k,(x,y) in upper.items()}==marks
    # Orient from the A,C side to the B,D side for a one-to-one table.
    left=[m(p) for h in 'AC' for p in lower[h]]
    right=[m(p) for h in 'BD' for p in lower[h]]
    R={(x,y) if x in left else (y,x) for x,y in upper.values()}
    assert {(x[0],port(x),y[0],port(y)) for x,y in R}=={
        ('A',0,'B',0),('A',1,'D',1),('C',0,'D',0),('C',1,'B',1)}
    assert {x for x,y in R}==set(left) and {y for x,y in R}==set(right)
    blocks=set(product('AC','BD'))
    possible=set(product(left,right))
    assert len(possible)==16
    assert all(sum((x[0],y[0])==b for x,y in R)==1 for b in blocks)
    assert len({tuple((x,y) in R for y in right) for x in left})==4
    assert len({tuple((x,y) in R for x in left) for y in right})==4
    print('PASS complementary flip carries the four ordered null pairs to distinct filled pairs and back. The cross-host table is a perfect matching, with four distinct rows and columns.')
    # Classes of candidate pairs indistinguishable to a reader.
    # Lower and upper bounds are intersections and unions of whole classes.
    def bounds(fn):
        classes={}
        for x,y in possible:classes.setdefault(fn(x,y),set()).add((x,y))
        inner=set().union(*(c for c in classes.values() if c<=R))
        outer=set().union(*(c for c in classes.values() if c&R))
        assert inner<=R<=outer
        return len(inner),len(outer)
    def axis(x,y):
        return 0 if x[0]+y[0] in ('AB','CD') else 1
    assert bounds(lambda x,y:(x[0],y[0]))==(0,16)
    assert bounds(lambda x,y:(port(x),port(y)))==(0,8)
    assert bounds(lambda x,y:(port(x),port(y),axis(x,y)))==(4,4)
    assert {(x,y) for x,y in possible if port(x)==port(y)==axis(x,y)}==R
    print('PASS maximal sound and minimal covering relations have sizes (0,16) for host pairs alone, (0,8) for ports alone, and (4,4) for ports and register axis in the R10 chart.')
    # Possible independent renamings of each host's port labels.
    rels=set();raw=0;factorable=0
    for bits in product(indices,repeat=4):
        switch=dict(zip('ABCD',bits))
        def rename(x):
            return m(lower[x[0]][port(x)^switch[x[0]]])
        Rnew={(rename(x),rename(y)) for x,y in R}
        rels.add(frozenset(Rnew))
        assert {(rename(x),rename(y)) for x,y in Rnew}==R
        assert {(x,y) for x,y in possible if port(rename(x))==port(rename(y))==axis(x,y)}==Rnew
        raw+=int(Rnew==R)
        # Some Boolean function of the uncorrected ports and axis exists iff
        # membership is constant on each such class of comparison pairs.
        types={(port(x),port(y),axis(x,y)) for x,y in Rnew}
        factorable+=int(all(((x,y) in Rnew)==((port(x),port(y),axis(x,y)) in types) for x,y in possible))
    all_bijections=[frozenset(zip(left,p)) for p in permutations(right)]
    assert len(rels)==16 and len(all_bijections)==24
    assert rels=={w for w in all_bijections if {(x[0],y[0]) for x,y in w}==blocks}
    assert (raw,factorable)==(1,4)
    print('PASS 16 independent port reindexings give exactly the 16 of 24 matching tables covering all host pairs. The unchanged axis formula works for 1, some raw port-and-axis lookup for 4, and explicit conversion back to the inherited chart works for all 16.')
    mirror_check()

def mirror_check():
    """R07 product comparison only. The symmetry has no assumed physical action."""
    if not __debug__: raise RuntimeError('Enable assertions.')
    r=json.loads((Path(__file__).resolve().parent/'contact.json').read_text(encoding='utf-8'))
    assert r['construction']['identifications']==['l_12 ~ r_11']
    a,b=('A',0,1,0),('B',0,0,0)
    def filled(t):
        h,i,j,z=t
        return (r['input_'+h]['matrix'][i][j]=='E')!=bool(z)
    def m(t):
        h,i,j,z=t
        return h,i,j,1-z
    def M(t):
        h,i,j,z=t
        return ('A' if h=='B' else 'B'),i,1-j,z
    def pi(t):return a if t==b else t
    raw=set(product('AB',range(2),range(2),range(2)))
    Q={pi(t) for t in raw}
    assert len(Q)==15 and M(a)==b and pi(M(a))==a
    assert all(M(m(t))==m(M(t)) and filled(t)==filled(M(t)) for t in raw)
    mir={pi(t):pi(M(t)) for t in raw}
    assert all(mir[pi(t)]==pi(M(t)) for t in raw)
    assert all(mir[mir[x]]==x and (x==a)==(mir[x]==x) for x in Q)
    pairs={(t,M(t)) for t in raw if t[0]=='A' and t[-1] and filled(t)}
    assert pairs=={(m(a),m(b)),(('A',1,0,1),('B',1,1,1))}
    assert {(x,y) for x,y in pairs if pi(m(x))==pi(m(y))}=={(m(a),m(b))}
    edges={frozenset((pi(x),pi(y))) for x,y in product(raw,repeat=2)
           if x[0]==y[0] and sum(i!=j for i,j in zip(x,y))==1}
    assert len(edges)==24 and all(frozenset((mir[x],mir[y])) in edges for x,y in map(tuple,edges))
    assert frozenset((m(a),m(b))) not in edges
    print('PASS R07 column mirror preserves all 24 quotient cube edges and exchanges the P1 partners without joining them. Exactly one of two filled upper mirror pairs lies over the registered null.')
if __name__=='__main__':verify()
