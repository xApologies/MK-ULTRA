"""ER103 seed and interface tests, and a reusable conditional update.
Integers use xyz as binary digits. The functions deliberately require the
caller to supply every site, contact, relative embedding and event law.
"""
from itertools import permutations,combinations,product,groupby


def check(ok,title):
    if not ok:raise AssertionError(title)
    print('PASS',title)

def graph(s,pairs,orient,gate):
    """Evaluate a supplied ordered domain, including explicit negatives.
    Supply all relevant pairs. An omitted gate value is never a rejection.
    This checks incidence only, not physical admission of the event.
    """
    out=set()
    for i,j in pairs:
        if (i,j) not in orient:raise KeyError(('missing orientation',i,j))
        verdict=gate(s[i],s[j],orient[i,j])
        if type(verdict) is not bool: raise ValueError('Boolean gate required')
        if verdict:out.add((i,j))
    return out

def update(s,E,local,orientation_after,domain_after,gate):
    """Simultaneous incoming-state evaluation of Phase III / N.7a.
    Retains the indices of incoming neighbors. local is a family indexed by i.
    This is one event, not a default schedule. Supply a new E on reevaluation.
    """
    if any(i not in s or j not in s for i,j in E): raise KeyError('unknown neighbor')
    N={i:{j:s[j] for j in s if (i,j) in E} for i in s}
    p={i:local[i](s[i],N[i]) for i in s}
    orient=orientation_after(s,E,p)
    return p,graph(p,domain_after,orient,gate)

def obstruction(rows):
    """Return a conflict witness for a proposed Boolean table or None.
    rows are (addressed_request, complete_hashable_input, required_boolean).
    No conflict only establishes abstract factorization on the supplied rows.
    """
    seen={}
    for q,x,v in rows:
        if x in seen and seen[x][1]!=v:return seen[x][0],q
        seen[x]=(q,v)
    return None

def z(i):return i&1
def n(i):return int(i.bit_count()%2==0)
def one(i,j):return (i^j).bit_count()==1
def project(i,j):return z(i),z(j)
def collapse(seq):return tuple(k for k,_ in groupby(seq))

def test():
    lower=[0,4,2,6]
    upper=[i+1 for i in lower]
    check([n(i) for i in lower]==[1,0,0,1] and [n(i) for i in upper]==[0,1,1,0],'four-quadrant seeds form the full-diagonal stack')
    check(all(n(i)+n(i+1)==1 for i in lower),'all four columns read occupied in the union projection')
    for pair,wrong in [((0,1),(0,7)),((4,5),(4,3))]:
        check(obstruction([(p,project(*p),one(*p)) for p in (pair,wrong)])==(pair,wrong),
              f'same layer-pair gate cannot make the split from {pair[0]:03b}')
    routes=[(0,4,5),(0,1,5)]
    projected=[tuple(map(z,r)) for r in routes]
    check(projected==[(0,0,1),(0,1,1)] and all(collapse(w)==(0,1) for w in projected),'both projected words have one hold and the same crossing')
    check(all(sum(i==j for i,j in zip(w,w[1:]))==1 for w in projected),'a loopless two-seed graph cannot realize either two-step word literally')
    # Eight isometries of a square, permuting 00,01,10,11.
    Q=range(4)
    iso=[f for f in permutations(Q) if all(one(i,j)==one(f[i],f[j]) for i,j in combinations(Q,2))]
    align=[f for f in iso if all(n(2*i)!=n(2*f[i]+1) for i in Q)]
    def det(f):
        vec=lambda i:((f[i]>>1)-(f[0]>>1), (f[i]&1)-(f[0]&1))
        (x,y),(a,b)=vec(2),vec(1)
        return x*b-y*a
    patterns=lambda fs:{(f[0]==0,f[2]==2) for f in fs}
    check(len(iso)==8 and len(align)==4 and patterns(align)==set(product([0,1],repeat=2)),'four complementary square registrations give all four contact outcomes')
    proper=[f for f in align if det(f)==1]
    check(len(proper)==2 and patterns(proper)=={(True,True),(False,False)},'preserving the directed normal couples the two named contacts')
    check([f for f in proper if f[0]==0]==[tuple(Q)],'one registered corner fixes the normal-preserving comparison')
    check([f for f in align if f[0]==0 and f[2]==2]==[tuple(Q)],'two named contacts fix the comparison even with reflections')
    seams={(i,j) for i,j in product(lower,upper) if n(i)==n(j)==0}
    check(len(seams)==4 and all((i^j).bit_count()==2 for i,j in seams),'four cross-layer null pairs, all at Hamming distance two')
    check(all(n(i)!=n(j) for i,j in combinations(range(8),2) if one(i,j)),'all twelve single-bit contacts fail the null-null test')
    for u,v in [(4,1),(2,7)]:
        q=lambda i:u if i==v else i
        check((u,v) in seams and len(set(map(q,range(8))))==7 and
              (len(set(tuple(map(q,r)) for r in routes))==1)==(v==1),'one seam gives seven classes, merge of the queried middles = '+str(v==1))
    q=lambda i:4 if i==1 else i
    partial=[(0,4),(1,5)]
    check(q(partial[0][1])==q(partial[1][0]) and partial[0][1]!=partial[1][0],'a composable quotient word need not lift')
    # Injective port usage in the nine-seed source example.
    used=[(i,j%2) for j in range(8) for i in (j,j+1)]
    check(len(set(used))==16 and 9*4-8==28 and 8-9+1==0,'snake uses distinct ports and has no independent signed cycle')
    for size in range(2,7):
        pairs=list(combinations(range(size),2))
        for mask in range(1<<len(pairs)):
            edges=[e for i,e in enumerate(pairs) if (mask>>i)&1]
            counts=[sum(v in e for e in edges) for v in range(size)]
            if max(counts)>2:continue
            seen={0}
            for _ in range(size):
                for i,j in edges:
                    if i in seen or j in seen:seen.update([i,j])
            if len(seen)==size:
                assert len(edges)-size+1 in (0,1)
                assert sum(d-2 for d in counts)==2*(len(edges)-size)
    check(True,'cycle-rank bound on every connected simple graph of degree at most two through six vertices')
    # Abstract inputs only. A supplied new comparison can add a link absent on input.
    s={0:'L',1:'U',2:'U'}
    E={(0,1)}
    evt={i:lambda x,N:(x,tuple(N.items())) for i in s}
    p,F=update(s,E,evt,lambda *args:{(0,1):False,(0,2):True},[(0,1),(0,2)],lambda x,y,r:r)
    check(p[0]==('L',((1,'U'),)) and F=={(0,2)},'incoming neighbors have different roles from successor tests')
    try:graph(p,[(0,2)],{},lambda *r:False)
    except KeyError:check(True,'missing orientation is reported and never treated as rejection')
    else:raise AssertionError('incomplete records passed')

if __name__=='__main__':test()
