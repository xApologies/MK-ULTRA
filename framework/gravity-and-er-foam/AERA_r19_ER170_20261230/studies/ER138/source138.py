"""ER138. Read-only source checks and finite consequences.
Counts are combinatorial checks on stated models. No portal is selected.
"""
from pathlib import Path
from collections import Counter, deque
from itertools import product,permutations
from fractions import Fraction as F
from hashlib import sha1,sha256
import json,sqlite3
ROOT=Path(__file__).resolve().parent
Q=ROOT/'qmo'
C=range(1,7)
cells=set(product(C,repeat=2))
J=lambda k:7-k
flip=lambda x:x[::-1]
both=lambda x:tuple(map(J,x))

def archive():
    index=json.loads((ROOT/'qmo_sources.json').read_text(encoding='utf8'))
    assert len(index)==8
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
    def rec(glob):return json.loads(next(Q.glob(glob)).read_text(encoding='utf8'))
    basis=rec('*030*.json')
    assert 'Seed_L=[[1,0],[0,1]], Seed_R=[[0,1],[1,0]]' in basis['math']
    assert 'Byte_L=(Seed_L,Seed_R), Byte_R=(Seed_R,Seed_L)' in basis['math']
    diag=rec('*032*.json')
    assert diag['status']=='LIVE_CONDITIONAL_DIAGNOSTIC' and diag['physical_claim'] is False
    assert [r['k'] for r in diag['probe_table']]==list(C)
    assert not rec('SIX_BASIN_CLOSURES.json')[1]['payload']['checks']['source_authoritative_basin_operator_proved']
    pairs={(side,k) for side in ('L','R') for k in C}
    assert len(pairs)==12 and all((s,k) in pairs and k!=J(k) for s,k in pairs)
    print('PASS E089 and E091. Two orientations at each of six indices. Orientation-only swap keeps k while 7-k differs at every k. No probe weights used.')

def chart(t):
    A,B='A','B'
    u=t.u0
    assert (t.a,t.b,u)==((A,0,1,0),(B,0,0,0),(A,0,1,1))
    assert t.q==frozenset((t.a,t.b)) and t.q not in t.F
    def bit(h,r,c,z):return int(t.pi[h,r,c,z] in t.F)
    pos=tuple(product((0,1),repeat=3))
    assert all(bit(A,r,c,z)==1^r^c^z and bit(B,r,c,z)==r^c^z for r,c,z in pos)
    assert {p for p in t.g if p[0]=='A' and p[-1]==0 and bit(*p)}=={(A,0,0,0),(A,1,1,0)}
    assert t.g[u]=={t.a,(A,0,0,1),(A,1,1,1)} and all(not bit(*x) for x in t.g[u])
    order=tuple((r,c,z) for z,r,c in pos)
    L,R='10010110','01101001'
    serialize=lambda h,o:''.join(str(bit(h,*v)) for v in o)
    assert (serialize(A,order),serialize(B,order))==(L,R)
    assert order.index(u[1:])+1==6 and bit(*u)==1
    outcomes=Counter()
    def charts(origin):
        for axis in permutations(range(3)):
            yield tuple(tuple(origin[i]^v[axis[i]] for i in range(3)) for v in pos)
    for origin in pos:
        for o in charts(origin):
            pair=serialize(A,o),serialize(B,o)
            assert pair==((L,R) if bit(A,*origin) else (R,L))
            outcomes[pair]+=1
    assert outcomes=={(L,R):24,(R,L):24}
    for h in 'AB':
        for o in pos:
            if bit(h,*o):assert all(serialize(h,y)==L for y in charts(o))
    print('PASS A lower fills 00, 11. A=10010110, B=01101001 in the QMO presentation. u is slot 6 there. All 48 common cube reindexings retain opposite bytes, 24 per order.')

