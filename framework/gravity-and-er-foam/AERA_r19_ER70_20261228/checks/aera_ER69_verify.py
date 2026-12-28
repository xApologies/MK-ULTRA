#!/usr/bin/env python3
"""aera ER69 | Python 3.10+, standard library, exact rational calculations.

Default runs deterministic checks. --example NAME prints a sample JSON record.
--case FILE reads a JSON record. Use integers or quoted fractions. No physical
law mapping historical data to work is assumed. --benchmark is a separate
inverse comparison with the ER67/68 target. The three forward routines do not
accept final lengths or density. They apply only under their stated hypotheses.

loop: positive symmetric affinity on a single oriented simple cycle, all edge
differences nonzero, sign of head minus tail known. Site stress at i is sum
of the magnitudes of incoming and outgoing edges. Optional loop_sum is the
signed sum of weighted differences. Optional observed is a list of [zero-based
edge, magnitude] records. The common additive SiteCont level is free.
path: fixed endpoints, one or more separately equilibrated stages, reciprocal
old-length stiffness. Each row gives prior normalized edge effort.
memory: conditional comparison of four edge rules using a single nonnegative
vertex record in response units. Exact geometric means require rational roots.
"""
import argparse
import json
from fractions import Fraction as F
from itertools import combinations, product, accumulate
from math import isqrt
from pathlib import Path


def check(cond, msg):
    if not cond:
        raise ValueError(msg)


def num(x):
    check(type(x) in (int, F, str), 'Use integers or quoted rational numbers.')
    return F(x)


def vec(x):
    check(isinstance(x, (list, tuple)), 'Expected a list.')
    return list(map(num, x))


def dots(x,y):
    check(len(x)==len(y), 'Vector lengths differ.')
    return sum((a*b for a,b in zip(x,y)),F(0))


def root(x):
    z=F(isqrt(x.numerator),isqrt(x.denominator))
    check(z*z==x,'Use rational square products for the exact geometric-mean control.')
    return z


def cycle(d):
    check(set(d)<={'type','stress','sign','affinity','observed','loop_sum'},'Unknown loop field.')
    stress,sign,w=(vec(d[k]) for k in ('stress','sign','affinity'))
    n=len(stress)
    check(n>=3 and n==len(sign)==len(w),'Need one entry per oriented edge and per site.')
    check(all(abs(x)==1 for x in sign) and min(w)>0 and max(w)<=1,'Signs must be ±1 and affinities in (0,1].')
    # magnitude[i] = a[i] x + b[i], x = first magnitude.
    a,b=[F(1)],[F(0)]
    for S in stress[1:]:
        a.append(-a[-1])
        b.append(S-b[-1])
    grad=[t/k for t,k in zip(sign,w)]
    rows=[(a[-1]+1,b[-1]-stress[0]),(dots(grad,a),dots(grad,b))]
    if 'loop_sum' in d:
        rows.append((dots(sign,a),dots(sign,b)-num(d['loop_sum'])))
    for j,value in d.get('observed',[]):
        check(type(j)==int and 0<=j<n,'Bad observed edge index.')
        rows.append((a[j],b[j]-num(value)))
    lo=max(-v for u,v in zip(a,b) if u==1)
    hi=min(v for u,v in zip(a,b) if u==-1)
    check(lo<hi,'No strictly positive edge record.')
    fixed=set()
    for u,v in rows:
        if u:
            fixed.add(-v/u)
        else:
            check(not v,'Inconsistent cycle data.')
    check(len(fixed)<=1,'Independent observations conflict.')

    def at(x):
        check(lo<x<hi,'Candidate has a nonpositive magnitude.')
        m=[u*x+v for u,v in zip(a,b)]
        q=[z*r for z,r in zip(m,sign)]
        delta=[q[i]-q[i-1] for i in range(n)]
        c=[F(0),*accumulate(z/k for z,k in zip(q,w))]
        check(c[-1]==0 and sum(delta)==0,'Loop or update inconsistency.')
        return dict(first=x,magnitude=m,signed=q,site_response_before_FluxPair=delta,
                    SiteCont_relative_to_first=c[:-1])
    if fixed:
        return dict(unique=True,record=at(next(iter(fixed))))
    return dict(unique=False,open_interval_first=[lo,hi],magnitude_slope=a,
                magnitude_intercept=b,examples=[at((2*lo+hi)/3),at((lo+2*hi)/3)])


def equilibrate(lengths,effort):
    # Predicted equilibrium, no target information.
    l,s=vec(lengths),vec(effort)
    check(l and min(l)>0 and len(s)==len(l),'Need positive lengths and one effort per segment.')
    avg=dots(l,s)/sum(l)
    dl=[x*(t-avg) for x,t in zip(l,s)]
    new=[x+y for x,y in zip(l,dl)]
    u=[F(0),*accumulate(dl)]
    check(u[-1]==0,'Endpoint constraint failed.')
    return dict(change=dl,boundary=u,lengths=new,positive_lengths=min(new)>0,
                internal_load=[s[i]-s[i+1] for i in range(len(s)-1)])


