"""ER178. Structural and projected checks. No physical event is selected."""
from pathlib import Path
import sys,json,csv,runpy
from collections import Counter,defaultdict
from itertools import product,combinations
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from views178 import C,D,q,candidates,observation,choice,cuts,traces,A_alone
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
    assert A&X=={q,s,u,add(s,u)} and s not in neighbors(u,A|X)
    assert A&B&X=={q} and B&X=={q,b1}
    print("PASS Registered A,B and optional X,Y geometry. The full A,X intersection has fills s,u. The B,X intersection has fill b1.")

def statistic():
    outs=defaultdict(set)
    for x,k in D.items():
        a,b,c,d=x
        M=a+b-2*k
        N=a+d-2*k
        assert M in (0,1) and N in (0,1)
        assert (2*k-a+M,2*k-a+N)==(b,d)
        eta=M+N
        expected=1-eta if (a+1-eta) in C else 0
        assert choice(x)==expected
        outs[a,k].add((d,choice(x)))
        if len(candidates(a,k))==1 and choice(x):
            assert len(candidates(a+choice(x),k))==2
    assert len(outs)==21 and sum(len(v)==4 for v in outs.values())==10
    assert {(d,choice((2,b,2,d))) for b,d in product((4,5),repeat=2)}=={(4,1),(5,-1),(4,0),(5,0)}
    print('PASS Remainders, clipped directions, all 10 four-answer views and loss of a unique post-view label on all 5 forced changes.')

def replay():
    # Check ER177 projected comparisons by generating all pairs independently.
    allpairs=set()
    for x,y in product(D,repeat=2):
        if x[2:]!=y[2:] or (x[0]-y[0])%6 not in (1,5) or (x[1]-y[1])%6 not in (0,1,5):continue
        allpairs.add((x,y))
    observed=set()
    G=defaultdict(list)
    with (root/'comparisons.tsv').open(encoding='utf8') as f:
        for row in csv.DictReader(f,delimiter='\t'):
            a,b,c,d,r,t,k,l=(int(row[j]) for j in ('s','t','b0','b1','s_new','t_new','u_read','u_new'))
            x=(a,b,c,d)
            y=(r,t,c,d)
            assert D[x]==k and D[y]==l and (x,y) not in observed
            assert row['changed_lower']==('s' if b==t else 'st')
            assert (r-a)+(t-b)+4*(l-k)==int(row['delta_weight'])
            G[(a,k,r,l)].append((x,y))
            observed.add((x,y))
    assert observed==allpairs and len(observed)==160
    assert len(G)==60
    seen=Counter()
    tab=['s_old\tu_old\ts_now\tu_now\tb1_fixed\tcomparisons\ts_only\tjoint\tnext_s_only_options']
    for (a,k,r,l),pairs in sorted(G.items()):
        d=max(2*k-a,2*l-r)
        assert d==k+l+(1-a-r)//2
        assert {x[3] for x,y in pairs}=={d}
        steps={choice(y) for x,y in pairs}
        assert steps in ({1},{-1},{0},{0,1},{0,-1})
        stat='mixed' if 0 in steps and len(steps)>1 else 'blocked' if steps=={0} else 'forced'
        seen[k==l,stat]+=1
        one=sum(x[1]==y[1] for x,y in pairs)
        if one:
            assert k==l and {choice(y) for x,y in pairs if x[1]==y[1]}=={a-r}
        letters={0:'none',1:'up',-1:'down'}
        tab.append('\t'.join(map(str,[a,k,r,l,d,len(pairs),one,len(pairs)-one,','.join(letters[u] for u in sorted(steps))])))
    assert seen=={(True,'mixed'):25,(True,'forced'):5,(False,'mixed'):16,(False,'forced'):4,(False,'blocked'):10}
    data='\n'.join(tab)+'\n'
    assert (root/'traces.tsv').read_text(encoding='utf8')==data
    print('PASS 60 prior traces. Next s-only alternatives by common k fixed/changed, in order forced, blocked, ambiguous: (5,0,25), (4,10,16).')
    # With d free to change, the same two readings can lose d.
    x,y,z=(2,4,2,4),(3,4,2,4),(3,4,2,3)
    assert (x,y) in observed and (x,z) not in observed
    assert (observation(x),observation(y))==((2,3),(3,3))
    assert observation(y)==observation(z) and choice(y)==-1 and choice(z)==0
    print('PASS Example with d free. Equal traces can encode different final partners and different alternative sets.')

