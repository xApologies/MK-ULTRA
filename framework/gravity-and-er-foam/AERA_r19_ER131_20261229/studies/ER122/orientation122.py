"""ER122. Compare extensions of the R07 lower mirror.
Standard aligned bit charts test orientation. No physical frame is chosen.
The square calculation is a formal whole-chart composition test only.
"""
from pathlib import Path
from itertools import product,permutations,combinations
from collections import Counter
import json

def verify(r10, folder=None):
    if not __debug__:raise RuntimeError("Enable assertions.")
    root=Path(folder or Path(__file__).resolve().parent)
    data=json.loads((root/'contact.json').read_text(encoding='utf8'))
    bit=(0,1)
    V=set(product(bit,repeat=3))
    lower={p for p in V if not p[-1]}
    upper=V-lower
    def E(h,x):
        i,j,z=x
        return (data['input_'+h]['matrix'][i][j]=='E')!=bool(z)
    F={h:{x for x in V if E(h,x)} for h in 'AB'}
    assert len(F['A'])==len(F['B'])==4 and F['A']==V-F['B']
    P={h:sorted(lower-F[h]) for h in 'AB'}
    a,b=P['A'][0],P['B'][0]
    assert (a,b)==((0,1,0),(0,0,0))
    def m(x):return x[0],x[1],1-x[2]
    def M(x):return x[0],1-x[1],x[2]
    u,v=m(a),m(b)
    assert M(a)==b and M(u)==v
    ref={x:M(x) for x in V}
    def near(x,y):return sum(i!=j for i,j in zip(x,y))==1
    def graph(g):
        return all(near(x,y)==near(g[x],g[y]) for x,y in combinations(V,2))
    def inv(g):return {v:k for k,v in g.items()}
    assert all(M(M(x))==x and M(m(x))==m(M(x)) for x in V)

    # Full lower restriction. Enumerate all upper bijections.
    extensions=[]
    for c in permutations(sorted(upper)):
        g={x:M(x) for x in lower}
        g.update(zip(sorted(upper),c))
        if {g[x] for x in F['A']}!=F['B']:continue
        assert len(inv(g))==len(V) and all(inv(g)[g[x]]==x for x in V)
        extensions.append(g)
    assert len(extensions)==4 and sum(g[u]==v for g in extensions)==2
    assert [g for g in extensions if graph(g)]==[ref]
    assert [g for g in extensions if all(g[m(x)]==m(g[x]) for x in lower)]==[ref]
    na={x for x in V if near(a,x)}
    nb={x for x in V if near(b,x)}
    base={(x,M(x)) for x in na&lower}
    partial=[]
    for k in range(2,4):
        for t in combinations(product(na,nb),k):
            if base<=set(t) and len({x for x,y in t})==len({y for x,y in t})==k:
                partial.append(set(t))
    assert partial==[base,base|{(u,v)}]
    print('PASS R07 lower mirror. Four label-preserving bijections, two with u to v, one preserving the graph or the column map. Of two partial incident bijections, only the total one includes the upper pair.')

    # Graph isomorphisms of the cube fixing the designated contact pair.
    # All permutations of a corner's three neighbors extend uniquely.
    marked=[]
    for p in permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(3),2))
        for f in V:
            g={x:tuple(x[j]^f[i] for i,j in enumerate(p)) for x in V}
            if g[a]!=b:continue
            D=sign*(-1)**sum(f)
            assert graph(g) and {g[x] for x in F['A']}==F['B']
            assert D==-sign
            assert (g[u]==v)==({g[x] for x in lower}==lower)==(g[P['A'][1]]==P['B'][1])
            marked.append((g,D))
    assert Counter((g[u]==v,D) for g,D in marked)=={(True,-1):1,(True,1):1,(False,-1):2,(False,1):2}
    assert {tuple(g[x] for x in sorted(na)) for g,D in marked}==set(permutations(nb))
    assert [(g,D) for g,D in marked if all(g[x]==M(x) for x in lower)]==[(ref,-1)]
    t,=[g for g,D in marked if D==1 and g[u]==v]
    assert all(t[x]==(1-x[1],x[0],x[2]) for x in V)
    assert all(t[x]!=M(x) for x in F['A']&lower)
    print('PASS marked cube isomorphisms. Six send a to b, three proper. Two also send u to v. Only the reflection agrees with every R07 lower image in the aligned charts.')

    # Conditional full-chart comparisons only. Do not identify an unrelated
    # overlap with the domain of a transport or infer physical holonomy.
    names={s.name:dict(q11='A',q12='B',q22='C',q21='D')[s.name] for s in r10['s2'].values()}
    model={names[s.name]:dict(L='A',R='B')[s.chirality] for s in r10['s2'].values()}
    assert model==dict(A='A',B='B',C='A',D='B')
    pairs=[]
    for _,x,i,y,j in r10['ep']:
        x,y=names[x],names[y]
        if model[x]=='B':x,y,i,j=y,x,j,i
        assert model[x]=='A' and model[y]=='B'
        pairs.append((x,y,m(P['A'][i]),m(P['B'][j])))
    assert [(x,y) for x,y,_,_ in pairs]==[('A','B'),('C','D'),('A','D'),('C','B')]
    counts=Counter()
    for family in product(extensions,repeat=4):
        path={}
        matches=[]
        for g,(x,y,s,t) in zip(family,pairs):
            path[x,y]=g
            path[y,x]=inv(g)
            matches.append(g[s]==t)
        def returned(z):
            for x,y in zip('ABCD','BCDA'):z=path[x,y][z]
            return z
        counts[(all(matches),all(returned(z)==z for z in V))]+=1
    assert counts=={(True,True):8,(True,False):8,(False,True):56,(False,False):184}
    chart_signs=[dict(zip('ABCD',s)) for s in product((-1,1),repeat=4)]
    aligned=[s for s in chart_signs if all(-s[x]*s[y]==1 for x,y,_,_ in pairs)]
    assert len(aligned)==2 and all(s['A']==s['C']==-s['B']==-s['D'] for s in aligned)
    print('PASS optional R10 whole-chart test. Of 256 choices, 64 compose to identity and 8 of those also match all partners. Exactly two patterns of chart orientation signs would convert all four determinant signs to positive if such changes were allowed.')

if __name__=='__main__':
    import runpy,io
    from contextlib import redirect_stdout
    with redirect_stdout(io.StringIO()):
        r10=runpy.run_path(str(Path(__file__).resolve().parent/'R10_verifier.py.txt'))
    verify(r10)
