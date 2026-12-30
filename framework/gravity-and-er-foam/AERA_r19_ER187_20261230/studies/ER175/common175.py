"""ER175. Common marked paths in the proposed finite GR-QMO sector.

Python 3.11+ standard library. Run with assertions enabled. All frame values
and kernel entries come from the archived diagnostic. Admitted-edge masks
are exhaustive logical alternatives, with each full mask its own coverage
witness. No law on masks, weight, or P1 assignment is introduced.
"""
from dataclasses import replace
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys
from types import ModuleType

root = Path(__file__).resolve().parent
qmo = root / 'qmo'


def load_sources():
    """Use the original modules, including their own primitive checks."""
    names = ['configuration_lift', 'native_configuration_correspondence']
    saved = {name:sys.modules.get(name) for name in names}
    try:
        for name in names:
            source = qmo / (name + '.py.txt')
            mod = ModuleType(name)
            mod.__file__ = str(source)
            sys.modules[name] = mod
            exec(compile(source.read_text(encoding='utf-8'), str(source), 'exec'), vars(mod))
        fixture = qmo / 'test_native_configuration_correspondence.py.txt'
        lines = fixture.read_text(encoding='utf-8').splitlines()
        ns = {'F': F, 'm': mod}
        # Lines 34 through 49 contain only the original fixture definitions.
        exec(compile('\n'.join(lines[33:49]), str(fixture), 'exec'), ns)
        return mod, ns['c'], ns['states'], ns['kernel'], ns['sector']
    finally:
        for name, old in saved.items():
            if old is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = old


