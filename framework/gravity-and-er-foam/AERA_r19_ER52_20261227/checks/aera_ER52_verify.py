#!/usr/bin/env python3
"""aera ER52. Finite, pointwise reconstruction. Python 3.10+, standard library.
With no options run exact controls. With --case FILE read an explicit JSON
catalog. Example
{"closure":{"x":"x","z":"x"},
 "rows":[{"id":"h","input":"u","target":"x","allowed":["x","z"],
          "witness":"A:s2>B:s2|run1|position1|+a|certificate1"}]}
Use a complete catalog for one matched sector. Each row stands for one
admitted context. Values are opaque nonempty strings with equality on the
declared representation. 'input' is the full inherited argument. 'target'
is the independently prescribed next closed state. 'allowed' contains every
admissible candidate before applying closure from this context, after any
matched type, chirality, event or other local constraints. 'witness' is the
exact desired occurrence record or a whole serialized word. Use null for
certified absence only. An unresolved entry is missing evidence and must not
be silently entered as null. The audit never supplies that answer to a map.
Optional 'extra' on ALL rows gives the accessible additional corridor reading.
Optional top-level 'before' maps every candidate state to an independent
witness reading (string or null). This constrains PrimeObs BEFORE closure.
Optional top-level 'response' gives a total string readout of candidate states
to check whether all choices would give the same response for a fixed input.
The return object distinguishes feasibility, uniqueness, the pure closed
representative, and postclosure recoverability. If no lift exists the
readout comparisons only describe the proposed observations. No recovery
test authenticates a witness. Local conditions only. Global consistency,
all transition contexts, and the actual observations must be supplied.
Exit codes with --case: 0 if some map exists and exact recovery from the
closed target alone succeeds, 1 if either fails, 2 for invalid data. A unique
map is a separate field. No values are fitted and no network access is used.
Source xApologies/MK-ULTRA 6acaca5811352b8b0cde277e6c9e309421794ed2.
"""
import argparse
from itertools import product
import json
from math import prod
from pathlib import Path
import sys

def require(ok,message):
    if not ok: raise ValueError(message)

def label(x): return type(x) is str and bool(x.strip())

def unpack_pairs(pairs):
    d={}
    for k,v in pairs:
        require(k not in d,'duplicate JSON field '+k)
        d[k]=v
    return d

def recover(rows,keys):
    seen={}
    for r in rows:
        key=tuple(r[k] for k in keys)
        if key in seen and seen[key]['witness']!=r['witness']:
            return dict(exact=False,collision=[seen[key]['id'],r['id']],common=list(key))
        seen[key]=r
    return dict(exact=True,distinct_readings=len(seen))

def audit(obj):
    require(type(obj) is dict and {'rows','closure'} <= set(obj)
            <= {'rows','closure','before','response'},'bad catalog fields')
    c,rows=obj['closure'],obj['rows']
    require(type(c) is dict and c and all(label(x) and label(y) and y in c
                    and c[y]==y for x,y in c.items()),'need a total idempotent closure')
    for key in ('before','response'):
        if key in obj:
            d=obj[key]
            require(type(d) is dict and set(d)==set(c) and all(label(y) or
                    (key=='before' and y is None) for y in d.values()),'bad '+key)
    require(type(rows) is list and rows and all(type(r) is dict for r in rows),
            'need nonempty list of admitted contexts')
    fields={'id','input','target','witness','allowed'}
    if 'extra' in rows[0]: fields.add('extra')
    inputs={}
    names=set()
    for r in rows:
        require(set(r)==fields and all(label(r[k]) for k in fields-{'witness','allowed'})
                and r['target'] in c and r['id'] not in names,'invalid or duplicate row')
        names.add(r['id'])
        require(label(r['witness']) or r['witness'] is None,'invalid witness')
        a=r['allowed']
        require(type(a) is list and all(label(x) and x in c for x in a)
                and len(set(a))==len(a),'bad allowed list')
        inputs.setdefault(r['input'],[]).append(r)
    sets={}; bare={}; reasons={}
    for u,rs in inputs.items():
        y=rs[0]['target']
        err=[]
        if any(r['target']!=y for r in rs): err.append('different closed targets')
        if any(c[r['target']]!=r['target'] for r in rs): err.append('target not closed')
        if not err: bare[u]=y
        options=set(c)
        for r in rs:
            options.intersection_update(z for z in r['allowed'] if c[z]==r['target']
                and ('before' not in obj or obj['before'][z]==r['witness']))
        if not options:
            reasons[u]=err or ['no common admitted representative']
        sets[u]=sorted(options)
    count=prod(len(v) for v in sets.values())
    b=len(bare)==len(inputs)
    ans=dict(closed_equation=b,closed_representative=bare if b else None,
             representative_allowed=b and all(y in sets[u] for u,y in bare.items()),
             candidates=sets,obstructions=reasons,maps=count,unique=(count==1),
             input_recovery=recover(rows,['input']),closed_recovery=recover(rows,['target']))
    if 'extra' in fields:
        ans['joint_recovery']=recover(rows,['target','extra'])
    if 'response' in obj:
        ans['response_options']={u:sorted({obj['response'][z] for z in vals})
                                  for u,vals in sets.items()} if count else None
        ans['response_unique_given_input']=all(len(v)==1 for v in
                                   ans['response_options'].values()) if count else None
    return ans

