#!/usr/bin/env python3
"""aera ER65. Exact inference from supplied T5 histories. Python 3.10+, standard library.
No arguments: self-tests. --example {separate,shared,witnessed} prints synthetic JSON.
--case FILE: analyze a record. This program neither chooses a T5 transformation nor
derives a continuity unit. Each edge is a realized gross amount, including holdovers.
Use only a disjoint, exhaustive accounting of divisible nonnegative contents in one
unit. Enter outside supply through separate input nodes. Include every exit and
all nonshell destinations in the final layer. Use explicit bypasses where needed.
A node allows arbitrary conservative pairing. Split the node by witnessed route
when associations are preserved. Do not use net changes or capacities as amounts.
Supplied origin names are hypotheses. 'other' must not be promoted to 'Genesis'.
Exactly three transitions connect the four layers. Names are local to a layer.
Source kinds: core_A, core_B, Genesis, other. Unknown provenance belongs to other
only if it is positively known to come from neither core nor a labeled Genesis input.
If unknowns may overlap these labels, enumerate the admissible labelings separately.
Two shell lists hold terminal IDs. Other terminals are retained core, exits, etc.
Optional joint_core specifies desired combined T4 totals for A and B shells.
No solver result constitutes physical certification.
"""
import argparse
import json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict, deque
from itertools import product

STAGES=('Propagate5','Redistribute5','Close5')
KINDS=('core_A','core_B','Genesis','other')
CORES=set(KINDS[:2])

def need(ok,reason):
    if not ok:
        raise ValueError(reason)

def qty(x):
    need(type(x) in (int,str,F),"use integer or exact fraction string")
    z=F(x)
    need(z>=0,"negative gross amount")
    return z

def name(x):
    return isinstance(x,str) and bool(x.strip())

def unique_keys(pairs):
    result={}
    for key,value in pairs:
        need(key not in result,'duplicate JSON key '+key)
        result[key]=value
    return result

def network(obj):
    req={'sources','stages','shells'}
    need(isinstance(obj,dict) and req<=set(obj)<=req|{'joint_core'},'use documented keys')
    src=obj['sources']
    need(isinstance(src,dict) and src and all(name(i) and k in KINDS for i,k in src.items()),'source labels')
    shells=obj['shells']
    need(isinstance(shells,dict) and set(shells)=={'A','B'},'shell keys')
    assigned=set()
    for ids in shells.values():
        need(isinstance(ids,list) and all(name(i) for i in ids),'terminal names')
        need(len(set(ids))==len(ids) and not assigned.intersection(ids),'duplicate terminal')
        assigned.update(ids)
    layers=obj['stages']
    need(isinstance(layers,dict) and set(layers)==set(STAGES),'three stage ledgers required')
    prior=set(src)
    arcs=defaultdict(F)
    incoming=defaultdict(F)
    outgoing=defaultdict(F)
    for t,stage in enumerate(STAGES):
        need(isinstance(layers[stage],list),'stage rows')
        nxt=set()
        for row in layers[stage]:
            need(isinstance(row,(tuple,list)) and len(row)==3,'edge must be [from,to,amount]')
            i,j,value=row
            need(name(i) and name(j) and i in prior,'unmatched origin in '+stage)
            q=qty(value)
            u,v=(t,i),(t+1,j)
            nxt.add(j)
            if q:
                arcs[u,v]+=q
                outgoing[u]+=q
                incoming[v]+=q
        if not t:
            need({row[0] for row in layers[stage]}==set(src),'declare every input amount, including zero')
        if t:
            for k in prior:
                need(incoming[t,k]==outgoing[t,k],f'unbalanced at {(t,k)}')
        prior=nxt
    need(assigned<=prior,'missing terminal row; use explicit zero for certified absence')
    inputs={(0,k):outgoing[0,k] for k in src}
    ends={(3,k):incoming[3,k] for k in prior}
    need(sum(inputs.values())==sum(ends.values()),'closure failure')
    return arcs,inputs,ends,{(0,i):k for i,k in src.items()}, {b:{(3,i) for i in ids} for b,ids in shells.items()}

