"""ER141. Read-only source checks and finite consequences.
Counts are combinatorial checks on stated models. No portal is selected.
"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
import csv, io
from hashlib import sha1,sha256
import json,sqlite3
ROOT=Path(__file__).resolve().parent
Q=ROOT/'qmo'
C='ROYGBV'
cells=set(product(C,repeat=2))
flip=lambda x:x[::-1]
def archive():
    index=json.loads((ROOT/'qmo_sources.json').read_text(encoding='utf8'))
    assert len(index)==25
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
    for ln in (ROOT/'ER141_passages.txt').read_text(encoding='utf8').split('\n')[2:]:
        if not ln:continue
        if ln.startswith('SOURCE  '):
            path=ln[8:];continue
        if path in originals:
            n,v=ln.split('\t',1)
            assert originals[path][int(n)-1]==v
            used.add(path)
    assert used==set(originals) and len(used)==24
    print('PASS 25 QMO files verified. Byte output and maintained Resolution input have distinct object handles. SQL E025 matches written E028.')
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


def geometry(chart):
    A=lambda i,j,z=0: ('A',i,j,z)
    square=[A(i,j) for i,j in product(range(2),repeat=2)]
    s,p,r,t=square
    u,w=A(0,1,1),A(1,0,1)
    pi=chart.pi
    assert chart.q==pi[p]==frozenset((p,('B',0,0,0)))
    assert chart.u==pi[u] and chart.q not in chart.F
    assert all(pi[x]==frozenset({x}) for x in [s,t,u,w])
    occ={x for x in pi if pi[x] in chart.F and x[0]=='A'}
    assert occ=={s,t,u,w}
    sections=list(product(*[[x for x in square if x[1]==i] for i in (0,1)]))
    assert len(sections)==4 and [z for z in sections if set(z)<=occ]==[(s,t)]
    edges=lambda V,d:{frozenset((x,y)) for x,y in combinations(V,2)
                    if sum(i!=j for i,j in zip(x[1:],y[1:]))==d}
    near,opp=edges(square,1),edges(square,2)
    assert len(near)==4 and len(opp)==2
    assert not [e for e in near if e<=occ]
    assert [e for e in opp if e<=occ]==[frozenset({s,t})]
    assert chart.G[pi[s]] & chart.G[pi[t]] == {pi[p],pi[r]}
    cube={x for x in pi if x[0]=='A'}
    assert len(edges(cube,1))==12 and all(len(edge&occ)==1 for edge in edges(cube,1))
    assert len(edges(occ,2))==6
    assert A(s[1],t[2],1)==u and A(t[1],s[2],1)==w
    # Counterexample to path independence with bijective edge maps.
    def transport(path,bit):
        for x,y in zip(path,path[1:]):
            assert frozenset((x,y)) in near
            if {x,y}=={r,t}:bit=1-bit
        return bit
    assert all(transport((s,p,t),b)!=transport((s,r,t),b) for b in [0,1])
    print('PASS 4 address sections. Only (00,11) is filled. Lower filled edges by distance 1 and 2 are 0 and 1. The full cube has 12 fill-null edges. Two paths can disagree.')
    # One directed root token. Each target tuple has a tag, endpoints,
    # and a flag for the other requirements. No choice is assigned to P1.
    tokens=[('a',s,t,True),('b',s,t,True),('c',s,t,False),('d',t,s,True),('e',s,r,True)]
    for flags in product([False,True],repeat=len(tokens)):
        E=[tok for tok,on in zip(tokens,flags) if on]
        for orientation in ((s,t),(t,s)):
            possible=[e for e in E if e[1:3]==orientation and e[3]]
            morphisms=[]
            for a,b in sections:
                if {a,b}-occ:continue
                vmap={0:a,1:b}
                i,j=(0,1) if orientation==(s,t) else (1,0)
                for e in E:
                    if e[3] and e[1]==vmap[i] and e[2]==vmap[j]:
                        morphisms.append(e)
            assert possible==morphisms
    print('PASS 32 illustrative token sets in both orientations. Distinct parallel tokens can share one endpoint map.')

def crossings():
    # The labels and direction signs index R37. No tangent is selected.
    for old in product(C,repeat=2):
        for parent,sense in product((0,1),(-1,1)):
            new=list(old)
            new[parent]=C[(C.index(old[parent])+sense)%len(C)]
            yield old,parent,sense,tuple(new)

def decode(old,obs):
    lost=list((Counter(old)-Counter(obs)).elements())
    gained=list((Counter(obs)-Counter(old)).elements())
    assert len(lost)==len(gained)==1
    return {i for i,x in enumerate(old) if x==lost[0]},gained[0]

def make_ledger():
    groups=defaultdict(list)
    for old,k,d,new in crossings():
        groups[old,tuple(sorted(new))].append((k,d,new))
    assert Counter(map(len,groups.values()))=={1:120,2:12}
    buf=io.StringIO()
    w=csv.writer(buf,delimiter='\t',lineterminator='\n')
    w.writerow(['old_s','old_t','changed_parent','cyclic_sense','new_s','new_t','unordered_display_sorted','compatible_crossings','compatible_parents'])
    for old,k,d,new in crossings():
        obs=tuple(sorted(new))
        group=groups[old,obs]
        parents,label=decode(old,obs)
        assert parents=={v[0] for v in group} and label==new[k]
        assert {v[1] for v in group}=={d}
        assert len(group)==(2 if old[0]==old[1] else 1)
        w.writerow([*old,'st'[k],'+' if d==1 else '-',*new,''.join(obs),len(group),','.join('st'[i] for i in sorted(parents))])
    return buf.getvalue()

def labels():
    assert (ROOT/'crossings.tsv').read_text(encoding='utf8')==make_ledger()
    print('PASS R37. All 144 transitions match crossings.tsv. 120 identifiable and 24 in 12 doublets. Only the coarse single crossing is tested.')
    changed=Counter()
    agreement=Counter()
    for old,new in product(cells,repeat=2):
        profiles=((old,new),(flip(old),flip(new)))
        assert (profiles[0]==profiles[1])==(old[0]==old[1] and new[0]==new[1])
        agreement[len(set(profiles))]+=1
        # Reversing only the second of two unequal pairs fails both fixed orders.
        if old[0]!=old[1] and new[0]!=new[1]:assert (old,flip(new)) not in profiles
        delta=[i for i in (0,1) if old[i]!=new[i]]
        if len(delta)==1:
            k=delta[0]
            parents,label=decode(old,flip(new))
            assert k in parents and label==new[k]
            assert len(parents)==(2 if old[0]==old[1] else 1)
            assert old!=flip(old) or new!=flip(new)
            changed[len(parents)]+=1
    assert agreement=={1:36,2:1260}
    assert changed=={1:300,2:60}
    assert decode(('O','G'),('G','Y'))==({0},'Y')
    print('PASS All 1,296 independent pairs of snapshots. 36 indistinguishable and 1,260 distinct predictions. Among all 360 one-label substitutions, 300 identify the parent and 60 are ambiguous.')

def words():
    # Tokens carry immutable occurrence IDs and a declared support.
    # Exhaustive short words include repeated event types. The occurrence index
    # distinguishes two slots carrying the same event type.
    catalog=('s','t','st','other')
    def restrict(H):
        return tuple((i,e) for i,e in H if e!='other')
    cases=0
    for n in range(5):
        for prefix in product(catalog,repeat=n):
            H=tuple(enumerate(prefix))
            for e in catalog:
                extension=H+((n,e),)
                local=restrict(H)+(((n,e),) if e!='other' else ())
                assert restrict(extension)==local
                for tag in ('s','t'):
                    def endpoint(word):
                        return tuple((i,x) for i,x in word if x in (tag,'st'))
                    assert endpoint(restrict(extension))==endpoint(extension)
                    assert endpoint(local)==endpoint(H)+(((n,e),) if e in (tag,'st') else ())
                assert (local==restrict(H))==(e=='other')
                assert all((extension==H+((n,f),))==(e==f) for f in catalog)
                cases+=1
    assert cases==1364
    # Parallel tokens give equal labels and can give different Histories.
    tokens=[('x',('O','G'),('Y','G')),('y',('O','G'),('Y','G'))]
    assert len(set(tokens))==2 and len({e[1:] for e in tokens})==1
    # A full turn is invisible to the endpoint readout.
    for j in range(len(C)):
        path=[C[(j+k)%len(C)] for k in range(len(C)+1)]
        assert path[-1]==path[0] and len(set(path[:-1]))==len(C)
    # Private IDs here are supplied by each parent, independent of placement.
    def projections(word):
        return tuple(tuple(e for e in word if tag in e) for tag in ('s','t'))
    assert projections(('s','t'))==projections(('t','s'))==(('s',),('t',))
    assert projections(('st',))==(('st',),('st',))
    print('PASS 1,364 exact word extensions with both endpoint projections and a specified restriction. Erasure, parallel tokens and complete turns defeat unrestricted event recovery.')

def check(chart,r7,r10):
    archive()
    geometry(chart)
    labels()
    words()

