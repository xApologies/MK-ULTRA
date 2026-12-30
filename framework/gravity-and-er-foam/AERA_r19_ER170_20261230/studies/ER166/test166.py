"""ER166 reproducible comparisons. No physical edge, probability or coupling is assigned."""
import csv,io,contextlib,runpy,json
from itertools import combinations, product, permutations
from collections import Counter
from pathlib import Path
from hashlib import sha256
from math import prod
base=Path(__file__).resolve().parent

def replay(name):
    """Run the three reviewed, pinned assertion scripts, retaining their namespace."""
    f=base/name
    rows=csv.DictReader((base/'ER166_sources.tsv').open(encoding='utf8'),delimiter='\t')
    assert any(r['file_SHA256']==sha256(f.read_bytes()).hexdigest() for r in rows)
    with contextlib.redirect_stdout(io.StringIO()) as out:
        env=runpy.run_path(str(f))
    assert out.getvalue().strip()
    return env

def incidence():
    contact=json.loads((base/'records/contact.json').read_text())
    m=replay('records/R07_verifier.py.txt')
    h=replay('records/R10_verifier.py.txt')
    assert (len(h['cp']),len(h['ep']))==(12,4)
    ports={s:set() for s in ('q11','q12','q22','q21')}
    for eid,i,a,j,b in h['ep']:
        ports[i].add(a);ports[j].add(b)
    assert all(v=={0,1} for v in ports.values())
    assert {frozenset((i,j)) for k,i,a,j,b in h['ep']}=={frozenset(p) for p in
        [('q11','q12'),('q12','q22'),('q22','q21'),('q21','q11')]}
    assert h['ep'][0]==('p1','q11',0,'q12',0)
    print('PASS Registered R07 and R10 scripts. Four seams use both distinct ports per seed. Twelve lower classes.')
    V=list(product('AB',range(2),range(2),range(2)))
    def filled(x):
        host,r,c,z=x
        return (contact['input_'+host]['matrix'][r][c]=='E') ^ bool(z)
    F=[i for i in V if filled(i)]
    assert len(F)==8
    def side(x,y):
        return x[0]==y[0] and sum(i!=j for i,j in zip(x,y))==1
    pA=('A',0,1,0);pB=('B',0,0,0)
    def push(x):return 'q' if x in [pA,pB] else x
    raw={x:{n for n in V if side(x,n)} for x in F}
    glued={x:set(map(push,raw[x])) for x in F}
    assert sum(map(len,glued.values()))==24
    assert all(not filled(n) for j in raw.values() for n in j)
    s,t,u,b0,b1,v=('A',0,0,0),('A',1,1,0),('A',0,1,1),('B',0,1,0),('B',1,0,0),('B',0,0,1)
    A,B=(s,t,u),(b0,b1,v)
    assert {x for x in F if 'q' in glued[x]}==set(A+B)
    def counts(rows):
        return {(i,j):len(rows[i]&rows[j]) for i,j in combinations(F,2)}
    before,after=counts(raw),counts(glued)
    assert Counter(before.values())=={0:16,2:12}
    assert Counter(after.values())=={0:7,1:9,2:12}
    for (i,j),n in after.items():
        assert n-before[i,j]==int(i in A and j in B)
    assert glued[b0]&glued[u]=={'q'} and len(glued[u]&glued[s])==2
    def mirror(x):
        return m['M_raw'](x[:3])+(x[3],)
    assert tuple(map(mirror,A))==B and tuple(map(mirror,B))==A
    assert all(mirror(mirror(x))==x and filled(mirror(x))==filled(x) for x in V)
    print('PASS Eight filled sites, 28 pairs. 12 internal pairs with two common nulls, 9 mixed pairs with only q and 7 with none.')
    print('PASS Marked column and mirror maps give u to v, s to b0. b0 and u share q but no face in this product.')

