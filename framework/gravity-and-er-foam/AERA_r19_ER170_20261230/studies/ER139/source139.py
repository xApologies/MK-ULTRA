"""ER139. Read-only source checks and finite consequences.
Counts are combinatorial checks on stated models. No portal is selected.
"""
from pathlib import Path
from collections import Counter, deque
from itertools import product, permutations
from fractions import Fraction as F
from hashlib import sha1,sha256
import json,sqlite3
ROOT=Path(__file__).resolve().parent
Q=ROOT/'qmo'
C='ROYGBV'
cells=set(product(C,repeat=2))
flip=lambda x:x[::-1]
def archive():
    index=json.loads((ROOT/'qmo_sources.json').read_text(encoding='utf8'))
    assert len(index)==24
    for n,d in index.items():
        z=(Q/n).read_bytes()
        assert d['path'].endswith('/'+n)
        assert sha256(z).hexdigest()==d['sha256']
        assert sha1(b'blob %d\0'%len(z)+z).hexdigest()==d['blob']
    p=Q/'genesis_chirality_closure_qmo.sqlite'
    con=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
    try:
        cur=con.execute
        assert cur('pragma integrity_check').fetchone()==('ok',)
        for t,k in [('qmo_objects',38),('equations',27),('dependencies',30)]:
            assert cur('select count(*) from '+t).fetchone()==(k,)
        assert cur('select qmo_address,status,closure_level from qmo_objects where qmo_id=21').fetchone()==('@setlift/shared_resolution','ACTIVE','STRUCTURAL_CLOSED')
        assert cur('select verdict,closure_level from closure_records where qmo_id=21').fetchone()==('CLOSED','STRUCTURAL')
        assert set(cur('select relation,target_qmo_id from dependencies where source_qmo_id=21'))=={('depends_on',9),('produces',15)}
        assert cur('select status, structural_blocker from open_frontier where qmo_address=?',('@open/calibration/color_quotient',)).fetchone()==('OPEN',0)
        assert cur('select status from open_frontier where qmo_address=?',('@open/calibration/portal_transport',)).fetchone()==('OPEN',)
        assert cur('select qmo_address,closure_level from qmo_objects where qmo_id=23').fetchone()==('@portal','TYPE_CLOSED')
        assert cur('select label from equations where expression=?',('Λ_R(a,b)=(a,b,R[a,b],R[b,a])',)).fetchone()==('E016',)
        assert cur('select expression from equations where label="E019"').fetchone()[0].startswith('Γ_C')
        assert cur('select verdict from tests where test_id=6').fetchone()==('PASS',)
    finally:
        con.close()
    s=(Q/'18_EQUATION_LEDGER.md').read_text(encoding='utf8').split('E019:')[1].split('E020:')[0]
    assert r'\Lambda_R(a,b)=\big(a,b,R[a,b],R[b,a]\big)' in s
    print('PASS Closure QMO. 38 objects, 27 equations, 30 dependencies. Same lift at SQL E016 and ledger E019. Color quotient and portal transport open downstream.')
    p=Q/'genesis_chirality_full_checkpoint.sqlite'
    con=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
    try:
        cur=con.execute
        assert cur('pragma integrity_check').fetchone()==('ok',)
        def obj(key):
            return cur('select status,definition from objects where address=?',(key,)).fetchone()
        s,definition=obj('@object/chirality_tile')
        assert s=='CURRENT' and 'if occupied, local chromatic/energy-density state' in definition
        assert obj('@object/color_domain')==('CURRENT_TOY','R,O,Y,G,B,V available on occupied tiles.')
        rel=cur('select source_address,relation,target_address,status from relations where id in (12,13) order by id').fetchall()
        assert rel==[('@object/chirality_tile','CARRIES_WHEN_OCCUPIED','@object/color_domain','CURRENT_TOY'),
                     ('@object/chirality_tile','MAY_CARRY','@object/energy_density','RECOVERED_ASSOCIATION')]
        assert cur('select status from open_debt where address=?',('@open/energy_density_color_map',)).fetchone()==('OPEN',)
    finally:
        con.close()
    print('PASS R62. Local tile state CURRENT. Six-label relation 12 CURRENT_TOY. Energy-density association 13 RECOVERED_ASSOCIATION. Color map OPEN.')
    print('PASS Both SQLite integrity checks, 24 full QMO files, source SHA-256 and Git blob IDs.')
    # Match every cited line in the supplied QMO originals against the excerpt file.
    by_path={d['path']:(Q/n).read_text(encoding='utf8').split('\n') for n,d in index.items() if n.endswith('.md')}
    used=set()
    for ln in (ROOT/'ER139_passages.txt').read_text(encoding='utf8').split('\n')[2:]:
        if not ln:continue
        if ln.startswith('SOURCE  '):
            path=ln[8:]
            continue
        if path in by_path:
            pos,v=ln.split('\t',1)
            assert by_path[path][int(pos)-1]==v
            used.add(path)
    assert used==set(by_path) and len(used)==22
    print('PASS Cited QMO passages agree with all 22 complete Markdown originals.')

