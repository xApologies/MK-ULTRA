"""Audit the archived trace independently of the QMO code."""
import csv,itertools
from pathlib import Path
here=Path(__file__).resolve().parent
rows=list(csv.DictReader((here/'frame_trace.csv').open()))
r={(int(t['n']),int(t['j'])):t for t in csv.DictReader((here.parent/'source/joint_history.csv').open())}
B=((8,5,5),(5,8,8),(5,2,8))
def observe(p):return [B[-v%3][-w%3] for v,w in zip(p,p[1:]+p[:1])]
assert len(rows)==432
for typ,sign in itertools.product(('incoming-first','outgoing-first'),('1','-1')):
    run=[row for row in rows if row['order']==typ and row['sign']==sign]
    p=[(2*j)%6 for j in range(6)]
    assert len(run)==108
    for n in range(18):
        part=run[n*6:n*6+6]
        assert {int(a['site']) for a in part}==set(range(6))
        assert observe(p)==[int(r[n,j]['C_in_units36']) for j in range(6)]
        for i,a in enumerate(part):
            j=int(a['site'])
            assert a['preserved']=='True' and a['native_instance_verified']=='False'
            assert int(a['history_length'])==n*6+i+1 and int(a['update'])==n and int(a['rank'])==i
            old=observe(p)
            assert 'R'+str(p[j])==a['from_state']
            p[j]=(p[j]+1)%6
            assert 'R'+str(p[j])==a['to_state']
            new=observe(p)
            assert [old[j],new[j],old[j-1],new[j-1]]==[int(a[k]) for k in ('pre_sender','post_sender','pre_target','post_target')]
            assert old[j]-new[j]==new[j-1]-old[j-1]==int(a['transfer_units36'])==int(r[n,j]['sent_to_jminus1_units36'])
            if n==2 and j==2:assert old[j]==(8 if typ=='incoming-first' else 5)
        assert observe(p)==[int(r[n,j]['C_out_units36']) for j in range(6)]
    assert sum(int(a['transfer_units36'])>0 for a in run)==72
print('PASS saved QMO receipt audit, 4 runs x 108 frame records, native verification false throughout')
