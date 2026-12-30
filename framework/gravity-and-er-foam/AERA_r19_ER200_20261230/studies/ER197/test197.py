"""ER197. Exact checks, using only the Python standard library.

All finite families refer to the ER196 controls. A subfamily here is a mathematical
test of information loss, never a proposed Genesis filter or assignment of permission.
"""
from collections import Counter,defaultdict
from itertools import product, permutations
from inherited import charts, comparisons, fmt, parse, get, table, delta, floor

def upper(y,k):
    return tuple(y[j] for j in {'A':(0,1),'B':(2,3),'X':(0,3),'Y':(2,1)}[k])
def trip(y):
    return tuple(upper(y,k) for k in 'AXY')
def direction(start):
    assert start[0]!=start[2]
    return 1 if start[0]>start[2] else -1
def effect(f):
    p,r,x,y=f
    return -p-x,p-y,r+y,x-r
def targets(start,fs):
    return [tuple(s+direction(start)*z for s,z in zip(start,effect(f))) for f in fs]

def aligned(groups,write):
    report=[]; views=defaultdict(set); coarse=defaultdict(set); flags_only=defaultdict(set)
    for s,arrows in groups.items():
        for f,t in arrows.items():
            ds,dt,dc,dd=delta(s,t)
            assert sum(s)==sum(t) and effect(f)==tuple(direction(s)*a for a in delta(s,t))
            k=ds+dd
            assert k==-dc-dt==-direction(s)*(f[0]+f[1])
            assert upper(delta(s,t),'X')==(ds,k-ds)
            assert upper(delta(s,t),'Y')==(-k-dt,dt)
            flags=tuple(int(upper(s,j)!=upper(t,j)) for j in 'XY')
            bits=tuple(int(i!=0) for i in (ds,dt,k))
            assert flags==(bits[0]|bits[2],bits[1]|bits[2])
            report.append((fmt(s),fmt(f),fmt(t),fmt(bits),fmt(flags),k,fmt((ds,k-ds)),fmt((-k-dt,dt))))
            views[s,t[:2]].add((flags,k,t))
            flags_only[bits].add(flags)
            coarse[s,floor(t)].add(flags)
    assert len(flags_only)==8 and all(len(q)==1 for q in flags_only.values())
    table('aligned.tsv','start ABXY target s_t_sum_changed flags_XY signed_X_sum_change ordered_X_delta ordered_Y_delta',report,write)
    rows=[]
    for (s,a),g in sorted(views.items()):
        flags={i[0] for i in g}; values={i[1] for i in g}
        assert len(values)==len(g)
        assert all(len({i[0] for i in g if bool(i[1])==v})<=1 for v in (False,True))
        rows.append([fmt(s),fmt(a),len(flags),len(values),fmt(sorted(values)),len({bool(i[1]) for i in g})])
    assert len(views)==177 and Counter(q[2] for q in rows)=={1:107,2:70}
    assert Counter(q[3] for q in rows)=={1:32,2:129,3:16}
    assert {z[1] for z in views[(2,3,1,3),(1,3)]}=={0,-1,-2}
    table('A_classes.tsv','start proposed_A flag_pairs signed_values k_list sum_change_bits',rows,write)
    print('PASS All 368 same-proposal comparisons. Of 177 A classes, 70 hide different flags and 16 require three signed values. All eight Boolean inputs occur.')
    print('PASS Rounded means give',len(coarse),'classes, of which',sum(len(v)>1 for v in coarse.values()),'mix change flags.')
    # The read quotient on an available subset can differ from restricting by whole classes.
    quotient=[]
    for s,arrows in groups.items():
        ts=set(arrows.values())
        classes={floor(t) for t in ts}
        assert set(floor(t) for t in ts)==classes
        # Every possible target subset, including the empty one.
        order=sorted(ts)
        keys=[1<<sorted(classes).index(floor(t)) for t in order]
        masks=[0]
        for key in keys:masks.extend([v|key for v in masks])
        n=(1<<len(ts))-1; sat=sum((v&masks[n^i])==0 for i,v in enumerate(masks))
        assert sat==2**len(classes)
        quotient.append([fmt(s),len(ts),len(classes),n+1,sat,n+1-sat])
    table('quotient.tsv','start distinct_targets coarse_classes subsets saturated split_a_class',quotient,write)
    print('PASS Whole-class filtering criterion checked across',sum(z[3] for z in quotient),'target subsets at fixed starts,',sum(z[4] for z in quotient),'saturated.')
