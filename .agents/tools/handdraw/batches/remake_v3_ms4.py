"""Remake v3, marsh swamp batch 4 (predators): european perch, grass pickerel, northern pike, mandarin fish, northern snakehead,
clown featherback, black bullhead.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape,
pattern, fins from photos (Wikimedia Commons / iNaturalist / FishBase, 25 Nov 2026); render refs: ac taimen / lenok (predators),
cs florida gar, fs muskellunge / walleye (approved v3 predators), ac Biwa catfish (barbels).  The two pikes differ by pattern AND
build: pike = pale bean spots on a dark green body, long; pickerel = small, wavy dark bars, a teardrop under the eye.
Sizes cut (rule B, frames <= 64): perch 48x28 -> 46x26, pickerel 52x22 -> 50x20, pike 78x26 -> 62x22, mandarin 54x34 -> 46x30,
snakehead 62x24 -> 56x22, featherback 60x26 -> 54x24, bullhead 50x24 -> 46x22.
usage: python remake_v3_ms4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth, outline
import finpoly as fp
from paired import paired
from finkit import adipose
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx


# ------------------------------------------------------------------------------------------------ european perch 46x26
# photos (Perca fluviatilis): a humped perch, L/D ~3.2; green-gold flank with 5-7 dark VERTICAL BARS (forked low down), a white
# belly; a SPINY dorsal with a BLACK SPOT at its rear, a separate soft dorsal; the pelvic and anal fins bright RED-ORANGE, the tail
# reddish below.
def european_perch(f):
    W, H = 46, 26
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=12, m=0.5, ped=0.32, snout=0.3, top_k=0.6, a_tail=1.6, a_head=1.4, bot_tail=1.6, bot_head=1.8, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (52, 30, 120), (70, 36, 100), (84, 12, 95)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.8 else flank))
    for u in (0.14, 0.26, 0.38, 0.5, 0.62, 0.72): V.mark(vbar(cr, u, 0.0, 0.66, w=2), fixed=C(34, 18, 120))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(70, 40, 80))
    b = BEND[f]; ol, red = C(62, 24, 110), C(58, 56, 40)
    fins = [fp.tail(cr, 7, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.48, 0.72, 5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.26, 0.44, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.16, 0.3, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.62, 5, width=3, angle=38, flut=FL[f])]
    fx(fins, dict(col=ol, tip=C(62, 40, 60), tip_from=0.6), dict(col=ol, tip=C(66, 22, 110)), dict(col=ol, tip=C(66, 22, 110)),
       dict(col=red, tip=C(62, 52, 42)), dict(col=red, tip=C(62, 52, 42), rays='none'))
    im = cr.render(paired(cr, fins, f)); px = im.load()
    xs = sorted({x for x, y in fins[1]['px']})[:2]                                                   # black spot at the spiny dorsal's rear
    for x in xs:
        for y in range(cr.prof[x][0] - 2, cr.prof[x][0]):
            if 0 <= y and px[x, y][3] and px[x, y][3] < 250: px[x, y] = C(16, 4, 100) + (236,)
    return im


def pike_body(cr, W, H, L, depth, yc):
    body(cr, W, H, L=L, depth=depth, m=0.36, ped=0.5, snout=0.32, top_k=0.48, a_tail=2.0, a_head=2.2, bot_tail=2.0, bot_head=1.7,
         x_head=W - 3, yc=yc)
    narrow_mouth(cr, 3)


def pike_fins(cr, f, col, tip, dk, tail=(8, 6)):
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], 'forked', bend=b * 0.8, fork=0.5),
            fp.edge(cr, 0.06, 0.2, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.18, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.4, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.78, 7, width=4, angle=44, flut=-FL[f])]
    fx(fins, *[dict(col=col, tip=tip, spots=dk) for _ in range(3)], dict(col=col, tip=tip, rays='none'), dict(col=col, tip=tip))
    return fins


# ------------------------------------------------------------------------------------------------ grass pickerel 50x20
# photos (Esox americanus vermiculatus; weedy marsh creeks): a SMALL pike, L/D ~6, a shorter snout; olive-brown with 15-20 WAVY dark
# vertical BARS (vermiculate), a dark TEARDROP bar straight down from the eye, a pale belly; plain dusky fins.
def grass_pickerel(f):
    W, H = 50, 20
    cr = Creature(W, H)
    pike_body(cr, W, H, 40, 7, 9.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (50, 24, 100), (64, 24, 95), (82, 10, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    for i, u in enumerate([0.06 + 0.042 * k for k in range(17)]):                                   # wavy bars
        x0 = at(cr, u)
        V.mark([(x0 + (1 if (y + i) % 4 in (1, 2) else 0), y) for y in range(ypos(cr, x0, 0.2), ypos(cr, x0, 0.76) + 1)], dk=-4)
    xe = at(cr, 0.88); V.mark([(xe, y) for y in range(ypos(cr, xe, 0.42), ypos(cr, xe, 0.95))], fixed=C(24, 8, 100))   # teardrop
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.26, C(70, 24, 90))
    fins = pike_fins(cr, f, C(58, 18, 95), C(64, 16, 95), None, tail=(7, 5))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ northern pike 62x22
# photos (Esox lucius; weedy lakes): a long PIKE, L/D ~6.5, a flat DUCK-BILL snout; DARK olive-green with ROWS of PALE yellowish BEAN-
# shaped spots (light marks on dark - the reverse of the muskellunge), a cream belly; the dorsal and anal far back; fins orange-red
# blotched dark.
def northern_pike(f):
    W, H = 62, 22
    cr = Creature(W, H)
    body(cr, W, H, L=52, depth=7.2, m=0.42, ped=0.46, snout=0.42, top_k=0.44, a_tail=2.0, a_head=2.6, bot_tail=2.0, bot_head=1.5,
         x_head=W - 2, yc=11)                                                                       # spritesig 27 Nov: own build -
    narrow_mouth(cr, 3)                                                                             # a longer flat duck-bill, shallower
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (40, 26, 125), (52, 28, 120), (82, 14, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    beans = dots(cr, 0.06, 0.82, 0.18, 0.82, 4, 3, shape=((0, 0), (1, 0)), jit=1, seed=91)          # down to the belly (Khoi 28 Nov)
    V.mark(beans, fixed=C(74, 34, 96))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: V.mark([(x, ypos(cr, x, 0.54)) for x in range(cr.x1 - 6, cr.x1 + 1)], dk=-4)                     # long jaw line
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.26, C(74, 30, 90))
    b = BEND[f]; col, tip, dk = C(54, 44, 48), C(58, 40, 50), (C(28, 10, 60), 2, 2, 1)
    fins = [fp.tail(cr, 7, 5.4, 'forked', bend=b * 0.8, fork=0.3),                                   # ROUNDED lobes, a shallow fork
            fp.edge(cr, 0.07, 0.17, 4.2, 'rounded', lean=0.7, flut=FL[f]),                          # short rounded dorsal / anal
            fp.edge(cr, 0.07, 0.16, 3.8, 'rounded', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.44, 3, width=2, angle=55, flut=FL[f]),
            fp.blade(cr, 0.8, 5, width=3, angle=50, flut=-FL[f])]
    fx(fins, *[dict(col=col, tip=tip, spots=dk) for _ in range(3)], dict(col=col, tip=tip, rays='none'), dict(col=col, tip=tip))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ mandarin fish 46x30
# photos (Siniperca chuatsi; Chinese lakes): a DEEP, compressed perch-like predator, L/D ~2.7, a HUGE mouth with the lower jaw
# jutting; yellow-brown to olive with irregular DARK LEOPARD BLOTCHES and rings, a dark STRIPE from the snout through the eye to the
# dorsal origin, a pale belly; a long spiny dorsal joined to a rounded soft dorsal, a rounded tail, spotted fins.
def mandarin_fish(f):
    W, H = 46, 30
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=14, m=0.5, ped=0.34, snout=0.36, top_k=0.58, a_tail=1.5, a_head=1.3, bot_tail=1.5, bot_head=1.8,
         x_head=W - 3, yc=16)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (52, 30, 85), (68, 34, 80), (82, 18, 85)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.8 else flank))
    rnd = random.Random(92)
    for k in range(11):                                                                             # leopard blotches
        x = at(cr, 0.08 + 0.065 * k); y = ypos(cr, x, rnd.uniform(0.25, 0.7))
        V.mark([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)] + ([(x + 2, y + 1)] if k % 3 == 0 else []), fixed=C(28, 14, 70))
    xe = at(cr, 0.88)
    V.mark([(x, ypos(cr, x, 0.36 - 0.3 * (x - xe) / max(1, cr.x1 - xe) * 0 - 0.02 * (xe - x))) for x in range(at(cr, 0.74), cr.x1 + 1)], fixed=C(26, 12, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(70, 30, 80))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: t, b_ = cr.prof[cr.x1]; cr.extra.append((cr.x1 + 1, b_ - 1, C(60, 30, 80) + (255,)))             # jutting lower jaw
    b = BEND[f]; ol, dk = C(60, 26, 82), (C(28, 12, 70), 2, 2, 1)
    fins = [fp.tail(cr, 6, 7, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.42, 0.76, 5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.18, 0.42, 6, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.32, 5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.62, 5, width=3, angle=38, flut=FL[f])]
    fx(fins, *[dict(col=ol, tip=C(64, 24, 82), spots=dk) for _ in range(4)], dict(col=ol, tip=C(64, 24, 82), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ northern snakehead 56x22
# photos (Channa argus): a long CYLINDRICAL predator, L/D ~5.5, a flat SNAKE-LIKE head with big scales, a wide mouth; tan to olive
# with large dark irregular SADDLE BLOTCHES (python pattern) along the side, two dark streaks back from the eye; a LONG DORSAL and a
# LONG ANAL running most of the body, a ROUNDED tail, all fins mottled.
def northern_snakehead(f):
    W, H = 56, 22
    cr = Creature(W, H)
    body(cr, W, H, L=46, depth=9, m=0.44, ped=0.56, snout=0.48, top_k=0.52, a_tail=2.0, a_head=2.4, bot_tail=2.0, bot_head=2.2,
         head_drop=0.3, x_head=W - 3, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (52, 22, 85), (66, 24, 82), (80, 14, 85)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    for k, u in enumerate((0.1, 0.22, 0.34, 0.46, 0.58, 0.7)):                                         # python saddles
        x0 = at(cr, u)
        V.mark([(x, y) for x in range(x0, x0 + 3) for y in range(ypos(cr, x, 0.1 + 0.04 * (k % 2)), ypos(cr, x, 0.62 + 0.06 * (k % 2)))
                if (x - x0, y) != (2, ypos(cr, x, 0.1))], fixed=C(30, 14, 75))
    for k, u in enumerate((0.16, 0.28, 0.4, 0.52, 0.64)):                                             # a lower row of blotches between
        x0 = at(cr, u)                                                                                 # the saddles (Khoi 28 Nov: the
        V.mark([(x, y) for x in range(x0, x0 + 3) for y in range(ypos(cr, x, 0.64), ypos(cr, x, 0.94 - 0.06 * (k % 2)) + 1)], fixed=C(34, 14, 75))   # pattern covers the lower flank)
    xe = at(cr, 0.86)
    for v in (0.42, 0.62): V.mark([(xe - j, ypos(cr, xe - j, v + 0.02 * j)) for j in range(1, 6)], fixed=C(30, 14, 75))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(70, 30, 80))
    b = BEND[f]; ol, dk = C(56, 20, 82), (C(30, 12, 75), 3, 2, 1)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.66, 3.5, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.06, 0.48, 3, 'low', up=False, lean=0.3, flut=-FL[f]),
            fp.blade(cr, 0.62, 3, width=2, angle=40, flut=FL[f])]
    fx(fins, *[dict(col=ol, tip=C(62, 18, 82), spots=dk) for _ in range(3)], dict(col=ol, tip=C(62, 18, 82), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ clown featherback 54x24
# photos (Chitala ornata): a KNIFE-shaped fish, a HUMPED back behind a small head, the belly line long and straight; a LONG ANAL fin
# running from mid-body into the small tail as one ribbon, a tiny FEATHER dorsal on the hump; silver-grey with faint dark bars on
# the back and a row of BLACK OCELLI ringed WHITE along the rear lower flank.
def clown_featherback(f):
    W, H = 54, 24
    cr = Creature(W, H)
    outline(cr, 6, 51, top=[(0, 13), (0.15, 11.4), (0.35, 8.6), (0.55, 6.2), (0.66, 5.8), (0.78, 7), (0.9, 9.4), (1, 11.6)],
            bot=[(0, 14), (0.1, 15.4), (0.3, 17.6), (0.55, 18.6), (0.75, 18.4), (0.9, 16.4), (1, 13.6)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (56, 10, 220), (74, 6, 220), (84, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    for u in (0.4, 0.5, 0.6, 0.7): V.mark(vbar(cr, u, 0.0, 0.3), dk=-2)
    for u in (0.08, 0.17, 0.26, 0.35, 0.44):                                                          # ocelli along the rear flank
        x = at(cr, u); y = ypos(cr, x, 0.62)
        V.mark([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fixed=C(92, 4, 100)); V.mark([(x, y)], fixed=C(14, 4, 100))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(72, 8, 100))
    b = BEND[f]; mem = C(66, 8, 220)
    ribbon = fp.edge(cr, 0.0, 0.62, 4, 'low', up=False, lean=0.2, flut=-FL[f])                         # anal ribbon into the tail
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.6), ribbon,
            fp.edge(cr, 0.58, 0.66, 2.5, 'triangle', lean=0.6, flut=FL[f])]
    fx(fins, dict(col=mem, tip=C(70, 6, 220)), dict(col=mem, tip=C(70, 6, 220), rays='lines'), dict(col=mem, tip=C(70, 6, 220)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ black bullhead 46x22
# photos (Ameiurus melas; muddy ponds): a stout catfish, a broad flat head, EIGHT BARBELS (dark chin barbels), a square tail with a
# PALE BAR at its base; black-olive back and flank, a yellowish belly; dark fin membranes, an adipose fin, a short spined dorsal.
def black_bullhead(f):
    W, H = 46, 22
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=10, m=0.6, ped=0.46, snout=0.5, top_k=0.54, a_tail=1.3, a_head=2.2, bot_tail=1.3, bot_head=1.8,
         x_head=W - 4, yc=11)
    narrow_mouth(cr, 4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (34, 14, 100), (42, 14, 100), (72, 24, 90)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.76 else flank))
    V.mark(vbar(cr, 0.01, 0.0, 1.0), fixed=C(66, 16, 90))                                            # pale bar at the tail base
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(60, 14, 90))
    t, bb = cr.prof[cr.x1]; dkb, ltb = C(30, 10, 90), C(60, 16, 90)
    barbel(cr, (cr.x1, t + 1), [(1, -2), (2, -3)], dkb, sway=FL[f])                                  # nasal
    barbel(cr, (cr.x1, bb - 2), [(1, 1), (2, 3)], dkb, sway=-FL[f])                                  # maxillary (long)
    barbel(cr, (cr.x1 - 1, bb), [(1, 2)], ltb); barbel(cr, (cr.x1 - 3, bb), [(0, 2)], ltb)            # chin pair
    b = BEND[f]; d = C(30, 10, 100)
    xa = at(cr, 0.14)
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.56, 0.68, 5, 'triangle', lean=0.5, flut=FL[f]),
            adipose(cr, xa, xa + 4, C(36, 12, 100), h=2),
            fp.edge(cr, 0.12, 0.34, 4, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=d, tip=C(36, 10, 100), alpha=(226, 210)), dict(col=d, tip=C(36, 10, 100), alpha=(226, 210), lead=C(20, 6, 100)),
       {}, dict(col=d, tip=C(36, 10, 100), alpha=(226, 210)))
    fins[2].pop('fx', None)
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'ms_european_perch_swim_46x26_4f.png': (european_perch, 46, 26, 1),
    'ms_grass_pickerel_swim_50x20_4f.png': (grass_pickerel, 50, 20, 1),
    'ms_northern_pike_swim_62x22_4f.png': (northern_pike, 62, 22, 1),
    'ms_mandarin_fish_swim_46x30_4f.png': (mandarin_fish, 46, 30, 1),
    'ms_northern_snakehead_swim_56x22_4f.png': (northern_snakehead, 56, 22, 1),
    'ms_clown_featherback_swim_54x24_4f.png': (clown_featherback, 54, 24, 1),
    'ms_black_bullhead_swim_46x22_4f.png': (black_bullhead, 46, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
