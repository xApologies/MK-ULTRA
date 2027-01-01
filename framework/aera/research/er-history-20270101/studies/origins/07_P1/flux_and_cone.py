"""Independent exact checks for flux_and_cone.md. Synthetic test inputs only."""
from fractions import Fraction as F
from itertools import product, combinations


def step(c, a, k, T):
    """Simultaneous update, numerator units, one entry per reciprocal pair."""
    gradient = [F(0)] * len(c)
    stress = [F(0)] * len(c)
    for (i, j), v in a.items():
        d = v * (c[j] - c[i])
        gradient[i] += d
        gradient[j] -= d
        stress[i] += abs(d)
        stress[j] += abs(d)
    f = [s > 7*T for s in stress]
    cp = tuple(x + k*d for x, d in zip(c, gradient))
    ap = {(i,j): (1-v if f[i] != f[j] else v) for (i,j),v in a.items()}
    assert sum(cp) == sum(c)
    return cp, ap, f


def square():
    count = opened = 0
    for m, A, k in product((1,2), (F(0), F(1,2), F(1)), (F(i,12) for i in range(1,31))):
        B = m/(3*k)
        if B > 1:
            continue
        for T in (-B/7,F(0),B/7,3*B/7,4*B/7):
            a = {(0,1):A,(2,3):B,(0,3):F(0),(1,2):F(0)}
            cp, ap, _ = step((1,1,2,5), a, k, T)
            assert cp == (1,1,2+m,5-m)
            e = int(0 <= T < m/(7*k))
            cpp, _, _ = step(cp,ap,k,T)
            assert cpp[:2] == (1+k*e*(4-m),1+k*e*(1+m))
            assert cpp[:2] not in ((5,1),(1,5))
            assert any(x.denominator > 1 for x in cpp)
            if e:
                opened += 1
                assert (cpp[0]-cpp[1])*(3-2*m) > 0
                if k*(ap[2,3]+ap[1,2]) <= 1:
                    assert m==1 and F(1,3)<=k<=F(2,3)
            else:
                for j in range(1,11):
                    assert cp[:2]==(1,1) and cp[3]-cp[2] == 3*(1-F(2*m,3))**j
                    cp,ap,_=step(cp,ap,k,T)
            count += 1
    print("Four-site trials",count,"immediate openings",opened)


def center():
    count = changed = 0
    for m,p,B,z in product((1,2),map(F,range(8)),(F(0),F(1,3),F(1)),(F(0),F(1,2),F(1))):
        tau = z * max(F(0),min(p-2,5-p))
        if 3*B+tau==0:
            continue
        k=m/(3*B+tau)
        a={(0,1):F(1,2),(2,3):B,(0,3):F(0),(1,2):F(0),
           (0,4):F(p==1),(1,4):F(0),(2,4):tau/(p-2) if p!=2 else z,
           (3,4):tau/(5-p) if p!=5 else z}
        for T in (-F(1,7),F(0),tau/7,2*tau/7,(3*B+tau)/7,(3*B+3*tau)/14):
            cp,ap,f=step((1,1,2,5,p),a,k,T)
            assert cp==(1,1,2+m,5-m,p)
            cpp,_,_=step(cp,ap,k,T)
            e=int(0<=T<m/(7*k))
            bonus=k*(p-1)*(f[4]!=f[0])
            assert bonus>=0
            assert cpp[:2]==(1+k*e*(4-m)+bonus,1+k*e*(1+m)+bonus)
            assert cpp[:2] not in ((5,1),(1,5))
            count += 1
            changed += int(bonus>0)
    print("Five-site trials",count,"positive center increment",changed)


def rank(rows):
    basis={}
    for row in rows:
        r=list(map(F,row))
        for j,entry in enumerate(r):
            if not entry:
                continue
            if j not in basis:
                basis[j]=[x/entry for x in r]
                break
            r[:]=[x-entry*y for x,y in zip(r,basis[j])]
    return len(basis)


def cone():
    # Symmetric order xx, yy, zz, xy, xz, yz.
    I=(1,1,1,0,0,0)
    plus=(1,-1,0,0,0,0)
    cross=(0,0,0,1,0,0)
    axes=[v for v in product((-1,0,1),repeat=3) if v>(0,0,0)]
    D={(x,y,z):(x*x,y*y,z*z,x*y,x*z,y*z) for x,y,z in axes}
    hits={3:0,4:0}
    for n in hits:
        for group in combinations(axes,n):
            rows=[D[v] for v in group]
            covers=rank(rows)==rank(rows+[I,plus,cross])
            expected=n==4 and (0,0,1) in group and sum(v[2]==0 for v in group)==3
            assert covers==expected
            hits[n]+=int(covers)
    assert rank(D.values())==6 and hits=={3:0,4:4}
    print("13 trial lines, covering triples",hits[3],"covering quadruples",hits[4],"all-line rank",rank(D.values()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    square()
    center()
    cone()
