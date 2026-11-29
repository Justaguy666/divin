"""Remake v3, rocky river (rr) batch 1: salmonids of European rocky rivers - brown trout (Salmo trutta), marble trout
(S. marmoratus), softmouth trout (Salmo obtusirostris), Atlantic salmon (Salmo salar), European grayling (Thymallus
thymallus), huchen (Hucho hucho, showpiece).  Every body measured on a grid from a side-view photo (traced(), rr_common);
colours and marks only from the photo.  Each its own BUILD: the brown trout DEEPER with a big head; the marble trout long and
low with a broad flat head; the softmouth SMALL-headed with a blunt snout; the salmon sleek with a slim peduncle and a forked
tail; the grayling a small head and a tall SAIL dorsal; the huchen the longest, pike-like cylinder.  No mouths (rule G).
Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_rr1.
usage: python remake_v3_rr1.py  -> sheets in hd_paths.OUT"""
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
from finkit import adipose
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_ac1 import grayling_sail
from rr_common import traced, hd


def salmo_fins(cr, f, tail, dors, anal, pect, col, tip, kind='truncate', fork=None):
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], kind, bend=b, fork=fork),
            fp.edge(cr, dors[0], dors[1], dors[2], 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, anal[0], anal[1], anal[2], 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, pect[0], pect[1], width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=col, tip=tip, alpha=(222, 204))] * 4)
    return fins


# brown trout 52x22 - bro_09 (river fish, facing left) on the grid: L/D ~3.9, deepest mid-body, a big head, a deep peduncle;
# golden-brown back, a yellow-ORANGE belly, DENSE black spots over back and flank (no red spots in the photo).
def brown_trout(f):
    W, H = 52, 22
    cr = Creature(W, H)
    traced(cr, 7, 47, tail=440, snout=120, mid=245, yc=11,
           top=[(440, 235), (400, 215), (360, 207), (280, 203), (200, 210), (160, 222), (120, 240)],
           bot=[(440, 270), (400, 282), (360, 285), (280, 282), (200, 278), (160, 270), (120, 248)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (40, 26, 75) if v < 0.35 + hd(u) else ((70, 46, 70) if v > 0.72 else (56, 36, 78)))
    V.mark(dots(cr, 0.06, 0.9, 0.08, 0.7, 2, 2, jit=1, seed=101), fixed=C(16, 12, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(56, 30, 78))
    fins = salmo_fins(cr, f, (6, 5.5), (0.46, 0.62, 4.5), (0.12, 0.26, 3.5), (0.82, 4), C(48, 28, 75), C(58, 34, 75))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.19), C(48, 28, 75), h=1))
    return cr.render(paired(cr, fins, f))


# marble trout 58x20 - mar_02 (facing left) on the grid: LONG and LOW, L/D ~5.3, the back almost flat, a long broad head;
# grey-olive with a dark MARBLED (vermiculated) pattern over back and flank, a pale belly, no red.
def marble_trout(f):
    W, H = 58, 20
    cr = Creature(W, H)
    traced(cr, 8, 52, tail=500, snout=42, mid=128, yc=10,
           top=[(500, 108), (460, 103), (400, 95), (320, 88), (240, 85), (160, 88), (120, 95), (80, 105), (42, 126)],
           bot=[(500, 142), (460, 148), (400, 160), (320, 172), (240, 172), (160, 170), (120, 166), (80, 158), (42, 132)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (56, 8, 100) if v < 0.66 + hd(u) else (82, 3, 100))
    rnd = random.Random(7); mb = []
    for k in range(22):                                                                             # short wavy worm lines
        x = at(cr, 0.04 + 0.042 * k); v = rnd.choice((0.12, 0.28, 0.44, 0.58)); dy = rnd.choice((-1, 1))
        mb += [(x, ypos(cr, x, v)), (x + 1, ypos(cr, x + 1, v) + dy), (x + 2, ypos(cr, x + 2, v) + dy)]
    V.mark([p for p in mb if p[0] <= cr.x1 - 2], fixed=C(30, 10, 95))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(56, 8, 100))
    fins = salmo_fins(cr, f, (7, 5.5), (0.48, 0.62, 4), (0.12, 0.25, 3.5), (0.84, 4), C(46, 8, 320), C(54, 6, 320))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(46, 8, 100), h=1))
    return cr.render(paired(cr, fins, f))


# softmouth trout 46x18 - sof_01 (head and front half on the grid, the photo cuts the tail) / sof_00: a SMALL head with a BLUNT,
# short snout - the 'soft mouth'; L/D ~4.6; olive-gold, small black spots and a few RED spots (both in sof_00 / _01).
def softmouth_trout(f):
    W, H = 46, 18
    cr = Creature(W, H)
    outline(cr, 7, 41, top=[(0, 7.6), (0.15, 6.8), (0.35, 5.6), (0.55, 5.2), (0.75, 5.6), (0.86, 6.2), (0.94, 7.0), (1, 8.4)],
            bot=[(0, 10.4), (0.15, 11.2), (0.35, 12.4), (0.55, 12.6), (0.75, 12.2), (0.86, 11.6), (0.94, 10.8), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (44, 24, 105) if v < 0.35 + hd(u) else ((76, 22, 92) if v > 0.72 else (60, 30, 98)))
    V.mark(dots(cr, 0.1, 0.84, 0.1, 0.55, 3, 2, jit=1, seed=103), fixed=C(18, 10, 90))
    V.mark(dots(cr, 0.12, 0.7, 0.48, 0.66, 5, 3, jit=1, seed=104), fixed=C(50, 50, 35))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(60, 30, 98))
    fins = salmo_fins(cr, f, (5, 4.5), (0.46, 0.6, 4), (0.12, 0.25, 3), (0.8, 3.5), C(50, 28, 95), C(58, 30, 90))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(50, 28, 95), h=1))
    return cr.render(paired(cr, fins, f))


