#!/usr/bin/env python3
"""aera ER37. Exact checks for the conditional occurrence-location result.
Python 3.10+ standard library. No repository files required for the math.
Optional --archive DIR checks the ER33 archive (folder with checks/ and sources/).
Optional --decode JSON reads per-occurrence layers for Figure 6.8, e.g.
  python aera_ER37_verify.py --decode '{"s0":[0,1,0,0,0],"s2":[0,1,0,0,0]}'
Each row is an array of nonnegative integer counts at distances 0,1,2,3,4.
Use a different query per registered occurrence and stage. Counts are exact
incidence readings, never occupancy densities, ancestry probabilities or weights.
The graph comes from xApologies/MK-ULTRA, commit 6acaca5811352b8b0cde277e6c9e309421794ed2,
framework/gravity-and-er-foam/AERA_r19_ER33_20261227/checks/figure_6_8.json.
All paths in the displayed unit graph are used for the main comparison only.
"""
import argparse
import ast
import json
import sys
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile

S = tuple(f's{i}' for i in range(9))
C = ('c0', 'c2', 'c4')
PORT = ('s0', 's2', 's4')
EDGE = ([(S[i], S[(i+1)%9], 'shell') for i in range(9)] +
        [(a,b,'core') for a,b in combinations(C,2)] +
        [(a,b,'attach') for a,b in zip(C,PORT)])
ARCHIVE = {
'checks/figure_6_8.json':'057e7762f9e7da3b11922ca0d3950a7c873f3d1b63593e6b32dc4bf5a78fcb04',
'sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt':
'639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f',
'sources/H2/OUTPUT/T5_TIMESHELL_AND_SHARED_CHIRALITY.npz':
'45387a3919ac2443b5ca426e6297a732bb50f190e209a008caaee45fa7732dce'}

def check(ok, msg):
    if not ok:
        raise AssertionError(msg)

def graph(kind=None):
    adj=defaultdict(set)
    for u,v,t in EDGE:
        if kind is None or t==kind:
            adj[u].add(v)
            adj[v].add(u)
    return adj

def distances(adj, source):
    # Unit edge lengths in this particular finite illustration.
    d={source:0}
    queue=[source]
    for u in queue:
        for v in adj[u]:
            if v not in d:
                d[v]=d[u]+1
                queue.append(v)
    return d

def layers(adj, anchors, targets=S):
    return [tuple(int(d[s]==i) for s in targets)
            for a in anchors for d in [distances(adj,a)]
            for i in range(max(d[s] for s in targets)+1)]

def observation(M,x):
    return tuple(sum(y*z for y,z in zip(row,x)) for row in M)

def eliminate(M, b):
    """Exact row reduction returns rank and a unique rational solution if present."""
    n=len(M[0])
    a=[list(map(Fraction,row)) + [Fraction(z)] for row,z in zip(M,b,strict=True)]
    k=0
    for c in range(n):
        pivot=next((j for j in range(k,len(a)) if a[j][c]),None)
        if pivot is None:
            continue
        a[k],a[pivot]=a[pivot],a[k]
        a[k]=[v/a[k][c] for v in a[k]]
        for i in range(len(a)):
            if i!=k and a[i][c]:
                a[i]=[u-a[i][c]*v for u,v in zip(a[i],a[k])]
        k+=1
    if any(not any(r[:-1]) and r[-1] for r in a):
        raise ValueError('inconsistent layer counts')
    return k,tuple(r[-1] for r in a[:n]) if k==n else None

def decode(data):
    if not isinstance(data,dict) or len(data)<2 or not set(data)<=set(PORT):
        raise ValueError('supply two or three distinct registered shell attachments s0, s2, s4')
    for arr in data.values():
        if type(arr)!=list or len(arr)!=5 or any(type(v)!=int or v<0 for v in arr):
            raise ValueError('each profile needs five nonnegative integer counts')
    M=layers(graph(),data)
    b=tuple(j for a in data for j in data[a])
    _,x=eliminate(M,b)
    if x is None or any(v<0 or v.denominator!=1 for v in x):
        raise ValueError('no unique nonnegative integer reconstruction')
    check(observation(M,x)==b,'readback')
    return {s:int(v) for s,v in zip(S,x) if v}

def explicit(A,B):
    # Layers from s0 and s2 respectively on the full graph. Verify all unused rows.
    x=[0]*9
    x[0],x[5],x[2]=A[0],A[4],B[0]
    x[4]=B[2]-x[0]
    x[8]=B[3]-x[5]
    x[1]=A[1]-x[8]
    x[3]=B[1]-x[1]
    x[7]=A[2]-x[2]
    x[6]=B[4]-x[7]
    if min(x)<0 or A[3]!=x[3]+x[4]+x[6]:
        raise ValueError('no nonnegative reconstruction')
    return tuple(x)

def sites(eligible, positive, negative):
    # Same one-position occurrence at the same stage and Resolution.
    out=set(eligible)
    for region in positive:
        out.intersection_update(region)
    for region in negative:
        out.difference_update(region)
    return out

def formation_paths():
    # Conditional test. Exactly one attachment crossing, then one rim step.
    # Here the stage-4 candidate is identified with its retained core representative.
    join,rim=graph('attach'),graph('shell')
    return {(u,v,w) for u in C for v in join[u] for w in rim[v]}

