"""Native partial law checks. Exact symbolic and finite data. No fitted parameters."""
from pathlib import Path
from csv import DictReader
import hashlib
import sympy as S

if not __debug__:
    raise RuntimeError('Enable assertions')
src = Path(__file__).resolve().parents[1]/'input'/'joint_history.csv'
assert hashlib.sha256(src.read_bytes()).hexdigest() == '34e4080e89e24ea8cc1532a2eec78f2ccef777be6a84e116457052f224690ca0'
rows = list(DictReader(src.read_text().splitlines()))
r = {(int(o['n']),int(o['j'])):o for o in rows}
J = range(6)
assert len(r)==len(rows)==108
def read(n,j,col):
    return int(r[n,j%6][col])
def bit(n,j):
    return read(n,j,'Q')
def vec(n,col):
    return S.Matrix([read(n,j,col) for j in J])
def zero(expr):
    for a in list(expr) if isinstance(expr,S.MatrixBase) else [expr]:
        assert S.cancel(a)==0,a
D = S.eye(6)-S.eye(6)[[1,2,3,4,5,0],:]
b = S.Matrix(S.symbols('b:6'))  # b_j = coupling times historical affinity
p = S.symbols('p',real=True)
collisions,raw,mem = {},{},{}
def record(table,key,val):
    table.setdefault(key,set()).add(val)
for n in range(18):
    c=vec(n,'C_in_units36')
    cn=vec(n,'C_out_units36')
    flux=vec(n,'F_to_jplus1_units36')
    zero(cn-c+D.T*flux)
    if n<17:zero(cn-vec(n+1,'C_in_units36'))
    for j in J:
        s=(j-n)%3
        assert c[j]==(5,8,5)[s]
        assert bit(n,j)==(1,0,1)[s]
        assert flux[j]==(-3,0,-3)[s]
        shift=(read(n,j+1,'Z_angle_mod6')-read(n,j,'Z_angle_mod6'))%6
        assert shift==4
        if n<17:
            y=bit(n+1,j)
            assert y==int(c[j]!=c[(j+1)%6])
            record(raw,(j,bit(n,j),shift,read(n,j,'gap_over_h')),y)
            record(collisions,(j,bit(n,j),shift,read(n,j,'gap_over_h')**2),y)
            if n:
                record(mem,(bit(n-1,j),bit(n,j)),y)
    # Solve all six edges simultaneously without tying opposite affinities.
    old=D*c
    f=S.diag(*b)*old
    sol=S.linsolve(list(cn-c+D.T*f),tuple(b))
    z=next(iter(sol))
    assert list(z)==[(0,1,b[j])[(j-n)%3] for j in J]
    curr=f.subs(dict(zip(b,z)))
    zero(curr-flux-3*S.ones(6,1))
    zero(D.T*(curr-flux))
    ks=(S.eye(6)+(S.eye(6)-D.T))*S.diag(*z)*old.applyfunc(abs)
    # ks_i equals coupling times stress in record units.
    for j in J:
        if (j-n)%3==1:
            assert ks[j]==ks[(j+1)%6]==3 and z[j]==1
            assert (j-(n+1))%3==0
    # Distinct test. On the historical complementary affinity hypothesis,
    # a flip across an edge complements its affinity.
    H=S.Matrix([(p,1-p,p)[(j-n)%3] for j in J])
    st=(2*S.eye(6)-D.T)*S.diag(*H)*old.applyfunc(abs)
    zero(st-S.Matrix([(3*p,3,3*(1-p))[(j-n)%3] for j in J]))
    for f0,f1,f2 in [(1,1,1),(1,1,0),(0,1,0),(0,0,0)]:
        signs=[(f0,f1,f2)[(j-n)%3] for j in J]
        out=[1-H[j] if signs[j]^signs[(j+1)%6] else H[j] for j in J]
        target=[(p,1-p,p)[(j-n-1)%3] for j in J]
        assert (out==target)==((f0,f1,f2)==(1,1,0))
assert mem=={(0,1):{1},(1,0):{1},(1,1):{0}}
for tbl in (raw,collisions):
    assert all(vals==({0,1} if key[1] else {1}) for key,vals in tbl.items())
print('PASS 108 incidence rows. Even signed gap and relative phase fail to split strong stages. One prior bit suffices on the archive.')
print('PASS six independent edge products from each parallel load update. Required current differs by exactly 3/36 on every edge.')
print('PASS equal endpoint stresses on the required historical transfer. Fixed mismatch blocks the next load update.')
print('PASS strict threshold ordering and all four flip regimes under complementary affinity.')
k=S.symbols('k', positive=True)
for sign in (-1,1):
    old=sign*(2/k-1)
    new=-S.Integer(sign)
    zero((old-new)**2-4/k**2)
    zero((1+sign*old)/2-1/k)
    zero((1+sign*new)/2)
A,T=S.symbols('A T',positive=True)
zero(A+T*(1-A)-(1-T)*A-T)
x=S.symbols('x',positive=True)
poly=x**3+2*x**2-x-1
zero(3/x-1/x**3-1-x-(1-x)*poly/x**3)
assert poly.subs(x,S.Rational(4,5))<0 and poly.subs(x,1)>0
assert (S.diff(poly,x).subs(x,S.Rational(4,5)))>0
assert S.Rational(1,3)<S.Rational(4,5)**2
assert S.cos(4*S.pi/3)==-S.Rational(1,2)
zero((1-S.Rational(3,4))/S.Rational(3,4)-S.Rational(1,3))
print('PASS mismatch excursion, activation nonuniqueness identity and synchronized-angle exclusion from the necessary D2 window.')
# Binary loads make every nonzero input difference have the same sign
# at a site, including contacts off the ring. Check the support argument.
from itertools import product
for n in range(16):
    cs=[list(vec(n+i,'C_in_units36')) for i in range(3)]
    U,V,Z=[{i for i,c in enumerate(C) if c==8} for C in cs]
    assert all(len(o)==2 for o in [U,V,Z]) and U|V|Z==set(J)
    for C in cs:
        for i in J:
            signs={S.sign(c-C[i]) for c in C if c!=C[i]}
            assert len(signs)==1
    for i in U|V:
        assert abs(cs[1][i]-cs[0][i])==3
    # Any loading of V first needs coverage by U, and all of U must empty.
    # This is only a support necessity, without a convexity assumption.
    contacts=list(product(U,V))
    hits=0
    for bits in product([0,1], repeat=len(contacts)):
        used={e for e,a in zip(contacts,bits) if a}
        if {i for i,j in used}!=U or {j for i,j in used}!=V:continue
        hits+=1
        forbidden={(i,j) for i,j in contacts if cs[1][i]==cs[2][i]==5 and cs[1][j]==8}
        assert used and used<=forbidden
        for flip in (0,1):
            values={i:flip for i in U|V}
            assert all(values[i]==values[j] for i,j in used)
    assert hits==7
print('PASS 16 pairs of consecutive updates. All 7 covering U-to-V supports fail with fixed contacts and mismatch.')
