"""Run optional pinned checkouts with assertions active, without writing to the checkout."""
from pathlib import Path
import sys,subprocess
if not __debug__:raise RuntimeError('Use assertions')
repo=Path(sys.argv[1]).resolve()
root=Path(__file__).resolve().parent
checks=[('source/check_provenance.py',None),('selection/check_selection.py',None),
        ('gate/replay_gate.py','gate/receipt.txt'),('order/replay_order.py','order/receipt.txt'),
        ('order/replay_reentry.py','order/return_receipt.txt')]
for f,target in checks:
    result=subprocess.run([sys.executable,'-I','-B',str(root/f),str(repo)],check=True,text=True,stdout=subprocess.PIPE)
    if target:assert result.stdout==(root/target).read_text()
    print(f)
    print(result.stdout,end='')
print('PASS all pinned replay checks')
