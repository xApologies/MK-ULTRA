#!/usr/bin/env python3
"""aera ER67. Exact finite tests of passive transport and concentration.
Python 3.10+ with assertions enabled. Run without flags for self-tests.
--example A, B, coarse or screen prints a JSON record. --case FILE checks one.
Base xApologies/MK-ULTRA main 8826b077f0eed91e2238322916ed31e74cc9416b.
The ER66 premise being tested is passive averaging with compatible containment.

Optional --numerical runs an independent LP check with SciPy (HiGHS).
Internal A and B denote the note's ExtraC and VolLoss limits respectively.
Required 'before', 'after': arrays of [native containment, continuity AMOUNT].
Use integers or exact fraction strings. Containment must be strictly positive.
Record all inputs, retained portions, and departures once. Both totals must match.
Use a common physical refinement and comparable additive units for physical use.
Optional 'compression_budget' B: total positive pre-minus-post containment
by destination. Optional 'residual_budget' A: total positive content mismatch.
Both default to zero. An optional 'allocation' is a rectangular array U[i][j]
of old volumes assigned from each input i to each output j, with exact row sums.
The unrestricted answer concerns existence of a plan, NOT the actual history.
It assumes divisible occupancy, every route available, net signed corrections
at outputs and no intermediate constraints. It even allows new output volume
with no old volume assigned there. Check a supplied plan independently of
these general bounds, and retain any additional native constraints separately.
Strictly passive here means no correction in either account. Compression
can change density while preserving carried content. The residual cannot
distinguish omitted records from selective transport or identify a physical force.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json
import argparse


def check(ok, why):
    if not ok:
        raise ValueError(why)


def rational(x):
    check(type(x) in (str, int, F), "expected integer or exact rational string")
    z = F(x)
    check(z >= 0, "negative quantity")
    return z


def cells(data):
    check(isinstance(data, (tuple, list)) and data, "missing cell records")
    result = []
    for row in data:
        check(isinstance(row, (tuple, list)) and len(row)==2, "use [volume, amount]")
        v, c = map(rational, row)
        check(v > 0, "zero volume")
        result.append((v, c))
    return result


def totals(x):
    return tuple(sum(row, F(0)) for row in zip(*x))


def pos(x):
    return max(F(0), x)


def excess(x, t):
    return sum((pos(c-t*v) for v, c in x), F(0))


def thresholds(x, y):
    return sorted({F(0)} | {c/v for v, c in x+y})


def requirements(x, y, A, B):
    check(totals(x)==totals(y), "content or containment total differs")
    tests = [(r, excess(y,r)-excess(x,r)) for r in thresholds(x,y)]
    minimum = max(g-r*B for r,g in tests)
    required = max([F(0)] + [(g-A)/r for r,g in tests if r])
    return dict(compatible_at_budgets=minimum<=A, passive_possible=all(g<=0 for r,g in tests),
                min_residual_at_given_compression=minimum,
                min_compression_at_given_residual=required,
                threshold_changes=[dict(r=r,change=g,shortfall=pos(g-A-r*B)) for r,g in tests])


def measure(x, y, U):
    """Evaluate a particular portion assignment, independently of existence."""
    check(isinstance(U,(list,tuple)) and len(U)==len(x), "allocation row count")
    V, C = [F(0)]*len(y), [F(0)]*len(y)
    for (v,c),row in zip(x,U):
        check(isinstance(row,(list,tuple)) and len(row)==len(y), "allocation column count")
        row = list(map(rational,row))
        check(sum(row)==v, "bad input volume sum")
        for j,u in enumerate(row):
            V[j] += u
            C[j] += u*c/v
    details = []
    for j,(w,m) in enumerate(y):
        b,q = V[j]-w, m-C[j]
        d = C[j]/V[j] if V[j] else None
        if V[j]:
            check(w*(m/w-d)==q+d*b, "local identity")
        details.append(dict(old_volume=V[j], carried=C[j], compression=b,
                            residual=q, mean_in=d, density_out=m/w,
                            volume_ratio=w/V[j] if V[j] else None))
    A = sum(pos(r["residual"]) for r in details)
    B = sum(pos(r["compression"]) for r in details)
    return dict(residual=A, compression=B, receivers=details)


def analyze(obj):
    check(isinstance(obj,dict) and {"before","after"}<=set(obj)<=
          {"before","after","allocation","compression_budget","residual_budget"}, "case fields")
    x,y = cells(obj["before"]),cells(obj["after"])
    A,B = rational(obj.get("residual_budget",0)),rational(obj.get("compression_budget",0))
    out = dict(scope="One unrestricted endpoint problem. Physical attribution requires independent evidence.",
               residual_budget=A, compression_budget=B,
               unrestricted=requirements(x,y,A,B))
    if "allocation" in obj:
        w = measure(x,y,obj["allocation"])
        w['meets_budgets'] = w['compression'] <= B and w['residual'] <= A
        out['specific_allocation'] = w
        check(not w['meets_budgets'] or out['unrestricted']['compatible_at_budgets'], "criterion conflict")
    return out


def example(name):
    if name=='screen':
        return dict(before=[[1,v] for v in (1,2,2,6)],after=[[1,v] for v in (1,1,4,5)])
    if name=='coarse':
        return dict(before=[[9,24]],after=[[1,2]]*3+[[1,3]]*6)
    # ER64 shared-scale records reinterpreted on ER66's conditional cell basis.
    # The embedded core, listed first here, is merely permuted as in ER64.
    check(name in ("A","B"),"example")
    core=[2,4,6] if name=="A" else [4]*3
    old=[[1,v] for v in core]+[[9,24]]
    end=[[1,v] for v in core[::-1]]+[[1,2]]*3+[[1,3]]*6
    U=[[int(j==2-i) for j in range(12)] for i in range(3)]
    U.append([0]*3+["3/4"]*3+["9/8"]*6)
    return dict(before=old,after=end,allocation=U,compression_budget="3/4")


def mixed_control(g,s,a):
    """Fractions for hidden detail, volume change and selective redistribution."""
    check(g+s+a==1 and min(g,s,a)>=0, "mixture")
    r = F(8,3)
    old, U = [], []
    if g:
        old.extend([(3*g,6*g),(6*g,18*g)])
        U.extend([[g]*3+[0]*6,[0]*3+[g]*6])
    if s+a:
        old.append((9*(s+a),24*(s+a)))
        U.append([a+s*F(3,4)]*3+[a+s*F(9,8)]*6)
    x = cells(old)
    y = cells([[1,2]]*3+[[1,3]]*6)
    w = measure(x,y,U)
    G = excess(x,r)-excess(cells([[9,24]]),r)
    assert G==2*g and w['residual']==2*a and w['compression']==F(3,4)*s
    assert G+w['residual']+r*w['compression']==2
    claim = requirements(x,y,2*a,F(3,4)*s)
    assert claim['compatible_at_budgets'] and claim['min_residual_at_given_compression']==2*a
    assert claim['min_compression_at_given_residual']==F(3,4)*s


def limited_deformation(name):
    """Exact endpoint deformation witnesses. Group unit cells at equal
    density together. Splitting the grouped output equally realizes all sites."""
    if name=='A':
        x=cells([[1,2],[1,4],[1,6],[9,24]])
        # Four outputs at density two, six at three, one at four and one at six.
        y=cells([[4,8],[6,18],[1,4],[1,6]])
        U=[[1,0,0,0],[0,'3/8','5/8',0],[0,0,'3/40','37/40'],
           ['9/4','99/16','63/160','27/160']]
        lo,hi=F(32,35),F(16,13)
    else:
        x=cells([[3,12],[9,24]])
        y=cells([[3,6],[6,18],[3,12]])
        U=[[0,'1/2','5/2'],['9/4',6,'3/4']]
        lo,hi=F(12,13),F(4,3)
    res=measure(x,y,U)
    ratios=[o["volume_ratio"] for o in res["receivers"]]
    assert res['residual']==0 and res['compression']==F(3,4)
    assert min(ratios)==lo and max(ratios)==hi
    r=F(8,3)
    low=[(v,c) for v,c in y if c/v<r]
    high=[(v,c) for v,c in y if c/v>r]
    # Exactly 3/4 more old volume is needed for the high group than its
    # final volume, and the low group has 3/4 less old volume than final.
    gap=(excess(y,r)-excess(x,r))/r
    assert gap==F(3,4)
    assert totals(high)[0]/(totals(high)[0]+gap)==lo
    assert totals(low)[0]/(totals(low)[0]-gap)==hi
    return U


def two_by_two(x,y,A,B):
    """Independent test. Intersect eight half-planes in the two fractions
    of input 1 and 2 sent to output 1. The unit square makes this compact.
    If nonempty it has at least one vertex, including segments and points."""
    h=[(1,0,1),(-1,0,0),(0,1,1),(0,-1,0)]
    for k,limit in enumerate([B,A]):
        u,v = x[0][k],x[1][k]
        target = y[0][k]
        h.extend([(u,v,target+limit),(-u,-v,limit-target)])
    for (a,b,c),(p,q,r) in combinations(h,2):
        det=a*q-b*p
        if det:
            s=F(c*q-b*r)/det
            t=F(a*r-c*p)/det
            if all(u*s+v*t<=w for u,v,w in h):
                return True
    return False


def controls():
    check(__debug__, "enable assertions")
    r=F(8,3)
    for name in ('A','B'):
        rec=example(name)
        out=analyze(rec)
        assert out["specific_allocation"]["meets_budgets"]
        assert out["specific_allocation"]["compression"]==F(3,4)
        assert out["specific_allocation"]["residual"]==0
        limited_deformation(name)
        for i in range(25):
            a=F(i,12)
            b=(2-a)/r
            req=requirements(cells(rec['before']),cells(rec['after']),a,b)
            assert req['min_residual_at_given_compression']==a
            assert req['min_compression_at_given_residual']==b
    print("50 exact tradeoff points and both extreme volume-ratio constructions passed.")
    n=0
    for i in range(25):
        for j in range(25-i):
            mixed_control(F(i,24),F(j,24),F(24-i-j,24))
            n+=1
    print(n,"hidden-detail, compression and redistribution mixtures passed.")
    count=ok=0
    budgets=[(F(0),F(0)),(F(1,3),F(0)),(F(0),F(1,4)),(F(2,5),F(1,3))]
    for i,j in product(range(1,4),repeat=2):
        for a,b in product(range(4),repeat=2):
            x=cells([[i,i*a],[j,j*b]])
            V,C=totals(x)
            for w in range(1,int(V)):
                for m in range(int(C)+1):
                    y=cells([[w,m],[V-w,C-m]])
                    for A,B in budgets:
                        result=requirements(x,y,A,B)['compatible_at_budgets']
                        assert result==two_by_two(x,y,A,B), (x,y,A,B)
                        count+=1
                        ok+=int(result)
    print(count,"two-input comparisons:",ok,"feasible and",count-ok,"infeasible. No disagreements.")
    e=example("screen")
    x,y=cells(e["before"]),cells(e["after"])
    assert sum(c*c/v for v,c in x)==45 and sum(c*c/v for v,c in y)==43
    assert excess(x,2)==4 and excess(y,2)==5 and not analyze(e)["unrestricted"]["passive_possible"]
    assert excess(cells([[9,24]]),r)==0 and excess(cells(example('coarse')['after']),r)==2
    z=example("A")
    z["allocation"][-1][-1]="1/8"
    for bad in [z,{"before":[[0,3]],"after":[[1,3]]},
                {"before":[[1,2]],"after":[[1,3]]},
                {"before":[[1,3]],"after":[[2,3]]},
                {"before":[[1,3]],"after":[[1.0,3]]}]:
        try: analyze(bad)
        except ValueError: continue
        raise AssertionError("invalid record accepted")
    print("PASS. ER67 exact arithmetic and scope controls.")



def numerical_check():
    """Optional independent LP with a reproducible finite control set.
    Python 3.11+ and SciPy with HiGHS. Uses floats only for this comparison."""
    import random
    from scipy.optimize import linprog
    seed = random.Random(67261228)
    tested = 0
    worst = 0.0
    for _ in range(512):
        n,m=seed.randint(3,6),seed.randint(3,6)
        vol,content=seed.randint(10,30),seed.randint(10,45)
        def divide(t, k):
            p=[0]+sorted(seed.sample(range(1,t),k-1))+[t]
            return [v-u for u,v in zip(p,p[1:])]
        x=cells(list(zip(divide(vol,n),divide(content,n))))
        y=cells(list(zip(divide(vol,m),divide(content,m))))
        # Variables are fractions of each donor going to each target, positive
        # content residual bounds and positive volume-loss bounds respectively.
        nv=n*m+2*m
        eqs=[]
        for i in range(n):
            row=[0]*nv
            row[i*m:(i+1)*m]=[1]*m
            eqs.append(row)
        lhs,rhs=[],[]
        for j,(w,c) in enumerate(y):
            l=[0]*nv
            k=[0]*nv
            for i,(vi,ci) in enumerate(x):
                l[i*m+j]=-int(ci)
                k[i*m+j]=int(vi)
            l[n*m+j]=-1
            k[n*m+m+j]=-1
            lhs.extend([l,k])
            rhs.extend([-int(c),int(w)])
        lhs.append([0]*(n*m+m)+[1]*m)
        limit=requirements(x,y,F(0),F(0))['min_compression_at_given_residual']
        for B in (F(0), F(1,4), limit/2, limit):
            obj=[0]*(n*m)+[1]*m+[0]*m
            res=linprog(obj,A_ub=lhs,b_ub=rhs+[float(B)],A_eq=eqs,b_eq=[1]*n,
                        bounds=(0,None),method='highs')
            check(res.success,"LP solve")
            err=abs(float(requirements(x,y,F(0),B)['min_residual_at_given_compression'])-res.fun)
            check(err<1e-8,'numerical check failed')
            worst=max(err,worst)
            tested+=1
    print(tested,"independent numerical comparisons. Max absolute error:",worst)



def strict(items):
    check(len(dict(items))==len(items),"duplicate JSON field")
    return dict(items)


def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    g=p.add_mutually_exclusive_group()
    g.add_argument('--case',type=Path)
    g.add_argument('--numerical',action='store_true')
    g.add_argument('--example',choices=('A','B','coarse','screen'))
    a=p.parse_args()
    try:
        if a.numerical:
            numerical_check()
        elif a.example:
            print(json.dumps(example(a.example),indent=2))
        elif a.case:
            record=json.loads(a.case.read_text(encoding='utf-8'),object_pairs_hook=strict)
            print(json.dumps(analyze(record),indent=2,default=str))
        else:
            controls()
    except (ImportError,OSError,KeyError,TypeError,ValueError,ZeroDivisionError) as err:
        p.error(str(err))


if __name__=='__main__':
    main()
