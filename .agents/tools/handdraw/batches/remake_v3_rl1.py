"""Remake v3, rift lake (rl) batch 1: Malawi mbuna - yellow lab (Labidochromis caeruleus), demasoni (Chindongo demasoni), red
zebra (Maylandia estherae), Melanochromis auratus, Cynotilapia afra, Labeotropheus trewavasae.  House swimmer way; bodies traced
from side-view photos (Khoi 28 Nov: measure, keep the fish level).  All six are rock cichlids with the same plan (one long dorsal,
spiny in front and soft behind, a pointed anal, pointed pelvics), so each differs in BUILD: the yellow lab longish with a smooth
convex head; the demasoni small and short-headed with a blunt snout; the red zebra deeper with a steep forehead; the auratus
SLIM with a pointed head; the afra with a pointed snout and a slightly concave nape; the trewavasae with its BULBOUS snout
overhanging the mouth.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), refs in Claude outputs/pipeline_study/refs_rl1.
usage: python remake_v3_rl1.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at, line_at
from remake_v3_fs2 import fx

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def slant(cr, u, half, sl, v0=0.0, v1=1.0):
    """a vertical bar whose top leans toward the head by sl px"""
    pts = []
    for x in range(at(cr, u) - 4, at(cr, u) + 5):
        t, b = cr.prof.get(x, (0, -1))
        for y in range(t, b + 1):
            v = (y - t) / max(1, b - t)
            if v0 <= v <= v1 and abs(x - (at(cr, u) + sl * (0.5 - v))) <= half: pts.append((x, y))
    return pts


def mbuna_fins(cr, f, spiny=(0.32, 0.74), soft=(0.06, 0.34), h=(3, 4.5), anal=(0.08, 0.3, 4), tail=(6, 5, 'truncate'), valley=0.75):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], tail[2], bend=b * 0.8),
            fp.spiny(cr, spiny[0], spiny[1], h[0], every=2, valley=valley, lean=0.3),
            fp.edge(cr, soft[0], soft[1], h[1], 'triangle', lean=0.6, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'triangle', up=False, lean=0.6, flut=-FL[f])]


# ------------------------------------------------------------------------------------------------ yellow lab 40x22
# lab_02 / _07 / _06: a LONGISH mbuna, L/D ~3.2, deepest at 0.55, a smooth CONVEX head, the snout slightly pointed at mid-height;
# bright LEMON YELLOW all over; the dorsal fin with a BLACK band along its length and a white rim, the anal and pelvics edged black.
def yellow_lab(f):
    W, H = 40, 22
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 9.6), (0.12, 8.2), (0.3, 6.6), (0.5, 6.0), (0.66, 6.2), (0.8, 7.0), (0.92, 8.6), (1, 10.2)],
            bot=[(0, 11.8), (0.12, 13.0), (0.3, 14.6), (0.52, 15.2), (0.7, 14.8), (0.84, 13.8), (0.95, 12.2), (1, 11.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (80, 60, 98))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(76, 50, 95))
    fins = mbuna_fins(cr, f)
    yl, blk = C(80, 56, 98), C(18, 6, 90)
    fx(fins, dict(col=yl, tip=yl, alpha=(228, 212)), dict(col=blk, tip=C(90, 10, 95), tip_from=0.8, alpha=(236, 222)),
       dict(col=blk, tip=C(90, 10, 95), tip_from=0.8, alpha=(236, 222)), dict(col=yl, tip=blk, tip_from=0.7, alpha=(232, 216)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# ------------------------------------------------------------------------------------------------ demasoni 34x20
# dem_00 / _04: a SMALL, short-headed mbuna, L/D ~2.9, a BLUNT rounded snout; BRIGHT BLUE with six BLACK bars on the body leaning
# back, black bars over the head and nape too; the dorsal black with a blue rim, the tail blue-black.
def demasoni(f):
    W, H = 34, 20
    cr = Creature(W, H)
    outline(cr, 7, 31, top=[(0, 8.8), (0.12, 7.4), (0.3, 6.0), (0.5, 5.4), (0.66, 5.6), (0.8, 6.4), (0.92, 7.8), (1, 9.4)],
            bot=[(0, 11.0), (0.12, 12.2), (0.3, 13.6), (0.5, 14.0), (0.68, 13.8), (0.84, 12.8), (0.95, 11.4), (1, 10.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 40, 265))
    blk = C(14, 8, 270)
    for u in (0.06, 0.2, 0.34, 0.48, 0.62, 0.76, 0.9): V.mark(slant(cr, u, 0.9, 1.5), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.4, C(50, 30, 265))
    fins = mbuna_fins(cr, f, h=(2.5, 4), anal=(0.08, 0.3, 3.5), tail=(5, 4.5, 'truncate'))
    bl = C(54, 40, 265)
    fx(fins, dict(col=C(30, 24, 268), tip=bl, tip_from=0.8, alpha=(232, 216)), dict(col=blk, tip=bl, tip_from=0.75, alpha=(236, 222)),
       dict(col=blk, tip=bl, tip_from=0.75, alpha=(236, 222)), dict(col=bl, tip=blk, tip_from=0.7, alpha=(232, 216)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# ------------------------------------------------------------------------------------------------ red zebra 40x24
# zeb_07 / _03 / _01 (female): DEEPER, L/D ~2.8, deepest at 0.5, a STEEP rounded forehead and a short snout at mid-height;
# bright ORANGE-red all over, faint darker bars; yellow EGG-SPOTS on the anal fin, orange fins.
def red_zebra(f):
    W, H = 40, 24
    cr = Creature(W, H)
    outline(cr, 8, 36, top=[(0, 10.6), (0.12, 8.8), (0.3, 6.8), (0.5, 6.0), (0.66, 6.2), (0.8, 7.2), (0.9, 8.8), (1, 11.0)],
            bot=[(0, 13.0), (0.12, 14.4), (0.3, 16.2), (0.5, 16.8), (0.68, 16.4), (0.84, 15.2), (0.95, 13.4), (1, 12.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (64, 62, 50))
    for u in (0.2, 0.36, 0.52, 0.68): V.mark(slant(cr, u, 0.7, 1.2, 0.0, 0.7), dk=-3)                # faint bars
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(60, 50, 50))
    fins = mbuna_fins(cr, f, h=(3, 5), anal=(0.08, 0.32, 4.5), tail=(6, 5.5, 'truncate'))
    org = C(62, 60, 50)
    fx(fins, *[dict(col=org, tip=C(66, 56, 55), alpha=(228, 212))] * 4)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.6))
    px = im.load(); xs = at(cr, 0.16); y = cr.prof[xs][1] + 2                                           # egg-spots on the anal
    for (dx, dy) in ((0, 0), (2, 0)):
        if px[xs + dx, y + dy][3]: px[xs + dx, y + dy] = A(C(86, 60, 95))
    return im


# ------------------------------------------------------------------------------------------------ Melanochromis auratus 42x20
# aur_00 / _05 / _02 (female): SLIM, L/D ~3.6, a POINTED head; GOLDEN YELLOW with TWO BLACK lengthwise STRIPES (one from the eye to
# the tail, one along the back); the dorsal yellow with a black band, a spotted yellow tail.
def auratus(f):
    W, H = 42, 20
    cr = Creature(W, H)
    outline(cr, 8, 39, top=[(0, 8.8), (0.12, 7.6), (0.3, 6.2), (0.5, 5.6), (0.68, 5.8), (0.82, 6.6), (0.93, 8.0), (1, 9.4)],
            bot=[(0, 10.8), (0.12, 11.8), (0.3, 12.8), (0.52, 13.2), (0.7, 12.8), (0.86, 11.8), (0.95, 10.8), (1, 10.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (78, 54, 95))
    blk = C(16, 6, 90)
    V.mark(line_at(cr, 0.02, 0.96, 0.46, thick=2), fixed=blk)
    V.mark(line_at(cr, 0.08, 0.82, 0.14), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.89, 0.38, C(76, 50, 95))
    fins = mbuna_fins(cr, f, h=(2.5, 4), anal=(0.08, 0.28, 3.5), tail=(6, 4.5, 'truncate'))
    yl = C(78, 52, 95)
    fx(fins, dict(col=yl, tip=C(50, 30, 90), tip_from=0.85, alpha=(228, 212)), dict(col=blk, tip=yl, tip_from=0.7, alpha=(236, 222)),
       dict(col=blk, tip=yl, tip_from=0.7, alpha=(236, 222)), dict(col=yl, tip=yl, alpha=(228, 212)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# ------------------------------------------------------------------------------------------------ Cynotilapia afra 40x22
# afr_05 / _01 / _03: L/D ~3.2, a POINTED snout under a slightly CONCAVE nape; pale BLUE with 7 dark blue-black BARS, the bars
# reaching the head; a YELLOW dorsal fin, a dark anal with yellow egg-spots, a blue-grey tail.
def cynotilapia_afra(f):
    W, H = 40, 22
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 9.6), (0.12, 8.2), (0.3, 6.6), (0.5, 5.8), (0.66, 6.0), (0.78, 6.8), (0.86, 7.8), (0.94, 9.2), (1, 10.4)],
            bot=[(0, 11.8), (0.12, 13.0), (0.3, 14.6), (0.5, 15.0), (0.68, 14.6), (0.84, 13.4), (0.95, 11.8), (1, 11.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 26, 250))
    blk = C(24, 20, 262)
    for u in (0.06, 0.18, 0.3, 0.42, 0.54, 0.66, 0.78): V.mark(slant(cr, u, 0.8, 1.0), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(64, 24, 250))
    fins = mbuna_fins(cr, f, tail=(6, 5, 'emarginate'))
    yl, dk = C(82, 60, 98), C(30, 18, 262)
    fx(fins, dict(col=C(58, 18, 250), tip=C(62, 16, 250), alpha=(226, 210)), dict(col=yl, tip=yl, alpha=(234, 220)),
       dict(col=yl, tip=yl, alpha=(234, 220)), dict(col=dk, tip=dk, alpha=(232, 216)))
    im = cr.render(paired(cr, fins, f, pelvic_u=0.62))
    px = im.load(); xs = at(cr, 0.14); y = cr.prof[xs][1] + 2
    for dx in (0, 2):
        if px[xs + dx, y][3]: px[xs + dx, y] = A(C(84, 60, 95))
    return im


# ------------------------------------------------------------------------------------------------ Labeotropheus trewavasae 42x22
# ltr_04 / _06 (male): L/D ~3.4, a STEEP rounded forehead ending in a BULBOUS SNOUT that overhangs the mouth (the snout tip is a
# rounded nose, set a little below mid-height); pale BLUE with faint darker bars; a RED dorsal fin, a blue tail and anal.
def labeotropheus(f):
    W, H = 42, 22
    cr = Creature(W, H)
    outline(cr, 7, 38, top=[(0, 10.2), (0.12, 9.0), (0.3, 7.4), (0.5, 6.2), (0.64, 5.6), (0.74, 5.6), (0.82, 6.2), (0.88, 7.4), (0.93, 8.8),
                            (0.97, 10.2), (1, 11.2)],
            bot=[(0, 11.6), (0.12, 12.4), (0.3, 13.8), (0.5, 14.8), (0.66, 15.2), (0.8, 15.0), (0.9, 14.4), (0.96, 13.6), (1, 12.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 30, 262))
    for u in (0.18, 0.32, 0.46, 0.6, 0.74): V.mark(slant(cr, u, 0.7, 1.0, 0.0, 0.8), dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.36, C(60, 28, 262))
    fins = mbuna_fins(cr, f, h=(3.5, 4.5), soft=(0.06, 0.36), valley=0.95)                      # one continuous red dorsal
    red, bl = C(54, 66, 30), C(58, 30, 262)
    fx(fins, dict(col=bl, tip=C(62, 26, 262), alpha=(228, 212)), dict(col=red, tip=C(60, 60, 35), alpha=(236, 222)),
       dict(col=red, tip=C(60, 60, 35), alpha=(236, 222)), dict(col=bl, tip=C(60, 26, 262), alpha=(230, 214)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


SPECIES = {
    'rl_yellow_lab_swim_40x22_4f.png': (yellow_lab, 40, 22, 1),
    'rl_demasoni_swim_34x20_4f.png': (demasoni, 34, 20, 1),
    'rl_red_zebra_swim_40x24_4f.png': (red_zebra, 40, 24, 1),
    'rl_auratus_swim_42x20_4f.png': (auratus, 42, 20, 1),
    'rl_cynotilapia_afra_swim_40x22_4f.png': (cynotilapia_afra, 40, 22, 1),
    'rl_labeotropheus_swim_42x22_4f.png': (labeotropheus, 42, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
