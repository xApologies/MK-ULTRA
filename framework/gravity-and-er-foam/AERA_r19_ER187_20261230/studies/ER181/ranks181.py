"""Recover a named s occurrence by local prefix counts alone.
Requires compatible histories. The triangle decoder checks global compatibility.
"""
from triangle181 import S,B,U,E,view,expanded
from anchors181 import replay

def target_boundaries(logs):
    x,l,r=logs
    if any(not a&(B|U) for a in r):
        raise ValueError("The simple rank decoder needs a role on every b1u entry")
    def s_entries(w,other):
        rank=0
        for i,a in enumerate(w):
            after=rank+bool(a&other)
            if a&S:yield (i,rank,after)
            rank=after
    prefix={(0,0):0}
    b=u=0
    for j,role in enumerate(r,1):
        b+=bool(role&B)
        u+=bool(role&U)
        assert (b,u) not in prefix
        prefix[b,u]=j
    result=[]
    for (i,b0,b1),(j,u0,u1) in zip(s_entries(x,B),s_entries(l,U),strict=True):
        start=prefix[b0,u0]
        end=prefix[b1,u1]
        assert end-start==int((b1,u1)!=(b0,u0))
        p=S|(B if b0!=b1 else 0)|(U if u0!=u1 else 0)
        result.append((p,(i,j,start),(i+1,j+1,end)))
    return tuple(result)

def run():
    for ties in (False,True):
        checks=0
        for w in expanded(5,ties):
            answer=target_boundaries(view(w))
            assert answer==tuple(a for a in replay(w) if a[0]&S)
            checks+=len(answer)
        print('PASS Direct prefix recovery for s, E and U may coincide =',ties,checks,'s cut pairs.')
    # A private b1u update in a gap can occur on either side of s.
    try:target_boundaries(((S,),(S,),(0,)))
    except ValueError:pass
    else:raise AssertionError("A private third-row entry violates strict advancement")
if __name__=='__main__':run()
