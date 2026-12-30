"""ER198 source-conditional effect, word, and witness tests. No permission or weight is assigned."""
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
    stats=[];pairs=[]
    for label,obs in by.items():
        counts=[len(obs),0,0,0,0,0,0]
        for (s,key),vs in obs.items():
            kk={z[1] for z in vs}
            counts[1]+=len(kk)>1
            if len(kk)>1:counts[2]+=len(vs)
            counts[3]+=len({z[2] for z in vs})>1
            counts[4]+=len({z[3] for z in vs})>1
            counts[5]+=len({z[0] for z in vs})>1
            counts[6]=max(counts[6],len(kk))
            if label=='AXY_amounts':
                assert len(kk)==len({z[0][1] for z in vs})
                pairs.append((fmt(s),fmt(key),fmt(sorted(kk)),len(kk),len({z[3] for z in vs}),'/'.join(fmt(z[0]) for z in vs)))
        stats.append([label,*counts])
    z={k:counts for k,*counts in stats}
    assert z['AXY_amounts'][:5]==[207,161,322,161,70]
    assert z['A_and_signed_total']==z['complete_effect']==[338,0,0,0,0,30,1]
    assert z['ordered_A'][0]==177 and z['A_and_parity'][1]==16
    table('readers.tsv','input views ambiguous_k rows_with_ambiguous_k ambiguous_endpoint ambiguous_flags ambiguous_support max_k_choices',stats,write)
    table('local_views.tsv','start signed_AXY possible_k count_k count_flag_pairs signed_ABXY_records',pairs,write)
    print('PASS 368 inherited descriptions. Local A,X,Y edge amounts leave 161 of 207 views ambiguous for k. A plus signed total recovers 338 endpoints. 30 views still have two supports.')
    print('PASS Resident-label changes in slot order b0,b1',dict(labels))
    assert sum(1 for s,t,f,v,d,fl in rows if f[2] or f[3])==268
    # Exhaust all pairs of supports with the same start. Verify kernel and effect test.
    n=0
    for u,grp in groupby(sorted(rows),key=lambda z:z[0]):
        for x,y in combinations(grp,2):
            df=delta(x[3],y[3])
            assert (effect(x[4])==effect(y[4]))==(mult(df[0],(1,-1,-1,1))==df)==(x[1]==y[1])
            n+=1
    print('PASS Flow differences and effect kernel for',n,'within-start comparisons.')
def grid(write):
    # Use integers for the numerators of the original White grid with denominator 7.
    report=[];active=set()
    for i,(donor,receiver) in enumerate(((0,1),(3,2),(0,3),(1,2))):
        for sign in (1,-1):
            fr,to=(donor,receiver) if sign>0 else (receiver,donor)
            q=defaultdict(set);n=0
            for s in product(range(8),repeat=4):
                for m in range(1,1+min(s[fr],7-s[to])):
                    n+=1;active.add(s)
                    d=mult(sign*m,units[i])
                    t=add(s,d)
                    assert min(t)>=0 and max(t)<=7 and sum(t)==sum(s) and s[fr]+s[to]==t[fr]+t[to]
                    a,b,k=effect(d)
                    assert d[2]-d[0]==sign*m==-k-a-b
                    assert add(t,mult(-1,d))==s and min(t[to],7-t[fr])>=m
                    q[s,t[:2]].add(k)
            z=[v for v in q.values() if len(v)>1]
            report.append((edges[i],sign,n,len(q),len(z),sum(map(len,z)),max(map(len,q.values()))))
    assert len(active)==4094
    assert [sum(a[i] for a in report) for i in (2,4,5)]==[71680,4608,16256]
    assert {r[0] for r in report if r[4]}=={'B'}
    table('R17_grid.tsv','edge sign transitions views ambiguous_views ambiguous_transitions max_k_choices',report,write)
    print('PASS R17 square, 4096 states, 4094 active, 71680 nonzero transfers. With start, directed edge and A given, 4608 B views hide multiple amounts across 16256 transfers.')