def maxflow(edges,start,end):
    """Edmonds-Karp, exact rational residual capacities."""
    r=defaultdict(lambda:defaultdict(F))
    for (u,v),cap in edges.items():
        if cap>0:
            r[u][v]+=cap
            r[v][u]+=0
    value=F(0)
    while True:
        pred={start:None}
        queue=deque([start])
        while queue and end not in pred:
            u=queue.popleft()
            for v,cap in r[u].items():
                if cap>0 and v not in pred:
                    pred[v]=u
                    queue.append(v)
        if end not in pred:
            return value
        path=[]
        v=end
        while v!=start:
            u=pred[v]
            path.append((u,v))
            v=u
        aug=min(r[u][v] for u,v in path)
        for u,v in path:
            r[u][v]-=aug
            r[v][u]+=aug
        value+=aug

def maximum(net,labels,targets):
    arcs,inputs,ends,kinds,_=net
    e=dict(arcs)
    e.update({('in',i):q for i,q in inputs.items() if kinds[i] in labels})
    e.update({(i,'out'):ends[i] for i in targets})
    return maxflow(e,'in','out')

def mixed_nodes(net,labels,targets):
    edges,inputs,ends,kinds,_=net
    past=defaultdict(set)
    future=defaultdict(set)
    for i,q in inputs.items():
        if q: past[i].add(kinds[i] in labels)
    for j,q in ends.items():
        if q: future[j].add(j in targets)
    for u,v in sorted(edges):
        past[v].update(past[u])
    for u,v in sorted(edges,reverse=True):
        future[u].update(future[v])
    return [STAGES[t-1]+'/'+k for t,k in sorted(past)
            if t in (1,2) and len(past[t,k])==len(future[t,k])==2]

def interval(net,labels,targets):
    stock=sum((net[2][i] for i in targets),F(0))
    upper=maximum(net,labels,targets)
    lower=stock-maximum(net,set(KINDS)-labels,targets)
    nodes=mixed_nodes(net,labels,targets)
    need(0<=lower<=upper<=stock and bool(nodes)==(lower<upper),'graph consistency')
    return dict(min=lower,max=upper,ambiguous_nodes=nodes)

def joint(net,a,b):
    """Joint feasibility for a single color: BOTH cores vs everything else."""
    arcs,inputs,ends,kinds,shells=net
    e=dict(arcs)
    initial=sum((q for i,q in inputs.items() if kinds[i] in CORES),F(0))
    quota={'A':qty(a),'B':qty(b)}
    quota['rest']=initial-quota['A']-quota['B']
    if quota['rest']<0:
        return False
    for i,q in inputs.items():
        if kinds[i] in CORES: e['in',i]=q
    for j,q in ends.items():
        k=next((s for s in shells if j in shells[s]),'rest')
        e[j,k]=q
    for k,q in quota.items():
        e[k,'out']=q
    return maxflow(e,'in','out')==initial

def analyze(obj):
    net=network(obj)
    report={'scope':'Conditional retained amounts. Intervals are marginal. Source declarations are inputs.',
            'shells':{}}
    for b,t in net[-1].items():
        d={'total':sum((net[2][i] for i in t),F(0))}
        for k in KINDS:
            d[k]=interval(net,{k},t)
        d['both_cores']=interval(net,CORES,t)
        d['own_core_and_Genesis_only']=(d['other']['max']==0 and d['core_'+('A' if b=='B' else 'B')]['max']==0)
        report['shells'][b]=d
    if 'joint_core' in obj:
        p=obj['joint_core']
        need(isinstance(p,dict) and set(p)=={'A','B'},'joint_core keys')
        report['joint_core_feasible']=joint(net,p['A'],p['B'])
    return report

def example(which):
    if which=='shared':
        return {'sources':{'ka':'core_A','kb':'core_B','g':'Genesis'},
                'stages':dict(Propagate5=[['ka','a',1],['kb','b',1],['g','g',1]],
                              Redistribute5=[['a','p',1],['b','p',1],['g','p',1]],
                              Close5=[['p','sa',1],['p','sb',1],['p','retained',1]]),
                'shells':{'A':['sa'],'B':['sb']},'joint_core':{'A':0,'B':0}}
    src={}; stages={k:[] for k in STAGES}; sh={}
    for b in 'AB':
        k,g=b+'k',b+'g'
        src[k]='core_'+b
        src[g]='Genesis'
        sh[b]=[b+'shell']
        stages['Propagate5'] += [[k,k,2],[g,g,1]]
        stages['Redistribute5'].append([k,b+'safe',1])
        stages['Close5'].append([b+'safe',b+'core',1])
        for i,terminal in [(k,'core'),(g,'shell')]:
            pool=b+'pool' if b=='A' and which=='separate' else i
            stages['Redistribute5'].append([i,pool,1])
            stages['Close5'].append([pool,b+terminal,1])
    return dict(sources=src,stages=stages,shells=sh)

