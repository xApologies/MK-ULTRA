"""Exact structural comparison for ER107. No physical event asserted.
h=0 L, 1 R. i=entrance port's outer role, j=occupied corner's outer role.
g=(a,b) reverses the outer and inner address roles independently, sending
(h,i,j) to (h xor a xor b, i xor a, j xor a). Keep only the R07 seam
comparison when checking retention. The i of the next entrance is i xor 1.
"""
from itertools import product

def operators(marked, group):
    states=tuple(product((0,1),repeat=2+marked))
    for values in product((0,1),repeat=len(states)):
        f=dict(zip(states,values))
        if all(f[(h^a^b,i^a)+tuple(j^a for j in m)]==(f[(h,i)+tuple(m)]^a)
               for h,i,*m in states for a,b in group):
            yield f

def retention(f):
    return all(f[h,i]==f[h^1,i^1] for h,i in f)

def main():
    G=tuple(product((0,1),repeat=2))
    M=((0,0),(0,1)) # R07 column mirror and identity
    all_laws=list(operators(False,[(0,0)]))
    mirror=list(operators(False,M))
    full=list(operators(False,G))
    assert len(all_laws)==16 and sum(map(retention,all_laws))==4
    assert len(mirror)==4 and sum(map(retention,mirror))==2
    assert all(all(f[h,i]==f[0,0] for h,i in f) for f in mirror if retention(f))
    assert len(full)==2 and sum(map(retention,full))==0
    assert all(len({f[h,i]^i for h,i in f})==1 for f in full)
    marked=list(operators(True,G))
    assert len(marked)==4
    assert sum(all(f[h,i,j]==j for h,i,j in f) for f in marked)==1
    print("Unmarked selector counts before / after direct R07 mark retention")
    print("No covariance imposed        16 / 4")
    print("Column mirror alone           4 / 2")
    print("Role-preserving bit flips     2 / 0")
    print("With an arriving mark, four equivariant maps, exactly one keeps it")
if __name__=="__main__":main()