def profiles():
    # Domain is the complete comparison space, without assuming physical membership.
    assert len(cells)==36
    assert len({(a,b,(a,b),(b,a)) for a,b in cells})==36
    assert sum(flip(x)==x for x in cells)==6
    assert len({tuple(sorted(x)) for x in cells})==21
    # Even a specified slot, if no input colors are known, covers all 36.
    for rev in [False,True]:
        assert {(flip(x) if rev else x) for x in cells}==cells
    # Exact comparison under reversal invariance and J covariance of the color readout.
    # Enumerate the orbits, testing for a consistent assignment to all their points.
    remaining=set(cells)
    impossible=set()
    while remaining:
        x=min(remaining)
        orbit=(x,flip(x),both(x),flip(both(x)))
        valid=[]
        for y in C:
            pairs=set(zip(orbit,(y,y,J(y),J(y))))
            if len(pairs)==len(set(orbit)):valid.append(y)
        if not valid:impossible.update(orbit)
        remaining-=set(orbit)
    assert impossible=={(a,J(a)) for a in C}
    print('PASS 36 ordered profiles, 6 diagonal, 21 unordered. Optional reversal-invariant and reflection-equivariant color rule fails exactly on the 6 complementary profiles.')

def torus():
    # C6 product with primitive one-factor crossings. T is a comparison, not a postulate.
    tgt={(a,J(a)) for a in C}
    assert tgt=={x for x in cells if both(flip(x))==x}
    def adj(x):
        return {(k,s):tuple((v-1+(s if k==j else 0))%6+1 for j,v in enumerate(x))
                for k,s in product((0,1),(-1,1))}
    def dist(src):
        d={src:0}
        queue=deque([src])
        while queue:
            x=queue.popleft()
            for y in adj(x).values():
                if y not in d:
                    d[y]=d[x]+1
                    queue.append(y)
        assert set(d)==cells
        return d
    def cyc(x,y):return min((x-y)%6,(y-x)%6)
    counts,signs,masks,swaps=Counter(),Counter(),Counter(),Counter()
    edges=0
    for x in sorted(cells):
        a,b=x
        d=dist(x)
        delta=min(d[y] for y in tgt)
        assert delta==cyc(a,J(b))
        counts[delta]+=1
        assert d[flip(x)]==2*cyc(a,b)
        swaps[d[flip(x)]]+=1
        steps=adj(x)
        edges+=len(steps)
        good={k for k,y in steps.items() if y in tgt}
        if delta!=1:
            assert not good
            continue
        sign=next(s for s in (-1,1) if (a+b+s-7)%6==0)
        signs[sign]+=1
        assert good=={(0,sign),(1,sign)}
        assert {steps[k] for k in good}=={(a,J(a)),(J(b),b)}
        for m in product((False,True),repeat=4):
            kept={k for k,z in zip(steps,m) if z}
            masks[len(good&kept)]+=1
    assert edges==144 and counts=={0:6,1:12,2:12,3:6}
    assert swaps=={0:6,2:12,4:12,6:6}
    assert signs=={-1:6,1:6} and masks=={0:48,1:96,2:48}
    print('PASS Conditional R37 graph. 36 cells, 144 directed crossings. Distances to paired set 0/1/2/3 have 6/12/12/6 cells. No one-step role exchange.')
    print('PASS 12 one-step sources, 6 per sign. For each source, 4/8/4 of 16 masks retain 0/1/2 matches, including the empty mask.')

def charts_and_lifts():
    # The six rational coordinates belong to the comparison chart only.
    B=[F(k,7) for k in C]
    def N(b,h):return b*(1+h) if h<=0 else b+(1-b)*h
    def inv(b,t):return (t-b)/(b if t<=b else 1-b)
    def change(a,b,h):return inv(b,N(a,h))
    n=0
    for a,b,c,t in product(B,B,B,B+[F(1,2)]):
        h=inv(a,t)
        z=change(a,b,h)
        assert -1<h<1 and -1<z<1 and N(b,z)==t
        assert change(b,c,z)==change(a,c,h)
        n+=1
    assert n==1512
    print('PASS 1,512 exact tests of chart conversion and composition. No lift family is inferred from the coordinate identity.')
    # Three predicates on two arrows at ONE fixed source. Project to the same visible q.
    # This checks pruning logic, without proposing two actual P1 lifts.
    subsets=[{x for x,b in enumerate(m) if b} for m in product([0,1],repeat=2)]
    image=lambda S:{'q' for x in S}
    false=survive=0
    for a,b,c in product(subsets,repeat=3):
        yes=a&b&c
        projected=image(a)&image(b)&image(c)
        assert image(yes)<=projected
        false+=bool(projected) and not yes
        survive+=bool(yes)
    assert (false,survive)==(12,15)
    print('PASS 64 parallel-arrow tests. Separate projections accept 27 triples. Exactly 15 have a common arrow and 12 are false positives.')

def check(t,r7,r10):
    archive()
    chart(t)
    profiles()
    torus()
    charts_and_lifts()
