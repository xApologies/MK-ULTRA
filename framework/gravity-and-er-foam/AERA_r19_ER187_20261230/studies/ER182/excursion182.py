"""ER182. Conditional color-stream comparison, not event or closure permission.
Each X entry is a single role transition or a separate X write.
Coarse R61 means are stipulated at the compared positions as in ER181.
"""
from itertools import product
from collections import Counter

def mean(x,y):
    return (x+y)//2

def path(word):
    d=4
    yield (2,d)
    for w in word:
        if w=='T':d = 5 if d==4 else 4
        else:assert w=='E'
        yield (2,d)

def verify(limit=10):
    assert {d for d in range(1,7) if mean(2,4)==mean(2,d)==3}=={4,5}
    total=returns=0
    for n in range(limit+1):
        full=set()
        returning=[]
        for word in product('TE',repeat=n):
            total+=1
            readings=tuple(path(word))
            full.add(readings)
            assert all(mean(a,d)==3 for a,d in readings)
            assert word==tuple('T' if r!=s else 'E' for r,s in zip(readings,readings[1:]))
            d=tuple(v for a,v in readings)
            moved=lambda row:len(set(row))>1
            assert moved(d)==('T' in word)
            for i in range(n+1):
                assert moved(d)==(moved(d[:i+1]) or moved(d[i:]))
            if d[-1]==d[0]:
                assert sum(a-b for a,b in zip(d[1:],d))==0
                returning.append(d)
        assert len(full)==2**n
        assert len(returning)==2**max(n-1,0) and sum(len(set(t))==1 for t in returning)==1
        returns+=len(returning)
        # Fixed source and target. Take every subset of interior samples.
        for keep in product((False,True),repeat=max(n-1,0)):
            obs=Counter(tuple(v for v,b in zip(d[1:-1],keep) if b) for d in returning)
            assert len(obs)==2**sum(keep)
            assert set(obs.values())=={2**keep.count(False)}
            # For an observed 5 every candidate moved. All observed d equal to 4
            # permits both rest and motion iff at least one interior cut is hidden.
            quiet=(4,)*sum(keep)
            assert (obs[quiet]>1)==(False in keep)
        for i in range(n+1):
            for j in range(i,n+1):
                sizes=(i,j-i,n-j)
                count=sum(d[i]==d[j]==4 for d in returning)
                assert count==2**sum(max(k-1,0) for k in sizes)
    print('PASS',total,'conditional toggle/refresh words through length',limit,
          'including',returns,'returns. Full reverse profiles, all interior sample masks,',
          'three-stage splits and movement under composition checked.')
if __name__=='__main__':verify()
