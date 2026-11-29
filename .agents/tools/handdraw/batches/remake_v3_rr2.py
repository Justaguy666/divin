"""Remake v3, rocky river (rr) batch 2: the big current-loving cyprinids - barbel (Barbus barbus), nase (Chondrostoma nasus),
chub (Squalius cephalus), dace (Leuciscus leuciscus), asp (Leuciscus aspius), ide (Leuciscus idus).  Every body measured on a
grid from a side-view photo (traced(), rr_common); colours and marks only from the photo.  Each its own BUILD: the barbel long,
the back arched and the belly FLAT, an underslung snout with 4 barbels; the nase straight-backed with a blunt overhanging snout;
the chub a cylinder with a BIG broad head; the dace small and slim; the asp long with a big pointed head; the ide DEEP.
No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_rr2.
usage: python remake_v3_rr2.py  -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from rr_common import traced, hd


def cyp_fins(cr, f, tail, dors, anal, pect, cols):
    """cols: (tail, dorsal, anal, pectoral) - each (col, tip)"""
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], 'forked', bend=b, fork=tail[2]),
            fp.edge(cr, dors[0], dors[1], dors[2], 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, anal[0], anal[1], anal[2], 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, pect[0], pect[1], width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=c, tip=t, alpha=(222, 204)) for c, t in cols])
    return fins


def scale_net(cr, V, u0, u1, v0, v1, dk=-1):
    """the dark-edged scale net of chub / ide: a staggered dot lattice"""
    pts = []
    for x in range(at(cr, u0), at(cr, u1) + 1):
        t, b = cr.prof[x]
        for y in range(t + 1, b):
            v = (y - t) / max(1, b - t)
            if v0 <= v <= v1 and (x + 2 * (y % 2)) % 4 == 0: pts.append((x, y))
    V.mark(pts, dk=dk)


# barbel 58x24 - bar_04 (held, facing left, head up 70 px) on the grid: L/D ~4.3, the back ARCHED, the belly FLAT, a long head
# sloping to an underslung snout with 4 barbels; olive-bronze back, golden-olive flank, pale belly; brownish dorsal, the tail's
# lower lobe, the pelvics and anal orange-red.
def barbel_fish(f):
    W, H = 58, 24
    cr = Creature(W, H)
    traced(cr, 8, 54, tail=560, snout=45, mid=210, yc=12, tilt=-70,
           top=[(560, 190), (520, 180), (440, 160), (360, 132), (280, 120), (200, 112), (120, 112), (80, 120), (45, 136)],
           bot=[(560, 230), (520, 245), (440, 262), (360, 258), (280, 250), (200, 232), (120, 195), (80, 175), (45, 146)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (42, 18, 100) if v < 0.3 + hd(u) else ((80, 8, 85) if v > 0.74 else (58, 20, 92)))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(56, 18, 95))
    t, bb = cr.prof[cr.x1]
    for r, pts in (((cr.x1, bb), [(1, 2), (2, 3)]), ((cr.x1 - 3, bb), [(0, 2), (-1, 3)])):
        barbel(cr, r, pts, C(70, 16, 80), sway=FL[f] * 0.5)
    rd = C(52, 38, 45); br = C(44, 16, 70)
    fins = cyp_fins(cr, f, (8, 6.5, 0.5), (0.5, 0.64, 5), (0.14, 0.24, 4), (0.84, 4.5), ((br, rd), (br, C(50, 16, 70)), (rd, rd), (rd, rd)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# nase 50x20 - nas_06 (held, facing left) on the grid: L/D ~4.8, a STRAIGHT back and belly, a short BLUNT overhanging snout;
# dark grey-blue back, bright silver flank; grey dorsal and tail, faintly orange pelvics and anal.
def nase(f):
    W, H = 50, 20
    cr = Creature(W, H)
    traced(cr, 7, 47, tail=480, snout=70, mid=173, yc=10, tilt=-18,
           top=[(480, 157), (460, 150), (400, 132), (320, 119), (240, 117), (160, 124), (100, 137), (70, 152)],
           bot=[(480, 189), (460, 197), (400, 207), (320, 205), (240, 202), (160, 192), (100, 175), (70, 160)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 10, 240) if v < 0.28 + hd(u) else (82, 3, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(70, 6, 240))
    g = C(46, 6, 240); o = C(64, 22, 55)
    fins = cyp_fins(cr, f, (7, 5.5, 0.55), (0.48, 0.62, 5), (0.14, 0.26, 3.5), (0.84, 4), ((g, C(52, 6, 240)), (g, C(52, 6, 240)), (o, o), (o, o)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# chub 50x22 - chu_07 (facing right) on the grid: L/D ~4.1, a round CYLINDER, a BIG BROAD blunt head; dark olive back, silver
# flank with a dark-edged SCALE NET; a black-grey tail, RED pelvics and anal.
def chub(f):
    W, H = 50, 22
    cr = Creature(W, H)
    traced(cr, 7, 47, tail=160, snout=550, mid=262, yc=11,
           top=[(160, 239), (200, 224), (280, 209), (360, 204), (440, 206), (500, 216), (540, 234), (550, 246)],
           bot=[(160, 284), (200, 292), (280, 299), (360, 296), (440, 289), (500, 279), (540, 264), (550, 254)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 10, 110) if v < 0.26 + hd(u) else ((88, 2, 90) if v > 0.78 else (76, 4, 90)))
    scale_net(cr, V, 0.04, 0.78, 0.3, 0.76)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 10, 90))
    dk = C(30, 6, 250); rd = C(54, 44, 40)
    fins = cyp_fins(cr, f, (7, 5.5, 0.4), (0.5, 0.62, 4.5), (0.14, 0.24, 4), (0.86, 4), ((dk, C(26, 6, 250)), (dk, C(36, 6, 250)), (rd, rd), (C(60, 30, 50), C(60, 30, 50))))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# dace 42x18 - dac_00 (facing right) on the grid: small, L/D ~4.1, a SMALL narrow head with a pointed snout; olive-grey back,
# silver flank and belly, pale yellowish-grey fins.
def dace(f):
    W, H = 42, 18
    cr = Creature(W, H)
    traced(cr, 6, 40, tail=120, snout=595, mid=200, yc=9,
           top=[(120, 185), (160, 170), (240, 155), (320, 145), (400, 140), (480, 142), (540, 155), (595, 186)],
           bot=[(120, 225), (160, 238), (240, 250), (320, 255), (400, 255), (480, 245), (540, 228), (595, 194)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (50, 8, 120) if v < 0.28 + hd(u) else (84, 3, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(76, 20, 90))
    p = C(68, 10, 90)
    fins = cyp_fins(cr, f, (6, 4.5, 0.5), (0.5, 0.62, 4), (0.14, 0.26, 3), (0.86, 3.5), ((p, C(64, 8, 90)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# asp 60x24 - asp_00 (facing right) on the grid: L/D ~4.2, a LONG, big POINTED head (the lower jaw jutting), the back gently
# arched; blue-grey back, bright silver flank; grey dorsal and tail, RED-ORANGE pelvics and anal (asp_00 / _01).
def asp(f):
    W, H = 60, 24
    cr = Creature(W, H)
    traced(cr, 8, 56, tail=110, snout=515, mid=211, yc=12, tilt=26,
           top=[(110, 192), (160, 180), (240, 167), (320, 164), (400, 172), (440, 182), (480, 202), (515, 240)],
           bot=[(110, 230), (160, 242), (240, 254), (320, 260), (400, 260), (440, 257), (480, 252), (515, 250)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (44, 10, 240) if v < 0.28 + hd(u) else (84, 3, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(72, 10, 90))
    g = C(48, 6, 240); rd = C(56, 50, 45)
    fins = cyp_fins(cr, f, (8, 6.5, 0.5), (0.5, 0.62, 5), (0.12, 0.26, 4.5), (0.82, 5), ((g, C(54, 20, 45)), (g, C(54, 6, 240)), (rd, rd), (rd, rd)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# ide 50x26 - ide_06 (facing right) on the grid: DEEP, L/D ~3.1, a short head, the back rising steeply behind it; golden-bronze
# back, gold-silver flank with a SCALE NET, pale belly; dark grey dorsal and tail, pink-red pelvics and anal.
def ide(f):
    W, H = 50, 26
    cr = Creature(W, H)
    traced(cr, 7, 47, tail=120, snout=590, mid=235, yc=13,
           top=[(120, 210), (160, 190), (240, 173), (320, 163), (400, 160), (480, 165), (540, 185), (590, 226)],
           bot=[(120, 257), (160, 280), (240, 300), (320, 310), (400, 310), (480, 295), (540, 275), (590, 238)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 22, 80) if v < 0.26 + hd(u) else ((84, 8, 85) if v > 0.76 else (66, 22, 85)))
    scale_net(cr, V, 0.04, 0.8, 0.28, 0.74)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(66, 24, 85))
    dk = C(36, 8, 60); rd = C(54, 32, 30)
    fins = cyp_fins(cr, f, (7, 6, 0.4), (0.48, 0.6, 5), (0.14, 0.26, 4), (0.86, 4), ((dk, C(42, 8, 60)), (dk, C(42, 8, 60)), (rd, rd), (rd, rd)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {
    'rr_barbel_swim_58x24_4f.png': (barbel_fish, 58, 24, 1),
    'rr_nase_swim_50x20_4f.png': (nase, 50, 20, 1),
    'rr_chub_swim_50x22_4f.png': (chub, 50, 22, 1),
    'rr_dace_swim_42x18_4f.png': (dace, 42, 18, 1),
    'rr_asp_swim_60x24_4f.png': (asp, 60, 24, 1),
    'rr_ide_swim_50x26_4f.png': (ide, 50, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
