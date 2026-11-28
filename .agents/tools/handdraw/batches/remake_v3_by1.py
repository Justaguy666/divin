"""Remake v3, bayou batch 1 (small surface fish: killifish, topminnows, livebearers): least killifish, bluefin killifish,
rainwater killifish, western mosquitofish, golden topminnow, blackstripe topminnow.  Rendering: volume.py, checked against
creature_style_standard.md; fins by paired.py.  Shape, pattern, fins from photos (Wikimedia Commons / iNaturalist / NANFA /
FishBase, 26 Nov 2026); render refs: the approved ms banded killifish / medaka, cs seminole killifish.  All share the killifish
build (a flat back and head, an upturned mouth, the dorsal set back) and differ in BUILD as well as pattern: the tiny barred least
killifish, the slim zigzag-striped bluefin, the deeper crosshatched rainwater, the big-eyed mosquitofish with a far-back dorsal,
the golden-flecked topminnow, the long black-banded topminnow.  Sizes in the small class (rule B).
usage: python remake_v3_by1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins
from remake_v3_fs2 import vbar


def kfins(cr, f, tail=(6, 5), dors=(0.28, 0.42, 4), anal=(0.24, 0.4, 3.5), shape='rounded', pelv=0.56):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], shape, bend=b * 0.6),
            fp.edge(cr, dors[0], dors[1], dors[2], 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, pelv, 3, width=2, angle=45, flut=FL[f])]


# ------------------------------------------------------------------------------------------------ least killifish 26x18
# photos (Heterandria formosa; dense weed in bayou edges): one of the smallest fish in the world, a tiny livebearer, L/D ~4; olive-
# tan, a DARK MIDLATERAL STRIPE crossed by 6-9 thin dark BARS, a pale belly; a small dorsal with a BLACK SPOT ringed orange at its
# base, a rounded tail.
def least_killifish(f):
    W, H = 26, 18
    cr = Creature(W, H)
    body(cr, W, H, L=19, depth=5.5, m=0.48, ped=0.42, snout=0.34, top_k=0.46, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7,
         head_drop=-0.5, yc=8)
    narrow_mouth(cr, 2, drop=-0.5)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (58, 22, 85), (70, 20, 82), (82, 10, 85)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(line_at(cr, 0.02, 0.86, 0.48), fixed=C(30, 10, 70))                                        # dark midlateral stripe
    for u in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7): V.mark(vbar(cr, u, 0.28, 0.7), dk=-3)               # thin bars
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(70, 18, 85))
    fins = kfins(cr, f, tail=(5, 4), dors=(0.3, 0.44, 3.5), anal=(0.3, 0.42, 3))
    clear_fins(fins, C(74, 18, 85), C(80, 14, 85))
    return _dot_after(cr, fins, f, [(0.4, -1, C(22, 8, 60)), (0.36, -1, C(58, 46, 52))])


def _dot_after(cr, fins, f, dots_):
    """render, then paint fin-spot pixels just above the back at body fractions (black dorsal spot etc.)"""
    im = cr.render(paired(cr, fins, f)); px = im.load()
    for u, dy, c in dots_:
        x = at(cr, u); y = cr.prof[x][0] + dy
        if 0 <= y < im.size[1] and px[x, y][3]: px[x, y] = tuple(int(v) for v in c[:3]) + (255,)
    return im


# ------------------------------------------------------------------------------------------------ bluefin killifish 30x20
# photos (Lucania goodei; clear weedy springs and bayous): slim, L/D ~4.3, a pointed head; olive-tan back with dark-edged scales, a
# DARK ZIGZAG STRIPE from the snout to the tail, a pale belly; males: the dorsal and anal ELECTRIC BLUE with a black base, the tail
# base RED-ORANGE; the dorsal starts ahead of the anal.
def bluefin_killifish(f):
    W, H = 30, 20
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=6, m=0.48, ped=0.4, snout=0.34, top_k=0.48, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7,
         head_drop=-0.3, yc=9)
    narrow_mouth(cr, 2, drop=-0.4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (62, 22, 85), (74, 18, 85), (84, 8, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.26, 2, 2, seed=21), dk=-1)
    zz = [(x, ypos(cr, x, 0.46 + (0.1 if (x // 2) % 2 else 0))) for x in range(at(cr, 0.0), at(cr, 0.9))]
    V.mark(zz, fixed=C(30, 12, 70))                                                                   # zigzag stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 16, 85))
    fins = kfins(cr, f, tail=(6, 4.5), dors=(0.3, 0.5, 4), anal=(0.26, 0.42, 3.5))
    clear_fins(fins, C(74, 16, 85), C(80, 12, 85))
    blue, base = C(56, 40, 255), C(24, 10, 260)
    for i in (1, 2): fins[i]['fx'].update(col=base, tip=blue, tip_from=0.35, alpha=(230, 214))
    fins[0]['fx'].update(col=C(58, 44, 45), tip=C(78, 14, 85), tip_from=0.45)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ rainwater killifish 30x20
# photos (Lucania parva; brackish marsh edges): a little DEEPER and stubbier than the bluefin, L/D ~3.5; pale straw-olive with
# every scale OUTLINED DARK (a crosshatch), no stripe; males: a dark spot at the front of the dorsal, the dorsal, anal and pelvics
# ORANGE-YELLOW with dusky edges, a rounded tail.
def rainwater_killifish(f):
    W, H = 30, 20
    cr = Creature(W, H)
    body(cr, W, H, L=22, depth=7.5, m=0.5, ped=0.36, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7,
         head_drop=-0.2, yc=9)
    narrow_mouth(cr, 2, drop=-0.4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (64, 22, 90), (76, 20, 88), (86, 8, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    xh = [(x, y) for x in range(at(cr, 0.08), at(cr, 0.8)) for y in range(ypos(cr, x, 0.1), ypos(cr, x, 0.74))
          if (x + y) % 3 == 0]
    V.mark(xh, dk=-2)                                                                                 # crosshatched scales
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(72, 16, 88))
    fins = kfins(cr, f, tail=(6, 5), dors=(0.3, 0.5, 4), anal=(0.26, 0.42, 3.5))
    clear_fins(fins, C(74, 40, 75), C(46, 16, 70))
    for i in fins: i['fx'].update(tip_from=0.7)
    fins[0]['fx'].update(col=C(76, 18, 88), tip=C(56, 12, 80))
    return _dot_after(cr, fins, f, [(0.48, -1, C(22, 8, 60)), (0.47, -2, C(22, 8, 60))])


# ------------------------------------------------------------------------------------------------ western mosquitofish 28x20
# photos (Gambusia affinis; everywhere in the bayou shallows): a small livebearer with a BIG EYE, an upturned mouth and a flat back;
# grey-olive, translucent-looking, every scale finely outlined, a DARK TEARDROP BAR straight down from the eye, a dark spot over the
# belly; a small dorsal set FAR BACK (behind the anal), a ROUNDED tail with rows of tiny dark spots.
def western_mosquitofish(f):
    W, H = 28, 20
    cr = Creature(W, H)
    body(cr, W, H, L=21, depth=6.5, m=0.52, ped=0.4, snout=0.3, top_k=0.44, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.9,
         head_drop=-0.6, yc=9)
    narrow_mouth(cr, 2, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (60, 14, 100), (72, 10, 100), (84, 6, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.08, 0.78, 0.05, 0.6, 2, 2, seed=31), dk=-2)                                     # outlined scales
    xe = at(cr, 0.87); V.mark([(xe, ypos(cr, xe, v)) for v in (0.56, 0.68, 0.8)], fixed=C(26, 8, 80))  # teardrop
    xb = at(cr, 0.58); V.mark([(xb, ypos(cr, xb, 0.78)), (xb + 1, ypos(cr, xb + 1, 0.78))], fixed=C(36, 10, 80))   # belly spot
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.34, C(76, 12, 100))
    fins = kfins(cr, f, tail=(6, 5.5), dors=(0.2, 0.32, 3.5), anal=(0.34, 0.46, 3))
    clear_fins(fins, C(76, 10, 95), C(82, 8, 95))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ golden topminnow 34x22
# photos (Fundulus chrysotus; still weedy bayous): a stout topminnow, L/D ~3.6, flat head, upturned mouth; OLIVE-GOLD, the flank
# sprinkled with GOLD FLECKS and (males) scattered RED-BROWN SPOTS, a pale belly; yellowish fins dotted red, the dorsal far back
# over the anal, a rounded tail.
def golden_topminnow(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=7.5, m=0.52, ped=0.38, snout=0.32, top_k=0.46, a_tail=1.5, a_head=1.2, bot_tail=1.5, bot_head=1.8,
         head_drop=-0.5, yc=10)
    narrow_mouth(cr, 3, drop=-0.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (56, 30, 92), (70, 32, 90), (84, 14, 92)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.08, 0.78, 0.2, 0.7, 3, 2, jit=1, seed=41), fixed=C(86, 30, 92))                # gold flecks
    V.mark(dots(cr, 0.1, 0.7, 0.3, 0.66, 4, 3, jit=1, seed=42), fixed=C(42, 40, 40))                 # red-brown spots
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(76, 24, 90))
    fins = kfins(cr, f, tail=(6, 5.5), dors=(0.2, 0.34, 4), anal=(0.2, 0.36, 3.5))
    clear_fins(fins, C(78, 30, 92), C(70, 36, 50))
    for i in fins: i['fx'].update(tip_from=0.6)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ blackstripe topminnow 34x22
# photos (Fundulus notatus; slow bayou margins): LONG and slim, L/D ~4.8, flat head with a GOLD SPOT on top, upturned mouth; a BROAD
# BLUE-BLACK BAND from the snout through the eye to the tail tip, pale olive above it with small dark spots, a white belly below;
# clear fins with small dark spots, the dorsal far back over the anal, a rounded tail.
def blackstripe_topminnow(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=6.5, m=0.5, ped=0.42, snout=0.34, top_k=0.44, a_tail=1.4, a_head=1.2, bot_tail=1.4, bot_head=1.8,
         head_drop=-0.6, yc=10)
    narrow_mouth(cr, 3, drop=-0.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (68, 20, 95), (80, 12, 95), (88, 4, 95)
    V.fill(lambda x, y, u, v: back if v < 0.36 else (belly if v > 0.68 else flank))
    V.mark(line_at(cr, 0.0, 1.0, 0.5, thick=2), fixed=C(22, 12, 260))                                # blue-black band
    V.mark(dots(cr, 0.08, 0.8, 0.05, 0.3, 3, 2, seed=51), dk=-3)                                      # small spots above
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(76, 16, 95))
    fins = kfins(cr, f, tail=(6, 5), dors=(0.18, 0.32, 4), anal=(0.18, 0.34, 3.5))
    clear_fins(fins, C(80, 12, 95), C(84, 8, 95))
    return _dot_after(cr, fins, f, [(0.84, 0, C(86, 40, 90))])                                       # gold spot on the head


SPECIES = {
    'by_least_killifish_swim_26x18_4f.png': (least_killifish, 26, 18, 1),
    'by_bluefin_killifish_swim_30x20_4f.png': (bluefin_killifish, 30, 20, 1),
    'by_rainwater_killifish_swim_30x20_4f.png': (rainwater_killifish, 30, 20, 1),
    'by_western_mosquitofish_swim_28x20_4f.png': (western_mosquitofish, 28, 20, 1),
    'by_golden_topminnow_swim_34x22_4f.png': (golden_topminnow, 34, 22, 1),
    'by_blackstripe_topminnow_swim_34x22_4f.png': (blackstripe_topminnow, 34, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
