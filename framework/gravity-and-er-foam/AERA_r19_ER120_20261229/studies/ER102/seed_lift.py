"""ER102. Conditional lift of two chirality labels to disjoint parity profiles.

The factor 1/2 is fixed by the counting norm on four entries per profile.
No such encoding is assumed to be the physical Helicon or ER representation.
Tests use a symmetric one-bit graph with positive weights on its support.
Python 3.10+ and SymPy.
"""
from collections import Counter
from itertools import combinations, permutations
import sympy as sp


def check(value, message):
    if not value:
        raise AssertionError(message)
    print('PASS', message)


def zero(matrix):
    return all(sp.expand(x) == 0 for x in matrix)


def subsets(items):
    for size in range(len(items)+1):
        yield from map(frozenset, combinations(items, size))


# Integer 4*x + 2*y + z. List each edge from even to odd exactly once.
sites = tuple(range(8))
even = tuple(i for i in sites if i.bit_count() % 2 == 0)
odd = tuple(i for i in sites if i not in even)
edges = tuple((i,j) for i in even for j in odd if (i ^ j).bit_count() == 1)
weights = sp.symbols('w0:12', positive=True)
W = sp.zeros(8)
for (i,j),w in zip(edges,weights):
    W[i,j] = W[j,i] = w
degrees = W * sp.ones(8,1)
mean = sum(degrees) / 8
L = sp.diag(*degrees) - W
J = sp.Matrix(8,2,lambda i,j: sp.Rational(int(int(i).bit_count()%2 == j),2))
P = J * J.T
R = sp.Matrix([[1,-1],[-1,1]])
check(J.T*J == sp.eye(2) and P*P == P, 'parity columns are isometric in the counting norm')
check(zero(J.T*L*J - mean*R), 'compression on both chirality profiles depends only on the mean degree')
residual = L*J - J*mean*R
check(zero(residual - sp.diag(*(degrees-sp.ones(8,1)*mean))*J*R),
      'lifting commutes with the Laplacian exactly at equal weighted degree')
contrast = sp.Matrix([1,-1])/sp.sqrt(2)
loss = residual * contrast
variance = sum((d-mean)**2 for d in degrees)/8
check(sp.expand(loss.dot(loss)-4*variance) == 0,
      'squared leakage on the normalized parity contrast is four times the degree variance')
check(zero(J.T*L**2*J - (mean*R)**2 - 2*variance*R),
      'the second compressed moment detects every nonzero degree variance')

diagonal = sp.diag(*sp.symbols('v0:8'))
mix = (sp.eye(8)-P)*diagonal*J
check(
     mix.reshape(16,1).jacobian([diagonal[i,i] for i in sites]).rank() == 6,
      'only two independent diagonal multipliers preserve the parity carrier')
for i in sites:
    site = sp.eye(8)[:,i]
    effect = J.T*site*site.T*J
    unit = sp.eye(2)[:,i.bit_count()%2]
    if effect != unit*unit.T/4 or effect*effect == effect:
        raise AssertionError('singleton compression failed')
check(True, 'single-site projectors compress to one quarter of a parity projector')

