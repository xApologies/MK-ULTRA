"""Check the three local prefix cuts at every s- or b-bearing anchor."""
from triangle181 import S,B,U,E,HEADS,view,expanded,decode

def replay(word):
    counts=[0,0,0]
    answer=[]
    for a in word:
        start=tuple(counts)
        counts=[n+bool(a&e) for n,e in zip(counts,HEADS)]
        if a&(S|B):
            answer.append((a,start,tuple(counts)))
    return tuple(answer)

def fromlogs(logs):
    x,l,r=logs
    core=decode((tuple(z for z in x if z!=E),l,r))
    xs=iter(i for i,v in enumerate(x) if v!=E)
    answer=[]
    for a,(_,p,q),(_,j,k) in replay(core):
        i=next(xs)
        answer.append((a,(i,p,q),(i+1,j,k)))
    return tuple(answer)

def run():
    for ties in (False,True):
        count=0
        for w in expanded(5,ties):
            t=fromlogs(view(w))
            assert t==replay(w)
            count+=len(t)
        print('PASS E,U ties',ties, count,'anchor cut vector pairs.')
    assert replay((E,U,S))==replay((U,E,S))==replay((E|U,S))
if __name__=='__main__':
    run()
