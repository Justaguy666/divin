"""Remake v3, muddy river (mr) batch 2: more Mekong - wallago (Wallago attu), giant snakehead (Channa micropeltes), Asian redtail
catfish (Hemibagrus wyckioides), soldier river barb (Cyclocheilos enoplos).  Bodies measured on a grid from photos
(rr_common.traced), back colour over the head (hd), colours from the photos.  Own builds: the wallago a long silver catfish
with a huge head, a tiny dorsal and an anal fin running half the body; the snakehead a long cylinder with long dorsal and anal;
Hemibagrus a flat-headed catfish with a tall dorsal spine, a long adipose and long barbels; the soldier barb a deep carp with a
tall spined dorsal.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_mr2.
usage: python remake_v3_mr2.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_rr2 import cyp_fins, scale_net
from rr_common import traced, hd
from mr_common import cat_fins, barbels


# wallago 70x20 - wal_00 straightened: L/D ~6, DEEPEST in the front half (0.6-0.8) and tapering evenly to a slim tail; a big head with a
# huge mouth line and a small eye set HIGH near the front; silver-white with a faint grey-olive back; a TINY dorsal, an anal fin along
# half the belly; long maxillary barbels lying back along the head.
def wallago(f):
    W, H = 70, 20
    cr = Creature(W, H)
    outline(cr, 8, 66, top=[(0, 7.5), (0.12, 7), (0.29, 6), (0.47, 5.5), (0.64, 5), (0.81, 5.5), (0.9, 6.5), (0.97, 7.5), (1, 8.5)],
            bot=[(0, 10.5), (0.12, 12), (0.29, 14), (0.47, 15), (0.64, 15.5), (0.81, 15), (0.9, 13), (0.97, 11), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (64, 8, 100) if v < 0.18 + hd(u, 0.2) else ((92, 2, 90) if v > 0.66 else (84, 3, 240)))
    x = at(cr, 0.9); V.mark([(x - k, ypos(cr, x - k, 0.62 + 0.04 * k)) for k in range(5)], fixed=C(60, 4, 240))   # the long mouth line
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.2, C(72, 4, 240))
    barbels(cr, f, [((1, 'bot'), [(0, 1), (-3, 2), (-9, 3)]), ((3, 'bot'), [(0, 2)])], C(76, 4, 90))
    g = C(64, 4, 240)
    fins = cat_fins(cr, f, (7, 5.5), (0.66, 0.7, 2), (0.04, 0.56, 2.5), (0.86, 4), g, C(70, 4, 240), fork=0.5)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# giant snakehead 66x20 - gsn_06 straightened (shape and colour): a long cylinder, L/D ~6, a flat head; the upper half DARK BLUE with a
# row of pale TURQUOISE-WHITE blotches along the back, a BLACK band along the middle from the eye to the tail, the lower half WHITE;
# a bright BLUE rounded tail; long dark-blue dorsal and anal fins.
def giant_snakehead(f):
    W, H = 66, 20
    cr = Creature(W, H)
    outline(cr, 6, 62, top=[(0, 7.5), (0.07, 6.5), (0.25, 5.5), (0.43, 5), (0.61, 5), (0.79, 5.5), (0.89, 6.5), (0.96, 8), (1, 9.4)],
            bot=[(0, 11.5), (0.07, 12.5), (0.25, 13.5), (0.43, 14), (0.61, 14.5), (0.79, 14), (0.89, 13), (0.96, 11.5), (1, 10)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (26, 32, 270) if v < 0.46 else ((14, 12, 270) if v < 0.6 else (90, 4, 250)))
    bl = []
    for k in range(9):
        x = at(cr, 0.12 + 0.085 * k); y0 = ypos(cr, x, 0.18); w = 2 if k % 2 else 3
        bl += [(x + dx, y0 + dy) for dx in range(w) for dy in range(2 if dx else 1)]
    V.mark(bl, fixed=C(80, 22, 220))
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.38, C(56, 20, 250))
    b = BEND[f]; d = C(26, 30, 270); bl_ = C(58, 44, 250)
    fins = [fp.tail(cr, 7, 5, 'rounded', bend=b * 0.7), fp.edge(cr, 0.06, 0.66, 3, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.06, 0.44, 2.5, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 4, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=bl_, tip=C(66, 40, 245), alpha=(226, 210)), dict(col=d, tip=C(48, 30, 250), alpha=(222, 204)),
       dict(col=d, tip=C(70, 20, 250), alpha=(222, 204)), dict(col=d, tip=d, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.74))


# Asian redtail catfish 56x20 - hem_03 (held, facing left) on the grid: L/D ~5, a FLAT broad head, a TALL dorsal spine, a LONG
# adipose fin, 4 pairs of barbels (the upper pair long); blue-grey, paler below; the tail lobes RED.
def asian_redtail_catfish(f):
    W, H = 56, 20
    cr = Creature(W, H)
    traced(cr, 8, 50, tail=500, snout=88, mid=237, yc=11, tilt=-14,
           top=[(500, 222), (440, 217), (360, 205), (280, 192), (200, 197), (140, 205), (88, 216)],      # blunt, rounded snout (Khoi 28 Nov)
           bot=[(500, 252), (440, 267), (360, 272), (280, 272), (200, 267), (140, 261), (88, 236)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 8, 260) if v < 0.36 + hd(u) else ((80, 3, 250) if v > 0.74 else (56, 6, 260)))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(62, 6, 260))
    barbels(cr, f, [((1, 'top'), [(1, -3), (-3, -5), (-10, -5)]), ((1, 'bot'), [(0, 2), (-1, 3)]), ((3, 'bot'), [(-1, 2)])], C(60, 6, 260))   # barbels swept back, not a snout point
    g = C(46, 6, 260); rd = C(52, 44, 35)
    fins = cat_fins(cr, f, (7, 5.5), (0.62, 0.72, 5), (0.12, 0.26, 3), (0.86, 4.5), g, C(48, 26, 30), adi=(0.1, 0.42, 2), fork=0.55,   # red-tinged fin tips
                    tail_col=(rd, C(56, 46, 35)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# soldier river barb 46x22 - cyc_10 straightened (shape and colour), cyc_05: L/D ~3.6, the back ARCHED highest at 0.6-0.7 just behind
# the head, a blunt head with a BIG eye; blue-grey back, bright SILVER flank with a net of big scales, the lower belly tinged orange;
# a tall grey dorsal edged black, ORANGE-RED pelvic and anal fins, a dark grey tail.
def soldier_river_barb(f):
    W, H = 46, 22
    cr = Creature(W, H)
    outline(cr, 6, 42, top=[(0, 9), (0.13, 7.5), (0.33, 5.5), (0.54, 4.2), (0.67, 4), (0.79, 5), (0.9, 7), (0.97, 9.5), (1, 11)],
            bot=[(0, 13), (0.13, 14), (0.33, 15), (0.59, 15), (0.79, 14.5), (0.92, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (48, 10, 250) if v < 0.24 + hd(u, 0.3) else ((74, 22, 60) if v > 0.84 else (84, 4, 240)))
    scale_net(cr, V, 0.04, 0.82, 0.26, 0.82)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(74, 6, 240))
    d = C(42, 6, 250); o = C(62, 44, 50); k_ = C(20, 6, 250)
    fins = cyp_fins(cr, f, (8, 6.5, 0.55), (0.42, 0.56, 6), (0.14, 0.24, 4), (0.84, 4.5), ((d, C(36, 6, 250)), (C(60, 6, 250), k_), (o, o), (o, C(66, 36, 55))))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {
    'mr_wallago_swim_70x20_4f.png': (wallago, 70, 20, 1),
    'mr_giant_snakehead_swim_66x20_4f.png': (giant_snakehead, 66, 20, 1),
    'mr_asian_redtail_catfish_swim_56x20_4f.png': (asian_redtail_catfish, 56, 20, 1),
    'mr_soldier_river_barb_swim_46x22_4f.png': (soldier_river_barb, 46, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
