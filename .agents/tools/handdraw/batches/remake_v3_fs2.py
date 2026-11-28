"""Remake v3, forest stream batch 2 (darters): fantail darter, greenside darter, rainbow darter, redline darter, tangerine
darter, tessellated darter, logperch.  Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern, fins
from photos (Wikimedia Commons / iNaturalist / NANFA, 25 Nov 2026); render refs: ac stone sculpin (fan pectoral over the flank,
speckles), pf tiger barb (bars on a small body), cs swamp darter (approved v3 darter).  Darters perch on stones: big pectorals
spread low, a spiny + a soft dorsal, a rounded or square tail, the body slim and round.
usage: python remake_v3_fs2.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at


def vbar(cr, u, v0, v1, w=1):
    x0 = at(cr, u); return [(x, y) for x in range(x0, x0 + w) for y in range(ypos(cr, x, v0), ypos(cr, x, v1) + 1)]


def darter_fins(cr, f, spiny=(0.5, 0.7, 3.5), soft=(0.22, 0.46, 4.5), anal=(0.2, 0.34, 3.5), tail=(6, 5, 'rounded')):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], tail[2], bend=b * 0.6),
            fp.spiny(cr, spiny[0], spiny[1], spiny[2], every=2, valley=0.55, lean=0.3),
            fp.edge(cr, soft[0], soft[1], soft[2], 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.5, flut=-FL[f])]


def fx(fins, *specs):
    for fn, sp in zip(fins, specs):
        d = dict(rays='lines', every=2, ray_dl=8, rim='none', alpha=(210, 190)); d.update(sp); fn['fx'] = d


def pect(cr, f, u, col, length=6, spread=4):
    xp = at(cr, u); pectoral_over(cr, xp, cr.prof[xp][1] - 2, length, spread, col, rim=None, a=200, flap=FL[f])


# ------------------------------------------------------------------------------------------------ fantail darter 32x20
# photos (Etheostoma flabellare; riffle males): slim, L/D ~5.2, a pointed head with the lower jaw jutting; tan-brown with rows of
# dark dots that join into fine LINES along the side and faint dark bars; the spiny dorsal LOW with GOLD knobs on the spine tips;
# a big rounded FAN tail banded dark across the rays.
def fantail_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=7.5, m=0.54, ped=0.4, snout=0.34, top_k=0.5, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.5, yc=10)
    narrow_mouth(cr, 3, drop=0.3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (54, 28, 68), (66, 30, 72), (80, 16, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    for v in (0.36, 0.52, 0.66):                                                                      # dotted lines
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.06), at(cr, 0.8)) if (x + int(v * 10)) % 3], dk=-3)
    for u in (0.16, 0.32, 0.48, 0.64): V.mark(vbar(cr, u, 0.1, 0.4), dk=-2)                          # faint bars
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(74, 22, 76))
    eye_at(cr, 0.88, 0.32, C(60, 20, 70))
    fins = darter_fins(cr, f, spiny=(0.5, 0.7, 3), soft=(0.22, 0.46, 4.5), tail=(6, 6, 'rounded'))
    dk = C(34, 12, 70)
    fx(fins, dict(col=C(72, 22, 76), tip=C(78, 18, 78), bands=(dk, 2)),
       dict(col=C(60, 20, 72), tip=C(82, 50, 84), tip_from=0.5, ray_dl=10),                         # gold knobs on the spines
       dict(col=C(72, 22, 76), tip=C(78, 18, 78), spots=(dk, 2, 2, 1)),
       dict(col=C(80, 12, 82), tip=C(84, 10, 84), rays='none', alpha=(196, 178)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ greenside darter 36x22
# photos (Etheostoma blennioides; breeding males): the biggest Etheostoma, L/D ~4.8, a BLUNT rounded snout overhanging the mouth;
# olive-yellow with 6-7 green W / U-shaped marks along the side, small red-brown spots on the upper side, a pale belly; breeding
# males bright GREEN on the marks and the fins (the spiny dorsal green with a red base).
def greenside_darter(f):
    W, H = 36, 22
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=8.5, m=0.54, ped=0.38, snout=0.46, top_k=0.52, a_tail=1.4, a_head=2.2, bot_tail=1.4, bot_head=1.6, yc=11)
    narrow_mouth(cr, 3, drop=0.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (60, 30, 112), (72, 36, 108), (84, 16, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    for i, u in enumerate((0.1, 0.22, 0.34, 0.46, 0.58, 0.7)):                                       # green U marks
        x = at(cr, u)
        V.mark([(x, ypos(cr, x, 0.42)), (x, ypos(cr, x, 0.58)), (x + 1, ypos(cr, x + 1, 0.66)), (x + 2, ypos(cr, x + 2, 0.58)),
                (x + 2, ypos(cr, x + 2, 0.42))], fixed=C(44, 44, 150))
    V.mark(dots(cr, 0.12, 0.78, 0.0, 0.26, 4, 2, seed=6), fixed=C(52, 34, 40))                       # red-brown spots
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(66, 30, 140), length=7)
    eye_at(cr, 0.84, 0.3, C(60, 24, 90))
    fins = darter_fins(cr, f, spiny=(0.5, 0.72, 4.5), soft=(0.22, 0.46, 5), anal=(0.2, 0.34, 4), tail=(7, 6, 'truncate'))
    g = C(58, 46, 150)
    fx(fins, dict(col=C(70, 26, 120), tip=g, tip_from=0.6),
       dict(col=C(52, 40, 40), tip=g, tip_from=0.4, ray_dl=10),
       dict(col=C(70, 26, 120), tip=g, tip_from=0.5),
       dict(col=g, tip=C(66, 30, 146), rays='none'))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ rainbow darter 32x20
# photos (Etheostoma caeruleum; breeding males): stout little darter, L/D ~4.3; olive back with dark saddles, the side barred with
# 8-10 slanting BLUE-GREEN bars with ORANGE between them, an orange belly and throat, a blue-green cheek; the spiny dorsal with a
# blue edge over a red-orange band, an orange soft dorsal, a blue anal, a tail with an orange base and blue edge.
def rainbow_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=8.5, m=0.52, ped=0.38, snout=0.38, top_k=0.5, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.6, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, orange, blue = (56, 28, 110), (70, 60, 56), (48, 36, 210)

    def mat(x, y, u, v):
        if v < 0.26: return back
        if 0.08 < u < 0.8 and (x - int(v * 3)) % 3 == 0: return blue                                 # slanting bars
        return orange
    V.fill(mat)
    for u in (0.2, 0.4, 0.6): V.mark(vbar(cr, u, 0.0, 0.22, w=2), dk=-3)                             # saddles
    xc = at(cr, 0.86); V.mark([(xc, ypos(cr, xc, v)) for v in (0.55, 0.7)], mat=blue)                 # blue cheek
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(72, 36, 64))
    eye_at(cr, 0.88, 0.32, C(56, 30, 60))
    fins = darter_fins(cr, f, spiny=(0.5, 0.7, 4), soft=(0.24, 0.46, 4.5), tail=(6, 5, 'truncate'))
    bl = C(52, 40, 214)
    fx(fins, dict(col=C(68, 44, 58), tip=bl, tip_from=0.6),
       dict(col=C(58, 50, 40), tip=bl, tip_from=0.55, ray_dl=10),
       dict(col=C(70, 46, 58), tip=C(74, 40, 62)),
       dict(col=bl, tip=C(60, 26, 210), rays='none'))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ redline darter 32x20
# photos (Etheostoma rufilineatum; Tennessee riffles): L/D ~4.6, a pointed snout; olive-tan with rows of RED dots forming lines
# along the side, dark squarish blotches low on the side, TWO dark bars on the cheek under the eye; the soft dorsal and tail
# yellow-orange with dark bands and a red band at the base of the dorsal.
def redline_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=8, m=0.52, ped=0.38, snout=0.34, top_k=0.5, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.6, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (58, 28, 96), (72, 28, 90), (82, 18, 86)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    for k, v in enumerate((0.34, 0.5)):                                                               # red dot lines
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.08) + k, at(cr, 0.78), 2)], fixed=C(52, 50, 34))
    for u in (0.14, 0.3, 0.46, 0.62): x = at(cr, u); V.mark([(x, ypos(cr, x, 0.66)), (x + 1, ypos(cr, x, 0.66))], dk=-5)
    xe = at(cr, 0.88); V.mark([(xe, ypos(cr, xe, 0.6)), (xe, ypos(cr, xe, 0.74)), (xe - 2, ypos(cr, xe - 2, 0.66))], dk=-6)   # cheek bars
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(76, 20, 86))
    eye_at(cr, 0.88, 0.32, C(58, 24, 80))
    fins = darter_fins(cr, f, tail=(6, 5, 'truncate'))
    dk, yo = C(36, 12, 80), C(74, 46, 76)
    fx(fins, dict(col=yo, tip=C(78, 40, 78), bands=(dk, 2)),
       dict(col=C(70, 16, 90), tip=C(56, 40, 36), tip_from=0.5),
       dict(col=C(54, 48, 36), tip=yo, tip_from=0.4, bands=(dk, 3)),
       dict(col=C(80, 14, 86), tip=C(84, 10, 86), rays='none'))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ tangerine darter 40x24
# photos (Percina aurantiaca; Tennessee rivers): a big Percina, L/D ~5.3, a long pointed head; TANGERINE-orange body and belly with
# an olive back speckled black, a row of black BLOTCHES along the midside joined by a dark stripe, a second row of small dark
# marks above it; olive-grey fins, the spiny dorsal with an orange-red edge.
def tangerine_darter(f):
    W, H = 40, 24
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=8.5, m=0.52, ped=0.36, snout=0.32, top_k=0.52, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.6, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank = (58, 30, 88), (72, 60, 62)
    V.fill(lambda x, y, u, v: back if v < 0.3 else flank)
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.26, 3, 2, jit=1, seed=7), dk=-4)                                # black-speckled back
    V.mark(line_at(cr, 0.04, 0.84, 0.48), dk=-4)                                                    # midside stripe
    for u in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8):                                               # blotches on it
        x = at(cr, u); y = ypos(cr, x, 0.48); V.mark([(x, y - 1), (x + 1, y - 1), (x, y), (x + 1, y), (x, y + 1)], fixed=C(22, 6, 60))
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(70, 34, 70), length=7)
    eye_at(cr, 0.88, 0.32, C(56, 24, 70))
    fins = darter_fins(cr, f, spiny=(0.5, 0.72, 4), soft=(0.24, 0.46, 5), anal=(0.2, 0.34, 4), tail=(7, 6, 'truncate'))
    og = C(66, 14, 100)
    fx(fins, dict(col=og, tip=C(72, 12, 100)),
       dict(col=og, tip=C(56, 46, 40), tip_from=0.6, ray_dl=10),
       dict(col=og, tip=C(72, 12, 100), spots=(C(38, 10, 90), 2, 2, 1)),
       dict(col=C(72, 30, 66), tip=C(76, 26, 70), rays='none'))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ tessellated darter 32x20
# photos (Etheostoma olmstedi; sandy creeks): slim pale darter, L/D ~5.8; straw-tan with brown TESSELLATED marks (X / W shapes)
# on the back and small dark M / X marks along the midside, a dark bar from the snout to the eye and a teardrop; clear fins with
# rows of brown dots, a square tail.
def tessellated_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=7, m=0.54, ped=0.4, snout=0.34, top_k=0.5, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.5, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (70, 22, 78), (78, 20, 80), (86, 10, 86)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.74 else flank))
    for i, x in enumerate(range(at(cr, 0.08), at(cr, 0.82), 3)):                                      # tessellation (X / W)
        t = cr.prof[x][0]; V.mark([(x, t + 1), (x + 1, t + 2), (x + 2, t + 1)], dk=-4)
        y = ypos(cr, x, 0.52); V.mark([(x, y), (x + 1, y + (i % 2)), ], dk=-5)
    xe = at(cr, 0.9); ye = ypos(cr, xe, 0.36)
    V.mark([(x, ye) for x in range(xe + 1, cr.x1 + 1)] + [(xe, ye + 2), (xe, ye + 3)], dk=-5)
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(82, 12, 82))
    eye_at(cr, 0.9, 0.3, C(66, 18, 74))
    fins = darter_fins(cr, f, spiny=(0.5, 0.7, 3), tail=(5, 5, 'truncate'))
    dk = C(44, 14, 74)
    fx(fins, dict(col=C(82, 12, 82), tip=C(86, 10, 84), spots=(dk, 2, 2, 1)),
       dict(col=C(80, 12, 82), tip=C(84, 10, 84), spots=(dk, 2, 2, 1)),
       dict(col=C(80, 12, 82), tip=C(84, 10, 84), spots=(dk, 2, 2, 1)),
       dict(col=C(84, 8, 86), tip=C(88, 6, 86), rays='none', alpha=(190, 172)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ logperch 44x22
# photos (Percina caprodes; rivers and lakes): long round darter, L/D ~6.5, a conical PIG-LIKE snout overhanging the mouth; yellow-
# olive with 15-20 narrow dark TIGER BARS alternating long and short, reaching from the back over the side; a black spot at the
# tail base; clear fins speckled brown, the spiny dorsal with an orange band in males.
def logperch(f):
    W, H = 44, 22
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=7.5, m=0.5, ped=0.36, snout=0.32, top_k=0.52, a_tail=1.4, a_head=1.1, bot_tail=1.4, bot_head=1.6,
         head_drop=-0.4, yc=11)
    narrow_mouth(cr, 3, drop=-0.3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (66, 36, 94), (78, 42, 92), (86, 16, 92)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    for i, x in enumerate(range(at(cr, 0.06), at(cr, 0.84), 2)):                                      # tiger bars, long / short
        V.mark([(x, y) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.7 if i % 2 == 0 else 0.42) + 1)], fixed=C(32, 12, 86))
    x = cr.x0 + 1; V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5))], fixed=C(16, 4, 80))
    V.apply(); finish(cr)
    pect(cr, f, 0.76, C(80, 18, 90), length=6)
    eye_at(cr, 0.86, 0.3, C(66, 22, 90))
    fins = darter_fins(cr, f, spiny=(0.5, 0.74, 4), soft=(0.24, 0.46, 5), anal=(0.2, 0.34, 4), tail=(7, 6, 'emarginate'))
    dk = C(42, 14, 86)
    fx(fins, dict(col=C(80, 14, 90), tip=C(84, 10, 90), spots=(dk, 2, 2, 1)),
       dict(col=C(78, 14, 90), tip=C(66, 40, 60), tip_from=0.55, spots=(dk, 2, 2, 1)),
       dict(col=C(80, 14, 90), tip=C(84, 10, 90), spots=(dk, 2, 2, 1)),
       dict(col=C(84, 10, 90), tip=C(88, 8, 90), rays='none', alpha=(190, 172)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


SPECIES = {
    'fs_fantail_darter_swim_32x20_4f.png': (fantail_darter, 32, 20, 1),
    'fs_greenside_darter_swim_36x22_4f.png': (greenside_darter, 36, 22, 1),
    'fs_rainbow_darter_swim_32x20_4f.png': (rainbow_darter, 32, 20, 1),
    'fs_redline_darter_swim_32x20_4f.png': (redline_darter, 32, 20, 1),
    'fs_tangerine_darter_swim_40x24_4f.png': (tangerine_darter, 40, 24, 1),
    'fs_tessellated_darter_swim_32x20_4f.png': (tessellated_darter, 32, 20, 1),
    'fs_logperch_swim_44x22_4f.png': (logperch, 44, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
