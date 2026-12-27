#!/usr/bin/env python3
"""aera ER51 | Python 3.10+ | standard library | no network
Run without arguments for the exact mathematical checks in the research note.
Run with --model INPUT.json for an all-finite-path audit of one old witness.

Example
{"read":{"a":"old-left","b":"old-right","c":"new","d":"new"},
 "seeds":[["a","run1|i>j|+a|proof-L"],["b","run1|i>j|+b|proof-R"]],
 "edges":[["a","a","quiet"],["a","c","reconnect"],["b","d","reconnect"]]}
Each state has a string readout representing ALL accessible evidence at
the check. Use matched full-history readouts if they really are available.
Readout equality must implement the declared comparison of observations.
The hidden state must include any restrictions needed to make each path
admissible, including the source lift, endpoint, witness and allowed joins.
Each seed is [state, old_witness]. A string is the exact sought answer to a
fixed past query, e.g. a canonical serialization of an occurrence certificate.
null means verified absence. Neither an unknown answer nor unspecified
admissibility should be encoded as absence. The seed's answer is ground truth.
It travels with the audit, never as an extra input to the readout.
Each edge is [source, destination, kind]. 'reconnect' is a witnessed change of
incidence. Other labels are opaque. One edge is one comparison step. Omit
edges or states outside the admitted model. No step is inserted implicitly.
All finite prefixes, including zero steps, are checked by default.
--after-reconnect restricts comparisons to paths after >=1 reconnection each.
--known-steps compares histories of the same length. By default paths may
differ in length. The finite graph and its readouts are supplied by the user.
This tests a specified old witness, not the truth of event claims or the
completeness of the physical graph. Repeat for other targets, including any
proof fields whose identities matter. See the note on indefinite word growth.
Exit 0 = recoverable on the supplied nonempty domain, 1 = collision (paths
included), 2 = invalid input or empty comparison domain. Edge IDs start at 0.
Sources pinned to xApologies/MK-ULTRA 6acaca5811352b8b0cde277e6c9e309421794ed2.
"""
from collections import defaultdict, deque
from itertools import product, permutations
from pathlib import Path
import argparse, json, sys

def require(flag, message):
    if not flag:
        raise ValueError(message)

def audit(data, known=False, after=False):
    require(type(data) is dict and set(data)=={'read','seeds','edges'},'need read, seeds, edges')
    read, seeds, edges = data['read'], data['seeds'], data['edges']
    require(type(read) is dict and all(type(x) is str and type(y) is str
                                      for x,y in read.items()),'use string readouts')
    require(type(seeds) is list and seeds and type(edges) is list,'need seeds and edge list')
    for s in seeds:
        require(type(s) is list and len(s)==2 and type(s[0]) is str and s[0] in read
                and (s[1] is None or type(s[1]) is str),'bad seed')
    adj=defaultdict(list)
    for i,e in enumerate(edges):
        require(type(e) is list and len(e)==3 and all(type(x) is str for x in e)
                and e[0] in read and e[1] in read and e[2],'bad edge')
        adj[e[0]].append((i,e[1],e[2]=='reconnect'))
    # Each component is (seed index, current state, seen a reconnection).
    # With no step count each side can advance alone. A pause here only
    # schedules two searches and is never reported as a physical transition.
    start=[(i,s[0],False) for i,s in enumerate(seeds)]
    prev={(a,b):None for a in start for b in start if a[0]<=b[0]}
    todo=deque(prev)
    def out(z):
        i,v,r=z
        for j,u,change in adj[v]:
            yield (i,u,r or change),j
    def replay(pair):
        ans=[]
        for side in [0,1]:
            cur=pair
            ids=[]
            while prev[cur] is not None:
                cur,idx=prev[cur]
                if idx[side] is not None: ids.append(idx[side])
            ids.reverse()
            seed,s,_=cur[side]
            states=[s]
            for j in ids:
                require(edges[j][0]==states[-1],'replay step mismatch')
                states.append(edges[j][1])
            require(states[-1]==pair[side][1],'replay endpoint mismatch')
            require(not after or any(edges[j][2]=='reconnect' for j in ids),'missing join')
            ans.append(dict(seed=seed,answer=seeds[seed][1],states=states,edge_ids=ids))
        require(not known or len(ans[0]['edge_ids'])==len(ans[1]['edge_ids']),'step mismatch')
        return ans
    eligible=False
    while todo:
        x,y=todo.popleft()
        if not after or (x[2] and y[2]):
            eligible=True
            if read[x[1]]==read[y[1]] and seeds[x[0]][1]!=seeds[y[0]][1]:
                return dict(recoverable=False,common_readout=read[x[1]],paths=replay((x,y)))
        if known:
            moves=product(out(x),out(y))
        else:
            moves=(((a,i),(y,None)) for a,i in out(x))
            from itertools import chain
            moves=chain(moves,(((x,None),(b,j)) for b,j in out(y)))
        for (a,i),(b,j) in moves:
            if (a,b) not in prev:
                prev[a,b]=((x,y),(i,j))
                todo.append((a,b))
    require(eligible,'empty comparison domain')
    return dict(recoverable=True,reachable_pairs=len(prev))

