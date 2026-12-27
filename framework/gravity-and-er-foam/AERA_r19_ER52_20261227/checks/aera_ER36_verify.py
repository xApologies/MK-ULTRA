"""ER36 | Boundary incidence. Standard library, Python 3.10 or later.

No arguments runs exact finite checks and the Chapter 16 diagnostic.
--example prints a two-bead input. --case FILE evaluates a JSON input of
that form. --archive DIR also checks the ER33 snapshot on disk, where DIR is
framework/gravity-and-er-foam/AERA_r19_ER33_20261227 at xApologies/MK-ULTRA
commit 6acaca5811352b8b0cde277e6c9e309421794ed2. No writes or downloads.

Input semantics for --case
  Each bead supplies a separate finite, complete, monotone recovery system.
  Each string names a typed judgment, not an untyped carrier. Give records
  that differ in required context, History, witnesses or Resolution distinct
  names. Rules [premises, conclusion] must be validated AND rules. Premises
  are jointly usable and their order and arguments are part of the supplied
  rule. Repeating a premise assumes reuse. An empty premise list is an axiom.
  Resources that are spent require explicit state encoding. Do not flatten
  incompatible histories into one list. These conditions are external inputs.
  marked is the group of input tokens to withhold. background is what stays.
  targets maps user labels to required records, chosen before this test.
  A target can be a complete joint record or a particular address judgment.
  Reports dependence on offered inputs only. It cannot establish actual
  ancestry, boundary registration, occupancy, or dynamics from these rules.
"""
import argparse
import hashlib
from itertools import product
import json
from pathlib import Path
import zipfile
from io import BytesIO


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def subsets(s):
    s = tuple(s)
    for m in range(1 << len(s)):
        yield frozenset(x for i, x in enumerate(s) if (m >> i) & 1)


def close(seeds, rules):
    """Least forward closure with one finite derivation per reached label."""
    witness = {s: None for s in sorted(seeds)}
    while True:
        old = len(witness)
        for index, (premises, result) in enumerate(rules):
            if result not in witness and all(p in witness for p in premises):
                witness[result] = index
        if len(witness) == old:
            return witness


def solve(case):
    def label(x):
        return isinstance(x, str) and bool(x.strip())
    def tokens(xs):
        return isinstance(xs, list) and all(label(x) for x in xs)
    require(isinstance(case,dict) and case, "Need named beads")
    result = {}
    for bead, row in case.items():
        require(label(bead) and isinstance(row,dict) and
                set(row)=={'background','marked','rules','targets'}, "Check bead schema")
        base, mark, rules, targets = [row[k] for k in ('background','marked','rules','targets')]
        require(tokens(base) and tokens(mark) and mark and not set(base)&set(mark),
                "Separate the marked input tokens from the fixed background")
        require(isinstance(rules,list) and all(
            isinstance(r,list) and len(r)==2 and tokens(r[0]) and label(r[1])
            for r in rules), "Expected rules [list of premises, result]")
        require(isinstance(targets,dict) and targets and all(
            label(k) and label(v) for k,v in targets.items()), "Check targets")
        without = close(base, rules)
        full = close(base+mark, rules)
        status = {p: ("unrecovered" if target not in full else
                      "background_suffices" if target in without else "requires_marked_input")
                  for p,target in targets.items()}
        result[bead] = dict(target_status=status,
                            full_rule_witness=full, background_rule_witness=without)
    return result


def example():
    # §16.546. Assign b and c to example positions only for the exercise.
    return {label:dict(background=base, marked=['a'],
                       rules=[[['a'],'b'],[['a'],'c'],[['b','c'],'a']],
                       targets={'site 1':'b','site 2':'c'})
            for label,base in [('i',[]),('j',['b'])]}


def check_rules():
    # Exhaust all systems with one nontrivial premise set for each type of
    # Horn implication (three possible conclusions, 2^2 premise subsets each).
    # Independently enumerate ALL rule-closed supersets, including cycles.
    universe=frozenset('abc')
    masks=list(subsets(universe))
    all_rules=[(p,x) for x in 'abc' for p in subsets(universe-{x})]
    n=0
    for rules in subsets(all_rules):
        closed=[s for s in masks if all(not p<=s or x in s for p,x in rules)]
        for s in masks:
            exact=frozenset.intersection(*(z for z in closed if s<=z))
            require(exact==close(s,rules).keys(), 'closure mismatch')
            n+=1
    rows=solve(example())
    require(list(rows['i']['target_status'].values())==['requires_marked_input']*2,'i')
    require(list(rows['j']['target_status'].values())==
            ['background_suffices','requires_marked_input'],'j')
    r=[(['L'],'p'),(['R'],'p')]
    require(all('p' in close(x,r) for x in ['L','R','LR']) and
            'p' not in close([],r),'two occurrences')
    print('Three-record rule systems x seed sets:',n)


def check_theorem():
    # All Moore families on three elements, including nontrivial empty closure.
    u=frozenset('abc')
    masks=list(subsets(u))
    systems=tests=0
    for family in subsets(masks):
        if u not in family or any(x&y not in family for x in family for y in family):
            continue
        systems+=1
        C={s:frozenset.intersection(*(a for a in family if s<=a)) for s in masks}
        for base in masks:
            for g in u-C[base]:
                for bd in subsets(C[base|{g}]):
                    if g not in C[base|bd]:
                        continue
                    need=bd-C[base]
                    require(need and C[base|need]==C[base|bd]==C[base|{g}],'generation')
                    require(all(t&need for t in subsets(bd) if g in C[base|t]),'hitting')
                    tests+=1
    require(systems==61,'closure system count')
    print('Closure systems, admissible boundary recovery cases:', systems, tests)


