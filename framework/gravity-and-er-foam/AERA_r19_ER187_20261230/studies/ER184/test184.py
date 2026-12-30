"""ER184 source checks and conditional comparisons. No physical generator."""
from itertools import product,combinations
from collections import defaultdict
from pathlib import Path
from math import comb
import json,ast
import layerlog184

root=Path(__file__).resolve().parent
def source():
    c=json.loads((root/'records/contact.json').read_text(encoding='utf8'))
    assert c['construction']['fusion_relation_nonempty'] and not c['construction']['empty_set_mutated']
    assert c['input_A']['matrix']==[['E','N'],['N','E']]
    assert c['input_B']['matrix']==[['N','E'],['E','N']]
    assert c['construction']['quotient_vertex_count']==7
    assert c['construction']['identifications']==['l_12 ~ r_11']
    def file(name):return (root/'qmo'/name).read_text(encoding='utf8')
    assert 'History is lifted simultaneously' in file('08_CHROMATIC_SET_LIFT.md')
    assert 'Composition preserves the full ordered portal word/History' in file('S14_VERA_RAINBOW_ROAD_LIVE_MODEL.md')
    assert 'H(gamma)=(p1,...,pn)' in file('R65_FINITE_SYSTEM_RESOLUTION_SHEAF_TEST.md')
    assert 'one pair relation' in file('R66_IRREDUCIBLE_GLOBAL_RESOLUTION_MULTI_BRANCH.md')
    assert '(X_D, H_D, y_D)' in file('RESOLUTION_OPERATOR_FORMAL_v0_2.md')
    a,b=[json.loads((root/f'records/R{i}test.json').read_text(encoding='utf8')) for i in (65,66)]
    assert a['T2_local_compatibility']['compatible_edge_families']==64
    assert a['T3_independent_global_state']['extensions_per_compatible_family']==2
    assert a['T4_derived_global_state']['extensions_per_compatible_family']==1
    sample=a['T6_rainbow_road_action']['sample']
    assert {k:s['admissible'] for k,s in sample.items()}=={'12':True,'23':True,'31':False}
    assert sample['31']['target'] is None
    L,R=[ast.literal_eval(sample[k]['target'])for k in ('12','23')]
    assert all(edge[:2]==('b','b') for edge in L[:3]+R[:3])
    assert L[-1]==R[-1]==1 and tuple(e[2] for e in L[:3])==(0,1,0) and tuple(e[2] for e in R[:3])==(1,0,0)
    assert b['T2_r65_cover_correction']['status']=='PASS_CORRECTION'
    assert b['T7_rainbow_section_transport']['status']=='PASS_SYNTHESIS'
    print('PASS R01, E016, RR-011, Resolution, R65 and R66. T6 admissible labels 12 and 23, unavailable label 31. No identification with P1.')

def gap_counts():
    checks=0
    for N in range(10):
        for j in range(N+1):
            for portals in combinations(range(1,N+1),j):
                candidates=set(range(1,N+1))-set(portals)
                bounds=(0,)+portals+(N+1,)
                gaps=tuple(y-x-1 for x,y in zip(bounds,bounds[1:]))
                assert sum(gaps)==len(candidates)
                for k in range(N-j+1):
                    placements=list(combinations(sorted(candidates),k))
                    assert len(placements)==comb(N-j,k)
                    if k==N-j:
                        only,=placements
                        assert tuple(sum(x<i<y for i in only)for x,y in zip(bounds,bounds[1:]))==gaps
                    checks+=1
    print('PASS',checks,'portal-mask and write-count comparisons through nine positions. Full complement recovers the gap counts.')

def boundary():
    # An independent finite comparison, not a reconstruction of R65's
    # unstated transition rule. Values are labels only.
    edges=list(product((0,1),repeat=3))
    groups=defaultdict(set)
    for X,L,R in product(edges,repeat=3):
        if X[1]==L[0] and X[0]==R[0] and L[1]==R[1]:
            groups[L,R].add(X)
    assert len(groups)==32 and all(len(X)==2 for X in groups.values())
    assert sum(len(X)for X in groups.values())==64
    assert all(len({e[:2]for e in X})==1 for X in groups.values())
    print('PASS Binary edge comparison. 64 compatible boundary triples, 32 distinct incident pairs, two possible opposite-edge labels per pair.')

