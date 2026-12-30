"""ER148 offline replay. Use python -I -B -X utf8 verify.py. Requires SymPy."""
import csv,io,json,runpy,sys
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256,sha1
from pathlib import Path
from urllib.parse import quote
base=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(base))
if not __debug__:raise ValueError("Run without -O")
pin='075e32a6f5307dc493aa98c09cd217384c6545f4'
def load(s):return json.loads((base/s).read_text(encoding='utf-8'))
def sha(b):return sha256(b).hexdigest()
def index():
    rows=list(csv.DictReader((base/'ER148_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER148_page']) for r in rows)==set(range(1,15))
    bundled=load('bundled.json')
    full={v:(base/k).read_bytes() for k,v in bundled.items()}
    blobs=load('github_blobs.json')
    wanted={}
    for r in rows:
        p=r['repository_path']
        lo,hi=map(int,[r['first_line'],r['last_line']])
        assert 0<lo<=hi
        assert r['link']=='https://github.com/xApologies/MK-ULTRA/blob/'+pin+'/'+quote(p,safe='/')+f'#L{lo}-L{hi}'
        if p in full:
            b=full[p]
            assert sha(b)==r['file_SHA256'] and hi<=len(b.splitlines())
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
        else:wanted.setdefault(p,set()).update(range(lo,hi+1))
    included={r['repository_path'] for r in rows}
    assert included==set(blobs) and set(full)<=included
    spans={}
    for s in (base/'ER148_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
        if not s:continue
        if s.startswith('SOURCE  '):p=s[8:];spans[p]=set()
        else:
            number,content=s.split('\t',1)
            assert int(number) not in spans[p]
            spans[p].add(int(number))
    assert spans==wanted
    print('PASS',len(rows),'references across 14 pages,',len(full),'complete originals,',sum(map(len,spans.values())),'indexed lines from',len(spans),'excerpt sources.')
    if len(sys.argv)==2:
        checkout=Path(sys.argv[1])
        for p in sorted(included):
            b=(checkout/p).read_bytes()
            assert all(r['file_SHA256']==sha(b) for r in rows if r['repository_path']==p)
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
            if p in spans:
                lines=b.decode('utf-8').replace('\r\n','\n').split('\n')
                section=(base/'ER148_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')




def finite(record=False):
    from itertools import product
    from marked148 import transfers, winners, sign, defect, AUT, count_orbits
    def observations(fragment):
        s=next((base/'qmo').glob('*'+fragment+'*.md')).read_text(encoding='utf-8')
        return json.JSONDecoder().raw_decode(s[s.index('[\n  {'):])[0]
    def decode(moves):
        return {(int(m['edge'][0][1:],2),int(m['edge'][1][1:],2),m['delta']):tuple(m['to']) for m in moves}
    nstate=trans=exact=active=0
    for x in product(range(8),repeat=4):
        nstate+=1
        ms=dict(transfers(x,7))
        active+=int(bool(ms))
        for (i,j,d),y in ms.items():
            trans+=1
            assert sum(y)==sum(x) and y[i]+y[j]==x[i]+x[j] and min(y[j],7-y[i])>=d
            if not defect(x) and sign(x):
                assert defect(y)==2*d
                exact+=1
    assert (nstate,trans,active,exact)==(4096,71680,4094,1024)
    print('PASS R17. States, transfers, active states, transfers from exact non-neutral seeds:',nstate,trans,active,exact)
    for fragment in ['FORWARD_BACKWARD_INTERSECTION','CHIRALITY_MODULI','A19_VALIDATION']:
        src=observations(fragment)
        for a in src:
            x=tuple(a.get('state') or a['seed'])
            best=winners(x,7,sign(x))
            ys={k:y for k,y in transfers(x,7) if k in best}
            if 'seed' in a:
                y=tuple(a['after'])
                assert y in ys.values() and len(best)==4
                assert a['next_status']==('ta' if len(winners(y,7,sign(x)))==1 else 'ma')
            else:
                assert all([defect(y),int(sign(y)!=sign(x)),k[2]]==a['best_score'] for k,y in ys.items())
                if 'forks' in a:assert ys==decode(a['forks'])
                else:
                    group=[g for g in AUT if tuple(x[i] for i in g)==x]
                    classes=[decode(cl) for cl in a['equivalence_classes']]
                    assert len(classes)==2 and {k:y for c in classes for k,y in c.items()}==ys
                    for cl in classes:
                        i,j,d=next(iter(cl))
                        assert {(g[i],g[j],d) for g in group}==set(cl)
        print('PASS Bundled',fragment,'examples:',len(src))
    rows=[['a','b','donor','receiver','delta','best_count','full_classes','fixed_00_classes','fixed_00_and_01_classes','next_repairs']]
    for a,b in product(range(8),repeat=2):
        if a==b:continue
        x=a,b,b,a
        ms=dict(transfers(x,7))
        good=winners(x,7,sign(x))
        G=[g for g in AUT if tuple(x[i] for i in g)==x]
        sizes=[count_orbits(good,[g for g in G if all(g[i]==i for i in fixed)]) for fixed in [(),(0,),(0,1)]]
        for i,j,d in sorted(good):
            nr=len(winners(ms[i,j,d],7,sign(x)))
            rows.append(list(map(str,[a,b,f'q{i:02b}',f'q{j:02b}',d,len(good),*sizes,'reverse' if nr==1 else 'reverse+parallel'])))
    assert len(rows)==305
    path=base/'preferred_moves.tsv'
    if record:
        with path.open('w',newline='',encoding='utf-8') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
    assert list(csv.reader(path.open(encoding='utf-8'),delimiter='\t'))==rows
    print('PASS Preferred move ledger:',len(rows)-1,'rows.',sorted(Counter(r[-1] for r in rows[1:]).items()))
def marked_chart():
    import contact127
    from sympy import Matrix, zeros, ones, eye
    with redirect_stdout(io.StringIO()):
        a,b=[runpy.run_path(str(base/'records'/f'R{i}_verifier.py.txt')) for i in ['07','10']]
        charts=list(contact127.build(load('records/contact.json'),a,b))
    for t in charts:
        Q=sorted(t.Q,key=sorted)
        n=len(Q)
        def point(h,r,c,z):return t.pi[h,r,c,z]
        def e(p):return eye(n)[:,Q.index(p)]
        pairs=[(point(h,0,c,z),point(h,1,1-c,z)) for h in t.hosts for c in range(2) for z in range(2)]
        D=Matrix.vstack(*[(e(i)-e(j)).T for i,j in pairs])
        edges=[(x,y) for x in Q for y in t.G[x]]
        assert all(D*(e(j)-e(i))!=zeros(len(pairs),1) for i,j in edges)
        assert min(map(len,t.G.values()))==3 and len(t.G[t.q])==6
        # Starting from exact pairs, test every possible second oriented edge,
        # allowing any positive ratio of its amount to the first one.
        repairs=0
        for arm in t.G[t.q]:
            A=D*(e(t.q)-e(arm))
            ix=next(j for j,z in enumerate(A) if z)
            for i,j in edges:
                B=D*(e(j)-e(i))
                if B[ix]:
                    ratio=-A[ix]/B[ix]
                    if ratio>0 and A+ratio*B==zeros(len(pairs),1):
                        repairs+=1
                        assert (i,j,ratio)==(t.q,arm,1)
        assert repairs==6
        assert sum(bool(k) for k in D*(e(t.q)-e(t.u)))==3
        star=[t.q,*sorted(t.G[t.q],key=sorted)]
        M=Matrix.hstack(*[e(p) for p in star])
        L=D.col_join(ones(1,n))*M
        assert len(L.nullspace())==1
        a0,a1,b0,b1=[point(h,i,j,0) for h,i,j in [('A',0,0),('A',1,1),('B',0,1),('B',1,0)]]
        target=e(b0)+e(b1)-e(a0)-e(a1)
        assert M*M.T*target==target and L*M.T*target==zeros(L.rows,1)
        assert D*(e(t.v)-e(t.u))!=zeros(len(pairs),1)
        # Equal upper changes meet every paired equality and sum to zero.
        opposite_u=point('A',1,0,1)
        opposite_v=point('B',1,1,1)
        target=e(t.v)+e(opposite_v)-e(t.u)-e(opposite_u)
        assert D*target==zeros(len(pairs),1) and sum(target)==0
        print('PASS',t.hosts,'exact pair test.',len(edges),'directed edges break equality. Six incoming arms each have only the inverse repair. Star nullity one.')
def orders():
    from itertools import product
    tot=0
    for a,b,c in product(range(8),repeat=3):
        D=min(a,7-c)
        for d in range(1,8):
            fw=0<=a-d and b+d<=7 and c+d<=7
            bw=b>=d and c+d<=7 and a>=d
            assert fw==(d<=min(D,7-b))
            assert bw==(d<=min(D,b))
            assert (fw and bw)==(d<=min(D,b,7-b))
            if fw:
                z=[k for k in range(0,d+1) if b-(d-k)>=0]
                assert z==list(range(max(0,d-b),d+1))
                assert (min(z)>0)==(not bw)
            tot+=1
    print('PASS Ordered capacity and origin conditions for',tot,'G7 comparisons. General inequalities are proved in the note.')
if __name__=='__main__':
    if len(sys.argv)>2:raise SystemExit('usage: verify.py [materialized source root]')
    index()
    finite()
    marked_chart()
    orders()
    for name in ('marked148','anchor148','recover148','joint148','routes148','partners148','packets148'):
        old=sys.argv[:]
        try:
            sys.argv=[name]
            runpy.run_path(str(base/(name+'.py')),run_name='__main__')
        finally:sys.argv=old
    print('PASS ER148. All tests are conditional on the domains stated in the note.')

