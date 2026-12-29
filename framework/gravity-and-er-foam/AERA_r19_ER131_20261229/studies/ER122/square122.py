"""ER122. Source swaps, marked domains and global relabellings.
Comparison only on the minimal joined cubes. No ER action is assigned.
"""
from itertools import product, permutations, combinations
from pathlib import Path
from contextlib import redirect_stdout
from collections import Counter
import io, json, runpy

def verify(r10=None):
    if not __debug__: raise RuntimeError('Enable assertions.')
    here=Path(__file__).resolve().parent
    if r10 is None:
        with redirect_stdout(io.StringIO()):
            r10=runpy.run_path(str(here/'R10_verifier.py.txt'))
    data=json.loads((here/'contact.json').read_text(encoding='utf-8'))
    names=dict(q11='A',q12='B',q22='C',q21='D')
    H='ABCD'
    matrix={names[s.name]: data['input_'+dict(L='A',R='B')[s.chirality]]['matrix']
            for s in r10['s2'].values()}
    X=tuple(product((0,1),repeat=3))
    V={(h,t) for h in H for t in X}
    def occupied(h,t):
        i,j,z=t
        return (matrix[h][i][j]=='E')!=bool(z)
    F={p for p in V if occupied(*p)}
    ports={h:[(h,t) for t in X if t[2]==0 and (h,t) not in F] for h in H}
    markers={e:(ports[names[a]][i],ports[names[b]][j]) for e,a,i,b,j in r10['ep']}
    def top(p):
        h,t=p
        assert t[2]==0
        return (h,t[:2]+(1,))
    U={e:tuple(map(top,xy)) for e,xy in markers.items()}
    assert U['p1']==(('A',(0,1,1)),('B',(0,0,1)))
    u,v=U['p1']
    # R07 acts on both heights of a host by column reflection when
    # the hand changes. A second reflection restores the same chart.
    def canonical(sigma):
        image=dict(zip(H,sigma))
        return {(h,(i,j,z)):(image[h],(i,j^int(matrix[h]!=matrix[image[h]]),z))
                for h in H for (i,j,z) in X}
    def descends(m,R):
        classes={frozenset(markers[e]) for e in R}
        return {frozenset(m[x] for x in p) for p in classes}==classes
    r=canonical('BADC')
    c=canonical('DCBA')
    assert {''.join(s) for s in permutations(H) if descends(canonical(s),markers)}=={
        'ABCD','BADC','DCBA','CDAB'}
    assert all(c[r[x]]==r[c[x]] and c[r[c[r[x]]]]==x for x in V)
    assert r[u]==v and c[r[u]]==U['p2'][1] and c[r[u]]!=U['p4'][1]
    assert all(set(U[e]).isdisjoint(U[f]) and set(markers[e]).isdisjoint(markers[f])
               for e,f in combinations(markers,2))
    # Compare full incident-edge neighborhoods (full one-step star)
    # versus the distinguished vertical partner only.
    def near(t,s): return sum(i!=j for i,j in zip(t,s))==1
    def incident(p):
        h,t=p
        return {(h,s) for s in X if near(t,s)}
    assert all(incident(p)<=F for p in ports['A']+ports['B']+ports['C']+ports['D'])
    def restrict(m,p): return {x:m[x] for x in incident(p)}
    def after(g,f): return {x:g[y] for x,y in f.items() if y in g}
    # Chart comparisons around A -> B -> C -> D -> A. Opposite ports
    # have two common horizontal neighbors and different upper partners.
    walk=[('p1',0,r),('p4',0,c),('p2',1,r),('p3',1,c)]
    star={x:x for x in F if x[0]=='A'}
    vertical=star.copy()
    for e,k,m in walk:
        p=markers[e][k]
        assert m[p]==markers[e][1-k]
        assert m[top(p)]==U[e][1-k]
        star=after(restrict(m,p),star)
        vertical=after({top(p):m[top(p)]},vertical)
    assert vertical=={}
    assert star=={x:x for x in F if x[0]=='A' and x[1][2]==0}
    assert len(star)==2
    print('PASS unrestricted R07 chart word returns all labels. The pointwise vertical-partner restrictions fail to compose at the second contact. Incident-neighbor comparisons around the square have exactly two lower fixed marks, neither the upper partner.')
    counts=Counter()
    for flags in product((0,1),repeat=3):
        R={'p1'}|{e for e,b in zip(('p2','p3','p4'),flags) if b}
        local=descends(canonical('BACD'),R)
        both=descends(r,R)
        assert local==(not (R & {'p3','p4'}))
        assert both==(flags[1]==flags[2])
        counts[(local,both)]+=1
    assert counts=={(True,True):2,(False,True):2,(False,False):4}
    assert all(r[a]==b and r[b]==a for a,b in (markers['p1'],markers['p2']))
    assert tuple(map(r.__getitem__,markers['p3']))==markers['p4']
    print('PASS 4 of 24 fixed-chart host permutations preserve the R10 register. A local AB swap works only without P3 and P4. On full R10 its unique fixed-chart extension swaps CD, exchanges P3/P4 and reverses the ordered roles of P1 and P2.')
    # Automorphisms of the unlabelled joined graph. Degree-six points are
    # the seams. Their deletion leaves four connected six-point pieces.
    pi={x:x for x in V}
    for a,b in markers.values(): pi[b]=a
    Y=set(pi.values())
    E={frozenset((pi[h,t],pi[h,s])) for h in H for t,s in combinations(X,2) if near(t,s)}
    assert (len(Y),len(E))==(28,48)
    seam={x for x in Y if sum(x in e for e in E)==6}
    assert seam=={a for a,b in markers.values()}
    parts=[]
    todo=Y-seam
    while todo:
        P={todo.pop()}
        while True:
            new=P|{x for e in E if e&P for x in e if x in todo}
            if new==P:break
            P=new
        parts.append(P)
        todo-=P
    assert len(parts)==4 and all(len(P)==6 and len({x[0] for x in P})==1 for P in parts)
    mates={(a[0],b[0]):a[1] for a,b in markers.values()}
    mates.update({(b[0],a[0]):b[1] for a,b in markers.values()})
    # All cube automorphisms are permutations of the three directions
    # followed by translations of the binary coordinates.
    cube=[{t:tuple(t[p[i]]^a[i] for i in range(3)) for t in X}
          for p in permutations(range(3)) for a in X]
    count=Counter()
    for sigma in permutations(H):
        g=dict(zip(H,sigma))
        if not all((g[h],g[k]) in mates for h,k in mates): continue
        opts={h:[m for m in cube if all(m[mates[h,k]]==mates[g[h],g[k]]
                     for k in H if (h,k) in mates)] for h in H}
        assert all(len(O)==2 for O in opts.values())
        for choice in product(*(opts[h] for h in H)):
            tmap=dict(zip(H,choice))
            m={(h,t):(g[h],tmap[h][t]) for h,t in V}
            assert descends(m,markers)
            f={pi[x]:pi[m[x]] for x in V}
            assert {frozenset(f[x] for x in e) for e in E}==E
            count['all']+=1
            if f[u]==v and f[v]==u:
                assert ''.join(sigma)=='BADC'
                count['exchange']+=1
                if all(m[x]==r[x] for x in V if x[0] in 'AB'):
                    count['extend']+=1
                    count['involution']+=int(all(f[f[x]]==x for x in Y))
    assert count==dict(all=128,exchange=16,extend=4,involution=2)
    print('PASS unlabelled cube graph. 128 automorphisms, 16 exchange the marked partners, 4 extend the exact AB chart swap, 2 of those are involutions. Each exchange also swaps the CD hosts.')

if __name__=='__main__':verify()
