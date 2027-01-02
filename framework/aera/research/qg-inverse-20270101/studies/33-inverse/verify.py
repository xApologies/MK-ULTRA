"""Run all exact checks. Needs Python 3 and SymPy. Does not access the network."""
from pathlib import Path
import csv,hashlib,sys,subprocess
import sympy
here=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use Python with assertions enabled")
def rows(name):
    with (here/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def say(*args):print(*args,flush=True)
say("Python",sys.version.split()[0],"SymPy",sympy.__version__)
manifest=here/'SHA256SUMS.txt'
if manifest.is_file():
    for line in manifest.read_text(encoding='utf8').splitlines():
        digest,fn=line.split('  ',1)
        assert hashlib.sha256((here/fn).read_bytes()).hexdigest()==digest,fn
    say("PASS  Package digests")
check=rows('audit35.csv')
assert [int(z['Item']) for z in check]==list(range(1,36))
assert all(z['old_pages'] and z['r19_pages'] and z['old_limit'] and z['r19_limit'] for z in check)
assert [sum(z[col].startswith('PASS') for z in check) for col in ('01 Nov • first','01 Nov • amended','30 Dec • registry scope')]==[31,35,15]
assert sum(z['30 Dec • registry scope']=='PARTIAL' for z in check)==19
assert [z['Item'] for z in check if z['30 Dec • registry scope']=='COMPATIBLE']==['12']
sources=rows('sources.csv')
assert len({z['repository_path'] for z in sources})==34
assert [z['sha256'] for z in sources if 'Graviton Audit(2)' in z['repository_path']]==[z['sha256'] for z in rows('manuscripts.csv') if z['submitted_name'].endswith('.md')]
assert [z['sha256'] for z in sources if z['repository_path'].endswith('joint_history.csv')]==[hashlib.sha256((here/'input/joint_history.csv').read_bytes()).hexdigest()]
say("PASS  Audit rows, status counts, 34 unique source paths, checklist digest crosswalk and archived input")
for name in ['verify_charts','verify_spin_history','verify_tt_area','qmo_check']:
    say("\n",name)
    subprocess.run([sys.executable,'-I','-B','-X','utf8',str(here/(name+'.py'))],check=True,cwd=here)
say("\nAll listed checks passed. Analytical proofs and physical identification require separate review.")