a,b,e,o = sp.symbols('a b e o', positive=True)
sub = {w: ((e if (i//2).bit_count()%2 == 0 else o) if (i^j) == 1
           else (a if i%2 == 0 else b)) for (i,j),w in zip(edges,weights)}
symmetric = degrees.subs(sub)
check(sp.linsolve([d-symmetric[0] for d in symmetric],(a,b,e,o)) == sp.FiniteSet((b,b,o,o)),
      'on the ER101 four-weight branch the two horizontal and two vertical values agree within type')

incidence = degrees.jacobian(weights)
faces = []
for k in (1,2,4):
    for bit in (0,k):
        axes = [l for l in (1,2,4) if l != k]
        faces.append([int((i & k)==bit and (j & k)==bit)*((i^j)==axes[0])
                      - int((i & k)==bit and (j & k)==bit)*((i^j)==axes[1]) for i,j in edges])
switches = sp.Matrix(faces).T
check(incidence.rank() == 7 and switches.rank() == 5 and incidence*switches == sp.zeros(8,6),
      'alternating square changes span all five fixed-degree directions on full support')

# At positive common degree, a matching must exist for every active edge.
# A union of such matchings has positive symbolic equal-degree weights.
matchings = [frozenset(zip(even,q)) for q in permutations(odd)
             if all((i,j) in edges for i,j in zip(even,q))]
check(len(matchings) == 9 and all(incidence*sp.Matrix([int(f in m) for f in edges])
                                  == sp.ones(8,1) for m in matchings),
      'all nine perfect matchings supply constant degrees')
unions = {frozenset().union(*family) for family in subsets(matchings) if family}


def obstruction(support):
    # For X even sites, compare the degree sums on X and on neighbors N(X).
    # Equality leaves no capacity at N(X) for other incoming positive edges.
    for X in subsets(even):
        N = {v for u,v in support if u in X}
        if len(N) < len(X):
            return True
        if len(N) == len(X) and any(u not in X and v in N for u,v in support):
            return True
    return False


def connected(support):
    seen = {0}
    for _ in sites:
        seen |= {v for edge in support if seen.intersection(edge) for v in edge}
    return len(seen) == len(sites)


def rank_three(support):
    if sum((i^j)==1 for i,j in support) != 4:
        return False
    return all(sum(i%2 == j%2 == z for i,j in support) >= 3 for z in (0,1))


def fork(support):
    return tuple((0,i) in support and (5,i) in support for i in (4,1))


def counts(family):
    c = Counter(map(fork,family))
    return tuple(c[row] for row in ((True,True),(True,False),(False,True),(False,False)))


masks = set(subsets(edges))
admitted = {s for s in masks if not obstruction(s)}
check(len(masks) == 4096 and len(admitted) == 135 and admitted == unions,
      '135 of 4096 supports allow positive equal degree by two independent tests')
check(frozenset() not in admitted and counts(admitted) == (34,30,30,41),
      'positive-degree supports by route count, both 34, via 100 alone 30, via 001 alone 30, neither 41')
connected_family = {s for s in admitted if connected(s)}
check(len(connected_family) == 87 and counts(connected_family) == (27,26,26,8),
      '87 of the 135 are connected and still allow all four route outcomes')
rank_family = {s for s in masks if rank_three(s)}
passed = rank_family & admitted
check(len(rank_family) == 25 and len(passed) == 21 and counts(passed) == (14,3,3,1),
      '21 of 25 ER100 supports pass, both 14, via 100 alone 3, via 001 alone 3, neither 1')
rejected = set()
for s in rank_family:
    missing = [frozenset((i//2,j//2)) for i,j in set(edges)-s]
    if len(missing) == 2 and missing[0].isdisjoint(missing[1]):
        rejected.add(s)
check(len(rejected) == 4 and rejected == rank_family-passed,
      'the four failures omit opposite horizontal sides in different layers')

# The creation input in the native two-dimensional sector is exactly symmetric.
created=J*sp.Matrix([1,1])/sp.sqrt(2)
check(zero(created-sp.ones(8,1)/sp.sqrt(8)),
      'the symmetric creation state lifts to the normalized constant profile')
all_K=sp.zeros(8)
for i,j in combinations(sites,2):
    all_K[i,j]=all_K[j,i]=sp.Symbol('k%d%d'%(i,j),nonnegative=True)
all_L=sp.diag(*(all_K*sp.ones(8,1)))-all_K
check(zero(all_L*created),
      'every pair difference vanishes on that profile for all 28 potential links')
previous,current=sp.symbols('previous current')
check(zero((2*sp.eye(8)-all_L)*current*created-previous*created-(2*current-previous)*created),
      'two spatially constant initial profiles remain spatially constant for any unforced step')

