"""Check the checkout, then run the H2 and neighbor controls with source code."""
from pathlib import Path
import sys,subprocess
root=Path(__file__).resolve().parent
repo=Path(sys.argv[1]).resolve()
for file in ['audit_sources.py','h2/check_h2.py','profiles/check_profiles.py']:
    subprocess.run([sys.executable,'-I','-B',str(root/file),str(repo)],check=True)
