"""ER23. Exact checks for finite additive tables of Persistence contributions.

Python 3.10 or newer, standard library only. Run without arguments for
the tests in the note. An optional JSON file can hold one or more beads.

    python aera_ER23_verify.py
    python aera_ER23_verify.py records.json

Example input (illustrative amounts only)
{
  "example": {
    "depths": {"0": 1, "1": 1},
    "sources": {"c0": "3/4", "c2": "1/2", "c4": "3/4"},
    "allowed": {"0": ["c0","c2","c4"], "1": ["c0","c2","c4"]}
  }
}

Give exact integers, fraction strings or decimal strings. Each bead is
checked independently. Supply every allowed pair explicitly. The only
constraints are the two families of totals, nonnegativity and forbidden
pairs. Use a finite profile or a closed depth window with matching source
totals. A certified tail can be another row if meaningful. Each returned
interval is sharp separately. Endpoints need not be jointly attainable.
No share is chosen among alternatives. Signed histories are a separate
calculation. This does not infer the admissibility of physical states.
"""
import argparse
from collections import deque
from fractions import Fraction as Q
import json
from pathlib import Path

def require(condition, message):
    if not condition:
        raise ValueError(message)

def amount(x):
    require(type(x) in (str,int,Q), 'Use an integer, a fraction string or a decimal string.')
    q=Q(x)
    require(q>=0,'Negative amount in an additive table')
    return q

def send(cap,start,end,limit):
    """Return maximum routed amount up to limit and residual capacities."""
    residual={}
    neighbors={}
    for (u,v),w in cap.items():
        neighbors.setdefault(u,[]).append(v)
        neighbors.setdefault(v,[]).append(u)
        residual[u,v]=w
        residual.setdefault((v,u),Q(0))
    sent=Q(0)
    while sent<limit:
        pred={start:None}
        queue=deque([start])
        while queue and end not in pred:
            u=queue.popleft()
            for v in neighbors.get(u,[]):
                if v not in pred and residual[u,v]>0:
                    pred[v]=u
                    queue.append(v)
        if end not in pred:
            break
        delta=limit-sent
        v=end
        while v!=start:
            u=pred[v]
            delta=min(delta,residual[u,v])
            v=u
        v=end
        while v!=start:
            u=pred[v]
            residual[u,v]-=delta
            residual[v,u]+=delta
            v=u
        sent+=delta
    return sent,residual

def analyze(depths,sources,allowed):
    """Exact coordinate ranges by residual circulation, no arbitrary split."""
    require(isinstance(depths,dict) and isinstance(sources,dict) and
            isinstance(allowed,dict) and depths and sources,'Expected named totals and support')
    rows={('depth',i):amount(v) for i,v in depths.items()}
    cols={('source',j):amount(v) for j,v in sources.items()}
    require(set(allowed)==set(depths),'One allowed list per depth required')
    total=sum(rows.values())
    require(total==sum(cols.values()),'Mismatched depth and address totals')
    cap={('start',u):x for u,x in rows.items()}
    cap.update({(v,'finish'):x for v,x in cols.items()})
    pairs=[]
    for u in rows:
        permitted=allowed[u[1]]
        require(isinstance(permitted,list) and len(set(permitted))==len(permitted)
                and set(permitted)<=set(sources),'Invalid address list')
        for v in cols:
            if v[1] in permitted:
                cap[u,v]=min(rows[u],cols[v])
                pairs.append((u,v))
    sent,r=send(cap,'start','finish',total)
    require(sent==total,'No allocation consistent with these totals and allowed pairs')
    ranges={u[1]:{v[1]:[str(0),str(0)] for v in cols} for u in rows}
    flex=0
    for u,v in pairs:
        x=r[v,u]
        # Increasing this entry requires returning the same amount from
        # column to row along other edges. Decreasing reverses this route.
        rest={}
        for i,j in pairs:
            if (i,j)!=(u,v):
                rest[i,j]=r[i,j]
                rest[j,i]=r[j,i]
        lo=x-send(rest,u,v,x)[0]
        hi=x+send(rest,v,u,r[u,v])[0]
        require(0<=lo<=x<=hi<=cap[u,v],'Bound failure')
        ranges[u[1]][v[1]]=[str(lo),str(hi)]
        flex+=int(lo!=hi)
    return {'unique':flex==0,'variable_entries':flex,'bounds':ranges}

