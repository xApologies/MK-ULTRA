"""ER114. Exact diagnostics of the inherited tensor and registered contrasts.

The binary masks represent chart occupancy only. The boundary detector
is tested on mathematical masks, not on hypothesized physical loads.
"""
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import struct

HERE=Path(__file__).resolve().parent
CUBE=list(product((0,1),repeat=3))


def read_words(name,channels,digest):
    raw=(HERE/name).read_bytes()
    assert sha256(raw).hexdigest()==digest
    assert raw[:8]==b'\x93NUMPY\x01\x00'
    i=10+int.from_bytes(raw[8:10],'little')
    shape=(channels,2,2,2,2,2)
    assert literal_eval(raw[10:i].decode('ascii'))==dict(descr='<f4',fortran_order=False,shape=shape)
    vals=struct.unpack('<%df'%(channels*32),raw[i:])
    return dict(zip(product(*(range(n) for n in shape)),map(Fraction,vals)))


def mask_and_field():
    r=json.loads((HERE/'contact.json').read_text(encoding='utf-8'))
    def lift(host):
        cells=r['input_'+host]['matrix']
        return {(x,y,z):int(cells[x][y]=='E')^z for x,y,z in CUBE}
    L,R=lift('A'),lift('B')
    assert L[0,1,0]==R[0,0,0]==0
    d={p:L[p]-R[p] for p in CUBE}
    assert all(d[p]==(-1)**sum(p) for p in CUBE)
    for axis in range(3):
        for p in CUBE:
            mate=tuple(v^(i==axis) for i,v in enumerate(p))
            assert d[p]+d[mate]==0
    print('PASS complementary chart lifts and all two-coordinate marginals. Both registered bottom occurrences are empty.')
    field=read_words('er_foam_chirality_tensor_7x2x2x2x2x2.npy',7,
        'a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a')
    placeholder=read_words('er_foam_vector_placeholder_3x2x2x2x2x2.npy',3,
        '1d90eb70752875da51297c29dabcb1b8c352644b2c08e109f589322394163b1f')
    assert len(placeholder)==96 and all(v==0 for v in placeholder.values())
    for k,c,p in product(range(7),range(2),range(2)):
        w={v:field[(k,)+v+(c,p)] for v in CUBE}
        assert len(set(w.values()))==1
        assert sum(w[v]*d[v] for v in CUBE)==0
    print('PASS all 28 fixed channel/chirality/persistence slices annihilate the mirror contrast. All 96 placeholder entries are zero.')


def mask_classes():
    # Mean absolute difference on a single nonperiodic cube. Every
    # vertex has 3 neighbors, so constant mean iff counts are constant.
    neighbors=[[j for j in range(8) if (i^j) in (1,2,4)] for i in range(8)]
    flat={}
    for f in product((0,1),repeat=8):
        degrees=[sum(f[i]!=f[j] for j in neighbors[i]) for i in range(8)]
        if len(set(degrees))==1:
            flat[f]=degrees[0]
    affine={tuple((b+x*i+y*j+z*k)%2 for x,y,z in CUBE):i+j+k
            for b,i,j,k in product((0,1),repeat=4)}
    assert flat==affine and Counter(flat.values())=={0:2,1:6,2:6,3:2}
    print('PASS 256 binary masks. Exactly 16 have constant mean absolute boundary strength, grouped 2/6/6/2 by cut degree.')


def square():
    # Coefficient vectors of four independent site changes over the reals.
    A,B,C,D=[tuple(int(i==j) for j in range(4)) for i in range(4)]
    def sub(v,w):return tuple(i-j for i,j in zip(v,w))
    def add(v,w):return tuple(i+j for i,j in zip(v,w))
    g1,g2,g3,g4=sub(B,A),sub(C,D),sub(D,A),sub(C,B)
    assert add(g1,g4)==add(g3,g2)
    assert sub(g1,g3)==sub(g2,g4)==sub(B,D)
    assert add(A,g1)==B and add(A,g3)==D and add(add(A,g1),g4)==C
    assert tuple(v[1] for v in (g1,g2,g3,g4))==(1,0,0,-1)
    print('PASS signed host difference loop, reconstruction and B-only pattern in P1,P2,P3,P4 order.')


def verify():
    if not __debug__:raise RuntimeError('Enable assertions.')
    mask_and_field()
    mask_classes()
    square()


if __name__=='__main__':verify()