def paths(rows,write):
    words=[];views=defaultdict(lambda:defaultdict(list));n=0;fit=0;sample=set()
    for s,t,f,v,d,flags in rows:
        sign=1 if s[0]>s[2] else -1
        for w in permutations(i for i,z in enumerate(f) if z):
            n+=1;a=s;trace=[s[:2]];stages=[fmt(s)];ok=True
            D=(0,0,0)
            for i in w:
                step=mult(sign,units[i]);a=add(a,step)
                D=add(D,effect(step))
                assert D==effect(delta(s,a))
                trace.append(a[:2]);stages.append(fmt(a))
                ok=ok and min(a)>=1 and max(a)<=6
            assert a==t and D==effect(d)
            k=D[-1]
            assert k==-sign*len(w)-D[0]-D[1]
            word=''.join(edges[j] for j in w) or '-'
            words.append((fmt(s),fmt(f),word,len(w),k,int(ok),'/'.join(stages)))
            if not ok:continue
            fit+=1;sample.add((s,f))
            signature={mult(sign,z)[:2]:i for i,z in enumerate(units)}
            assert len(signature)==4 and tuple(signature[delta(y,z)] for y,z in zip(trace,trace[1:]))==w
            compact=tuple(key for key,_ in groupby(trace))
            for nm,view in [('A_prefixes',tuple(trace)),('A_suppress_repeats',compact),('A_suppress_repeats_and_n',(compact,len(w))),('A_endpoint_and_n',(t[:2],len(w)))]:
                views[nm][s,view].append((word,k))
    assert (n,fit,len(sample))==(1322,1146,368)
    table('word_tests.tsv','start ABXY_support word n k within_bounds prefix_states',words,write)
    info=[]
    for name,g in views.items():
        bad=[v for v in g.values() if len({i[1] for i in v})>1]
        info.append([name,len(g),len(bad),sum(len(v) for v in bad),sum(len(v)>1 for v in g.values())])
    assert info[0][1:]==[1146,0,0,0] and info[1][1:]==[365,279,1047,289] and info[2][1:]==[644,0,0,252]
    table('word_views.tsv','observation views k_ambiguous_views k_ambiguous_words order_or_word_ambiguous_views',info,write)
    print('PASS All 1322 serial permutations, including empty words. 1146 stay in range. Every indexed A trace recovers the unit word. Erasing repeats loses k in 279 views.')
def closure(write):
    # One unit of correction in either direction is a finite logical control only.
    report=[]
    for c in product((-1,0,1),repeat=4):
        bias=effect(c)
        same=bias==(0,0,0)
        assert same==(c[0]==c[1]==c[3]==0)
        if sum(c)==0:assert same==(not any(c))
        report.append([fmt(c),fmt(bias),int(sum(c)==0),int(same),int(c[2]==c[3])])
    table('closure_bias.tsv','correction effect_bias conserves_total same_effect same_B_contrast',report,write)
    # Determine whether one path of paired witnesses exists through four ordered stages.
    # These finite interface choices are abstract and are not assigned to Genesis.
    transition=[(0,0),(0,1),(1,0),(1,1)]
    runs=[]
    for masks in product(range(16),repeat=3):
        relations=[{p for j,p in enumerate(transition) if (m>>j)&1} for m in masks]
        reach={0}
        for e in relations:reach={b for a,b in e if a in reach}
        trails=[(0,*v) for v in product((0,1),repeat=3)]
        valid=[u for u in trails if all((u[j],u[j+1]) in relations[j] for j in range(3))]
        assert reach=={v[-1] for v in valid}
        runs.append([fmt(masks),int(all(relations)),int(bool(reach)),len(valid)])
    assert len(runs)==4096 and sum(r[1] for r in runs)==3375
    table('witness_interfaces.tsv','segment_masks nonempty_each complete_chain number_of_chains',runs,write)
    print('PASS Closure bias for 81 symbolic sign controls and 4096 abstract interface triples.',sum(r[1]-r[2] for r in runs),'with three nonempty segments and no chain from the original pair.')
def check(write=False):
    charts(False);comparisons(False)
    rows=data()
    candidates(rows,write);grid(write);paths(rows,write);closure(write)
if __name__=='__main__':check()
