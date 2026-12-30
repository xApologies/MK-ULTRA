"""ER144. Check the unchanged GR-QMO frame fixtures with different exact histories.
Run with Python 3 (without -O) and the repository root as sole argument.
The three original files may instead be supplied together in one directory.
"""
import contextlib
from dataclasses import replace
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
if not __debug__:
    raise RuntimeError("Run without -O")
base = Path(sys.argv[1]).resolve()
api = base / "api" / "gr-qmo"
def source(relative, digest):
    f = api / relative if api.exists() else base / Path(relative).name
    if hashlib.sha256(f.read_bytes()).hexdigest() != digest:
        raise ValueError("Source SHA-256 mismatch: " + str(f))
    return f

accepted = source("mk43_integration/configuration_lift.py",
                  "c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84")
module = source("mk43_integration/native_configuration_correspondence.py",
                "60a7cdfee71b258b6de05107c450c275f38feeff13d7ff0c11c3f8c46e82ea95")
fixture = source("tests/test_native_configuration_correspondence.py",
                 "d0727b6e4c25eb1c9bd64c1418d5858d280c345c94cc72ba77a3b558e78b4148")
with tempfile.TemporaryDirectory() as temp:
    report = Path(temp) / "checks.json"
    store = {"__name__": "__main__", "__file__": str(fixture)}
    sys.argv = [str(fixture), "--module", str(module), "--accepted-module", str(accepted),
                "--output", str(report)]
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            exec(compile(fixture.read_bytes(), str(fixture), "exec"), store)
        except SystemExit as result:
            if result.code != 0:
                raise
    checks = json.loads(report.read_text())
    assert checks["failed"] == 0 and checks["passed"] == 231
print("Original GR-QMO fixture checks passed:", checks["passed"])

m = store["m"]
def advance(origins, sector):
    """Return the family of successors indexed by the common primitive event."""
    assert len({c.history for c in origins}) == len(origins)
    assert len({m.endpoint_key(c) for c in origins}) == 1
    rows = [m.correspondence_row(c, store["states"], store["kernel"], sector)
            for c in origins]
    ref = rows[0]
    for row in rows:
        assert row["events"] == ref["events"]
        assert row["row"] == ref["row"]
        assert row["endpoint_marginal"] == ref["endpoint_marginal"]
    for key in ref["outputs"]:
        successors = [row["outputs"][key] for row in rows]
        for before, after in zip(origins, successors):
            assert after.history[:-1] == before.history
            assert before.marked == after.marked
            assert before.edges == after.edges
            assert before.metric_source == after.metric_source
        assert len({c.history for c in successors}) == len(origins)
        assert len({c.history[-1] for c in successors}) == 1
        assert len({m.endpoint_key(c) for c in successors}) == 1
        yield successors

# All examples, weights, sectors and initial histories come from the original fixture.
fibers = store["row"]["endpoint_fibers"]
assert len(fibers) == 3
count = 0
for fiber in fibers.values():
    origins = [item["complete_successor"] for item in fiber]
    assert len(origins) == 3
    for first in advance(origins, store["sector"]):
        for second in advance(first, store["sector"]):
            count += len(second)
assert count == 729
print("Three endpoints with three histories each, two further horizon-two blocks:",
      count, "exact continuations. Same events, probabilities, suffixes and endpoints per fiber.")

# The supplied restricted relation a->b, b->a, c->c is functional.
# Use the fixture's single primitive step protocol instead of the length-two block.
# Initial histories pass structural validation. Their prior dynamics are not certified.
pair = [store["c"], store["interleaved"]]
single = replace(store["restricted"], horizon=1)
word = []
for j in single.block:  # inspect the unique outgoing action at every admitted primitive
    assert sum(1 for a, b in single.admitted_edges if a == j) == 1
for _ in range(2):
    pair, = advance(pair, single)
    word.append(pair[0].history[-1].primitive_path)
assert word == [("a", "b"), ("b", "a")]
assert m.endpoint_key(pair[0]) == m.endpoint_key(store["c"])
print("Two distinct valid histories. Restricted one-step protocol:", word,
      "same endpoint after the return, distinct archived prefixes, fixed mark.")
print("Scope: diagnostic replay only. No native protocol, Genesis edge, geometry change or P1 transport inferred.")
