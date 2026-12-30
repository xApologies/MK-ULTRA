"""Integer controls for ER192. No P1 permissions assigned."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import permutations,product
import json,sys,csv,io
here=Path(__file__).resolve().parent
def data(f):return list(csv.DictReader((here/f).open(encoding='utf8'),delimiter='\t'))
def save(f,labels,rows,write):
    stream=io.StringIO()
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow(labels.split());w.writerows(rows)
    b=stream.getvalue().encode()
    if write:(here/f).write_bytes(b)
    else:assert (here/f).read_bytes()==b
def fmt(x):return ','.join(map(str,x))
def step(x,i,j,k=1):
    assert x[i]>=k and x[j]+k<=7 and k>0 and (j-i)%4 in (1,3)
    y=list(x);y[i]-=k;y[j]+=k
    assert sum(x)==sum(y)
    return tuple(y)
def replay(write):
    counts=Counter();cases=[]
    for x in product(range(8),repeat=4):
        for i,sgn in product(range(4),(-1,1)):
            j,k,l=[(i+a*sgn)%4 for a in (1,2,3)]
            if not x[i] or x[j]==7:continue
            y=step(x,i,j)
            path=((j,k),(k,l),(l,i))
            assert all(set(e)!={i,j} for e in path)
            allowed=[]
            for order in permutations(range(3)):
                z=y
                for a in order:
                    u,v=path[a]
                    if z[u]==0 or z[v]==7:break
                    z=step(z,u,v)
                else:
                    assert z==x
                    allowed.append(''.join(str(a+1) for a in order))
            counts[len(allowed)]+=1
            cases.append((fmt(x),i,j,fmt(y),fmt(allowed)))
    m=json.loads((here/'records/R22_STABILIZATION_MACHINE_SUMMARY.json').read_text())
    assert len(cases)==m['unit_moves_tested']==25088
    assert counts=={1:784,2:784,3:9408,6:14112}
    for lock in ('H1_reverse_direction_lock','H2_full_boundary_lock'):
        assert m[lock]==dict(recoverable=len(cases)-counts[0],nonrecoverable=counts[0])
    save('return_orders.tsv','start donor receiver after legal_orders',cases,write)
    print('PASS R22 locks,',len(cases),'unit starts. Number of legal return orders and frequencies',sorted(counts.items()))
edges=((0,1),(2,1),(2,3),(3,0)) # A,Y,B,X
def mid(x):return tuple(x[i]+x[j] for i,j in edges)
def touches(x,y):return tuple(int((x[i],x[j])!=(y[i],y[j])) for i,j in edges)
def relays(write):
    expected={(r['initial'],r['final']) for r in data('corners.tsv') if r['balance_holds']=='1'}
    anchors={tuple(r.values()) for r in data('ER190_relay_paths.tsv')}
    starts=set();named=set();T=[];counts=Counter();groups=defaultdict(list)
    for h,d,low in product((0,2),range(1,7),range(1,6)):
        if (d+low)%2:continue
        l=2-h;x=[0,d,0,d];x[h]=low+1;x[l]=low;x=tuple(x)
        z=list(x);z[h],z[l]=x[l],x[h];z=tuple(z)
        starts.add((fmt(x),fmt(z)))
        for m,first in product((1,3),('in','out')):
            n=4-m;legs=[(h,m),(m,l)]
            if first=='out':legs.reverse()
            assert set(legs[0])!=set(legs[1])
            y=step(x,*legs[0])
            assert step(y,*legs[1])==z
            assert y[m]==d+(1 if first=='in' else -1) and y[n]==z[m]==z[n]==d
            ix=((h,m),(h,n),(l,m),(l,n))
            def M(a):return tuple(a[i]+a[j] for i,j in ix)
            def diff(a):return tuple(i-j for i,j in zip(M(a),M(x)))
            assert diff(z)==(-1,-1,1,1) and diff(y)==((0,-1,1,0) if first=='in' else (-1,0,0,1))
            assert all(r in {0,j} for r,j in zip(diff(y),diff(z)))
            assert [diff(a)[0]+diff(a)[2] for a in (x,y,z)]==[0,y[m]-d,0]
            assert all(all(k//2==(low+d)//2 for k in mid(a)) for a in (x,y,z))
            assert all((M(y)[i]%2)==(first=='in') for i in (0,2))
            assert M(x)[0]%2==M(z)[2]%2==1 and M(x)[2]%2==M(z)[0]%2==0
            label='t' if m==1 else 'b1';side='S' if 0 in legs[0] else 'C'
            ok=min(y)>0 and max(y)<7
            if ok:
                named.add((fmt(x),fmt(y),fmt(z),label,side))
                counts[label,first]+=1
            v=(mid(x),mid(y),mid(z))
            groups[x,v].append((x,y,z,m,first,ok))
    assert starts==expected and len(starts)==30
    assert named==anchors and len(named)==100
    assert counts=={(m,f):c for m in ('t','b1') for f,c in [('in',26),('out',24)]}
    for idx,((start,v),routes) in enumerate(sorted(groups.items()),1):
        assert len(routes)==2
        (x,y,z,m,f,_),(x2,y2,z2,m2,f2,_)=routes
        assert x==x2 and z==z2 and m!=m2 and f!=f2
        assert all(a!=b for a,b in zip(y,y2))
        assert all((a!=c)!=(b!=c) for a,b,c in zip(y,y2,x))
        for x,y,z,m,f,ok in routes:
            T.append([idx,fmt(x),fmt(y),fmt(z),'t' if m==1 else 'b1',f,int(ok),*map(fmt,v),fmt(touches(x,y)),fmt(touches(y,z))])
    assert len(groups)==60 and len(T)==120
    save('relay_traces.tsv','view start first_cut end connector first named twice_M_start twice_M_cut twice_M_end incident_1 incident_2',T,write)
    for subset in (True,False):
        obs=[]
        for v,rows in groups.items():
            for x,y,z,m,f,ok in rows:
                if subset and not ok:continue
                a,b=touches(x,y),touches(y,z)
                obs.append((v,tuple(int(i!=j) for i,j in zip(x,y)),a,tuple(i+j for i,j in zip(a,b))))
        N=len(obs)
        raw=Counter(Counter(o[0][1] for o in obs).values())
        assert raw=={k:4 for k in (range(1,10,2) if subset else range(2,11,2))}
        print("PASS 20 midpoint histories without initial slots. Multiplicities",sorted(raw.items()))
        def distinct(fun):return len({(v,fun(c,a,t)) for v,c,a,t in obs})
        freq=Counter(Counter(o[0] for o in obs).values())
        assert freq==({1:20,2:40} if subset else {2:60})
        for i in range(4):
            assert distinct(lambda c,a,t:c[i])==N
            assert distinct(lambda c,a,t:a[i])==(80 if subset else 90)
            assert distinct(lambda c,a,t:(a[i],a[(i+1)%4]))==N
            assert distinct(lambda c,a,t:(a[i],a[(i+2)%4]))<N
            assert distinct(lambda c,a,t:t[i])==N
        print('PASS',N,'relay traces,',len(groups),'views with known initial slots. Multiplicities',sorted(freq.items()),'and extra observation tests.')
    print('PASS 30 ER191 exchanges and exact ER190 named relay table.',sorted(counts.items()))
def capacity(write):
    rows=[];summary=Counter()
    for H,d,L,k in product(range(8),range(8),range(8),range(1,8)):
        if k>min(H,7-L):continue
        a=k<=7-d;b=k<=d
        assert ((not a and not b)==(k>max(d,7-d)))
        seq=[(0,1,k),(1,2,k)] if a else [(1,2,k),(0,1,k)] if b else [(0,1,7-d),(1,2,k),(0,1,k-7+d)]
        x=(H,d,L,0);y=x
        for i,j,v in seq:y=step(y,i,j,v)
        assert y==(H-k,d,L+k,0)
        rows.append([H,d,L,k,int(a),int(b),','.join(('in' if i==0 else 'out')+str(v) for i,j,v in seq)])
        summary[a,b]+=1
    assert len(rows)==8*sum((8-k)**2 for k in range(1,8))
    assert summary[False,False]==sum((8-k)**2*max(0,2*k-8) for k in range(1,8))
    assert len(rows)==1120 and summary=={(False,False):40,(True,False):296,(False,True):296,(True,True):488}
    save('capacity.tsv','H d L amount incoming_fits outgoing_fits serial_witness',rows,write)
    print('PASS capacity-only tests',len(rows),'triples with amounts. Incoming/outgoing feasibility',sorted(summary.items()))
def check(write=False):
    replay(write);relays(write);capacity(write)
    # Permission diagnostics only. Enumerate Boolean sets on {zero, paired value}.
    masks=[set(i for i,t in enumerate(bits) if t) for bits in product((0,1),repeat=2)]
    for u,v in product(masks,repeat=2):
        if (0,0) in product(u,v) and (1,1) in product(u,v):
            assert {(0,1),(1,0)}<=set(product(u,v))
    for rows in product(masks,repeat=4):
        admit=lambda x:all(v in r for v,r in zip(x,rows))
        if admit((0,0,0,0)) and admit((1,1,1,1)):
            assert admit((0,1,1,0)) and admit((1,0,0,1))
    print('PASS 16 two-factor and 256 independent row acceptance tables. No physical predicate assigned.')
if __name__=='__main__':check('--write' in sys.argv)
