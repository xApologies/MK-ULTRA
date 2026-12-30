"""ER137. Registration, exact History and typed interface diagnostics.
One-use seam words concern the register only. All other examples below are
finite logical tests, with no assignment of an operative Genesis transition.
"""
from pathlib import Path
from itertools import permutations, product
from collections import Counter
from hashlib import sha1,sha256
import json, sqlite3, csv
root=Path(__file__).resolve().parent

def sources():
    entries=json.loads((root/'case_sources.json').read_text(encoding='utf8'))
    assert len(entries)==3
    for file,rec in entries.items():
        z=(root/file).read_bytes()
        assert rec['path'].endswith('/'+file)
        assert sha256(z).hexdigest()==rec['sha256']
        assert sha1(b'blob %d\0'%len(z)+z).hexdigest()==rec['blob']
    db=root/'R47_TORUS_LIFT_PORTAL_BRIDGE.sqlite'
    con=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
    try:
        counts=dict(qmos=10,edges=9,metadata=7,theorems=4,bridge_steps=5,roadblocks=1)
        assert {r[0] for r in con.execute("select name from sqlite_master where type='table'")}==set(counts)
        assert con.execute('pragma integrity_check').fetchone()==('ok',)
        for k,n in counts.items():
            assert con.execute('select count(*) from '+k).fetchone()==(n,)
        objects=dict(con.execute('select address,status from qmos'))
        assert len(objects)==10 and objects['@r47/portal_generator']=='SOURCE_ALIGNED_DERIVED'
        assert all(a in objects and b in objects for a,b in con.execute('select source,target from edges'))
        assert con.execute("select address from roadblocks").fetchall()==[('@open/portal_to_hidden_edge',)]
    finally:
        con.close()
    print('PASS R47 database. 10 QMO entries, 9 links between those entries, 4 theorems, 5 bridge steps, 1 roadblock, 7 metadata rows.')
    a,b=[json.loads(row) for row in (root/'ROAD_HISTORY.jsonl').read_text(encoding='utf8').splitlines()]
    assert a['semantic_state_hash']==b['semantic_state_hash'] and a['history_token']!=b['history_token']
    assert a['from_presentation']==b['to_presentation']=='WHITE_SUPERPOSE'
    assert a['to_presentation']==b['from_presentation']=='BLACK_NEON'
    print('PASS Rainbow Road log. 2 different tokens, 1 semantic hash, presentation returned.')
    with (root/'PORTAL_TRANSACTION_CONTRACT_AUDIT.csv').open(encoding='utf8',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==len({r['state_id'] for r in rows})==296
    assert Counter(r['persistence_contract'] for r in rows)=={'PASS':224,'NOT_UNIFORMLY_PASSED':72}
    for r in rows:
        assert r['full_portal_transaction_success']=='BLOCKED_BY_UNRESOLVED_REQUIRED_FIELDS'
        assert all(r[k].startswith('UNRESOLVED') for k in ('basin_distribution','invariant_residue'))
        assert all(r[k].startswith('PARTIAL') for k in ('bandwidth_required','closure_target'))
    print('PASS E012 audit. 296 rows, 224 persistence passes, 72 not uniform, 296 unresolved transactions.')

def register(t,r7,r10):
    names={'q11':'A','q12':'B','q21':'D','q22':'C'}
    ports={h:sorted(x for x in t.g if x[0]==h and x[3]==0 and t.pi[x] not in t.F) for h in t.hosts}
    seams={p:frozenset((ports[names[h]][i],ports[names[k]][j])) for p,h,i,k,j in r10['ep']}
    assert set(seams.values())==t.S and seams['p1']==t.q
    letters=tuple(seams)
    def wordmap(w):
        pi={x:frozenset([x]) for x in t.g}
        for s in w:
            for x in seams[s]: pi[x]=seams[s]
        return pi
    W={w for j in range(5) for w in permutations(letters,j)}
    live={w for w in W if 'p1' in w}
    count=fresh=0
    for w in W:
        pi=wordmap(w)
        assert all(pi[x]==t.pi[x] for x in t.g if t.pi[x] in t.F)
        if w in live: assert pi[t.a]==pi[t.b]==t.q
        for s in set(letters)-set(w):
            nxt=wordmap(w+(s,))
            count+=1
            # Every original class maps to its containing class. Only the
            # two selected nulls change. No filled position traverses a seam.
            for x in pi:
                assert pi[x]<=nxt[x] and ((pi[x]!=nxt[x])==(x in seams[s]))
                assert (pi[x],nxt[x]) not in {(t.u,t.q),(t.q,t.v)}
            if w in live:
                fresh+=1
                assert nxt[t.a]==t.q
    assert (len(W),len(live),count,fresh)==(65,49,64,33)
    assert len(t.G[t.q])==6 and {t.u,t.v}<=t.G[t.q]
    def mirror(k):
        return frozenset(r7['M_raw'](x[:3])+(x[3],) for x in k)
    assert (mirror(t.u),mirror(t.q))==(t.v,t.q)!=(t.q,t.v)
    print('PASS 65 registration words incl. empty, 49 containing P1, 64 single extensions, 33 after P1. Neither requested move occurs. Mirrored arrival stays incoming.')

def partitions(n):
    """Restricted growth strings. The first entry names the arriving u arm."""
    def extend(p):
        if len(p)==n: yield p
        else:
            for j in range(2+max(p)):yield from extend(p+(j,))
    yield from extend((0,))

def respects(read,test):
    return len(set(zip(read,test)))==len(set(read))

def interface():
    ps=list(partitions(6))
    assert len(ps)==len(set(ps))==203
    arms=tuple(range(6))
    exact=[('prior',('arrival',i)) for i in arms]
    single=[i==0 for i in arms]
    assert sum(respects(p,exact) for p in ps)==1
    assert sum(respects(p,single) for p in ps)==52
    assert sum(respects(p,['q']*6) for p in ps)==203
    assert all(exact[i][:-1]==('prior',) and exact[i]!=('prior',) for i in arms)
    tested=0
    for p in ps:
        # Relift to first record of each class, in the same six-record domain.
        K=tuple(p.index(c) for c in p)
        assert all(p[K[i]]==p[i] and K[K[i]]==K[i] for i in arms)
        for test in ps:
            assert respects(p,test)==all(test[K[i]]==test[i] for i in arms)
            tested+=1
    assert tested==41209
    print('PASS 203 possible readouts of six hypothetical arrivals. 203 retain q, 52 separate u, 1 retains the exact token. 41,209 readout/test pairs agree with the reconstruction criterion.')
    # Partial tests include the outcome None for an undefined continuation.
    n=0
    for a,b in product((None,'v','u'),repeat=2):
        for rep in (0,1):
            f=(a,b)
            ok=all(f[i]==f[rep] for i in (0,1))
            assert ok==(a==b)
            n+=1
    assert n==18
    print('PASS 18 partial comparisons with both choices of representative, including changes of domain.')

def options():
    # Six exits with one abstract token each. No admission is asserted at P1.
    K=range(6)
    choices=[frozenset(i for i in K if m>>i & 1) for m in range(64)]
    changed=flip=0
    for a,b in product(choices,repeat=2):
        L={('p',i) for i in a}|{('r',i) for i in b}
        left={i for i in K if ('p',i) in L}
        right={i for i in K if ('r',i) in L}
        assert (left^right)=={i for i in K if (i in a)!=(i in b)}
        changed+=left!=right
        flip+=(1 in left)!=(1 in right)
    assert (changed,flip)==(4032,2048)
    assert {'g1'}!={'g2'} and bool({'g1'})==bool({'g2'})
    print('PASS 4,096 paired one-token-per-arm menus. 4,032 change a token, 2,048 change v availability. Parallel v tokens can change while v stays available.')
    # Independent abstract arrows. No inverses inferred.
    edges={'p':'uq','g':'qv','r':'vq','k':'qs','l':'sq'}
    a,b='pgrkl','pklgr'
    def valid(w):
        return all(edges[x][1]==edges[y][0] for x,y in zip(w,w[1:]))
    def support(L,e):return {w for w in L if e in w}
    def nxt(L,e):return {w[1] for w in L if w.startswith(e) and len(w)>1}
    for w in (a,b):
        assert valid(w) and set(w)==set(edges) and edges[w[-1]][1]=='q'
        assert all(support([w],e)=={w} for e in edges)
    assert nxt([a],'p')=={'g'} and nxt([b],'p')=={'k'}
    prefixes={a[:k] for k in range(len(a)+1)}
    assert not support(prefixes,'p')<=support(prefixes,'g') and nxt(prefixes,'p')=={'g'}
    print('PASS Support-preorder counterexamples, completed and prefix-inclusive word conventions.')

def basin(t,r7):
    # Compare mirrors only on the six incident positions, with height retained.
    # The comparison does not assume that host mirror = physical chart reversal.
    from fractions import Fraction as F
    arms=tuple(sorted(t.G[t.q],key=lambda a:next(iter(a))))
    def m(k):
        return frozenset(r7['M_raw'](x[:3])+(x[3],) for x in k)
    assert m(t.q)==t.q and m(t.u)==t.v
    assert all(m(i) in arms and m(i)!=i and m(m(i))==i for i in arms)
    # Canonical chart anchors, using the exact pre-existing coordinates.
    anchors=tuple(F(i,7) for i in range(1,7))
    J=lambda x:1-x
    assert not any(J(b)==b for b in anchors)
    cov=[]
    for order in permutations(anchors):
        f=dict(zip(arms,order))
        if all(f[m(i)]==J(f[i]) for i in arms):cov.append(f)
    assert len(cov)==48
    assert all(sum(f[t.u]==b for f in cov)==8 for b in anchors)
    assert all(f[t.v]==J(f[t.u]) for f in cov)
    def coordinate(b,t):return b*(1+t) if t<=0 else b+(1-b)*t
    def inverse(b,y):return (y-b)/(b if y<=b else 1-b)
    for b in anchors:
        for y in anchors+(F(1,2),):
            z=inverse(b,y)
            assert -1<z<1 and coordinate(b,z)==y
            assert inverse(1-b,1-y)==-z and coordinate(1-b,-z)==1-y
    assert sorted(inverse(b,F(1,2))>0 for b in anchors)==[False]*3+[True]*3
    print('PASS Conditional mirror comparison. 0 fixed anchors, 48 of 720 equivariant bijections, 8 per specified u anchor. Exact chart inverse and reflection at 42 samples.')


def check(t,r7,r10):
    register(t,r7,r10)
    basin(t,r7)
    interface()
    options()
    sources()
