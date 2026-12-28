#!/usr/bin/env python3
"""ER72. Finite orientation evidence, Python 3.10+ standard library.

Run without options for exact controls. --example NAME prints a JSON case.
--case FILE checks it. --basis FILE compares the ER45 --basis JSON with the
archived graph. These controls contain no inferred physical measurements.

mode 'cradle': each region contains 'swaps', a list of diagonal-class changes
(0 or 1), and 'outer', a list of [a,b,bit]. This bit is the evidenced outer
address reversal over steps a+1 through b inclusive, zero-based cuts a < b.
Inner change follows by parity. Requires a common marked frame and admitted
ordered products of independent two-coordinate reversals. No hidden extra
constraints. Across regions no independence or joint count is inferred.

mode 'table': each row is one complete compatible history in the SAME
admitted finite domain, with a unique 'id', a nonempty dict 'views' and a
nonempty dict 'targets' using fixed keys across rows. Values are nonempty
canonical string class labels, already typed and aligned by the caller.
Missing maps are outside the test. Supply all admissible rows, linked across
regions as needed. The table test checks information, not physical realization,
native derivability, invertibility, geometry or completeness of the input.
"""
from pathlib import Path
from collections import defaultdict, deque, Counter
from itertools import product, permutations, combinations
import argparse, json, hashlib

def need(ok, message):
    if not ok:
        raise ValueError(message)

def text_id(x):
    return type(x) is str and bool(x.strip())

def bit(x):
    return type(x) is int and x in (0,1)

def cradle(region):
    need(type(region) is dict and set(region)=={'swaps','outer'}, 'Expected swaps and outer')
    swaps,outer=region['swaps'],region['outer']
    need(type(swaps) is list and swaps and all(map(bit,swaps)), 'Use 0/1 class swaps')
    n=len(swaps)
    edges=[[] for _ in range(n+1)]
    need(type(outer) is list, 'Expected a list of outer observations')
    for row in outer:
        need(type(row) is list and len(row)==3,'Expected [a,b,outer_bit]')
        a,b,t=row
        need(type(a) is type(b) is int and 0<=a<b<=n and bit(t),'Invalid block or change')
        edges[a].append((b,t))
        edges[b].append((a,t))
    # Within each connected component, solve for relative prefix bits.
    rel,comp={},{}
    for root in range(n+1):
        if root in comp:continue
        q=[root]
        comp[root]=root
        rel[root]=0
        while q:
            a=q.pop()
            for b,t in edges[a]:
                v=rel[a]^t
                if b in rel:
                    if v!=rel[b]:
                        return {'status':'inconsistent','possible_assignments':0}
                else:
                    rel[b]=v
                    comp[b]=root
                    q.append(b)
    count=len(set(comp.values()))
    solutions=[]
    for j,s in enumerate(swaps):
        options=[rel[j]^rel[j+1]] if comp[j]==comp[j+1] else [0,1]
        solutions.append([[x,x^s] for x in options])
    return {'status':'unique' if count==1 else 'ambiguous',
            'cut_components':[comp[i] for i in range(n+1)],
            'possible_assignments':2**(count-1),
            'local_options_outer_inner':solutions,
            'minimum_more_outer_bits_if_any_block_available':count-1}

def compare(rows):
    need(type(rows) is list and rows,'Need a nonempty history table')
    names=set()
    for r in rows:
        need(type(r) is dict and set(r)=={'id','views','targets'},'Incomplete history')
        need(text_id(r['id']) and r['id'] not in names,'Missing or duplicate history identifier')
        names.add(r['id'])
        for k in ('views','targets'):
            d=r[k]
            need(type(d) is dict and d and all(text_id(x) and text_id(v) for x,v in d.items()),
                 'Every view and target needs a defined canonical class')
            need(d.keys()==rows[0][k].keys(),'Different domains require alignment before comparison')
    views=list(rows[0]['views'])
    def test(family,target):
        seen={}
        for r in rows:
            key=tuple(r['views'][k] for k in family)
            current=r['targets'][target]
            if key in seen and seen[key][0]!=current:
                return {'pass':False,'collision':[seen[key][1],r['id']]}
            seen[key]=(current,r['id'])
        return {'pass':True,'classes':len(seen)}
    out={}
    for t in rows[0]['targets']:
        results={v:test([v],t) for v in views}
        out[t]={'per_view':results,'every_view':all(x['pass'] for x in results.values()),
                'pooled':test(views,t)}
    # Test factorization on this domain only. A factorization is not an
    # independently evidenced physical or compositional transport.
    maps=[]
    for finer,coarser in permutations(views,2):
        lut={}
        for r in rows:
            word=r['views'][finer]
            y=r['views'][coarser]
            if lut.setdefault(word,y)!=y:break
        else:maps.append([finer,coarser])
    return {'target_recovery':out,'readout_factorizations_on_rows':maps}

