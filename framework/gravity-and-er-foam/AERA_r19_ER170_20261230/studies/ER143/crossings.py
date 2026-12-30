"""Finite controls on the two ER142 chart copies. These masks are diagnostics only."""
from collections import Counter,deque
from itertools import product
from hashlib import sha256
from pathlib import Path
import io,csv
root=Path(__file__).resolve().parent
C='ROYGBV'
moves=('s-','s+','t-','t+')
cells=tuple(''.join(p) for p in product(C,repeat=2))
def advance(x,g):
    k='st'.index(g[0])
    y=list(x)
    y[k]=C[(C.index(x[k])+(1 if g[1]=='+' else -1))%6]
    return ''.join(y)
def inverse(g):
    return g[0]+('-' if g[1]=='+' else '+')
def dx(a,b):
    d=abs(C.index(a)-C.index(b))
    return min(d,6-d)
def dist(x,y):return sum(dx(a,b) for a,b in zip(x,y))
A={(x,g):advance(x,g) for x in cells for g in moves}
def inputs():
    p=root/'ER142_first_byte.tsv'
    assert sha256(p.read_bytes()).hexdigest()=='83cac8c0a09ad9a4a5b0b5212b1d2fd1ddd9393f8fe436c79bdda5dc3d87512d'
    tables={op:{} for op in ('carry','form')}
    with p.open(encoding='utf-8') as stream:
        for row in csv.DictReader(stream,delimiter='\t'):
            x,y=row['old_outer'],row['new_outer']
            g=row['changed']+row['sense']
            assert x[::-1]==row['old_inner'] and y[::-1]==row['new_inner']
            assert row['parent']=='e0' and row['child']=={'carry':'e1','form':'e2'}[row['operation']]
            old=tables[row['operation']]
            assert (x,g) not in old
            old[x,g]=y
    assert all(t==A for t in tables.values()) and len(A)==144
    assert len({(x,y) for (x,g),y in A.items()})==144
    assert all(A[y,inverse(g)]==x for (x,g),y in A.items())
    assert sum(x==x[::-1] for x,g in A)==24
    assert sum(y==y[::-1] for y in A.values())==24
    assert all(x!=x[::-1] or y!=y[::-1] for (x,g),y in A.items())
    print('PASS ER142. Both original 144-arrow charts agree, including reversed slots. An ordered consecutive pair identifies one chart move.')
def words(start,F,G):
    # Search simultaneous paths until an enabledness difference is exposed.
    seen={start}
    queue=deque([(start,())])
    while queue:
        x,w=queue.popleft()
        for g in moves:
            e=(x,g)
            if (e in F)!=(e in G):return w+(g,)
            if e in F: continue
            if A[e] not in seen:
                seen.add(A[e])
                queue.append((A[e],w+(g,)))
    return None
def steps(w,start,F):
    x=start
    for g in w:
        if (x,g) in F:return None
        x=A[x,g]
    return x
def refinement(F,G):
    states=list(product(cells,range(2)))
    def classify(key):
        codes={}
        return {s:codes.setdefault(key(s),len(codes)) for s in states}
    p=classify(lambda s:s[0])
    out=[len(set(p.values()))]
    while True:
        def key(s):
            x,i=s
            return p[s],tuple(None if (x,g) in (F,G)[i] else p[A[x,g],i] for g in moves)
        q=classify(key)
        if p==q:return out
        p=q
        out.append(len(set(p.values())))
def run():
    inputs()
    empty=frozenset()
    assert refinement(empty,empty)==[36]
    assert all(words(x,empty,empty) is None for x in cells)
    assert refinement(empty,{(x,moves[0]) for x in cells})==[36,72]
    rows=[('mask','removed_first','removed_move','removed_reverse','h1','h2','h3','h4','h5','h6','h7','farthest_start','one_shortest_distinguishing_word')]
    for both in (False,True):
        expected=[2,6,10,10,6,2,0] if both else [1,4,8,10,8,4,1]
        seq=[36,38,44,54,64,70,72] if both else [36,37,41,49,59,67,71,72]
        n=0
        for e,y in A.items():
            x,g=e
            r=y,inverse(g)
            if both and e>r:continue
            n+=1
            blocked={e,r} if both else {e}
            lengths=Counter()
            longest=()
            for s in cells:
                w=words(s,empty,blocked)
                assert w and steps(w,s,empty) and steps(w,s,blocked) is None
                assert steps(w[:-1],s,empty)==steps(w[:-1],s,blocked)
                assert len(w)==1+min(dist(s,z) for z,j in blocked)
                lengths[len(w)]+=1
                if len(w)>len(longest):longest=w;far=s
            assert [lengths[i] for i in range(1,8)]==expected
            assert refinement(empty,blocked)==seq
            rows.append(('reversible' if both else 'directed',x,g,(y+' '+inverse(g)) if both else '-',*expected,far,' '.join(longest)))
        assert n==(72 if both else 144)
        print('PASS',rows[-1][0],n,'masks x 36 starts. First difference counts by word length',expected,'and quotient sizes',seq)
    stream=io.StringIO()
    csv.writer(stream,delimiter='\t',lineterminator='\n').writerows(rows)
    return stream.getvalue()
if __name__=='__main__':
    assert run().encode()==(root/'mask_tests.tsv').read_bytes()
