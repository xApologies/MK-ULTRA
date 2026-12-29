"""ER126. Reindex tagged presentations and the actual R01 relation.
The two-height comparison is the lower-only gluing of ER121–125.
All sites used here are combinatorial. No primitive-site realization is assumed.
"""
from itertools import product, combinations

def pull(index,along):
    # Element-by-element pullback. Keep the original element, not just its tag.
    return {(p,x) for p,v in index.items() for x,y in along.items() if v==y}

def check(data,d5,d6,d7,d10):
    c=data['construction']
    assert c['identifications']==['l_12 ~ r_11'] and c['shared_state_label']=='N'
    assert not c['empty_set_mutated'] and c['fusion_relation_nonempty']
    eta=c['fusion_relation']
    assert eta=='eta_star=(q,(L,l_12),(R,r_11),rho_star,FUSE)'
    assert data['interface']['contact_satisfied'] and data['interface']['label_compatible']
    assert data['formal_result']['physical_realization']=='NOT_CLAIMED'
    assert d5['checked']==128 and d6['section_count']==2
    # R06 uses a distinct labeled toy chart. Relabel it before comparing.
    def rename(p):
        host,k=p
        r,t=map(int,k[-2:])
        return host,('l' if host=='A' else 'r')+str(2-t)+str(r+1)
    assert {rename(p) for p in d6['D']}==set(d5['points'])
    assert {rename(p) for p in d6['qfiber']}==d5['shared']
    assert all(d6[s][k]==d5['label_of_point'](rename((s,k))) for s,k in d6['D'])
    assert {frozenset(map(rename,cls)) for cls in d6['fibers'].values()}==set(d5['classes'])
    assert d7['label_Q'](d7['q'])==0
    names={'q11':'A','q12':'B','q22':'C','q21':'D'}
    states={names[s.name]:s.chirality for s in d10['s2'].values()}
    assert states=={'A':'L','B':'R','C':'L','D':'R'}
    bits=tuple(product(range(2),repeat=2))
    raw={host:data['input_'+('A' if side=='L' else 'B')]['matrix'] for host,side in states.items()}
    for s in 'AB':
        for r,t in bits:
            label=raw[s][r][t]
            assert int(label=='E')==d7['label_raw']((s,r,t))
            assert label==d5[s][('l' if s=='A' else 'r')+str(r+1)+str(t+1)]
    ports={h:[(h,i,j,0) for i,j in bits if raw[h][i][j]=='N'] for h in states}
    edges={e:(ports[names[s]][i],ports[names[t]][j]) for e,s,i,t,j in d10['ep']}
    assert len(set(sum(edges.values(),())))==8
    a,b=edges['p1']
    assert (a,b)==(d7['a_star']+(0,),d7['b_star']+(0,))
    assert a==('A',0,1,0) and b==('B',0,0,0)
    u,v=a[:-1]+(1,),b[:-1]+(1,)
    print('PASS R01/R05/R06/R07. All 8 labeled toy addresses, the contact and all 7 quotient classes match after the stated R06 chart change.')
    for hosts in ['AB','ABCD']:
        for depth in (1,2):
            D={(s,i,j,z) for s in hosts for i,j in bits for z in range(depth)}
            occ={p:(int(raw[p[0]][p[1]][p[2]]=='E')^p[3]) for p in D}
            E={k:pair for k,pair in edges.items() if set(pair)<=D}
            assert len(E)==(1 if hosts=='AB' else 4)
            pi={p:frozenset({p}) for p in D}
            for pair in E.values():
                for p in pair:pi[p]=frozenset(pair)
            Q=set(pi.values());q=pi[b]
            assert q==pi[a]==frozenset({a,b})
            assert all(len({occ[x] for x in cl})==1 for cl in Q)
            assert len(Q)==len(D)-len(E)
            A={p:pi[p] for p in D if p[0]=='A'}
            B={p:pi[p] for p in D if p[0]=='B'}
            assert len(set(B.values()))==len(B)==4*depth
            assert set(A.values()) & set(B.values())=={q}
            PB=pull(pi,B)
            assert {p for p,x in PB if x==b}=={a,b}
            assert len(PB)==len(B)+(1 if hosts=='AB' else 2)
            # Equivalent to direct enumeration over the tagged fibers.
            assert PB=={(p,x) for x in B for p in B[x]}
            assert all(occ[p]==occ[x] for p,x in PB)
            wB=pull({eta:q},B)
            assert wB=={(eta,b)} and occ[b]==0
            # All subregions of B including empty, no support added on restriction.
            for n in range(len(B)+1):
                for sub in combinations(B,n):
                    assert pull({eta:q},{x:B[x] for x in sub})=={(w,x) for w,x in wB if x in sub}
            if depth==2:
                assert occ[u]==occ[v]==1 and u not in B[v] and pi[u]!=pi[v]
                assert {p for p,x in PB if x==v}=={v}
                assert pull({eta:q},{v:pi[v]})==set()
                base={x:pi[x[:-1]+(0,)] for x in B}
                assert pull({eta:q},base)=={(eta,b),(eta,v)}
                assert all(occ[x]!=occ[x[:-1]+(0,)] for x in B if x[3]==1)
                assert {x for x in B if B[x]==q}=={b}
                assert {x for x in B if base[x]==q}=={b,v}
                assert all(sum(cl==m for cl in B.values())==int(m in B.values()) for m in Q)
                assert {m for m in Q if m in A.values() and m in B.values()}=={q}
                if hosts=='ABCD':
                    assert not set.intersection(*[{pi[x] for x in D if x[0]==s} for s in hosts])
                # Fixed column exchange commutes with R07 mirror and recovers
                # the counterpart pattern, independent of a later event.
                assert d7['M_raw'](u[:-1])+(1,)==v
                for i,j in bits:
                    assert occ[('A',i,j,1)]==occ[('B',i,1-j,1)]
            print(f'PASS {hosts}, {depth} layer(s). Quotient {len(Q)}, B addresses {len(B)}, pullback pairs {len(PB)}. Restricted P1 relation supported exactly at b.')
            if depth==2:yield hosts,pi,occ,u,v,q,E

