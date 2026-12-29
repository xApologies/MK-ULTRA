"""ER121. Comparison complexes, no assumed physical edge or transfer.
All linear counts use incidence mod 2. Run verify(r10) from a local driver.
"""
from pathlib import Path
from itertools import product, permutations
from collections import deque
import json

def rank(columns):
    pivots={}
    for bar in columns:
        c=set(bar)
        while c:
            k=max(c)
            if k not in pivots:
                pivots[k]=c
                break
            c^=pivots[k]
    return len(pivots)

def edge(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def shortest(edges,u,v,avoid=None):
    adj={}
    for a,b in edges:
        if avoid not in (a,b):
            adj.setdefault(a,set()).add(b)
            adj.setdefault(b,set()).add(a)
    cnt={u:1}
    d={u:0}
    prev={}
    queue=deque([u])
    while queue:
        a=queue.popleft()
        for b in sorted(adj.get(a,set())):
            if b not in d:
                d[b]=d[a]+1
                cnt[b]=0
                prev[b]=a
                queue.append(b)
            if d[b]==d[a]+1:
                cnt[b]+=cnt[a]
    path=set()
    x=v
    while x in prev:
        path.add(edge(prev[x],x))
        x=prev[x]
    return d.get(v),cnt.get(v,0),path

def verify(r10,folder=None):
    if not __debug__:raise RuntimeError('Enable assertions')
    folder=Path(folder or Path(__file__).resolve().parent)
    data=json.loads((folder/'contact.json').read_text(encoding='utf-8'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    seeds={names[s.name]:data['input_'+dict(L='A',R='B')[s.chirality]]['matrix'] for s in r10['s2'].values()}
    V={(h,i,j,z) for h in seeds for i,j,z in product(range(2),repeat=3)}
    F={(h,i,j,z) for h,i,j,z in V if (seeds[h][i][j]=='E')!=bool(z)}
    ports={h:sorted(p for p in V-F if p[0]==h and p[3]==0) for h in seeds}
    seams={e:(ports[names[a]][i],ports[names[b]][j]) for e,a,i,b,j in r10['ep']}
    assert len(set(sum(seams.values(),())))==8
    assert seams['p1']==(('A',0,1,0),('B',0,0,0))
    partners={e:(a[:3]+(1,),b[:3]+(1,)) for e,(a,b) in seams.items()}
    assert len(set(sum(partners.values(),())))==8 and set(sum(partners.values(),()))<=F
    u,v=partners['p1']
    def compare(hosts,register):
        base={p for p in V if p[0] in hosts}
        raw={edge(x,y) for x in base for y in base if x[0]==y[0] and sum(a!=b for a,b in zip(x,y))==1}
        lab={x:x for x in base}
        for e in register:
            a,b=seams[e]
            lab[b]=a
        verts=set(lab.values())
        edges={edge(lab[x],lab[y]) for x,y in raw}
        h=len(hosts); k=len(register)
        assert (len(verts),len(edges))==(8*h-k,12*h)
        assert not any(x in F and y in F for x,y in edges)
        # Each cube gives six square boundaries. No use of native ER faces is assumed.
        squares=[]
        for H,i,t in product(hosts,range(1,4),range(2)):
            face=[edge(lab[x],lab[y]) for x,y in raw if x[0]==H and x[i]==y[i]==t]
            assert len(face)==4
            squares.append(face)
        b0=len(verts)-rank(edges)
        b1=len(edges)-rank(edges)-rank(squares)
        assert b0==h-k+int(k==4)
        assert rank(squares)==5*h and b1==int(k==4)
        if 'p1' in register:
            q=lab[seams['p1'][0]]
            d,c,path=shortest(edges,u,v)
            assert (d,c)==(2,1) and path=={edge(u,q),edge(q,v)}
            d,c,bypass=shortest(edges,u,v,q)
            if k==4:
                assert (d,c)==(10,64)
                assert rank(squares+[bypass^path])==rank(squares)+1
            else:
                assert (d,c)==(None,0)
        # Each seam independently keeps the path, adds a chord, or adds a filled triangle.
        cases=0
        for labels in product(range(3),repeat=k):
            extra=set(); triangles=[]
            for e,s in zip(register,labels):
                a,b=partners[e]; q=lab[seams[e][0]]
                chord=edge(a,b)
                arms={edge(a,q),edge(q,b)}
                assert arms<=edges and chord not in edges
                if s:extra.add(chord)
                if s==2:triangles.append(arms|{chord})
            assert len(set(sum(extra,())))==2*len(extra)
            assert rank(edges|extra)==rank(edges)
            assert rank(squares+triangles)==rank(squares)+labels.count(2)
            assert len(edges|extra)-rank(edges|extra)-rank(squares+triangles)==b1+labels.count(1)
            cases+=1
        return cases
    assert compare('AB',['p1'])==3
    cnt=0;orders=0
    for mask in product((False,True),repeat=4):
        reg=[e for e,b in zip(seams,mask) if b]
        cnt+=compare('ABCD',reg)
        # R10 carrier independence is tested on the original seed register.
        items=[x for x in r10['ep'] if x[0] in reg]
        partitions=set()
        for order in permutations(range(len(items))):
            _,cc,_=r10['quotient'](list(r10['s2'].values()),items,order)
            partitions.add(tuple(r10['normalized'](cc)))
            orders+=1
        assert len(partitions)==1
    assert cnt==256 and orders==65
    print('PASS structural tests. All 16 R10 seam subsets, 65 ordering tests and four disjoint upper partner pairs.')
    print('PASS conditional cube paths. P1 shortest length 2 with one path. Avoiding q requires the other three seams, then length 10 with 64 shortest paths.')
    print('PASS mod-two incidence. With six square faces per host, only the full register has first Betti number 1. The bypass and short path differ by a non-boundary cycle.')
    print('PASS 3 P1 cases and 256 four-host comparisons. Each chord without a face raises the first Betti number by one. Each chord with its triangle leaves the number unchanged.')
if __name__=='__main__':
    from contextlib import redirect_stdout
    import io,runpy
    folder=Path(__file__).resolve().parent
    with redirect_stdout(io.StringIO()):
        r10=runpy.run_path(str(folder/'R10_verifier.py.txt'))
    verify(r10)