# Atlantic salmon 62x20 - sal_01 (underwater, facing right) on the grid: SLEEK, L/D ~5.7, a slim peduncle, a small pointed head;
# olive-brown back, bright SILVER flank and belly, scattered black spots above the middle; grey-brown fins, a forked tail.
def atlantic_salmon(f):
    W, H = 62, 20
    cr = Creature(W, H)
    traced(cr, 8, 56, tail=120, snout=550, mid=300, yc=10,
           top=[(120, 290), (160, 284), (240, 272), (320, 263), (400, 262), (440, 265), (480, 272), (520, 283), (550, 298)],
           bot=[(120, 318), (160, 324), (240, 334), (320, 338), (400, 338), (440, 336), (480, 330), (520, 318), (550, 304)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (48, 14, 115) if v < 0.3 + hd(u) else (84, 3, 220))
    V.mark(dots(cr, 0.3, 0.92, 0.12, 0.42, 4, 3, jit=1, seed=105), fixed=C(18, 8, 100))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.4, C(60, 10, 110))
    fins = salmo_fins(cr, f, (8, 6), (0.46, 0.6, 4), (0.12, 0.24, 3.5), (0.84, 4), C(50, 8, 110), C(58, 8, 110), 'forked', 0.3)
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(48, 14, 115), h=1))
    return cr.render(paired(cr, fins, f))


# European grayling 56x24 - gra_10 (mirrored, facing right) on the grid: L/D ~4.7, a SMALL pointed head, the back rising behind
# it; blue-grey back, silver-brown flank with fine dark LENGTHWISE lines, a few dark spots behind the gill; the tall SAIL dorsal
# blue-violet with rows of red spots and a red edge, a red-orange tail and pelvics (gra_02).
def european_grayling(f):
    W, H = 56, 24
    cr = Creature(W, H)
    traced(cr, 8, 50, tail=70, snout=585, mid=125, yc=14,
           top=[(70, 112), (100, 102), (160, 77), (220, 58), (300, 54), (380, 54), (440, 57), (500, 72), (540, 92), (585, 120)],
           bot=[(70, 137), (100, 142), (160, 147), (220, 152), (300, 157), (380, 162), (440, 162), (500, 157), (540, 150), (585, 126)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (48, 10, 250) if v < 0.25 + hd(u) else ((84, 4, 70) if v > 0.75 else (66, 8, 70)))
    for v in (0.36, 0.5, 0.64):
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.06), at(cr, 0.84))], dk=-2)
    V.mark(dots(cr, 0.68, 0.84, 0.3, 0.6, 4, 3, jit=1, seed=106), fixed=C(20, 6, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.36, C(60, 8, 70))
    b = BEND[f]; rd = C(52, 46, 38)
    fins = [fp.tail(cr, 7, 5.5, 'forked', bend=b, fork=0.4), fp.edge(cr, 0.1, 0.24, 3.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.84, 4, width=2, angle=45, flut=FL[f])]
    fx(fins, dict(col=rd, tip=C(56, 46, 40), alpha=(222, 204)), dict(col=C(56, 30, 45), tip=rd, alpha=(222, 204)),
       dict(col=C(60, 14, 60), tip=C(66, 14, 60), alpha=(222, 204)))
    fins.append(grayling_sail(cr, f, 0.4, 0.74, 6.5, C(40, 28, 300), C(52, 46, 38), (C(52, 46, 38), 2, 2, 1)))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(48, 10, 250), h=1))
    return cr.render(paired(cr, fins, f))


# huchen 72x22 - huc_11 / _03 / _10 (no level side photo: the tank fish huc_11 measured along its slanted axis): the LONGEST and
# most CYLINDRICAL salmonid, L/D ~6.2, a long FLAT pike-like head; copper-brown back fading to a pale belly, small black spots.
def huchen(f):
    W, H = 72, 22
    cr = Creature(W, H)
    outline(cr, 8, 66, top=[(0, 9.4), (0.1, 8.4), (0.3, 6.6), (0.5, 6.0), (0.7, 6.2), (0.85, 7.0), (0.95, 8.4), (1, 10.2)],
            bot=[(0, 12.8), (0.1, 13.8), (0.3, 15.4), (0.5, 16.0), (0.7, 15.6), (0.85, 14.6), (0.95, 13.0), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (40, 24, 55) if v < 0.4 + hd(u) else ((82, 8, 70) if v > 0.74 else (58, 24, 62)))
    V.mark(dots(cr, 0.08, 0.92, 0.1, 0.6, 4, 3, jit=1, seed=107), fixed=C(16, 10, 50))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.36, C(60, 20, 62))
    fins = salmo_fins(cr, f, (8, 6), (0.48, 0.6, 4), (0.12, 0.24, 3.5), (0.84, 5), C(46, 22, 50), C(56, 24, 50))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(46, 22, 50), h=1))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'rr_brown_trout_swim_52x22_4f.png': (brown_trout, 52, 22, 1),
    'rr_marble_trout_swim_58x20_4f.png': (marble_trout, 58, 20, 1),
    'rr_softmouth_trout_swim_46x18_4f.png': (softmouth_trout, 46, 18, 1),
    'rr_atlantic_salmon_swim_62x20_4f.png': (atlantic_salmon, 62, 20, 1),
    'rr_european_grayling_swim_56x24_4f.png': (european_grayling, 56, 24, 1),
    'rr_huchen_swim_72x22_4f.png': (huchen, 72, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
