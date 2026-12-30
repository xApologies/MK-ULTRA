"""ER148 conditional White-coordinate readout checks.
The chart is a diagnostic. No physical transfer, scalar initialization or
compositional permission is inferred. Python 3 with SymPy is sufficient.
Place next to contact127.py and records, or pass their directory as argv[1].
"""
from contextlib import redirect_stdout
from io import StringIO
from itertools import permutations
from pathlib import Path
import json, runpy, sys
from sympy import Matrix, eye, ones, zeros, symbols, Rational
from sympy.polys.matrices import DomainMatrix
rank=lambda mat: DomainMatrix.from_Matrix(mat).rank()
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    r7,r10=[runpy.run_path(str(base/'records'/f'R{j}_verifier.py.txt')) for j in ['07','10']]
r=json.loads((base/'records/contact.json').read_text(encoding='utf8'))
build=runpy.run_path(str(base/'contact127.py'))['build']
for t in build(r,r7,r10):
    pos=sorted(t.Q,key=sorted)
    n=len(pos)
    edges=[(i,j) for i,u in enumerate(pos) for j,v in enumerate(pos) if i<j and v in t.G[u]]
    m=len(edges)
    B,Z=zeros(n,m),zeros(n,m)
    for k,(i,j) in enumerate(edges):
        B[i,k]=-1
        B[j,k]=Z[i,k]=Z[j,k]=1
    Z=Z.T/2
    sign=Matrix([1 if j in t.F else -1 for j in pos])
    assert Z*sign==zeros(m,1)
    assert rank(Z)==rank(B)==n-1
    assert rank(Z.col_join(ones(1,n)))==n
    assert rank(Z.col_join(Matrix([[len(p) for p in pos]])))==n-1
    assert m-rank(B)==(10 if n==15 else 21)
    assert rank(Z*B)==n-1
    # Test all directed single-edge changes (including arbitrary positive magnitudes).
    both=(Z*B).row_join(-Z*B)
    signatures=set()
    for k in range(2*m):
        z=both[:,k]
        # Every nonzero entry is ±1/2. Thus equal positive rays would coincide.
        assert set(z)<={Rational(-1,2),0,Rational(1,2)} and any(z)
        signatures.add(tuple(z))
    assert len(signatures)==2*m
    print('PASS', t.hosts, 'nodes',n,'edges',m,'rank',n-1,'cycle dimension',m-n+1,'distinct directed response rays',len(signatures))
    A=[pos.index(j) for j in sorted(t.G[t.q],key=sorted)]
    assert len(A)==6
    # q first, then six arms. Positive f_i = incoming i -> q.
    U=eye(7)
    F=Matrix.hstack(*(U[:,0]-U[:,i] for i in range(1,7)))
    M=Matrix.vstack(*((U[:,0]+U[:,i]).T/2 for i in range(1,7)))
    inverse=2*ones(6,6)/5-2*eye(6)
    assert inverse*M*F==eye(6)
    a,b=symbols('a b')
    for i,j in permutations(range(6),2):
        z=M*(a*F[:,i]-b*F[:,j])
        assert z[i]==-b/2 and z[j]==a/2
        assert all(z[h]==(a-b)/2 for h in range(6) if h not in (i,j))
    print('PASS 6-arm inverse and 30 ordered two-arm panels with independent amounts.')
