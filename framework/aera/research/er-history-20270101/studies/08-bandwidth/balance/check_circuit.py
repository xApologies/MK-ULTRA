"""Recover aggregate movements from stock shifts plus the one-turn bound."""
import csv
from pathlib import Path
import sympy as S
src=Path(__file__).resolve().parents[1]/'source'
def read(name):
    with (src/name).open() as f: return list(csv.DictReader(f))
rows=read('joint_history.csv')
C={(int(a['n']),int(a['j'])):int(a['C_in_units36']) for a in rows}
J=range(6)
assert len(C)==108
d=S.Matrix(6,6,lambda j,k:int(k==(j+1)%6)-int(k==j))
assert d.rank()==5 and d.nullspace()==[S.ones(6,1)]
forecast={}
for n in range(18):
    c=S.Matrix([C[n,j] for j in J])
    assert sum(c)==36
    nextc=S.Matrix([C[n,(j-1)%6] for j in J])
    changes=nextc-c
    accum=[0]
    for dc in changes[:-1]:
        accum.append(accum[-1]+dc)
    x=S.Matrix([t-min(accum) for t in accum])
    assert d*x==changes and min(x)==0 and min(c-x)==2
    assert sum(x)==12
    for j in J:
        assert nextc[j]==C[(n+1)%18,j]
        # Unique zero at any declared cut imposes this row for that cut.
        cut=x-x[j]*S.ones(6,1)
        assert d*cut==changes and cut[j]==0
        assert (min(cut)>=0)==((j-n)%3==2)
        forecast[n,j]=x[j]
assert sum(forecast.values())==6*36
# Equality leaves no slack above these lower bounds.
for a in rows:
    n,j=map(int,(a['n'],a['j']))
    assert forecast[n,j]==int(a['sent_to_jminus1_units36'])
    assert forecast[n,j]/C[n,j]==(S.Rational(3,5),S.Rational(3,8),0)[(j-n)%3]
labels=read('strand_history.csv')
for i in range(36):
    word=[a['move_or_wait'] for a in labels if int(a['label'])==i]
    assert word.count('M')==6 and word.count('W')==12
for n,off in enumerate([1,-1]):
    signed=S.Matrix([forecast[n,j]+off for j in J])
    assert d*signed==S.Matrix([C[n+1,j]-C[n,j] for j in J])
    assert all(max(signed[j],0)+max(-signed[(j+1)%6],0)<=C[n,j] for j in J)
print('PASS continuity rank 5, free interval [0,2], all 108 cut tests and 108 one-turn transfers')
print('PASS aggregate signed counterexample when the direction restriction is removed')
