"""Reproducible ER183 source and finite checks. No simulation of a P1 law."""
from pathlib import Path
import ast,json
from itertools import combinations, product
from math import comb
from decoder183 import Block, Support, limits
base=Path(__file__).resolve().parent
def source_checks():
    c=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
    assert c['construction']['fusion_relation_nonempty'] and not c['construction']['empty_set_mutated']
    assert c['input_A']['matrix']==[['E','N'],['N','E']]
    assert c['input_B']['matrix']==[['N','E'],['E','N']]
    assert c['construction']['quotient_vertex_count']==7
    q=base/'qmo'
    def get(name):return (q/name).read_text(encoding='utf8')
    assert 'History is lifted simultaneously' in get('08_CHROMATIC_SET_LIFT.md')
    source=get('R09_HOLONOMY_SOURCE_EXCERPT.md')
    assert 'every intermediate segment and color transition' in source
    road=get('S14_VERA_RAINBOW_ROAD_LIVE_MODEL.md')
    assert 'p := (id_p, x, ell, y, h_p)' in road
    assert 'Composition preserves the full ordered portal word/History' in road
    assert 'Tr(p) := (x_0, p_1, x_1, p_2, ..., p_n, x_n)' in road
    assert 'H(gamma)=(p1,...,pn)' in get('R65_FINITE_SYSTEM_RESOLUTION_SHEAF_TEST.md')
    r=get('R62_FULL_HACK_REPORT.md')
    assert '[p1,p2,p3]' in r and 'p3 o p2 o p1' in r
    assert all(f'p{i} : x{i-1} -> x{i}' in r for i in range(1,4))
    b=[Block(i-1,i,(f'p{i}',),f'p{i}') for i in range(1,4)]
    family=Support(('p1','p2','p3'),{0},{3},b)
    assert [e.portal for _,_,e,_ in family.at(2)]==['p2']
    assert family.x_word()==('coverage unknown',None)
    print('PASS R01, E016, R09 source, Road RR-010/011, R62 Test 5, R65. Position 2 on the stated three-token path selects p2.')
    t=ast.parse(get('R09_ROUTE_HOLONOMY_VERIFIER.py.txt'))
    def ret(name):
        fn,=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name==name]
        assert len(fn.body)==1 and isinstance(fn.body[0],ast.Return)
        return ast.unparse(fn.body[0].value)
    assert ret('transport_prov')=='Augmented(x.F, x.history + route)'
    assert ret('read_RH')=='(read_R3(x), x.history)'
    assert ret('read_R3')=='(x.F.carrier, x.F.ordered_sources, x.F.chirality, x.F.seam, x.F.opposition, x.F.balance, x.F.content)'
    fields={cl.name:[x.target.id for x in cl.body if isinstance(x,ast.AnnAssign)] for cl in t.body if isinstance(cl,ast.ClassDef)}
    assert fields['Augmented']==['F','history'] and len(fields['FusionRecord'])==7
    routes={v.targets[0].id:ast.literal_eval(v.value) for v in t.body if isinstance(v,ast.Assign)
            and isinstance(v.targets[0],ast.Name) and v.targets[0].id in ('p1','p2','loop')}
    assert routes==dict(p1=('red_portal','blue_portal'),p2=('green_portal','violet_portal'),loop=('U_to_V','V_to_U'))
    repeated=routes['loop']*2
    assert [i for i,v in enumerate(repeated,1) if v=='U_to_V']==[1,3]
    print('PASS Archived R09 read and append signatures, portal examples and derived repeated-loop positions. No archived Python executed.')

def finite_support():
    # 12 possible blocks. Tests use an explicitly reduced state sufficient
    # for legality. Witness output is not fed back as a new credential.
    E=[Block(s,t,('e',)*k,(s,t,k),writes=() if s==t else ('X',))
       for s,t,k in product(range(2),range(2),(1,2,3))]
    checked=admitted=unique=0
    for mask in range(1<<len(E)):
        B=[b for i,b in enumerate(E) if mask>>i&1]
        by_source=[[b for b in B if b.source==i]for i in (0,1)]
        paths={}
        def walk(z,i,path,word):
            paths.setdefault((z,i),[]).append((path,word))
            for b in by_source[z]:
                j=i+len(b.word)
                if j<=4:
                    walk(b.target,j,path+(((i,z),(j,b.target),b),),word+b.writes)
        walk(0,0,(),())
        for n in range(5):
            for end in (0,1):
                S=Support(('e',)*n,{0},{end},B)
                checked+=1
                pp=paths.get((end,n),[])
                assert bool(S.ends)==bool(pp)
                arcs={arc for p,_ in pp for arc in p}
                assert set(S.edges)==arcs
                for k in range(1,n+1):
                    observed={(x,y,e,k-x[0])for x,y,e in arcs if x[0]<k<=y[0]}
                    assert set(S.at(k))==observed
                if not pp:
                    assert S.x_word()==('empty family',None)
                    continue
                admitted+=1
                ww={w for _,w in pp}
                if len(ww)==1:
                    unique+=1
                    assert S.x_word()==('unique',next(iter(ww)))
                else:
                    assert S.x_word()==('different words',None)
    print('PASS',checked,'graph/word/target cases on all 4096 subgraphs. Exact edge and offset support agrees with full path enumeration.',admitted,'nonempty families,',unique,'unique diagnostic X output words.')

