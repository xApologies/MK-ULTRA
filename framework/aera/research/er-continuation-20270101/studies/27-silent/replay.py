"""Check the checkout, then run the QMO and H2 controls with source code."""
from pathlib import Path
import sys,subprocess
root=Path(__file__).resolve().parent
repo=Path(sys.argv[1]).resolve()
for file in ['audit_sources.py','replay/frames.py','selection/check_opposite.py']:
    subprocess.run([sys.executable,'-I','-B',str(root/file),str(repo)],check=True)
