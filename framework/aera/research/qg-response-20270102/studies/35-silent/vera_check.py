"""Recompute the pre-cut neighbor stresses and the winding obstruction."""
import csv
from itertools import product
from pathlib import Path
import sympy as s

path=Path(__file__).resolve().parent/'input'/'joint_history.csv'
with path.open(encoding='utf-8-sig',newline='') as fh:
    rows={(int(r['n']),int(r['j'])):r for r in csv.DictReader(fh)}
assert len(rows)==108
def val(n,j,name):return int(rows[n,j%6][name])
count=0
for n in range(1,18):
    for j in ((n+1)%6,(n+4)%6):
        assert val(n,j,'gap_over_h')==0
        assert val(n-1,j-1,'gap_over_h')==0
        assert val(n-1,j,'F_to_jplus1_units36')==-3
        stock=[val(n-1,i,'C_in_units36') for i in range(j-1,j+3)]
        assert stock==[8,5,5,8]
        for i in range(j-1,j+2):
            assert (val(n-1,i+1,'Z_angle_mod6')-val(n-1,i,'Z_angle_mod6'))%6==4
        for signs in product((1,-1),repeat=4):
            k=[s.Rational(2-a*b,4) for a,b in zip(signs,signs[1:])]
            stress=[sum(k[i]*abs(stock[i]-stock[i+1])/36 for i in (h-1,h)) for h in (1,2)]
            assert stress==[k[0]/12,k[2]/12]
            if k[0]!=k[2]:assert sorted(stress)==[s.Rational(1,48),s.Rational(1,16)]
            count+=1
assert count==544
print("PASS  34 pre-cut silent addresses, 544 neighborhood sign assignments, simultaneous flux conflict")
x=s.Symbol('x',positive=True)
l=s.Matrix([[-1,s.sqrt(3)]])/2
r=s.Matrix([[-x,-s.sqrt(3)*x]])/2
o=s.Matrix([[1+x,s.sqrt(3)*(1-x)]])/2
assert (o+x*l+r/x).applyfunc(s.simplify)==s.zeros(1,2)
assert s.simplify(l.col_join(r).det()-x*s.sqrt(3)/2)==0
a,b=s.symbols('a b')
assert s.solve(a*l+b*r+o,[a,b])=={a:x,b:1/x}
assert s.simplify((l+r).dot(l+r)-(1-x+x*x))==0
assert s.simplify((l+r).col_join(o).det()**2-3*(1-x*x)**2/4)==0
assert s.simplify((o-s.Matrix([[x,0]])).dot(o-s.Matrix([[x,0]]))-(1-x)**2)==0
print("PASS  Preserved winding requires three distinct angular slopes, equal-side lower bound and additive deficit")
