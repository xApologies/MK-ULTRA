"""ER147 offline replay. Use python -I -B -X utf8 verify.py. Requires SymPy."""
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
    rows=list(csv.DictReader((base/'ER147_sources.tsv').open(encoding='utf-8'),delimiter='\t'))
    assert set(int(r['ER147_page']) for r in rows)==set(range(1,14))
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
    for s in (base/'ER147_passages.txt').read_text(encoding='utf-8').split('\n')[2:]:
        if not s:continue
        if s.startswith('SOURCE  '):p=s[8:];spans[p]=set()
        else:
            number,content=s.split('\t',1)
            assert int(number) not in spans[p]
            spans[p].add(int(number))
    assert spans==wanted
    print('PASS',len(rows),'references across 13 pages,',len(full),'complete originals,',sum(map(len,spans.values())),'indexed lines from',len(spans),'excerpt sources.')
    if len(sys.argv)==2:
        checkout=Path(sys.argv[1])
        for p in sorted(included):
            b=(checkout/p).read_bytes()
            assert all(r['file_SHA256']==sha(b) for r in rows if r['repository_path']==p)
            assert sha1(b'blob %d\0'%len(b)+b).hexdigest()==blobs[p]
            if p in spans:
                lines=b.decode('utf-8').replace('\r\n','\n').split('\n')
                section=(base/'ER147_passages.txt').read_text(encoding='utf-8').split('SOURCE  '+p+'\n')[1].split('\nSOURCE  ')[0]
                assert section.rstrip('\n')=='\n'.join(f'{i}\t{lines[i-1]}' for i in sorted(spans[p])).rstrip('\n')
        print('PASS Complete materialized sources supplied separately.')



def records():
    import contact127
    from sympy import Matrix,eye,zeros
    with redirect_stdout(io.StringIO()):
        a,b=[runpy.run_path(str(base/'records'/f'R{i}_verifier.py.txt')) for i in ['07','10']]
    r=load('records/contact.json')
    assert r['operative_layer']['bandwidth_condition']=='fusion generator/operator word must be available in active A_B'
    assert r['relative_orientation']['symbol']=='rho_star' and r['relative_orientation']['mirror_related']
    assert load('qmo/R01_MACHINE_STATE.json')['operator']['operative_depends_on_bandwidth']
    assert sha((base/'qmo/Test_1.txt').read_bytes())==load('qmo/PHASE_IV_TEST1_RECEIPT.json')['text_sha256']
    l,z=Matrix(a['L']),Matrix(a['R'])
    d=Matrix([1,-1])
    h=l-z
    assert h==d*d.T and z*d==-d and h*d==2*d and z*h*z.T==h
    assert (h*Matrix([1,1])).is_zero_matrix
    assert l-z*z==z-l*z==zeros(2)
    assert l[:,1]==z[:,0] and z[:,1]==l[:,0]
    for n,obj in zip((86,90),('EXPLICIT_TWO_PORT_CONTINUITY_RESIDUAL_WITNESS','CHIRALITY_SEED_CONTRAST_NORMAL_FORM')):
        m=load(f'qmo/DM_{obj}.json')
        assert m['checkpoint']==f'E{n:03}' and not m['physical_claim'] and '(1,-1)' in m['math']
    print('PASS E086/E090 seed contrast, exchange, common mode, mirror pullback and P1 column identities.')
    for t in contact127.build(r,a,b):
        assert t.q==frozenset({('A',0,1,0),('B',0,0,0)})
        assert t.q not in t.F and {t.u,t.v}<=t.F and t.u!=t.v
        assert t.g[t.a].isdisjoint(t.g[t.b])
        assert len({t.pi[i] for i in t.g[t.a]} & {t.pi[i] for i in t.g[t.b]})==0
    assert t.hosts=='ABCD'
    p=t.pi['B',1,1,0]
    w=t.pi['C',1,0,1]
    assert p==t.pi['C',1,0,0] and w in t.F
    def paths(path,n):
        if len(path)>n+1:return
        if path[-1]==w:
            yield tuple(path)
            return
        for x in t.G[path[-1]]:
            if x not in path:yield from paths(path+[x],n)
    allpaths=list(paths([t.u],6))
    fast=[j for j in allpaths if len(j)<=5]
    tagged=[j for j in allpaths if j[:3]==(t.u,t.q,t.v)]
    assert len(fast)==2 and all(len(j)==5 and j[1]==t.q and j[-2]==p for j in fast)
    assert {j[2] for j in fast}=={t.pi['B',i,1-i,0] for i in (0,1)}
    assert len(tagged)==4 and all(len(j)==7 and j[-2]==p for j in tagged)
    z=t.pi['B',1,1,1]
    assert sum(z in j for j in tagged)==2
    assert all(t.v not in j for j in fast)
    print('PASS Full Q3 chart. Two four-edge simple paths u to w, four shortest six-edge paths starting u,q,v, two also visit the upper P4 partner.')
    def names(path):
        return ' -> '.join('+'.join(f'{h}[{r}{c},{l}]' for h,r,c,l in sorted(j)) for j in path)
    for j in sorted(names(p) for p in fast+tagged):print('   ',j)
    # Matched union test, with all other joins retained. The scalar update here
    # is a hypothetical dynamics on the chart, not read from the registry.
    import itertools
    from sympy import symbols,Rational,simplify
    lam,F,N=symbols('lambda F N')
    for joined in (False,True):
        pi={i:(frozenset([i]) if not joined and j==t.q else j) for i,j in t.pi.items()}
        g={i:set() for i in pi.values()}
        for a,edges in t.g.items():
            for b in edges:g[pi[a]].add(pi[b])
        h=pi[t.b]
        g[h].remove(t.v)
        g[t.v].remove(h)
        assert len(g)==(28 if joined else 29)
        assert max(len(i) for i in g.values())==6
        assert (len(g[h]),len(g[t.v]))==((5 if joined else 2),2)
        X={j:(F if j in t.F else N) for j in g}
        assert all(X[i]!=X[j] for i in g for j in g[i])
        arms=[(j,i) for j in (h,t.v) for i in g[j]]
        if joined:assert (h,t.u) in arms
        counts=Counter()
        for mask in itertools.product([0,1],repeat=len(arms)):
            def after(j):
                return X[j]+lam*sum(bit*(X[i]-X[j]) for bit,(r,i) in zip(mask,arms) if r==j)
            gap=after(h)-after(t.v)
            assert (gap-(F-N)*(sum(mask)*lam-1)).expand()==0
            counts[sum(mask)]+=1
        assert counts[len(arms)]==1
        if joined:
            assert Rational(1,len(arms))==Rational(1,7)<Rational(1,6)
            assert all(k*Rational(1,6)<=1 for k in counts if k<len(arms))
        else:assert len(arms)*Rational(1,6)<1
        print('PASS',('joined q' if joined else 'separate b'),len(arms),'incoming arms,',sum(counts.values()),'subsets. Largest chart degree six.')


