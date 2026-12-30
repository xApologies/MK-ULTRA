"""ER188. Exact finite diagnostics only. No assignment of P1 states or laws."""
import csv, json, io
from collections import Counter, defaultdict
from itertools import product, combinations
from pathlib import Path
BASE=Path(__file__).resolve().parent

def tab(name,rows,write=False):
    out=io.StringIO()
    csv.writer(out,delimiter='\t',lineterminator='\n').writerows(rows)
    path=BASE/name
    if write:
        path.write_bytes(out.getvalue().encode('utf8'))
    assert path.read_bytes()==out.getvalue().encode('utf8'),name

def rows(name):
    with (BASE/'records'/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))

def powerset(S):
    for n in range(len(S)+1):
        yield from (frozenset(p) for p in combinations(S,n))

def archive(write):
    q='010'
    a='001'
    s='000'
    u='011'
    # Glued cube side graph. A and B have different bit addresses for q.
    def addr(host,bits):
        return 'q' if (host,bits) in {('A','010'),('B','000')} else host+bits
    adj=defaultdict(set)
    for h in 'AB':
        for bits in map(''.join,product('01',repeat=3)):
            for j in range(3):
                z=bits[:j]+str(1-int(bits[j]))+bits[j+1:]
                adj[addr(h,bits)].add(addr(h,z))
    assert len(adj)==15 and len(adj['q'])==6 and 'A000' not in adj['A011']
    assert adj['A011']&adj['A000']=={'q','A001'}
    assert adj['B100']&adj['A000']=={'q'}
    walks={(m,v) for m in adj['A011'] for v in adj[m] if v!='A011'}
    assert len(walks)==9
    print('PASS Glued cube carrier. 15 positions, no us side, two length-two us walks, no mixed square based on b1,s.')
    names={}
    for r in rows('EDGE_GENERATOR_DICTIONARY.csv'):
        assert r['typing_status']=='WORK_LAYER_TYPED_GENERATOR_PAIR'
        i,j=r['vertex_u'][1:],r['vertex_v'][1:]
        assert sum(x!=y for x,y in zip(i,j))==1
        for g,x,y in [(r['generator_forward'],i,j),(r['generator_reverse'],j,i)]:
            assert g==f'a_v{x}->v{y}' and g not in names
            names[g]=(x,y)
    assert len(names)==len(set(names.values()))==24 and (u,s) not in names.values()
    paths={}
    for r in rows('ROUTE_WORD_CATALOG.csv'):
        w=r['history_word']
        left,right=w.split(' o ')
        i,m=names[right]
        n,j=names[left]
        assert m==n and (i,m,j)==tuple(r[k+'_type'][1:] for k in ('source','midpoint','target'))
        assert w not in paths
        paths[w]=(i,m,j)
    assert len(paths)==len(set(paths.values()))==24
    assert {w for w in paths.values() if w[0]==s and w[2]==u}=={(s,q,u),(s,a,u)}
    assert not any(w[0]==u and w[2]==s for w in paths.values())
    fwd=Counter()
    rev=Counter()
    directed=0
    lookup={}
    table=[['state_id','undirected_count','distinct_oriented_names','stored_words','000_010_011','000_001_011','reverse_letters_010','reverse_letters_001']]
    for r in rows('STATE_BANDWIDTH_HISTORY_TYPING.csv'):
        id_=int(r['state_id'])
        assert id_ not in lookup and r['Common_Fabric_typing']=='LOCAL_SURROGATE_ONLY'
        W={paths[w] for w in r['persistent_history_word_set'].split(' || ')}
        G={edge for w in W for edge in (w[:2],w[1:])}
        N=len({frozenset(e) for e in G})
        assert N==int(r['A_B_local_generator_count'])
        assert len(W)==int(r['persistent_history_word_count'])
        directed+=N==len(G)
        f=tuple(int((s,m,u) in W) for m in (q,a))
        z=tuple(int({(u,m),(m,s)}<=G) for m in (q,a))
        assert all((u,m,s) not in W for m in (q,a))
        fwd[f]+=1
        rev[z]+=1
        lookup[id_]=(G,W)
        table.append([id_,N,len(G),len(W),*f,*z])
    assert directed==56 and len(lookup)==224
    assert fwd=={(0,0):165,(1,0):25,(0,1):25,(1,1):9}
    assert rev=={(0,0):207,(1,0):5,(0,1):12}
    G,W=lookup[424]
    J,V=lookup[1708]
    assert G==J and len(G)==6 and len(W&V)==3
    assert W-V=={(s,q,'110')} and V-W=={(s,q,u)}
    assert {(s,q,u),(s,a,u)}<=lookup[2772][1]
    assert {(u,a),(a,s)}<=lookup[936][0] and {(u,q),(q,s)}<=lookup[1172][0]
    tab('E023_word_check.tsv',table,write)
    print('PASS E023. 224 rows. Stored s-to-u words by midpoint 010 only, 001 only, both, neither = 25,25,9,165.')
    print('PASS Reverse letters appear separately in 5+12 rows. Zero stored reverse words. Matched 424 and 1708. Undirected counts agree in 224, directed in 56.')

