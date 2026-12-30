"""ER177. Check the geometry, what each view can determine, and the limits of completion.

Python 3.11+ standard library. Logical comparisons only. Witness flags in
the last check are schematic. No flag, generator or identification of an
extra chart is assigned to the registered P1 state.
"""
from collections import Counter,defaultdict
from itertools import product,combinations
from pathlib import Path
import csv,json,runpy,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from ordered177 import toy,profiles,read,adjacent
from readout177 import decorate

C=range(1,7)
domain=list(product(C,repeat=4))
D={x:read(x)[0] for x in domain if len(set(read(x)))==1}
def geom():
    contact=json.loads((root/'records/contact.json').read_text(encoding='utf8'))
    assert contact['construction']['identifications']==['l_12 ~ r_11']
    q=(0,0,0)
    s,t,b0,b1,u,v=(0,-1,0),(1,0,0),(0,1,0),(-1,0,0),(0,0,1),(0,0,-1)
    def add(p,r):
        return tuple(i+j for i,j in zip(p,r,strict=True))
    def cube(p):
        return {add(p,r) for r in product(range(2),repeat=3)}
    def fill(U):
        return {z for z in U if sum(z)%2}
    A,B,X,Y,Z=map(cube,[s,(-1,0,-1),(-1,-1,0),q,b1])
    for name,chart,offset,axis in [('A',A,s,(1,1,1)),('B',B,q,(-1,1,-1))]:
        rows=contact['input_'+name]['matrix']
        pos={}
        for i,j,k in product(range(2),repeat=3):
            p=add(offset,tuple(a*b for a,b in zip(axis,(i,j,k))))
            pos[p]=(rows[i][j]=='E')^bool(k)
        assert set(pos)==chart and {k for k,z in pos.items() if z}==fill(chart)
    assert A&B=={q} and len(A|B)==15 and len(fill(A|B))==8
    def neighbors(p,chart):
        return {x for x in chart if sum(abs(a-b) for a,b in zip(x,p))==1}
    for l,r in [(s,b1),(t,b0)]:
        assert neighbors(l,A|B)&neighbors(r,A|B)=={q}
    assert len(A|B|X|Y)==21 and len(fill(A|B|X|Y))==10
    assert not X<=A|B and not Y<=A|B
    assert fill(A&X)=={s,u} and fill(A&Y)=={t,u}
    assert X&Y=={q,u} and fill(B&X)=={b1} and fill(B&Y)=={b0}
    assert fill(A&X&Y)=={u}
    assert len({frozenset(row) for chart in (A,B,X,Y) for row in combinations(fill(chart),2)})==22
    assert {p for p in fill(Z) if p[2]==0}=={b0,b1} and u in fill(Z)
    for chart,pair in [(cube((-1,-1,-1)),{b1,s}),(cube((0,0,-1)),{b0,t})]:
        assert {p for p in fill(chart) if p[2]==0}==pair
        assert v in fill(chart)
    for center in product((1,2),repeat=3):
        patch=A|B|X|Y|Z|cube((-1,-1,-1))|cube((0,0,-1))
        assert all(all(0<=k<4 for k in add(p,center)) for p in patch)
    print('PASS Registered AB, larger AXYB overlaps, optional Z and two lower cubes at all eight interior placements. No admission inferred.')

def ledger():
    """All directed neighboring comparisons with s changed and B labels fixed."""
    rows=[]
    for x in sorted(D):
        a,b,c,d=x
        for y in sorted(D):
            r,t,j,k=y
            if x[2:]!=y[2:] or not adjacent(a,r) or (b!=t and not adjacent(b,t)):
                continue
            p,q=decorate(x),decorate(y)
            delta=sum(q.values())-sum(p.values())
            mode='s' if b==t else 'st'
            if D[x]!=D[y]:
                assert mode=='st' and delta==6*(D[y]-D[x])
                assert (a,t,c,d) not in D and (r,b,c,d) not in D
            elif mode=='s':
                assert abs(delta)==1 and c in (a,r) and b==d
            else:
                assert delta==0
            rows.append((*x,r,t,D[x],D[y],mode,delta))
    assert len(rows)==160 and Counter(abs(r[-1]) for r in rows)=={6:50,1:60,0:50}
    return [('s','t','b0','b1','s_new','t_new','u_read','u_new','changed_lower','delta_weight')]+rows

