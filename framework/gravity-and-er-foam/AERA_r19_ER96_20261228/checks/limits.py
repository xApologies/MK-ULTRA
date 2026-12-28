"""Exact regressions for the rank-one opening and inconsistent closed ring pairs."""
import subprocess,sys,runpy,json
from fractions import Fraction as F
from pathlib import Path
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Enable assertions')
s=runpy.run_path(str(here/'aera_ER93_recovery_verify.py'))
a,b=s['a'],s['b']
c=[x+y/2 for x,y in zip(a,b)]
for k in map(F,['0','1/2','-1/3','1/3']):
    gain=1/(1-k*k)
    off=[y/2+k*z for y,z in zip(b,c)]
    O,X,Y=[s['project'](n,off,gain) for n in (0,15,13)]
    delta=s['add'](X,O,-1)
    assert delta==[[-2*v*w for w in c] for v in c]
    h=Y[0][1]-X[0][1]
    assert h==F(1115,1089)/(1-k)
    assert s['recover'](O,X)[-1]==h
print('PASS. ER93 identical rank-one opening differences, distinct forecasts, two-block recovery.')
for x,y,ok in [(1,1,False),(1,-1,False),(0,0,True),(2,3,True),(0,1,True),(1,0,True)]:
    p=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(here/'aera_ER96_verify.py'),'--ring',str(x),str(y)],capture_output=True)
    if ok:
        assert p.returncode==0 and F(json.loads(p.stdout)['h'])==F(5,84)*(y-x)
    else:
        assert p.returncode==2 and b'midpoint identity' in p.stderr
print('PASS. ER96 two inconsistent and four possible ring inputs.')
