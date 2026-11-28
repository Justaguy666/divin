"""Remake v3, billabong batch 2 (small fish): delicate, pacific and spotted blue-eyes, empire gudgeon, midgley's carp gudgeon,
purple-spotted gudgeon.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape, pattern, fins
from photos (Wikimedia Commons / iNaturalist / FishBase / ANGFA, 26 Nov 2026).  Blue-eyes: tiny, a BRIGHT BLUE iris, two dorsals,
the fins banded black / white / yellow; they differ in build (very slim tenellus, slim signifer with a long dorsal, deeper gertrudae
with spotted fins).  Gudgeons (eleotrids): two separate dorsals, the anal under the second, a ROUNDED tail.
usage: python remake_v3_bb2.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs2 import vbar, fx

BLUE = C(70, 40, 240)                                                                                  # the blue-eye iris


def banded(fins, col, band, edge, idx=(1, 2, 3)):
    for i, fn in enumerate(fins):
        d = dict(col=col, tip=edge if i in idx else col, tip_from=0.8, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 196))
        if i in idx: d['bands'] = (band, 3)
        fn['fx'] = d


def blue_eye_fins(cr, f, d1=(0.5, 0.58, 3), d2=(0.22, 0.4, 4), anal=(0.18, 0.4, 3.5), tail=(5, 4)):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], 'forked', bend=b * 0.8, fork=0.4),
            fp.edge(cr, d1[0], d1[1], d1[2], 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, d2[0], d2[1], d2[2], 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'falcate', up=False, lean=0.6, flut=-FL[f])]


# ------------------------------------------------------------------------------------------------ delicate blue-eye 28x18
# photos (Pseudomugil tenellus; Top End swamps): the tiniest, VERY SLIM, L/D ~5; translucent straw-yellow with a faint dark line
# along the rear, a BRIGHT BLUE eye; the male's first dorsal black-tipped, the second dorsal and anal pale with BLACK and WHITE edges.
def delicate_blue_eye(f):
    W, H = 28, 18
    cr = Creature(W, H)
    body(cr, W, H, L=21, depth=5, m=0.5, ped=0.38, snout=0.32, top_k=0.48, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7, yc=8)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    back, flank, belly = (72, 22, 95), (82, 18, 95), (88, 8, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(line_at(cr, 0.02, 0.5, 0.5), dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, BLUE)
    fins = blue_eye_fins(cr, f, d1=(0.5, 0.56, 2.5), d2=(0.22, 0.38, 3.5), anal=(0.18, 0.38, 3), tail=(5, 4))
    banded(fins, C(84, 14, 95), C(28, 6, 90), C(94, 4, 100))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ pacific blue-eye 30x20
# photos (Pseudomugil signifer; coastal streams): slim, L/D ~4.5; olive-yellow back, a translucent golden flank, BLUE eye; the male's
# second dorsal LONG and FILAMENTOUS, the fins YELLOW with a BLACK band and a WHITE edge, the tail lobes yellow tipped white.
def pacific_blue_eye(f):
    W, H = 30, 20
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=6, m=0.5, ped=0.36, snout=0.3, top_k=0.5, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.7, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (64, 30, 100), (80, 30, 95), (88, 10, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.06, 0.8, 0.0, 0.4, 3, 2, seed=21), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, BLUE)
    fins = blue_eye_fins(cr, f, d1=(0.5, 0.58, 3), d2=(0.18, 0.4, 5.5), anal=(0.16, 0.4, 4.5), tail=(5, 5))
    banded(fins, C(82, 48, 95), C(26, 6, 90), C(94, 4, 100))
    fins[0]['fx'].update(col=C(80, 48, 95), tip=C(94, 4, 100), tip_from=0.7)
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ spotted blue-eye 28x20
# photos (Pseudomugil gertrudae; lily lagoons): a small DEEPER blue-eye, L/D ~3.3; GOLDEN-yellow with dark-edged scales, a BLUE eye;
# all the fins clear yellow covered with rows of DARK SPOTS, the dorsals rounded.
def spotted_blue_eye(f):
    W, H = 28, 20
    cr = Creature(W, H)
    body(cr, W, H, L=21, depth=7, m=0.5, ped=0.34, snout=0.3, top_k=0.54, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.8, yc=10)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (66, 40, 85), (78, 44, 88), (88, 16, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark([(x, y) for x in range(at(cr, 0.08), at(cr, 0.82)) for y in range(ypos(cr, x, 0.2), ypos(cr, x, 0.7))
            if (x + y) % 3 == 0 and y % 2 == 0], dk=-3)                                                 # dark-edged scales
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, BLUE)
    fins = blue_eye_fins(cr, f, d1=(0.48, 0.58, 3.5), d2=(0.2, 0.4, 4.5), anal=(0.16, 0.4, 4), tail=(5, 5))
    for fn in fins: fn['fx'] = dict(col=C(82, 40, 92), tip=C(86, 30, 95), rays='lines', every=2, ray_dl=8, rim='none',
                                    alpha=(214, 196), spots=(C(30, 10, 60), 2, 2, 1))
    fins[1]['fx'] = dict(fins[1]['fx']); fins[2]['fx'].update(rays='none')
    for i in (1, 2, 3): fins[i]['fx'].update(rays='none')
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


def gudgeon_fins(cr, f, d1, d2, anal, tail=(6, 5)):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], 'rounded', bend=b * 0.6),
            fp.edge(cr, d1[0], d1[1], d1[2], 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, d2[0], d2[1], d2[2], 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.5, flut=-FL[f])]


# ------------------------------------------------------------------------------------------------ empire gudgeon 32x22
# photos (Hypseleotris compressa; breeding males): a COMPRESSED, fairly deep gudgeon with a humped nape, L/D ~3.2; flank ORANGE-RED
# with rows of pale BLUE-SILVER scale spots, a dark back; the dorsals and anal banded RED - BLACK - WHITE at the edge, a rounded tail
# with a red band.
def empire_gudgeon(f):
    W, H = 32, 22
    cr = Creature(W, H)
    body(cr, W, H, L=24, depth=9, m=0.56, ped=0.36, snout=0.32, top_k=0.56, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (46, 30, 50), (62, 50, 40), (74, 30, 50)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if v > 0.8 else flank))
    V.mark([(x, y) for x in range(at(cr, 0.06), at(cr, 0.78)) for y in range(ypos(cr, x, 0.3), ypos(cr, x, 0.76))
            if (x + (y // 2)) % 3 == 0 and y % 2 == 1], fixed=C(76, 20, 230))                             # blue-silver scale rows
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(66, 40, 40))
    fins = gudgeon_fins(cr, f, d1=(0.5, 0.62, 4), d2=(0.18, 0.42, 4.5), anal=(0.16, 0.4, 4))
    banded(fins, C(58, 50, 34), C(22, 6, 30), C(94, 4, 100))
    fins[0]['fx'].update(col=C(60, 46, 36), bands=(C(26, 8, 30), 3))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ midgley's carp gudgeon 30x20
# photos (Hypseleotris sp. "Midgley's"; weedy billabongs): a small slim gudgeon, L/D ~4; translucent tan with a dark ZIGZAG stripe
# along the side; the breeding male's dorsals and anal ORANGE with a white edge, an orange cheek.
def midgleys_carp_gudgeon(f):
    W, H = 30, 20
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=6.5, m=0.54, ped=0.4, snout=0.32, top_k=0.5, a_tail=1.4, a_head=1.5, bot_tail=1.4, bot_head=1.7, yc=10)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (62, 22, 75), (76, 20, 75), (86, 8, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    V.mark([(x, ypos(cr, x, 0.46 + (0.12 if (x // 2) % 2 else 0))) for x in range(at(cr, 0.04), at(cr, 0.76))], fixed=C(36, 14, 60))   # zigzag
    x = at(cr, 0.84); V.mark([(x, ypos(cr, x, 0.6)), (x + 1, ypos(cr, x + 1, 0.6))], fixed=C(64, 46, 50))   # orange cheek
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(70, 24, 70))
    fins = gudgeon_fins(cr, f, d1=(0.5, 0.6, 3), d2=(0.2, 0.42, 4), anal=(0.18, 0.4, 3.5), tail=(5, 4))
    for fn in fins: fn['fx'] = dict(col=C(68, 44, 55), tip=C(94, 4, 100), tip_from=0.78, rays='lines', every=2, ray_dl=8,
                                    rim='none', alpha=(214, 196))
    fins[0]['fx'].update(col=C(76, 16, 75), tip=C(80, 12, 75))
    return cr.render(paired(cr, fins, f, pelvic_u=0.64))


# ------------------------------------------------------------------------------------------------ purple-spotted gudgeon 34x20
# photos (Mogurnda mogurnda; northern streams): a STOUT round gudgeon with a broad head, L/D ~4.2; brown-purple body covered with
# small RED-ORANGE and violet SPOTS, dark bars on the cheek; rounded fins spotted red with a pale-yellow edge and a dark band.
def purple_spotted_gudgeon(f):
    W, H = 34, 20
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=8, m=0.6, ped=0.44, snout=0.42, top_k=0.5, a_tail=1.6, a_head=1.8, bot_tail=1.6, bot_head=2.0, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (40, 22, 330), (52, 24, 340), (66, 16, 20)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.06, 0.8, 0.12, 0.76, 3, 2, jit=1, seed=31), fixed=C(62, 50, 40))                 # red-orange spots
    V.mark(dots(cr, 0.1, 0.76, 0.2, 0.6, 4, 3, jit=1, seed=33), fixed=C(60, 34, 300))                 # violet spots
    for v in (0.5, 0.7):
        x = at(cr, 0.86); V.mark([(x, ypos(cr, x, v)), (x + 1, ypos(cr, x + 1, v))], dk=-4)            # cheek bars
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.3, C(60, 30, 40))
    fins = gudgeon_fins(cr, f, d1=(0.5, 0.62, 3.5), d2=(0.18, 0.44, 4), anal=(0.16, 0.4, 3.5))
    for fn in fins: fn['fx'] = dict(col=C(50, 26, 340), tip=C(82, 40, 95), tip_from=0.8, rays='none', rim='none',
                                    alpha=(220, 200), spots=(C(62, 50, 40), 2, 2, 1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


SPECIES = {
    'bb_delicate_blue_eye_swim_28x18_4f.png': (delicate_blue_eye, 28, 18, 1),
    'bb_pacific_blue_eye_swim_30x20_4f.png': (pacific_blue_eye, 30, 20, 1),
    'bb_spotted_blue_eye_swim_28x20_4f.png': (spotted_blue_eye, 28, 20, 1),
    'bb_empire_gudgeon_swim_32x22_4f.png': (empire_gudgeon, 32, 22, 1),
    'bb_midgleys_carp_gudgeon_swim_30x20_4f.png': (midgleys_carp_gudgeon, 30, 20, 1),
    'bb_purple_spotted_gudgeon_swim_34x20_4f.png': (purple_spotted_gudgeon, 34, 20, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
