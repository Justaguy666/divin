"""Remake v3, rocky river (rr) batch 3: the small fish - Eurasian minnow (Phoxinus phoxinus), gudgeon (Gobio gobio), bleak
(Alburnus alburnus), Mediterranean barbel (Barbus meridionalis), souffia (Telestes souffia), golden spined loach (Sabanejewia
balcanica).  Every body measured on a grid from a side-view photo (traced(), rr_common); colours and marks only from the photo.
Each its own BUILD: the minnow a small cigar; the gudgeon long and low, flat-bellied, one barbel; the bleak thin with an
UPTURNED snout; the Mediterranean barbel slim and flat-bellied with 2 barbels; the souffia trim with a dark flank band; the
loach a slim tube.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_rr3.
usage: python remake_v3_rr3.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_rr2 import cyp_fins
from rr_common import traced, hd


# Eurasian minnow 34x14 - min_11 (facing right) on the grid for the body, L/D ~4.9; colours from min_01 (a male in colour): olive-
# gold back and flank crossed by DARK BARS, a green-blue sheen low on the flank, a RED belly edge, pale fins.
def eurasian_minnow(f):
    W, H = 34, 14
    cr = Creature(W, H)
    traced(cr, 5, 31, tail=165, snout=548, mid=218, yc=7,
           top=[(165, 207), (200, 203), (280, 192), (360, 183), (440, 180), (500, 190), (548, 216)],
           bot=[(165, 225), (200, 230), (280, 240), (360, 252), (440, 258), (500, 245), (548, 222)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (42, 20, 100) if v < 0.3 + hd(u) else ((50, 46, 32) if v > 0.82 and u > 0.3 else ((56, 16, 180) if v > 0.6 else (60, 28, 95))))
    for u in (0.06, 0.16, 0.26, 0.36, 0.46, 0.56, 0.66):
        x = at(cr, u); V.mark([(x, y) for y in range(ypos(cr, x, 0.12), ypos(cr, x, 0.62) + 1)], fixed=C(28, 14, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(60, 20, 90))
    p = C(66, 14, 90)
    fins = cyp_fins(cr, f, (5, 3.5, 0.3), (0.42, 0.54, 3), (0.14, 0.26, 2.5), (0.84, 3), ((p, C(60, 14, 90)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.48))


# gudgeon 40x14 - gud_11 (facing right, studio) on the grid: LONG and LOW, L/D ~6, the belly FLAT, a long head, one barbel at the
# corner of the mouth; sandy-brown back with fine dark mottling, a ROW of 7 large dark blotches along the middle, a pale belly,
# dark-spotted fins.
def gudgeon(f):
    W, H = 40, 14
    cr = Creature(W, H)
    traced(cr, 6, 36, tail=120, snout=585, mid=225, yc=7, tilt=-20,
           top=[(120, 216), (160, 211), (240, 196), (320, 183), (400, 175), (480, 175), (540, 185), (585, 200)],
           bot=[(120, 235), (160, 241), (240, 248), (320, 251), (400, 248), (480, 240), (540, 225), (585, 206)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (60, 18, 80) if v < 0.62 + hd(u) else (84, 6, 80))
    V.mark(dots(cr, 0.1, 0.86, 0.12, 0.4, 3, 2, jit=1, seed=301), dk=-2)
    bl = []
    for k in range(7):
        x = at(cr, 0.04 + 0.12 * k); y = ypos(cr, x, 0.52)
        bl += [(x + dx, y + dy) for dx in range(2) for dy in range(2)]
    V.mark(bl, fixed=C(28, 8, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(64, 14, 80))
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1 - 1, bb), [(1, 1), (2, 2)], C(70, 12, 80), sway=FL[f] * 0.5)
    p = C(70, 10, 80)
    fins = cyp_fins(cr, f, (5, 4, 0.5), (0.5, 0.62, 3.5), (0.16, 0.26, 2.5), (0.84, 3.5), ((p, C(56, 10, 80)),) * 4)
    for fn in fins: fn['fx']['spots'] = (C(40, 8, 70), 2, 2, 1)
    return cr.render(paired(cr, fins, f, pelvic_u=0.52))


# bleak 42x14 - ble_04 (facing right) on the grid: SLIM, L/D ~5, the belly keeled, a small head with an UPTURNED snout; blue-
# green back, bright silver flank and belly, grey fins (ble_01 / _06).
def bleak(f):
    W, H = 42, 14
    cr = Creature(W, H)
    traced(cr, 7, 38, tail=250, snout=565, mid=264, yc=7, tilt=-12,
           top=[(250, 252), (300, 247), (380, 237), (460, 229), (520, 232), (565, 254)],
           bot=[(250, 277), (300, 285), (380, 292), (460, 292), (520, 279), (565, 260)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (44, 10, 200) if v < 0.24 + hd(u) else (84, 2, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(72, 8, 230))
    g = C(60, 4, 230)
    fins = cyp_fins(cr, f, (6, 4, 0.55), (0.4, 0.5, 3), (0.12, 0.34, 3), (0.84, 3.5), ((g, C(54, 4, 230)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# Mediterranean barbel 42x16 - mba_05 (studio, facing left) on the grid: SLIM, L/D ~5.5, the back slightly arched, the belly
# almost straight, a pointed head with 2 short barbels; olive-bronze peppered with small DARK SPECKLES, a pale belly, clear fins.
def mediterranean_barbel(f):
    W, H = 42, 16
    cr = Creature(W, H)
    traced(cr, 6, 38, tail=490, snout=28, mid=138, yc=8,
           top=[(490, 122), (440, 118), (360, 108), (280, 100), (200, 98), (120, 102), (60, 112), (28, 128)],
           bot=[(490, 150), (440, 158), (360, 168), (280, 178), (200, 182), (120, 178), (60, 160), (28, 136)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (56, 16, 90) if v < 0.66 + hd(u) else (82, 6, 85))
    V.mark(dots(cr, 0.04, 0.9, 0.08, 0.66, 2, 2, jit=1, seed=303), fixed=C(30, 10, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(66, 12, 85))
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1, bb), [(1, 1), (2, 2)], C(70, 12, 80), sway=FL[f] * 0.5)
    p = C(72, 8, 85)
    fins = cyp_fins(cr, f, (6, 4.5, 0.5), (0.5, 0.62, 3.5), (0.14, 0.24, 3), (0.84, 3.5), ((p, C(66, 8, 85)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# souffia 38x16 - sou_00 (studio, facing right) on the grid: trim, L/D ~4.8; grey-olive back, a DARK band along the flank with an
# ORANGE line just above it, silver belly; ORANGE bases on the pectoral, pelvic and anal fins, grey-blue fins otherwise.
def souffia(f):
    W, H = 38, 16
    cr = Creature(W, H)
    traced(cr, 6, 34, tail=120, snout=595, mid=267, yc=8, tilt=-40,
           top=[(120, 251), (160, 238), (240, 218), (320, 200), (400, 193), (480, 193), (540, 203), (595, 222)],
           bot=[(120, 283), (160, 288), (240, 295), (320, 298), (400, 293), (480, 283), (540, 253), (595, 228)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (50, 10, 100) if v < 0.3 + hd(u) else ((60, 8, 290) if v < 0.56 else (82, 4, 80)))
    V.mark([(x, ypos(cr, x, 0.34)) for x in range(at(cr, 0.04), at(cr, 0.84)) if x % 2], fixed=C(62, 32, 65))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(64, 30, 65))
    g = C(52, 10, 250); o = C(62, 44, 60)
    fins = cyp_fins(cr, f, (6, 5, 0.5), (0.48, 0.6, 4), (0.14, 0.26, 3), (0.84, 3.5), ((g, C(46, 10, 250)), (g, C(46, 10, 250)), (o, g), (o, o)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# golden spined loach 38x12 - sab_03 (held, facing right, tail down 62 px) on the grid: a SLIM tube, L/D ~6.2, a small head;
# golden-yellow covered with a NET of dark brown blotches, a row of larger blotches low on the flank; small rounded fins, a
# rounded tail with dark bars.
def golden_spined_loach(f):
    W, H = 38, 12
    cr = Creature(W, H)
    # sab_03 is bent (held, the tail hanging): its depth along the body is measured, L/D ~6.2, but the axis is drawn STRAIGHT -
    # a spined loach is an even tube (Khoi 28 Nov: the first trace came out curved from the photo)
    from shapes import outline
    outline(cr, 6, 35, top=[(0, 4.4), (0.15, 3.8), (0.4, 3.4), (0.65, 3.4), (0.85, 3.8), (0.95, 4.4), (1, 5.4)],
            bot=[(0, 7.6), (0.15, 8.2), (0.4, 8.6), (0.65, 8.6), (0.85, 8.2), (0.95, 7.6), (1, 6.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (64, 34, 85) if v < 0.7 + hd(u) else (84, 14, 90))
    rnd = random.Random(306); bl = []
    for k in range(16):
        x = at(cr, 0.02 + 0.058 * k); v = rnd.choice((0.15, 0.35)); bl += [(x, ypos(cr, x, v)), (x + 1, ypos(cr, x + 1, v))]
    for k in range(9):
        x = at(cr, 0.04 + 0.1 * k); y = ypos(cr, x, 0.6); bl += [(x + dx, y + dy) for dx in range(2) for dy in range(2)]
    V.mark([p for p in bl if p[0] <= cr.x1 - 2], fixed=C(30, 20, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(60, 30, 80))
    b = BEND[f]; p = C(70, 24, 85)
    fins = [fp.tail(cr, 4, 3.2, 'rounded', bend=b), fp.edge(cr, 0.44, 0.56, 3, 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.16, 0.26, 2, 'rounded', up=False, lean=0.4, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 2.5, width=2, angle=50, flut=FL[f])]
    fx(fins, *[dict(col=p, tip=C(64, 24, 85), spots=(C(36, 20, 60), 2, 2, 1), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.46))


SPECIES = {
    'rr_eurasian_minnow_swim_34x14_4f.png': (eurasian_minnow, 34, 14, 1),
    'rr_gudgeon_swim_40x14_4f.png': (gudgeon, 40, 14, 1),
    'rr_bleak_swim_42x14_4f.png': (bleak, 42, 14, 1),
    'rr_mediterranean_barbel_swim_42x16_4f.png': (mediterranean_barbel, 42, 16, 1),
    'rr_souffia_swim_38x16_4f.png': (souffia, 38, 16, 1),
    'rr_golden_spined_loach_swim_38x12_4f.png': (golden_spined_loach, 38, 12, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
