#!/usr/bin/env python3
"""aera ER50 | Python 3.10+ | standard library | no network or dependencies
Run without arguments for exact mathematical checks, or supply a JSON file.

--model INPUT.json
{"start":"s","final":{"s":"eq"},"edges":[
 ["s","u","up",["B2>A2","2/3"]],["u","s","down",["B0>A0","-2/3"]],
 ["s","v","up",["B4>A4","2/3"]],["v","s","down",["B0>A0","-2/3"]]]}
Each edge [source,target,observed_token,event] emits at most one observation
and one target event. null on either tape means no entry there. Tokens are
opaque strings. An event is [original_contact_key,signed_amount] or null.
Use the same fixed key for both traffic directions. The example keys name
the B-to-A orientation only. Add an original run ID to the key if needed.
Use integers or rational strings. A zero amount is distinct from no event.
Evidence = observed token word followed by the final class. Input states must
encode all relevant restrictions. Include only jointly feasible histories and
include all to which the conclusion is to apply. Expand multi-token arrows
with private intermediate states, preserving the declared segment boundaries.
Tests all accepted finite histories, irrespective of length. Ordering here is
the declared source order. Supply source occurrence tags too if distinctions
beyond the ordered (contact, amount) word matter. Silent transitions are legal.
--target full (default), contacts, amounts, or decorated. The last option
compares original contact, signed amount AND the occurrence's source tag.
For decorated use three items [key,amount,tag] for each event. Other modes
ignore that optional tag. Unique decoding on a supplied graph does not show
that the graph or its observed fields represent physical S3 inheritance.

--cuts INPUT.json
{"changes":[-1,2,3,0,-4,0,0,0,0,0,0,0],"internal":[0,0,0,0,0,0]}
ER46 example only. A-side net changes, external contributions removed, in
order s0..s8,c0,c2,c4. Internal net flux readings in the order and direction
s0->s1, s1->s2, s2->s3, s4->s5, s0->c0, s2->c2. Returns the four net
contact amounts for that interval, including simultaneous changes. This
does not count or split simultaneous subevents on the same contact.

Exit 0 for unique decoding or successful computation, 1 for a witnessed
ambiguity, 2 for invalid input or empty accepted domain. Edge IDs are
zero-based. Sources in the ER50 research note, xApologies/MK-ULTRA commit
6acaca5811352b8b0cde277e6c9e309421794ed2. No fit or physical claim.
"""
from collections import defaultdict, deque, Counter
from fractions import Fraction as F
from itertools import combinations, product
import sys, json, argparse

def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def number(x):
    check(type(x) in (int,str),'use exact integers or rational strings')
    return F(x)

def event(x,target):
    if x is None: return None
    check(type(x) is list and len(x) in (2,3) and type(x[0]) is str,'invalid event')
    if len(x)==3: check(type(x[2]) is str,'occurrence tag must be a string')
    pair=(x[0],str(number(x[1])))
    if target=='contacts': return pair[:1]
    if target=='amounts': return pair[1:]
    if target=='decorated':
        check(len(x)==3,'need tag on every event')
        return pair+(x[2],)
    return pair

