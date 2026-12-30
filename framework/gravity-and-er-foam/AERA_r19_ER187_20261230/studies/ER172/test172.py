"""ER172 inherits the ER171 contact and contract controls. These are finite logic checks and exact source-algebra tests.
No choice of a physical coefficient, transaction or state is made here."""
import ast
import json
import runpy
from collections import Counter
from itertools import product
from pathlib import Path

root=Path(__file__).resolve().parent
q=root/'qmo'
rec=root/'records'
def read(f):return f.read_text(encoding='utf-8')
def load(f):return json.loads(read(f))

def seam():
    d=load(rec/'contact.json')
    assert d['construction']['identifications']==['l_12 ~ r_11']
    assert d['input_A']['matrix']==[['E','N'],['N','E']]
    assert d['input_B']['matrix']==[['N','E'],['E','N']]
    X={}
    for h,i,j,z in product('AB',range(2),range(2),range(2)):
        x=(h,i,j,z)
        uid='q' if x in (('A',0,1,0),('B',0,0,0)) else x
        value=(d['input_'+h]['matrix'][i][j]=='E')^bool(z)
        assert X.setdefault(uid,value)==value
    b0,b1,u=('B',0,1,0),('B',1,0,0),('A',0,1,1)
    assert len(X)==15 and not X['q'] and all(X[v] for v in (b0,b1,u))
    A,B=({k for k in X if k=='q' or k[0]==h} for h in 'AB')
    E=set(product(A,A))|set(product(B,B))
    assert len(E)==127 and (b0,u) not in E and (b1,u) not in E
    assert {v for v in X if (b0,v) in E and (v,u) in E}=={'q'}
    # The image is the same host pair with either arm.
    assert (b0[0],u[0])==(b1[0],u[0])
    # Removal-only filters preserve absence, even for complete internal relations.
    print('PASS 15 joined byte addresses. Neither mixed edge is in the maximal internal image. The host-pair projection merges both arms.')

def contracts():
    u=read(q/'UCM_RECOVERY_CANON_20260818.md')
    assert 'H = ancestry history' in ' '.join(u.split())
    assert 'PossibilitySet=R4(M,ER,Chi,A,W,H)' in ''.join(u.split())
    assert 'candidate coupling paths' in u
    d=load(q/'pipeline2_v0_4_phase4_completion.json')
    by={x['region']:x for x in d['pipeline_regions']}
    assert list(by)==['R'+str(i) for i in range(8)]
    assert 'pre_r4_ecology_state' in by['R3']['outputs']
    assert len(by['R4']['domain_inputs'])==5
    assert 'corridor candidate map' in read(q/'R4_DOMAIN_SPEC.md')
    assert 'corridor candidate map' not in by['R4']['domain_inputs']
    assert 'ancestry register' in by['R4']['domain_inputs']
    assert len(by['R4']['domain_outputs'])==6
    assert {'ancestry_map','corridor_candidates'}<=set(by['R4']['domain_outputs'])
    assert 'ordered_transformation_trace' in by['R5']['domain_outputs']
    assert 'chirality_write' in by['R4']['phase4_forbidden_operations']
    assert d['r4_r5_r6_operator_contract']['forward_sequence']==['R3','R4','R5','R6','R7']
    tree=ast.parse(read(q/'r4_r5_r6_reference_pseudocode.py.txt'))
    assert all(getattr(n,'name',None)!='build_corridor_candidates' for n in ast.walk(tree))
    call,=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='build_corridor_candidates']
    assert [ast.unparse(a) for a in call.args]==['state.manifolds','chi','adjacency','strain','state.ancestry']
    print('PASS UCM ancestry H, five Phase 4 inputs, six R4 outputs, the domain-sheet candidate map and the unimplemented builder call.')

from itertools import combinations
from math import comb


def recorded_ancestry():
    previous = None
    for k in (3, 4):
        doc = load(rec / ('R%d_history_manifold.json' % k))
        a = doc['ancestry_topology']
        fields = ['T'+str(i) for i in range(8)] + ['R'+str(i) for i in range(k+1)]
        assert a == {'preserved': True, 'lineage_layers': fields}
        assert doc['retention_topology']['inventory_retention'] == '113/113'
        assert doc['environment_manifold']['history_layers'] == fields
        assert doc['environment_manifold']['er_foam_record'] == fields
        if previous is not None:
            assert previous + ['R4'] == fields
        previous = fields
    print('PASS R3 and R4 archive. The ancestry lists have 12 and 13 stage labels. Only R4 was added.')


def layers():
    # I stays inside the orbit, O changes orbit only, S also changes stratum.
    # Position is within ONE fixed parent. Equal payloads at unequal positions
    # are different occurrences. One joint role is internal to the event.
    count = 0
    for n in range(7):
        for word in product('IOS', repeat=n):
            orbit, stratum = 0, 0
            events, fiber, moves, crossings = [], [], [], []
            for j, tag in enumerate(word, 1):
                item = (j, orbit, stratum, tag, ('same-token', 'B-role'))
                events.append(item)
                (fiber if tag == 'I' else moves).append(item)
                if tag != 'I':
                    orbit += 1
                if tag == 'S':
                    crossings.append(item)
                    stratum += 1
            merged = {}
            for item in fiber + moves + crossings:
                assert merged.setdefault(item[0], item) == item
            assert [merged[j] for j in sorted(merged)] == events
            assert len(fiber + moves + crossings) - len(events) == word.count('S')
            count += 1
    print('PASS', count, 'three-layer words through length 6. Crossings merged once and repeated slots retained.')