def small(x,y,z):
    return dict(sources={'0':'core_A','1':'Genesis'},shells={'A':['0'],'B':[]},
                stages={k:[[str(i),str(j),m[2*i+j]] for i in (0,1) for j in (0,1)]
                        for k,m in zip(STAGES,(x,y,z))})

def cols(m): return m[0]+m[2],m[1]+m[3]
def rows(m): return m[0]+m[1],m[2]+m[3]
def routes(v,m):
    """Independent enumeration of integral labeled allocations at each node."""
    for a in range(max(0,v[0]-m[1]),min(v[0],m[0])+1):
        for b in range(max(0,v[1]-m[3]),min(v[1],m[2])+1):
            yield (a+b,sum(v)-a-b)

def selftest():
    mats=list(product(range(3),repeat=4))
    following=defaultdict(list)
    for m in mats: following[rows(m)].append(m)
    unique=ambiguous=quotas=0
    for x in mats:
        for y in following[cols(x)]:
            for z in following[cols(y)]:
                net=network(small(x,y,z))
                actual={s[0] for w in routes(x[:2],y) for s in routes(w,z)}
                k=interval(net,{'core_A'},net[-1]['A'])
                assert actual==set(range(int(k['min']),int(k['max'])+1))
                net[-1]['B']={(3,'1')}
                for a in range(sum(x[:2])+1):
                    assert joint(net,a,sum(x[:2])-a)==(a in actual)
                    quotas+=1
                if len(actual)>1: ambiguous+=1
                else: unique+=1
    assert (unique,ambiguous)==(613,1052)
    print("1,665 balanced three-step ledgers: 613 unique, 1,052 ambiguous. All exact intervals verified.")
    assert quotas==4995
    print("4,995 joint quotas agree with direct whole-unit enumeration.")
    a=analyze(example('separate'))['shells']
    assert (a['A']['core_A']['min'],a['A']['core_A']['max'])==(0,1)
    assert a['B']['core_B']['max']==0 and a['B']['Genesis']['min']==1
    assert analyze(example('witnessed'))['shells']['A']['Genesis']['min']==1
    pair=example('shared')
    assert not analyze(pair)['joint_core_feasible']
    assert joint(network(pair),F(1,3),F(2,3)) and joint(network(pair),1,1)
    assert not joint(network(pair),F(1,4),F(1,4))
    for k in STAGES:
        for row in pair['stages'][k]: row[2]='2/7'
    assert analyze(pair)['shells']['B']['Genesis']['max']==F(2,7)
    for broken in ('negative','unbalanced','float'):
        q=example('shared')
        q['stages']['Close5'][0][2]={'negative':-1,'unbalanced':3,'float':1.0}[broken]
        try: network(q)
        except ValueError: continue
        raise AssertionError('invalid input accepted')
    q=example("shared")
    q["sources"]["extra"]="core_A"
    for test in (lambda:network(q),lambda:json.loads('{"a":1,"a":2}',object_pairs_hook=unique_keys)):
        try: test()
        except ValueError: continue
        raise AssertionError('omission or duplicate accepted')
    print("PASS. Witness, shared supply, exact rational and input checks.")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    g=ap.add_mutually_exclusive_group()
    g.add_argument('--example',choices=('separate','shared','witnessed'))
    g.add_argument('--case',type=Path)
    a=ap.parse_args()
    try:
        if a.example:
            print(json.dumps(example(a.example),indent=2))
        elif a.case:
            print(json.dumps(analyze(json.loads(a.case.read_text(encoding='utf8'), object_pairs_hook=unique_keys)),indent=2,default=str))
        else:
            need(__debug__,'enable assertions for checks')
            selftest()
    except (OSError,ValueError,ZeroDivisionError,KeyError,TypeError) as e:
        ap.error(str(e))

if __name__=='__main__':
    main()