def solve(d):
    need(type(d) is dict,'Expected an object')
    if d.get('mode')=='table':
        need(set(d)=={'mode','rows'},'Expected only mode and rows')
        return compare(d['rows'])
    need(d.get('mode')=='cradle' and set(d)=={'mode','regions'},'Expected cradle or table mode')
    parts=d['regions']
    need(type(parts) is dict and parts and all(map(text_id,parts)),'Name each region')
    return {k:cradle(v) for k,v in parts.items()}

def example(name):
    if name=='views':
        return dict(mode='table',rows=[dict(id=f'h{x}{y}',
          views={'diagonal':str(x^y),'outer':str(x),'marked':f'{x}{y}'},
          targets={'swap':str(x^y),'ordered_action':f'{x}{y}'})
          for x,y in product(range(2),repeat=2)])
    obs=[[0,3,0],[0,2,1],[1,3,0]]
    k={'parent':1,'pair':2,'complete':3,'different':3}[name]
    return dict(mode='cradle',regions={'A':dict(swaps=[1,0,1],outer=obs[:k]),
          'B':dict(swaps=[1,0,1],outer=obs[:1 if name=='different' else k])})

def topology():
    local=[(i,(i+1)%9) for i in range(9)]+[(0,9),(2,10),(4,11),(9,10),(10,11),(11,9)]
    edges=local+[(a+12,b+12) for a,b in local]+[(12,0),(14,2),(16,4),(15,1)]
    tree={j+t for j in [1,2,3,4,5,6,7,8,10,11,12] for t in [0,15]}|{31}
    adj=defaultdict(list)
    for j in sorted(tree):
        a,b=edges[j-1]
        adj[a].append((b,j))
        adj[b].append((a,-j))
    paths={12:[]}
    todo=deque([12])
    while todo:
        a=todo.popleft()
        for b,j in adj[a]:
            if b not in paths:
                paths[b]=paths[a]+[j]
                todo.append(b)
    labels=['A1','A2','A3','A4','B1','B2','B3','B4','r1','r2','r3']
    words=[paths[a]+[i]+[-v for v in paths[b][::-1]]
           for i,(a,b) in enumerate(edges,1) if i not in tree]
    result={'edges':[list(e) for e in edges],'root':12,'cycles':dict(zip(labels,words))}
    need(len(paths)==24 and len(edges)==34 and len(words)==11,'Graph size')
    payload=json.dumps(result,sort_keys=True,separators=(',',':')).encode()
    need(hashlib.sha256(payload).hexdigest()=='dc5a6fa1b3db654db870cfea2f0016eb7926f9fde6f2b1e16781929124141c3f',
         'ER45 control drift')
    return result

def reduce_word(seq):
    stack=[]
    for x in seq:
        if stack and stack[-1]==-x:stack.pop()
        else:stack.append(x)
    return stack

# Permutation convention. mul(h,g) acts by g first, then h.
def mul(h,g):
    return tuple(h[j] for j in g)

def inv(g):
    return tuple(g.index(i) for i in range(len(g)))

def blocks(seq):
    records={}
    for i in range(len(seq)):
        R=(0,1,2)
        for j in range(i,len(seq)):
            R=mul(seq[j],R)
            records[i,j+1]=R
    return records