def occurrence_check():
    # Each index is one COMPLETE occurrence in one fixed state and history.
    # Does merging by vertex keep the existence of a common occurrence?
    u=set(range(4))
    masks=list(subsets(u))
    count=false_positive=0
    for vertex in product(range(2),repeat=4):
        def image(s):
            return {vertex[i] for i in s}
        for registered in masks:
            saturated=all((vertex[i] in image(registered))==(i in registered) for i in u)
            all_good=True
            for marked in masks:
                direct=bool(marked&registered)
                coarse=bool(image(marked)&image(registered))
                require(not direct or coarse,'lost exact witness')
                count+=1
                if coarse and not direct:
                    all_good=False
                    false_positive+=1
            require(saturated==all_good,'fiber test')
    print('Occurrence joins, false positives from matching vertices only:',count,false_positive)


def boundary_check():
    # Every topology on a four-point labelled set. Finite preorders give
    # precisely these topologies via the minimal open neighborhood of a point.
    u=frozenset(range(4))
    arcs=[(x,y) for x in u for y in u if x!=y]
    masks=list(subsets(u))
    n=checks=0
    for pairs in subsets(arcs):
        near={x:{x}|{y for a,y in pairs if a==x} for x in u}
        if any(not near[y]<=near[x] for x in u for y in near[x]):
            continue
        n+=1
        opens=[s for s in masks if all(near[x]<=s for x in s)]
        # Closure via all closed supersets, independently of the tests below.
        cl={s:frozenset.intersection(*(u-o for o in opens if not o&s)) for s in masks}
        for P in masks:
            border=cl[P]&cl[u-P]
            for G in subsets(P):
                touch=border&cl[G]
                forced=border-cl[P-G]
                require(forced<=touch,'boundary containment')
                require(touch|(border&cl[P-G])==border,'finite cover')
                require(touch=={x for x in u if all(o&G and o-P for o in opens if x in o)},
                        'topological trace')
                require(forced=={x for x in border if any(o&P<=G for o in opens if x in o)},
                        'local necessity')
                checks+=1
    require(n==355,'topology count')
    print('Topologies on four points, marked-locus checks:',n,checks)


def trace(sources, ends, edges, hits, first=False):
    """Admitted single-history states only. All edges must preserve the mark.
    Return states witnessing a hit along at least one completable path.
    Mark completion states as terminal. Supports zero steps and directed cycles.
    """
    def walk(start, links, stop):
        seen=set(start)
        while True:
            more={b for a,b in links if a in seen and a not in stop}-seen
            if not more:
                return seen
            seen.update(more)
    forward=walk(sources,edges,hits if first else set())
    backward=walk(ends,[(b,a) for a,b in edges],set())
    return forward&backward&hits


def check_paths():
    # Independent reference: visit product states (node, previous hit flag).
    # For each query monitor whether the chosen hit has occurred by completion.
    nodes=range(4)
    edges=[(a,b) for a in nodes if a!=3 for b in nodes if b!=a]
    count=0
    for e in subsets(edges):
        for hits in subsets(nodes):
            for first in (False,True):
                exact=set()
                work=[(0,frozenset())]
                seen=set()
                while work:
                    u,mem=work.pop()
                    if (u,mem) in seen:
                        continue
                    seen.add((u,mem))
                    if u in hits and not (first and mem):
                        mem=mem|{u}
                    if u==3:
                        exact.update(mem)
                    work.extend((v,mem) for x,v in e if x==u)
                require(trace({0},{3},e,hits,first)==exact,'path composition')
                count+=1
    print('Completed path and first-hit queries:',count)


def check_archive(root):
    data = root/'sources'/'H2'
    src=(data/'RUNNER'/'MK43U_H2_concurrent_traversal_reconstructed.py.txt').read_bytes()
    snapshot=(data/'OUTPUT'/'T5_TIMESHELL_AND_SHARED_CHIRALITY.npz').read_bytes()
    require(hashlib.sha256(src).hexdigest()=='639d30b4fc6176a6c7c4349ebb4bf2fae36e7b9fc4f03d81c1a153d81565f30f',
            'runner is not ER33')
    require(hashlib.sha256(snapshot).hexdigest()=='45387a3919ac2443b5ca426e6297a732bb50f190e209a008caaee45fa7732dce',
            'snapshot is not ER33')
    with zipfile.ZipFile(BytesIO(snapshot)) as f:
        names=sorted(f.namelist())
        require(names==sorted(x+'.npy' for x in ['persistence','timeshell_interface_strength',
            'environment_chirality','shared_chirality','environment_persistent_memory']),
            'schema')
    print('ER33 snapshot inventory:',', '.join(names))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--example',action='store_true')
    group.add_argument('--case',type=Path)
    group.add_argument('--archive',type=Path)
    args=parser.parse_args()
    if args.example:
        print(json.dumps(example(),indent=2))
    elif args.case is not None:
        print(json.dumps(solve(json.loads(args.case.read_text(encoding='utf-8-sig'))),indent=2))
    else:
        check_rules()
        check_theorem()
        occurrence_check()
        boundary_check()
        check_paths()
        if args.archive is not None:
            check_archive(args.archive)
        print('PASS. Finite deductions only. No bead coordinates or law of motion inferred.')
