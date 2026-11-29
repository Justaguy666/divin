"""Remake v3, asian peat swamp (ap) batch 5: Johor barb (striped barb, Desmopuntius johorensis), climbing perch (Anabas
testudineus), peacock eel (Macrognathus siamensis), red-tail puffer (Carinotetraodon irrubesco).  House swimmer way; every body
TRACED from a side-view photo on a grid (Khoi 28 Nov: measure, keep the fish level).  Each its own build, apart from the approved
pf tiger barb / cherry barb, the pf pea puffer (round yellow, spotted) and the ms / hs snakeheads: the gold barb with four BLACK
lengthwise stripes and a tall dorsal; the oblong grey-olive climbing perch with spiny fins, a blunt head and a dark tail-base spot;
the long spiny eel with a pointed proboscis and the eye-spots under its rear dorsal (body still, the folds ripple); the small
mottled puffer with a red eye and red fin edges.  No mouths (rule G).  Photos: iNaturalist / Wikimedia Commons (CC, 28 Nov 2026),
refs and grids in Claude outputs/pipeline_study/refs_ap5.
usage: python remake_v3_ap5.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at, line_at
from remake_v3_fs2 import fx
from remake_v3_fs3 import scales
from remake_v3_ms5 import ripple

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ Johor barb 36x22
# joh_08 traced on a grid (Desmopuntius johorensis): a slim-deep barb, L/D ~3.4, deepest under the dorsal (~0.5), a pointed snout
# at mid-height; GOLDEN tan with FOUR black lengthwise STRIPES (the lowest short), a tall pointed dorsal, a forked tail, clear fins.
def johor_barb(f):
    W, H = 36, 22
    cr = Creature(W, H)
    outline(cr, 7, 33, top=[(0, 9.8), (0.18, 7.8), (0.36, 6.0), (0.5, 5.2), (0.62, 5.2), (0.8, 6.2), (0.92, 7.8), (1, 9.4)],
            bot=[(0, 11.4), (0.18, 12.6), (0.36, 13.6), (0.54, 13.8), (0.72, 13.4), (0.86, 12.2), (0.96, 11.0), (1, 10.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 34, 80) if v < 0.5 else (70, 26, 82))
    blk = C(18, 6, 60)
    for (u0, u1, v) in ((0.04, 0.84, 0.18), (0.02, 0.86, 0.4), (0.04, 0.8, 0.62), (0.2, 0.6, 0.82)):
        V.mark(line_at(cr, u0, u1, v), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.42, C(70, 20, 80))
    b = BEND[f]; clear = C(70, 12, 80)
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.55),
            fp.edge(cr, 0.46, 0.64, 5, 'triangle', lean=0.6, flut=FL[f] * 0.5),
            fp.edge(cr, 0.16, 0.3, 3.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=clear, tip=C(74, 10, 80), alpha=(206, 188))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ climbing perch 44x24
# ana_07 traced on a grid (Anabas testudineus): OBLONG, L/D ~3.2, the back gently arched, deepest at 0.5-0.6; a fairly big BLUNT head,
# the snout at mid-height; grey-olive with a scale NET, a darker back, a DARK SPOT at the tail base and one on the gill cover; a
# long LOW spiny dorsal and anal with rounded soft rears, a rounded tail.
def climbing_perch(f):
    W, H = 44, 24
    cr = Creature(W, H)
    outline(cr, 9, 41, top=[(0, 9.4), (0.12, 8.0), (0.3, 7.2), (0.55, 7.0), (0.75, 7.6), (0.88, 8.8), (0.96, 10.4), (1, 11.6)],
            bot=[(0, 13.4), (0.12, 14.6), (0.3, 15.8), (0.5, 16.4), (0.65, 16.4), (0.82, 15.6), (0.93, 14.0), (1, 12.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (52, 14, 130) if v < 0.3 else (62, 12, 120))
    V.mark(scales(cr, 0.04, 0.78, 0.05, 0.9, seed=31), dk=-1)
    x = cr.x0 + 1; V.mark([(x + dx, ypos(cr, x + dx, 0.45) + dy) for dx in range(2) for dy in range(2)], fixed=C(24, 8, 120))
    x = at(cr, 0.8); V.mark([(x, ypos(cr, x, 0.42)), (x, ypos(cr, x, 0.42) + 1)], fixed=C(28, 8, 120))
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.36, C(56, 30, 40))
    b = BEND[f]; fin = C(56, 14, 120)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.7),
            fp.spiny(cr, 0.2, 0.78, 2.5, every=2, valley=0.55, lean=0.3),
            fp.edge(cr, 0.04, 0.22, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.04, 0.4, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=fin, tip=C(62, 12, 120), alpha=(220, 202))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ peacock eel 56x16
# mac_00 / _03 / _07 (Macrognathus siamensis): a SPINY EEL, L/D ~9, deepest at mid-body, tapering to both ends; the head long and
# narrow ending in a pointed fleshy PROBOSCIS; brown back, a tan flank with a thin buff line and faint mottling, a pale belly; a
# row of low dorsal SPINES, then a soft dorsal and anal set far back, joined to a small rounded tail; 3-4 black EYE-SPOTS ringed
# pale under the soft dorsal.  House eel rule: the body stays still, the soft folds ripple.
def peacock_eel(f):
    W, H = 56, 16
    cr = Creature(W, H)
    outline(cr, 6, 52, top=[(0, 7.4), (0.15, 6.4), (0.4, 5.6), (0.6, 5.6), (0.78, 6.0), (0.9, 6.8), (1, 7.6)],
            bot=[(0, 8.8), (0.15, 9.8), (0.4, 10.6), (0.6, 10.6), (0.78, 10.0), (0.9, 9.0), (1, 8.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (40, 22, 60) if v < 0.36 else ((60, 22, 70) if v > 0.62 else (50, 24, 65)))
    V.mark(line_at(cr, 0.04, 0.94, 0.4), fixed=C(56, 20, 72))                                           # the thin buff line
    V.mark(dots(cr, 0.08, 0.86, 0.5, 0.8, 4, 2, jit=1, seed=41), fixed=C(42, 20, 60))                    # faint mottling
    for u in (0.1, 0.2, 0.3, 0.4):                                                                     # eye-spots
        x = at(cr, u); y = ypos(cr, x, 0.2)
        V.mark([(x, y)], fixed=C(14, 6, 60)); V.mark([(x - 1, y), (x + 1, y)], fixed=C(62, 24, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.4, C(50, 20, 65))
    b = BEND[f]; fin = C(46, 20, 62)
    spines = [(at(cr, u), cr.prof[at(cr, u)][0] - 1) for u in (0.5, 0.56, 0.62, 0.68, 0.74, 0.8)]
    for (x, y) in spines: cr.extra.append((x, y, A(C(34, 16, 60), 230)))
    fins = [fp.tail(cr, 3, 2.5, 'rounded', bend=b * 0.4),
            ripple(cr, f, 0.02, 0.45, 2.5, 0.8, waves=1.5, up=True),
            ripple(cr, f, 0.02, 0.42, 2.5, 0.8, waves=1.5, up=False, lag=0.6)]
    fx(fins, *[dict(col=fin, tip=C(52, 18, 62), alpha=(214, 196))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.86, pect_v=0.6))


# ------------------------------------------------------------------------------------------------ red-tail puffer 28x18
# carw_02 / _01 (Carinotetraodon irrubesco): a small PUFFER, an oval body, L/D ~2.4 without the tail, the back nearly straight and
# the belly rounded, a short blunt-pointed snout at mid-height; grey-brown with DARK BLOTCHES on the back and flank, a pale belly;
# a RED EYE; the small dorsal and anal set far back and the rounded tail EDGED RED.
def red_tail_puffer(f):
    W, H = 28, 18
    cr = Creature(W, H)
    outline(cr, 8, 25, top=[(0, 7.8), (0.12, 6.4), (0.35, 4.8), (0.6, 4.4), (0.8, 5.0), (0.92, 6.4), (1, 8.2)],
            bot=[(0, 9.6), (0.12, 11.4), (0.35, 13.2), (0.55, 13.6), (0.75, 13.0), (0.9, 11.4), (1, 9.4)])   # round puffer, L/D ~2
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (48, 12, 70) if v < 0.62 else (66, 10, 80))
    rnd = random.Random(9); bl = []
    for u in (0.12, 0.3, 0.48, 0.66):
        x = at(cr, u); v0 = rnd.uniform(0.12, 0.3)
        bl += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(2) for dy in range(2)]
        x2 = at(cr, u + 0.08); bl += [(x2, ypos(cr, x2, 0.5)), (x2 + 1, ypos(cr, x2 + 1, 0.5))]
    V.mark(bl, fixed=C(26, 10, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(46, 60, 30))
    b = BEND[f]; fin, red = C(56, 10, 70), C(46, 60, 30)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.1, 0.24, 3, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.08, 0.22, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=red, tip_from=0.7, alpha=(222, 206)), dict(col=fin, tip=red, tip_from=0.7, alpha=(222, 206)),
       dict(col=fin, tip=fin, alpha=(214, 196)))
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.78, pect_v=0.5))


SPECIES = {
    'ap_johor_barb_swim_36x22_4f.png': (johor_barb, 36, 22, 1),
    'ap_climbing_perch_swim_44x24_4f.png': (climbing_perch, 44, 24, 1),
    'ap_peacock_eel_swim_56x16_4f.png': (peacock_eel, 56, 16, 1),
    'ap_red_tail_puffer_swim_28x18_4f.png': (red_tail_puffer, 28, 18, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
