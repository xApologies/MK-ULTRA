"""A nine-state observer on the conditional six-site projection. No schedule or fitted weights."""
sites=range(6)
def initial(x):
    lo,hi=min(x),max(x)
    assert len(set(x))==2
    s=tuple(j for j in sites if (x[j],x[j-1])==(lo,hi))
    assert len(s)==2 and s[1]-s[0]==3
    return tuple(x),s
def classify(state,j,lo=5):  # smaller of the two synchronized input holdings
    x,s=state
    if x[j]==lo:return None
    if j in s:return 0
    if x[j-1]==lo:return x[j]-x[j-1]
    return None
def record(s,j):
    assert j in s
    if len(s)==2:return tuple(i for i in s if i!=j)
    return tuple(sorted(((j+1)%6,(j+4)%6)))
def advance(state,j):
    x,s=state
    d=classify(state,j)
    if d is None:raise ValueError('No continuing step at this mark')
    if d==0:return x,record(s,j)
    y=list(x);y[j]-=d;y[j-1]+=d
    return tuple(y),s