def factors():
    # Explicit free word example on the span b -> X -> parent and b -> B -> parent.
    # At a fixed comparison object, a restriction is deletion of unsupported
    # letters with their parent positions retained. Composition is concatenation.
    def take(w,alphabet):return tuple(item for item in w if item[1] in alphabet)
    count=0
    for n in range(7):
        for w in product('pExO',repeat=n):
            h=tuple(enumerate(w,1))
            X=take(h,'pEx')
            B=take(h,'pO')
            b=take(h,'p')
            assert take(X,'p')==take(B,'p')==b
            for k in range(n+1):
                assert X==take(h[:k],'pEx')+take(h[k:],'pEx')
                assert b==take(h[:k],'p')+take(h[k:],'p')
            count+=1
    # Total category of a finite contravariant diagram. Each field
    # carries a two-element action group at one object. An arrow U -> V
    # over an inclusion carries an action on U. Composition restricts the
    # second action back to U and adds modulo two. No physical actions.
    sites=frozenset('bsuX')
    def subsets(s):
        return tuple(frozenset(sub)for k in range(len(s)+1)for sub in combinations(sorted(s),k))
    def compose(a,b):
        u,v,g=a
        w,z,h=b
        assert v==w and u<=v<=z and g<=u and h<=v
        return (u,z,g^(h&u))
    tests=0
    for local in subsets(sites):
        for rho_action in subsets(local):
            rho=(local,sites,rho_action)
            for source in subsets(local):
                for g in subsets(source):
                    incoming=(source,sites,g)
                    possible=[(source,local,x) for x in subsets(source)]
                    answers=[a for a in possible if compose(a,rho)==incoming]
                    answer,=answers
                    assert answer[2]==g^(rho_action&source)
                    if answer[2]:
                        assert not any(compose(a,rho)==incoming for a in possible if not a[2])
                    tests+=1
    # Identity on b and s, nonidentity on the extra relation field X.
    alpha=(sites,sites,frozenset('X'))
    for key in ('b','s','X'):
        U=frozenset(key)
        rho=(U,sites,frozenset())
        assert (compose(rho,alpha)==rho)==(key!='X')
    print('PASS',count,'position-preserving word restrictions and',tests,'finite cartesian factorization problems. These illustrate the supplied comparison, not native cartesianness.')


def closure_read():
    # Four abstract histories with the same resident, displayed endpoints
    # and two selected visits. There is one middle slot. Internal stages
    # here belong to a parent operation, without creating an extra portal.
    cases=('elsewhere','independent','transport','closure')
    def complete(x):
        return ('resident', (1,3), x!='elsewhere', x)
    def possible(read,answer):
        groups=defaultdict(set)
        for x in cases:
            groups[read(complete(x))].add(answer(x))
        return all(len(a)==1 for a in groups.values())
    def prefix(k):
        return lambda r:r[:k]
    q=(lambda x:x!='elsewhere',lambda x:x=='independent',lambda x:x)
    for k,expected in [(2,(False,False,False)),(3,(True,False,False)),(4,(True,True,True))]:
        r=prefix(k)
        assert all(r(r(complete(x)))==r(complete(x)) for x in cases)
        assert tuple(possible(r,a) for a in q)==expected
    # Binary decisions here are arbitrary test questions, not a departure rule.
    for k,n in [(2,2),(3,4),(4,16)]:
        count=0
        for bits in product((False,True),repeat=4):
            out=dict(zip(cases,bits))
            count+=possible(prefix(k),out.__getitem__)
        assert count==n
    print('PASS Three idempotent observations on four abstract histories. Of 16 binary questions, respectively 2, 4 and 16 descend.')

if __name__=='__main__':
    source()
    layerlog184.test()
    factors()
    gap_counts()
    boundary()
    closure_read()
    print('PASS Conditional results only. No physical coefficient, P1 assignment, independent generator or proof access was supplied.')

