"""Checks on ordered records, without inferring their physical availability."""
from itertools import product, permutations, combinations
from graphlib import TopologicalSorter, CycleError
def increments(cuts):
    out=[]
    for before,after in zip(cuts,cuts[1:]):
        if set(before)!=set(after):raise LookupError("missing or rekeyed relation")
        new={}
        for key,old in before.items():
            nxt=after[key]
            if old is None or nxt is None:raise LookupError("unknown History")
            if nxt[:len(old)]!=old:raise ValueError("broken prefix")
            new[key]=nxt[len(old):]
        out.append(new)
    return out

def must_fail(action,error):
    try:action()
    except error:return
    raise AssertionError("logical guard failed")

x=('P','level','b1','s','X')
y=('P','level','b0','t','Y')
old={x:('a',), y:('c',)}
word=[{x:('b',),y:()},{x:(),y:('d',)},{x:('e',),y:('f',)}]
def replay(initial,word):
    cuts=[initial]
    for delta in word:
        cuts.append({e:cuts[-1][e]+delta[e] for e in initial})
    return cuts
assert increments(replay(old,word))==word
must_fail(lambda:increments([old,{x:('a',)}]),LookupError)
must_fail(lambda:increments([old,{x:None,y:()}]),LookupError)
must_fail(lambda:increments([old,{x:('b','a'),y:('c',)}]),ValueError)
must_fail(lambda:increments([old,{('P','level','s','b1','X'):('a',),y:('c',)}]),LookupError)
count=0
for length in range(6):
    for slots in product(product(range(3),repeat=2),repeat=length):
        w=[{e:tuple((i,e,j) for j in range(m)) for e,m in zip((x,y),row)} for i,row in enumerate(slots)]
        assert increments(replay(old,w))==w
        count+=1
assert count==66430
print('PASS Exact suffix inverse on',count,'traces with zero to two entries per relation per interval. Missing reads, reversed roles and broken prefixes rejected.')
def merge(records):
    data={}
    origins={}
    g=TopologicalSorter()
    for view,facts,order in records:
        for key,payload in facts.items():
            origins.setdefault(key,[]).append(view)
            d=data.setdefault(key,{})
            for k,v in payload.items():
                if k in d and d[k]!=v:raise ValueError("common field conflict")
                d[k]=v
            g.add(key)
        for u,v in order:
            assert u in facts and v in facts
            g.add(v,u)
    g.prepare()
    return data,origins,records
a=('path',1,'p')
b=('path',2,'p')
A=('A',{a:{'X':'b'},b:{'X':'e'}},[(a,b)])
B=('B',{a:{'X':'b'},b:{'Y':'f'}},[])
d,o,raw=merge([A,B])
assert len(d)==2 and o[a]==['A','B'] and d[b]=={'X':'e','Y':'f'} and raw==[A,B]
must_fail(lambda:merge([A,('B',{a:{'X':'c'}},[])]),ValueError)
must_fail(lambda:merge([A,('B',B[1],[(b,a)])]),CycleError)
V=range(4)
edges=list(permutations(V,2))
orders=[set(combinations(row,2)) for row in permutations(V)]
ok=0
for bits in product((0,1),repeat=len(edges)):
    E={e for e,i in zip(edges,bits) if i}
    try:merge([('given',{v:{} for v in V},E)])
    except CycleError:acyclic=False
    else:acyclic=True
    assert any(E<=D for D in orders)==acyclic
    ok+=acyclic
assert ok==543
print('PASS Occurrence merge retains both origins and distinct revisits. Payload conflict and cycle rejected. Of 4096 directed loop-free graphs on four sites, 543 allow a strict order.')
# An idempotent projection onto just the final logs collapses different interval assignments.
traces=[replay(old,w) for w in (word,[word[1],word[0],word[2]])]
def close(trace):return [trace[-1]]
assert close(traces[0])==close(traces[1]) and increments(traces[0])!=increments(traces[1])
assert all(close(close(t))==close(t) for t in traces)
assert not ({'v1'} & {'v2'}) and {'v1','v3'} & {'v2','v3'}=={'v3'}
print('PASS Projection and parent-version controls. Equal final records can hide different update intervals.')

