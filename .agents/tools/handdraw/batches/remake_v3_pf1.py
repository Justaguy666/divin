"""planted freshwater (pf) remake v3, batch 1 - the spritesig round (Khoi 27 Nov 2026): the cherry shrimp (shared the bw wood
shrimp's frame) and the dwarf chain loach Yasuhikotakia sidthimunki (shared the siamese algae eater's) get their own builds.
Move sheets (move + idle), sizes kept.  Built on the approved bones: bb7 prawn() for the shrimp, outline / Vol / fx fins for the
loach.  Photos: Wikimedia Commons / iNaturalist (cherry_*, ysid_* in refs_pf1)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os
from PIL import Image
from volume import *
from volume import barbel
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_cs7 import amp
from remake_v3_fs2 import fx
from remake_v3_bb7 import prawn
from remake_v3_hs2 import fan


# ------------------------------------------------------------------------------------------------ cherry shrimp 32x16
# cherry_01 / _22 (Neocaridina davidi, red form): a SMALL, STRONGLY ARCHED shrimp - the back humped at the 3rd abdominal segment,
# a SHORT rostrum, a deep red, a little see-through, a paler saddle; thin legs, short antennae; no claws to speak of.
def cherry_shrimp(f, md='move'):
    return prawn(f, md, 32, 16, 6, 23,
                 top=[(0, 9.6), (0.2, 7.0), (0.36, 5.6), (0.5, 5.8), (0.66, 6.8), (0.86, 7.0), (1, 8.4)],
                 bot=[(0, 11.0), (0.3, 11.6), (0.6, 11.8), (0.9, 11.2), (1, 10.2)],
                 body_c=(52, 64, 32), leg=C(48, 52, 30), ant=C(54, 44, 32), rostrum=[(1, 0), (2, 0)],
                 alpha=255, seg=(0.14, 0.28, 0.42), legs_u=(0.62, 0.72, 0.82), fan_n=4)


# ------------------------------------------------------------------------------------------------ dwarf chain loach 36x14
# ysid_01 / _03 / _22 (Yasuhikotakia sidthimunki): a TINY, short, round loach with an arched back; cream-gold, a DARK NET along
# the back and a 'CHAIN' of dark links along the middle of the flank; two pairs of short barbels; a forked, barred tail.
def chain_loach(f, md='move'):
    W, H = 36, 14
    cr = Creature(W, H)
    outline(cr, 9, 31, top=[(0, 8.8), (0.25, 7.0), (0.5, 5.8), (0.75, 6.0), (0.92, 7.0), (1, 8.6)],
            bot=[(0, 10.8), (0.3, 12.2), (0.6, 13.0), (0.9, 12.4), (1, 11.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.3)
    V.fill(lambda x, y, u, v: (78, 34, 85) if v < 0.66 else (88, 10, 85))
    net = [(x, y) for x in range(cr.x0, cr.x1 - 2) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.36))
           if (x - cr.x0) % 4 == 0]                                                                   # saddle bars, not a grid
    V.mark(net, fixed=C(26, 10, 70))                                                                   # the net over the back
    ym = lambda x: ypos(cr, x, 0.56)
    chain = []
    for x in range(cr.x0 + 1, cr.x1 - 3):
        k = (x - cr.x0) % 4
        chain += [(x, ym(x) - 1), (x, ym(x) + 1)] if k in (1, 2) else ([(x, ym(x))] if k == 0 else [])    # oval links
    V.mark(chain, fixed=C(24, 10, 70))
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 2, C(70, 20, 80))
    b, fl = amp(f, md)
    t, bb = cr.prof[cr.x1]; bc = C(70, 20, 80)
    barbel(cr, (cr.x1, bb - 1), [(1, 0), (2, 1)], bc, sway=fl * 0.5)
    barbel(cr, (cr.x1 - 1, bb), [(1, 1)], bc)
    fan(cr, f, 0.74, 0.7, 4, 2, C(82, 20, 85))
    mem, dk = C(84, 14, 85), C(30, 10, 70)
    fins = [fp.tail(cr, 5, 3.6, 'forked', bend=b * 0.6, fork=0.5), fp.edge(cr, 0.4, 0.56, 3.2, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.12, 0.24, 2.2, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, dict(col=mem, tip=C(86, 10, 85), bands=(dk, 2)), dict(col=mem, tip=C(86, 10, 85)), dict(col=mem, tip=C(86, 10, 85)))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.44))


SPECIES = {
    'pf_cherry_shrimp_move_32x16_4f.png': (cherry_shrimp, 32, 16, 2),
    'pf_yasuhikotakia_sidthimunki_move_36x14_4f.png': (chain_loach, 36, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
