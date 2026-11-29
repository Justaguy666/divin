"""Remake v3, billabong batch 1 (small fish): black-banded, checkered, exquisite and western rainbowfish, fly-specked hardyhead,
sailfin glassfish.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape, pattern, fins
from photos (Wikimedia Commons / iNaturalist / FishBase / NANFA, 26 Nov 2026); render refs: pf rainbowfish / glassfish, bw small
characins.  Rainbowfish: a SMALL first dorsal, a LONG second dorsal over a LONG anal fin, a forked tail; the four species differ in
BUILD (slim nigrans, deep inornata, small slim exquisita, mid australis) as well as pattern.  The billabong water is tea-teal.
Sizes trimmed to the small class (rule B).
usage: python remake_v3_bb1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from rr_common import hd
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins
from remake_v3_fs2 import vbar, fx


def rainbow_fins(cr, f, tail=(6, 5), d1=(0.5, 0.58, 2.5), d2=(0.14, 0.44, 4), anal=(0.1, 0.5, 4)):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], 'forked', bend=b * 0.8, fork=0.45),
            fp.edge(cr, d1[0], d1[1], d1[2], 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, d2[0], d2[1], d2[2], 'square', lean=0.5, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'square', up=False, lean=0.5, flut=-FL[f])]


def rimmed(fins, col, rim, idx=(1, 2, 3), tailcol=None):
    """membrane col with a coloured free edge (rainbowfish: red / black / white margins)"""
    for i, fn in enumerate(fins):
        d = dict(col=col, tip=rim if i in idx else col, tip_from=0.72, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 196))
        if i == 0 and tailcol: d.update(col=tailcol[0], tip=tailcol[1], tip_from=0.7)
        fn['fx'] = d


# ------------------------------------------------------------------------------------------------ black-banded rainbowfish 34x22
# photos (Melanotaenia nigrans; Top End streams): a SLENDER rainbowfish, L/D ~4; olive-brown back, a silvery-yellow flank with ONE
# BROAD BLACK BAND from the snout through the eye to the tail base, a thin pale line above it, a white belly; second dorsal and anal
# dusky with RED-ORANGE inner bases and a dark edge, a forked tail.
def black_banded_rainbowfish(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=7, m=0.5, ped=0.36, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.4, bot_tail=1.5, bot_head=1.7, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (60, 26, 95), (78, 24, 95), (86, 8, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(line_at(cr, 0.0, 0.98, 0.5, thick=2), fixed=C(24, 8, 90))                                 # broad black band
    V.mark(line_at(cr, 0.06, 0.8, 0.36), fixed=C(86, 18, 95))                                         # pale line above it
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(74, 20, 95))
    fins = rainbow_fins(cr, f, d1=(0.5, 0.58, 2.5), d2=(0.16, 0.44, 4), anal=(0.12, 0.5, 4))
    rimmed(fins, C(56, 40, 40), C(28, 10, 40))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ checkered rainbowfish 36x26
# photos (Melanotaenia splendida inornata; northern billabongs): a DEEP-bodied rainbowfish, L/D ~2.8, a humped back; olive-green over
# a silver flank CHECKERED with rows of ORANGE-RED scale spots, a white belly; the fins yellowish with a RED band and a dark edge.
def checkered_rainbowfish(f):
    W, H = 36, 26
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=11, m=0.5, ped=0.28, snout=0.26, top_k=0.58, a_tail=1.6, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (50, 30, 120), (70, 20, 125), (86, 6, 100)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if v > 0.8 else flank))
    pts = [(x, y) for x in range(at(cr, 0.08), at(cr, 0.84)) for y in range(ypos(cr, x, 0.32), ypos(cr, x, 0.78))
           if (x + 2 * (y // 2)) % 4 in (0, 1) and y % 2 == 0]
    V.mark(pts, fixed=C(60, 56, 40))                                                                   # orange-red checkers
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(76, 18, 100))
    fins = rainbow_fins(cr, f, tail=(6, 6), d1=(0.48, 0.56, 3), d2=(0.12, 0.42, 5), anal=(0.1, 0.48, 5))
    rimmed(fins, C(76, 36, 95), C(54, 50, 32), tailcol=(C(76, 30, 95), C(54, 50, 32)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ exquisite rainbowfish 32x22
# photos (Melanotaenia exquisita; clear rocky streams): a SMALL slim rainbowfish; iridescent SILVER-BLUE body with a faint dark
# midline and a RED spot on the gill cover; the dorsals and anal with a RED band and a WHITE edge, the tail lobes red-tipped.
def exquisite_rainbowfish(f):
    W, H = 32, 22
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=7, m=0.5, ped=0.34, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.4, bot_tail=1.5, bot_head=1.7, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (62, 24, 240), (80, 18, 230), (88, 6, 220)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(line_at(cr, 0.04, 0.8, 0.5), dk=-3)
    x = at(cr, 0.8); V.mark([(x, ypos(cr, x, 0.5)), (x, ypos(cr, x, 0.62))], fixed=C(56, 54, 30))    # red gill spot
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(76, 16, 230))
    fins = rainbow_fins(cr, f, tail=(6, 5), d1=(0.5, 0.58, 2.5), d2=(0.16, 0.44, 4), anal=(0.12, 0.5, 4))
    rimmed(fins, C(60, 48, 32), C(92, 4, 100), tailcol=(C(74, 20, 230), C(58, 50, 32)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ western rainbowfish 36x24
# photos (Melanotaenia australis; Pilbara / Kimberley pools): a mid-deep rainbowfish, L/D ~3.4; golden-olive with a DARK MIDLATERAL
# STRIPE and thin ORANGE-RED lines between the scale rows above and below it, a white belly; fins RED with dark margins.
def western_rainbowfish(f):
    W, H = 36, 24
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=9, m=0.5, ped=0.32, snout=0.28, top_k=0.55, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.8, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (62, 30, 90), (78, 30, 85), (88, 8, 90)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if v > 0.78 else flank))
    V.mark(line_at(cr, 0.0, 0.84, 0.5, thick=2), fixed=C(32, 14, 60))                                # dark midlateral stripe
    for v in (0.34, 0.68): V.mark([p for p in line_at(cr, 0.06, 0.78, v) if p[0] % 3], fixed=C(60, 46, 36))   # thin red lines
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(74, 22, 85))
    fins = rainbow_fins(cr, f, tail=(6, 5), d1=(0.48, 0.56, 3), d2=(0.14, 0.42, 4.5), anal=(0.1, 0.48, 4.5))
    rimmed(fins, C(56, 50, 34), C(26, 10, 30), tailcol=(C(56, 46, 34), C(26, 10, 30)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ fly-specked hardyhead 32x20
# photos (Craterocephalus stercusmuscarum; northern streams): a slim little silverside, L/D ~5; translucent olive back, a SILVER
# midlateral band edged dark above, scales outlined with tiny BLACK SPECKS ("fly specks") on the upper flank; two small separate
# dorsals, a small anal, a forked tail, a big eye.
def fly_specked_hardyhead(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=6, m=0.48, ped=0.36, snout=0.32, top_k=0.48, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, silver, belly = (66, 16, 110), (88, 4, 200), (84, 6, 100)
    V.fill(lambda x, y, u, v: back if v < 0.36 + hd(u) else (belly if v > 0.74 else silver))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark(line_at(cr, 0.02, 0.84, 0.38), dk=-3)                                                       # dark upper edge of the band
    V.mark(dots(cr, 0.08, 0.84, 0.0, 0.32, 2, 2, seed=11), fixed=C(30, 8, 100))                         # fly specks
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(86, 6, 200))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b * 0.8),
            fp.edge(cr, 0.5, 0.58, 3, 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.28, 0.4, 3.5, 'triangle', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.22, 0.38, 3, 'triangle', up=False, lean=0.5, flut=-FL[f])]
    clear_fins(fins, C(82, 8, 100), C(86, 6, 100))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ sailfin glassfish 32x24
# photos (Ambassis agrammus; weedy billabongs): a small DEEP see-through glassfish, L/D ~2.6; glassy golden-olive body showing the
# dark SPINE and the silver gut sac; a low spiny first dorsal and a TALL SAIL-like second dorsal and anal, both edged BLACK; a
# forked tail.
def sailfin_glassfish(f):
    W, H = 32, 24
    cr = Creature(W, H)
    body(cr, W, H, L=24, depth=10, m=0.5, ped=0.26, snout=0.3, top_k=0.56, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.8, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    glass, gut = (80, 16, 95), (90, 4, 200)

    def mat(x, y, u, v):
        if 0.36 < u < 0.74 and 0.5 < v < 0.8: return gut                                               # silver gut sac
        return glass
    V.fill(mat)
    V.mark(line_at(cr, 0.04, 0.78, 0.38), fixed=C(48, 12, 95))                                        # the spine shows through
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.34, C(86, 8, 200))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b * 0.8),
            fp.spiny(cr, 0.5, 0.64, 3.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.22, 0.46, 6.5, 'sail', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.2, 0.42, 5.5, 'sail', up=False, lean=0.4, flut=-FL[f])]
    clear_fins(fins, C(84, 10, 95), C(28, 8, 90))
    for i in (1, 2, 3): fins[i]['fx'].update(tip_from=0.78)
    return cr.render(paired(cr, fins, f, pelvic_u=0.58))


SPECIES = {
    'bb_black_banded_rainbowfish_swim_34x22_4f.png': (black_banded_rainbowfish, 34, 22, 1),
    'bb_checkered_rainbowfish_swim_36x26_4f.png': (checkered_rainbowfish, 36, 26, 1),
    'bb_exquisite_rainbowfish_swim_32x22_4f.png': (exquisite_rainbowfish, 32, 22, 1),
    'bb_western_rainbowfish_swim_36x24_4f.png': (western_rainbowfish, 36, 24, 1),
    'bb_fly_specked_hardyhead_swim_32x20_4f.png': (fly_specked_hardyhead, 32, 20, 1),
    'bb_sailfin_glassfish_swim_32x24_4f.png': (sailfin_glassfish, 32, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