def model(obj,target='full'):
    check(target in ('full','contacts','amounts','decorated'),'bad target')
    start,final,edges=obj['start'],obj['final'],obj['edges']
    check(type(start) is str and type(final) is dict and type(edges) is list and
          all(type(k) is str and type(v) is str for k,v in final.items()),'invalid graph')
    step=defaultdict(list)
    emit={None:()}
    for i,row in enumerate(edges):
        check(type(row) is list and len(row)==4,'invalid edge')
        x,y,tok,payload=row
        check(type(x) is str and type(y) is str and (tok is None or type(tok) is str),
              'states and nonsilent observation tokens must be strings')
        step[x].append((i,y,tok))
        v=event(payload,target)
        emit[i]=() if v is None else (v,)
    def pairs(x,y):
        for i,a,w in step[x]:
            if w is None: yield (a,y),(i,None)
            else:
                for j,b,z in step[y]:
                    if z==w: yield (a,b),(i,j)
        for j,b,z in step[y]:
            if z is None: yield (x,b),(None,j)
    root=(start,start)
    todo=deque([root])
    seen={root}
    out=defaultdict(list)
    rev=defaultdict(list)
    while todo:
        u=todo.popleft()
        for v,e in pairs(*u):
            out[u].append((v,e))
            rev[v].append((u,e))
            if v not in seen:
                seen.add(v)
                todo.append(v)
    ends=sorted((x,y) for x,y in seen if x in final and y in final and final[x]==final[y])
    check(ends,'no attainable accepted history')
    # A common continuation to an accepting pair, for every live pair.
    tail={v:None for v in ends}
    todo=deque(ends)
    while todo:
        v=todo.popleft()
        for u,e in rev[v]:
            if u not in tail:
                tail[u]=(v,e)
                todo.append(u)
    prev={root:None}
    delay={root:((),())}
    def prefix(u):
        path=[]
        while prev[u] is not None:
            u,e=prev[u]
            path.append(e)
        return path[::-1]
    def replay(u,path):
        while tail[u] is not None:
            u,e=tail[u]
            path.append(e)
        def run(k):
            cur=start
            ids=[]
            obs=[]
            word=[]
            for e in path:
                i=e[k]
                if i is None: continue
                a,b,t,_=edges[i]
                check(a==cur,'witness replay error')
                ids.append(i)
                if t is not None: obs.append(t)
                word.extend(emit[i])
                cur=b
            return ids,obs,final[cur],word
        a,b=run(0),run(1)
        check(a[1:3]==b[1:3],'unequal evidence in witness')
        if a[3]==b[3]: return None
        pos=next((k for k,(x,y) in enumerate(zip(a[3],b[3])) if x!=y),min(len(a[3]),len(b[3])))
        return dict(recoverable=False,target=target,evidence=a[1],terminal=a[2],
                    edge_ids=[a[0],b[0]],words=[a[3],b[3]],first_different_position=pos+1)
    def collision(u,*paths):
        for p in paths:
            ans=replay(u,p)
            if ans is not None: return ans
        raise RuntimeError('no unequal words after replay')
    todo=deque([root])
    accept=set(ends)
    while todo:
        u=todo.popleft()
        x,y=delay[u]
        if u in accept and (x or y):
            return collision(u,prefix(u))
        for v,e in out[u]:
            if v not in tail: continue
            a,b=x+emit[e[0]],y+emit[e[1]]
            k=0
            while k<min(len(a),len(b)) and a[k]==b[k]: k+=1
            d=(a[k:],b[k:])
            if d[0] and d[1]:
                return collision(v,prefix(u)+[e])
            if v not in delay:
                delay[v]=d
                prev[v]=(u,e)
                todo.append(v)
            elif delay[v]!=d:
                return collision(v,prefix(v),prefix(u)+[e])
    return dict(recoverable=True,target=target,live_pairs=len(delay),accepting_pairs=len(ends))

# Fixed ER46 comparison. All directions in this file are bookkeeping.
EDGES=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
READ=(0,1,2,4,9,10)
A=(0,2,4,1)
B=(0,2,4,3)

def components(known):
    g=list(range(12))
    for i,(a,b) in enumerate(EDGES):
        if i in known: continue
        x,y=g[a],g[b]
        g=[x if z==y else z for z in g]
    return g

def cuts(obj):
    d,j=obj['changes'],obj['internal']
    check(type(d) is list and len(d)==12 and type(j) is list and len(j)==6,'need 12 changes and 6 readings')
    b=list(map(number,d))
    q=sum(b)
    for e,num in zip(READ,j):
        u,v=EDGES[e]
        a=number(num)
        b[u]+=a
        b[v]-=a
    g=components(READ)
    check(len(set(g))==len({g[u] for u in A})==4,'cut layout')
    t=[sum(b[i] for i in range(12) if g[i]==g[v]) for v in A]
    check(sum(t)==q,'balance error')
    return dict(net_into_A=str(q),by_contact=list(map(str,t)))

def signatures(role):
    # A count per terminal partition. IDs are local within a bead only.
    z=[]
    for k in range(7):
        counter=Counter()
        for read in combinations(range(len(EDGES)),k):
            g=components(read)
            pts=tuple(g[v] for v in role)
            counter[tuple(pts.index(x) for x in pts)]+=1
        z.append(counter)
    return z

def forest(a,b):
    # Bipartite contact multigraph after contraction. Loops cannot occur.
    part=list(range(8))
    for i,j in zip(a,b):
        u,v=part[i],part[j+4]
        if u==v: return False
        part=[u if x==v else x for x in part]
    return True