def compose(f,g):
    return tuple(f[x] for x in g)

def controls():
    # All endomaps of four points. Tensor inheritance folded into the
    # supplied preclosure operation. The witness is a binary question.
    pts=tuple(range(4))
    fs=list(product(pts,repeat=4))
    closures=[f for f in fs if compose(f,f)==f]
    check_count=0
    for r in closures:
        for f in fs:
            u=compose(r,f)
            require(compose(r,u)==u,'outer closure')
        for w in product((0,1),repeat=4):
            unique=all(w[i]==w[j] for i in pts for j in pts if r[i]==r[j])
            require(unique==(compose(w,r)==w),'closure criterion')
            check_count+=1
    print(len(closures),'idempotent maps,',len(closures)*len(fs),'composites,',
          check_count,'witness tests passed')
    # All 4-point bijections and all handoffs to four labels.
    count=0
    for c in permutations(pts):
        for p in fs:
            pc=compose(p,c)
            if all(pc[i]==pc[j] for i in pts for j in pts if p[i]==p[j]):
                require(all(p[i]==p[j] for i in pts for j in pts if pc[i]==pc[j]),
                        'finite handoff')
                count+=1
    print(count,'compatible permutation and handoff pairs passed')
    # Restriction of the smooth doubling example to the two marks +/-1.
    # Closed state = (circle coordinate, auxiliary coordinate).
    for z in (-1,1):
        r=lambda x:(x[0],1)
        require(r((z*z,z))==r((z*z,1))==(1,1),'doubling')
    # Formal amounts a,b form a free two-generator additive monoid.
    # Signed subtraction is done in integer coefficient pairs.
    a,b,zero=(1,0),(0,1),(0,0)
    def plus(x,y):return tuple(i+j for i,j in zip(x,y))
    def cycle(first,last):
        hist=[]; totals=defaultdict(lambda:zero); balances=[]
        for step,(v,f) in enumerate([('j',first),('k',plus(a,b)),('j',last)],1):
            diff={name:zero for name in 'ijkl'}
            for src,dst in [('i',v),(v,'l'),('l','i')]:
                totals[src,dst]=plus(totals[src,dst],f)
                diff[src]=plus(diff[src],tuple(-x for x in f))
                diff[dst]=plus(diff[dst],f)
                hist.append((step,src,dst,f))
            require(all(x==zero for x in diff.values()),'local equilibrium')
            balances.append(diff)
        return hist,dict(totals),balances
    l,r=cycle(a,b),cycle(b,a)
    require(l[1:]==r[1:] and l[0][0]!=r[0][0] and
            [x[:3] for x in l[0]]==[x[:3] for x in r[0]],'cycle control')
    require(all(l[0][:i]+l[0][i:]==l[0] for i in range(len(l[0])+1)),'join')
    print('Two formal circulations agree at every site and on every directed total.')
    m=json.loads(__doc__.split('Example\n')[1].split('\nEach state')[0])
    for known in [False,True]:
        for after in [False,True]:
            require(not audit(m,known,after)['recoverable'],'coarse join')
            fine=dict(m,read={x:x for x in m['read']})
            require(audit(fine,known,after)['recoverable'],'marked join')
    swap=dict(read={'s':'s','t':'t'},seeds=[['s',None],['t','present']],
              edges=[['s','t','quiet'],['t','s','quiet']])
    require(audit(swap,True)['recoverable'] and not audit(swap)['recoverable'],'lag test')
    print('All checks passed. These controls do not specify physical ER transport.')

def main():
    p=argparse.ArgumentParser(description='ER51. See the opening docstring for the JSON schema.')
    p.add_argument('--model',type=Path)
    p.add_argument('--known-steps',action='store_true')
    p.add_argument('--after-reconnect',action='store_true')
    a=p.parse_args()
    if a.model is None:
        if a.known_steps or a.after_reconnect: p.error('supply --model with these options')
        controls()
        return 0
    try:
        ans=audit(json.loads(a.model.read_text(encoding='utf-8')),a.known_steps,a.after_reconnect)
    except (OSError,ValueError) as exc:
        print(json.dumps(dict(error=str(exc))),file=sys.stderr)
        return 2
    print(json.dumps(ans,indent=2))
    return 0 if ans['recoverable'] else 1

if __name__=='__main__':
    sys.exit(main())