def reach(arcs,nodes):
    R={(x,x) for x in nodes}|set(arcs)
    for k in nodes:
        R|={(i,j) for i in nodes for j in nodes if (i,k) in R and (k,j) in R}
    return frozenset(R)

def graph_check():
    data=json.loads((BASE/'records/FINITE_RELATIONAL_QUOTIENT_MODEL.json').read_text(encoding='utf8'))
    e={r['portal']:(r['source'],r['target']) for r in data['bandwidth']['bus_edges']}
    V=sorted(data['resolution']['fine_example'])
    assert len(e)==8 and V==['r'+str(i) for i in range(6)]
    assert all(p=='p'+x[1]+y[1] and abs(int(x[1])-int(y[1]))==1 for p,(x,y) in e.items())
    seen=set()
    for F in powerset(sorted(e)):
        R=reach([e[p] for p in F],V)
        assert F=={p for p,st in e.items() if st in R}
        seen.add(R)
    assert len(seen)==256
    certain=set()
    for p,(x,y) in e.items():
        other=[(i,j) for i,j in e.values() if i==x and j!=y and (j,y) in reach(e.values(),V)]
        if not other:
            certain.add(p)
            continue
        (i,j),=other
        assert (j,i) in e.values()
        W={(x,),(x,j),(x,j,x),(x,j,x,y)}
        Z=W|{(x,y)}
        for L in (W,Z):
            assert all(w[:k] in L for w in L for k in range(1,len(w)+1))
            assert all(st in e.values() for w in L for st in zip(w,w[1:]))
        assert {w[-1] for w in W}=={w[-1] for w in Z} and (x,y) not in W
    assert certain=={'p01','p32','p45'}
    print('PASS R63. All 256 fixed filters separated, 2048 membership decisions. Dynamic endpoint-only test with no hidden waits settles p01,p32,p45 universally. Five explicit counterpairs.')
    # Same all-pairs reachability despite different local primitives on the cyclic product.
    V=list(product(range(6),repeat=2))
    tor={(x,y) for x,y in product(V,repeat=2) if sum(i!=j for i,j in zip(x,y))==1 and all((j-i)%6 in (0,1,5) for i,j in zip(x,y))}
    forward={(x,y) for x,y in tor if all((j-i)%6 in (0,1) for i,j in zip(x,y))}
    assert len(tor)==144 and len(forward)==72 and reach(forward,V)==reach(tor,V)==set(product(V,repeat=2))
    print('PASS Fixed cyclic comparison. 72 forward edges and all 144 directed edges give the same 1296 ordered reachability pairs.')


