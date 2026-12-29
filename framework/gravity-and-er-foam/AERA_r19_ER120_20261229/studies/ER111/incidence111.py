"""Derived incidence comparison on the aligned R10 diagram.
D records a one-digit chart comparison. K counts shared null classes.
No term represents a transition, metric, strength or physical weight.
"""
from itertools import product, combinations
from fractions import Fraction


def rank(M):
    a=[list(map(Fraction,row)) for row in M]
    i=0
    for j in range(len(a[0])):
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None: continue
        a[k],a[i]=a[i],a[k]
        for t in range(i+1,len(a)):
            scale=a[t][j]/a[i][j]
            a[t]=[x-scale*y for x,y in zip(a[t],a[i])]
        i+=1
    return i


def matrix(rows,cols,fn):
    return tuple(tuple(fn(r,c) for c in cols) for r in rows)


def transpose(M):
    return tuple(zip(*M))


def mul(M,N):
    return matrix(M,transpose(N),lambda r,c: sum(x*y for x,y in zip(r,c)))


def sub(M,N):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(M,N))


def verify(ep=None):
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    hosts='ABCD'
    edges={1:('A','B',0),2:('D','C',0),3:('A','D',1),4:('B','C',1)}
    if ep is not None:
        names={'q11':'A','q12':'B','q22':'C','q21':'D'}
        assert [(f'p{k}',x,i,y,i) for k,(x,y,i) in edges.items()]==[
            (e,names[x],i,names[y],j) for e,x,i,y,j in ep]
    null=list(product(hosts,range(2)))
    occ=list(product(hosts,range(2)))   # separate type, index = occupied row
    starts={h:('01','10') if h in 'AC' else ('00','11') for h in hosts}
    def at(p,occupied):
        h,i=p
        row,col=starts[h][i]
        return row,str(int(col)^int(occupied))
    def role(p,w):
        if p[0]!=w[0]: return None
        a,b=at(p,False),at(w,True)
        assert sum(x!=y for x,y in zip(a,b))==1
        return 'I' if a[0]==b[0] else 'O'
    assert at(('A',0),False)==('0','1') and at(('B',0),False)==('0','0')
    assert [at(('B',i),True) for i in (0,1)]==[('0','1'),('1','0')]
    D=matrix(null,occ,lambda p,w: int(role(p,w) is not None))
    assert sum(map(sum,D))==16
    parts={s:matrix(null,occ,lambda p,w:int(role(p,w)==s)) for s in 'IO'}
    X=matrix(hosts,occ,lambda h,w:int(w[0]==h))
    E=frozenset(edges)
    sets=[frozenset(s) for n in range(5) for s in combinations(sorted(E),n)]
    K={};P={}
    for S in sets:
        # Null classes are either one tagged port or the two specified in a seam.
        image={p:frozenset([p]) for p in null}
        for e in S:
            a,b,i=edges[e]; A=(a,i);B=(b,i)
            assert len(image[A])==len(image[B])==1
            image[A]=image[B]=frozenset([A,B])
        P[S]=matrix(null,null,lambda x,y:int(image[x]==image[y]))
        K[S]=mul(mul(transpose(D),P[S]),D)
        nbr={w:{image[p] for p in null if role(p,w)} for w in occ}
        # Independent calculation from sets of neighbors in the quotient.
        assert K[S]==matrix(occ,occ,lambda x,y:len(nbr[x]&nbr[y]))
        def count(a,b):
            if a==b:return 2
            return sum({a,b}==set(edges[e][:2]) for e in S)
        H=matrix(hosts,hosts,count)
        assert mul(mul(transpose(X),H),X)==K[S]
        assert K[S][2]==K[S][3] and transpose(K[S])[2]==transpose(K[S])[3]
        assert rank(K[S])==(3 if S==E else 4)
    assert len(set(K.values()))==16
    additions=p1=faces=0
    for S in sets:
        for e in sorted(E-S):
            additions+=1
            T=S|{e}; a,b,i=edges[e]
            deltaP=sub(P[T],P[S]); deltaK=sub(K[T],K[S])
            assert deltaP==matrix(null,null,lambda p,r:int({p,r}=={(a,i),(b,i)}))
            assert deltaK==matrix(occ,occ,lambda x,y:int({x[0],y[0]}=={a,b}))
            cross=tuple(tuple(deltaK[j][k] for k,y in enumerate(occ) if y[0]==b)
                        for j,x in enumerate(occ) if x[0]==a)
            assert cross==((1,1),(1,1)) and rank(cross)==1 and rank(deltaK)==2
            assert sum(map(sum,deltaK))==8
            if e==1:
                p1+=1
                # Keep each incidence role. No rule relating the two roles is assumed.
                for g,h in product('IO',repeat=2):
                    block=mul(mul(transpose(parts[g]),deltaP),parts[h])
                    ab=tuple(tuple(block[j][k] for k in (2,3)) for j in (0,1))
                    assert ab==matrix('IO','IO',lambda x,y:int((x,y)==(g,h)))
        for e,f in combinations(sorted(E-S),2):
            faces+=1
            assert sub(K[S|{e,f}],K[S|{f}])==sub(K[S|{e}],K[S])
    assert (additions,p1,faces)==(32,8,24)
    print('PASS 16 R10 registers. K equals both shared-null counts and the host factorization. K distinguishes all registers and never separates the two B sites.')
    print('PASS 32 single additions including 8 P1 contexts. Each delta has rank 2 and its new two-by-two cross block all ones, rank 1. All 24 mixed differences vanish.')
    print('PASS P1 with both incidence roles kept. Each ordered role pair recovers one of four distinct A-B entries. No role pairing or physical transition supplied.')


if __name__=='__main__': verify()
