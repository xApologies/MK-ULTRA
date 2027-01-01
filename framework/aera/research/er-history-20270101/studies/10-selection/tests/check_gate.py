"""Test the historical isolated pair branch, using exact arithmetic and every order."""
from fractions import Fraction as F
from itertools import permutations,product
from collections import Counter
from pathlib import Path
import csv
base=Path(__file__).resolve().parents[1]
records={(int(r['n']),int(r['j'])):r for r in csv.DictReader((base/'source/joint_history.csv').open())}
J=range(6)
# All signs compatible with a common positive gain on the first sender of every chain over 3 rounds.
cases=[]
for signs in product([-1,1],repeat=6):
    products=set(signs[j]*signs[j-1] for j in J)
    if len(products)==1:
        p,=products
        cases.append((signs,p,F(4,2-p)))
assert len(cases)==4
assert {k for s,p,k in cases}=={F(4),F(4,3)}
for n in range(18):
    role=[(j-n)%3 for j in J]
    opening=[int(records[n,j]['C_in_units36']) for j in J]
    target=[int(records[n,j]['C_out_units36']) for j in J]
    high=[records[n,(j-1)%6]['bond_to_jplus1']=='high' for j in J]
    assert high==[r!=2 for r in role]
    # Enumerate with only the isolated gap and required positive historical product.
    for signs,p,k in cases:
        masks=Counter()
        for order in permutations(J):
            x=opening.copy();done=set();need=[];pairs=[]
            for j in order:
                t=(j-1)%6
                co=F(1 if t in done else -1,2)
                b=k*(1+signs[j]*signs[t]*co)/2
                response=b*(x[j]-x[t])
                a=int(records[n,j]['sent_to_jminus1_units36'])
                pairs.append((x[j]-x[t],co,a))
                if a:
                    if response!=a:break
                    assert b==1 and (x[j],x[t])==(8,5)
                elif response!=0:
                    assert not high[j]
                    need.append(response)
                x[j]-=a;x[t]+=a;done.add(j)
            else:
                assert x==target
                assert set(pairs) <= {(3,-F(1,2),3),(3,F(1,2),0),(0,-F(1,2),0)}
                assert all(a==g*int(c<0) for g,c,a in pairs)
                demand={(1+p*c)/2 for g,c,a in pairs if a}
                forbid={(1+p*c)/2 for g,c,a in pairs if g and not a}
                assert len(demand)==len(forbid)==1
                assert min(demand)==1/k and max(forbid)==1-1/k
                assert (max(forbid)<min(demand))==(p==-1)
                assert all(v==(9 if p==1 else 1) for v in need)
                assert all(order.index(j)<order.index((j-1)%6)<order.index((j-2)%6) for j in J if role[j]==1)
                masks[len(need)]+=1
        assert masks=={1:2,2:18},(n,p,masks)
print('PASS 64 signs tested for a common first-sender response. 4 survive. All 18 updates x 4 cases x 720 orders checked.')
print('PASS per case 20 timed orders, 2 requiring one suppressed response and 18 requiring two. No always-on live pair law.')
print('PASS the sign of the live cosine separates all unequal-gap marks. If activity equals affinity, only the alternating branch passes the threshold order test.')
# Use the archived shell model only within its stated scope.
k=F('0.12')
assert k==F(3,25)
for a in [5,8]:
    assert a*k<3
assert 8*k==F(24,25) and 8*k/36==F(2,75)<F(1,12)
assert (8-5)*k==F(9,25)
assert 4*(1-(1-2*k)**5)<3<=4*(1-(1-2*k)**6)
print('PASS archived R2 exposure bound on an 8-unit donor is 24/25 of one displayed unit. Six fixed-pair substeps necessary even with segregated inputs.')
