"""ER194. Exact controls on projected slot changes. No physical permission assigned."""
from pathlib import Path
from itertools import combinations,product,permutations
from collections import Counter,defaultdict,deque
import csv,sys,io,json
P=Path(__file__).resolve().parent
def read(name):
    with (P/name).open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(name,columns,rows,write):
    buf=io.StringIO()
    w=csv.writer(buf,delimiter='\t',lineterminator='\n')
    w.writerow(columns.split());w.writerows(rows)
    b=buf.getvalue().encode()
    if write:(P/name).write_bytes(b)
    else:assert (P/name).read_bytes()==b
def parse(x):return tuple(map(int,x.split(',')))
def fmt(x):return ','.join(map(str,x))
edges={'A':(0,1),'B':(2,3),'X':(3,0),'Y':(2,1)}
slots=('s','t','b0','b1')
V=tuple(product(range(1,7),repeat=4))
starts={parse(r['initial']):parse(r['final']) for r in read('corners.tsv') if r['balance_holds']=='1'}
assert len(starts)==30
def proj(x,e):return tuple(x[i] for i in edges[e])
def delta(x,y):return tuple(b-a for a,b in zip(x,y))
def distance(x,y,e):
    return sum(min(abs(d),6-abs(d)) for d in proj(delta(x,y),e))
def signature(x,y):return tuple(distance(x,y,e) for e in edges)
def shift(x,i,j,q=1):
    y=list(x);y[i]-=q;y[j]+=q
    return tuple(y)
def fits(x):return min(x)>=1 and max(x)<=6
def diag(x):return x[0]+x[2],x[1]+x[3]
def charts(write):
    c=json.loads((P/'records/contact.json').read_text())
    assert c['construction']['identifications']==['l_12 ~ r_11']
    neighbors=defaultdict(set);filled=set()
    def role(which,x):
        if (which,x) in [('A',(0,1,0)),('B',(0,0,0))]:return 'q'
        return which+''.join(map(str,x))
    for which in 'AB':
        for x in product(range(2),repeat=3):
            m=c['input_'+which]['matrix']
            if (m[x[0]][x[1]]=='E') ^ bool(x[2]):filled.add(role(which,x))
            for k in range(3):
                y=list(x);y[k]^=1
                neighbors[role(which,x)].add(role(which,tuple(y)))
    names=('A000','A110','B010','B100')
    assert len(neighbors)==15 and len(filled)==8 and set(names)<=filled and 'q' not in filled
    rows=[]
    for e,(i,j) in edges.items():
        inter=neighbors[names[i]]&neighbors[names[j]]
        assert 'q' in inter and len(inter)==(2 if e in 'AB' else 1)
        rows.append([e,names[i],names[j],fmt(sorted(inter)),len(inter)])
    table('registration.tsv','row first second common_neighbors count',rows,write)
    print('PASS Two complementary bytes glued only at q. 15 sites and 8 fills. One common side neighbor for each mixed pair.')
