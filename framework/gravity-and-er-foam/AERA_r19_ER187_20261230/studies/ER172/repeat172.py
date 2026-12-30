"""ER172. Run with python -I -B repeat172.py. Standard library only.

Diagnostic composite frame events in the repository's proposed correspondence.
The fixture's marked 'u' is unrelated to the Genesis site. The replay tests
record retention and endpoint visibility, not HistRead, P1, or (34.2075).
"""
import ast
import sys
from collections import Counter
from dataclasses import replace
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from types import ModuleType

if not __debug__:
    raise SystemExit('Run without -O so that all checks are active.')
sys.dont_write_bytecode = True
base = Path(__file__).resolve().parent / 'qmo'
digests = {
    'configuration_lift': 'c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84',
    'native_configuration_correspondence': '60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95',
    'test_native_configuration_correspondence': 'd0727b6e4c25eb1c9bd64c1418d5858d280c345c94cc72ba77a3b558e78b4148',
}
sources = {}
for name, digest in digests.items():
    path = base / (name + '.py.txt')
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise SystemExit('Source mismatch in ' + str(path))
    sources[name] = (raw, str(path))


def load(name):
    data, origin = sources[name]
    module = ModuleType(name)
    module.__file__ = origin
    sys.modules[name] = module
    exec(compile(data, origin, 'exec'), vars(module))
    return module


load('configuration_lift')
m = load('native_configuration_correspondence')
# Only evaluate the original fixture definitions. Skip its CLI and output writer.
data, origin = sources['test_native_configuration_correspondence']
fixture = ast.parse(data, filename=origin)
fixture.body = [n for n in fixture.body if 34 <= n.lineno <= 49 or n.lineno == 120]
env = {'m': m, 'F': Fraction, 'replace': replace}
exec(compile(fixture, origin, 'exec'), env)
start, limited, full = (env[k] for k in ('c', 'restricted', 'sector'))
P, Q = ('a', 'b', 'a'), ('a', 'c', 'a')


def row(c, sector):
    return m.correspondence_row(c, env['states'], env['kernel'], sector)


def advance(r, word):
    # Select an existing enumerated output for comparison. No kernel edits.
    result, = (x for x in r['outputs'].values() if x.history[-1].primitive_path == word)
    return result


def observable(c, r):
    return m.endpoint_key(c), r['events'], r['row'], r['endpoint_marginal']


r0 = row(start, limited)
first = advance(r0, P)
r1 = row(first, limited)
second = advance(r1, P)
r2 = row(second, limited)
assert r0['events'] == (P,)
assert observable(start, r0) == observable(first, r1) == observable(second, r2)
assert [len(x.history) for x in (start, first, second)] == [1, 2, 3]
assert first.history[:-1] == start.history and second.history[:-1] == first.history
prior, visit2, visit3 = second.history
assert visit2 == visit3 and visit2.site == start.marked == 'u'
assert prior.primitive_path == visit2.primitive_path == P
assert prior.protocol_id != visit2.protocol_id
print('PASS  Restricted P then P. History lengths 1, 2, 3. Equal records in slots 2 and 3.')
print('PASS  Equal endpoints including connections, event lists, next rows and marginals.')


def follow(*words):
    c = start
    for word in words:
        c = advance(row(c, full), word)
    return c


left, right = follow(P, Q, P), follow(Q, P, P)
assert left.history != right.history and Counter(left.history) == Counter(right.history)
assert left.history[0] == right.history[0] == prior
assert left.history[-1] == right.history[-1] == visit2
assert left.history[1:3] == right.history[2:0:-1]
rl, rr = row(left, full), row(right, full)
assert observable(left, rl) == observable(right, rr)
assert rl['outputs'] != rr['outputs']
print('PASS  Full fixture PQP versus QPP. Same record multiset and final record.')
print('PASS  Different ordered histories and full successors. Equal endpoint and next-row observations.')