def trace_formula():
    # One- and two-read intersections and all sets of s values at fixed d.
    for d in C:
        for n in range(1,7):
            for word in combinations(C,n):
                P=[candidates(a,q(a,d)) for a in word]
                I=set.intersection(*P)
                assert d in I
                assert (len(I)==1)==(any(len(t)==1 for t in P) or len({a%2 for a in word})==2)
        for a,r in product(C,repeat=2):
            k,l=q(a,d),q(r,d)
            if (a-r)%2:
                assert d==max(2*k-a,2*l-r)==k+l+(1-a-r)//2
            else:
                assert 2*(l-k)==r-a and candidates(a,k)==candidates(r,l)
    A=[(a,b,r) for a,b,r in product(C,repeat=3) if (a-r)%6 in (1,5)]
    assert len(A)==72 and sum(q(a,b)==q(r,b) for a,b,r in A)==30
    assert sum(abs(a-r)==5 for a,b,r in A)==12
    assert all(q(a,b)!=q(r,b) for a,b,r in A if abs(a-r)==5)
    print('PASS All 378 nonempty s-label subsets with fixed d. A-only 72 neighboring comparisons, 30 hidden and 42 visible.')

def common_bx():
    # Compute connected components in the co-occurrence graph. Vertices
    # remember the chart, including on apparently identical pairs.
    links=set()
    for a,b,c,d in D:
        links.add((('B',c,d),('X',a,d)))
    assert len(links)==91
    nodes=set()
    adj=defaultdict(set)
    for p,r in links:
        nodes.update([p,r])
        adj[p].add(r)
        adj[r].add(p)
    assert len(nodes)==72
    parts=[]
    while nodes:
        todo=[next(iter(nodes))]
        part=set()
        while todo:
            t=todo.pop()
            if t in part:continue
            part.add(t)
            todo.extend(adj[t]-part)
        nodes-=part
        parts.append(part)
    assert len(parts)==6 and all(len(P)==12 and len({x[2] for x in P})==1 for P in parts)
    for j in range(1,6):
        for d in C:
            if (j+d)%2==0:x=(j,d,j+1,d)
            elif d>1:x=(j,d-1,j+1,d)
            else:x=(j+1,2,j,d)
            assert x in D
    print('PASS B versus X pair-only observations. 72 vertices and 91 co-occurrences give 6 connected components indexed exactly by d.')


def closure():
    # Three local records: start, changed, returned. Each comes with
    # either of two schematic certificates. The returns share labels.
    states=list(product(range(3),'mn'))
    views={
      'labels':lambda j,m:j%2,
      'occupant':lambda j,m:m,
      'labels+occupant':lambda j,m:(j%2,m),
      'record':lambda j,m:j,
      'record+occupant':lambda j,m:(j,m)}
    count=Counter()
    for f in product(range(6),repeat=6):
        if any(f[f[i]]!=f[i] for i in range(6)):continue
        count['all']+=1
        for key,view in views.items():
            vals=[view(*s) for s in states]
            preserve=all(vals[i]==vals[f[i]] for i in range(6))
            recover=all(f[i]!=f[j] or vals[i]==vals[j] for i,j in product(range(6),repeat=2))
            assert recover==preserve
            if preserve:count[key]+=1
    assert count=={'all':1057,'labels':123,'occupant':100,'labels+occupant':9,'record':27,'record+occupant':1}
    print('PASS 6 schematic states. Strict idempotents:',dict(count))
    # A comparison of two transports might agree because both swapped.
    # No independent B endpoint or occupant preservation follows that way.
    same=('m','n')
    flip=same[::-1]
    assert sum(B==X for B,X in product((same,flip),repeat=2))==2
    assert sum(B==X==same for B,X in product((same,flip),repeat=2))==1
    assert flip[1]==same[0] and flip[0]!=same[0]
    print('PASS Matching transports alone admit a simultaneous swap. The pointed test excludes it.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    import event178
    geom();event178.verify();cuts();statistic();traces();replay();trace_formula();A_alone();common_bx();closure()