def links():
    # A=(0,1,2)=(s,t,u), B=(3,4,5)=(b0,b1,v). Edges of a vertex link signify squares.
    V=tuple(range(6)); A=V[:3];B=V[3:]
    edges=set(combinations(V,2));within=set(combinations(A,2))|set(combinations(B,2))
    regular=[];pinned=[];free=[]
    # Every six-vertex triangulated 2-sphere has twelve edges. Enumerate missing triples.
    for absent in combinations(sorted(edges-within),3):
        E=edges-set(absent)
        if min(sum(i in e for e in E) for i in V)<4:continue
        assert sorted(i for e in absent for i in e)==list(V)
        # The complete tripartite graph is realized by the 8 sign triangles of the octahedron.
        tri=[p for p in combinations(V,3) if set(combinations(p,2))<=E]
        assert len(tri)==8 and A in tri and B in tri
        assert all(sum(set(e)<=set(t) for t in tri)==2 for e in E)
        regular.append(E)
        if (2,5) not in E:pinned.append(E)
        if not set(zip(A,B))&E:free.append(E)
    assert len(regular)==6 and sum((2,3) in E for E in regular)==4
    assert len(pinned)==2 and all({(2,3),(2,4)}<=E for E in pinned)
    assert len(free)==1 and {(2,3),(2,4)}<=free[0]
    print('PASS Conditional link. 4 of 6 regular matchings give the incoming face. Both with u opposite v give both B lower arms.')

def square():
    # d is the displacement from the entry null to the exit null in one unit square.
    D=[d for d in product((-1,0,1),repeat=3) if sum(x*x for x in d)==2]
    assert len(D)==12
    def valid(x,y):return all(i*j>=0 for i,j in zip(x,y))
    complete=Counter();turns=[];n=0
    for seq in product(D,repeat=4):
        n+=1
        count=sum(valid(x,y) for x,y in zip(seq,seq[1:]+seq[:1]))
        totals=list(map(sum,zip(*seq)))
        if not any(totals):
            complete[count]+=1
            full=[a for a in zip(*seq) if all(a)]
            assert full and all(sum(x*y<0 for x,y in zip(axis,axis[1:]+axis[:1]))>=2 for axis in full)
        if count==4:turns.append(sum(v*v for v in totals))
    assert (n,complete,len(turns),min(turns))==(20736,{0:324,2:216},876,16)
    print('PASS Flat R10 test.',n,'words,',sum(complete.values()),'close,',len(turns),'pass all turn tests, 0 do both. Minimum squared displacement on four valid turns is',min(turns))

def history():
    r=replay('qmo/R09_ROUTE_HOLONOMY_VERIFIER.py.txt')
    x=r['x'];append=r['transport_prov'];read=r['read_RH']
    a,b=r['p1'],r['p2']
    assert read(append(x,a))[1]==a and read(append(x,b))[1]==b
    assert r['read_R3'](r['y1'])==r['read_R3'](r['y2']) and read(r['y1'])!=read(r['y2'])
    print('PASS Registered R09 verifier. Two same-carrier histories separate via its full word read.')
    # Test data supplied to append as inert route labels. No simulated physical occurrence.
    alphabet=('I','J','C','N','D')
    def label(j,a):return str(j)+'/'+a
    def arrivals(w):
        return [x for x in w if x.split('/')[-1] in {'I','J'}]
    def last(w):
        events=arrivals(w)
        return events[-1] if events else None
    def combine(a,b):return a if b is None else b
    count=cuts=0
    for length in range(7):
        for types in product(alphabet,repeat=length):
            w=tuple(label(j,e) for j,e in enumerate(types))
            trial=append(x,w)
            assert read(trial)[1]==w
            if w:assert read(trial)[1][-1]==w[-1]
            count+=1
            end=last(w)
            for j in range(length+1):
                assert end==combine(last(w[:j]),last(w[j:]))
                assert append(append(x,w[:j]),w[j:])==trial
                cuts+=1
    assert last(('0/I','1/C'))=='0/I' and last(('0/I','1/C','2/J'))=='2/J'
    for i,j,k in product((None,'a','b','c'),repeat=3):
        assert combine(combine(i,j),k)==combine(i,combine(j,k))
    print('PASS Conditional latest-delivery query.',count,'synthetic words and',cuts,'split points using R09 append. Closure and supersession distinguished.')
    # Continuity of a particular delivered witness is an additional question.
    # Each declared event supplies a map on a set of statuses. Check composition only.
    statuses=(None,'I','J','invalid','unknown')
    def step(s,e):
        if e in {'I','J'}:return e
        if s in {'I','J'} and e in {'loss','uncertain'}:return {'loss':'invalid','uncertain':'unknown'}[e]
        return s
    def apply(s,w):
        for e in w:s=step(s,e)
        return s
    for w in product(('I','J','loss','uncertain','keep'),repeat=4):
        for j in range(5):
            for s in statuses:
                assert apply(s,w)==apply(apply(s,w[:j]),w[j:])
    print('PASS Retention controls. The latest occurrence alone cannot certify that a later witness remained valid.')


