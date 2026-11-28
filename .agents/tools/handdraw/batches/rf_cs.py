"""cs fin pass: the 30 cs swimmers + 4 crawling fish with ray-built fins (see refin.py)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from refin import wrap, SPEC
import sp_a, sp_b, sp_c, sp_d, sp_e
SPECIES = {}
for m in (sp_a, sp_b, sp_c, sp_d, sp_e):
    SPECIES.update({k: v for k, v in wrap(m).items() if k.split('_swim_')[0].split('_move_')[0][3:] in SPEC})
