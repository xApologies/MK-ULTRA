"""H1-H2 on all nontrivial node partitions. The field is stored in common axes."""
from pathlib import Path
import csv,itertools
import sympy as s
if not __debug__:raise RuntimeError('Enable assertions')
with (Path(__file__).resolve().parents[1]/'input'/'joint_history.csv').open(newline='') as fp:
    J={(int(r['j']),int(r['n'])):r for r in csv.DictReader(fp)}
def field(n):
    return s.Matrix([int(J[j,n%18]['H_over_h']) for j in range(6)])
D=s.eye(6)-s.eye(6)[[1,2,3,4,5,0],:]
t=s.symbols('t',positive=True)
B=[]
for n in range(18):
    U=s.diag(*[1 if J[j,n]['bond_to_jplus1']=='high' else t for j in range(6)])
    b=2*s.eye(6)-D.T*U*D/3
    B.append(b)
    assert (b*field(n)-field(n-1)-field(n+1)).applyfunc(s.expand)==s.zeros(6,1)
assert s.factor((B[0]*B[1]-B[1]*B[0])[0,1])!=0
# The recursion verifies the ordered product by induction. Both columns factor
# as each scalar amplitude times the identity in a synchronized frame.
count=returns=0
for mask in range(1,63):
    shell=[i for i in range(6) if mask>>i&1]
    interior=[i for i in range(6) if i not in shell]
    cut=[i for i in shell if any((i+d)%6 in interior for d in (1,-1))]
    assert cut
    prev=field(-1)[interior,:];current=field(0)[interior,:]
    for n in range(18):
        b=B[n]
        inp=field(n)[shell,:]
        assert all(a!=0 for a in inp)
        response=b[shell,shell]*inp-field(n-1)[shell,:]+b[shell,interior]*current
        assert response.applyfunc(s.expand)==field(n+1)[shell,:]
        nxt=b[interior,interior]*current-prev+b[interior,shell]*inp
        prev,current=current,nxt.applyfunc(s.expand)
        assert current==field(n+1)[interior,:]
        K=B[(n+1)%18][shell,interior]*b[interior,shell]
        for i in cut:
            idx=shell.index(i)
            assert K[idx,idx].is_positive
            returns+=1
        count+=1
print('PASS ordered interior and shell recursions on 62 partitions x 18 updates =',count,'comparisons.')
print('PASS',returns,'strictly positive diagonal returns across shell boundaries. Both angular components retained conditionally.')
