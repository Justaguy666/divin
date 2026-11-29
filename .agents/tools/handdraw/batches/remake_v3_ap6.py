"""Remake v3, asian peat swamp (ap) batch 6: the floor fish - Shelford's loach (Pangio shelfordii), walking catfish (Clarias
batrachus), eel catfish (Clarias nieuhofii).  Floor sheets (move + idle rows) like the ms stone loach: the body still, the tail
and fins move (amp: A-B-A-C).  Bodies traced from side-view photos (Khoi 28 Nov: measure, keep level).  Each its own build, apart
from the pf kuhli loach (orange with dark BANDS) and the ms / by catfish: the little worm-like loach TAN with irregular dark
LEOPARD blotches; the stout grey-brown walking catfish with a flat broad head, a long low dorsal and anal and a separate rounded
tail, four pairs of barbels; the very long eel catfish whose dorsal and anal run into the tail, brown with vertical rows of
small WHITE spots.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), refs in Claude outputs/pipeline_study/refs_ap6.
usage: python remake_v3_ap6.py  -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs2 import fx
from remake_v3_cs7 import amp


# ------------------------------------------------------------------------------------------------ Shelford's loach 36x10
# pan_01 / _00 (Pangio shelfordii): a little WORM-like eel loach, L/D ~8, even depth, a short rounded head; TAN with irregular dark
# brown LEOPARD blotches along the back and flank (not the kuhli's bands), a paler belly; a tiny dorsal and anal set far back, a
# small rounded tail; short barbels.
def shelfords_loach(f, md='move'):
    W, H = 36, 10
    cr = Creature(W, H)
    outline(cr, 4, 32, top=[(0, 6.4), (0.2, 5.8), (0.5, 5.6), (0.85, 5.6), (0.95, 6.0), (1, 6.6)],
            bot=[(0, 7.8), (0.2, 8.6), (0.5, 9.0), (0.85, 9.0), (0.95, 8.6), (1, 7.8)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.4)
    V.fill(lambda x, y, u, v: (70, 30, 76) if v < 0.7 else (76, 22, 80))
    rnd = random.Random(13); bl = []
    for k in range(13):                                                                              # bold leopard blotches
        u = 0.03 + 0.07 * k + rnd.uniform(-0.015, 0.015); x = at(cr, min(0.9, u)); v0 = (0.0, 0.45)[k % 2]
        bl += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(2) for dy in range(2)]
    V.mark(bl, fixed=C(26, 14, 55))
    V.apply(); finish(cr)
    xe = at(cr, 0.92); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 20, 75))
    b, fl = amp(f, md); bc = C(70, 18, 80)
    barbel(cr, (cr.x1 + 1, cr.prof[cr.x1][1]), [(1, 1)], bc, sway=fl * 0.5)
    mem = C(66, 18, 80)
    fins = [fp.tail(cr, 3, 2.5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.24, 0.32, 2, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.18, 0.26, 1.5, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, *[dict(col=mem, tip=mem, alpha=(210, 192))] * 3)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.5))


# ------------------------------------------------------------------------------------------------ walking catfish 56x16
# cba_05 / _01 (Clarias batrachus): a long eel-ish catfish, L/D ~6.8, the body of even depth with the deepest part just behind the
# head; a FLAT, broad, bony head with a rounded snout at mid-height; dark grey-brown above, paler grey below; a LONG LOW dorsal and
# anal (no spine, no adipose), a SEPARATE rounded tail; FOUR pairs of barbels - the long nasal and maxillary ones forward.
def walking_catfish(f, md='move'):
    W, H = 56, 16
    cr = Creature(W, H)
    outline(cr, 6, 49, top=[(0, 10.4), (0.15, 9.4), (0.4, 8.6), (0.65, 8.4), (0.8, 8.6), (0.92, 9.2), (1, 10.6)],
            bot=[(0, 12.6), (0.15, 13.6), (0.4, 14.8), (0.65, 15.0), (0.8, 14.8), (0.92, 14.0), (1, 12.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 12, 60) if v < 0.5 else ((54, 10, 62) if (v > 0.8 or (v > 0.72 and ((x // 2) + y) % 2 == 0)) else (46, 12, 60)))
    V.apply(); finish(cr)
    xe = at(cr, 0.92); cr.eye = (xe, cr.prof[xe][0] + 2, C(58, 10, 80))
    b, fl = amp(f, md); bc = C(36, 8, 80)
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, t + 1), [(2, -1), (4, -1)], bc, sway=fl * 0.5)                             # nasal / maxillary
    barbel(cr, (cr.x1, bb - 1), [(2, 1), (3, 2)], bc, sway=-fl * 0.5)                                 # chin
    mem = C(42, 8, 80)
    fins = [fp.tail(cr, 5, 3.5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.74, 2.5, 'low', lean=0.3, flut=fl),
            fp.edge(cr, 0.06, 0.52, 2.5, 'low', up=False, lean=0.3, flut=-fl)]
    fx(fins, *[dict(col=mem, tip=C(46, 8, 80), alpha=(224, 206))] * 3)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ eel catfish 60x14
# cni_01 / _03 / _11 (Clarias nieuhofii): VERY long, L/D ~11, even depth; a small flat head; BROWN to grey-brown with vertical
# rows of tiny WHITE spots; the dorsal and anal run along most of the body and JOIN the rounded tail into one fold; four pairs of
# short barbels.
def eel_catfish(f, md='move'):
    W, H = 60, 14
    cr = Creature(W, H)
    outline(cr, 5, 55, top=[(0, 9.6), (0.2, 8.6), (0.5, 8.2), (0.8, 8.2), (0.92, 8.6), (1, 9.6)],
            bot=[(0, 11.4), (0.2, 12.6), (0.5, 13.0), (0.8, 13.0), (0.92, 12.6), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-1, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 16, 62) if v < 0.5 else (46, 14, 64))
    sp = []
    for k in range(13):                                                                              # small pale dots in vertical rows
        x = at(cr, 0.06 + 0.065 * k)
        for v in ((0.3, 0.7) if k % 2 else (0.5,)): sp.append((x, ypos(cr, x, v)))
    V.mark(sp, fixed=C(62, 8, 72))
    V.apply(); finish(cr)
    xe = at(cr, 0.94); cr.eye = (xe, cr.prof[xe][0] + 1, C(56, 12, 65))
    b, fl = amp(f, md); bc = C(40, 12, 62)
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, t + 1), [(2, -1), (3, -1)], bc, sway=fl * 0.5)
    barbel(cr, (cr.x1, bb - 1), [(2, 1)], bc, sway=-fl * 0.5)
    mem = C(40, 14, 62)
    fins = [fp.tail(cr, 3, 2.5, 'rounded', bend=b * 0.5),
            fp.edge(cr, 0.0, 0.8, 2, 'low', lean=0.2, flut=fl),
            fp.edge(cr, 0.0, 0.6, 2, 'low', up=False, lean=0.2, flut=-fl)]
    fx(fins, *[dict(col=mem, tip=C(44, 14, 62), alpha=(226, 208))] * 3)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.6))


MOVE = {
    'ap_shelfords_loach_move_36x10_4f.png': (shelfords_loach, 36, 10, 2),
    'ap_walking_catfish_move_56x16_4f.png': (walking_catfish, 56, 16, 2),
    'ap_eel_catfish_move_60x14_4f.png': (eel_catfish, 60, 14, 2),
}
SPECIES = dict(MOVE)
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in MOVE.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