def join(g):
    if not g:return set(),set(),set()
    A,X,Y=[{upper(t,k) for t in g} for k in 'AXY']
    raw={(a,b,c,d) for (a,d),(c,b) in product(X,Y)}
    conserved={t for t in raw if sum(t)==sum(next(iter(g)))}
    return raw,conserved,{t for t in conserved if t[:2] in A}
def solve(s,t,allowed):
    if sum(s)!=sum(t):return set()
    a,b,c,d=[direction(s)*i for i in delta(s,t)]
    P,R,X,Y=allowed
    I=[(min(P),max(P)),(-a-max(X),-a-min(X)),(b+min(Y),b+max(Y)),(c+b-max(R),c+b-min(R))]
    return {(p,c+b-p,-a-p,p-b) for p in range(max(i[0] for i in I),min(i[1] for i in I)+1)}
def reconstruct(groups,write):
    j=[]; tests=[]; pairs=[]
    for s,h in groups.items():
        g=set(h.values())
        raw,c,ax=join(g)
        assert ax==g
        assert {t for t in c if t[2:] in {w[2:] for w in g}}==g
        j.append((fmt(s),len(h),len(raw),len(c),len(ax),len(c-g),len(h)-len(g)))
        for t in sorted(raw):
            pairs.append([fmt(s),fmt(t),int(t in c),int(t in ax),sum(t==w for w in h.values())])
        for choices in product(((0,),(1,),(0,1)),repeat=4):
            by=defaultdict(set)
            for f in product(*choices):
                if f in h:by[h[f]].add(f)
            raw,c,ax=join(set(by))
            assert ax==set(by)
            for t,expected in by.items():assert solve(s,t,choices)==expected
            tests.append((fmt(s),''.join('*' if len(q)>1 else str(q[0]) for q in choices),len(raw),len(c),len(ax),sum(map(len,by.values()))))
    assert [sum(z[i] for z in j) for i in range(1,7)]==[368,1076,370,338,32,30]
    table('joins.tsv','start descriptions all_pairs conserved plus_A spurious_after_total repeated_descriptions',j,write)
    table('pairings.tsv','start possible_target conserved plus_A support_count',pairs,write)
    table('intervals.tsv','start allowed_ABXY all_pairs conserved plus_A supports',tests,write)
    print('PASS Unfiltered chart combinations 1076, conserved 370, plus A 338, with 30 repeated endpoints. All 2430 independent edge-domain cases reconstruct exactly, including',sum(t[-1]==0 for t in tests),'empty.')
def parity(groups,write):
    rows=[];counts=Counter()
    def compare(s,h,axes,project,held=0):
        candidates=[f for f in product((0,1),repeat=4) if all(f[i]==held for i in range(4) if i not in axes)]
        if not all(f in h for f in candidates):return
        key=''.join('ABXY'[i] for i in axes)
        k=key if len(axes)==4 else key+'_'+str(held)
        counts[k]+=1
        families=[[h[f] for f in candidates if sum(f[i] for i in axes)%2==par] for par in (0,1)]
        assert set(families[0]).isdisjoint(families[1])
        for q in project:
            assert Counter(upper(t,q) for t in families[0])==Counter(upper(t,q) for t in families[1])
        distinct=tuple(len(set(g)) for g in families)
        assert distinct=={2:(2,2),3:(4,4),4:(7,8)}[len(axes)]
        for i,g in enumerate(families):
            flags=Counter(tuple(int(upper(s,u)!=upper(t,u)) for u in 'XY') for t in g)
            if held==0:assert flags[1,0]==flags[0,1]==i and flags[0,0]==1-i
            rows.append((fmt(s),k,project,'odd' if i else 'even',len(g),len(set(g)),flags[0,0],flags[1,0],flags[0,1],flags[1,1],'/'.join(fmt(t) for t in g)))
    for s,h in groups.items():
        compare(s,h,[2,3],'XY')
        for held in (0,1):compare(s,h,[1,2,3],'AXY',held)
        compare(s,h,[0,1,2,3],'ABXY')
    print('PASS Matching marginal multisets with disjoint joint target sets, by varied edges and fixed A if applicable.',dict(counts))
    assert counts['XY_0']==20 and counts['ABXY']==12
    table('coupled.tsv','start varied_edges_fixed_A projections family rows distinct_endpoints idle X_only Y_only both endpoint_list',rows,write)