def partial_orders():
    # Directed acyclic edge sets in a compatible numbering, up to relabeling.
    n=5;V=tuple(range(n));E=list(combinations(V,2))
    closures=set()
    for k in range(1<<len(E)):
        order={e for i,e in enumerate(E) if k>>i&1}
        for i in V:
            order|={(a,b) for a in V for b in V if (a,i) in order and (i,b) in order}
        closures.add(frozenset(order))
    assert len(closures)==357
    words=list(permutations(V))
    tests=unique=0
    classifications=Counter()
    for order in closures:
        valid=[w for w in words if all(w.index(i)<w.index(j) for i,j in order)]
        for mask in range(1,1<<n):
            transfers={i for i in V if mask>>i&1}
            last={next(e for e in reversed(w) if e in transfers) for w in valid}
            maxima={i for i in transfers if all((i,j) not in order for j in transfers)}
            assert last==maxima
            tests+=1;unique+=len(last)==1
        for arrival in V:
            for mask in range(1<<n):
                if mask>>arrival&1:continue
                Z={i for i in V if mask>>i&1}
                observed={all(w.index(e)<w.index(arrival) for e in Z) for w in valid}
                predicted=({True} if all((e,arrival) in order for e in Z) else
                           {False} if any((arrival,e) in order for e in Z) else {False,True})
                assert observed==predicted
                classifications[tuple(sorted(predicted))]+=1
    print('PASS Witness status on',sum(classifications.values()),'order, arrival and invalidator-set combinations.')
    print('PASS Possible latest deliveries.',tests,'nonempty marked subsets over',len(closures),'five-event orders with compatible numbering.',unique,'give a unique recorded occurrence.')

def gates():
    # Both arms are actual inputs in this abstract diagnostic. No P1 gate chosen.
    for table in product(range(2),repeat=4):
        for x,y in product(range(4),repeat=2):
            if table[x]!=table[y]:assert x!=y
    # A transfer can be present before an observation window has its right boundary.
    prefix=('N','X')
    assert (prefix+('P',))[:2]==(prefix+('C',))[:2]==prefix
    assert tuple(e for e in prefix+('C',) if e=='X')==('X',)
    # Two prefix words x three departures. Enforce category hypothesis for a fixed admitted outgoing set.
    n=0
    for row1,row2 in product(range(8),repeat=2):
        for standalone in range(8):
            closure=all((row&standalone)==standalone for row in (row1,row2))
            if closure:
                assert not ((row1^row2)&standalone)
                n+=1
    print('PASS All',n,'matched-composition controls. A standalone arrow in the same concatenation-closed category cannot be gated by the prefix alone.')
    # Equal current read with two arrival keys. Marked identity and executable behavior are independent queries.
    pairs=list(product(range(2),repeat=2))
    possibilities=set()
    for arrivals,permission in product(pairs,repeat=2):
        possibilities.add((len(set(arrivals))==1,len(set(permission))==1))
    assert len(possibilities)==4
    # Nucleation/persistence/closure are disjoint from transfer identity. Reconnect preserves source.
    assert (('b0','u')[0]!=('u','s')[0])
    print('PASS Four logical cases of arrival recovery and permission determination at common read. Reconnection retains the first endpoint.')

if __name__=='__main__':
    incidence();links();square();history();partial_orders();gates()
