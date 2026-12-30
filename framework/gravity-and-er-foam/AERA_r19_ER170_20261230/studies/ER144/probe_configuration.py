"""Run the pinned configuration evaluator on an explicitly conditional test only."""
from pathlib import Path
import hashlib,itertools,runpy
p = Path(__file__).resolve().parent/"api"/"configuration_lift.py"
assert hashlib.sha256(p.read_bytes()).hexdigest()=="c0e8d15a5d0743283df92da5d9673f7dc5ca0d16bdba25fed6d0f72efd513b84"
m = runpy.run_path(str(p))
guards = sorted(m["GUARDS"])
# A one-successor diagnostic has unit weight by normalization. No P1 assignment.
def probe(witnesses, bits, target="t"):
    controls=dict(zip(guards,bits))
    events=[m["Event"](("i","j"),target,"step",o,controls) for o in witnesses]
    return m["configuration_row"]({"i":{"j":1},"j":{"i":1}},"s",
      {z:m["Configuration"](z,True,1) for z in ("s","t","t2")},
      {"i":1},events,realization_source="formal control only")
for key in ("e1","e2"):
    accepted=undefined=0
    for bits in itertools.product([False,True],repeat=len(guards)):
        try: result=probe([key],bits)
        except m["UndefinedLift"]:
            assert not all(bits)
            undefined+=1
        else:
            assert all(bits)
            accepted+=1
            assert result["status"]=="CONDITIONAL_SUPPLIED_REALIZATION_ONLY"
            assert result["event_receipts"][0]["source_witness"]==key
            assert result["kernel_row"]=={"t":1}
    print(key, accepted, 'accepted,',undefined,'undefined')
    assert accepted==1 and undefined==255
yes=[True]*len(guards)
a,b=probe(["e1"],yes),probe(["e2"],yes)
assert a["kernel_row"]==b["kernel_row"] and a["event_receipts"]!=b["event_receipts"]
assert probe(["e1"],yes,"t2")["kernel_row"]!=a["kernel_row"]
for request in ([""],["e1","e2"]):
    try: probe(request,yes)
    except ValueError as e: print(request,str(e))
    else: raise AssertionError("missing witness and duplicate cylinders must be rejected")
