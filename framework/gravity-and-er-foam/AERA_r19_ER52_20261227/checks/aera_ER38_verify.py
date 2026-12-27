#!/usr/bin/env python3
"""ER38, aera. Independent finite checks for distance and route recovery.
Python 3.10+. Default is pure standard library. Optional --archive DIR uses
NumPy to check the H2 coefficients and ledger in the ER33 folder with checks/
and sources/. No archived Python is executed. Frozen source 6acaca581135.
--decode takes 10 comma-separated counts. Order c0,c2,c4 for each of 1,2,3
edges, then c0 at length 4. The counts are complete readings of marked walk
endpoints. Do not substitute one trajectory, occupancy density or stage number.
Example: --decode 0,0,0,1,1,1,2,2,2,8
"""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product, combinations
from pathlib import Path
import json, sys

S = tuple('s'+str(i) for i in range(9))
C = ('c0','c2','c4')
E = [(S[i],S[(i+1)%9],'shell') for i in range(9)]
E += [(u,v,'core') for u,v in combinations(C,2)]
E += [(c,'s'+c[1],'attach') for c in C]
G = {v:[] for v in C+S}
for a,b,_ in E:
    G[a].append(b)
    G[b].append(a)
LAWS=('walk','no-return-step','simple')
# The directions are indexed by the actual, distinguished core names.
KEEP=(0,1,2,3,4,5,6,8,9)

def check(x,detail):
    if not x:
        raise AssertionError(detail)

def dist_labels(V,edges,a):
    # Exact shortest lengths for an undirected graph with all walks allowed.
    d={v:None for v in V}
    d[a]=F(0)
    for _ in range(len(V)-1):
        last=d.copy()
        for (u,v),cost in edges.items():
            for i,j in ((u,v),(v,u)):
                if last[i] is not None:
                    q=last[i]+cost
                    if d[j] is None or q<d[j]:
                        d[j]=q
    return d

def certified(V,edges,a,d):
    """Check a proposed finite labeling by edge constraints and tight descent."""
    if d.get(a)!=0 or any(d.get(v) is None for v in V):
        return False
    lower={a}
    for (u,v),cost in edges.items():
        if cost<=0 or abs(d[u]-d[v])>cost:
            return False
        for i,j in ((u,v),(v,u)):
            if d[j]-d[i]==cost:
                lower.add(j)
    return lower==set(V)

def geometry():
    # Figure 6.3. Values are lengths in the caption, not fit constants.
    edges=dict(zip(['AB','BC','CD','DE','EF','FA','AD','BE'],
                   map(F,('1','3/2','1','3/4','5/4','3/2','5/2','5/4'))))
    V='ABCDEF'
    d=dist_labels(V,edges,'B')
    check(certified(V,edges,'B',d) and list(d.values())==
          list(map(F,('1','0','3/2','2','5/4','5/2'))),'Figure 6.3')
    check(d['F']==edges['AB']+edges['FA']==edges['BE']+edges['EF'],'tie')
    print('Figure 6.3 from B:',{v:str(r) for v,r in d.items()})
    # Test the iff certificate against all labels in 0..3 for every connected
    # undirected unit graph on four vertices with source zero fixed.
    n=0
    for mask in product((0,1),repeat=6):
        links={e:1 for e,on in zip(combinations(range(4),2),mask) if on}
        true=dist_labels(range(4),links,0)
        if None in true.values():
            continue
        for labels in product(range(4),repeat=3):
            r=dict(enumerate((0,)+labels))
            check(certified(range(4),links,0,r)==(r==true),'label test')
            n+=1
    check(n==38*64,'connected graph census')
    print('Four-vertex distance certificate cases:',n)

def rows(law,nmax=4,refs=C):
    """Count walks by explicit enumeration. No transition probabilities."""
    frontier=[(v,) for v in refs]
    out=[]
    for _ in range(nmax):
        frontier=[p+(w,) for p in frontier for w in G[p[-1]]
                  if (law=='walk' or (law=='no-return-step' and w not in p[-2:])
                      or (law=='simple' and w not in p))]
        totals=Counter((p[0],p[-1]) for p in frontier)
        for a in refs:
            out.append(tuple(totals[a,s] for s in S))
    return out

