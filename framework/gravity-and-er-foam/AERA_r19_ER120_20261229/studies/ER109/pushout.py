"""Conditional endomorphisms of the registered one-point contact.
This tests address maps only. A state or witness can move over those addresses.
"""
from itertools import product
from collections import Counter
# Address digits use the ER107 orientation convention.
Q=('00','01','11','10')
A=('01','00','10','11')   # counterclockwise cyclic order from A0
B=('00','01','11','10')   # clockwise cyclic order from B0
def test():
    if not __debug__: raise RuntimeError("Enable assertions.")
    n=Counter()
    for a,b in product(product(range(4),repeat=4),repeat=2):
        # a,b encode the image index of each source occurrence in its own chart.
        n['pairs']+=1
        qA='q' if a[0]==0 else ('A',A[a[0]])
        qB='q' if b[0]==0 else ('B',B[b[0]])
        if qA!=qB:
            continue
        assert qA==qB=='q'
        n['descend']+=1
        perm=len(set(a))==len(set(b))==4
        # In each chart indices 0,2 are null. Indices 1,3 are occupied.
        typed=all((x-i)%2==0 for g in (a,b) for i,x in enumerate(g))
        n['automorphism']+=perm
        n['labeled']+=typed
        n['labeled_automorphism']+=typed and perm
        local=[]
        for g in (a,b):
            equivariant=all(g[(i+1)%4]==(g[i]+1)%4 for i in range(4))
            if equivariant: assert tuple(g)==tuple(range(4))
            local.append(equivariant)
        n['both_cycles']+=all(local)
    assert n==dict(pairs=65536,descend=4096,automorphism=36,labeled=64,labeled_automorphism=4,both_cycles=1)
    print("PASS of 65536 pairs of self-maps, 4096 agree on the one-point overlap. All fix the shared address.")
    print("PASS 64 preserve site labels, 36 are bijective, 4 do both. Only identity commutes with both cyclic orders.")
    print("Scope: registered host-preserving carrier maps only. No state-level event is inferred.")
if __name__=='__main__':test()
