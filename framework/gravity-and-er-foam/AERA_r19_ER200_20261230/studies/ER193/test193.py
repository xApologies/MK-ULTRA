"""ER193 exact finite comparisons. Run via verify.py, with assertions enabled."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
import csv,io,sys
base=Path(__file__).resolve().parent
def load(name):
    with (base/name).open(encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(name,h,rows,write):
    text=io.StringIO()
    out=csv.writer(text,delimiter='\t',lineterminator='\n')
    out.writerow(h.split());out.writerows(rows)
    payload=text.getvalue().encode()
    if write:(base/name).write_bytes(payload)
    else:assert (base/name).read_bytes()==payload
def fmt(x):return ','.join(map(str,x))
def parse(x):return tuple(map(int,x.split(',')))
rows={'A':(0,1),'Y':(2,1),'B':(2,3),'X':(3,0)}
def pairs(x):return tuple((x[i],x[j]) for i,j in rows.values())
def distance(a,b):
    return sum(min(abs(i-j),6-abs(i-j)) for i,j in zip(a,b))
def census(write):
    starts={parse(r['initial']):parse(r['final']) for r in load('corners.tsv') if r['balance_holds']=='1'}
    assert len(starts)==30
    legacy=load('relay_traces.tsv')
    assert len(legacy)==120
    arrived={(r['start'],r['first_cut'],r['end'],r['connector'],r['first'],int(r['named'])) for r in legacy}
    seen=set();records=[];cnt=Counter();sets=defaultdict(set);aliases=[]
    for x,z in sorted(starts.items()):
        H,L=(0,2) if x[0]>x[2] else (2,0)
        m,n=1,3
        edges=((H,m),(m,L),(H,n),(n,L))
        assert x[H]==x[L]+1 and x[m]==x[n] and z==(x[2],x[1],x[0],x[3])
        alt=defaultdict(list)
        for flow in product(range(2),repeat=4):
            a,b,c,d=flow
            y=list(x)
            for (i,j),v in zip(edges,flow):y[i]-=v;y[j]+=v
            y=tuple(y)
            assert min(y)>=0 and max(y)<=7 and sum(x)==sum(y)
            named=min(y)>0 and max(y)<7
            h,u,l,v=(y[i]-x[i] for i in (H,m,L,n))
            assert (h,u,l,v)==(-a-c,a-b,b+d,c-d)
            assert (a,a-u,-h-a,l-a+u)==flow
            cuts=(-h-u,u+l)
            assert cuts==(b+c,a+d)
            match=cuts==(1,1)
            target=y==z
            assert (match and u==0)==target
            if match:
                assert (h,u,l,v)==(-1-u,u,1-u,u)
            assert target==(flow in ((1,1,0,0),(0,0,1,1)))
            changed=tuple(int(p!=q) for p,q in zip(pairs(x),pairs(y)))
            if named:
                lengths=[distance(p,q) for p,q in zip(pairs(x),pairs(y))]
                seed=max(lengths[0],lengths[2])<=1
                every=max(lengths)<=1
            else:lengths=['-']*4;seed=every=None
            kind='other'
            if sum(flow)==0:kind='idle'
            elif sum(flow)==1:
                idx=flow.index(1);i,j=edges[idx]
                r=next(k for k,ij in rows.items() if set(ij)=={i,j})
                kind='single_'+r
                assert sum(changed)==3
                other=idx//2
                assert all(changed[k] for k in ([0,1] if not other else [2,3]))
                assert not match
                seen.add((fmt(x),fmt(y),fmt(z),('t','b1')[other],('in','out')[idx%2],int(named)))
                if named:
                    assert seed==(r in ('X','Y')) and not every
                    assert sorted(lengths)==[0,1,1,2]
            elif target:
                kind='pair_t' if a else 'pair_b1'
                assert all(changed) and lengths==[1]*4 and seed and every
                alt[(pairs(y),changed)].append(kind)
            elif match:kind='both_in' if u==1 else 'both_out'
            if named:
                assert seed==(kind in ('idle','single_X','single_Y','pair_t','pair_b1'))
                assert every==(kind in ('idle','pair_t','pair_b1'))
            for k,test in [('grid',True),('named',named),('cut',match),('cut_named',named and match),('target',target),('seed',seed),('every',every)]:
                if test:cnt[k,kind]+=1
            recs=[fmt(x),fmt(y),'s' if H==0 else 'b0',fmt(flow),kind,int(named),fmt(changed),*cuts,u,int(match),int(target),*lengths,*[int(w) if w!=None else '-' for w in (seed,every)]]
            records.append(recs)
            for q,p in enumerate(pairs(y)):
                if target:sets[x,q,p].add('target')
                elif sum(flow)==1:sets[x,q,p].add('single')
        assert len(alt)==1
        (yp,cover),=alt
        assert set(alt[yp,cover])=={'pair_t','pair_b1'}
        aliases.append([fmt(x),fmt(z),*map(fmt,yp),fmt(cover),'1,1,0,0','0,0,1,1'])
    assert sum(v=={'target','single'} for v in sets.values())==120
    assert seen==arrived
    ph=('grid','named','cut','cut_named','target','seed','every')
    categories=('idle','single_A','single_Y','single_B','single_X','pair_t','pair_b1','both_in','both_out','other')
    totals=[[k,*[cnt[k,cat] for cat in categories],sum(cnt[k,cat] for cat in categories)] for k in ph]
    assert [row[-1] for row in totals]==[480,368,120,100,60,140,90]
    assert totals[1][2:6]==[25]*4 and totals[3][6:10]==[30,30,20,20]
    table('supports.tsv','initial final H flow kind named refreshed cut_Hm cut_mL drift_m cuts_match target dist_A dist_Y dist_B dist_X seed_test all_rows_test',records,write)
    table('totals.tsv','test '+' '.join(categories)+' total',totals,write)
    table('indistinguishable_routes.tsv','initial final A Y B X refreshed via_t via_b1',aliases,write)
    print('PASS 30 starts, 480 forward supports, 368 in the named range. All 120 ER192 first legs matched, 100 named.')
    print('PASS One row cannot reject every single in the full grid. All 30 target pairs agree on every ordered row and every compulsory refresh flag.')
    print('PASS Boundary tests, then target with no connector drift. 120 and 60 supports respectively. Projection tests on named cases only, 140 then 90 survivors.')
def family(write):
    census=[]
    for k in range(1,8):
        f=Counter()
        for a,b,c,d in product(range(k+1),repeat=4):
            if b+c!=k or a+d!=k:continue
            r=a-b
            assert r==c-d and -a-c==-k-r and b+d==k-r
            f[r]+=1
        assert sum(f.values())==(k+1)**2
        for r in range(-k,k+1):
            assert f[r]==k+1-abs(r)
            census.append([k,r,f[r]])
    table('cut_families.tsv','amount drift multiplicity_before_bounds',census,write)
    # Each variable is a formal contribution. Only signs and zero matter here.
    for p,q in product((-1,0,1),repeat=2):
        assert (abs(p)+abs(q)>abs(p+q))==(p*q<0)
    # Algebraic cross-multiplication using sparse formal polynomials.
    # Verify the weighted split on the positive branch without sampling weights.
    # Variables A,B,C,D on the 4 edges, and V for the common potential drop.
    from collections import Counter as Terms
    def P(s):return Terms([''.join(sorted(s))])
    def mul(f,g):
        r=Terms()
        for x,c in f.items():
            for y,d in g.items():r[''.join(sorted(x+y))]+=c*d
        return r
    left=mul(P('AB'),P('C')+P('D'))
    right=mul(P('CD'),P('A')+P('B'))
    # Flow numerators at a common denominator (A+B)(C+D).
    x,y=mul(P('V'),left),mul(P('V'),right)
    assert mul(x,right)==mul(y,left)
    assert mul(x,P('A')+P('B'))==mul(P('ABV'),mul(P('A')+P('B'),P('C')+P('D')))
    assert mul(y,P('C')+P('D'))==mul(P('CDV'),mul(P('A')+P('B'),P('C')+P('D')))
    assert mul(x,left+right)==mul(x+y,left) and mul(y,left+right)==mul(x+y,right)
    print('PASS 63 cut and drift counts on inherited grid amounts before slot bounds. Two-term signs and exact positive-support flow identities checked.')
def gradient_signs(write):
    # Ordinal ranks cover all weak orders, with no assumed numerical weights.
    edges=((0,1),(1,2),(0,3),(3,2)) # H,m,L,n
    orders=[v for v in product(range(4),repeat=4) if set(v)==set(range(max(v)+1))]
    assert len(orders)==75
    audit=[]
    for mask in product(range(2),repeat=4):
        signs=set()
        for v in orders:
            f=tuple(int(on)*((v[i]>v[j])-(v[i]<v[j])) for on,(i,j) in zip(mask,edges))
            signs.add(f)
        solos=[int(tuple(int(i==j) for i in range(4)) in signs) for j in range(4)]
        assert solos==[int(on and sum(mask)<4) for on in mask]
        p=int((1,1,0,0) in signs)
        q=int((0,0,1,1) in signs)
        assert p==int(mask[:2]==(1,1) and mask[2:]!=(1,1))
        assert q==int(mask[2:]==(1,1) and mask[:2]!=(1,1))
        if p:assert solos[:2]==[1,1]
        if q:assert solos[2:]==[1,1]
        both=int((1,1,1,1) in signs)
        assert both==int(all(mask))
        audit.append([fmt(mask),len(signs),*solos,p,q,both])
    table('gradient_signs.tsv','positive_edges distinct_sign_patterns only_a only_b only_c only_d only_ab only_cd all_forward',audit,write)
    print('PASS 16 positive-edge supports × 75 weak orders. Signs only. A full square permits neither a lone nonzero edge nor a single exclusive directed two-edge route.')
def check(write=False):
    census(write);family(write);gradient_signs(write)
if __name__=='__main__':check('--write' in sys.argv)
