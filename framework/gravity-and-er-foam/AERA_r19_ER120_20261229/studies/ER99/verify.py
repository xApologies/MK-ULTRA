"""Reproduce ER99 checks using Python 3 and SymPy, offline."""
from pathlib import Path
from subprocess import run
import sys
import returns

root=Path(__file__).resolve().parent
table=returns.run()
returns.check(table==(root/'walks.tsv').read_text(encoding='utf-8'),
              'all twenty-eight recorded routes reproduced in order')
for script in ['winding_check.py','clock_check.py','graph_check.py','cone.py']:
    print('Running',script,flush=True)
    run([sys.executable,'-B','-u',str(root/script)],check=True)
print('Complete. These checks supply no physical input or observed cone.')

