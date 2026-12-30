"""ER142. Read-only source checks and finite consequences.
Counts are combinatorial checks on stated models. Neither branch is selected at P1.
"""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
import csv, io, contextlib, runpy
from hashlib import sha1,sha256
import json,sqlite3
ROOT=Path(__file__).resolve().parent
Q=ROOT/'qmo'
C='ROYGBV'
cells=set(product(C,repeat=2))
flip=lambda x:x[::-1]
def archive():
    index=json.loads((ROOT/'qmo_sources.json').read_text(encoding='utf8'))
    assert len(index)==27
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
        want={9:'@resolution/shared',10:'@resolution/operator',12:'@cradle',14:'@chirality/seed',15:'@chirality/byte',21:'@setlift/shared_resolution',26:'@update/native_multiscale'}
        assert dict(cur('select qmo_id,qmo_address from qmo_objects where qmo_id in (9,10,12,14,15,21,26)'))==want
        assert cur('select verdict,closure_level from closure_records where qmo_id=21').fetchone()==('CLOSED','STRUCTURAL')
        assert set(cur('select relation,target_qmo_id from dependencies where source_qmo_id=21'))=={('depends_on',9),('produces',15)}
        assert cur('select count(*) from dependencies where target_qmo_id=12 or source_qmo_id=12').fetchone()==(0,)
        e=dict(cur('select label,expression from equations'))
        assert e['E016']=='Λ_R(a,b)=(a,b,R[a,b],R[b,a])'
        assert e['E022']=='Ξ_(n+1)=R_c∘ReResolve∘Transport_a(Ξ_n)'
        assert e['E023']=='H_(n+1)=H_n⋆a_n'
    finally:con.close()
    ledger=(Q/'18_EQUATION_LEDGER.md').read_text(encoding='utf8')
    def body(k):return ledger.split('E%03d:'%k)[1].split('E%03d:'%(k+1))[0]
    assert r'\Lambda_R(a,b)=\big(a,b,R[a,b],R[b,a]\big)' in body(19)
    assert body(25).index('R_c')<body(25).index('ReResolve')<body(25).index('Transport')
    assert r'H_{n+1}=H_n\star a_n' in body(26)
    print('PASS QMO database. 38 objects, 27 equations, 30 dependencies. Lift, update and append matched by expression with written ledger E019, E025 and E026.')
    originals={d['path']:(Q/n).read_text(encoding='utf8').split('\n') for n,d in index.items() if not n.endswith('.sqlite')}
    used=set()
    for ln in (ROOT/'ER142_passages.txt').read_text(encoding='utf8').split('\n')[2:]:
        if not ln:continue
        if ln.startswith('SOURCE  '):
            path=ln[8:];continue
        if path in originals:
            n,v=ln.split('\t',1)
            assert originals[path][int(n)-1]==v
            used.add(path)
    assert used==set(originals) and len(used)==26
    print('PASS 27 QMO file digests, 26 texts with original numbered passages.')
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



def ledger(columns,rows):
    out=io.StringIO()
    t=csv.writer(out,delimiter='\t',lineterminator='\n')
    t.writerow(columns)
    t.writerows(rows)
    return out.getvalue()

def incidence(chart):
    A=lambda i,j,z=0:('A',i,j,z)
    square=[A(i,j) for i,j in product(range(2),repeat=2)]
    s,p,r,t=square
    pi=chart.pi
    assert pi[p]==chart.q==pi[('B',0,0,0)] and chart.q not in chart.F
    assert all(pi[x]==frozenset((x,)) for x in (s,t))
    assert pi[A(0,1,1)]==chart.u and pi[A(1,0,1)] in chart.F
    assert chart.u in chart.F
    F={x for x in square if pi[x] in chart.F}
    assert F=={s,t}
    side=lambda a:a[1]
    sections=[z for z in product(F,repeat=2) if tuple(map(side,z))==(0,1)]
    assert sections==[(s,t)]
    sigma=sections[0]
    for x in F:
        assert sigma[side(x)]==x
        assert A(1-x[1],1-x[2])==sigma[1-side(x)]
        assert A(x[1],1-x[2]) not in F and A(1-x[1],x[2]) not in F
    P=[(x,y) for x,y in product(square,repeat=2) if (side(x),side(y))==(0,1)]
    assert P==[(s,r),(s,t),(p,r),(p,t)]
    assert set(P)&set(product(F,repeat=2))=={(s,t)}
    square_cross={(x,y) for x,y in P if y in chart.g[x]}
    assert square_cross=={(s,r),(p,t)}
    names=dict(zip(square,'sprt'))
    rows=[]
    for flags in product((False,True),repeat=4):
        H=[e for e,z in zip(P,flags) if z]
        projected={(side(x),side(y)) for x,y in H}
        if not H:
            assert not projected
            continue
        assert projected=={(0,1)}
        rows.append((' '.join(names[x]+'->'+names[y] for x,y in H),'L->R',
                     int((s,t) in H),int(set(H)==square_cross)))
    assert len(rows)==15 and Counter(x[2] for x in rows)=={1:8,0:7}
    return ledger(('crossings','image','contains_st','square_crossings_only'),rows)

