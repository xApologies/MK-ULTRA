"""Compare the structural forecast to the prior finite History, without wrap in time."""
from pathlib import Path
import csv,runpy
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(__file__).resolve().parent
d=runpy.run_path(str(base/'local_predict.py'))
with (base.parent/'input'/'joint_history.csv').open() as f:
    rows={(int(r['n']),int(r['j'])):r for r in csv.DictReader(f)}
assert len(rows)==108
X={k:int(r['H_over_h']) for k,r in rows.items()}
x,y=s.symbols('x y',positive=True)
A=2/x+y*x**2
C=(A-y-1-x)/9
tested=0
for n in range(2,16):
    for i in range(6):
        local={t:{j:X[n+t,(i+j)%6] for j in ((0,1) if t in (-2,1) else (-1,0,1,2))} for t in range(-2,2)}
        def gap(t):return local[t][0]-local[t][1]
        if gap(1)!=0:continue
        assert gap(-1)*gap(0)!=0
        # The reference orbit has identically zero work. This is a conditional input.
        b,r=map(s.sqrt,d['read'](local,(0,0)))
        assert (b,r)==(1,1)
        Y=d['advance'](r,b,gap(0),A,y,C)
        Ynext=d['advance'](Y,r,gap(1),A,y,C)
        assert s.factor(Y-x)==0 and s.factor(Ynext-1)==0
        # Consult the bridge labels only after the forecast. They give no numerical x.
        assert [rows[n+t,i]['Q'] for t in (-1,0,1,2)]==['1','1','0','1']
        tested+=1
assert tested==28
print('PASS 28 finite History forecasts of weak and following strong labels, no time wrap')
print('LIMIT zero work is a model input here. No independent native work measurement exists in these rows.')
