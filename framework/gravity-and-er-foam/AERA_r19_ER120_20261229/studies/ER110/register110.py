"""Static R10 register. No physical Bandwidth permissions or visits are assumed.
If the R10 verifier is run separately, pass its ep list to verify(ep).
"""
from itertools import combinations, permutations

def verify(ep=None):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    contacts = (('A','B',0), ('D','C',0), ('A','D',1), ('B','C',1))
    if ep is not None:
        names={'q11':'A','q12':'B','q22':'C','q21':'D'}
        assert all(p==f'p{i}' and ia==ib for i,(p,a,ia,b,ib) in enumerate(ep,1))
        assert tuple((names[a],names[b],i) for p,a,i,b,j in ep)==contacts
    ports={'A':('01','10'),'B':('00','11'),'C':('01','10'),'D':('00','11')}
    seams={j:frozenset(((a,ports[a][i]),(b,ports[b][i])))
           for j,(a,b,i) in enumerate(contacts,1)}
    E=frozenset(seams)
    null={(h,p) for h in ports for p in ports[h]}
    X={(h,p) for h in ports for p in ('00','01','10','11')}
    occ=X-null
    assert set().union(*seams.values())==null and len(null)==8
    regs=[frozenset(s) for k in range(5) for s in combinations(sorted(E),k)]
    def images(S):
        return {p:next((seams[e] for e in S if p in seams[e]), frozenset((p,))) for p in X}
    Q={S:images(S) for S in regs}
    # Canonical quotient map. Keys and values are actual equivalence classes.
    def factor(S,T):
        assert S<=T
        m={Q[S][p]:Q[T][p] for p in X}
        assert all(m[Q[S][p]]==Q[T][p] for p in X)
        assert set(m.values())==set(Q[T].values())
        assert len(m)==16-len(S) and len(set(m.values()))==16-len(T)
        assert all(m[frozenset((p,))]==frozenset((p,)) for p in occ)
        assert all(m[Q[S][p]]<=null for p in null)
        if 1 in S: assert m[seams[1]]==seams[1]
        return m
    def compose(m,n):
        return {x:n[y] for x,y in m.items()}
    singles=diamonds=incl=chains=0
    for S in regs:
        assert all(x==y for x,y in factor(S,S).items())
        for T in regs:
            if not S<=T:continue
            incl+=1
            singles+=len(T-S)==1
            diamonds+=len(T-S)==2
            for U in regs:
                if T<=U:
                    chains+=1
                    assert compose(factor(S,T),factor(T,U))==factor(S,U)
    assert (len(regs),singles,diamonds,incl,chains)==(16,32,24,81,256)
    # Each fixed seam is used at most once in this assembly calculation.
    words=[w for k in range(5) for w in permutations(sorted(E),k)]
    rooted=[w for w in words if w and w[0]==1]
    assert len(words)==65 and len(rooted)==16 and sum(len(w)==4 for w in rooted)==6
    assert {w[1] for w in rooted if len(w)>1}=={2,3,4}
    assert {e for e in E-{1} if any(h=='B' for h,p in seams[e])}=={4}
    for w in words:
        S=frozenset()
        m=factor(S,S)
        for e in w:
            T=S|{e}
            m=compose(m,factor(S,T))
            S=T
        assert m==factor(frozenset(),S)
    print("PASS R10 static assembly. 16 registers, 32 covers, 24 square faces, 81 inclusions, 256 nested triples.")
    print("PASS 65 distinct prefixes, 16 starting P1, 6 full orders starting P1. Only P4 is an unused B seam immediately after P1.")
    print("PASS All quotient arrows fix occupied singletons and preserve null support. No physical admission or visit is inferred.")

if __name__=='__main__':
    verify()