def order_checks():
    cnt=matches=forced=0
    for m in range(8):
        for n in range(m+1):
            assert len(list(combinations(range(m),n)))==comb(m,n)
            for parent in product('ab',repeat=m):
                row={}
                for c in combinations(range(1,m+1),n):
                    row.setdefault(tuple(parent[i-1] for i in c),[]).append(c)
                for w in product('ab',repeat=n):
                    cnt+=1
                    out=limits(w,parent)
                    if w not in row:
                        assert out is None
                        continue
                    matches+=1
                    left,right=out
                    for j in range(n):
                        possible={a[j] for a in row[w]}
                        assert (left[j],right[j])==(min(possible),max(possible))
                        assert (left[j]==right[j])==(len(possible)==1)
                        forced+=left[j]==right[j]
    print('PASS',cnt,'binary parent/route comparisons through parent length seven,',matches,'with an embedding,',forced,'individually forced positions.')
    assert limits('ab','aab')==((1,3),(2,3))
    assert limits('aa','aaaa')==((1,2),(3,4))

def examples():
    A=Block('s','l',('a',),'P','T',('e',),True)
    B=Block('s','r',('a',),'Q','C',(),True)
    C=Block('l','t',('b',),'R','T',(),True)
    D=Block('r','t',('b',),'S','C',('e',),True)
    def live(blocks):
        return Support(('a','b'),{'s'},{'t'},blocks)
    assert {e.portal for x,y,e,k in live([A,B,C]).at(1)}=={'P'}
    both=live([A,B,C,D])
    assert {e.portal for x,y,e,k in both.at(1)}=={'P','Q'}
    assert both.x_word()==('unique',('e',))
    assert live([A,B,C,Block('r','t',('b',),'S','C',(),True)]).x_word()[0]=='different words'
    assert live([A,B,C,Block('r','t',('b',),'S')]).x_word()[0]=='coverage unknown'
    # One transport use can have competing outer completion records in
    # a projection. This does not assert actual P1 nondeterminism.
    alts=live([A,C,Block('s','l',('a',),'P','C',('e',),None)])
    assert {e.portal for _,_,e,k in alts.at(1)}=={'P'}
    assert {e.stage for _,_,e,k in alts.at(1)}=={'T','C'}
    assert {e.identity for _,_,e,k in alts.at(1)}=={True,None}
    assert live([B,C]).x_word()[0]=='empty family'
    print('PASS Recorded suffix resolves one ambiguous portal. With two successful paths the same write can have distinct placements. Stage and identity evidence tested separately.')
    # Silent gap and repeatable cycles. These are formal comparison systems.
    for out,expected in [((),('unique',('e',))),(None,('coverage unknown',None)),(('g',),('different words',None))]:
        loop=Block('l','l',(),None,None,out)
        assert live([A,C,loop]).x_word()==expected
    assert live([A,C,Block('r','r',(),None,None,None)]).x_word()==('unique',('e',))
    assert Support((),{0},{1},[Block(0,1,(),None,None,('e',))]).x_word()==('unique',('e',))
    assert Support((),{0},{0,1},[Block(0,1,(),None,None,('e',))]).x_word()[0]=='different words'
    print('PASS Visible and silent writes, an unknown gap, off-path evidence, empty read, nonempty and empty output cycles.')
    # Diagnostic quotient with ee=e. The exact-word branch never uses this.
    q=lambda w:bool(w)
    assert q('')!=q('e') and q('e'+'')==q('e'+'e')
    # Witness marks, as in the r19 two-flip comparison.
    total=0
    for n in range(1,11):
        returning=persistent=0
        for w in product((0,1),repeat=n):
            m=0
            prefix=[]
            for bit in w:
                m ^= bit
                prefix.append(m)
            total+=1
            returning+=not m
            persistent+=not any(prefix)
        assert returning==2**(n-1) and persistent==1
    print('PASS Comparison quotient and',total,'identity words. For ten steps, 512 terminal returns and one path preserving the mark at every prefix.')

if __name__=='__main__':
    source_checks()
    examples()
    import layer183
    layer183.verify()
    order_checks()
    finite_support()
    print('PASS Conditional identification tests only. P1 attachment, generator, b1 transport and operative read remain unverified.')

