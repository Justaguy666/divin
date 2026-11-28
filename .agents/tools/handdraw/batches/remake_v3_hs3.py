"""Remake v3, hillstream batch 3 (small cyprinids, swim): glowlight danio, orange-finned danio, gold-ring danio, giant danio,
Denison barb, black ruby barb, Vietnamese cardinal minnow.  The house swimmer way, as the approved fs minnows (fs1 rosyside dace):
shapes.body() traced to each species' proportions, narrow_mouth (rule G), Vol with back / flank / belly materials and belly steps,
stripes and spots as value steps or flat signature colours, minnow fins from finpoly styled translucent with fx, paired fins,
the house eye.  Each species its own body: slim danios, the long giant danio, the torpedo Denison barb, the deep ruby barb.
Photos: Wikimedia Commons + iNaturalist (CC, 27 Nov 2026), refs in Claude outputs/pipeline_study/refs_hs3.
usage: python remake_v3_hs3.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, minnow_fins, clear_fins

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


def smooth(cr):
    """Khoi 27 Nov (the cardinal minnow had a 1 px step in its body): a single column sticking out of an otherwise level edge is
    pulled back into line, so stripes and outline run straight"""
    for k in (0, 1):
        for x in range(cr.x0 + 1, cr.x1):
            a, b, c = cr.prof[x - 1][k], cr.prof[x][k], cr.prof[x + 1][k]
            if a == c and b != a:
                t, bb = cr.prof[x]; cr.prof[x] = (a, bb) if k == 0 else (t, a)


# ------------------------------------------------------------------------------------------------ glowlight danio 34x18
# choprae_01 / _02 / _03: a slim danio; the flank ORANGE-RED glowing, the front third with short steel-BLUE vertical bars, a
# blue-grey back; the dorsal and anal yellow-orange with a dark sub-margin and a pale tip, the tail clear with orange lobes.
def glowlight_danio(f):
    W, H = 34, 18
    cr = Creature(W, H)
    body(cr, W, H, L=24, depth=8, m=0.56, ped=0.4, snout=0.4, top_k=0.6, a_tail=1.4, a_head=1.6, yc=9)            # spritesig 27 Nov:
    narrow_mouth(cr, 3); smooth(cr)                                                                 # short and DEEP-bodied,
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)                                       # unlike the kyathit
    V.fill(lambda x, y, u, v: (56, 16, 240) if v < 0.28 else ((78, 26, 60) if v > 0.78 else (62, 50, 42)))
    for u in (0.6, 0.66, 0.72, 0.78):                                                                # blue bars on the front third
        x = at(cr, u); V.mark([(x, y) for y in range(ypos(cr, x, 0.3), ypos(cr, x, 0.72))], mat=(52, 30, 250))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 20, 60))
    fins = minnow_fins(cr, f, tail=(5, 4.5), dors=(0.4, 0.54, 4.4), anal=(0.2, 0.36, 4))
    clear_fins(fins, C(80, 12, 70), C(84, 10, 70))
    for i in (1, 2): fins[i]['fx'].update(col=C(70, 48, 70), tip=C(40, 20, 60), tip_from=0.7)
    fins[0]['fx'].update(col=C(74, 30, 60))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ orange-finned danio 34x18
# kyathit_01 / _02 / _21: a slim danio, golden-olive with rows of dark BLUE-BLACK SPOTS that run together into broken lines along
# the side; the fins ORANGE (the anal and lower tail brightest), spotted dark at the base.
def orange_finned_danio(f):
    W, H = 34, 18
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=5.6, m=0.46, ped=0.34, snout=0.3, top_k=0.46, a_tail=1.7, a_head=1.4, yc=9)          # long and slim
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (60, 22, 90) if v < 0.28 else ((84, 12, 80) if v > 0.78 else (74, 30, 84)))
    for v in (0.36, 0.52, 0.68):                                                                     # broken lines of dark spots
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.06), at(cr, 0.8)) if (x + int(v * 10)) % 3], dk=-5)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(76, 20, 80))
    fins = minnow_fins(cr, f, tail=(7, 5), dors=(0.3, 0.42, 3.4), anal=(0.1, 0.4, 3.0))            # a long anal, a deep fork
    clear_fins(fins, C(72, 44, 60), C(78, 40, 60))
    fins[0]['fx'].update(spots=(C(40, 20, 60), 3, 2, 1))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ gold-ring danio 32x18
# tinwini_01 / _02 / _22: a small slim danio, PALE YELLOW-OLIVE covered in rows of dark SPOTS each ringed with gold (the 'gold
# rings'), the spots running onto the tail; the fins clear yellowish, the dorsal and anal spotted.
def gold_ring_danio(f):
    W, H = 32, 18
    cr = Creature(W, H)
    body(cr, W, H, L=24, depth=6.4, m=0.5, ped=0.38, snout=0.34, top_k=0.52, a_tail=1.6, a_head=1.5, yc=9)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 22, 95) if v < 0.28 else ((86, 10, 90) if v > 0.8 else (78, 26, 92)))
    sp = dots(cr, 0.04, 0.82, 0.22, 0.74, 3, 2, jit=0, seed=3301)
    V.mark(sp, fixed=C(28, 14, 80))
    V.mark([(x + 1, y) for (x, y) in sp], mat=(84, 46, 90))                                          # the gold ring beside each spot
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(80, 20, 90))
    fins = minnow_fins(cr, f, tail=(5, 4), dors=(0.38, 0.5, 3.4), anal=(0.18, 0.34, 3.2))
    clear_fins(fins, C(84, 20, 92), C(88, 14, 92))
    for i in (0, 1, 2): fins[i]['fx'].update(spots=(C(36, 14, 80), 3, 2, 1))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ giant danio 46x20
# devario_01 / _03 / _04: the big one - a long, fairly deep, compressed body, a pointed head; STEEL-BLUE with three or four wavy
# GOLDEN-YELLOW lines running from behind the gill to the tail, the belly silver; the fins yellowish, the tail fork long.
def giant_danio(f):
    W, H = 46, 20
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=9, m=0.5, ped=0.34, snout=0.32, top_k=0.54, a_tail=1.5, a_head=1.6, yc=10)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (54, 18, 245) if v < 0.26 else ((86, 6, 230) if v > 0.78 else (62, 22, 240)))
    for k, v in enumerate((0.36, 0.56)):                                                             # gently wavy gold lines
        V.mark([(x, ypos(cr, x, v) + (1 if (x // 6 + k) % 3 == 0 else 0)) for x in range(at(cr, 0.04), at(cr, 0.76))], mat=(78, 40, 88))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(70, 14, 90))
    fins = minnow_fins(cr, f, tail=(8, 6), dors=(0.38, 0.52, 5), anal=(0.14, 0.34, 4.4))
    clear_fins(fins, C(80, 26, 92), C(86, 18, 92))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ denison barb 44x16
# denison_01 / _02 / _21: a long TORPEDO barb; silver with a bold BLACK STRIPE from the snout through the eye to the tail, a vivid
# RED STRIPE above it from the snout to the middle of the body; the back olive-green; the dorsal red in front; the tail lobes
# with a YELLOW and BLACK band near each tip.
def denison_barb(f):
    W, H = 44, 16
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=6.6, m=0.52, ped=0.38, snout=0.3, top_k=0.52, a_tail=1.6, a_head=1.3, yc=8)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 28, 120) if v < 0.26 else ((88, 4, 230) if v > 0.66 else (80, 8, 200)))
    V.mark(line_at(cr, 0.02, 1.0, 0.5, thick=1), fixed=C(16, 6, 250))                              # the black stripe
    V.mark(line_at(cr, 0.46, 1.0, 0.34, thick=1), fixed=C(50, 62, 32))                             # the red stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.42, C(76, 8, 200))
    fins = minnow_fins(cr, f, tail=(7, 5), dors=(0.42, 0.56, 4), anal=(0.16, 0.3, 3))
    clear_fins(fins, C(82, 8, 200), C(86, 6, 200))
    fins[1]['fx'].update(col=C(54, 50, 32), tip=C(84, 8, 200), tip_from=0.6)
    fins[0]['fx'].update(bands=(C(80, 60, 92), 2), col=C(80, 10, 200))
    im = cr.render(paired(cr, fins, f))
    px = im.load()                                                                                   # the black tips of the tail lobes
    tp = [p for p in fins[0]['px'] if 0 <= p[0] < W and 0 <= p[1] < H and px[p][3]]
    if tp:
        xm = min(x for x, y in tp)
        for (x, y) in tp:
            if x <= xm + 1 and (y < H // 2 - 2 or y > H // 2 + 1): px[x, y] = A(C(20, 6, 250), px[x, y][3])
    return im


# ------------------------------------------------------------------------------------------------ black ruby barb 32x22
# pethia_01 / _02 / _04: a short DEEP barb with a high back; the male's head and front RUBY-RED, the body grey-gold with THREE
# broad BLACK vertical BANDS (plus a dark one on the tail stalk); the dorsal black with a red base, the other fins dark.
def black_ruby_barb(f):
    W, H = 32, 22
    cr = Creature(W, H)
    body(cr, W, H, L=24, depth=12, m=0.55, ped=0.34, snout=0.36, top_k=0.56, a_tail=1.4, a_head=1.7, yc=11)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    def mat(x, y, u, v):
        if u > 0.72: return (50, 52, 30) if v < 0.75 else (60, 44, 34)                              # the ruby head
        return (60, 18, 90) if v < 0.3 else ((74, 12, 80) if v > 0.78 else (66, 16, 85))
    V.fill(mat)
    for u0, u1 in ((0.04, 0.12), (0.26, 0.36), (0.48, 0.58), (0.64, 0.7)):                          # black bands
        V.mark([(x, y) for x in range(at(cr, u0), at(cr, u1) + 1) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], fixed=C(18, 6, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(56, 40, 30))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.42, 0.6, 5), anal=(0.2, 0.34, 4))
    clear_fins(fins, C(30, 10, 60), C(40, 12, 60))
    fins[1]['fx'].update(col=C(18, 6, 60), tip=C(30, 8, 60))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ vietnamese cardinal minnow 28x14
# tanich_01 / _02: a tiny slim minnow; a shining PALE BLUE-SILVER stripe along the upper flank above a thin BLACK line, the back
# olive, the belly pale; the fins RED-ORANGE with pale tips (the tail and dorsal brightest).
def vietnamese_cardinal_minnow(f):
    W, H = 28, 14
    cr = Creature(W, H)
    body(cr, W, H, L=21, depth=5, m=0.5, ped=0.4, snout=0.34, top_k=0.5, a_tail=1.6, a_head=1.4, yc=7)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 20, 110) if v < 0.26 else ((84, 6, 80) if v > 0.72 else (70, 12, 100)))
    V.mark(line_at(cr, 0.04, 0.8, 0.38), mat=(86, 22, 230))                                        # the shining blue-silver stripe (Khoi:
                                                                                                     # stops short of the eye - read as a hole)
    V.mark(line_at(cr, 0.02, 0.86, 0.56), fixed=C(18, 8, 250))                                     # the black line
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 10, 90))
    fins = minnow_fins(cr, f, tail=(5, 3.4), dors=(0.38, 0.52, 3), anal=(0.18, 0.34, 2.6))
    clear_fins(fins, C(58, 48, 36), C(84, 14, 60))
    for fn in fins[:3]: fn['fx'].update(tip_from=0.7)
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'hs_danio_choprae_swim_34x18_4f.png': (glowlight_danio, 34, 18, 1),
    'hs_danio_kyathit_swim_34x18_4f.png': (orange_finned_danio, 34, 18, 1),
    'hs_danio_tinwini_swim_32x18_4f.png': (gold_ring_danio, 32, 18, 1),
    'hs_devario_aequipinnatus_swim_46x20_4f.png': (giant_danio, 46, 20, 1),
    'hs_dawkinsia_denisonii_swim_44x16_4f.png': (denison_barb, 44, 16, 1),
    'hs_pethia_nigrofasciata_swim_32x22_4f.png': (black_ruby_barb, 32, 22, 1),
    'hs_tanichthys_micagemmae_swim_28x14_4f.png': (vietnamese_cardinal_minnow, 28, 14, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