def matrix_rows(a,n):
    v={w:int(w==a) for w in G}
    result=[]
    for _ in range(n):
        v={w:sum(v[z] for z in G[w]) for w in G}
        result.append(tuple(v[s] for s in S))
    return result

def reduce_system(M,b=None):
    """Return rank, signed determinant when square, and solution when unique."""
    a=[list(map(F,r))+[F(0 if b is None else b[i])] for i,r in enumerate(M)]
    k=0
    det=1
    N=len(M[0])
    for j in range(N):
        p=next((i for i in range(k,len(a)) if a[i][j]),None)
        if p is None:
            continue
        if p!=k:
            det=-det
            a[p],a[k]=a[k],a[p]
        alpha=a[k][j]
        det*=alpha
        a[k]=[v/alpha for v in a[k]]
        for i in range(len(a)):
            if i!=k and a[i][j]:
                a[i]=[v-a[i][j]*u for v,u in zip(a[i],a[k])]
        k+=1
    if any(not any(r[:-1]) and r[-1] for r in a):
        raise ValueError('inconsistent counts')
    return k,(det if k==N else 0) if N==len(a) else None,(
        tuple(r[-1] for r in a[:N]) if k==N else None)

def reading(M,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in M)

def decode(y,law):
    if len(y)!=10 or any(type(j)!=int or j<0 for j in y):
        raise ValueError('expected ten nonnegative integers')
    M=rows(law)[:10]
    x=reduce_system(M,y)[2]
    if x is None or any(v<0 or v.denominator!=1 for v in x):
        raise ValueError('no nonnegative integer solution for this rule')
    check(reading(M,x)==tuple(y),'readback')
    return {s:int(v) for s,v in zip(S,x) if v}

def recovery():
    supports=list(product((0,1),repeat=9))
    p=tuple(int(i in (1,5)) for i in range(9))
    q=tuple(int(i in (3,8)) for i in range(9))
    delta=tuple(b-a for a,b in zip(p,q))
    # Rebuild ER37 from geometry, not from saved ER37 result tables.
    links={(u,v):1 for u,v,_ in E}
    D={a:dist_labels(G,links,a) for a in C}
    old=[tuple(int(D[a][s]==j) for s in S) for a in C for j in range(1,5)]
    check(reduce_system(old)[0]==8 and not any(reading(old,delta)),'ER37 collision')
    pooled=defaultdict(set)
    for law in LAWS:
        M=rows(law)
        if law=='walk':
            for i,a in enumerate(C):
                check(M[i::3]==matrix_rows(a,4),'enumeration vs matrix powers')
                for j,s in enumerate(S):
                    check(next(n for n in range(1,5) if M[(n-1)*3+i][j])==D[a][s],
                          'first positive power vs unit metric')
        check(reduce_system([M[i] for i in KEEP])[1]==1,'exact minor')
        check(reading(M[:10],delta)==(0,)*9+(1,),'fourth count')
        check(reduce_system(old+[M[9]])[0]==9,'ER37 with one new count')
        L=[(reduce_system(M[:i])[0],len({reading(M[:i],x) for x in supports}))
           for i in [3,6,9,10]]
        check(L==[(3,8),(6,120),(8,480),(9,512)],'ranks and record classes')
        for x in supports:
            pooled[reading(M[:10],x)].add(x)
        for x in (p,q,tuple(range(9))):
            answer=decode(reading(M[:10],x),law)
            check(tuple(answer.get(k,0) for k in S)==x,'integer decoder')
        print(law,'(rank, distinguishable patterns)',L,'P/Q fourth reading',
              reading(M,p)[9],reading(M,q)[9])
    check(len(pooled)==1264 and all(len(s)==1 for s in pooled.values()),'pooled records')
    print('Binary cases across three rules: 1536, distinct ten-entry readings:',len(pooled))
    for c in ('c0','c4'):
        M=matrix_rows(c,9)
        check(reduce_system(M)[1]==-6,'outer determinant')
        check([len(set(zip(*M[:n]))) for n in (3,4)]==[7,9],'singleton from one core')
        check([len({reading(M[:n],x) for x in supports}) for n in (6,7)]==[480,512],
              'binary from one core')
    check(reduce_system(matrix_rows('c2',12))[0]==5,'middle reflection')
    print('One outer core, all walks: 4 lengths for singletons, 7 for binary, 9 for counts.')
    print('Example counts for the first pattern:',reading(rows('walk')[:10],p))

