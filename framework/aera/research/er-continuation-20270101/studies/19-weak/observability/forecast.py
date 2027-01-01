"""Exact passive forecast for three distinct, single zero-gap anchors on a positive branch.
Input numbers are normalized rational field values, never processed as source code.
Use python -I -B forecast.py FILE.csv FIRST_CUT. See README for scope.
"""
import csv
import sys
from fractions import Fraction
from pathlib import Path
import sympy as S
J=range(6)
eye=S.eye(6)
D=eye-eye[[1,2,3,4,5,0],:]
z=S.Symbol('z', real=True)
class OutsideCase(ValueError):pass
def field(old,current,bridge):
    return 2*current-old-D.T*S.diag(*[r*r for r in bridge])*D*current/3
def read_history(path):
    values={}
    with Path(path).open(encoding='utf-8-sig',newline='') as file:
        for r in csv.DictReader(file):
            k=int(r['n']),int(r['j'])
            if k in values or k[1] not in J:raise ValueError('Duplicate site or invalid label')
            values[k]=S.Rational(Fraction(r['H_over_h']))
    return values
def snapshot(data,n):
    return S.Matrix([data[n,j] for j in J])
def reconstruct(F,root=S.sqrt):
    """F consists of the five snapshots -1,0,1,2,3. Sixth snapshot is never supplied."""
    if len(F)!=5:raise ValueError('Need exactly five snapshots')
    g=[(D*f).applyfunc(S.cancel) for f in F[1:4]]
    R=[S.zeros(6,1) for _ in range(3)]
    anchors=[]
    for n in range(3):
        Z=3*(2*F[n+1]-F[n]-F[n+2])
        if S.cancel(sum(Z))!=0:raise ValueError('Mean drift is incompatible with the unforced field')
        gaps=[j for j in J if g[n][j]==0]
        if len(gaps)!=1:raise OutsideCase('Need exactly one zero gap per center')
        a=gaps[0]
        anchors.append(a)
        force=0
        for k in range(1,6):
            j=(a+k)%6
            force+=Z[j]
            strength=S.cancel(force/g[n][j])
            if strength.is_positive is False:raise ValueError('Nonpositive inferred strength')
            R[n][j]=root(strength)
    if len(set(anchors))!=3:raise OutsideCase('Need distinct zero-gap edges')
    complete=[j for j in J if j not in anchors]
    M=S.Matrix([[1,-R[1][j]**2,-g[1][j]**2] for j in complete])
    if S.cancel(M.det())==0:raise OutsideCase('Singular coefficient system')
    A,B,C=[S.cancel(q) for q in M.inv()*S.Matrix([(R[0][j]+R[2][j])/R[1][j] for j in complete])]
    if any(q.is_positive is False for q in (A-2,B,C)):raise ValueError('Outside positive coefficient case')
    def update(n,j):
        r=R[n][j]
        return (A-B*r**2-C*g[n][j]**2)*r
    for k in (0,2):
        j=anchors[k]
        R[k][j]=S.cancel(update(1,j)-R[2-k][j])
        if R[k][j].is_positive is False:raise ValueError('Outside positive amplitude case')
    j=anchors[1]
    R[1][j]=z
    cubic=S.cancel(update(1,j)-R[0][j]-R[2][j])
    R3=S.Matrix([S.cancel(update(2,j)-R[1][j]) for j in J])
    predicted=field(F[3],F[4],R3)
    return (A,B,C),R,cubic,predicted
def compare(cubic,predicted,withheld):
    common=S.Poly(cubic,z,extension=True)
    for difference in predicted-withheld:
        common=S.polys.polytools.gcd(common,S.Poly(S.cancel(difference),z,extension=True))
    return common.monic().as_expr()
def run(path,n):
    data=read_history(path)
    try:
        constants,R,cubic,pred=reconstruct([snapshot(data,i) for i in range(n,n+5)])
    except OutsideCase as exc:
        print('OUTSIDE SPECIAL CASE.',exc)
        return
    print('Effective (A,B,C)',constants)
    print('Central amplitudes',list(map(list,R)))
    print('Five-cut constraint, set equal to zero and require z > 0',cubic)
    print('Sixth prediction, in site order',list(pred))
    remaining=compare(cubic,pred,snapshot(data,n+5))
    print('Common factor after withheld cut, set equal to zero',remaining)
    print('A constant excludes this branch. Retain only positive real roots and test admission.')
if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('Pass a CSV path and the first cut number')
    run(sys.argv[1],int(sys.argv[2]))
