"""One-sided alignment of two complete ordered role logs in each u gap.

S = s change, D = b1 change, J = both in one update. Letters are role
supports, not native transaction identifiers. Trials assume distinct local
positions and one entry per affected side. No physical ordering is added.
"""
from itertools import product
from math import factorial

def frontier(word):
    r=0
    out=[]
    for action in word:
        if action in 'SJ':
            out.append((r,int(action=='J')))
        r+=action in 'DJ'
    return r,tuple(out)

def recover(n,data):
    letters=[]
    consumed=0
    for r,j in data:
        if j not in (0,1) or not consumed<=r or r+j>n:
            raise ValueError('Inconsistent role frontier')
        letters.append('D'*(r-consumed))
        letters.append('J' if j else 'S')
        consumed=r+j
    letters.append('D'*(n-consumed))
    return ''.join(letters)

def verify():
    total=0
    for n in range(5):
        for m in range(5):
            words=set()
            for keys in product(range(2*n+1),repeat=m):
                data=tuple(divmod(k,2) for k in keys)
                try:
                    w=recover(n,data)
                except ValueError:
                    assert any(a+j>b for (a,j),(b,_) in zip(data,data[1:]))
                    continue
                assert frontier(w)==(n,data)
                assert w not in words
                words.add(w)
            assert len(words)==sum(factorial(m+n-j)//(factorial(m-j)*factorial(n-j)*factorial(j)) for j in range(min(m,n)+1))
            total+=len(words)
    assert frontier('SD')[1][0][0]==frontier('J')[1][0][0]
    assert frontier('SD')[1][0][1]==frontier('DS')[1][0][1]
    print('PASS one-sided rank and joint data bijection for gap lengths 0 to 4:',total,'word patterns.')

if __name__=='__main__':
    if not __debug__:raise ValueError('Use assertions')
    verify()
