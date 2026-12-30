"""ER174. Reconstruct run-local joins from the archived H2 ledgers.

Read-only source and data audit. Decimal strings are compared as stored and
as exact rationals. Cycle numbers index logged passes within a run. They
do not designate internal events, parent append tokens or Genesis addresses.
"""
import ast
import csv
from pathlib import Path
from fractions import Fraction
from itertools import combinations

ROOT = Path(__file__).resolve().parent
PRIMARY = 'R0_R7_three_cycle_metrics.csv'
DISABLED = 'PAIR_CLOSURE_ABLATION_R0_R7.csv'
RUNNER = 'MK43U_H2_concurrent_traversal_reconstructed.py.txt'


def origin():
    # Inspect published calls and output transport, without executing the runner.
    source = (ROOT/'qmo'/RUNNER).read_text(encoding='utf-8')
    tree = ast.parse(source)
    calls = {node.lineno: node for node in ast.walk(tree) if isinstance(node, ast.Call)}
    expected = {
        538: 'run_T(2, True, True)',
        539: 'run_R(PRIMARY_T_STATES, PRIMARY_T_ENV, 3, True, True)',
        545: 'run_T(2, False, False)',
        546: 'run_R(ABL_T_STATES, ABL_T_ENV, 3, False, False)',
        605: f"write_csv(LEDGER / '{PRIMARY}', R_LEDGER)",
        608: f"write_csv(LEDGER / '{DISABLED}', ABL_R_LEDGER)",
    }
    for line, expression in expected.items():
        assert ast.dump(calls[line])==ast.dump(ast.parse(expression, mode='eval').body)
    functions={fn.name:fn for fn in tree.body if isinstance(fn,ast.FunctionDef)}
    def keys(fn):
        return {ast.literal_eval(k) for k in functions[fn].body[0].value.keys}
    assert keys('new_h')=={'label','C','shell','P','closure','adj','chi'}
    assert keys('new_env')=={'chi','adj_memory','corridor_memory','persistent_memory'}
    assert ast.unparse(functions['run_T'].body[-1].value)=='(states, env, ledger, snap)'
    assert all(not (isinstance(n,ast.Name) and n.id in {'T_LEDGER','T_SNAP','ABL_T_LEDGER','ABL_T_SNAP'})
               for n in ast.walk(functions['run_R']))
    for fn in ('run_T','run_R'):
        assert all(not (isinstance(n,ast.Subscript) and ast.unparse(n.slice)=="'label'")
                   for n in ast.walk(functions[fn]))
    assert all(ast.unparse(calls[i].func)=='metric' and
               ast.unparse(calls[i].args[0])=='R_LEDGER' and
               ast.unparse(calls[i].args[1])=='c' and
               ast.literal_eval(calls[i].args[2])==stage
               for i,stage in ((655,'R2'),(656,'R3'),(657,'R4')))
    assert ast.dump(functions['metric'].body[0].body[0].test)==ast.dump(ast.parse(
        "r.get('cycle')==cycle and r.get('stage')==stage and r.get('metric')==name",mode='eval').body)
    print('PASS Host and environment dictionaries, separate T ledger and R inputs, and retrospective R2-R4 metric lookup by cycle, stage and metric.')
    run, = [n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run_R']
    assert ast.unparse(run.body[-1].value)=='(states, env, ledger, final_edge, snap)'
    assert [ast.unparse(n.value) for n in run.body if isinstance(n,ast.AnnAssign)
            and ast.unparse(n.target)=='ledger']==['[]']
    loop, = [n for n in run.body if isinstance(n,ast.For)]
    assert ast.unparse(loop.target)=='cycle' and ast.unparse(loop.iter)=='range(1, cycles + 1)'
    # The loop records the cycle as metadata and as the optional snapshot key.
    # The explicit stage calculations do not read the accumulating ledger.
    assert all(not isinstance(n,ast.Name) or n.id != 'ledger' or
               not isinstance(n.ctx,ast.Load) or n.lineno in (427,505)
               for n in ast.walk(loop))
    assert [n.lineno for n in ast.walk(loop) if isinstance(n,ast.Call) and ast.unparse(n.func)=='ledger.append']==[427,505]
    rows = []
    for n in ast.walk(loop):
        if not isinstance(n, ast.Dict) or not (382<=n.lineno<=458):
            continue
        fields = {ast.literal_eval(k):v for k,v in zip(n.keys,n.values)}
        assert set(fields)=={'stage','cycle','metric','value'}
        assert ast.unparse(fields['cycle'])=='cycle'
        stage, metric = (ast.literal_eval(fields[key]) for key in ('stage','metric'))
        if stage=='R0':
            assert ast.literal_eval(fields['value'])==1
        rows.append((stage,metric))
    assert [sum(s==f'R{i}' for s,_ in rows) for i in range(5)]==[2,2,6,1,6]
    print('PASS H2 runner. Separate T/R calls, cycle numbering, fresh ledgers, explicit R0-R4 outputs, two CSV write calls and separate return values.')
    return set(rows)


def values(path, names):
    with (ROOT/'records'/path).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==108
    data={i:{} for i in (1,2,3)}
    for r in rows:
        key=(r['stage'],r['metric'])
        slot=data[int(r['cycle'])]
        assert key not in slot and set(r)=={'cycle','stage','metric','value'}
        slot[key]=r['value']
    for slot in data.values():
        assert len(slot)==36
        assert {k for k in slot if k[0] in ('R0','R1','R2','R3','R4')}==names
    return data


def replay():
    if not __debug__:
        raise ValueError('Run without -O')
    names=origin()
    joined={}
    for path in (PRIMARY, DISABLED):
        data=values(path,names)
        def classes(keys, numeric=False):
            convert=Fraction if numeric else str
            blocks={}
            for cycle,slot in data.items():
                key=tuple((s,f,convert(slot[s,f])) for s,f in sorted(keys))
                blocks.setdefault(key,[]).append(cycle)
            return tuple(tuple(c) for c in blocks.values())
        r2={k for k in names if k[0]=='R2'}
        early={k for k in names if k[0] in ('R0','R1','R2')}
        r3={k for k in names if k[0]=='R3'}
        r4={k for k in names if k[0]=='R4'}
        one=((1,2,3),)
        two=((1,),(2,3))
        three=((1,),(2,),(3,))
        expected=one if path==PRIMARY else two
        for numeric in (False,True):
            assert classes(r2,numeric)==classes(early,numeric)==expected
            assert classes(r3,numeric)==three
            assert classes(r4,numeric)==(three if path==PRIMARY else one)
        gross={k for k in r2 if k[1].startswith('gross_exchange_')}
        assert len(gross)==2
        assert classes(r2-gross)==one
        for fields in (r2,early):
            counts={1:0,2:0}
            for n in range(len(fields)+1):
                for sub in combinations(sorted(fields),n):
                    count=len(classes(sub))
                    assert count==1+(path==DISABLED and bool(gross.intersection(sub)))
                    counts[count]+=1
            # Empty projection is included.
            if path==PRIMARY:
                assert counts=={1:2**len(fields),2:0}
            else:
                assert counts=={1:2**(len(fields)-2),2:3*2**(len(fields)-2)}
        for cycle,slot in data.items():
            tag=path,cycle
            assert tag not in joined
            joined[tag]=tuple(tuple((key,slot[key]) for key in sorted(keys))
                              for keys in (early,r3,r4))
        label='Primary' if path==PRIMARY else 'Pair disabled'
        print(f'PASS {label}. R2 and R0-R2 partitions {classes(early)}, R3 {classes(r3)}, R4 {classes(r4)}. All 64 R2 and 1024 R0-R2 column subsets checked.')
    assert len(joined)==6 and len({cycle for _,cycle in joined})==3
    assert all([len(group) for group in item]==[10,1,6] for item in joined.values())
    print('PASS Six complete (run,cycle) joins from R0-R2 to R3 and R4. Cycle alone repeats across the two runs.')


if __name__=='__main__':
    replay()
