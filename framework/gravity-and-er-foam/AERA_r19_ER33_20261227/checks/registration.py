"""Reproduce ER15 page 4 using the original little-endian float32 arrays.
Read only the two bundled fixed-format numerical inputs. No object deserialization.
"""
import array, sys, math
from itertools import permutations,product
from pathlib import Path
if not __debug__: raise ValueError('Disable optimization to retain the checks.')
def read(key,shape):
    data=(Path(__file__).parent/'grid'/(key+'.npy')).read_bytes()
    assert data[:8]==b'\x93NUMPY\x01\x00'
    offset=int.from_bytes(data[8:10],'little')+10
    header=data[10:offset].decode('ascii')
    assert "'descr': '<f4'" in header and "'fortran_order': False" in header and str(shape) in header
    a=array.array('f')
    a.frombytes(data[offset:])
    if sys.byteorder!='little':a.byteswap()
    assert a.itemsize==4 and len(a)==math.prod(shape) and all(map(math.isfinite,a))
    return a
n=32
sz=n**3
x=read('hchi',(n,n,n))
f=read('h4',(13,n,n,n))
assert all(x)
sign=[v>0 for v in x]
inputs=[f[:sz],f[sz:2*sz],f[4*sz:5*sz],sign,x,f[10*sz:11*sz]]
matches=[[0,0] for a in inputs]
closest=sz
coords=list(product(range(n),repeat=3))
for p in permutations(range(3)):
    parity=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for flips in product([0,1],repeat=3):
        reverse=(parity+sum(flips))%2
        def perm(t):
            a,b,c=[n-1-t[i] if k else t[i] for i,k in zip(p,flips)]
            return (a*n+b)*n+c
        ix=list(map(perm,coords))
        for m,a in zip(matches,inputs):
            if all(a[i]==a[j] for i,j in enumerate(ix)):
                m[0]+=1
                m[1]+=reverse
        if reverse:closest=min(closest,sum(sign[i]!=sign[j] for i,j in enumerate(ix)))
assert matches==[[48,24],[48,24],[4,2],[1,0],[1,0],[1,0]] and closest==2542
assert sum(sign[(i*n+17)*n+k]!=sign[(k*n+17)*n+i] for i,k in product(range(n),repeat=2))==328
print('PASS   48 grid registrations, one sign match, closest reversing mismatch 2542 of 32768')