def marks(write):
    roles=('s','t','b0','b1')
    edges=[frozenset(t) for t in (roles[:2],roles[2:],('s','b1'),('t','b0'))]
    rows=[]
    for z in permutations(roles):
        m=dict(zip(roles,z))
        mapped=[frozenset(m[i] for i in t) for t in edges]
        coarse=mapped[:2]==edges[:2] and set(mapped[2:])==set(edges[2:])
        fine=coarse and z[:2]==roles[:2]
        rows.append([fmt(z),int(coarse),int(fine),int(z[2:]==roles[2:])])
        if fine:assert z==roles
    assert sum(r[1] for r in rows)==2 and sum(r[2] for r in rows)==1
    table('address_maps.tsv','images_s_t_b0_b1 preserves_hosts_and_mixed_set also_preserves_A_order B_roles_fixed',rows,write)
    # Abstract two-label test only. No stage here instantiates a P1 witness.
    original=('i','j'); records=[]; choices=list(permutations(('i','j','k'),2))
    for chain in product(choices,repeat=3):
        end=chain[-1]==original
        same=all(w==original for w in chain)
        unordered=all(set(w)==set(original) for w in chain)
        w0,w1=[all(w[i]==original[i] for w in chain) for i in (0,1)]
        assert same==(w0 and w1)
        records.append(['/'.join(''.join(w) for w in chain),int(end),int(unordered),int(w0),int(w1),int(same)])
    assert [sum(r[i] for r in records) for i in (1,2,5)]==[36,8,1]
    table('identity_controls.tsv','transport_reread_closure ends_ordered each_unordered resident0_all resident1_all both_all',records,write)
    print('PASS Ordered A leaves one incidence permutation, unordered A two. In 216 purely logical traces, 36 restore both names at the end and one keeps both ordered labels throughout.')
def census(write):
    # Ordered pair marginal histograms, one occurrence per binary support.
    # Use an interior start and compare before the endpoint quotient.
    s=(2,2,3,2)
    fs=list(product((0,1),repeat=4))
    ts=targets(s,fs)
    assert all(1<=min(t) and max(t)<=6 for t in ts)
    assert len(set(ts))==15 and ts[6]==ts[9]
    ux_mask=sum(1<<i for i,t in enumerate(ts) if upper(s,'X')==upper(t,'X'))
    uy_mask=sum(1<<i for i,t in enumerate(ts) if upper(s,'Y')==upper(t,'Y'))
    def spectrum(w,i):
        return (w>>i)&1
    rows=[]
    for chartset in ('XY','AXY','ABXY'):
        probes=[sum(1<<i for i,t in enumerate(ts) if upper(t,k)==o) for k in chartset for o in sorted({upper(t,k) for t in ts})]
        groups=defaultdict(list)
        for w in range(1<<16):
            key=bytes((w&p).bit_count() for p in probes)
            groups[key].append(w)
        pure_ambiguous=0; endpoints_ambiguous=0
        for group in groups.values():
            if len(group)==1:continue
            pure_ambiguous+=len({w&6 for w in group})>1
            # Count unchanged projections independently, no cross-reference to the opposite projection.
            counts=[]
            for w in group:
                ux=(w&ux_mask).bit_count()
                uy=(w&uy_mask).bit_count()
                idle=w&1
                assert uy-idle==spectrum(w,2) and ux-idle==spectrum(w,1)
                counts.append((ux,uy))
            assert len(set(counts))==1
            # Merge two descriptions for the same target, ignoring multiplicity here.
            endpoints_ambiguous+=len({(w&~576)|((bool(w&576))<<6) for w in group})>1
            if chartset=='AXY':assert len({w&(1+64+512) for w in group})==len(group)
            if chartset=='ABXY':assert len({w&64 for w in group})==len(group)
        rows.append([chartset,1<<16,len(groups),max(map(len,groups.values())),pure_ambiguous,endpoints_ambiguous])
    assert rows[1][2:5]==[48641,6,255] and rows[2][2:5]==[49151,2,1]
    print('PASS All binary support subsets per projection scheme. Each row lists charts, subsets, observations, largest class, ambiguous pure membership and ambiguous endpoint-set counts.',rows)
    table('mask_census.tsv','charts subsets observations maximum_group_size mixed_isolated_membership mixed_endpoint_sets',rows,write)

def check(write=False):
    charts(False); comparisons(False)
    groups=defaultdict(dict)
    for r in get('proposal_tests.tsv'):
        s,f,t=map(parse,[r['start'],r['ABXY_flow'],r['end']])
        assert f not in groups[s]
        groups[s][f]=t
    for s,h in groups.items():
        assert h=={f:t for f,t in zip(product((0,1),repeat=4),targets(s,product((0,1),repeat=4))) if 1<=min(t) and max(t)<=6}
    aligned(groups,write);reconstruct(groups,write);parity(groups,write);marks(write);census(write)
if __name__=='__main__':check()