def chart(t):
    import contact127
    A='A'
    s,b,p,r,u,w=[(A,*v) for v in [(0,0,0),(1,1,0),(0,1,0),(1,0,0),(0,1,1),(1,0,1)]]
    assert t.a==p and t.q==frozenset((p,('B',0,0,0))) and t.u0==u
    assert {v for v in t.g if v[0]==A and t.pi[v] in t.F}=={s,b,u,w}
    assert all(t.pi[i]==frozenset((i,)) for i in (s,b,u,w))
    assert all(t.pi[i] not in t.F for i in (p,r))
    assert t.g[s]&t.g[b]=={p,r}
    assert all(contact127.distances(t.g,u)[i]==contact127.distances(t.G,t.u)[t.pi[i]]==2 for i in (s,b))
    assert all(t.pi[v] not in t.F for v in t.g[u])
    assert ''.join(str(int(t.pi[A,i,j,z] in t.F)) for z,i,j in product(range(2),repeat=3))=='10010110'
    def f(v):
        h,i,j,z=v
        return (A,1-j,1-i,z) if h==A else v
    def Fq(cl):
        return frozenset(map(f,cl))
    assert all(f(v)==v for v in (p,r,u,w)) and f(s)==b and f(b)==s
    assert {Fq(cl) for cl in t.Q}==t.Q and {Fq(cl) for cl in t.F}==t.F
    assert all(Fq(cl)==cl for cl in t.S)
    assert all({Fq(x) for x in ns}==t.G[Fq(v)] for v,ns in t.G.items())
    ccw=[s,r,b,p] # row grows downward on the page
    assert all(ccw[(k+1)%4] in t.g[v] for k,v in enumerate(ccw))
    assert [f(x) for x in ccw]==[b,r,s,p]
    assert (ccw[2],ccw[0])==(b,s)
    print('PASS A lower fills 00,11. Complementary fills 01,10. Both parents at distance 2 from u. Reflection fixes the four contacts while reversing the A cycle.')

def orderings():
    coords=tuple(product((0,1),repeat=2))
    def act(g,v):return (g[0]^v[0],g[1]^v[1])
    # For each p there is exactly one diagonal avoiding p. Its members differ
    # from p in precisely one factor. Order by outer match then inner match.
    def first(p):return (act((0,1),p),act((1,0),p))
    assert first((0,1))==((0,0),(1,1))
    assert first((1,0))==((1,1),(0,0))
    keep=[]
    for bits in product(range(2),repeat=4):
        table={p: first(p)[::1-2*k] for p,k in zip(coords,bits)}
        if all(table[act(g,p)]==tuple(act(g,x) for x in table[p]) for g,p in product(coords,repeat=2)):
            assert all(table[act((1,1),p)]==flip(table[p]) for p in coords)
            keep.append(bits)
    assert keep==[(0,)*4,(1,)*4]
    print('PASS 16 deterministic order tables on the four inputs. Exactly two commute with independent bit flips. Each reverses at the opposite slot.')

def anchors():
    anchors={F(k,7) for k in range(1,7)}
    reached={F(0),F(1)}
    for d in range(9):
        assert reached=={F(k,2**d) for k in range(2**d+1)}
        assert reached.isdisjoint(anchors)
        assert {1-x for x in reached}==reached
        if d<8:reached|={(x+y)/2 for x,y in product(reached,repeat=2)}
    assert {pow(2,d,7) for d in range(3)}=={1,2,4} and pow(2,3,7)==1
    print('PASS Endpoint, complement and midpoint test through depth 8. All 257 reached values are dyadic. No exact seventh anchor. The proof for every finite depth is on page 5.')


def projections():
    # Synthetic finite endpoint test. These are test records, not inferred P1 edges.
    assert len(cells)==36 and len({tuple(sorted(p)) for p in cells})==21
    assert sum(a==b for a,b in cells)==6
    for a,b in cells:
        lift=(a,b,(a,b),(b,a))
        assert lift[2]==flip(lift[3])==lift[:2]
        assert (('s',a),('t',b))!=(('t',b),('s',a))
    # Independent inverse by enumerating all six-label states *and* edge masks.
    edges=((0,1),(1,2),(2,0))
    from collections import defaultdict
    oracle=defaultdict(set)
    for labels in product(C,repeat=3):
        for mask in product((0,1),repeat=3):
            rows=tuple((labels[i],labels[j]) if take else None for (i,j),take in zip(edges,mask))
            oracle[rows].add(labels[:2])
    cases=Counter()
    for rows in product((None,*sorted(cells)),repeat=3):
        L=[set(),set(),set()]
        for (i,j),row in zip(edges,rows):
            if row is None:continue
            L[i].add(row[0])
            L[j].add(row[1])
        if any(len(li)>1 for li in L):
            projected=set()
        else:
            projected=set(product(L[0] or C,L[1] or C))
            assert len(projected)==6**sum(not li for li in L[:2])
        assert projected==oracle.get(rows,set())
        cases[len(projected)]+=1
    assert cases=={36:1,6:72,1:900,0:49680},cases
    print('PASS 36 ordered profiles, 6 diagonal, 21 reversal classes. Reversal retains distinct occurrence tags in all 36 cases.')
    print('PASS Endpoint reconstruction agrees with direct enumeration on all 50,653 three-edge test records. Counts for 0, 1, 6, 36 possible parent pairs are 49,680, 900, 72, 1.')

def factor():
    # Two test profile labels, two History representatives per label, two formal
    # output classes and undefined. Include definedness in every equality test.
    opts=(None,'X','Y')
    passed=0
    for readout in product(opts,repeat=4):
        hist_independent=readout[0]==readout[1] and readout[2]==readout[3]
        decoder_exists=any((a,a,b,b)==readout for a,b in product(opts,repeat=2))
        assert hist_independent==decoder_exists
        passed+=int(hist_independent)
    assert passed==9
    print('PASS All 81 finite source-readout comparisons. Exactly 9 factor through the two test profiles when definedness is included.')

def check(t,r7,r10):
    archive()
    chart(t)
    orderings()
    anchors()
    projections()
    factor()