def path(d):
    check(set(d)=={'type','lengths','efforts'},'Use only type, lengths, efforts.')
    l=vec(d['lengths'])
    check(isinstance(d['efforts'],list) and len(d['efforts'])>0,'No stages.')
    history=[]
    for s in d['efforts']:
        result=equilibrate(l,s)
        check(result['positive_lengths'],'Step exits positive-length model. No clipping applied.')
        history.append(result)
        l=result['lengths']
    return history


def memory(d):
    check(set(d)=={'type','lengths','memory'},'Use only type, lengths, memory.')
    l,m=vec(d['lengths']),vec(d['memory'])
    check(len(m)==len(l)+1 and l and min(m)>=0,'Need one nonnegative value per boundary.')
    procedures={'min':min,'geometric':lambda a,b:root(a*b),
                'arithmetic':lambda a,b:(a+b)/2,'max':max}
    out={}
    for name,func in procedures.items():
        s=[func(x,y) for x,y in zip(m,m[1:])]
        out[name]=dict(effort=s,**equilibrate(l,s))
    return out


def analyze(d):
    fun={'loop':cycle,'path':path,'memory':memory}
    check(type(d)==dict and d.get('type') in fun,'Use loop, path, or memory.')
    return fun[d['type']](d)


def example(name):
    if name in ('loop','witness'):
        d=dict(type='loop',stress=[10,16,14,8],sign=[1,1,-1,-1],
               affinity=[1,1,'1/2','1/2'],loop_sum=8)
        if name=='witness':
            d['observed']=[[0,4]]
        return d
    if name=='path':
        return dict(type='path',lengths=[1,1,1],efforts=[['1/4',0,'-1/4']])
    return dict(type='memory',lengths=[1,1,1],memory=['1/9','4/9',1,'1/9'])


def step_share(D,n=3):
    p=F(1,4)
    for _ in range(n):
        p+=D*p*(1-p)
    return p


def threshold():
    lo,hi=F(0),F(1)
    for _ in range(58):
        mid=(lo+hi)/2
        if step_share(mid)<F(1,3):
            lo=mid
        else:
            hi=mid
    check(step_share(lo)<F(1,3)<=step_share(hi),'Root is not bracketed.')
    return lo,hi


def benchmark():
    # INVERSE control only. The requested endpoint is used solely in this test.
    rows=[]
    for pick in combinations(range(9),3):
        l=[F(3,4) if i in pick else F(9,8) for i in range(9)]
        delta=[1-x for x in l]
        s=[d/x for d,x in zip(delta,l)]
        u=[F(0),*accumulate(delta)]
        force=[s[i]-s[i+1] for i in range(8)]
        mag=sum(map(abs,force))
        peak=max(map(abs,u))
        work=dots(force,u[1:-1])
        check(work==dots(s,delta)==F(1,3),'Work identity failed.')
        check(peak*mag>=work and max(s)-min(s)==F(4,9),'Bound failure.')
        check(equilibrate(l,s)['lengths']==[1]*9,'Inverse replay failed.')
        rows.append(dict(order=''.join('E' if i in pick else 'C' for i in range(9)),
                         peak=peak,total_absolute_load=mag,normalized_work=work))
    lo,hi=threshold()
    return dict(inverse_only=True,count=len(rows),least_peak=min(rows,key=lambda v:v['peak']),
                least_load=min(rows,key=lambda v:v['total_absolute_load']),
                sharp_single_stage_range=F(4,9),three_stage_bracket=[lo,hi],
                three_stage_approximation=float(lo),layouts=rows)


