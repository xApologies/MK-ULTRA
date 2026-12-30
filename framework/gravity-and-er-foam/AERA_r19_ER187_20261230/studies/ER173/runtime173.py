"""ER173 source checks for R3/R4. Static AST comparison only.
No imported runtime, selected branch, fitted parameter or numerical simulation.
"""
from pathlib import Path
import ast


def source(name):
    path, = Path(__file__).resolve().parent.rglob(name + '.py.txt')
    return ast.parse(path.read_text(encoding='utf8'))


def signature_check():
    t = source('r4_r5_r6_reference_pseudocode')
    calls = {ast.unparse(n.func):n for n in ast.walk(t) if isinstance(n,ast.Call)}
    assert ast.unparse(calls['build_corridor_candidates'].args[-1]) == 'state.ancestry'
    fields = lambda call: {k.arg:ast.unparse(k.value) for k in calls[call].keywords}
    r4 = fields('state.with_R4_outputs')
    assert len(r4)==5 and 'ancestry_map' not in r4
    assert fields('recoverability_score')['ancestry'] == 'state.ancestry'
    assert fields('state.with_R5_outputs')['ordered_transformation_trace'] == 'resolved.trace'
    assert fields('apply_recursive_recovery_damping')['ancestry'] == 'state.ancestry'
    print('PASS Reference R4 output call has five explicit keywords. R4, R5 and R6 read state.ancestry.')


def write_check():
    t = source('RUN_R_WITH_LOCAL_CORRIDOR_STRESS')
    body = t.body[0]
    loop, = (n for n in body.body if isinstance(n,ast.For))
    # All subscript writes to the A and B input states occur at R2.
    writes = {(n.lineno,ast.unparse(n)) for n in ast.walk(loop) if isinstance(n,ast.Subscript)
              and isinstance(n.ctx,ast.Store) and ast.unparse(n.value) in ('A','B')}
    assert writes == {(38,"A['C']"),(39,"B['C']")}
    def subscript_reads(name):
        return {ast.literal_eval(n.slice) for n in ast.walk(loop) if isinstance(n,ast.Subscript)
                and isinstance(n.ctx,ast.Load) and ast.unparse(n.value)==name}
    assert subscript_reads('A') == subscript_reads('B') == {'P','C','chi','closure','shell'}
    # Stage-specific input checks. Preserve the source's own operator syntax.
    a = {n.lineno:n for n in ast.walk(loop) if type(n)==ast.Assign}
    eq = lambda line,statement: ast.dump(a[line])==ast.dump(ast.parse(statement).body[0])
    assert eq(55,"m=P1['regions']['T3']['environmental_effects']['corridor_memory']")
    assert eq(56,"env['corridor_memory']=(1-m)*env['corridor_memory']+m*surface")
    assert eq(57,"coupling_memory=float(np.mean(env['corridor_memory']))")
    assert eq(64,"candidate=pair_src*surface*env_context")
    assert "normalize01(env['adj_memory'] + env['corridor_memory'])" in ast.unparse(a[62])
    assert a[56] in loop.body and a[64] in loop.body
    assert 56 < min(n.lineno for n in loop.body if isinstance(n,ast.If))
    # Ledger is appended to, not supplied as a direct input of candidate formation.
    assert not any(isinstance(n,ast.Name) and n.id in {'ledger','pair_src','pair_enabled'}
                   for n in ast.walk(loop) if 18<=getattr(n,'lineno',0)<=25 or 55<=getattr(n,'lineno',0)<=57)
    assert all('ledger' not in ast.unparse(a[i]) for i in (62,64))
    gate = a[113].value
    assert ast.literal_eval(gate.values[[ast.literal_eval(k) for k in gate.keys].index('ancestry')]) is True
    assert ast.unparse(body.body[-1].value) == '(states, env, ledger, final_edge, snap)'
    print('PASS E050. Surface precedes exchange. Memory update precedes the pair gate. Candidate operands and separate returned ledger checked.')


if __name__=='__main__':
    signature_check()
    write_check()