def labels(write):
    C=range(1,7)
    def k(x):
        a,b,c,d=x
        return (a+b)//2
    def ok(x):
        a,b,c,d=x
        return k(x)==(a+d)//2==(b+c)//2
    S=set(filter(ok,product(C,repeat=4)))
    assert len(S)==121
    for c,d in product(C,repeat=2):
        sig=(-1)**(c+d)
        F={(c,d),(c+sig,d),(c,d+sig),(c-sig,d-sig)}
        assert {(a,b) for a,b,i,j in S if (c,d)==(i,j)}=={(a,b) for a,b in F if a in C and b in C}
        for a,b in F:
            if a in C and b in C:
                assert k((a,b,c,d))==(c+d)//2-(sig if a!=c and b!=d else 0)
    def near(x,y):
        return all((i-j)%6 in (0,1,5) for i,j in zip(x,y))
    count=Counter()
    same=0
    rival={}
    display=[['a_s','b_t','c_b0','d_b1','k','s_only_target_ab','t_only_target_ab','joint_target_ab','joint_same_X_as_s','alternate_c_with_s']]
    def pair(L):
        assert len(L)<=1
        return next((str(x[0])+','+str(x[1]) for x in L),'-')
    for x in sorted(S):
        a,b,c,d=x
        ys={y for y in S if y[2:]==x[2:] and y!=x and near(x,y)}
        assert all(max(abs(i-j) for i,j in zip(x,y))==1 for y in ys)
        singles={y for y in ys if y[1]==b}
        tonly={y for y in ys if y[0]==a}
        joint=ys-singles-tonly
        kind=''.join(z for z,t in zip('stj',[singles,tonly,joint]) if t)
        count[kind]+=1
        twin=False
        other='-'
        if singles:
            (y,)=singles
            delta=(-1)**(a+d)
            new=a+delta
            assert b==d and y==(new,d,c,d) and c in (a,new) and k(y)==k(x)
            formula={(a,d+delta),(a-delta,d-delta)} if c==a else {(new,d-delta)}
            r={(j,l) for j,l in formula if j in C and l in C}
            assert r=={z[:2] for z in ys-singles}
            rival[(d,a,c==a)]=r
            twin=any(z[0]==new and k(z)==k(y) for z in joint)
            assert twin==(c==new and d-delta in C)
            same+=twin
            other=a+new-c
            z=(new,b,other,d)
            assert z in S and near(x,z) and other!=c and k(x)==k(z)
            # A, X, Y, B, su, b1u, b0u, tu all change at most one slot.
            for i,j in [(0,1),(3,0),(2,1),(2,3),(0,4),(3,4),(2,4),(1,4)]:
                assert sum((x+(k(x),))[l]!=(z+(k(z),))[l] for l in [i,j])<=1
        display.append([*x,k(x),pair(singles),pair(tonly),pair(joint),int(twin) if singles else '-',other])
    assert count=={'s':6,'t':6,'j':26,'st':9,'sj':29,'tj':29,'stj':16}
    assert len(rival)==60 and same==25
    for d,a,bit in rival:
        assert rival[d,a,bit]!=rival[d,a,not bit]
    assert len({(d,a) for d,a,bit in rival})==30
    assert (3,2,2,2) in S and (2,2,2,2) in S and (2,3,2,2) in S and (2,2,3,2) in S
    assert (3,3,2,2) not in S
    tab('mixed_labels.tsv',display,write)
    print('PASS Three toy reads. 121 of 1296 assignments. s,t,j,st,sj,tj,stj counts 6,6,26,9,29,29,16.')
    print('PASS Fixed B labels. 60 starts allow s, 54 with rivals. 25 have a joint rival matching X and k. The c=a distinction resolves 30 of 30 ambiguous signed rival lists given X and s compatibility.')
    print('PASS Relax c. All 60 have an s and b0 endpoint alternative preserving the s-only X and k. No physical lift inferred.')

def supports():
    # Two distinguishable classes K and R, arbitrary sets of exact requirements
    # on an abstract pair of tokens. This is a Boolean identity check.
    L=list(powerset(('p','q')))
    subsets=list(powerset(L))
    n=0
    any_isolation=0
    for K,R in product(subsets,repeat=2):
        can=False
        for M in L:
            direct={cl for cl,f in [('K',K),('R',R)] if any(t<=M for t in f)}
            union=set()
            for t in L:
                if t<=M:
                    if t in K:union.add('K')
                    if t in R:union.add('R')
            assert union==direct
            can|=direct=={'K'}
            n+=1
        assert can==any(all(not (r<=z) for r in R) for z in K)
        any_isolation+=can
    assert n==1024
    print('PASS Positive token requirements. Verified 1024 combinations of class supports and masks. Isolation possible in',any_isolation,'of 256 support systems with unrestricted masks.')
    # Any two maps into the same section along pure nested restrictions
    # produce the diagonal (z,z). Use two possible missing edge decorations.
    U={0:'z',1:'z'}
    assert U[0]==U[1] and (U[0],U[0])==(U[1],U[1])
    assert len({(U[i],i) for i in U})==2
    # Different event-level witnesses cannot be spliced.
    pre={'g','r'}
    success={'g'}
    marked={'r'}
    assert pre&success and pre&marked and not pre&success&marked
    assert len(pre)==2 and len(pre&success)==1
    # A literal prefix identifies an appended parent token, not its unprovided local restrictions.
    h=('e',)
    assert {w[len(h):][0] for w in (h+(g,) for g in pre)}==pre
    print('PASS Logical controls for a repeated read, incompatible stage witnesses, and literal History cancellation.')

def check(write=False):
    archive(write)
    graph_check()
    labels(write)
    supports()

if __name__=='__main__':
    check()

