"""ER199 exact upstream tests. No permission or weight is assigned."""
from collections import Counter,defaultdict
from itertools import combinations, groupby, permutations, product
from inherited import fmt, delta, parse, get, table, charts, comparisons
edges='ABXY'
units=((-1,1,0,0),(0,0,1,-1),(-1,0,0,1),(0,-1,1,0))
def add(v,w):
    return tuple(a+b for a,b in zip(v,w))
def mult(j,w):return tuple(j*a for a in w)
def effect(d):
    a,b,c,d1=d
    return a,b,a+d1
def columns(f):
    p,r,x,y=f
    return -p-x,p-y,r+y,x-r
def data():
    rows=[]
    for row in get('proposal_tests.tsv'):
        s,t,f=[parse(row[k]) for k in ('start','end','ABXY_flow')]
        sign=1 if s[0]>s[2] else -1
        d=delta(s,t)
        v=mult(sign,f)
        assert d==columns(v)
        rows.append((s,t,f,v,d,parse(row['flags_XY'])))
    return rows
def candidates(rows,write):
    by=defaultdict(lambda:defaultdict(list))
    output=[];labels=Counter()
    for s,t,f,v,d,flags in rows:
        p,r,x,y=v
        a,b,k=effect(d)
        W=sum(v)
        assert (a,b,k)==(-p-x,p-y,-p-r)
        assert W==d[2]-d[0]==-k-a-b
        assert d==(a,b,-k-b,k-a) and k==sum(t[::3])-sum(s[::3])
        assert (a+b==0)==(x==y==0)
        m=tuple(int(z!=0) for z in d[2:])
        assert (m==(0,0))==(r==x==y==0)==(a==k==-b)
        labels[m]+=1
        for name,key in [('ordered_A',(a,b)),('AXY_amounts',(p,x,y)),('signed_total',W),('A_and_signed_total',(a,b,W)),('A_and_parity',(a,b,W%2)),('complete_effect',(a,b,k))]:
            by[name][s,key].append((v,k,t,flags))
        output.append((fmt(s),fmt(f),fmt(t),a,b,k,W,fmt((p,x,y)),fmt(m),fmt(flags)))
    assert labels=={(0,0):55,(0,1):45,(1,0):143,(1,1):125}
    table('actions.tsv','start ABXY_support target delta_s delta_t k W signed_AXY B_roles_changed mixed_flags',output,write)
    groups=by['A_and_signed_total']
    collisions=[(s,e,vs) for (s,e),vs in groups.items() if len(vs)>1]
    assert len(rows)==368 and len(groups)==338 and len(collisions)==30
    for s,e,vs in collisions:
        assert len({(k,t) for v,k,t,f in vs})==1
        assert len({v for v,k,t,f in vs})==2
    table('parallel.tsv','source d_s_d_t_W target signed_flows',
          [(fmt(s),fmt(e),fmt(vs[0][2]),'/'.join(fmt(v) for v,k,t,f in vs)) for s,e,vs in collisions],write)
    print('PASS 368 inherited rows, 338 numerical groups and 30 pairs with distinct signed supports.')
from functools import lru_cache
import ast,json
from inherited import P
N=7
states=list(product(range(N+1),repeat=4))
@lru_cache(None)
def moves(z):
    out=[]
    for e,(i,j) in zip(edges,((0,1),(3,2),(0,3),(1,2))):
        for a,b,sign in [(i,j,1),(j,i,-1)]:
            for m in range(1,1+min(z[a],N-z[b])):
                y=list(z)
                y[a]-=m
                y[b]+=m
                out.append((e,sign*m,tuple(y)))
    return out
def observe(z,mv):
    E=tuple(sorted({t[:2] for e,m,t in mv}))
    def extrema(i):
        d={v[i]-z[i] for v in E if v[1-i]==z[1-i]}|{0}
        return -min(d),max(d)
    return E,extrema(0),extrema(1)
def C(i,j):return min(i,N-j),min(j,N-i)
def skew(x):return x[1]-x[0]
@lru_cache(None)
def view(z):
    s,t,b,c=z
    E,x,y=observe(z,moves(z))
    assert x==C(s,c) and y==C(t,b)
    assert (s,t,t+skew(y),s+skew(x))==z
    return E,x,y