def signed_changes(profiles,tags):
    """Sum signed changes by supplied event tag. Keep joint events separate."""
    require(len(tags)+1==len(profiles) and profiles[0],'One tag per transition')
    n=len(profiles[0])
    require(all(len(row)==n for row in profiles),'Use aligned profiles')
    p=[[amount(x) for x in row] for row in profiles]
    changes={}
    for left,right,tag in zip(p,p[1:],tags):
        require(isinstance(tag,str) and tag,'Explicit tag required, including joint or unresolved')
        entry=changes.setdefault(tag,[Q(0)]*n)
        for d in range(n):
            entry[d]+=right[d]-left[d]
    require(all(p[0][d]+sum(row[d] for row in changes.values())==p[-1][d] for d in range(n)),
            'Endpoint conservation failed')
    return changes

def tests():
    origins=['c0','c2','c4']
    depths={'0':1,'1':1}
    t=dict(zip(origins,[Q(3,4),Q(1,2),Q(3,4)]))
    example=[[Q(1,2),Q(1,4),Q(1,4)],[Q(1,4),Q(1,4),Q(1,2)]]
    require(example!=example[::-1],'Expected distinct tables')
    for a in [example,example[::-1]]:
        require(list(map(sum,a))==list(depths.values()) and list(map(sum,zip(*a)))==list(t.values()),'Totals')
    full={i:origins for i in depths}
    bounds=analyze(depths,t,full)
    require(bounds['variable_entries']==6,'Expected six variable entries')
    for i,p in depths.items():
        for j,s in t.items():
            require(bounds['bounds'][i][j]==[str(max(0,p+s-2)),str(min(p,s))],'Interval')
    print('Two different tables with the same margins verified. Both have source totals 3/4, 1/2, 3/4.')
    print('Exact possible ranges with unrestricted support',bounds['bounds'])
    cycle=analyze(depths,t,{'0':['c0','c2'],'1':origins})
    require(cycle['variable_entries']==4,'Cycle test')
    restricted={'0':['c0','c2'],'1':['c2','c4']}
    tree=analyze(depths,t,restricted)
    require(tree['unique'] and tree['bounds']['0']['c0']==['3/4','3/4'],'Tree test')
    # A declared cycle can include edges that are impossible at the given margins.
    z=analyze({'0':1,'1':1,'2':1},{'a':1,'b':1,'c':1},
              {'0':['a','b'],'1':['a','b','c'],'2':['a']})
    require(z['unique'],'Forced zeros')
    try:
        analyze({'0':1,'1':1},{'a':1,'b':1},{'0':['a'],'1':['a']})
    except ValueError as exc:
        require('No allocation' in str(exc),'Unexpected error')
    else:
        raise ValueError('Infeasible support passed')
    print('Unique tree, forced-zero and infeasible examples verified.')
    # Conditional example, not an assignment to a bead.
    ph=[[0,0],['1/2','1/4'],['1/4','3/4'],[1,1]]
    net=signed_changes(ph,['c0','joint','c4'])
    require(net['joint']==[-Q(1,4),Q(1,2)],'Joint changes')
    require(sum(sum(v) for v in net.values())==2,'Signed changes')
    print('Signed increments and separate joint contribution verified.')
    # Verify ER21 site-source support independently of depth coordinates.
    supports=[['c0'],['c0','c2'],['c2'],['c2','c4'],['c4'],['c4'],['c4'],['c0'],['c0']]
    ring=analyze({i:len(s) for i,s in enumerate(supports)},{'c0':4,'c2':3,'c4':4},dict(enumerate(supports)))
    require(ring['unique'],'Site support test')
    print('ER21 nine-site support gives a unique table with consistent fixed margins.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('file',type=Path,nargs='?')
    arg=p.parse_args()
    if arg.file is None:
        tests()
    else:
        data=json.loads(arg.file.read_text(encoding='utf8'),parse_float=str)
        require(isinstance(data,dict) and data,'Supply a mapping from beads to records')
        print(json.dumps({name:analyze(**r) for name,r in data.items()},indent=2))
