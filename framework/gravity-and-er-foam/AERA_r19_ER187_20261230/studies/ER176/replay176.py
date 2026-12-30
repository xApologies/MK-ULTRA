"""Replay the archived formulas from an extracted ER176 bundle, Python 3.11 and NumPy."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
sys.dont_write_bytecode=True
if not __debug__:
    raise ValueError('Run with assertions enabled')
import check176, surface176, face176, timing176
for module in (check176,face176,timing176,surface176):
    module.audit(root)