def controls():
    need(__debug__,'Run without -O')
    graph=topology()
    for side,want in [('A',[31,10,13,14,15,-10,-31]),('B',[25,28,29,30,-25])]:
        raw=sum((graph['cycles'][side+str(i)] for i in (2,3,4)),[])
        assert reduce_word(raw)==want
    print('ER45 graph matched. Both three-loop words reduce to the rooted core circuits.')
    group=list(permutations(range(3)))
    catalogue=[(seq,blocks(seq)) for seq in product(group,repeat=3)]
    for (x,y,z),rec in catalogue:
        H,L,R=rec[0,3],rec[0,2],rec[1,3]
        assert mul(inv(R),H)==x and mul(H,inv(L))==z and mul(L,inv(x))==y
    print(len(catalogue),'ordered triple inversions passed, including noncommuting actions.')
    edges=list(combinations(range(4),2))
    outcomes=Counter()
    for mask in range(64):
        keep=[e for j,e in enumerate(edges) if mask&(1<<j)]
        # Independent computation of connectivity by repeated reachability.
        reach=[{x} for x in range(4)]
        for _ in range(4):
            for a,b in keep:
                reach[a]|=reach[b]
                reach[b]|=reach[a]
        components=len(set(map(min,reach)))
        observed=defaultdict(list)
        for seq,rec in catalogue:
            observed[tuple(rec[e] for e in keep)].append(seq)
        for seqs in observed.values():
            assert len(seqs)==6**(components-1)
            for j in range(3):
                assert len({s[j] for s in seqs})==(1 if j+1 in reach[j] else 6)
        outcomes[components]+=1
    assert outcomes=={1:38,2:19,3:6,4:1}
    print('All 64 block masks passed. 38 determine every local action in the free three-step model.')
    allsteps=list(product(range(2),repeat=2))
    classes=0
    for mask in range(64):
        keep=[e for j,e in enumerate(edges) if mask&(1<<j)]
        groups=defaultdict(list)
        for seq in product(allsteps,repeat=3):
            swaps=tuple(a^b for a,b in seq)
            bits=tuple(sum(s[0] for s in seq[a:b])%2 for a,b in keep)
            groups[swaps,bits].append(seq)
        for (swaps,bits),seqs in groups.items():
            result=cradle(dict(swaps=list(swaps),outer=[[a,b,t] for (a,b),t in zip(keep,bits)]))
            assert result['possible_assignments']==len(seqs)
            for j,choices in enumerate(result['local_options_outer_inner']):
                assert set(map(tuple,choices))=={s[j] for s in seqs}
            classes+=1
    print(classes,'distinct Cradle observation classes reconciled across all masks.')
    for name,count in [('parent',4),('pair',2),('complete',1)]:
        assert all(row['possible_assignments']==count for row in solve(example(name)).values())
    a,b=solve(example('different')).values()
    assert [a['possible_assignments'],b['possible_assignments']]==[1,4]
    assert cradle({'swaps':[0],'outer':[[0,1,1],[0,1,0]]})['status']=='inconsistent'
    rec=example('views')
    r=solve(rec)
    assert len(r['readout_factorizations_on_rows'])==2
    for row in rec['rows']:del row['views']['marked']
    r=solve(rec)['target_recovery']['ordered_action']
    assert r['pooled']['pass'] and not r['every_view']
    # One label fixed does not force a permutation. Two distinct labels do in S3.
    by_probe=defaultdict(list)
    for x,y in product(group,repeat=2):
        by_probe[mul(y,x),x[0],y[0]].append((x,y))
    assert Counter(map(len,by_probe.values()))=={1:24,2:6}
    for (_,v,_),solutions in by_probe.items():
        assert (v==0)==(len(solutions)==2)
    bad=[{},dict(mode='table',rows=[]),dict(mode='table',rows=[{'id':'missing'}]),
         dict(mode='cradle',regions={})]
    for a in ([0,4,0],[1,1,0],[0,2,2],[True,1,1]):
        d=example('parent')
        d['regions']['A']['outer']=[a]
        bad.append(d)
    for r in bad:
        try:solve(r)
        except ValueError:continue
        raise AssertionError('Bad input accepted')
    print('36 two-step probe assignments, five examples, inconsistency and eight rejections passed.')
    print('PASS. ER72 checks finite premises. No native carrier, closure rule or measured fields inferred.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--case',type=Path)
    g.add_argument('--example',choices=['parent','pair','complete','different','views'])
    g.add_argument('--basis',type=Path)
    a=p.parse_args()
    try:
        if a.example:result=example(a.example)
        elif a.case:result=solve(json.loads(a.case.read_text(encoding='utf-8-sig')))
        elif a.basis:
            supplied=json.loads(a.basis.read_text(encoding='utf-8-sig'))
            need(all(supplied[k]==v for k,v in topology().items()),'Different ER45 graph')
            result='PASS. All 34 edge directions and 11 based loops agree with ER45.'
        else:
            controls()
            raise SystemExit(0)
        print(json.dumps(result,indent=2))
    except (ValueError,TypeError,KeyError,OSError) as e:
        p.error(str(e))