def check_cases():
    A=graph()
    core_signatures={s:tuple(distances(A,c)[s] for c in C) for s in S}
    print('Full graph. Distances from c0, c2 and c4:',core_signatures)
    for n in [1,2,3]:
        num=[len({tuple(distances(A,c)[s] for c in anchors) for s in S})
             for anchors in combinations(C,n)]
        check(num==[[4,4,4],[8,7,8],[9]][n-1],'core point comparison')
    check(len({(a[1],tuple(sorted((a[0],a[2])))) for a in core_signatures.values()})==5,
          'outside core swap')
    check(len({tuple(distances(A,c)[s] for c in C) for s in C+S})==12,
          'twelve site signatures')
    paths=formation_paths()
    check(len(paths)==6,'all one-rim-step paths')
    check({p for p in paths if p[-1]=='s1'}=={('c0','s0','s1'),('c2','s2','s1')},'ambiguity')
    check({p for p in paths if p[-1]=='s5'}=={('c4','s4','s5')},'unique inverse')
    paired={(p,q) for p,q in product(paths,repeat=2) if p[-1]=='s1' and q[-1]=='s5'}
    check(len(paired)==2 and sum(p[0]=='c0' for p,q in paired)==1,'joint inverse')
    check(sites('pqr',['pq','qr'],[])=={'q'} and sites('pqr',['pq'],['qr'])=={'p'},
          'local cover')
    # Same endpoint totals, different continuation at a merged vertex.
    pairings=[{'u':'r','v':'s'},{'u':'s','v':'r'}]
    check(len({tuple(sorted(h.values())) for h in pairings})==1 and
          len({h['u'] for h in pairings})==2, 'lost lineage')
    xlist=list(product((0,1),repeat=9))
    M=layers(A,C)
    rank=eliminate(M,[0]*len(M))[0]
    delta=(0,-1,0,1,0,-1,0,0,1)
    check(rank==8 and not any(observation(M,delta)),'core nullspace')
    h=defaultdict(list)
    for x in xlist:
        h[observation(M,x)].append(x)
    check(len(h)==480 and sum(len(g)==1 for g in h.values())==448,'core counts')
    for group in h.values():
        if len(group)>1:
            check(len(group)==2 and tuple(y-x for x,y in zip(*group)) in
                  (delta,tuple(-d for d in delta)),'only one swap')
    print('Core layers: rank 8. 512 supports, 480 count records, 32 colliding pairs.')
    for domain,G in [('whole',A),('rim',graph('shell'))]:
        for a,b in combinations(PORT,2):
            M=layers(G,[a,b])
            rank=eliminate(M,[0]*len(M))[0]
            check(rank==9,'port rank')
            records={observation(M,x) for x in xlist}
            check(len(records)==512,'supports')
            print(domain, a,b, 'rank',rank,'unique binary records',len(records))
            if domain=='whole':
                for x in xlist:
                    y=observation(M,x)
                    if (a,b)==('s0','s2'):
                        check(explicit(y[:5],y[5:])==x,'substitution')
                sample=(2,1,0,3,0,1,0,2,4)
                y=observation(M,sample)
                check(decode({a:list(y[:5]),b:list(y[5:])})==
                      {s:v for s,v in zip(S,sample) if v},'integer test')
    for a in PORT:
        M=layers(A,[a])
        check(len({observation(M,x) for x in xlist})<512,'one insufficient')
    for invalid in [{'s0':[0]*5,'s2':[0,0,0,1,0]},
                    {'s0':[0,0,0,0,1],'s2':[1,0,0,0,0]}]:
        try:
            decode(invalid)
        except ValueError:
            continue
        raise AssertionError('inconsistent input accepted')
    print('Two beads: six paths per bead under the one-crossing, one-rim-step conditions.')
    print('PASS. No occurrence measurements or physical dynamics inferred.')

def check_archive(root):
    for path,digest in ARCHIVE.items():
        f=root/path
        check(sha256(f.read_bytes()).hexdigest()==digest,'different source file: '+path)
        if path.endswith('.json'):
            graph_data=json.loads(f.read_text(encoding='utf-8'))
            def as_edges(items):
                return sorted((min(u,v),max(u,v),t) for u,v,t in items)
            check(as_edges(graph_data['edges'])==as_edges(EDGE),'different graph')
            check(set(map(tuple,graph_data['joins']))==set(zip(C,PORT)),'different joins')
        elif path.endswith('.npz'):
            fields={'persistence','timeshell_interface_strength','environment_chirality',
                    'shared_chirality','environment_persistent_memory'}
            with ZipFile(f) as z:
                check(set(z.namelist())=={k+'.npy' for k in fields},'fields')
                for k in fields:
                    with z.open(k+'.npy') as s:
                        check(s.read(6)==b'\x93NUMPY','array')
                        ver=s.read(2)[0]
                        length=int.from_bytes(s.read(2 if ver==1 else 4),'little')
                        check(length<2000,'header')
                        check(ast.literal_eval(s.read(length).decode('ascii'))['shape']==(32,)*3,
                              'grid dimensions')
    print('ER33 archive matches graph, runner and T5 snapshot. Five 32 x 32 x 32 arrays.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--decode',help='JSON object with counts by labeled attachment')
    args=parser.parse_args()
    try:
        if args.archive:
            check_archive(args.archive)
        if args.decode is None:
            check_cases()
        else:
            print(json.dumps(decode(json.loads(args.decode)),sort_keys=True))
    except (ValueError,AssertionError,OSError) as error:
        sys.exit('Check failed: '+str(error))