def certified_order():
    # Same labels depend on each other. c and a are independent. b depends
    # on both. Check every permitted adjacent swap, transporting original IDs,
    # and every predecessor-closed subset on the indicated alphabet.
    swaps = ideals = 0
    for n in range(7):
        for w in product('cab', repeat=n):
            def independent(i, j):
                return {w[i], w[j]} == {'a', 'c'}
            ids = list(range(n))
            c = [j for j in ids if w[j] == 'c']
            for i in range(n-1):
                if independent(i, i+1):
                    moved = ids[:]
                    moved[i], moved[i+1] = moved[i+1], moved[i]
                    assert [j for j in moved if w[j] == 'c'] == c
                    swaps += 1
            deps = [(i,j) for i,j in combinations(ids,2) if not independent(i,j)]
            for keep in product((False,True), repeat=n):
                if any(keep[j] and not keep[i] for i,j in deps):
                    continue
                retained = [j for j in c if keep[j]]
                assert retained == c[:len(retained)]
                ideals += 1
    # Combining independent types into one role would invalidate rank invariance.
    w = 'ac'
    assert independent(0,1)
    grouped = lambda order: [i for i in order if w[i] in {'a','c'}]
    assert grouped([0,1]).index(0) != grouped([1,0]).index(0)
    print('PASS', swaps, 'independent adjacent swaps and', ideals, 'order ideals through length 6. Same-type order and prefix checks.')


def all_deletions():
    cases = cuts = 0
    for m in range(1, 11):
        for k in range(1, m+1):
            counts = Counter()
            for subset in combinations(range(1, m+1), k):
                for r,j in enumerate(subset, 1):
                    missing = set(range(1,j)) - set(subset)
                    assert j - r == len(missing)
                    assert (j == r) == (not missing)
                    counts[r,j] += 1
            for r in range(1, k+1):
                js = [j for j in range(1, m+1) if counts[r,j]]
                assert js == list(range(r,m-k+r+1))
                assert sum(counts[r,j] for j in js) == comb(m,k)
                for j in range(1, m+1):
                    assert counts[r,j] == comb(j-1, r-1)*comb(m-j, k-r)
                    cases += 1
        for a in range(m+1):
            for b in range(a, m+1):
                diff = set(range(1, b+1)) - set(range(1, a+1))
                assert (len(diff)==1) == (b-a==1)
                if b-a == 1:
                    assert diff == {b}
                cuts += 1
    print('PASS', cases, 'rank and multiplicity comparisons and', cuts, 'nested prefix pairs for 1 to 10 parent visits.')


def readable(observations, answers):
    # Missing observation is a distinct unevaluated case, never "no visit".
    if any(o is None for o in observations):
        return None
    decoder = {}
    for o, answer in zip(observations, answers, strict=True):
        if decoder.setdefault(o,answer) != answer:
            return False
    return True


def repeated():
    mark, word = 0, []
    for j in range(4):
        word.append(('g',mark,1-mark))
        mark = 1-mark
    word = tuple(word)
    assert mark == 0 and word[0] == word[2] and word[1] == word[3]
    assert word[1][2] == word[3][2] == 0
    answer = (1,3)
    assert readable([word[:2],word],answer) is True
    assert readable([word,word],answer) is False
    assert readable([(word,1),(word,3)],answer) is True
    assert readable([None,word],answer) is None
    assert readable([word[0],word[2]],answer) is False
    # Comparing two different authorized views vs one unindexed image.
    equal_reads = ['common','common']
    distinct_labels = ['first cut','second cut']
    assert not readable(equal_reads, answer)
    assert readable(list(zip(distinct_labels,equal_reads)), answer)
    assert len(set(equal_reads)) == 1
    # A complete fixed four-argument signature, with either nomination forgotten.
    args = ('same previous connection',word,'updated environment','updated Bandwidth')
    assert not readable([args,args],answer)
    print('PASS g^4. Equal directed lifts in slots 1 and 3. Distinct prefixes, identical final unpointed inputs, and separate indexed reads.')


def observation_laws():
    cases = 0
    for obs in product(range(2), repeat=4):
        for answers in product(range(3), repeat=4):
            sets = [{o for o,a in zip(obs,answers) if a==v} for v in range(3)]
            disjoint = all(x.isdisjoint(y) for x,y in combinations(sets,2))
            exists = any(all(dec[o]==a for o,a in zip(obs,answers))
                         for dec in product(range(3),repeat=2))
            assert disjoint == exists == readable(obs,answers)
            cases += 1
    # Truth-table controls for two different retained logs, fixed other inputs.
    # Outputs are formal sets, with the empty family different from missing data.
    args = [('prior',log,'env','band') for log in ('short','long')]
    results = set()
    for views in product(('v','w'),repeat=2):
        for masks in product((frozenset(),frozenset({'lift'})), repeat=2):
            step = dict(zip(args,masks))
            actual = tuple(step[x] for x in args)
            same_v, same_g = views[0]==views[1], actual[0]==actual[1]
            results.add((same_v,same_g))
            assert readable(views,actual) == (not same_v or same_g)
    assert len(results)==4
    assert readable([None, frozenset()], (1,2)) is None
    print('PASS',cases,'finite decoder comparisons. All four reading and lift-family equality cases tested as logical possibilities only.')


if __name__ == '__main__':
    seam()
    contracts()
    recorded_ancestry()
    layers()
    certified_order()
    all_deletions()
    repeated()
    observation_laws()
    runpy.run_path(str(root/'repeat172.py'),run_name='__main__')

