"""Exact arithmetic for the reconstructed H2 gate. Optional argument: the pinned checkout."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import csv,hashlib,sys
import sympy as s

if not __debug__:
    raise RuntimeError('Enable assertions')

def zero(x):
    assert s.cancel(s.expand(x)) == 0, x

def contribution(k,h,r,v,d):
    """Numerator at a supported cell. Inputs can be exact real numbers."""
    return k*(h-d)-(1-r)*k**2-k*max(k-v,0)

def gate(cells):
    """Rows contain candidate, recovery, resistance, vacancy, penalty.
    Caller checks support against any implementation guard separately."""
    G=sum(contribution(*row) for row in cells)
    T=sum(row[0] for row in cells)
    if T<=0:
        raise ValueError("Unsupported map")
    return G>0,G/T

def verify():
    k,h,r,v,d,ov=s.symbols('k h r v d ov',real=True)
    a,c,b=s.symbols('a c b', positive=True)
    t=Q(10,16)
    q=1-b*a/(a+c)*(1-t)
    zero(1-b+b*(a*t+c)/(a+c)-q)
    zero(q-t-(1-t)*(1-b*a/(a+c)))
    zero((1-q)-b*a*(1-t)/(a+c))
    zero(q.subs({a:s.Rational(1,10), c:s.Rational(11,100), b:s.Rational(1,2)})-s.Rational(51,56))
    print('PASS first R4 map contrast, symbolic mixture and archived fraction correspondence')

    lo=k*(h-d)-(1-r)*k**2
    hi=lo-k*(k-v)
    zero(s.diff(lo,k,2)+2*(1-r))
    zero(s.diff(hi,k,2)+2*(2-r))
    zero((s.diff(hi,k)-s.diff(lo,k)).subs(k,v)+v)
    zero(lo.subs(k,v)-hi.subs(k,v))
    zero(lo.subs({h:1,r:1,d:0})-k)
    zero(lo.subs({h:1,r:1})-k*(1-d))
    zero((1+1+1+(1-d)+1+1)/6-(1-d/6))
    # A common positive denominator multiplies each of the four means.
    x,y=s.symbols('x y',positive=True)
    f=s.symbols('h:2 r:2 d:2 o:2')
    H,R,D,O=(f[i:i+2] for i in range(0,8,2))
    mean=lambda a,b:(x*a+y*b)/(x+y)
    M=mean(*H)-mean(*D)-mean(x*(1-R[0]),y*(1-R[1]))-mean(*O)
    num=sum(K*(H[i]-D[i]-(1-R[i])*K-O[i]) for i,K in enumerate([x,y]))
    zero((x+y)*M-num)
    # The R5 margin plus the other nonnegative terms gives the slack in each R6 inequality.
    costs=s.symbols('cost:3',nonnegative=True)
    margin=h-sum(costs)
    for i in range(3):
        zero((h-costs[i])-margin-sum(c for j,c in enumerate(costs) if i!=j))
    print('PASS R5 weighted numerator, control invariance, R6 gate identities and piecewise concavity')

    # Derivative extrema on the two [0,1] triangles. Multiaffine in h,r and
    # affine in k,v for fixed h,r, so testing each vertex is exact.
    bounds=[]
    for expr,vertices in [(lo,((0,0),(0,1),(1,1))),(hi,((0,0),(1,0),(1,1)))]:
        slope=s.diff(expr,k).subs(d,0)
        for H0,R0,(K0,V0) in product((0,1),(0,1),vertices):
            bounds.append(slope.subs({h:H0,r:R0,k:K0,v:V0}))
    assert min(bounds)==-4 and max(bounds)==1
    assert Q(1,2)/4==Q(1,8)
    print('PASS one-sided slope extrema and finite exclusion bound')

# Reported decimal strings are observations only. No value here is supplied to the update.
ledger_rows=(
('0.05508333443678765','0.03622078106280815','0.5990767463913047','0.0','0.5077726308917089'),
('0.052199898638965396','0.03580219199506728','0.6053712837875282','0.0','0.5173691931534956'),
('0.05096118737986194','0.03562717548219353','0.6085402920143584','0.0','0.5219519291523029'))
def ledger(root=None):
    if root is not None:
        f=Path(root)/'framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/LEDGER/R0_R7_three_cycle_metrics.csv'
        assert hashlib.sha256(f.read_bytes()).hexdigest()=='89937445406eeec3a7988f2a2a93106d64a172c918ec78f46b64cfb9fefff8de'
        with f.open() as data:
            rows={(int(row['cycle']),row['metric']):row['value'] for row in csv.DictReader(data)}
        metrics=('elastic_strain_weighted','bandwidth_overload_weighted','recoverability_weighted','chirality_overconstraint_weighted','recoverability_margin')
        for i,vals in enumerate(ledger_rows,1):
            assert tuple(rows[i,z] for z in metrics)==vals
            assert rows[i,'selected_pair_corridor']==rows[i,'pair_corridor_survives']=='1.0'
        print('PASS supplied ledger digest, quantities and all three decisions')
    for row in ledger_rows:
        strain,over,rec,d,margin=map(Q,row)
        assert d==0 and rec-strain-over-d>Q(1,2) and margin>Q(1,2)
    print('PASS reported and independently recomputed margins exceed one half on all three archived cycles')

if __name__=='__main__':
    verify()
    ledger(sys.argv[1] if len(sys.argv)>1 else None)