def check():
    if not __debug__:
        raise ValueError('Run with assertions enabled')
    m, initial, states, kernel, declaration = load_sources()
    assert initial.marked == 'u' and initial.nodes == (('u','a'),('v','b'),('w','c'))
    assert declaration.horizon == 2 and declaration.block == ('a','b','c')
    assert declaration.premise_status == 'PROPOSED_NOT_ADOPTED'
    assert initial.history[-1].protocol_id != declaration.bandwidth_protocol
    # The fixture's own older prefix is preserved. Its distinct protocol
    # supplies no edge constraint for the histories generated below.
    block = declaration.block
    positive = tuple((x,y) for x,y in product(block,repeat=2) if kernel[x][y]>0)
    assert len(positive) == 9 and set(positive) == set(declaration.admitted_edges)

    def edges(words):
        return frozenset((x,y) for w in words for x,y in zip(w,w[1:]))

    def masks():
        for k in range(1,len(positive)+1):
            for rel in combinations(positive,k):
                if {x for x,y in rel}==set(block):
                    yield replace(declaration, admitted_edges=rel, positive_edges=rel)

    def next_words(c, sector):
        return frozenset(''.join(word) for word in m.enumerate_events(c, states, kernel, sector))

    def protected(c, result, w):
        assert result.marked==c.marked=='u' and result.edges==c.edges
        assert (result.path_source,result.valuation,result.metric_source)==(c.path_source,c.valuation,c.metric_source)
        old, new = dict(c.nodes), dict(result.nodes)
        assert old['u']==w[0] and new['u']==w[-1]
        assert old['v']==new['v']=='b' and old['w']==new['w']=='c'
        for key in old:
            u,v = states[old[key]], states[new[key]]
            assert (u.chirality,u.layer,u.admissible)==(v.chirality,v.layer,v.admissible)
        assert result.history[:-1]==c.history
        entry = result.history[-1]
        assert (entry.site,entry.primitive_path,entry.protocol_id)==('u',tuple(w),declaration.bandwidth_protocol)
        assert len(entry.frame_word)==len(w)-1
        assert m.validate_configuration(result, states)==new
        # Direct check of the intervening primitive state. This examination
        # does not assign the partial path a new committed block in result.
        if len(w)==3:
            mid=m.assemble(c,states,tuple(w[:2]),declaration.bandwidth_protocol)
            protected(c,mid,w[:2])

    def evolve(words):
        c=initial
        for w in words:
            row=m.correspondence_row(c,states,kernel,declaration)
            assert row['status']=='PROPOSED_EXPLICIT_CORRESPONDENCE_NOT_NATIVE_ADOPTION'
            result,=[r for r in row['outputs'].values() if r.history[-1].primitive_path==tuple(w)]
            protected(c,result,w)
            c=result
        assert m.endpoint_key(c)==m.endpoint_key(initial)
        return c

    sectors = list(masks())
    assert len(sectors)==343
    # Enumerate all admitted words independently and compare with source code.
    all_words=next_words(initial,declaration)
    assert len(all_words)==9
    table={}
    for sector in sectors:
        mask=frozenset(sector.admitted_edges)
        words=next_words(initial,sector)
        assert words=={w for w in all_words if edges([w])<=mask}
        table[mask]=words
    assert len(table)==343
    # Every positive edge subset can be retained by a covering mask.
    # Since all rows have three possible targets here, the intersection of
    # masks compatible with a fixed subset is exactly the subset itself.
    for k in range(len(positive)+1):
        for known in combinations(positive,k):
            fixed=frozenset(known)
            candidates=[r for r in table if fixed<=r]
            assert candidates and frozenset.intersection(*candidates)==fixed
    print('PASS GR-QMO primitive fixture. All 343 covering relations and 512 possible positive edge subsets checked.')

    def compare(first, second, expected, common):
        choices=[]
        masks_by_origin=[]
        words_by_origin=[]
        origins=[]
        for sequence in (first,second):
            c=evolve(sequence)
            origins.append(c)
            admitted=set()
            for sector in sectors:
                mask=frozenset(sector.admitted_edges)
                if not edges(sequence)<=mask:
                    continue
                # Independently check every previously earned block from
                # its actual starting state under this same sector.
                old=initial
                for w in sequence:
                    assert w in next_words(old,sector)
                    old=m.assemble(old,states,tuple(w),sector.bandwidth_protocol)
                assert old==c
                admitted.add(mask)
                future=next_words(c,sector)
                assert future==table[mask]
                choices.append(future)
            masks_by_origin.append(admitted)
            words_by_origin.append(frozenset.intersection(*(table[r] for r in admitted)))
        a,b=masks_by_origin
        assert (len(a),len(b),len(a&b),len(a|b),len(choices))==expected
        assert origins[0].history[-1]!=origins[1].history[-1]
        assert m.endpoint_key(origins[0])==m.endpoint_key(origins[1])
        assert frozenset.intersection(*choices)==common
        assert any(len(w)>1 for w in choices)
        if not common:
            assert not set.intersection(*({w[:2] for w in futures} for futures in choices))
            assert words_by_origin==[{'aba'},{'aca'}]
        # At fixed original sector, all nine common words are available.
        # Their frame projections agree and the ordered prefixes stay distinct.
        assert all(next_words(c,declaration)==all_words for c in origins)
        for w in all_words:
            new=[m.assemble(c,states,tuple(w),declaration.bandwidth_protocol) for c in origins]
            for c,r in zip(origins,new):
                protected(c,r,w)
            assert m.endpoint_key(new[0])==m.endpoint_key(new[1])
            assert new[0].history[-1]==new[1].history[-1]
            assert new[0].history!=new[1].history
            if w in common:
                assert m.endpoint_key(new[0])==m.endpoint_key(initial)
                assert new[0].history[-1].frame_word[0]!=m.I
        print('PASS', ' '.join(first), 'versus', ' '.join(second),
              'sector counts (left, right, both, union, origin-sector pairs)', expected,
              'common two-edge words', sorted(common))
        return origins

    compare(('aba',),('aca',),(112,112,32,192,224),set())
    compare(('aba','aaa'),('aba','aca'),(56,32,16,72,88),{'aba'})
    prior=compare(('abc','cba'),('aba','aca'),(32,32,8,56,64),{'aba'})
    assert edges(('abc','cba'))&edges(('aba','aca'))==edges(('aba',))
    # The next mask could differ if stationarity or a matching recurrence
    # certificate is dropped. This tests free variation, not actual scheduling.
    for c in prior:
        candidates=[next_words(c,sector) for sector in sectors]
        assert not set.intersection(*({w[:2] for w in family} for family in candidates))
    print('PASS Free next-sector variation. No common first edge. The earlier protocol string alone cannot identify a mask.')
    print('PASS Fixed original sector. Nine common two-step words with mark, chirality, unmarked labels and distinct prefixes retained.')
    print('Scope: diagnostic frame replay only. There is no P1 event, slot correspondence, recursive spatial closure or physical selection here.')


if __name__=='__main__':
    check()
