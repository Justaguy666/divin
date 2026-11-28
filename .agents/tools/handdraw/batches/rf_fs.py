"""fs fin pass: the 13 fs swimmers + mottled sculpin with ray-built fins (see refin.py)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from refin import wrap, SPEC
import fs_a, fs_b
SPECIES = {}
for m in (fs_a, fs_b):
    SPECIES.update({k: v for k, v in wrap(m).items() if k.split('_swim_')[0].split('_move_')[0][3:] in SPEC})