def verify_geometry():
    ca,cb=signatures(A),signatures(B)
    counts=[]
    from math import comb
    for k in range(7):
        single=all4=n=0
        for j in range(k+1):
            for a,na in ca[j].items():
                for b,nb in cb[k-j].items():
                    n+=na*nb
                    if len(set(zip(a,b)))==4: single+=na*nb
                    if forest(a,b): all4+=na*nb
        check(n==comb(30,k),'coverage error')
        counts.append((n,single,all4))
    check(all(x[1:]==(0,0) for x in counts[:-1]) and counts[-1][1:]==(105,60),'minimum reading count')
    # Test every coefficient of the 15 internal and four net-contact inputs.
    for k in range(19):
        j=[int(i==k) for i in range(15)]
        f=[int(15+i==k) for i in range(4)]
        d=[0]*12
        for v,r in zip(A,f): d[v]+=r
        for (a,b),v in zip(EDGES,j):
            d[a]-=v
            d[b]+=v
        got=cuts(dict(changes=d,internal=[j[i] for i in READ]))
        check(got['by_contact']==list(map(str,f)),'wrong reconstruction')
    print('Readings k=0..6. Layouts, one unknown crossing, arbitrary net transfers:',counts)
    print('All 19 independent input coefficients recovered.')

def branch(words,observations):
    edges=[]
    for k,(w,o) in enumerate(zip(words,observations)):
        check(len(w)==len(o) and w,'bad test data')
        x='s'
        for i,(a,b) in enumerate(zip(w,o)):
            y='t' if i==len(w)-1 else f'{k}-{i}'
            edges.append([x,y,b,a])
            x=y
    return dict(start='s',final={'t':'same'},edges=edges)

def partitions(n):
    if n==0: yield ()
    else:
        for p in partitions(n-1):
            for c in range(max(p,default=-1)+2):
                yield p+(c,)

def test():
    verify_geometry()
    u,v,w=['1',1],['2',1],['0',-1]
    data=branch([[u,w,v,w],[v,w,u,w]],[['+','-','+','-']]*2)
    ans=model(data)
    check(not ans['recoverable'] and model(data,'amounts')['recoverable'],'lost contact')
    check(not model(data,'contacts')['recoverable'],'lost contact order')
    print('Ordered balance collision, both histories replayed:',ans['words'])
    for ix,row in enumerate(data['edges']): row[2]+=row[3][0]
    check(model(data)['recoverable'],'labeled events')
    data=branch([[u,w],[['1',2],['0',-2]]],[['1','0']]*2)
    check(model(data,'contacts')['recoverable'] and not model(data)['recoverable'],'amount ambiguity')
    data=branch([[u,None],[None,u]],[['a','b']]*2)
    check(model(data)['recoverable'],'delayed equality')
    data['edges'][3][3]=v
    check(not model(data)['recoverable'],'delayed failure')
    data=branch([[['1',1,'a']],[['1',1,'b']]],[['x']]*2)
    check(model(data)['recoverable'] and not model(data,'decorated')['recoverable'],'tag check')
    for event0,expect in [(None,True),(u,False),(['1',0],False)]:
        data=dict(start='s',final={'s':'end'},edges=[['s','s',None,event0],['s','s','a',w]])
        check(model(data)['recoverable']==expect,'silent loop')
    data=dict(start='s',final={'e':'x'},edges=[['s','l','x',u],['s','r','x',None],
        ['l','e','y',None],['r','e','y',u],['s','dead','x',v]])
    check(model(data)['recoverable'],'coaccessible delay')
    data['edges'].extend([['l','l','z',u],['r','r','z',None]])
    check(not model(data)['recoverable'],'loop changes delay')
    # All partitions of four contacts observed during arbitrary finite
    # balanced round trips. Compare to injectivity of the contact coding.
    n=0
    for p in partitions(4):
        obj=dict(start='b',final={'b':'eq'},edges=[])
        for i,c in enumerate(p):
            obj['edges'].extend([['b','a','+'+str(c),[str(i),1]],
                                 ['a','b','-'+str(c),[str(i),-1]]])
        check(model(obj)['recoverable']==(len(set(p))==4),'contact coding')
        n+=1
    check(n==15,'missing partitions')
    print('All 15 contact partitions checked on the finite round-trip model.')
    print('PASS. Mathematical controls only. No physical event map supplied.')

def main():
    ap=argparse.ArgumentParser(description='ER50, read file header for the two input formats.')
    g=ap.add_mutually_exclusive_group()
    g.add_argument('--model')
    g.add_argument('--cuts')
    ap.add_argument('--target',choices=['full','contacts','amounts','decorated'],default='full')
    args=ap.parse_args()
    if args.model is None and args.target!='full': ap.error('--target requires --model')
    if args.model is None and args.cuts is None:
        test()
        return
    try:
        with open(args.model if args.model is not None else args.cuts,encoding='utf-8') as f:
            obj=json.load(f)
        res=model(obj,args.target) if args.model is not None else cuts(obj)
    except (OSError,KeyError,ValueError,TypeError,ZeroDivisionError) as exc:
        ap.error(str(exc))
    print(json.dumps(res,indent=2))
    if res.get('recoverable') is False: sys.exit(1)

if __name__=='__main__':
    main()
