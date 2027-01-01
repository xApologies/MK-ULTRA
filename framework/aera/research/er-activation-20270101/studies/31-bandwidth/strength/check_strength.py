"""Test the two silent orders, event support and normalization. No selection law supplied."""
from pathlib import Path
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import csv, hashlib, sys
if not __debug__:raise RuntimeError('Keep assertions enabled')
root=Path(__file__).resolve().parents[1]
data=root/'input'/'all_steps.csv'
assert hashlib.sha256(data.read_bytes()).hexdigest()=='1bc9a9cec729fc13fe6a64afe4e5f784ab18146d0d8427f869e0221156782cbd'
T=defaultdict(dict)
stocks={}
with data.open(encoding='utf8',newline='') as f:
    for row in csv.DictReader(f):
        q=row['phase_before']
        i=int(row['mark'])
        assert i not in T[q]
        nxt=q[:i]+str((int(q[i])-1)%3)+q[i+1:]
        T[q][i]=(int(row['debit']),nxt)
        c=tuple(map(int,row['stocks_before'].split()))
        assert c==stocks.setdefault(q,c)
for q in T:
    for i,(d,r) in T[q].items():
        c=list(stocks[q]);c[i]-=d;c[i-1]+=d
        assert tuple(c)==stocks[r]
assert T['220220']=={0:(0,'120220'),3:(0,'220120')}
assert T['120220']=={0:(3,'020220'),3:(0,'120120')}
assert T['220120']=={0:(0,'120120'),3:(3,'220020')}
assert T['120120']=={0:(3,'020120'),3:(3,'120020')}

def words(q='012012',path=''):
    if len(path)==12:
        yield path
        return
    for i,(_,r) in T[q].items():
        if str(i) not in path[6*(len(path)//6):]:
            yield from words(r,path+str(i))
def trace(path):
    q='012012'; phases=[q];inputs=[];paid=[]
    for m in path:
        d,q=T[q][int(m)]
        phases.append(q)
        inputs.append(stocks[q])
        if d:paid.append((m,d,stocks[q]))
    return phases,inputs,paid

W=set(words())
U={w[:-2] for w in W if w.endswith('03')}
assert len(W)==400 and len(U)==120 and U=={w[:-2] for w in W if w.endswith('30')}
assert '1043252154' in U
for u in U:
    L,R=trace(u+'03'),trace(u+'30')
    assert L[0][:11]==R[0][:11] and L[0][10:]==['220220','120220','120120']
    assert R[0][10:]==['220220','220120','120120']
    assert L[1:]==R[1:] and len(L[2])==8
    assert {w[10:] for w in W if w.startswith(u)}=={'03','30'}
    assert all(F(d,36)==F(1,12) for _,d,_ in L[2])
print('PASS 120 paired prefixes with identical stock samples and paid records, two intermediate offers, same return.')

# Multi-affine identities on the entire unit cube follow from its vertices.
for p,q,r,s in product(range(2),repeat=4):
    diff=p+(1-p)*r-(1-q)*s
    assert diff==p*(1-r)+q*s+r-s
    assert diff==p+q-1+(1-p)*r+(1-q)*(1-s)
    if r==s:assert diff==p*(1-r)+q*r and min(p,q)<=diff<=max(p,q)
for a,o,c in product(range(2),repeat=3):
    assert o+(1-o-c)*a==a+(1-a)*o-a*c
print('PASS first-payment and conditional activation identities by multi-affine interpolation.')

# Optional QMO replay. Exercise the single-successor support limit with a
# unique normalized row. The missing alternative is never given a fake mass.
if len(sys.argv)>1:
    src=Path(sys.argv[1]).resolve()/'api/gr-qmo/mk43_integration/configuration_lift.py'
    assert hashlib.sha256(src.read_bytes()).hexdigest()=='c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84'
    sys.path.append(str(src.parent))
    import configuration_lift as Q
    nodes=tuple('R'+str(i) for i in range(6))
    A={nodes[i]:{nodes[(i+1)%6]:F(1)} for i in range(6)}
    cfg={j:Q.Configuration(j,True,F(1)) for j in nodes}
    for i,j in enumerate(nodes):
        k=nodes[(i+1)%6]
        primary={name:dict(row) for name,row in A.items()}
        primary[j][k]=0
        try:Q.validate_kernel(primary)
        except ValueError as exc:assert str(exc)=='Source primitive row conservation must already hold'
        else:raise AssertionError('Removed primitive mass was repaired')
        for allowed in (True,False):
            guards={name:True for name in Q.GUARDS}
            guards['bandwidth']=allowed
            ev=Q.Event((j,k),k,'one marked advance','conditional guard contrast',guards)
            try:
                out=Q.configuration_row(A,j,cfg,{j:F(1)},[ev],realization_source='Single-successor control')
                assert allowed and out['normalizer']==1 and out['kernel_row']=={k:F(1)}
            except Q.UndefinedLift:
                assert not allowed
    print('PASS pinned QMO single-successor rows. Removing the only primitive mass is invalid. Excluding its event makes the lift undefined.')