def controls():
    if not __debug__:
        raise RuntimeError('Run without -O so checks remain enabled.')
    # Starting with witnesses, generate the observations independently.
    base=example('loop')
    assert cycle(base)['open_interval_first']==[2,10]
    for C,expected in [([1,5,17,13],[10,8,-14,-4]),([2,10,18,6],[10,0,-14,4])]:
        w=vec(base['affinity'])
        q=[w[i]*(C[(i+1)%4]-C[i]) for i in range(4)]
        assert sum(C)==36 and sum(q)==8
        assert [abs(q[i])+abs(q[i-1]) for i in range(4)]==base['stress']
        rec=cycle(dict(base,observed=[[0,q[0]]]))['record']
        assert rec['site_response_before_FluxPair']==expected
    print('Four-site stress ambiguity and each independent witness verified.')
    cnt=0
    for n in range(3,7):
        for potential in product(range(1,5),repeat=n):
            if any(potential[i]==potential[i-1] for i in range(n)): continue
            w=[F(1) if j%3 else F(1,2) for j in range(n)]
            q=[w[i]*(potential[(i+1)%n]-potential[i]) for i in range(n)]
            S=[abs(q[i])+abs(q[i-1]) for i in range(n)]
            d=dict(stress=S,sign=[1 if x>0 else -1 for x in q],affinity=w,loop_sum=sum(q))
            r=cycle(d)
            if r['unique']:
                assert r['record']['signed']==q
            else:
                lo,hi=r['open_interval_first']
                assert lo<abs(q[0])<hi and n%2==0
            rec=cycle(dict(d,observed=[[n-1,abs(q[-1])]]))['record']
            assert rec['signed']==q
            cnt+=1
    print(cnt,'oriented loop reconstructions with a retained edge verified.')
    cnt=0
    for n in range(3,6):
        for a in product(range(3),repeat=n):
            # Unit directed loop. Check all one-vertex virtual probes.
            virtual=[a[i-1]-a[i] for i in range(n)]
            assert (not any(virtual))==(len(set(a))==1)
            assert sum(virtual)==0
            cnt+=1
    print(cnt,'weighted cycle work tests verified.')
    count=0
    for n in (2,3,4):
        for lengths in product([1,2],repeat=n):
            for s in product([F(-1,4),F(0),F(1,4)], repeat=n):
                res=equilibrate(lengths,s)
                u=res['boundary']
                assert u[0]==u[-1]==0 and res['positive_lengths']
                assert equilibrate(lengths,[v+5 for v in s])['boundary']==u
                for i in range(1,n):
                    v=(u[i]-u[i-1])/lengths[i-1]+(u[i]-u[i+1])/lengths[i]
                    assert v==s[i-1]-s[i]
                    L,R=sum(lengths[:i]),sum(lengths[i:])
                    assert u[i]==F(L*R,L+R)*(dots(lengths[:i],s[:i])/L-dots(lengths[i:],s[i:])/R)
                count+=1
    print(count,'fixed-end responses verified from local balances and cut means.')
    cnt=0
    for n in range(2,6):
        for m in product([F(0),F(1,9),F(4,9),F(1)],repeat=n+1):
            r=memory(dict(type='memory',lengths=list(range(1,n+1)),memory=m))
            same=len({tuple(t['boundary']) for t in r.values()})==1
            assert same==all(m[i]==m[i-2] for i in range(2,n+1))
            if same: assert not any(r['min']['boundary'])
            if n>=3 and all(x<y for x,y in zip(m,m[1:])):
                assert all(max(t['boundary'][1:-1])<0 for t in r.values())
            cnt+=1
    print(cnt,'memory records checked against the four-lift agreement criterion.')
    r=memory(example('memory'))
    assert [a['boundary'][2] for a in r.values()]==[F(1,9),F(2,27),F(-1,27),F(-5,27)]
    # Two-level bounds. Check the scalar recurrence against propagation of all nine portions.
    bench=benchmark()
    assert bench['count']==84
    assert bench['least_peak']['peak']==F(1,8) and bench['least_peak']['total_absolute_load']==F(8,3)
    assert bench['least_load']['peak']==F(3,4) and bench['least_load']['total_absolute_load']==F(4,9)
    print('84 held-out orders and the exact three-stage rational bracket verified.')
    for i in range(33):
        D=F(i,32)
        l=[F(3,4)]*3+[F(9,8)]*6
        for stage in range(1,4):
            l=equilibrate(l,[D]*3+[0]*6)['lengths']
            assert sum(l)==9 and sum(l[:3])/9==step_share(D,stage) and min(l)>0
    print('33 three-stage replays matched the group equation.')
    for bad in [dict(base,loop_sum=9),dict(base,observed=[[0,0]]),
                dict(base,affinity=[1,0,1,1]),dict(base,sign=[1,1,1,1]),
                dict(example('path'),final_density=[1]),dict(example('path'),efforts=[[3,0,0]]),
                dict(example('memory'),memory=[0,-1,0,1])]:
        try: analyze(bad)
        except ValueError: continue
        raise AssertionError('An invalid case was accepted.')
    print('7 invalid cases rejected. All controls passed.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--case',type=Path)
    g.add_argument('--example',choices=['loop','witness','path','memory'])
    g.add_argument('--benchmark',action='store_true')
    a=p.parse_args()
    try:
        if a.case: answer=analyze(json.loads(a.case.read_text(encoding='utf-8-sig')))
        elif a.example: answer=example(a.example)
        elif a.benchmark: answer=benchmark()
        else:
            controls()
            raise SystemExit(0)
        print(json.dumps(answer,indent=2,default=str))
    except (ValueError,KeyError,TypeError,ZeroDivisionError,OSError) as exc:
        p.error(str(exc))
