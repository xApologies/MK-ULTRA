"""Check the stated arithmetic. Optional repository path verifies the pinned sources."""
import sys,csv,hashlib,json,ast
from fractions import Fraction as F
from pathlib import Path
if not __debug__:raise RuntimeError('Enable assertions')
# Decimal strings denote the fractions written in the H2 script, not machine floats.
old,add,hold=map(F,('0.90','0.10','0.90'))
assert old+add==1 and hold*(old+add)==F(9,10)
p=hold*old;q=hold*add
assert p==F(81,100) and q==F(9,100)
assert hold==p+q and add==q/(p+q)
print('PASS documented composition. Old memory 81/100, incoming 9/100, total retention 9/10.')
if len(sys.argv)==2:
    root=Path(sys.argv[1])
    with (Path(__file__).resolve().parents[1]/'sources.csv').open() as f:rows=list(csv.DictReader(f))
    data={}
    for r in rows:
        path=root/r['repository_path'];blob=path.read_bytes()
        assert hashlib.sha256(blob).hexdigest()==r['sha256'],path
        data[path.name]=blob
    text=data['MK43U_H2_concurrent_traversal_reconstructed.py.txt'].decode()
    fn=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='run_R')
    assert "env['adj_memory'] = 0.90*env['adj_memory'] + 0.10*exchange_map"==text.splitlines()[420].strip()
    assert "env[k] *= 0.90"==text.splitlines()[516].strip()
    assert 'adj_memory' in text.splitlines()[515]
    assert 'coupling_interface_exposure' in text.splitlines()[403]
    assert 'corridor_memory' in text.splitlines()[423]
    assert 'local_adjacency_weight' not in ast.unparse(fn)
    assert 'dynamic_history_retention' not in ast.unparse(fn)
    pipe=json.loads(data['phase3_ready_pipeline.json'],parse_float=F)['regions']
    assert pipe['T2']['environmental_effects']['local_adjacency_weight']==F(1,10)
    assert pipe['T7']['environmental_effects']['dynamic_history_retention']==F(1,10)
    assert pipe['T6']['environmental_effects']['coupling_interface_exposure']==F(3,25)
    assert pipe['T3']['environmental_effects']['corridor_memory']==F(11,100)
    contract=json.loads(data['OPERATOR_CONTRACT.json'])
    assert 'slow decay increment' in contract['reconstructed_execution_layer']['R7_environment_relaxation']
    print('PASS',len(rows),'file digests, original R2 and R7 literals, pipeline inputs and reconstruction contract.')

