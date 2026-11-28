"""cs retrofit: the 14 clear spring species re-shaded with smooth ramps (and reshaped heads)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from refin import SMOOTH
import rf_cs
SPECIES = {k: v for k, v in rf_cs.SPECIES.items() if k.split('_swim_')[0][3:] in SMOOTH}