def grid(write):
    st=defaultdict(Counter)
    ac=defaultdict(lambda:defaultdict(set))
    total=0
    for z in states:
        E,x,y=view(z)
        a=z[:2]
        for name,key in [('A',a),('A_counts',(a,sum(x),sum(y))),('A_projected',(a,E))]:
            st[name][key]+=1
        for n,q,v in moves(z):
            e,X,Y=view(v)
            b=v[:2]
            ds,dt,db,dc=delta(z,v)
            W=db-ds
            k=dc+ds
            assert W==q==dt-ds+skew(Y)-skew(y)
            assert k==-W-ds-dt==2*ds+skew(X)-skew(x)
            assert db==W+ds and dc==-W-2*ds-dt
            da=dt-ds
            dx,dy=skew(X)-skew(x),skew(Y)-skew(y)
            assert 4*ds==-2*da-dx-dy
            total+=1
            for name,key in [('A',b),('A_X_forward',(b,X[0])),('A_dX',(b,skew(X))),('A_dY',(b,skew(Y))),('A_projected',(b,e)),('dA_dX_dY',(b[1]-b[0],skew(X),skew(Y)))]:
                ac[name][z,key].add((n,q,v,W))
    assert total==71680 and sum(bool(moves(z)) for z in states)==4094
    rows=[]
    for name,groups in st.items():
        rows.append(('states',name,len(groups),sum(v>1 for v in groups.values()),sum(v for v in groups.values() if v>1),'NA'))
    for name,g in ac.items():
        a=[v for v in g.values() if len(v)>1]
        rows.append(('moves',name,len(g),len(a),sum(map(len,a)),sum(len({w[-1] for w in v})>1 for v in a)))
    assert rows[2][2:]==(4096,0,0,'NA')
    assert rows[3][2:]==(57728,3712,17664,3712)
    assert rows[4][2:]==(64848,2552,9384,2552)
    assert all(r[2:]==(71680,0,0,0) for r in rows[5:])
    table('R17_views.tsv','domain read groups ambiguous affected different_W',rows,write)
    print('PASS Projected A recovery on 4096 states and 71680 elementary R17 moves.')
def refine(write):
    def index(v):
        codes={}
        return {z:codes.setdefault(q,len(codes)) for z,q in v.items()}
    rows=[]
    for name,lim in [('full',N),('unit',1)]:
        alpha=[(e,i*q) for e in 'AXY' for i in range(1,lim+1) for q in (-1,1)]
        nxt={z:{(e,i):v for e,i,v in moves(z)} for z in states}
        part=index({z:z[:2] for z in states})
        sizes=[len(set(part.values()))]
        while True:
            new=index({z:(part[z],tuple(part.get(nxt[z].get(a),-1) for a in alpha)) for z in states})
            sizes.append(len(set(new.values())))
            if new==part:break
            part=new
        assert sizes==([64,4096,4096] if lim==N else [64,484,1282,2280,3510,4054,4092,4096,4096])
        rows.extend((name,i,x) for i,x in enumerate(sizes))
    table('refinement.tsv','alphabet depth classes',rows,write)
    print('PASS Deterministic partial AXY refinement from ordered A at depths 1 and 7.')
def interval(z,x,y):
    H=sum(z[2:])
    return max(x[1],H-N+y[0]),min(N-x[0],H-y[1])
def masks(write):
    widths=Counter()
    cut=Counter()
    for z in states:
        E,x,y=view(z)
        for a,b,e,f in product(*(range(1+i) for i in x+y)):
            xx,yy=(a,b),(e,f)
            l,h=interval(z,xx,yy)
            assert l<=z[3]<=h
            H=sum(z[2:])
            possible=[j for j in range(N+1) if 0<=H-j<=N and
                      all(v<=w for v,w in zip(xx+yy,C(z[0],j)+C(z[1],H-j)))]
            assert list(range(l,h+1))==possible
            widths[h-l]+=1
            if xx!=x or yy!=y:cut[h-l]+=1
    assert sum(widths.values())==291600 and widths[0]==33664 and cut[0]==31136
    table('intervals.tsv','width all_cases some_loss',[(i,widths[i],cut[i]) for i in range(8)],write)
    print('PASS Sharp deletion bounds for 291600 cases, 33664 singletons, 31136 after some loss.')
