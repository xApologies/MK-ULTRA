"""Exact conditional tests of an R16 relay and conservative origin accounting.
Run with Python 3 and SymPy. No physical generator or parameter values are set.
"""
from itertools import product
from collections import Counter
from sympy import Matrix, symbols, zeros, ones, eye, simplify

def check(lhs,rhs):
    assert simplify(lhs-rhs)==0, (lhs,rhs)

a,b,c,alpha,beta,d,z=symbols('a b c alpha beta delta z', real=True)
E=Matrix([[-1,0],[1,-1],[0,1]])
C=Matrix([[1,1,0],[0,1,1]])/2
x=Matrix([a,b,c])
f=Matrix([alpha,beta])
after=x+E*f
assert after==Matrix([a-alpha,b+alpha-beta,c+beta])
assert ones(1,3)*E==zeros(1,2)
assert C*E==Matrix([[0,-1],[1,0]])/2
assert (C*E).rank()==2
assert x+E*Matrix([d,d])==Matrix([a-d,b,c+d])
print('PASS R16 joint amount balance and independent midpoint shifts.')
# On a closed star, the center and each leaf must change by opposite amounts
# for each edge midpoint to remain invariant. Check the two relevant sizes.
for n in (2,6):
    reads=ones(n,1).row_join(eye(n))
    assert reads.rank()==n and reads.col_join(ones(1,n+1)).rank()==n+1
print('PASS Two and six arms. Protecting all old pair midpoints and total fixes every White coordinate.')
# Conditional additional nonnegative accounting of sources and targets.
# The first row is the new amount, the second the old amount.
# The first column is dispatched, the second retained.
Z=Matrix([[z,alpha-z],[beta-z,b-beta+z]])
assert (Z*ones(2,1)).expand()==Matrix([alpha,b])
assert (ones(1,2)*Z).expand()==Matrix([[beta,b+alpha-beta]])
assert Z.subs({alpha:d,beta:d,z:d})==Matrix([[d,0],[0,b]])
assert Z.subs({alpha:d,beta:d,z:0})==Matrix([[0,d],[d,b-d]])
assert Z.diff(z)==Matrix([[1,-1],[-1,1]])
print('PASS Conditional source-allocation interval and the mirror contrast as a zero-margin change.')

def alternating_cycles(n,m,cell_states):
    # cell 0 forbidden, 1 permitted zero, 2 positive.
    # Neither the numbers nor the enumeration prescribe a physical site value.
    graph={i:set() for i in range(n+m)}
    for k,s in enumerate(cell_states):
        i,j=divmod(k,m)
        if s:graph[i].add(n+j)
        if s==2:graph[n+j].add(i)
    def walk(path):
        for dest in graph[path[-1]]:
            if dest==path[0] and len(path)>=4:yield path
            if dest not in path:yield from walk(path+(dest,))
    marked=set()
    for i in range(n):
        for cyc in walk((i,)):
            for a,b in zip(cyc,cyc[1:]+cyc[:1]):
                marked.add((min(a,b),max(a,b)-n))
    return marked

def directional_tests(n,m):
    # A difference along a simple directed cycle has unit signs on its support.
    # Enumerate all balanced sign patterns as an independent finite comparison.
    directions=[]
    for d in product((-1,0,1),repeat=n*m):
        if not any(d):continue
        if any(sum(d[m*i:m*i+m]) for i in range(n)):continue
        if any(sum(d[j::m]) for j in range(m)):continue
        directions.append((d,{divmod(k,m) for k,v in enumerate(d) if v}))
    counts=Counter()
    for states in product((0,1,2),repeat=n*m):
        marked=set()
        for d,supp in directions:
            if all((not v or (v>0 and s>0) or (v<0 and s==2)) for s,v in zip(states,d)):
                marked.update(supp)
        assert marked==alternating_cycles(n,m,states)
        counts[bool(marked)]+=1
    print(f'PASS {n}x{m} T2 support tests. {sum(counts.values())} allowed/positive patterns, {counts[True]} with alternative allocations.')
for size in ((2,2),(2,3),(3,3)):directional_tests(*size)
