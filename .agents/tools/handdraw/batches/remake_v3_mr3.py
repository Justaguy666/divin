"""Remake v3, muddy river (mr) batch 3: the Yangtze - Chinese sturgeon (Acipenser sinensis, showpiece), Chinese sucker
(Myxocyprinus asiaticus, the banded juvenile), grass carp (Ctenopharyngodon idella), silver carp (Hypophthalmichthys molitrix),
bighead carp (H. nobilis), yellow catfish (Tachysurus fulvidraco).  Bodies measured on a grid from photos (rr_common.traced),
back colour over the head (hd), colours from the photos.  Own builds: the sturgeon long with a pointed snout, scute rows and a shark
tail; the sucker a DEEP triangle under a towering SAIL dorsal; the grass carp a long cylinder with a broad flat head; the silver carp
a keeled silver body with the eye set LOW; the bighead a bigger head and dark blotches; the yellow catfish small, yellow and
saddled, a tall dorsal spine.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_mr3.
usage: python remake_v3_mr3.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_cs2 import long_upper_lobe
from remake_v3_rr2 import cyp_fins, scale_net
from rr_common import traced, hd
from mr_common import cat_fins, barbels, scale_arcs


# Chinese sturgeon 72x20 - cst_00 (aquarium, facing left, the snout 58 px lower) on the grid: LONG, L/D ~7, a pointed snout (shorter
# and broader than the sterlet's), a row of pale DORSAL SCUTES and a lateral row, the back sloping to a slim peduncle and a SHARK
# tail; dark grey-brown above, white below; a pair of barbels under the snout.
def chinese_sturgeon(f):
    W, H = 72, 20
    cr = Creature(W, H)
    traced(cr, 9, 66, tail=560, snout=95, mid=222, yc=9, tilt=66,
           top=[(560, 205), (480, 200), (400, 200), (320, 205), (240, 228), (160, 255), (95, 278)],
           bot=[(560, 240), (480, 245), (400, 260), (320, 270), (240, 288), (160, 292), (95, 282)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (34, 8, 70) if v < 0.36 + hd(u) else ((88, 4, 80) if v > 0.7 else (50, 8, 70)))
    V.mark([(x, cr.prof[x][0]) for x in range(at(cr, 0.1), at(cr, 0.8), 4)], fixed=C(76, 8, 80))
    V.mark([(x, ypos(cr, x, 0.52)) for x in range(at(cr, 0.06), at(cr, 0.78), 4)], fixed=C(74, 8, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.82, 0.34, C(66, 8, 75))
    for k in range(2):
        x = at(cr, 0.92) + 2 * k; barbel(cr, (x, cr.prof[x][1]), [(0, 2)], C(84, 6, 80), alpha=220, sway=FL[f] * 0.3)
    b = BEND[f]; m = C(42, 8, 70)
    tl = long_upper_lobe(fp.tail(cr, 9, 5, 'forked', bend=b * 0.6, fork=0.4), 4)
    fins = [tl, fp.edge(cr, 0.06, 0.16, 4, 'falcate', lean=0.6, flut=FL[f]), fp.edge(cr, 0.06, 0.14, 3, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.34, 4, width=2, angle=50, flut=FL[f]), fp.blade(cr, 0.74, 6, width=2, angle=46, flut=-FL[f])]
    fx(fins, *[dict(col=m, tip=C(50, 8, 70), alpha=(222, 204))] * 5)
    return cr.render(fins)


# Chinese sucker 44x32 - myx_11 / _00 / _05 (the banded juvenile; facing left) on the grid: a DEEP TRIANGLE, L/D ~2.3, the back
# rising steeply to a towering SAIL dorsal, a small head with a down-turned snout; dark brown-black with two pale ORANGE-TAN bands
# (behind the head and mid-body) and a pale band before the tail.
def chinese_sucker(f):
    W, H = 44, 32
    cr = Creature(W, H)
    traced(cr, 7, 40, tail=540, snout=120, mid=275, yc=19, tilt=30,
           top=[(540, 247), (500, 232), (440, 192), (380, 152), (320, 162), (240, 197), (160, 247), (120, 312)],
           bot=[(540, 272), (500, 282), (440, 307), (380, 322), (320, 332), (240, 337), (160, 337), (120, 318)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (20, 8, 50))
    for u0, u1 in ((0.04, 0.09), (0.42, 0.5), (0.76, 0.82)):
        V.mark([(x, y) for x in range(at(cr, u0), at(cr, u1) + 1) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], fixed=C(58, 30, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.5, C(50, 20, 60))
    b = BEND[f]; d = C(22, 8, 50)
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.5), fp.edge(cr, 0.3, 0.62, 10, 'sail', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.22, 3.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.8, 5, width=2, angle=50, flut=FL[f])]
    fx(fins, dict(col=d, tip=C(30, 10, 50), alpha=(222, 204)), dict(col=d, tip=C(28, 10, 50), alpha=(222, 204)),
       dict(col=d, tip=d, alpha=(222, 204)), dict(col=d, tip=d, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# grass carp 56x20 - gra_03 straightened (shape and colour), gra_10: a long CYLINDER, L/D ~4.4, a broad blunt head, the eye at mid-depth;
# grey-olive back and head, a pale gold-silver flank with a STRONG net of dark-edged scales, a white belly; grey fins.
def grass_carp(f):
    W, H = 56, 20
    cr = Creature(W, H)
    outline(cr, 7, 52, top=[(0, 9), (0.18, 7), (0.29, 6.5), (0.51, 6), (0.73, 6.5), (0.84, 7.5), (0.96, 9), (1, 10.4)],
            bot=[(0, 13), (0.18, 15), (0.4, 16.5), (0.62, 16.5), (0.84, 15), (0.96, 12.5), (1, 11)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (44, 12, 115) if (v < 0.26 + hd(u, 0.5)) else ((88, 4, 90) if v > 0.8 else (72, 14, 95)))
    V.mark(scale_arcs(cr, 0.03, 0.8, 0.1, 0.86), fixed=C(38, 10, 110))
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.5, C(64, 10, 110))
    g = C(50, 8, 200)
    fins = cyp_fins(cr, f, (8, 6, 0.45), (0.5, 0.62, 4.5), (0.14, 0.24, 3.5), (0.86, 4), ((g, C(56, 8, 200)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# silver carp 52x22 - sil_07 straightened: L/D ~4.1, the belly round (keeled), a big head with the EYE set LOW, near the mouth line;
# a narrow grey back, bright SILVER all over, white belly; grey fins.
def silver_carp(f):
    W, H = 52, 22
    cr = Creature(W, H)
    outline(cr, 7, 48, top=[(0, 8.5), (0.2, 7.5), (0.44, 6.5), (0.68, 6.5), (0.8, 7), (0.93, 8.5), (1, 10)],
            bot=[(0, 12), (0.2, 14.5), (0.44, 16.5), (0.68, 16), (0.8, 15), (0.93, 13), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (52, 8, 220) if v < 0.16 + hd(u, 0.2) else ((92, 2, 90) if v > 0.72 else (84, 3, 240)))
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.66, C(72, 4, 240))
    g = C(62, 4, 240)
    fins = cyp_fins(cr, f, (7, 6, 0.5), (0.48, 0.6, 4.5), (0.12, 0.26, 3.5), (0.82, 4.5), ((g, C(66, 4, 240)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# bighead carp 56x24 - big_08 measured (shape), big_02 (colour): DEEPER than the silver carp, L/D ~3.7, the HEAD a third of the body,
# the eye LOW; grey-olive covered by dense irregular DARK BLOTCHES over the upper three quarters, a pale belly; dark grey fins.
def bighead_carp(f):
    W, H = 56, 24
    cr = Creature(W, H)
    outline(cr, 7, 52, top=[(0, 9), (0.06, 9), (0.27, 7.1), (0.48, 6.7), (0.69, 7.1), (0.84, 8.1), (0.94, 10), (1, 12.2)],
            bot=[(0, 15), (0.06, 16.1), (0.27, 18), (0.48, 18.9), (0.69, 18.9), (0.84, 17), (0.94, 15.1), (1, 13.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 10, 100) if v < 0.2 + hd(u, 0.3) else ((80, 4, 80) if v > 0.82 else (60, 10, 95)))
    rnd = random.Random(302); bl = []
    for x in range(cr.x0, at(cr, 0.92)):
        t, b = cr.prof[x]
        for y in range(t + 1, b):
            v = (y - t) / max(1, b - t)
            if v < 0.76 and rnd.random() < 0.28: bl.append((x, y))
    V.mark(bl, fixed=C(24, 8, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.6, C(64, 8, 90))
    d = C(36, 6, 240)
    fins = cyp_fins(cr, f, (8, 6.5, 0.5), (0.5, 0.62, 5), (0.12, 0.24, 4), (0.66, 5), ((d, C(42, 6, 240)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.46))


# yellow catfish 40x16 - yel_10 (studio, facing right) on the grid: small, L/D ~4.5, a flat head, a TALL dorsal SPINE, an adipose;
# YELLOW with dark brown SADDLES and blotches, paler below; 4 pairs of short barbels; yellow fins with dark bases.
def yellow_catfish(f):
    W, H = 40, 16
    cr = Creature(W, H)
    traced(cr, 6, 34, tail=160, snout=530, mid=205, yc=8,
           top=[(160, 192), (200, 185), (280, 178), (360, 165), (440, 160), (500, 172), (530, 198)],
           bot=[(160, 215), (200, 232), (280, 245), (360, 248), (440, 238), (500, 222), (530, 204)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (66, 50, 85) if v < 0.7 else (80, 34, 90))
    sb = []
    for u0, u1 in ((0.08, 0.18), (0.36, 0.48), (0.62, 0.72)):
        for x in range(at(cr, u0), at(cr, u1) + 1): sb += [(x, y) for y in range(cr.prof[x][0], ypos(cr, x, 0.6) + 1)]
    V.mark(sb, fixed=C(42, 26, 75))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(66, 40, 85))
    barbels(cr, f, [((0, 'top'), [(1, -1), (-1, 0)]), ((1, 'bot'), [(1, 1), (1, 2)])], C(70, 30, 85))
    y_ = C(70, 46, 85)
    fins = cat_fins(cr, f, (5, 4), (0.62, 0.72, 5), (0.12, 0.28, 2.5), (0.86, 3.5), y_, C(62, 46, 85), adi=(0.12, 0.24, 1), fork=0.5)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {
    'mr_chinese_sturgeon_swim_72x20_4f.png': (chinese_sturgeon, 72, 20, 1),
    'mr_chinese_sucker_swim_44x32_4f.png': (chinese_sucker, 44, 32, 1),
    'mr_grass_carp_swim_56x20_4f.png': (grass_carp, 56, 20, 1),
    'mr_silver_carp_swim_52x22_4f.png': (silver_carp, 52, 22, 1),
    'mr_bighead_carp_swim_56x24_4f.png': (bighead_carp, 56, 24, 1),
    'mr_yellow_catfish_swim_40x16_4f.png': (yellow_catfish, 40, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