def collision(write):
    z=(6,2,1,3)
    ends=[v for e,q,v in moves(z) if e=='B' and q in (1,2)]
    assert ends==[(6,2,2,2),(6,2,3,1)]
    common=set.intersection(*[{(e,q) for e,q,t in moves(v) if e in 'XY'} for v in ends])
    def rows(v):return [(e,q,t) for e,q,t in moves(v) if e in 'AB' or (e,q) in common]
    assert [sorted(t[:2] for e,q,t in rows(v)) for v in ends][0]==sorted(t[:2] for e,q,t in rows(ends[1]))
    tab=[]
    for v in [z]+ends:
        E,a,b=view(v)
        e,x,y=observe(v,rows(v))
        l,h=interval(v,x,y)
        if v!=z:
            assert (x,y,l,h)==((5,1),(2,2),1,2)
            assert skew(y)-skew(tab_y)==1 and skew(x)-skew(tab_x)==-1
        else:tab_y,tab_x=y,x
        tab.append([fmt(v),fmt(a),fmt(b),fmt(x),fmt(y),l,h,v[2]-z[2],'/'.join(map(fmt,e))])
    table('filtered.tsv','state full_X full_Y filtered_X filtered_Y low_b1 high_b1 W possible_A',tab,write)
    print('PASS One fixed mixed-domain restriction makes two B amounts indistinguishable even with multiplicities.')
def witnesses(write):
    # Two parallel arrows on each underlying numerical action, distinguished by a bit.
    # The bit acts on the b1 witness only. Both read as the numerical action.
    pairs=list(product([0,1],repeat=2))
    rows=[]
    for i,j in pairs:
        for p,q in pairs:
            first=(i,j^p)
            end=(first[0],first[1]^q)
            assert end==(i,j^(p^q))
            rows.append((fmt((i,j)),p,q,fmt(first),fmt(end),int(first==(i,j) and end==(i,j))))
    table('witness.tsv','original arrow suffix intermediate final both_stages',rows,write)
    assert all((j^p^c)!=(j^q^c) for j,p,q,c in product([0,1],repeat=4) if p!=q)
    print('PASS Parallel-arrow witness control, including restoration after intermediate exchange.')
def query():
    def q(k):return json.loads((P/'qmo'/k).read_text(encoding='utf8'))
    r=json.loads((P/'genesis_query.json').read_text(encoding='utf8'))
    genesis,=[x for x in q('QMO_OBJECT_REGISTRY.json')['objects'] if x['model_handle']=='@genesis']
    assert r['get_object']==genesis and genesis['status']=='RECOVERED'
    a=q('BANDWIDTH_ALGEBRA.json')
    assert a['generators']=='Gen(B)'
    tag='SCHEMA_LEVEL_UNTIL_INSTANCE_GENERATORS_ARE_LOADED'
    assert r['available_transforms']==dict(handle='@genesis',bandwidth=None,algebra=a,status=tag)
    assert r['view']==dict(handle='@genesis',formal_identity='@genesis',resolution=None,bandwidth=None,history=None,
        bandwidth_algebra=a['formal_object'],resolution_landscape=q('RESOLUTION_LANDSCAPE.json')['object'],provenance=genesis['provenance'])
    mod=ast.parse((P/'qmo/transduction_runtime_v0_1.py.txt').read_text(encoding='utf8'))
    fun,=[n for n in ast.walk(mod) if isinstance(n,ast.FunctionDef) and n.name=='available_transforms']
    ret,=fun.body
    assert isinstance(ret,ast.Return) and isinstance(ret.value,ast.Dict)
    fields={k.value:v for k,v in zip(ret.value.keys,ret.value.values)}
    assert fields['status'].value==tag and fields['algebra'].attr=='bandwidth'
    print('PASS @genesis read-query transcript checked against registries and schema-level method source.')
def check(write=False):
    charts(False);comparisons(False)
    candidates(data(),write)
    for f in [grid,refine,masks,collision,witnesses]:f(write)
    query()
if __name__=='__main__':check()