def controls():
    # Exhaustively enumerate 3-state closures, all target pairs, all subsets
    # of locally allowed states and the two possible equal-input partitions.
    pts=('a','b','c')
    subsets=[[x for x,bit in zip(pts,mask) if bit] for mask in product((0,1),repeat=3)]
    tested=0; n=0; classes=[0,0,0]
    for images in product(pts,repeat=3):
        c=dict(zip(pts,images))
        if any(c[c[x]]!=c[x] for x in c):continue
        n+=1
        for a,b,l,m,v in product(pts,pts,subsets,subsets,('u','v')):
            rs=[dict(id='one',input='u',target=a,allowed=l,witness='left'),
                dict(id='two',input=v,target=b,allowed=m,witness='right')]
            r=audit(dict(closure=c,rows=rs))
            keys=list(dict.fromkeys(['u',v]))
            def maps():
                for vals in product(pts,repeat=len(keys)):
                    f=dict(zip(keys,vals))
                    if c[f['u']]==a and c[f[v]]==b:
                        yield f
            base=list(maps())
            good=[f for f in base if f['u'] in l and f[v] in m]
            require(r['closed_equation']==bool(base),'closed existence')
            require(r['maps']==len(good) and r['unique']==(len(good)==1),'count')
            require(r['representative_allowed']==any(f['u']==a and f[v]==b
                         for f in good),'representative')
            require(r['closed_recovery']['exact']==(a!=b),'decoding')
            tested+=1; classes[min(len(good),2)]+=1
    print('Closures:',n,'catalogs:',tested,'zero / one / multiple maps:',classes)
    # Exercise supplementary evidence, prescribed readings, two inputs and
    # reopening. The witness strings denote distinct occurrences.
    c={'x':'x','z':'x'}
    rs=[dict(id='first',input='u',target='x',allowed=list(c),witness='first|+a',extra='j1'),
        dict(id='later',input='v',target='x',allowed=list(c),witness='later|+b',extra='j2')]
    obj=dict(closure=c,rows=rs,response=c)
    t=audit(obj)
    require(t['maps']==4 and not t['closed_recovery']['exact'] and
            t['joint_recovery']['exact'] and t['response_unique_given_input'],'separate log')
    obj['response']={'x':'lo','z':'hi'}
    require(audit(obj)['response_unique_given_input'] is False,'response ambiguity')
    obj['before']={'x':'first|+a','z':'later|+b'}
    t=audit(obj)
    require(t['unique'] and not t['representative_allowed'] and
            not t['closed_recovery']['exact'],'unique preclosure with late loss')
    rs[1]['input']='u'
    require(audit(obj)['maps']==0,'inherited collision')
    print('PASS. Finite mathematical checks only. No native law or gravity claim.')

def main():
    p=argparse.ArgumentParser(description='aera ER52. The script header gives the JSON schema.')
    p.add_argument('--case',type=Path)
    a=p.parse_args()
    if a.case is None: controls();return 0
    try:
        out=audit(json.loads(a.case.read_text(encoding='utf-8-sig'),object_pairs_hook=unpack_pairs))
        print(json.dumps(out,sort_keys=True,indent=2))
        return 0 if out['maps'] and out['closed_recovery']['exact'] else 1
    except (OSError,ValueError) as e:
        print(json.dumps(dict(error=str(e))),file=sys.stderr)
        return 2
if __name__=='__main__':sys.exit(main())
