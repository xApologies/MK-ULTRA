"""ER195. Exact arithmetic for comparison models. No inferred native generator or coefficient."""
import csv,io,json,sys
from collections import Counter,defaultdict
from pathlib import Path
from itertools import product,permutations,combinations
P=Path(__file__).resolve().parent
def get(name):
    with (P/name).open(encoding="utf8") as f:return list(csv.DictReader(f,delimiter="\t"))
def table(name,cols,rows,write):
    f=io.StringIO()
    w=csv.writer(f,delimiter="\t",lineterminator="\n")
    w.writerow(cols.split());w.writerows(rows)
    b=f.getvalue().encode()
    if write:(P/name).write_bytes(b)
    else:assert b==(P/name).read_bytes()
def parse(s):return tuple(map(int,s.split(',')))
def fmt(x):return ','.join(map(str,x))
def diff(y,x):return tuple(a-b for a,b in zip(y,x))
edges={'A':(0,1),'B':(2,3),'X':(3,0),'Y':(2,1)}
slots=('s','t','b0','b1')
def pair(x):return tuple(x[i]+x[j] for i,j in edges.values())
def floor(x):return tuple(m//2 for m in pair(x))
def direct(x):return sum(x)//4
def rec(x,first=0):return sum(floor(x)[first:first+2])//2
def change(x,i,j,n=1):
    y=list(x);y[i]-=n;y[j]+=n
    return tuple(y)
def structure(write):
    c=json.loads((P/'records/contact.json').read_text())
    assert c['construction']['identifications']==['l_12 ~ r_11']
    def name(a,v):
        return 'q' if (a,v) in [('A',(0,1,0)),('B',(0,0,0))] else a+''.join(map(str,v))
    graph=defaultdict(set);fills=set()
    for seed in 'AB':
        for v in product(range(2),repeat=3):
            t=name(seed,v)
            if (c['input_'+seed]['matrix'][v[0]][v[1]]=='E') ^ bool(v[2]): fills.add(t)
            for k in range(3):
                w=list(v);w[k]^=1
                graph[t].add(name(seed,tuple(w)))
    assert len(graph)==15 and len(fills)==8 and sum(map(len,graph.values()))==48
    assert not any(graph[s]&fills for s in fills)
    assert 'q' not in fills
    reg=get('registration.tsv')
    names=('A000','A110','B010','B100')
    assert len(reg)==4
    for r,(e,(i,j)) in zip(reg,edges.items()):
        common=graph[names[i]]&graph[names[j]]
        assert (e,names[i],names[j],fmt(sorted(common)))==(r['row'],r['first'],r['second'],r['common_neighbors'])
        if e in 'XY':assert common=={'q'}
    def component(start,exclude):
        vs={start}
        while True:
            w=vs.union(*(graph[t] for t in vs))-exclude
            if vs==w:return vs
            vs=w
    assert len(component(names[0],set()))==15
    a,b=(component(names[i],{'q'}) for i in (0,2))
    assert len(a)==len(b)==7 and a.isdisjoint(b)
    assert not any(graph[v]&set(names) for v in names)
    print('PASS Contact with complementary product sides. Four roles have no mutual side edge. Removing q disconnects the two hosts.')
    # Abstract finite cut identity. Directions deliberately overcomplete. No extra native edge is inserted.
    rows=[]
    for n in (4,5):
        basis=list(permutations(range(n),2))
        for S in combinations(range(n),4):
            totals=Counter()
            for f in product(basis,repeat=2):
                x=(0,)*n
                flux=0
                for i,j in f:
                    x=change(x,i,j)
                    flux+=(j in S)-(i in S)
                    assert sum(x)==0 and sum(x[k] for k in S)==flux
                early=(f[0][0] in S)!=(f[0][1] in S)
                totals['all' if not early and flux==0 else 'end_only' if flux==0 else 'unbalanced_end']+=1
            rows.append((n,fmt(S),len(basis)**2,*[totals[k] for k in ('all','end_only','unbalanced_end')]))
    assert rows[0][2:]==(144,144,0,0) and all(r[2:]==(400,144,32,224) for r in rows[1:])
    table('cut_balance.tsv','n_vertices subset ordered_pairs zero_all zero_end_only nonzero_end',rows,write)
    print('PASS Flux across each four-site cut, including cancelling exchanges. 2,144 abstract pairs of directed incidence columns.')
def sectors(write):
    rows=[]
    for n in range(1,7):
        cnt=Counter()
        for offsets in product((-1,0,5),repeat=n):
            if not any(offsets):continue
            # -1 occurs at an ordinary boundary (5 choices), +5 at the seam (1), 0 at any label (6).
            count=5**offsets.count(-1)*6**offsets.count(0)
            cnt['all']+=count
            if not sum(offsets)%6:cnt['mod6']+=count
            if not sum(offsets):cnt['exact']+=count
        assert cnt['all']==6**n*(2**n-1)
        if n<6:assert cnt['mod6']==cnt['exact']==0
        else:assert cnt['mod6']==6**6 and cnt['exact']==6*5**5
        rows.append([n,cnt['all'],cnt['mod6'],cnt['exact']])
    table('sector_boundary.tsv','slots nonempty_predecessor_patterns mod6_preserved exact_preserved',rows,write)
    # Directly reproduce the n=4 case without using the counting formula.
    counts=Counter()
    for x in product(range(1,7),repeat=4):
        for bits in product((0,1),repeat=4):
            if not any(bits):continue
            y=tuple((u-b-1)%6+1 for u,b in zip(x,bits))
            counts[sum(y)-sum(x)]+=1
    assert sum(counts.values())==19440 and not any(d%6==0 for d in counts)
    table('four_slot_offsets.tsv','offset multiplicity',sorted(counts.items()),write)
    print('PASS No nontrivial sum-preserving local label change in 19,440 four-slot predecessor patterns. First possible at six slots.')
def inherited(write):
    starts=get('same_input.tsv')
    assert len({r['initial'] for r in starts})==len(starts)==30
    recorded={(r['initial'],r['row'],r['first_slot']):r for r in get('two_crossings.tsv')}
    assert len(recorded)==100
    contrasts=[];proposals=[];orders=[];ambig=[];slopes=Counter();tot=Counter();mid=Counter()
    for r in starts:
        x=parse(r['initial'])
        L=min(x[0],x[2]);d=x[1];k=(L+d)//2
        assert abs(x[0]-x[2])==1 and x[3]==d and (L+d)%2==0
        assert floor(x)==(k,)*4 and sum(x)==4*k+1
        assert floor(parse(r['J']))==floor(x)
        sign=1 if x[0]>x[2] else -1
        ok={}
        for e,i,j in [('X',0,3),('Y',1,2)]:
            if sign<0:i,j=j,i
            z=change(x,i,j)
            y=tuple((v-1)%6+1 for v in z)
            inbound=y==z
            exact=list(x);exact[j]=y[j];exact=tuple(exact)
            delta=sum(y)-sum(x)
            tot[delta]+=1
            proposals.append([fmt(x),e,slots[i],slots[j],int(inbound),fmt(y),delta,fmt(exact),sum(exact)-sum(x),fmt(pair(y)),fmt(floor(y))])
            if not inbound:
                assert r[e]=='-' and abs(delta)==6
                continue
            ok[e]=y
            assert y==parse(r[e]) and delta==0 and sum(exact)==sum(x)+1
            assert floor(y)==floor(x) and pair(y)==tuple(a+b for a,b in zip(pair(x),(-sign,sign,0,0)))
            assert direct(y)==rec(y)==rec(y,2)==k
            slopes[x[i]-1,x[j]]+=1
            for h in (i,j):
                u=list(x);u[h]=y[h];u=tuple(u)
                witness=recorded[fmt(x),e,slots[h]]
                assert parse(witness['intermediate'])==u and parse(witness['final'])==y
                assert int(witness['sum_defect'])==sum(u)-sum(x)==(-1 if h==i else 1)
                assert direct(u)==rec(u)==k and floor(u)[:2]==(k,k)
                a=2 if e=='X' else 3
                assert floor(u)[5-a]==k
                dif=floor(u)[a]-k
                mid[dif]+=1
                orders.append([fmt(x),e,slots[h],fmt(u),sum(u)-sum(x),fmt(floor(u)),dif,direct(u),rec(u)])
        assert ''.join(sorted(ok))==r['mixed_fit']
        if len(ok)==2:
            X,Y=ok['X'],ok['Y']
            assert X!=Y and pair(X)==pair(Y)
            assert diff(X,Y)==(-sign,sign,-sign,sign)
            contrast=lambda u:u[2]-u[3]
            dx,dy=contrast(X)-contrast(x),contrast(Y)-contrast(x)
            assert (dx,dy)==(-sign,sign)
            tieA,tieB=(sorted(X[j:j+2])==sorted(Y[j:j+2]) for j in [0,2])
            assert tieA==(x[0]==x[1]) and tieB==(x[2]==x[3])
            contrasts.append([fmt(x),sign,dx,dy,int(tieA),int(tieB)])
            ambig.append([fmt(x),fmt(X),fmt(Y),fmt(pair(X)),fmt(floor(X)),fmt(diff(X,Y))])
    assert len(ambig)==20 and len(proposals)==60 and len(orders)==100
    assert tot=={0:50,6:6,-6:4} and mid=={0:50,1:26,-1:24}
    assert slopes=={(i,j):2 for i,j in product(range(1,6),repeat=2)}
    assert Counter((r[4],r[5]) for r in contrasts)=={(0,0):12,(0,1):4,(1,0):4}
    table('ordered_contrast.tsv','start direction X_change_B_difference Y_change_B_difference unordered_A_tied unordered_B_tied',contrasts,write)
    print('PASS Opposite signed B changes on all 20 common starts. Unordered B pairs coincide on four of those starts.')
    table('mixed_proposals.tsv','start row donor receiver named cyclic_end end_defect at_tie tie_defect end_sums end_floors',proposals,write)
    table('intermediates.tsv','start row first middle defect row_floors acted_floor_change direct_floor seed_recursive',orders,write)
    table('ambiguous_sums.tsv','start X_end Y_end equal_sums equal_floors X_minus_Y',ambig,write)
    table('difference_pairs.tsv','donor_gap receiver_gap count',[(i,j,v) for (i,j),v in sorted(slopes.items())],write)
    print('PASS 50 named joint comparisons, tie defect +1 in every case. Ten cyclic extrapolations change the endpoint sum. All 25 directed gap pairs occur twice.')
    print('PASS All four floors agree at 50 endpoints and 50 of 100 serial intermediates. Seed floors hide all 100 intermediate defects. All 20 common starts have ambiguous exact row sums.')
def cube(write):
    labels=defaultdict(list); groups=Counter(); rows=[]
    for e in 'XY':
        for i,j in permutations(edges[e]):
            count=Counter()
            for x in product(range(1,7),repeat=4):
                if (e,i)==('X',3):
                    labels[pair(x)].append(x)
                    k=floor(x)[0]
                    if floor(x)==(k,)*4 and sum(x)==4*k+1:groups[k]+=1
                if x[i]==1 or x[j]==6:continue
                y=change(x,i,j)
                assert direct(y)==direct(x) and rec(x,2)==rec(y,2)
                count[rec(y)-rec(x)]+=1
            assert count=={-1:112,0:676,1:112}
            rows.append((e,slots[i],slots[j],sum(count.values()),count[-1],count[0],count[1]))
    for obs,xs in labels.items():
        for x in xs:
            u=diff(x,xs[0]);assert u==(u[0],-u[0],u[0],-u[0])
        for i in range(4):assert len({x[i] for x in xs})==len(xs)
    assert groups=={1:4,2:12,3:20,4:16,5:8}
    table('recursive_cube.tsv','row donor receiver proposals seed_recursive_down unchanged up',rows,write)
    table('sum_fibers.tsv','size number',sorted(Counter(map(len,labels.values())).items()),write)
    print('PASS All 1,296 assignments. Exact pair sums plus any one addressed value determine the four levels. A/B recursive read changes on 896 of 3,600 transfers.')
def check(write=False):
    structure(write);sectors(write);inherited(write);cube(write)
if __name__=='__main__':check('--write' in sys.argv)