def certificates():
    # Graph examples with distinct edge tokens and declared typed scopes.
    # Both records share one original boundary, one output role pair, and
    # one common source. They differ in how the profile-bearing occurrence arose.
    root=('A','e0','L','R')
    sigma={'L':'s','R':'t'}
    same=('A','e1','s','t')
    fresh=('A','e2','s','t')
    carry=('carry',root,same)
    form=('form',root,fresh)
    assert same[2:]==fresh[2:] and same!=fresh
    assert tuple(sigma[x] for x in root[2:])==same[2:]
    def witness(proof,target):
        # The cases below verify reference and endpoint consistency on a
        # stipulated model ledger. No candidate is installed at P1.
        op,source,child=proof
        if source!=root or target!=child:return None
        if op=='carry' and proof==carry:return 'root image'
        if op=='form' and proof==form:return 'new occurrence'
        return None
    assert witness(carry,fresh) is None and witness(form,same) is None
    assert witness(('carry',root,fresh),fresh) is None
    assert witness(('form',root,same),same) is None
    return [(proof,witness(proof,proof[2])) for proof in (carry,form)]

def visible(pair):
    a,b=pair
    return (a,b,(a,b),(b,a))

def step(pair,move):
    k,d=move
    v=list(pair)
    v[k]=C[(C.index(pair[k])+d)%len(C)]
    return tuple(v)

def recovery(pairs):
    if not pairs or any(label is None for _,label in pairs):return False
    groups=defaultdict(set)
    for reading,label in pairs:groups[reading].add(label)
    return all(len(group)==1 for group in groups.values())

def compare():
    traces=certificates()
    moves=list(product((0,1),(-1,1)))
    states=list(product(C,repeat=2))
    assert len(states)==36 and '0' not in C
    assert len({visible(p) for p in states})==36
    assert all(visible(p)[:2]==visible(p)[2]==p==visible(p)[3][::-1] for p in states)
    rows=[]
    grouped=[[],[],[]]
    separated=Counter()
    for idx,(x,g) in enumerate(product(states,moves),1):
        y=step(x,g)
        assert y!=x and step(y,(g[0],-g[1]))==x
        samples=[[],[],[]]
        for proof,origin in traces:
            op,source,child=proof
            assert origin is not None
            old,new=visible(x),visible(y)
            raw=(old[2:],new[2:])
            parent=(raw,g,source)
            specific=(parent,proof)
            for i,key in enumerate((raw,parent,specific)):
                grouped[i].append((key,origin))
                samples[i].append((key,origin))
            rows.append((idx,source[1],op,child[1],origin,'st'[g[0]],'+' if g[1]>0 else '-',
                         ''.join(old[2]),''.join(old[3]),''.join(new[2]),''.join(new[3])))
        for i,a in enumerate(samples):separated[i]+=int(recovery(a))
    assert len(rows)==288 and [separated[i] for i in range(3)]==[0,0,144]
    assert [recovery(q) for q in grouped]==[False,False,True]
    assert [len(set(key for key,label in q)) for q in grouped]==[144,144,288]
    assert not recovery([]) and not recovery([('report',None)])
    # One finite transition congruence. The readout and all enabled moves
    # agree on each pair of states, and each move remains in a common class.
    dom=list(product(states,range(2)))
    read=lambda x:visible(x[0])
    transition=lambda x,g:(step(x[0],g),x[1])
    def partition(fn):
        d=defaultdict(set)
        for x in dom:d[fn(x)].add(x)
        return set(map(frozenset,d.values()))
    part=partition(read)
    assert len(part)==36 and all(len(p)==2 for p in part)
    assert part==partition(lambda x:(read(x),tuple(read(transition(x,g)) for g in moves)))
    # Negative control for ignoring definedness. Same visible profile,
    # one disclosed move enabled on only one copy. This is not the P1 law.
    def restricted(x,g):
        if x[1]==1 and g==moves[0]:return None
        return read(transition(x,g))
    assert len(partition(lambda x:(read(x),tuple(restricted(x,g) for g in moves))))==72
    return ledger(('case','parent','operation','child','model_origin','changed','sense',
                   'old_outer','old_inner','new_outer','new_inner'),rows)

def extra():
    # The covering equation and constant organizational map cannot observe
    # the extra discrete component. The finite base below is just a test.
    for x in product((0,1),repeat=2):
        y,z=(1-x[0],x[1]),(1-x[0],1-x[1])
        assert y!=z and y[0]==z[0]==1-x[0]
        chi=lambda _: 'common'
        assert chi(y)==chi(z)==chi(x)
    # Exhaust the 16 deterministic local restrictions of two symbols into
    # two symbols, followed by another such restriction.
    maps=list(product(range(2),repeat=2))
    for f,h in product(maps,repeat=2):
        if f[0]==f[1]:assert h[f[0]]==h[f[1]]
    # Compare fiber constancy with explicit binary decoders. Some examples
    # recover the feature without recovering all four source states.
    count=0
    for obs,target in product(product((0,1),repeat=4),repeat=2):
        equivalent=any(all(d[y]==v for y,v in zip(obs,target)) for d in maps)
        assert equivalent==recovery(list(zip(obs,target)))
        count+=1
    assert count==256
    return count

def check(chart,r7,r10):
    archive()
    assert incidence(chart)==(ROOT/'boundary_relations.tsv').read_text(encoding='utf8')
    print('PASS Ordered role inverse, reversal and contact. Of 15 simple relations projecting onto the boundary, 8 include (s,t), 7 omit it.')
    assert compare()==(ROOT/'first_byte.tsv').read_text(encoding='utf8')
    print('PASS 144 paired crossings, 288 model records. Profiles alone separate 0 pairs, adding move and common parent separates 0, adding the edge derivation separates 144.')
    print('PASS Stable 36 classes on 72 model states. The definedness control separates all 72 states in one refinement.')
    print('PASS Two covering maps, composed restrictions and',extra(),'exhaustive four-state decoder tests.')

