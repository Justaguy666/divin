"""Remake v3, marsh swamp batch 1 (small fish): medaka, banded killifish, european bitterling, rosy bitterling, sunbleak, topmouth
gudgeon, northern redbelly dace.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape,
pattern, fins from photos (Wikimedia Commons / iNaturalist / FishBase, 25 Nov 2026); render refs: pf white cloud, ac ohrid spirlin,
pf cherry barb (small striped / deep-bodied minnows).  The marsh water is dark green (L ~33): bodies stay lighter than it, fins pale.
Sizes trimmed to the small class (rule B).
usage: python remake_v3_ms1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins, minnow_fins
from remake_v3_fs2 import vbar
from remake_v3_cs2 import streak, tail_row


# ------------------------------------------------------------------------------------------------ medaka 32x20
# photos (Oryzias latipes; wild fish, rice paddies): a tiny surface fish, L/D ~4.3, a FLAT back, an UPTURNED mouth and a big eye;
# olive-tan, translucent-looking, a dark midline, fine dark speckles, a pale belly; the dorsal small and set FAR BACK, a LONG anal
# fin under the rear half, a truncate tail.
def medaka(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=6.5, m=0.42, ped=0.44, snout=0.36, top_k=0.4, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7,
         head_drop=-0.8, yc=9)
    narrow_mouth(cr, 3, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (66, 18, 90), (74, 16, 88), (84, 8, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.08, 0.84, 0.0, 0.5, 3, 2, jit=1, seed=61), dk=-2)
    V.mark(line_at(cr, 0.04, 0.8, 0.46), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.32, C(80, 14, 220))                                                          # big eye, blue-silver iris
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.16, 0.28, 4.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.12, 0.44, 3.5, 'low', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=45, flut=FL[f])]
    clear_fins(fins, C(80, 12, 90), C(86, 8, 90))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ banded killifish 36x22
# photos (Fundulus diaphanus; weedy lake shallows): a slender killifish, L/D ~5, a flat head and a small upturned mouth; olive back,
# silvery flank crossed by 12-18 NARROW DARK VERTICAL BARS (closer toward the tail), a white belly; the dorsal at mid-body over the
# anal, rounded fins, a rounded-truncate tail.
def banded_killifish(f):
    W, H = 36, 22
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=7, m=0.46, ped=0.42, snout=0.36, top_k=0.46, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7,
         head_drop=-0.6, yc=10)
    narrow_mouth(cr, 3, drop=-0.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (62, 20, 100), (80, 8, 150), (86, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 + hd(u) else (belly if v > 0.76 else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    for k, u in enumerate([0.06 + 0.052 * i for i in range(14)]):                                      # narrow bars
        V.mark(vbar(cr, u, 0.2, 0.78), dk=-4 if k % 2 == 0 else -3)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(70, 12, 100))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.32, 0.48, 4, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.3, 0.44, 3.5, 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=45, flut=FL[f])]
    clear_fins(fins, C(76, 14, 95), C(82, 10, 95))
    return cr.render(paired(cr, fins, f))


def bitterling_body(cr, W, H, depth, yc):
    body(cr, W, H, L=26, depth=depth, m=0.5, ped=0.3, snout=0.32, top_k=0.56, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8,
         yc=yc)
    narrow_mouth(cr, 3)


# ------------------------------------------------------------------------------------------------ european bitterling 34x24
# photos (Rhodeus amarus; breeding males): a small DEEP, compressed carp, L/D ~2.8; silvery with a pinkish-violet sheen, an
# IRIDESCENT BLUE-GREEN STRIPE along the rear half from mid-body to the tail; males with an orange-red throat and belly, a RED top to
# the eye, red-edged dorsal and anal.
def european_bitterling(f):
    W, H = 34, 24
    cr = Creature(W, H)
    bitterling_body(cr, W, H, 10, 11)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (64, 14, 100), (80, 10, 330), (72, 36, 40)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if (v > 0.74 and u > 0.4) else flank))
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.5, 3, 2), dk=-1)
    V.mark(line_at(cr, 0.0, 0.5, 0.52, thick=2), fixed=C(56, 30, 200))                              # blue-green rear stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.32, C(52, 50, 32))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.38, 0.62, 5), anal=(0.18, 0.4, 4))
    clear_fins(fins, C(74, 14, 60), C(80, 12, 60))
    fins[1]['fx'].update(tip=C(54, 46, 34), tip_from=0.7); fins[2]['fx'].update(tip=C(54, 46, 34), tip_from=0.7)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ rosy bitterling 34x24
# photos (Rhodeus ocellatus; breeding males, Asian ponds): DEEPER than the european one, L/D ~2.4; the male ROSE-PINK over the flank
# with a VIOLET-BLUE shoulder, a short blue streak on the peduncle only, a red eye; the dorsal and anal RED with a dark edge.
def rosy_bitterling(f):
    W, H = 34, 24
    cr = Creature(W, H)
    bitterling_body(cr, W, H, 11.5, 11)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, shoulder, belly = (60, 18, 320), (72, 34, 10), (64, 26, 290), (78, 24, 20)

    def mat(x, y, u, v):
        if v < 0.26: return back
        if 0.62 < u < 0.84 and v < 0.6 and ((x // 2 + y) % 2 or u < 0.8): return shoulder
        return belly if v > 0.76 else flank
    V.fill(mat)
    V.mark(line_at(cr, 0.0, 0.22, 0.52), fixed=C(52, 30, 240))                                      # short blue peduncle streak
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.32, C(50, 54, 30))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.38, 0.62, 5.5), anal=(0.18, 0.4, 4.5))
    clear_fins(fins, C(72, 20, 20), C(78, 16, 20))
    for i in (1, 2): fins[i]['fx'].update(col=C(54, 52, 30), tip=C(26, 10, 20), tip_from=0.75)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ sunbleak 34x20
# photos (Leucaspius delineatus; ponds): a slim little silver fish, L/D ~5, a SHARPLY UPTURNED mouth, big scales; olive-grey back,
# bright silver flank with an IRIDESCENT BLUE-GREEN STRIPE running the whole length, a white belly; clear fins, a forked tail.
def sunbleak(f):
    W, H = 34, 20
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=7.2, m=0.58, ped=0.3, snout=0.26, top_k=0.36, a_tail=1.5, a_head=1.3, bot_tail=1.2, bot_head=1.4,
         head_drop=-1.0, yc=9)                                                                       # spritesig 27 Nov: own build
    narrow_mouth(cr, 3, drop=-0.8)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, silver, belly = (62, 12, 120), (84, 5, 200), (86, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.74 else silver))
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.32, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                       # big scales on the back
    V.mark(line_at(cr, 0.02, 0.86, 0.44), fixed=C(66, 22, 190))                                       # iridescent stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(80, 8, 100))
    fins = minnow_fins(cr, f, tail=(7, 5.6), dors=(0.32, 0.44, 3.6), anal=(0.1, 0.34, 3.2))
    clear_fins(fins, C(82, 6, 100), C(86, 5, 100))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ topmouth gudgeon 34x22
# photos (Pseudorasbora parva; invasive in european ponds): a small fish with a SUPERIOR (topmouth) mouth on a pointed, slightly
# flattened head, L/D ~4.4; olive-silver with every scale edged dark (a CRESCENT net), a DARK STRIPE from the snout to the tail
# base; clear fins.
def topmouth_gudgeon(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=6.0, m=0.42, ped=0.44, snout=0.26, top_k=0.42, a_tail=1.5, a_head=1.2, bot_tail=1.5, bot_head=1.9,
         head_drop=-1.2, yc=10)                                                                      # spritesig 27 Nov: own build
    narrow_mouth(cr, 3, drop=-0.8)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (62, 18, 100), (78, 10, 100), (86, 6, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.08, 0.82, 0.0, 0.72, 3, 2, shape=((0, 0), (1, 1)), seed=62), dk=-2)            # crescent scale net
    V.mark(line_at(cr, 0.0, 1.0, 0.46), fixed=C(32, 10, 100))                                       # snout-to-tail stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(72, 10, 100))
    fins = minnow_fins(cr, f, tail=(5, 4), dors=(0.44, 0.56, 3.8), anal=(0.12, 0.24, 3))
    clear_fins(fins, C(80, 10, 100), C(84, 8, 100))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ northern redbelly dace 34x20
# photos (Chrosomus eos; boggy ponds, breeding males): like the southern redbelly but the UPPER STRIPE broken into dark SPOTS and a
# rounder snout; olive-brown back with fine dark speckles, the broad black lower stripe snout to tail, a RED belly (yellow-red),
# yellow fins.
def northern_redbelly_dace(f):
    W, H = 34, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=8.4, m=0.56, ped=0.42, snout=0.5, top_k=0.6, a_tail=1.3, a_head=2.2, bot_tail=1.3, bot_head=2.0, yc=9)
    narrow_mouth(cr, 2)                                                                             # spritesig 27 Nov: own build
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.26)
    back, cream, red = (64, 26, 86), (84, 24, 88), (64, 56, 40)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (cream if v < 0.54 else (red if 0.1 < u < 0.86 else cream)))
    V.mark(dots(cr, 0.12, 0.82, 0.0, 0.16, 3, 2, jit=1, seed=63), dk=-2)
    V.mark([p for i, p in enumerate(line_at(cr, 0.2, 0.86, 0.27)) if (i // 2) % 2 == 0], fixed=C(28, 8, 80))   # broken upper stripe
    V.mark(line_at(cr, 0.0, 1.0, 0.44, thick=2), fixed=C(20, 6, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(30, 8, 80))
    fins = minnow_fins(cr, f, tail=(5, 4.4), dors=(0.36, 0.48, 3.6), anal=(0.14, 0.26, 3.2))
    clear_fins(fins, C(80, 44, 88), C(84, 38, 90))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'ms_medaka_swim_32x20_4f.png': (medaka, 32, 20, 1),
    'ms_banded_killifish_swim_36x22_4f.png': (banded_killifish, 36, 22, 1),
    'ms_european_bitterling_swim_34x24_4f.png': (european_bitterling, 34, 24, 1),
    'ms_rosy_bitterling_swim_34x24_4f.png': (rosy_bitterling, 34, 24, 1),
    'ms_sunbleak_swim_34x20_4f.png': (sunbleak, 34, 20, 1),
    'ms_topmouth_gudgeon_swim_34x22_4f.png': (topmouth_gudgeon, 34, 22, 1),
    'ms_northern_redbelly_dace_swim_34x20_4f.png': (northern_redbelly_dace, 34, 20, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