def views(components):
    four={x:y for x,y in D.items() if y==toy(*x[2:])}
    assert len(four)==96
    assert all(D[x]==D[y] for x,y in product(four,repeat=2) if x[2:]==y[2:])
    lower=[(a,b,c,d) for a,b,c,d in D if a==d and b==c]
    assert lower==[(a,)*4 for a in C]
    for model in (D,four):
        groups=components(model,(0,1,2))
        assert sorted(map(len,groups))==[3,9,15,21,27,33]
        assert all(len({toy(*pair) for slot,pair in g})==1 for g in groups)
    print('PASS Six maximal common color components. Adding Z leaves 96 assignments. The two additional symmetric upper-pair constraints leave the six constant assignments.')
    # Keep a hypothetical exact ordered view without silently giving it the missing partner.
    for function,n in [(lambda a,b,c,d:(a,b),5),(lambda a,b,c,d:(a,d),5),
                        (lambda a,b,c,d:(c,b),0),(lambda a,b,c,d:(a,b,d),30)]:
        ans=defaultdict(list)
        for a,b,c,d in D:
            ans[function(a,b,c,d)].append({r for r in C if r!=a and (r,b,c,d) in D})
        common={k: set.intersection(*v) for k,v in ans.items() if set.intersection(*v)}
        assert len(common)==n and all(len(S)==1 for S in common.values())
        if n==5:
            assert set(common)=={(2,1),(4,1),(6,1),(2,6),(4,6)}
    print('PASS Nonempty intersections of changed s targets over compatible toy assignments. A alone 5, X alone 5, Y alone 0, A and X together 30 view values.')
    # Threshold checks on the direct block read only.
    for total in range(32,193):
        for step in (-6,-1,0,1,6):
            crosses=(total+step)//32!=total//32
            assert crosses==((step<0 and total%32 < -step) or (step>0 and total%32>=32-step))
    print('PASS Direct block read threshold cases checked for all integral pre-totals and shifts. No block grouping is presumed.')

def other():
    # The unique alternate if a change of s is demanded at fixed (k,b,c,d).
    # No presumption that a physical trigger calls it. The coefficient 4 below
    # is the sum of the two 2k terms in the exact set on page 6.
    obs=defaultdict(list)
    for state,k in D.items():
        a,b,c,d=state
        obs[(k,b,c,d)].append(state)
    action={}
    for (k,b,c,d),states in obs.items():
        for x in states:
            a=x[0]
            options=[z for z in states if z!=x]
            if len(states)==1:
                assert not options
                continue
            y,=options
            assert y==(4*k+1-2*b-a,b,c,d)
            action[x]=y
            assert D[x]==D[y] and abs(x[0]-y[0])==1 and x[1:]==y[1:]
        assert len({x in action for x in states})==1
    assert len(action)==60 and all(action[action[x]]==x for x in action)
    # Signed primitive choices have different domains on every double fiber.
    assert all({action[z][0]-z[0] for z in pair}=={-1,1} for pair in obs.values() if len(pair)==2)
    print('PASS The only possible changed s label, where it exists at fixed (k,b,c,d), exchanges 30 pairs. The map is an involution. Each signed primitive fails constant availability on those pairs.')

def witness():
    """Check the logic of independently witnessed B restrictions.
    Four comparisons in the order B0, Y0, B1, X1.  Values n,m are
    distinguishable identity classes. No color enters this comparison.
    """
    ok=[]
    for vals in product(('n','m'),repeat=4):
        b0,y0,b1,x1=vals
        if b0==y0 and b1==x1 and b0!=b1:
            ok.append(vals)
    assert set(ok)=={('n','n','m','m'),('m','m','n','n')}
    assert sum(row[0]=='n' and row[2]=='m' for row in ok)==1
    # Retaining one unordered pair cannot detect a swap. A marked slot
    # plus a protected assignment or an actual witnessed permutation can.
    print('PASS Local witness agreement and distinctness allow two assignments in the two-class test. An independent anchored role check distinguishes them.')

if __name__=='__main__':
    if not __debug__:raise ValueError('Assertions required')
    geom()
    ns=runpy.run_path(str(root/'overlap177.py'),run_name='__main__')
    for name in ['cuts177','ordered177','readout177']:
        runpy.run_path(str(root/(name+'.py')),run_name='__main__')
    views(ns['components'])
    other()
    witness()
    actual=list(csv.reader((root/'comparisons.tsv').open(encoding='utf8'),delimiter='\t'))
    assert actual==[list(map(str,row)) for row in ledger()]
    print('PASS 160 directed neighboring comparisons verified against comparisons.tsv.')