def local(write):
    raw=read('supports.tsv')
    assert len(raw)==480 and sum(int(r['named']) for r in raw)==368
    mixed=defaultdict(dict);cases=[];checks=Counter();parts=Counter();orders=[]
    for r in raw:
        x,y=parse(r['initial']),parse(r['final'])
        assert x in starts
        if r['named']=='0':continue
        assert fits(y) and sum(y)==sum(x)
        sig=signature(x,y)
        assert sig==tuple(int(r['dist_'+e]) for e in edges)
        for k in 'ABXY':
            assert (distance(x,y,k)%2)==(sum(proj(delta(x,y),k))%2)
        assert sum(sig[:2])==sum(sig[2:])
        if r['kind'] in ('single_X','single_Y'):
            e=r['kind'][-1];mixed[x][e]=y
            assert sig==((1,1,2,0) if e=='X' else (1,1,0,2))
            assert sorted(delta(x,y))==[-1,0,0,1]
            for i,j in permutations(edges[e]):
                inter=list(x);inter[i]=y[i];inter=tuple(inter)
                assert distance(x,inter,e)==distance(inter,y,e)==1
                assert abs(sum(inter)-sum(x))==1
                orders.append([fmt(x),e,slots[i],fmt(inter),slots[j],fmt(y),sum(inter)-sum(x)])
        if r['kind'].startswith('pair_'):assert sig==(1,1,1,1)
        if diag(x)==diag(y):
            d=delta(x,y)
            assert d[2]==-d[0] and d[3]==-d[1]
            parts[abs(d[0])+abs(d[1])]+=1
    for x,z in sorted(starts.items()):
        sign=1 if x[0]>x[2] else -1
        assert x[1]==x[3] and abs(x[0]-x[2])==1
        cand={'X':shift(x,0,3,sign),'Y':shift(x,1,2,sign),'J':z,'V':shift(x,1,3,sign)}
        assert {e:y for e,y in cand.items() if e in 'XY' and fits(y)}==mixed[x]
        assert proj(cand['X'],'A')==proj(z,'A') and proj(cand['Y'],'B')==proj(z,'B')
        assert proj(cand['X'],'B')==proj(cand['V'],'B') and proj(cand['Y'],'A')==proj(cand['V'],'A')
        assert fits(cand['V'])==(len(mixed[x])==2)
        key=''.join(sorted(mixed[x]))
        checks[key]+=1
        cases.append([fmt(x),fmt(z),*[fmt(cand[k]) if fits(cand[k]) else '-' for k in 'XYV'],key])
    assert checks=={'XY':20,'X':5,'Y':5} and len(orders)==100
    assert parts=={0:30,1:60,2:58}
    assert Counter(r[-1] for r in orders)=={-1:50,1:50}
    table('same_input.tsv','initial J X Y C mixed_fit',cases,write)
    table('two_crossings.tsv','initial row first_slot intermediate last_slot final sum_defect',orders,write)
    print('PASS Inherited 368 named supports. At the 30 starts, X and Y fit together at 20, only X at 5, only Y at 5. All 100 shortest mixed serializations fail the intermediate sum.')
    return mixed,raw
def graph(tests,wrap):
    # Compute neighbors directly from the step hypotheses before testing any invariant.
    graph={x:set() for x in V}
    for x in V:
        options=[]
        for v in x:
            choices={w for w in range(1,7) if abs(w-v)<=1 or (wrap and abs(w-v)==5)}
            options.append(sorted(choices))
        for y in product(*options):
            if x==y or sum(x)!=sum(y):continue
            if any(distance(x,y,e)>1 for e in tests):continue
            graph[x].add(y)
    for x,vs in graph.items():
        allowed=set()
        for i,j in permutations(range(4),2):
            if any({i,j}==set(edges[e]) for e in tests):continue
            y=shift(x,i,j)
            if fits(y):allowed.add(y)
            if wrap and x[i]==6 and x[j]==1:allowed.add(shift(x,i,j,5))
        assert vs==allowed and all(x in graph[y] for y in vs)
    return graph
def distances(g,x):
    d={x:0};q=deque([x])
    while q:
        v=q.popleft()
        for w in g[v]:
            if w not in d:d[w]=d[v]+1;q.append(w)
    return d
def reach(mixed,raw,write):
    records=[];summ=[];reach_summary=[]
    for wrap,tests in product((False,True),('AB','ABX','ABY','ABXY')):
        g=graph(tests,wrap)
        keys=set();seen=set()
        key=diag if tests=='ABXY' else sum
        for x in V:
            if x in seen:continue
            component=set(distances(g,x));seen.update(component)
            assert {key(y) for y in component}=={key(x)} and key(x) not in keys
            keys.add(key(x))
        arcs=sum(map(len,g.values()))
        assert arcs==(1800+72*wrap)*(6-len(tests))
        assert len(keys)==(121 if tests=='ABXY' else 21)
        D={x:distances(g,x) for x in starts}
        ctr=Counter()
        for x in sorted(starts):
            for e,y in mixed[x].items():
                n=D[x].get(y,'unreachable')
                assert n==('unreachable' if tests=='ABXY' else 3 if e in tests else 1)
                records.append([int(wrap),tests,fmt(x),e,fmt(y),n]);ctr[e,n]+=1
        assert sum(ctr.values())==50
        summ.append([int(wrap),tests,len(g),arcs,len(keys),*[next(n for a,n in ctr if a==e) for e in 'XY']])
        for r in raw:
            if r['named']=='0':continue
            x,y=parse(r['initial']),parse(r['final'])
            n=D[x].get(y,'unreachable')
            if tests=='ABXY' and not wrap:
                assert n==(abs(x[0]-y[0])+abs(x[1]-y[1]) if diag(x)==diag(y) else 'unreachable')
                reach_summary.append([r['initial'],r['flow'],r['kind'],r['final'],n])
    assert Counter(r[-1] for r in reach_summary)=={0:30,1:60,2:58,'unreachable':220}
    table('reachability.tsv','allow_wrap rows vertices directed_changes components X_distance Y_distance',summ,write)
    table('mixed_distances.tsv','allow_wrap rows start mixed_row end distance',records,write)
    table('endpoint_audit.tsv','start forward_support case end minimum_steps',reach_summary,write)
    print('PASS Exact BFS on eight graphs of 1296 labeled states. Component keys and 400 mixed endpoint distances verified. With four synchronized tests, 148/368 named endpoint comparisons reachable and no mixed single.')
