"""Verify the archived rest-field equalities from unmodified bytes.
Source index 27692 in the pinned repository. No fitted physical parameters.
"""
from ast import literal_eval
from hashlib import sha256
from itertools import product
from pathlib import Path
import struct


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    path=Path(__file__).with_name('er_foam_chirality_tensor_7x2x2x2x2x2.npy')
    data=path.read_bytes()
    assert sha256(data).hexdigest()=='a2154a2b8ddfdba394e554b6182c681947b961a457f4afe904b73f6e8c2f111a'
    assert data[:8]==b'\x93NUMPY\x01\x00'
    size=int.from_bytes(data[8:10],'little')
    hdr=literal_eval(data[10:10+size].decode('ascii'))
    assert hdr==dict(descr='<f4',fortran_order=False,shape=(7,2,2,2,2,2))
    # Integer words for bit-by-bit comparisons. No arithmetic on tensor values.
    words=struct.unpack('<224I',data[10+size:])
    field=dict(zip(product(*(range(n) for n in hdr['shape'])),words))
    def vector(i,j,k,c,p):
        return tuple(field[m,i,j,k,c,p] for m in range(7))
    vectors={}
    for c,p in product(range(2),repeat=2):
        same={vector(i,j,k,c,p) for i,j,k in product(range(2),repeat=3)}
        assert len(same)==1
        v=vectors[c,p]=same.pop()
        assert v[0]==v[2] and v[1]==v[3]==v[5]==v[6]
    assert len(set(vectors.values()))==4
    for p in range(2):
        for m in (1,3,4,5,6):
            assert vectors[0,p][m]==vectors[1,p][m]
    print('PASS 224 original scalar words. Identical rest vectors at all 8 slots for each chirality and persistence.')
    # R10 hands in A,B,C,D order. For each of the two conditional
    # bijections from symbolic hands to chirality indices, use one
    # persistence layer and a single endpoint-only Boolean function.
    flags=set()
    for left,p in product(range(2),repeat=2):
        L,R=vectors[left,p],vectors[1-left,p]
        A,B,C,D=L,R,L,R
        edges=((A,B),(D,C),(A,D),(B,C))
        assert edges[0]==edges[2] and edges[1]==edges[3]
        assert len({tuple(sorted(e)) for e in edges})==1
        for lr,rl in product((0,1),repeat=2):
            function={(L,R):lr,(R,L):rl}
            f=tuple(map(function.__getitem__,edges))
            assert f[0]==f[2] and f[1]==f[3]
            flags.add(f)
    assert flags=={(a,b,a,b) for a,b in product((0,1),repeat=2)}
    print('PASS endpoint-only activity patterns in P1,P2,P3,P4 order:',sorted(flags))
    print('Scope: common readout of ordered rest vectors at one persistence, with both hand encodings tested.')
    print('No hand assignment, edge rule, activity or permission follows from the stored field.')


if __name__=='__main__':
    verify()