DIGEST={
'checks/figure_6_8.json':'057e7762f9e7da3b11922ca0d3950a7c873f3d1b63593e6b32dc4bf5a78fcb04',
'checks/grid/h4.npy':'4275f398bdbc662a5c949afae47945135b8bf9d1c9bad4b4d057fb735c27354f',
'checks/grid/hchi.npy':'e0166dff4da52ea9b839692068b84ecd10017dde2a298d716c8201c3b783e4f4',
'sources/H2/SOURCE_INPUTS/er_foam_chirality_tensor_7x2x2x2x2x2.npy':
'a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a',
'sources/H2/SOURCE_INPUTS/hydrogen_v2_manifest.json':
'7b9c71a77cb135d836d020a5142c624f79a5cd4817c3dfbb2d8e2e5f9ee91da0',
'sources/H2/SOURCE_INPUTS/phase3_ready_pipeline.json':
'bda781869a80d72ed0befd20de84fb53d5a75aa2b7ee4abf5e1fc62b097574ef',
'sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt':
'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f',
'sources/H2/LEDGER/T0_T7_stage_metrics.json':
'6e67a473bd5fb0eb24a58fca42c31f3c942abcba6ba929d42ae457adf77cb5a2'}

def archive(root):
    """Fixed-realization support of the T2/T3 continuity field, not a transfer ledger."""
    import numpy as np
    for path,digest in DIGEST.items():
        check(sha256((root/path).read_bytes()).hexdigest()==digest,'wrong input '+path)
    def read(p):
        return json.loads((root/p).read_text(encoding='utf-8'))
    def array(p):
        return np.load(root/p,allow_pickle=False).astype(float)
    def edges(x):
        return sorted((min(a,b),max(a,b),c) for a,b,c in x)
    check(edges(read('checks/figure_6_8.json')['edges'])==edges(E),'figure mismatch')
    prep='sources/H2/SOURCE_INPUTS/'
    params=read(prep+'phase3_ready_pipeline.json')['regions']
    summaries=read('sources/H2/LEDGER/T0_T7_stage_metrics.json')
    data=dict(zip(read(prep+'hydrogen_v2_manifest.json')['channel_order'],
                  array('checks/grid/h4.npy')))
    chi=array('checks/grid/hchi.npy')
    tile=array(prep+'er_foam_chirality_tensor_7x2x2x2x2x2.npy')
    def g(stage,k):
        return params[f'T{stage}']['environmental_effects'][k]
    def norm(x):
        d=x.max()-x.min()
        return (x-x.min())/d if d>=1e-12 else np.zeros_like(x)
    def geo(*x):
        return np.exp(sum(np.log(np.clip(a,1e-12,1)) for a in x)/len(x))
    def face_pairs():
        for i in range(3):
            p=(slice(None),)*i
            yield p+(slice(None,-1),),p+(slice(1,None),)
    def boundary(x):
        t=np.zeros_like(x)
        deg=np.zeros_like(x)
        for u,v in face_pairs():
            for w in [u,v]:
                t[w]+=abs(x[u]-x[v])
                deg[w]+=1
        return t/deg
    occ=data['occupancy_load_1e'].copy()
    active=occ>0
    check(occ.shape==(32,)*3 and np.all(occ>=0),'input grid')
    adm=data['environment_admissibility']
    s=data['shell_occupancy_1s']
    def source():
        return 2*chi*occ/(1+2*occ)
    t=g(1,'admissibility_amplification')
    env=t*source()
    adj=geo(data['chirality_abs_admissibility'],adm)
    ix=tuple(np.indices(chi.shape)%2)
    adj=np.clip(adj+t*norm(abs(chi))*tile[(0,*ix,(chi>=0).astype(int),0)]*(1-adj),0,1)
    memory=t*norm(abs(env))
    corridor=np.zeros_like(chi)
    def compare(stage):
        record=next(a for a in summaries if a['stage']==f'T{stage}')
        stats={'continuity_inventory_each':occ.sum(),'shell_mean':s.mean(),
               'environment_chirality_abs_mean':abs(env).mean(),
               'environment_chirality_max_abs':abs(env).max(),
               'shared_chirality_abs_mean':abs((env+2*chi*occ)/(1+2*occ)).mean(),
               'environment_adjacency_memory_mean':memory.mean(),
               'environment_corridor_memory_mean':corridor.mean()}
        for k,v in stats.items():
            check(np.isclose(v,record[k],rtol=1e-12,atol=1e-14),('metric',stage,k))
    compare(1)
    for stage,key in [(2,'local_adjacency_weight'),(3,'propagation_reinforcement')]:
        t=g(stage,key)
        cond=adj*np.clip(adm*(1+0.1*memory),0,1.1)
        change=np.zeros_like(occ)
        diag=np.ones_like(occ)
        for i,j in face_pairs():
            w=(t/6)*(cond[i]+cond[j])/2
            check(np.all(w>0),'face positivity')
            diag[i]-=w
            diag[j]-=w
            flux=w*(occ[j]-occ[i])
            change[i]+=flux
            change[j]-=flux
        check(diag.min()>0,'diagonal positivity')
        occ+=change
        env=(1-t)*env+t*source()
        if stage==2:
            grad=norm(boundary(2*occ))
        else:
            corridor=g(3,'corridor_memory')*norm(geo(data['pair_closure_topology_H2'],
                                                     adm,geo(s,s)))
        memory=(1-t)*memory+t*(grad if stage==2 else norm(grad+corridor))
        compare(stage)
        print('T'+str(stage),'every face positive, minimum self coefficient',float(diag.min()))
    # Count all nonzero terms of K3 K2 diag(initial C), without a rounding cutoff.
    # Each step stays put or visits any of the up-to-six in-bounds face neighbors.
    def moves(p):
        yield p
        for k in range(3):
            for j in (p[k]-1,p[k]+1):
                if 0<=j<32:
                    yield p[:k]+(j,)+p[k+1:]
    near={p:tuple(moves(p)) for p in product(range(32),repeat=3)}
    layers=Counter()
    mult=Counter()
    for a in near:
        if not active[a]:
            continue
        ends=Counter(b for mid in near[a] for b in near[mid])
        for b,n in ends.items():
            d=sum(abs(v-w) for v,w in zip(a,b))
            layers[d]+=1
            mult[n]+=1
    check(layers=={0:32764,1:190452,2:553320},'distance layers')
    check(mult[1]==184308 and sum(k*v for k,v in mult.items())==1526452,'routes')
    print('T1-T3: 21 selected ledger fields match. Source/destination pairs by hops:',dict(layers))
    print('One route:',mult[1],'multiple:',sum(mult.values())-mult[1],'per copy.')

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--archive',type=Path,help='ER33 directory, requires NumPy')
    parser.add_argument('--decode',help='ten comma-separated marked counts in the order above')
    parser.add_argument('--law',choices=LAWS,default='walk')
    args=parser.parse_args()
    try:
        if args.decode is not None:
            print(json.dumps(decode([int(k) for k in args.decode.split(',')],args.law)))
        else:
            geometry()
            recovery()
        if args.archive:
            archive(args.archive)
    except (ImportError,ValueError,AssertionError,OSError) as e:
        sys.exit('Check failed: '+str(e))
