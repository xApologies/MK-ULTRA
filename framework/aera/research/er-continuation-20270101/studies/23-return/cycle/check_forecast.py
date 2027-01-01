"""Test the ledger parser, singular orbit and synthetic algebra fixture. No physical coefficient is inferred here."""
from pathlib import Path
import csv,runpy
from sympy import Rational as Q, sqrt, simplify
here=Path(__file__).resolve().parent
mod=runpy.run_path(str(here/'forecast.py'))
infer,predict,read=(mod[k] for k in ('infer','predict','read'))
def rejects(fn,message):
    try:fn()
    except ValueError as why: assert message in str(why)
    else:raise AssertionError("needed rejection")
rows={(int(z['n']),int(z['j'])):z for z in csv.DictReader((here.parent/'input'/'joint_history.csv').open())}
X={n:tuple(int(rows[n,i]['H_over_h']) for i in (1,2)) for n in range(18)}
J={n:Q(int(rows[n,1]['F_to_jplus1_units36']),4) for n in range(18)}
assert read(X,J,2)==1
rejects(lambda:read(X,J,3),'denominator')
rejects(lambda:infer(X,J,[3,6,9]),'independently')
print("PASS archived wave rejected as rank deficient. No weak sample division.")
# Independent manufactured rows for the calculator interfaces only. These do
# not simulate the field law or the reference. The integers are test fixtures.
X={};J={};centers=[0,8,16]; coeff=(3,1,1)
for k,(a,c,b) in zip(centers+[24],[(5,4,4),(6,5,4),(5,5,5),(5,4,4)]):
    a,c,b=(Q(n,10) for n in (a,c,b))
    l=Q(1,2);r=Q(1,3)
    g=sqrt(3-c**2-(a+b)/c)
    D=[1,1,l,g,r,1,1]
    R=[None,(3-a*a-l*l)*a-c,a,c,b,(3-b*b-r*r)*b-c,None]
    for t in range(-3,4):
        G=Q(1)*D[t+3]
        X[k+t]=(Q(k+t,2)+G/2,Q(k+t,2)-G/2)
        if abs(t) in (1,2):J[k+t]=G*R[t+3]**2/6
cfs,det=infer(X,J,centers)
assert cfs==coeff and det!=0
out=predict({k:v for k,v in X.items() if k<=24},{k:v for k,v in J.items() if k<24},24,cfs)
assert out==(c*c,b*b)
print("PASS exact inversion and withheld arithmetic with no successor data passed to predictor")

