"""Check the saved outputs with no external imports. The replay script tests the original modules."""
import csv
from pathlib import Path
from itertools import product
from collections import Counter
base=Path(__file__).resolve().parents[1]
a={(int(r['n']),int(r['j'])):r for r in csv.DictReader((base/'source/joint_history.csv').open())}
rows=list(csv.DictReader((base/'qmo/trace.csv').open()))
assert len(rows)==432
for seed,parity in product((-1,1),repeat=2):
 t=[r for r in rows if int(r['seed'])==seed and int(r['parity'])==parity]
 assert len(t)==108
 for i,r in enumerate(t):
    n,k=divmod(i,6)
    assert int(r['n'])==n and int(r['rank'])==k
    if k==0:
        x=[int(a[n,j]['C_in_units36']) for j in range(6)]
    j=sorted(range(6),key=lambda j:(1,0,2)[(j-n)%3])[k]
    assert int(r['mark'])==j
    prefix='p' if seed*parity**j==1 else 'm'
    assert r['old']==prefix+str((2*j+n)%6) and r['new']==prefix+str((2*j+n+1)%6)
    assert int(r['history_size'])==i+1 and (r['geometry_preserved'],r['native_verified'])==('True','False')
    assert (x[j],x[j-1])==(int(r['donor_before']),int(r['receiver_before']))==(8,5)
    d=int(r['debit'])
    assert d==int(a[n,j]['sent_to_jminus1_units36'])
    x[j]-=d;x[j-1]+=d
    if k==5:assert x==[int(a[n,j]['C_out_units36']) for j in range(6)]
 assert Counter(r['debit'] for r in t)=={'3':72,'0':36}
print('PASS 432 frame rows, 72 positive and 36 phase-only per sign pattern. All sender and receiver opening pairs are (8,5) on this schedule.')
