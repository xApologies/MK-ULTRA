"""Replay the S37 query surface and distinguish readback from generated information."""
import importlib.util
import json
from pathlib import Path
base=Path(__file__).resolve().parent/"qmo"
spec=importlib.util.spec_from_file_location("s37",base/"transduction_runtime_v0_1.py")
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
rt=module.TransductionRuntime(base)
for k,file in [('objects','QMO_OBJECT_REGISTRY'),('formal','FORMAL_LAYER_REGISTRY'),('bandwidth','BANDWIDTH_ALGEBRA'),('agt','ALGEBRAIC_GEOMETRIC_TRANSLATOR'),('landscape','RESOLUTION_LANDSCAPE'),('uto','TRANSDUCTION_OBJECT_SCHEMA'),('roadmap','ROADMAP_STATE'),('history_hol','HISTORY_HOLONOMY_MODEL'),('chi_hol','CHIRALITY_IDENTITY_HOLONOMY'),('priority','RESEARCH_PRIORITY')]:
    assert getattr(rt,k)==json.loads((base/(file+'.json')).read_text())
objects=rt.objects['objects']
assert len(objects)==rt.objects["object_count"]==100
assert len({o["model_handle"] for o in objects})==100
n=0
for o in objects:
    h=o["model_handle"]
    assert rt.query("GET_OBJECT",handle=h)==o
    a=rt.query("VIEW",handle=h,resolution="R",bandwidth="B",history="H",scope="scope_a",local_domain="u")
    b=rt.query("VIEW",handle=h,resolution="R",bandwidth="B",history="H",scope="scope_b",local_domain="v")
    assert a==b
    assert a==rt.query("VIEW",handle=h,resolution="R",bandwidth="B",history="H",scope="scope_a",local_domain="v")
    assert a==rt.query("VIEW",handle=h,resolution="R",bandwidth="B",history="H",scope="scope_b",local_domain="u")
    assert rt.query("AVAILABLE_TRANSFORMS",handle=h,bandwidth="B")["status"]=="SCHEMA_LEVEL_UNTIL_INSTANCE_GENERATORS_ARE_LOADED"
    assert a['history']=='H'
    assert a['provenance']==o['provenance']==rt.query('GET_PROVENANCE',handle=h)
    n+=int(bool(a['provenance']))
    assert rt.query('HISTORY',handle=h)['model']==rt.history_hol
    assert rt.query("VIEW",handle=h,resolution="R",bandwidth="B",history="other")==dict(a,history="other")
    tr=rt.query("TRANSPORT",handle=h,path="test")
    assert tr['mutation_performed'] is False and tr['status']=="VALIDATION_REQUIRED"
    assert a==rt.query("VIEW",handle=h,resolution="R",bandwidth="B",history="H")
    assert 'DERIVATION' in rt.uto['query_contracts']
    try: rt.query("DERIVATION",handle=h)
    except KeyError as e: assert 'Unknown operation' in str(e)
    else: raise AssertionError("unexpected query dispatch")
print(f'S37. All {len(objects)} object handles return registry provenance, {n} nonempty. VIEW invariant to local_domain and scope arguments. History supplied by caller.')
print(f'S37. All {len(objects)} TRANSPORT probes required validation and performed no mutation. DERIVATION outside dispatched operations.')
h='@__er143_unregistered_control__'
assert rt.query("GET_OBJECT",handle=h) is None
v=rt.query("VIEW",handle=h)
assert v['formal_identity']==h and v["provenance"]==[]
print('S37 control. VIEW echoed an unregistered handle as formal identity. GET_OBJECT returned no record.')
d=json.loads((base/'DERIVATION_REGISTRY.json').read_text())
assert len(d['derivations'])==1 and d['derivations'][0]['nodes']==['@dependency_category','@transduction_connection','@holonomy_class']
print('S37. One derivation in DERIVATION_REGISTRY, D-0001, from dependency category to connection to holonomy.')
