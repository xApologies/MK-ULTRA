"""ER196. Conditional finite comparisons, with no admission, rates or identity data assigned."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product,permutations,combinations
import csv,io,json,sys
P=Path(__file__).resolve().parent
def get(name):
    with (P/name).open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(name,head,rows,write):
    f=io.StringIO()
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(head.split());w.writerows(rows)
    payload=f.getvalue().encode()
    if write:(P/name).write_bytes(payload)
    else:assert (P/name).read_bytes()==payload
def parse(s):return tuple(map(int,s.split(',')))
def fmt(seq):return ','.join(map(str,seq))
def delta(x,y):return tuple(b-a for a,b in zip(x,y))
slots=('s','t','b0','b1')
pairs={'A':(0,1),'B':(2,3),'X':(3,0),'Y':(2,1)}
def pair(x,k):return tuple(x[i] for i in pairs[k])
def sums(x):return tuple(sum(pair(x,k)) for k in pairs)
def floor(x):return tuple(v//2 for v in sums(x))
def db(d):return d[2]-d[3]
def da(d):return d[0]-d[1]
def fits(y):return min(y)>=1 and max(y)<=6
def charts(write):
    c=json.loads((P/'records/contact.json').read_text())
    assert c['construction']['identifications']==['l_12 ~ r_11']
    graph=defaultdict(set);fills=set()
    def name(side,x):
        if (side,x) in [('A',(0,1,0)),('B',(0,0,0))]:return 'q'
        return side+''.join(map(str,x))
    for side in 'AB':
        for v in product(range(2),repeat=3):
            here=name(side,v)
            if (c['input_'+side]['matrix'][v[0]][v[1]]=='E')^bool(v[2]):fills.add(here)
            for k in range(3):
                w=list(v);w[k]^=1
                graph[here].add(name(side,tuple(w)))
    assert len(graph)==15 and len(fills)==8
    roles=('A000','A110','B010','B100');u='A011'
    assert {u,*roles}<=fills and graph[u].isdisjoint(roles)
    assert all('q' in graph[v]&graph[u] for v in roles)
    for r in get('registration.tsv'):
        assert r['common_neighbors']==fmt(sorted(graph[r['first']]&graph[r['second']]))
    # Conditional ER177 offset cubes. Adding these is not part of an update.
    low={'A':(0,-1,0),'B':(-1,0,-1),'X':(-1,-1,0),'Y':(0,0,0)}
    cubes={k:{tuple(a+b for a,b in zip(x,bit)) for bit in product(range(2),repeat=3)} for k,x in low.items()}
    pos={'s':(0,-1,0),'t':(1,0,0),'b0':(0,1,0),'b1':(-1,0,0),'u':(0,0,1),'q':(0,0,0)}
    total=set.union(*cubes.values())
    assert len(total)==21 and sum(sum(p)%2 for p in total)==10
    assert cubes['X']&cubes['Y']=={pos['q'],pos['u']}
    assert {k for k,C in cubes.items() if pos['u'] in C}==set('AXY')
    report=[]
    for k,C in cubes.items():
        assert {s for s in slots if pos[s] in C}=={slots[i] for i in pairs[k]}
        report.append([k,fmt(low[k]),int(pos['u'] in C),fmt([s for s in pos if pos[s] in C]),fmt(slots[i] for i in pairs[k])])
    table('conditional_charts.tsv','chart origin contains_u named_positions lower_operands',report,write)
    print('PASS All four roles are two product sides from u. Conditional mixed charts intersect only at q and u.')
def comparisons(write):
    ref=get('same_input.tsv');starts={parse(r['initial']):r for r in ref}
    assert len(ref)==len(starts)==30
    original={(parse(r['start']),int(r['direction'])):(int(r['X_change_B_difference']),int(r['Y_change_B_difference'])) for r in get('ordered_contrast.tsv')}
    assert len(original)==20
    opts=defaultdict(list);data=[];singles=[];seen=set();dist=Counter()
    for r in get('supports.tsv'):
        x,y=parse(r['initial']),parse(r['final'])
        assert x in starts
        sig=1 if x[0]>x[2] else -1
        assert r['H']==('s' if sig>0 else 'b0')
        f=parse(r['flow'])
        assert f in set(product((0,1),repeat=4)) and (x,f) not in seen
        seen.add((x,f))
        # ER193 flow order H->t, t->L, H->b1, b1->L. Reorder to A,B,X,Y.
        a,b,m,n=(f[0],f[3],f[2],f[1]) if sig>0 else (f[1],f[2],f[3],f[0])
        d=delta(x,y)
        assert d==tuple(sig*v for v in (-a-m,a-n,b+n,m-b)) and sum(d)==0
        assert fits(y)==int(r['named'])
        if not fits(y):continue
        sa,sb,sx,sy=sums(d)
        assert db(d)==da(d)+sy-sx==da(d)-2*sx==da(d)+2*sy
        assert db(d)==-sa-2*d[3]==2*d[2]+sa
        assert db(d)==pair(d,'Y')[0]-pair(d,'X')[0]
        assert sx==-sig*(a+b) and sy==-sx and sb==sig*(m+n)
        flags=tuple(int(pair(x,q)!=pair(y,q)) for q in 'XY')
        kind={'single_X':'X','single_Y':'Y','idle':'idle'}.get(r['kind'],'other')
        assert {(1,0):'X',(0,1):'Y',(0,0):'idle',(1,1):'other'}[flags]==kind
        assert (sx==0 and db(d)==-sb and sb!=0)==(kind=='X')
        assert (sx==0 and db(d)==sb and sb!=0)==(kind=='Y')
        # Computable with proposed ordered A and exact X sum under the closed-total hypothesis.
        assert db(d)==-sum(pair(d,'A'))-2*(sx-d[0])
        assert db(d)==da(d)-2*((2*floor(y)[2]+sums(y)[2]%2)-sums(x)[2])
        if kind in ('X','Y'):
            assert y==parse(starts[x][kind])
            assert (d[0]!=0)==(kind=='X') and da(d)==db(d)
            assert (sb*db(d)<0)==(kind=='X')
            assert floor(x)==floor(y)
            if (x,sig) in original:assert db(d)==original[x,sig][int(kind=='Y')]
        opts[x].append((f,y,d,kind,flags))
        data.append([fmt(x),fmt(f),fmt((a,b,m,n)),fmt(y),r['kind'],db(d),da(d),sx,sy,sb,fmt(flags),kind])
        dist[flags]+=1
    assert len(seen)==480 and len(data)==368
    assert dist=={(0,0):30,(1,0):25,(0,1):25,(1,1):288}
    table('proposal_tests.tsv','start inherited_flow ABXY_flow end support delta_DB delta_DA delta_sum_X delta_sum_Y delta_sum_B flags_XY class',data,write)
    print('PASS 30 starts, 480 supports, 368 in range. Two ordered-operand change flags classify 25 X, 25 Y, 30 idle and 288 other supports.')
    return opts
def observation(opts,write):
    stats=[];details=[];collisions=[];parities=[]
    def test(label,read):
        groups=defaultdict(list);bad=Counter();nout=0
        for x,vs in opts.items():
            for f,y,d,kind,flags in vs:groups[x,read(y,d,flags)].append((f,y,d,kind,flags))
        for (x,key),g in groups.items():
            contrast={db(r[2]) for r in g}
            if len(contrast)>1:
                bad['cells']+=1;bad['records']+=len(g)
                if label=='A_and_all_floors':
                    parities.append((fmt(x),fmt(pair(g[0][1],'A')),fmt(floor(g[0][1])),fmt(sorted(contrast)),fmt(sorted({sums(v[1])[2]%2 for v in g})),len(g)))
            if len(g)>1:
                nout+=1
                if label=='X_and_Y':
                    assert len(g)==2 and {r[0] for r in g}=={(1,1,0,0),(0,0,1,1)}
                    collisions.append([fmt(x),fmt(g[0][1]),fmt(g[0][0]),fmt(g[1][0])])
            for f,y,d,k,flags in g:
                if k not in ('X','Y'):continue
                if len(contrast)>1:bad['single_diff']+=1
                if len(g)>1:bad[k]+=1
                if label in ('A','B','DB','flags','A_and_all_floors','A_floors_parityX','X_and_Y','B_and_X_balance','A_and_X'):
                    details.append([label,fmt(x),k,fmt(f),len(g)-1,len(contrast),'/'.join(fmt(v[0]) for v in g if v[0]!=f) or '-'])
        stats.append([label,len(groups),bad['cells'],bad['records'],bad['single_diff'],bad['X'],bad['Y'],nout])
    test('prefix_only',lambda y,d,c:())
    test('pair_sums',lambda y,d,c:sums(y))
    test('all_floors',lambda y,d,c:floor(y))
    test('DB',lambda y,d,c:db(d))
    for k in pairs:test(k,lambda y,d,c:pair(y,k))
    for i,j in combinations(pairs,2):test(i+'_and_'+j,lambda y,d,c:pair(y,i)+pair(y,j))
    test('flags',lambda y,d,c:c)
    test('A_and_all_floors',lambda y,d,c:pair(y,'A')+floor(y))
    test('A_floors_parityX',lambda y,d,c:pair(y,'A')+floor(y)+(sums(y)[2]%2,))
    test('A_and_X_sum',lambda y,d,c:pair(y,'A')+(sums(y)[2],))
    test('B_and_X_balance',lambda y,d,c:pair(y,'B')+(int(sums(d)[2]==0),))
    m={r[0]:r[1:] for r in stats}
    assert m['A'][2]>0 and m['A'][3]==45
    assert m['B'][2:6]==[0,0,20,25]
    assert m['flags'][4:6]==[0,0]
    assert m['A_and_all_floors'][2:4]==[197,45]
    assert m['A_floors_parityX'][2:6]==[0,0,0,0]
    assert m['X_and_Y'][0]==338 and len(collisions)==30
    assert m['B_and_X_balance'][4:6]==[0,0]
    table('reader_summary.tsv','view observations mixed_DB_groups records_in_mixed_groups mixed_singles_DB_ambiguous X_with_support_rival Y_with_support_rival repeated_groups',stats,write)
    table('mixed_rivals.tsv','view start candidate inherited_flow rivals distinct_DB_changes rival_flows',details,write)
    table('rounded_ambiguities.tsv','start proposed_A proposed_floors possible_DB_changes possible_X_parities records',parities,write)
    table('same_target.tsv','start target path1_flow path2_flow',collisions,write)
    print('PASS At fixed starts, B alone leaves 45 of 50 mixed singles with a support rival. Ordered A and all floors leave 197 records ambiguous in B contrast. X parity resolves all.')
def paths(opts,write):
    counts=Counter();rows=[]
    for x,vs in opts.items():
        for f,y,d,k,_ in vs:
            if k not in ('X','Y'):continue
            i,j=d.index(-1),d.index(1)
            path,=[p for p in permutations(range(4)) if p[0]==i and p[3]==j and all({a,b} in [set(z) for z in pairs.values()] for a,b in zip(p,p[1:]))]
            n=0
            for order in permutations(list(zip(path,path[1:]))):
                u=list(x);cuts=[]
                for a,b in order:
                    u[a]-=1;u[b]+=1;cuts.append(tuple(u))
                assert tuple(u)==y and all(sum(v)==sum(x) for v in cuts)
                good=all(map(fits,cuts));n+=good
                rows.append([fmt(x),k,fmt(y),fmt(slots[a]+'>'+slots[b] for a,b in order),fmt(cuts[0]),fmt(cuts[1]),int(good)])
            counts[n]+=1
    assert counts=={1:2,3:16,6:32} and sum(r[-1] for r in rows)==242
    table('reverse_detours.tsv','start mixed end proposed_order middle1 middle2 all_in_range',rows,write)
    print('PASS 242 of 300 orderings of complementary changes fit the bounds. All 50 direct endpoints can be matched if reverse edges are allowed. No path permission assumed.')
def identity(write):
    # Abstract checks only. True means this particular continuation carries the named identity chain.
    rows=[]
    for a,b,c,d in product((0,1),repeat=4):
        either=int((a or c) and (b or d)); joint=int((a and b) or (c and d));all_ok=int(a and b and c and d)
        assert all_ok<=joint<=either
        rows.append((a,b,c,d,either,joint,all_ok))
    assert sum(r[-3]-r[-2] for r in rows)==2
    table('joint_witness_logic.tsv','alpha_b0 alpha_b1 beta_b0 beta_b1 separate same_extension both_extensions',rows,write)
    actions=[]
    for word in product((0,1),repeat=2):
        path=[(0,1)]
        for x in word:path.append(path[-1][::-1] if x else path[-1])
        actions.append((*word,fmt(path[1]),fmt(path[2]),int(path[0]==path[2]),int(all(v==path[0] for v in path))))
    assert sum(r[-2]-r[-1] for r in actions)==1
    table('prefix_example.tsv','swap1 swap2 first end returns persistent',actions,write)
    print('PASS Abstract witness tests distinguish separate certificates, a common realization, universal preservation and prefix persistence.')
def check(write=False):
    charts(write);opts=comparisons(write);observation(opts,write);paths(opts,write);identity(write)
if __name__=='__main__':check('--write' in sys.argv)
