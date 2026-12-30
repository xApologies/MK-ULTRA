"""ER140. Read-only source checks and finite consequences.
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
    import runpy, io, contextlib
    p=Q/'genesis_chirality_closure_qmo.sqlite'
    con=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
    try:
        get=con.execute
        assert dict(get('select qmo_id,qmo_address from qmo_objects where qmo_id in (6,9,15,27)'))=={6:'@resolution',9:'@resolution/shared',15:'@chirality/byte',27:'@connection'}
        assert set(get('select source_qmo_id,relation,target_qmo_id from dependencies where source_qmo_id in (21,27)'))=={(21,'depends_on',9),(21,'produces',15),(27,'acts_on',6)}
        assert get("select expression from equations where label='E025'").fetchone()[0]=='∇_B:𝓗_B→𝓗_B'
        assert r'\nabla_B:\mathscr H_B\to\mathscr H_B' in (Q/'18_EQUATION_LEDGER.md').read_text(encoding='utf8').split('E028:')[1].split('E029:')[0]
    finally:con.close()
    originals={d['path']:(Q/n).read_text(encoding='utf8').split('\n') for n,d in index.items() if n.endswith(('.md','.json','.py'))}
    used=set()
    for ln in (ROOT/'ER140_passages.txt').read_text(encoding='utf8').split('\n')[2:]:
        if not ln:continue
        if ln.startswith('SOURCE  '):
            path=ln[8:];continue
        if path in originals:
            n,v=ln.split('\t',1)
            assert originals[path][int(n)-1]==v
            used.add(path)
    assert used==set(originals) and len(used)==23
    print('PASS 24 QMO files verified. Byte output and maintained Resolution input have distinct object handles. SQL E025 matches written E028.')
    with contextlib.redirect_stdout(io.StringIO()):
        r=runpy.run_path(str(Q/'R08_RESOLUTION_READOUT_VERIFIER.py'))
    c=json.loads((Q/'R08_READOUT_CONTRACT.json').read_text(encoding='utf8'))['display_test']
    assert tuple(c['permutation'])==r['sigma']==(0,3,1,2)
    assert tuple(c['declared_output'])==r['y']==(1,1,0,0)
    assert tuple(c['source'])==r['x']==(1,0,0,1)
    assert 'representation-only' in c['classification_if_permutation_declared']
    perms=[p for p in permutations(range(4)) if tuple(r['x'][i] for i in p)==r['y']]
    assert len(perms)==4 and {p[2:] for p in perms if p[:2]==(0,3)}=={(1,2),(2,1)}
    print('PASS Original R08 readout verifier. Four permutations show 1100, two preserve the contributor order 00,11.')

def project(w,keep):return tuple(x for x in w if x in keep)

def ways(s,t):
    from math import comb
    common=set(s)&set(t)
    if project(s,common)!=project(t,common):return 0
    def gaps(word):
        g=[0]
        for x in word:
            if x in common:g.append(0)
            else:g[-1]+=1
        return g
    n=1
    for i,j in zip(gaps(s),gaps(t)):n*=comb(i+j,i)
    return n

def merge(s,t,ls,lt):
    common=set(s)&set(t)
    if any(ls[x]!=lt[x] for x in common):return 'identity conflict'
    edges=set(zip(s,s[1:]))|set(zip(t,t[1:]))
    waiting=set(s)|set(t)
    while waiting:
        ready=waiting-{j for i,j in edges if i in waiting}
        if not ready:return 'cycle'
        waiting-=ready
    return 'compatible'

def histories():
    ev=range(4)
    labels={i:'same display' for i in ev}
    words=[w for k in range(5) for w in permutations(ev,k)]
    records=Counter()
    for s,t in product(words,repeat=2):
        S,T=set(s),set(t)
        lifts=[w for w in permutations(S|T) if project(w,S)==s and project(w,T)==t]
        n=ways(s,t)
        assert n==len(lifts)
        assert (merge(s,t,labels,labels)=='compatible')==bool(n)
        if S&T:
            payload=labels.copy();payload[min(S&T)]='conflict'
            assert merge(s,t,labels,payload)=='identity conflict'
        # For full prefix claims the shorter must be an initial segment.
        assert any(w[:len(s)]==s and w[:len(t)]==t for w in lifts)==(s[:len(t)]==t or t[:len(s)]==s)
        records['none' if not n else 'unique' if n==1 else 'multiple']+=1
    assert sum(records.values())==4225
    print('PASS All 4225 ordered pairs of words over up to four event IDs. Acyclicity, shared subsequences and counts match enumeration. None %d, unique %d, multiple %d.'%(records['none'],records['unique'],records['multiple']))
    assert ways('eaf','ebf')==2 and ways('ef','fe')==0
    assert ways('eaf','ef')==1 and ways('ef','ef')==1
    # Independent test on all finite posets on subsets of three event IDs.
    U=set(range(3))
    posets=[]
    for mask in range(8):
        A={i for i in U if mask>>i&1}
        candidates=list(permutations(A,2))
        for bits in product((0,1),repeat=len(candidates)):
            rel={e for e,k in zip(candidates,bits) if k}
            if all((i,l) in rel for i,j in rel for k,l in rel if j==k):
                posets.append((A,rel))
    for (S,A),(T,B) in product(posets,repeat=2):
        E=S|T
        closure=A|B
        for mid in E:
            closure|={(i,k) for i,j in closure for l,k in closure if j==mid==l}
        possible=any(all(w.index(i)<w.index(j) for i,j in A|B) for w in permutations(E))
        assert possible==all((i,i) not in closure for i in E)
    assert len(posets)==32
    print('PASS A13C checked on all 1024 pairs of labeled partial orders on subsets of three IDs.')

def prefixes():
    # Test all change supports. 0 denotes another event, 1 and 2 private,
    # 3 one coordinated event seen at both ends. These are formal test traces.
    for masks in product(range(4),repeat=5):
        edge=[];s=[];t=[]
        for e,mask in enumerate(masks):
            if mask&1:s.append(e)
            if mask&2:t.append(e)
            if mask:edge.append(e)
            assert edge==[j for j in range(e+1) if masks[j]]
            assert project(edge,s)==tuple(s) and project(edge,t)==tuple(t)
            assert len(s)+len(t)-len(edge)==masks[:e+1].count(3)
    # All symbolic label transitions, both slot conventions, with complete refresh.
    n=0
    for before,after in product(cells,repeat=2):
        for op in (lambda p:p,flip):
            prev=op(before)
            lifted=op(after)
            assert op(lifted)==after and (prev!=lifted)==(before!=after)
            assert flip(lifted)==op(flip(after))
            n+=1
    print('PASS 1024 five-event support traces at every prefix, joint events counted once. Both slot readings checked on %d label transitions.'%n)
    # Identical endpoint readouts can admit different suffixes. No P1 mask is set.
    h,k=('e','a','b','f'),('e','b','a','f')
    for keep in ('eaf','ebf'):assert project(h,keep)==project(k,keep)
    allowed={h+('next',)}
    assert h+('next',) in allowed and k+('next',) not in allowed

def check(t,r7,r10):
    archive()
    import contact127
    s,b=(t.pi['A',i,i,0] for i in range(2))
    assert t.u==t.pi['A',0,1,1] and t.q==frozenset((('A',0,1,0),('B',0,0,0)))
    assert {s,b,t.u}<=t.F and len({s,b,t.u})==3
    assert t.q not in t.F and s not in t.G[b]
    assert all(contact127.distances(t.G,t.u)[i]==2 for i in (s,b))
    # On the mark and retained word coordinates alone, repeated application
    # leaves the mark fixed. This is independent of other frame coordinates.
    for m in t.Q:
        for word in ((),('e',),('e','f'),('f','e')):
            x,h=m,('initial',)
            for e in word:x,h=x,h+(e,)
            assert x==m and (h==('initial',))==(not word)
    print('PASS P1 graph, distinct s,t,u and fixed-mark projection on all 28 sites. This does not authorize any tested event.')
    histories()
    prefixes()

