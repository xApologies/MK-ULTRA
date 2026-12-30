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
    # Each pair of addresses over the same formal seam can share a
    # single (projected) value exactly when these projections agree.
    # Comparisons of original scalar words require no chosen hand map.
    counts={1:0,2:0,4:0}
    for bits in product((0,1), repeat=7):
        mask={i for i,v in enumerate(bits) if v}
        images={key:tuple(x for i,x in enumerate(v) if i in mask)
                for key,v in vectors.items()}
        n=len(set(images.values()))
        counts[n]+=1
        for r,s in product(images,repeat=2):
            expected=(r==s if mask & {0,2} else
                      r[1]==s[1] if mask & {1,3,5,6} else True)
            assert (images[r]==images[s])==expected
    assert counts=={1:2,2:30,4:96}
    print('PASS 224 original field words, 128 masks including empty x 16 ordered pairs of slices.')
    print('PASS 96 masks distinguish all four slices, 30 distinguish persistence alone, 2 are constant.')
    for hand,p,q in product((0,1),repeat=3):
        a,b=vectors[hand,p],vectors[1-hand,q]
        assert a!=b and ((a[5]==b[5])==(p==q))
        assert {i for i in range(7) if a[i]==b[i]}==({1,3,4,5,6} if p==q else {4})
    print('PASS neither injective hand encoding permits both full readings at a single-valued null. Closure channel alone agrees iff the persistence indices match.')
    print('Scope is single-value descent. Distinct slices over one spatial class remain possible. No state feedback was assumed.')

if __name__=='__main__':verify()
