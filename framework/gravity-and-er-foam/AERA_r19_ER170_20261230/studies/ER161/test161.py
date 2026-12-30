"""ER161. Algebra tests of N.7b-c in old-state, symmetric simultaneous branch.
Integer stresses exercise inequalities. No claim that each assigned tuple is physically
attainable, no particular threshold, weight or motion selected for the source model.
"""
from itertools import product
# Arms ordered s,b1,t,b0. X=(b1,s),Y=(b0,t), hosts A=(s,t),B=(b0,b1).
counts=[0]*5
for spokes in product(range(3),repeat=4):
    S=sum(spokes)
    for X,Y,A,B in product(range(3),repeat=4):
        off=(X+A,X+B,Y+A,Y+B)
        arms=tuple(x+y for x,y in zip(spokes,off))
        low=max(min(arms[:2]),min(arms[2:]))
        high=min(max(arms[:2]),max(arms[2:]))
        for T in range(-1,1+max(S,*arms)):
            counts[0]+=1
            f=tuple(a>T for a in arms)
            odd=(f[0]!=f[1] and f[2]!=f[3])
            assert odd==(low<=T<high)
            if T<S: continue
            counts[1]+=1
            if A==B==0:
                if X==0:assert not any(f[:2])
                if Y==0:assert not any(f[2:])
            if not odd:continue
            counts[2]+=1
            i=0 if f[0] else 1
            j=2 if f[2] else 3
            assert off[i]>T-spokes[i]>=0
            assert off[j]>T-spokes[j]>=0
            assert off[i]+off[j]>2*T-spokes[i]-spokes[j]>=T
            if A==B==0:
                counts[3]+=1
                assert X+Y>T and X>0 and Y>0
            if X==Y==0:
                counts[4]+=1
                assert A>0 or B>0
assert min(counts)>0
print('PASS Common threshold, stable u, two odd mixed edges, six-edge-only successes and zero mixed stress with added host support:',counts)

# Source component replay. Fractions are dimensionless test points.
# Kappa stays indeterminate, with flux polynomials compared coefficient by coefficient.
from fractions import Fraction as Q
def trial(L,R,r,keep_b):
    # Indices u,s,t,b1,b0. Continuities written as offsets from M.
    c=(0,-L,R,0,0)
    w={(0,1):r,(0,2):r,(0,3):1-r,(0,4):1-r,
       (1,3):0,(2,4):0,(1,2):1}
    if keep_b:w[3,4]=1
    S=[Q(0)]*5
    motion=[Q(0)]*5
    for (i,j),a in w.items():
        flow=a*(c[j]-c[i])
        motion[i]+=flow
        motion[j]-=flow
        S[i]+=abs(flow)
        S[j]+=abs(flow)
    D=L+R
    assert S==[r*D,D+r*L,D+r*R,0,0]
    assert motion==[r*(R-L),D+r*L,-D-r*R,0,0]
    assert sum(motion)==0
    return c,S,motion,w
def apply_signs(trial,T):
    c,S,m,w=trial
    f=[i>T for i in S]
    post={e:(1-a if f[e[0]]!=f[e[1]] else a) for e,a in w.items()}
    return f[0],(post[1,3],post[2,4])
def flux_words(trial):
    # Unit affinity is used only for newly opened pairs.
    c,S,m,w=trial
    return [(c[j]-c[i],m[j]-m[i]) for i,j in [(1,3),(2,4)]]
tested=opened=polys=0
for L,R in product(range(1,5),repeat=2):
    D=L+R
    for r0,r1 in product([Q(j,4) for j in range(5)],repeat=2):
        c0=trial(L,R,r0,True)
        c1=trial(L,R,r1,True)
        reduced=trial(L,R,r1,False)
        assert reduced[:3]==c1[:3]
        low=D+r0*max(L,R)
        high=D+r1*min(L,R)
        # Evaluate every boundary and all open comparison regions.
        points=sorted(set(c0[1]+c1[1]))
        pts=points+[points[0]-1,points[-1]+1]+[(a+b)/2 for a,b in zip(points,points[1:])]
        nonempty=False
        for T in pts:
            assert apply_signs(reduced,T)==apply_signs(c1,T)
            check=(apply_signs(c0,T)==(False,(0,0)) and apply_signs(c1,T)==(False,(1,1)))
            assert check==(low<=T<high)
            nonempty|=check
            if check:
                opened+=1
                assert r1>r0
            tested+=1
        assert nonempty==(r1*min(L,R)>r0*max(L,R))
        if nonempty:
            x,y=flux_words(c1)
            assert tuple(a+b for a,b in zip(x,y))==(L-R,-r1*(L-R))
            assert tuple(a-b for a,b in zip(x,y))==(D,-(2+r1)*D)
            if L==R:assert x==(-y[0],-y[1])
            polys+=1
assert opened>0
print('PASS',tested,'threshold comparisons including all ties.',opened,'controlled openings. Removing the B host term preserves the test. Symbolic next-flux checks:',polys)
# Explicit common-frame test. All proper signed permutation rotations in three dimensions.
from itertools import permutations
basis=((1,0,0),(0,1,0),(0,0,1))
def rot(M,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in M)
def inv(M):return tuple(zip(*M))
def mul(A,B):return inv(tuple(rot(A,col) for col in inv(B)))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
rots=[]
for p in permutations(range(3)):
    sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for e in product((-1,1),repeat=3):
        if sign*e[0]*e[1]*e[2]==1:
            rots.append(tuple(tuple(z*e[j] for z in basis[i]) for j,i in enumerate(p)))
assert len(rots)==24
n=0
for hi,hj,G in product(rots,repeat=3):
    new=mul(mul(hj,G),inv(hi))
    for a,b in product(basis,repeat=2):
        assert dot(rot(new,rot(hi,a)),rot(hj,b))==dot(rot(G,a),b)
        n+=1
print('PASS',n,'transported inner-product comparisons under independent proper rotations. No physical orientation assigned.')

