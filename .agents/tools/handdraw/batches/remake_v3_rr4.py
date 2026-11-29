"""Remake v3, rocky river (rr) batch 4: Danube bottom fish and others - zingel (Zingel zingel), streber (Zingel streber),
schraetzer (Gymnocephalus schraetser), Danube roach (Rutilus virgo), river lamprey (Lampetra fluviatilis), sterlet (Acipenser
ruthenus).  Every body measured on a grid from a side-view photo (traced(), rr_common); colours and marks only from the photo.
Each its own BUILD: the zingel long with a flat head and two separate dorsals; the streber the slimmest, a thread-thin peduncle
and broad dark saddles; the schraetzer deep-fronted with a long pointed snout and one long spiny dorsal; the Danube roach deep
with a small head; the lamprey a finless eel-like rod; the sterlet a long snout, scute rows and a shark tail.  No mouths (rule
G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_rr4.
usage: python remake_v3_rr4.py  -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import body, at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_cs2 import long_upper_lobe
from remake_v3_rr2 import cyp_fins, scale_net
from rr_common import traced, hd


# zingel 52x14 - zin_07 (on a ruler, facing right, the head 62 px lower; the tail runs off the photo) on the grid: LONG, L/D ~6.5,
# a FLAT broad head, a long slim peduncle; yellow-brown MARBLED with dark brown blotches; two well SEPARATED dorsals.
def zingel(f):
    W, H = 52, 14
    cr = Creature(W, H)
    traced(cr, 7, 48, tail=-40, snout=580, mid=190, yc=7, tilt=62,
           top=[(-40, 183), (40, 180), (120, 170), (200, 160), (280, 165), (360, 175), (440, 190), (520, 215), (580, 248)],
           bot=[(-40, 197), (40, 205), (120, 210), (200, 215), (280, 225), (360, 235), (440, 240), (520, 250), (580, 254)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (58, 24, 85) if v < 0.7 + hd(u) else (80, 12, 85))
    rnd = random.Random(401); bl = []
    for k in range(14):
        x = at(cr, 0.04 + 0.064 * k); v = rnd.choice((0.1, 0.3, 0.5)); w = rnd.choice((2, 3))
        bl += [(x + dx, ypos(cr, x + dx, v) + dy) for dx in range(w) for dy in range(2)]
    V.mark([p for p in bl if p[0] <= cr.x1 - 2], fixed=C(30, 16, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(62, 20, 80))
    b = BEND[f]; m = C(56, 18, 80)
    fins = [fp.tail(cr, 6, 3.5, 'emarginate', bend=b), fp.spiny(cr, 0.6, 0.76, 3, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.3, 0.5, 3, 'rounded', lean=0.5, flut=FL[f] * 0.5), fp.edge(cr, 0.3, 0.46, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.82, 4, width=2, angle=60, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(60, 16, 80), spots=(C(34, 14, 70), 2, 2, 1), alpha=(222, 204))] * 5)
    return cr.render(paired(cr, fins, f, pelvic_u=0.74))


# streber 40x12 - str_00 (on a hand, facing right) on the grid: the SLIMMEST, L/D ~8.5, a THREAD-thin peduncle a third of the body,
# a flat pointed head; sandy-yellow with 4 broad sharp DARK SADDLE bands; two small dorsals.
def streber(f):
    W, H = 40, 12
    cr = Creature(W, H)
    traced(cr, 6, 37, tail=120, snout=497, mid=212, yc=6, tilt=10,
           top=[(120, 207), (200, 205), (280, 199), (360, 195), (440, 197), (497, 218)],
           bot=[(120, 217), (200, 222), (280, 232), (360, 237), (440, 239), (497, 225)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (66, 26, 80) if v < 0.7 + hd(u) else (82, 12, 80))
    sb = []
    for u0, u1 in ((0.06, 0.13), (0.3, 0.4), (0.52, 0.62), (0.74, 0.8)):
        for x in range(at(cr, u0), at(cr, u1) + 1): sb += [(x, y) for y in range(cr.prof[x][0], ypos(cr, x, 0.8) + 1)]
    V.mark(sb, fixed=C(26, 14, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(62, 20, 80))
    b = BEND[f]; m = C(62, 20, 80)
    fins = [fp.tail(cr, 5, 3, 'emarginate', bend=b), fp.spiny(cr, 0.62, 0.74, 2.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.46, 0.58, 2.5, 'rounded', lean=0.5, flut=FL[f] * 0.5), fp.edge(cr, 0.44, 0.56, 2, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.82, 3.5, width=2, angle=60, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(66, 20, 80), alpha=(222, 204))] * 5)
    return cr.render(paired(cr, fins, f, pelvic_u=0.76))


# schraetzer 44x18 - sch_11 (studio, facing left) on the grid: L/D ~3.9, deepest at the front third, a LONG POINTED snout; golden-
# yellow with 3 thin DARK lengthwise stripes; one long spiny dorsal with rows of dark dots, a yellow tail.
def schraetzer(f):
    W, H = 44, 18
    cr = Creature(W, H)
    traced(cr, 6, 39, tail=490, snout=65, mid=225, yc=9, tilt=30,
           top=[(490, 195), (440, 190), (360, 172), (280, 165), (200, 170), (140, 188), (100, 210), (65, 242)],
           bot=[(490, 220), (440, 232), (360, 255), (280, 270), (200, 275), (140, 265), (100, 255), (65, 248)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (64, 36, 88) if v < 0.72 + hd(u) else (84, 14, 90))
    for v in (0.2, 0.38, 0.56):
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.04), at(cr, 0.86))], fixed=C(34, 20, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(66, 30, 85))
    b = BEND[f]; m = C(70, 34, 88)
    fins = [fp.tail(cr, 5, 4.5, 'emarginate', bend=b), fp.spiny(cr, 0.24, 0.72, 4, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.12, 0.24, 3, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.76, 4, width=2, angle=50, flut=FL[f])]
    fx(fins, dict(col=m, tip=C(72, 36, 88), alpha=(222, 204)), dict(col=m, tip=C(72, 30, 88), spots=(C(30, 16, 70), 2, 2, 1), alpha=(222, 204)),
       dict(col=m, tip=m, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# Danube roach 48x22 - rvi_06 (facing left) on the grid: L/D ~4.3, the back arched, a SMALL head with a blunt snout; dark green-
# olive back, silver flank with dark-edged scale rows, white belly; RED-ORANGE pelvics and anal, grey-dark dorsal and tail.
def danube_roach(f):
    W, H = 48, 22
    cr = Creature(W, H)
    traced(cr, 7, 45, tail=525, snout=22, mid=228, yc=11,
           top=[(525, 210), (480, 200), (400, 180), (320, 168), (240, 165), (160, 170), (100, 180), (60, 198), (22, 228)],
           bot=[(525, 245), (480, 255), (400, 270), (320, 280), (240, 282), (160, 275), (100, 265), (60, 250), (22, 236)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 14, 140) if v < 0.26 + hd(u) else ((90, 2, 90) if v > 0.78 else (78, 4, 120)))
    scale_net(cr, V, 0.04, 0.82, 0.28, 0.76)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(76, 20, 85))
    g = C(40, 8, 230); rd = C(56, 52, 45)
    fins = cyp_fins(cr, f, (7, 5.5, 0.5), (0.48, 0.6, 5), (0.14, 0.24, 4), (0.86, 4), ((g, C(36, 8, 230)), (g, C(46, 8, 230)), (rd, rd), (rd, C(64, 30, 60))))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# river lamprey 58x12 - lam_04 (laid on a board, facing left) on the grid: an eel-like ROD, L/D ~18, no paired fins, two low
# dorsals running into the tail; blue-grey back, bright silver flank and belly; 7 gill pores behind the eye.
def river_lamprey(f):
    W, H = 58, 12
    cr = Creature(W, H)
    # lam_04 on the grid gives L/D ~18 - 2 px deep at this length, a stick; drawn 4.4 px deep (the fs brook lamprey's depth)
    outline(cr, 5, 55, top=[(0, 4.6), (0.1, 4.0), (0.5, 3.6), (0.85, 3.6), (0.95, 4.0), (1, 5.0)],
            bot=[(0, 7.0), (0.1, 7.8), (0.5, 8.2), (0.85, 8.0), (0.95, 7.4), (1, 6.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.34)
    V.fill(lambda x, y, u, v: (40, 10, 250) if v < 0.34 else (84, 3, 240))                       # 4 px deep: no hd() widening, it ran into the pores
    xg = at(cr, 0.84)
    V.mark([(xg - 2 * k, ypos(cr, xg - 2 * k, 0.6)) for k in range(7)], fixed=C(40, 6, 250))
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.3, C(70, 10, 240))
    b = BEND[f]; mem = C(50, 8, 250)
    fins = [fp.tail(cr, 4, 2.5, 'pointed', bend=b * 0.4),
            fp.edge(cr, 0.04, 0.2, 2, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.26, 0.4, 1.6, 'low', lean=0.3, flut=FL[f] * 0.5)]
    fx(fins, *[dict(col=mem, tip=C(56, 8, 250), rays='none')] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


# sterlet 64x18 - ste_00 (underwater, facing left, the head 70 px lower) on the grid: L/D ~7, a LONG NARROW pointed snout (a fifth
# of the length), the back sloping straight to a slim peduncle and a SHARK tail; grey-brown back, a row of pale DORSAL SCUTES and
# a pale lateral scute line, yellowish-white belly; 4 fringed barbels under the snout.
def sterlet(f):
    W, H = 64, 18
    cr = Creature(W, H)
    traced(cr, 9, 60, tail=520, snout=55, mid=190, yc=8, tilt=82,
           top=[(520, 182), (460, 185), (400, 190), (320, 200), (240, 215), (180, 230), (140, 245), (100, 262), (55, 274)],
           bot=[(520, 200), (460, 225), (400, 245), (320, 265), (240, 285), (180, 295), (140, 290), (100, 282), (55, 280)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (50, 12, 80) if v < 0.56 + hd(u) else (84, 14, 90))
    V.mark([(x, cr.prof[x][0]) for x in range(at(cr, 0.08), at(cr, 0.78), 3)], fixed=C(84, 10, 85))
    V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.04), at(cr, 0.76), 3)], fixed=C(80, 10, 85))
    V.apply(); finish(cr)
    eye_at(cr, 0.8, 0.34, C(70, 10, 85))
    t, bb = cr.prof[at(cr, 0.92)]
    for k in range(2):
        x = at(cr, 0.9) + 2 * k; barbel(cr, (x, cr.prof[x][1]), [(0, 2)], C(86, 10, 85), alpha=220, sway=FL[f] * 0.3)
    b = BEND[f]; m = C(56, 10, 80)
    tl = long_upper_lobe(fp.tail(cr, 8, 4.5, 'forked', bend=b * 0.6, fork=0.4), 4)
    fins = [tl, fp.edge(cr, 0.06, 0.16, 3.5, 'falcate', lean=0.6, flut=FL[f]), fp.edge(cr, 0.06, 0.14, 3, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.32, 3.5, width=2, angle=50, flut=FL[f]), fp.blade(cr, 0.7, 5, width=2, angle=46, flut=-FL[f])]
    fx(fins, *[dict(col=m, tip=C(64, 10, 80), alpha=(222, 204))] * 5)
    return cr.render(fins)


SPECIES = {
    'rr_zingel_swim_52x14_4f.png': (zingel, 52, 14, 1),
    'rr_streber_swim_40x12_4f.png': (streber, 40, 12, 1),
    'rr_schraetzer_swim_44x18_4f.png': (schraetzer, 44, 18, 1),
    'rr_danube_roach_swim_48x22_4f.png': (danube_roach, 48, 22, 1),
    'rr_river_lamprey_swim_58x12_4f.png': (river_lamprey, 58, 12, 1),
    'rr_sterlet_swim_64x18_4f.png': (sterlet, 64, 18, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