def descent(write):
    totals=[]
    for e in edges:
        assert len({proj(x,e) for x in starts})==30
        for x in starts:
            k=x[0] if 0 in edges[e] else x[2];d=x[1];other=k+1 if (k+d)%2==0 else k-1
            assert (k,d,other,d)==x if 0 in edges[e] else (other,d,k,d)==x
    for e in 'XY':
        for i,j in permutations(edges[e]):
            for r in edges:
                obs=defaultdict(set);domains=defaultdict(set)
                for x in V:
                    y=shift(x,i,j);p=proj(x,r)
                    domains[p].add(fits(y))
                    if fits(y):obs[p].add(proj(y,r))
                assert all(len(v)==1 for v in obs.values())
                hist=Counter(map(frozenset,domains.values()))
                ambiguous=hist[frozenset((True,False))]
                assert ambiguous==(0 if r==e else 30 if r in 'AB' else 36)
                totals.append([e,slots[i],slots[j],r,len(domains),hist[frozenset((True,))],hist[frozenset((False,))],ambiguous,len(obs)])
    table('projection_domains.tsv','action donor receiver observed_row fibers always_fits never_fits mixed enabled_outputs',totals,write)
    print('PASS All four projections injective on the 30 comparison starts. Full cube capacity descent checked in both directions on X and Y.')
def word_orders(raw,write):
    x,y=(2,3,1,3),(1,2,2,4)
    assert any(r['initial']==fmt(x) and r['final']==fmt(y) and r['flow']=='0,1,1,0' for r in raw)
    d=delta(x,y)
    orders=[];stats=Counter()
    for bits in product(range(2),repeat=4):
        constraints=[pair[::(-1 if bit else 1)] for pair,bit in zip(edges.values(),bits)]
        extensions=[p for p in permutations(range(4)) if all(p.index(i)<p.index(j) for i,j in constraints)]
        valid=[]
        for time in product(range(4),repeat=4):
            if set(time)!=set(range(max(time)+1)):continue
            if any(time[i]>=time[j] for i,j in constraints):continue
            if any(sum(d[k] for k in range(4) if time[k]==t) for t in set(time)):continue
            valid.append(time)
        assert not valid or (len(valid)==1 and valid[0] in ((0,1,0,1),(1,0,1,0)))
        stats[bool(extensions),bool(valid)]+=1
        orders.append([*[slots[i]+'<'+slots[j] for i,j in constraints],len(extensions),fmt(valid[0]) if valid else '-'])
    assert stats=={(False,False):2,(True,False):12,(True,True):2}
    assert sum(z[-2] for z in orders)==24
    table('word_order.tsv','A B X Y linear_orders conserved_positions',orders,write)
    print('PASS 16 systems of local orders, 14 with common serial order, 2 with conserved synchronized steps.')
def permission_test(write):
    # Enumerate Boolean masks as logical possibilities only. No P1 mask is chosen.
    rows=[]
    for r in (1,-1):
        sets=list(product((0,1),repeat=4))
        freq=Counter()
        for a,b in product(sets,repeat=2):
            # Each seed mask lists first+, first-, second+, second- in operand order.
            sa,ta=a[int(r==1)],a[2+int(r==1)]
            ub,vb=b[int(r==-1)],b[2+int(r==-1)]
            J,X,Y,V=sa*ub,sa*vb,ta*ub,ta*vb
            assert J*V==X*Y
            if J:freq[X,Y]+=1
            rows.append(['s' if r==1 else 'b0',fmt(a),fmt(b),J,X,Y,V])
        assert freq=={k:16 for k in product((0,1),repeat=2)}
    table('independent_masks.tsv','donor A_mask B_mask J X Y C',rows,write)
    print('PASS Two directions and all 256 pairs of local Boolean masks per direction. Conditional product only, before bounds or other gate tests.')
def check(write=False):
    charts(write)
    mixed,raw=local(write)
    reach(mixed,raw,write)
    descent(write)
    word_orders(raw,write)
    permission_test(write)
if __name__=='__main__':check('--write' in sys.argv)
