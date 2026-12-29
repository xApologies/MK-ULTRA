"""Necessary equivariance tests for selecting a connected subset of raw occupied vertices.
This is a conditional argument about a reduced cube record, not a physical T4 operator.
"""
from itertools import product, permutations
from pathlib import Path
import json

def verify():
    if not __debug__: raise RuntimeError("Enable assertions.")
    v = tuple(product((0,1),repeat=3))
    def image(p,t,x):
        return tuple(t[i]^x[p[i]] for i in range(3))
    group=[]
    for p in permutations(range(3)):
        for t in v:
            if sum(t)%2:continue  # preserve the two parity labels
            odd=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
            group.append((dict((x,image(p,t,x)) for x in v),not odd))
    assert len(group)==24
    contact=json.loads((Path(__file__).parent/'contact.json').read_text())
    def distance(x,y):
        return sum(i!=j for i,j in zip(x,y))
    def fixed(S,H):
        return {x for x in S if all(f[x]==x for f,r in H)}
    for side,expected in [('A',(1,0,1)),('B',(1,1,1))]:
        src=contact['input_'+side]
        i,j=src['interface_locus'].split('_')[-1]
        root=(int(i)-1,int(j)-1,0)
        occ={x for x in v if (src['matrix'][x[0]][x[1]]=='E') ^ x[2]}
        face={x for x in v if x[2]==0}
        assert len(occ)==4 and root not in occ and root in face
        assert all(distance(x,y)!=1 for x in occ for y in occ)
        assert all({f[x] for x in occ}==occ for f,r in group)
        anti=tuple(1-a for a in root)
        assert anti==expected and anti in occ
        near={x for x in occ if distance(root,x)==1}
        assert len(near)==3 and occ==near|{anti}
        lift=root[:2]+(1,)
        mark=[(f,r) for f,r in group if f[root]==root]
        lower=[(f,r) for f,r in group if {f[x] for x in face}==face]
        both=[(f,r) for f,r in mark if {f[x] for x in face}==face]
        nulls=face-occ
        ports=[(f,r) for f,r in group if all(f[x]==x for x in nulls)]
        assert ports==both
        assert len(mark)==6 and len(lower)==4 and len(both)==2
        assert fixed(occ,group)==fixed(occ,lower)==set()
        assert fixed(occ,mark)=={anti}
        assert all({f[x] for f,r in mark}==near for x in near)
        assert fixed(occ,both)=={anti,lift}
        rotations=lambda H:[(f,r) for f,r in H if r]
        assert [len(rotations(H)) for H in [group,mark,lower,both]]==[12,3,2,1]
        assert fixed(occ,rotations(group))==fixed(occ,rotations(lower))==set()
        assert fixed(occ,rotations(mark))=={anti}
        assert fixed(occ,rotations(both))==occ
        # Across all four hypothetical choices of a singleton, exactly one
        # complementary shell contains all three occupied neighbors of the root.
        assert {c for c in occ if near<=occ-{c}}=={anti}
        print('PASS',side,'invariant singleton candidates. Unmarked 0, marked null 1, marked lower face and null 2, oriented face and null 4. Antipode',anti)
if __name__=='__main__':verify()