def controls():
    from itertools import product
    from sympy import symbols,Matrix,eye,ones,zeros,expand,simplify
    A,B,C,D,x,y,k,p,s,t,r,H,u,v,g,h,z,R=symbols('A B C D x y k p s t r H u v g h z R')
    def check(lhs,rhs):assert simplify(lhs-rhs)==0,(lhs,rhs)
    mid=(g*u+h*v)/(g+h)
    check(g*(u-mid),g*h*(u-v)/(g+h))
    check(h*(mid-v),g*(u-mid))
    order=((0,1),(3,2),(0,3),(1,2))
    def op(edges):
        Y=eye(4)
        for (i,j),a in zip(order,edges):
            e=eye(4)[:,i]-eye(4)[:,j]
            Y-=k*a*e*e.T
        return Y
    weights=(p,s,t,r)
    for mask in product([0,1],repeat=4):
        P,S,T,F=[a*b for a,b in zip(mask,weights)]
        Y=op((P,S,T,F))
        assert (Y*ones(4,1)-ones(4,1)).expand()==zeros(4,1)
        assert Y==Y.T
        a,b,c,d=Y*Matrix([A,B,C,D])
        check(b-c,(1-2*k*F)*(B-C)+k*(P*(A-B)-S*(D-C)))
        check((a-b).subs({A:x,B:x}),k*(T*(D-x)-F*(C-x)))
        a,b,c,d=Y*Matrix([x,y,y,x])
        check(b-c,k*(P-S)*(x-y))
        check(a-d,-k*(P-S)*(x-y))
        a,b,c,d=Y*Matrix([x,y,x,y])
        check(b-c,(x-y)*(k*(P+S+2*F)-1))
        for rows in product([0,1],repeat=4):
            U,V,W,Z=[a*b for a,b in zip(rows,symbols('h1 h2 h3 h4'))]
            check((op((U,V,W,Z))*Y)[2,0],k**2*(P*Z+T*V))
    print('PASS Static two-port response. All 16 first supports, 256 support pairs, signed gaps, constant states and two-step influence.')
    for f in product([0,1],repeat=4):
        retained=[f[i]==f[j] for i,j in order]
        assert all(retained)==(len(set(f))==1)
    assert all(((a^b)!=0)==(a!=b) for a,b in product([0,1],repeat=2))
    print('PASS All 16 hand flip patterns on a retained opposite-hand square.')
    # The inequalities in the text are analytical. Here check the transfer and capacity identities.
    for n in (2,4,6):
        old=Matrix(symbols(f'x0:{n+1}'))
        state=old.copy()
        for i in range(n):
            check(state[i],old[i]+(z if i else 0))
            check(state[i+1],old[i+1])
            state[i]-=z
            state[i+1]+=z
        assert state==old+z*(eye(n+1)[:,n]-eye(n+1)[:,0])
    print('PASS R16 forward relay conservation for 2, 4 and 6 exchanges, including intermediate input states.')
    check((B+z)-(C+z),B-C)
    check(k*R*(B+u-C-v)-k*r*(B-C),k*(R*(u-v)+(R-r)*(B-C)))
    print('PASS Exact finite closure and outgoing coefficient comparison.')
if __name__=='__main__':
    if len(sys.argv)>2:raise SystemExit('usage: verify.py [materialized repository root]')
    index()
    records()
    controls()
    for prog in ('seam147.py','sequence.py'):
        original=sys.argv[:]
        try:
            sys.argv=[prog]
            runpy.run_path(str(base/prog),run_name='__main__')
        finally:sys.argv=original
    print('PASS ER147 symbolic replay. Conditional calculations do not certify physical transitions.')

