"""Remake v3, rift lake (rl) batch 2: Malawi open-water haplochromines - Aulonocara stuartgranti (peacock), Copadichromis
borleyi, Nimbochromis venustus, Fossorochromis rostratus, Dimidiochromis compressiceps (Malawi eye-biter), Protomelas
taeniolatus (red empress).  Traced from side-view photos (Khoi 28 Nov: measure, keep level).  Each its own BUILD: the peacock
with a round head and a big eye; the borleyi DEEP and short-headed; the venustus big and long-headed with giraffe blotches; the
rostratus long with a long sloping snout, spotted; the eye-biter very compressed with a STRAIGHT sloping forehead to a sharp snout;
the red empress with a blue head over a red flank.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), refs_rl2.
usage: python remake_v3_rl2.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_rl1 import slant, mbuna_fins

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# peacock 42x24 - aul_03 / _06 (male): L/D ~3, a ROUND head with a BIG eye, the snout short at mid-height; electric BLUE with faint
# darker bars; the dorsal blue with a white rim, a blue tail.
def peacock(f):
    W, H = 42, 24
    cr = Creature(W, H)
    outline(cr, 8, 38, top=[(0, 10.4), (0.12, 9.0), (0.3, 7.2), (0.5, 6.4), (0.66, 6.6), (0.8, 7.4), (0.9, 8.8), (1, 11.0)],
            bot=[(0, 12.8), (0.12, 14.0), (0.3, 15.8), (0.5, 16.4), (0.68, 16.0), (0.84, 15.0), (0.95, 13.4), (1, 12.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 44, 255) if u > 0.7 else (54, 40, 258))
    for u in (0.16, 0.3, 0.44, 0.58): V.mark(slant(cr, u, 0.8, 1.0, 0.0, 0.75), dk=-3)
    V.mark(slant(cr, 0.66, 1.4, 1.0, 0.25, 0.75), fixed=C(70, 50, 70))                                 # the orange shoulder blaze (aul_03)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(56, 36, 255))
    fins = mbuna_fins(cr, f, h=(3.5, 5), anal=(0.08, 0.3, 4.5), tail=(6, 5.5, 'truncate'), valley=0.9)
    bl, wh = C(52, 40, 258), C(88, 8, 250)
    fx(fins, dict(col=bl, tip=C(56, 36, 258), alpha=(228, 212)), dict(col=bl, tip=wh, tip_from=0.8, alpha=(232, 216)),
       dict(col=bl, tip=wh, tip_from=0.8, alpha=(232, 216)), dict(col=bl, tip=C(60, 30, 80), tip_from=0.7, alpha=(230, 214)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# borleyi 40x26 - cop_02 / _01: DEEP and compressed, L/D ~2.5, a SHORT head and a small snout at mid-height; slate-blue body,
# the head bluer; ORANGE-YELLOW dorsal, tail, anal and pelvics.
def borleyi(f):
    W, H = 40, 26
    cr = Creature(W, H)
    outline(cr, 8, 35, top=[(0, 11.0), (0.12, 9.2), (0.3, 6.8), (0.5, 5.8), (0.66, 6.0), (0.8, 7.0), (0.9, 8.8), (1, 11.6)],
            bot=[(0, 13.6), (0.12, 15.4), (0.3, 17.8), (0.5, 18.6), (0.68, 18.2), (0.84, 16.8), (0.95, 14.6), (1, 12.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (44, 24, 262) if u > 0.76 else (42, 16, 250))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(50, 20, 255))
    fins = mbuna_fins(cr, f, h=(3.5, 5.5), anal=(0.08, 0.32, 5), tail=(6, 6, 'emarginate'), valley=0.9)
    org = C(72, 60, 70)
    fx(fins, *[dict(col=org, tip=C(76, 56, 75), alpha=(232, 216))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# venustus 52x26 - nim_07 / _03 / _02: a BIG elongate haplochromine, L/D ~3, a LONG head (a third of the body) with a pointed snout at
# mid-height; YELLOW with large brown GIRAFFE blotches; yellowish fins, the dorsal with a yellow rim.
def venustus(f):
    W, H = 52, 26
    cr = Creature(W, H)
    outline(cr, 9, 48, top=[(0, 11.2), (0.12, 9.6), (0.3, 7.6), (0.5, 6.8), (0.66, 7.0), (0.8, 8.0), (0.92, 9.8), (1, 11.8)],
            bot=[(0, 13.4), (0.12, 14.8), (0.3, 16.8), (0.5, 17.6), (0.68, 17.2), (0.84, 16.0), (0.95, 14.0), (1, 12.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (76, 50, 92))
    rnd = random.Random(21); bl = []
    for u in (0.06, 0.2, 0.34, 0.48, 0.62, 0.78):                                                     # giraffe blotches
        for v0 in (0.12, 0.5):
            x = at(cr, u + rnd.uniform(-0.03, 0.03) + (0.06 if v0 > 0.3 else 0)); w_, h_ = rnd.choice(((3, 3), (4, 3), (3, 4)))
            cut = rnd.choice(((0, 0), (w_ - 1, 0), (0, h_ - 1), (w_ - 1, h_ - 1))); bl += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(w_) for dy in range(h_) if (dx, dy) != cut]
    V.mark(bl, fixed=C(36, 26, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.89, 0.38, C(70, 40, 90))
    fins = mbuna_fins(cr, f, spiny=(0.3, 0.74), h=(3.5, 5), anal=(0.08, 0.3, 4.5), tail=(7, 6, 'truncate'), valley=0.85)
    yl = C(74, 44, 90)
    fx(fins, *[dict(col=yl, tip=C(80, 50, 92), alpha=(228, 212))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# rostratus 52x20 - fos_02 / _03 / _07: a LONG sand cichlid, L/D ~3.8, a long gently sloping head and a pointed snout at mid-height;
# silver-white with rows of large DARK SPOTS (one row along the flank, smaller ones above); clear fins, a dark-spotted dorsal.
def rostratus(f):
    W, H = 52, 22
    cr = Creature(W, H)
    outline(cr, 8, 49, top=[(0, 8.4), (0.12, 7.0), (0.3, 5.2), (0.5, 4.4), (0.62, 4.4), (0.74, 5.2), (0.86, 7.0), (0.95, 9.0), (1, 10.4)],
            bot=[(0, 12.0), (0.12, 13.4), (0.3, 15.4), (0.5, 16.8), (0.65, 17.2), (0.8, 16.4), (0.9, 14.6), (0.97, 12.6), (1, 11.6)])   # fos_02 grid (Khoi audit)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (80, 10, 95))
    dk = C(26, 10, 70); sp = []
    for u in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8):
        x = at(cr, u); y = ypos(cr, x, 0.46); sp += [(x + dx, y + dy) for dx in range(3) for dy in range(3) if (dx, dy) != (2, 2)]
        x2 = at(cr, u + 0.06); y2 = ypos(cr, x2, 0.15); sp += [(x2, y2), (x2 + 1, y2)]
    V.mark(sp, fixed=dk)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(76, 10, 95))
    fins = mbuna_fins(cr, f, spiny=(0.3, 0.72), h=(3, 4), anal=(0.08, 0.28, 3.5), tail=(7, 5, 'emarginate'), valley=0.85)
    cl = C(76, 12, 90)
    fx(fins, *[dict(col=cl, tip=C(80, 10, 90), alpha=(214, 196))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# eye-biter 46x22 - dim_05 / _07: VERY compressed, L/D ~3, a long head with a STRAIGHT sloping forehead to a SHARP snout (the
# snout tip a little above mid-height); silver with a DARK STRIPE from the snout tip to the tail (the eye-biter's mark), a
# bluish back; a yellow anal, clear fins.
def eye_biter(f):
    W, H = 46, 22
    cr = Creature(W, H)
    outline(cr, 8, 43, top=[(0, 9.2), (0.14, 8.0), (0.28, 6.7), (0.44, 5.8), (0.58, 5.5), (0.69, 6.4), (0.8, 8.0), (0.88, 9.0), (0.94, 9.8), (1, 10.6)],
            bot=[(0, 12.3), (0.14, 13.9), (0.32, 15.7), (0.49, 16.7), (0.67, 16.4), (0.8, 15.7), (0.9, 14.6), (0.97, 13.8), (1, 12.8)])   # dim_05 grid (Khoi audit)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 24, 245) if u > 0.86 + 0.04 * ((x + y) % 2) else (70, 14, 230))   # dim_05: bluish head, blue-silver body
    for u in (0.12, 0.26, 0.4, 0.54, 0.68): V.mark(slant(cr, u, 0.6, 0.8, 0.0, 0.85), dk=-2)        # faint bars, no lateral stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 12, 230))
    fins = mbuna_fins(cr, f, spiny=(0.3, 0.72), h=(3, 4.5), anal=(0.08, 0.3, 4.5), tail=(6, 5, 'emarginate'), valley=0.85)
    cl, yl = C(72, 10, 230), C(78, 50, 90)
    fx(fins, dict(col=cl, tip=cl, alpha=(214, 196)), dict(col=cl, tip=C(60, 20, 250), tip_from=0.85, alpha=(220, 202)),
       dict(col=cl, tip=C(60, 20, 250), tip_from=0.85, alpha=(220, 202)), dict(col=yl, tip=yl, alpha=(230, 214)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# red empress 42x24 - pro_01 / _02 (male): L/D ~3, a smooth head, the snout at mid-height; a metallic BLUE head and shoulder, the
# flank RED-ORANGE, a dark lateral stripe; blue dorsal edged red, red anal.
def red_empress(f):
    W, H = 42, 24
    cr = Creature(W, H)
    outline(cr, 8, 38, top=[(0, 10.2), (0.12, 8.8), (0.3, 7.0), (0.5, 6.2), (0.66, 6.4), (0.8, 7.2), (0.92, 8.8), (1, 10.6)],
            bot=[(0, 12.6), (0.12, 13.8), (0.3, 15.6), (0.5, 16.2), (0.68, 15.8), (0.84, 14.6), (0.95, 13.0), (1, 11.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 26, 245) if u > 0.72 else (72, 14, 220))                            # pro_01: blue-silver, no red (Khoi audit)
    for u in (0.14, 0.28, 0.42, 0.56): V.mark(slant(cr, u, 0.7, 1.0, 0.0, 0.8), dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.38, C(56, 32, 255))
    fins = mbuna_fins(cr, f, h=(3, 4.5), tail=(6, 5, 'truncate'), valley=0.85)
    bl, yl = C(62, 22, 245), C(74, 40, 92)
    fx(fins, dict(col=bl, tip=bl, alpha=(222, 206)), dict(col=bl, tip=yl, tip_from=0.8, alpha=(228, 212)),
       dict(col=bl, tip=yl, tip_from=0.8, alpha=(228, 212)), dict(col=yl, tip=yl, alpha=(228, 212)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


SPECIES = {
    'rl_peacock_swim_42x24_4f.png': (peacock, 42, 24, 1),
    'rl_borleyi_swim_40x26_4f.png': (borleyi, 40, 26, 1),
    'rl_venustus_swim_52x26_4f.png': (venustus, 52, 26, 1),
    'rl_fossorochromis_swim_52x22_4f.png': (rostratus, 52, 22, 1),
    'rl_eye_biter_swim_46x22_4f.png': (eye_biter, 46, 22, 1),
    'rl_red_empress_swim_42x24_4f.png': (red_empress, 42, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
