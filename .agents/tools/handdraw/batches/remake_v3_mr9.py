"""Remake v3, muddy river (mr) batch 9 - patch #61 (29 Nov 2026).
1. Frame budget (style standard: 64 px, 72 only for ONE declared showpiece per biome): the arapaima stays the mr showpiece at
   72 px; the other five giants are rebuilt at <= 64 px with the same shapes, marks and fins, scaled (x 0.89):
   mekong giant catfish 72x28 -> 64x25, giant barb 72x36 -> 64x32, chinese sturgeon 72x20 -> 64x18, wallago 70x20 -> 64x20,
   giant snakehead 66x20 -> 64x20.
2. The scale lattices read as a hard grid (grass carp, bighead, giant barb, arapaima): the rims keep their cup pattern but sit
   only a step darker than the flank (was 2-3 steps); the bighead's dark freckles are thinner and lighter; the arapaima keeps
   its red rear margins, its dark margins are softened.
usage: python remake_v3_mr9.py -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_cs2 import long_upper_lobe
from remake_v3_rr2 import cyp_fins
from rr_common import traced, hd
from mr_common import cat_fins, barbels, scale_arcs, barbel
from finkit import adipose

K = 0.89
def sc(pts, k=K): return [(u, round(y * k, 2)) for u, y in pts]


def mekong_giant_catfish(f):
    cr = Creature(64, 25)
    outline(cr, 9, 59, top=sc([(0, 10), (0.08, 9.4), (0.18, 8.4), (0.36, 7.4), (0.62, 6.5), (0.8, 7.5), (0.89, 9), (0.95, 10.5), (1, 12.4)]),
            bot=sc([(0, 13.6), (0.08, 14.6), (0.18, 16.8), (0.3, 19.4), (0.44, 21.2), (0.56, 21.4), (0.66, 20.4), (0.76, 18.6), (0.86, 16.4), (0.94, 14.4), (1, 13.2)]))
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (42, 6, 250) if v < 0.16 + hd(u, 0.25) else ((92, 2, 90) if v > 0.6 else (80, 3, 250)))
    V.apply(); finish(cr)
    eye_at(cr, 0.875, 0.7, C(62, 4, 250))
    g = C(56, 4, 250); p = C(80, 6, 40); b = BEND[f]
    fins = [fp.tail(cr, 10, 8, 'forked', bend=b, fork=0.62), fp.edge(cr, 0.38, 0.5, 6, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.24, 3.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 5.5, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=g, tip=C(62, 4, 250), alpha=(222, 204)), dict(col=g, tip=C(48, 6, 250), alpha=(222, 204)),
       dict(col=C(76, 6, 40), tip=C(70, 6, 40), alpha=(214, 196)), dict(col=p, tip=C(74, 6, 40), alpha=(222, 204)))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.17), g, h=1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.4))


def giant_barb(f):
    cr = Creature(64, 32)
    outline(cr, 8, 59, top=sc([(0, 15), (0.1, 13.5), (0.19, 11.5), (0.28, 9), (0.37, 7.5), (0.46, 6.5), (0.54, 6.5), (0.63, 7), (0.72, 8),
                               (0.81, 10), (0.89, 13), (0.95, 16), (1, 19)]),
            bot=sc([(0, 23), (0.1, 26), (0.19, 27), (0.37, 28), (0.54, 28), (0.63, 27), (0.72, 26), (0.81, 25), (0.89, 24), (0.95, 22.5), (1, 20.4)]))
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (50, 6, 60) if u > 0.66 + 0.04 * abs(v - 0.5) else ((34, 8, 75) if v < 0.2 else ((62, 8, 75) if v > 0.84 else (50, 10, 75))))
    V.mark(scale_arcs(cr, 0.02, 0.64, 0.08, 0.92), fixed=C(42, 9, 72))                       # softened: one step under the flank
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.35, C(62, 8, 40))
    d = C(30, 6, 60); b = BEND[f]
    fins = [fp.tail(cr, 9, 8, 'forked', bend=b, fork=0.45), fp.edge(cr, 0.3, 0.55, 7, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.22, 4.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.62, 5.5, width=2, angle=50, flut=FL[f])]
    fx(fins, *[dict(col=d, tip=C(36, 6, 60), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.42))


def giant_snakehead(f):
    cr = Creature(64, 20)
    outline(cr, 6, 60, top=[(0, 7.5), (0.07, 6.5), (0.25, 5.5), (0.43, 5), (0.61, 5), (0.79, 5.5), (0.89, 6.5), (0.96, 8), (1, 9.4)],
            bot=[(0, 11.5), (0.07, 12.5), (0.25, 13.5), (0.43, 14), (0.61, 14.5), (0.79, 14), (0.89, 13), (0.96, 11.5), (1, 10)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (26, 32, 270) if v < 0.46 else ((14, 12, 270) if v < 0.6 else (90, 4, 250)))
    bl = []
    for k in range(9):
        x = at(cr, 0.12 + 0.085 * k); y0 = ypos(cr, x, 0.18); w = 2 if k % 2 else 3
        bl += [(x + dx, y0 + dy) for dx in range(w) for dy in range(2 if dx else 1)]
    V.mark(bl, fixed=C(80, 22, 220))
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.38, C(56, 20, 250))
    b = BEND[f]; d = C(26, 30, 270); bl_ = C(58, 44, 250)
    fins = [fp.tail(cr, 7, 5, 'rounded', bend=b * 0.7), fp.edge(cr, 0.06, 0.66, 3, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.06, 0.44, 2.5, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 4, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=bl_, tip=C(66, 40, 245), alpha=(226, 210)), dict(col=d, tip=C(48, 30, 250), alpha=(222, 204)),
       dict(col=d, tip=C(70, 20, 250), alpha=(222, 204)), dict(col=d, tip=d, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.74))


def wallago(f):
    cr = Creature(64, 20)
    outline(cr, 7, 60, top=[(0, 7.5), (0.12, 7), (0.29, 6), (0.47, 5.5), (0.64, 5), (0.81, 5.5), (0.9, 6.5), (0.97, 7.5), (1, 8.5)],
            bot=[(0, 10.5), (0.12, 12), (0.29, 14), (0.47, 15), (0.64, 15.5), (0.81, 15), (0.9, 13), (0.97, 11), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (64, 8, 100) if v < 0.18 + hd(u, 0.2) else ((92, 2, 90) if v > 0.66 else (84, 3, 240)))
    x = at(cr, 0.9); V.mark([(x - k, ypos(cr, x - k, 0.62 + 0.04 * k)) for k in range(5)], fixed=C(60, 4, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.2, C(72, 4, 240))
    barbels(cr, f, [((1, 'bot'), [(0, 1), (-3, 2), (-8, 3)]), ((3, 'bot'), [(0, 2)])], C(76, 4, 90))
    g = C(64, 4, 240)
    fins = cat_fins(cr, f, (6.5, 5), (0.66, 0.7, 2), (0.04, 0.56, 2.5), (0.86, 4), g, C(70, 4, 240), fork=0.5)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


def chinese_sturgeon(f):
    cr = Creature(64, 18)
    traced(cr, 8, 59, tail=560, snout=95, mid=222, yc=8, tilt=66,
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
    tl = long_upper_lobe(fp.tail(cr, 8, 4.5, 'forked', bend=b * 0.6, fork=0.4), 4)
    fins = [tl, fp.edge(cr, 0.06, 0.16, 3.5, 'falcate', lean=0.6, flut=FL[f]), fp.edge(cr, 0.06, 0.14, 3, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.34, 3.5, width=2, angle=50, flut=FL[f]), fp.blade(cr, 0.74, 5.5, width=2, angle=46, flut=-FL[f])]
    fx(fins, *[dict(col=m, tip=C(50, 8, 70), alpha=(222, 204))] * 5)
    return cr.render(fins)


def grass_carp(f):
    cr = Creature(56, 20)
    outline(cr, 7, 52, top=[(0, 9), (0.18, 7), (0.29, 6.5), (0.51, 6), (0.73, 6.5), (0.84, 7.5), (0.96, 9), (1, 10.4)],
            bot=[(0, 13), (0.18, 15), (0.4, 16.5), (0.62, 16.5), (0.84, 15), (0.96, 12.5), (1, 11)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (44, 12, 115) if (v < 0.26 + hd(u, 0.5)) else ((88, 4, 90) if v > 0.8 else (72, 14, 95)))
    V.mark(scale_arcs(cr, 0.03, 0.8, 0.1, 0.86), fixed=C(62, 13, 105))                     # softened (was L 38)
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.5, C(64, 10, 110))
    g = C(50, 8, 200)
    fins = cyp_fins(cr, f, (8, 6, 0.45), (0.5, 0.62, 4.5), (0.14, 0.24, 3.5), (0.86, 4), ((g, C(56, 8, 200)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def bighead_carp(f):
    cr = Creature(56, 24)
    outline(cr, 7, 52, top=[(0, 9), (0.06, 9), (0.27, 7.1), (0.48, 6.7), (0.69, 7.1), (0.84, 8.1), (0.94, 10), (1, 12.2)],
            bot=[(0, 15), (0.06, 16.1), (0.27, 18), (0.48, 18.9), (0.69, 18.9), (0.84, 17), (0.94, 15.1), (1, 13.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 10, 100) if v < 0.2 + hd(u, 0.3) else ((80, 4, 80) if v > 0.82 else (60, 10, 95)))
    rnd = random.Random(302); bl = []
    for x in range(cr.x0, at(cr, 0.92)):
        t, b = cr.prof[x]
        for y in range(t + 1, b):
            v = (y - t) / max(1, b - t)
            if v < 0.76 and rnd.random() < 0.16: bl.append((x, y))                          # thinner (was 0.28)
    V.mark(bl, fixed=C(42, 8, 90))                                                           # lighter (was L 24)
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.6, C(64, 8, 90))
    d = C(36, 6, 240)
    fins = cyp_fins(cr, f, (8, 6.5, 0.5), (0.5, 0.62, 5), (0.12, 0.24, 4), (0.66, 5), ((d, C(42, 6, 240)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.46))


def arapaima(f):
    cr = Creature(72, 24)
    outline(cr, 9, 67, top=[(0, 7.5), (0.1, 7), (0.28, 7), (0.45, 7), (0.62, 7), (0.74, 7.5), (0.84, 8), (0.91, 9), (0.97, 10), (1, 10.8)],
            bot=[(0, 14.5), (0.1, 17.5), (0.28, 18.5), (0.45, 18.5), (0.62, 18), (0.74, 17.5), (0.84, 16.5), (0.91, 14.5), (0.97, 12.5), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (38, 14, 115) if v < 0.24 + hd(u, 0.5) else ((70, 8, 90) if v > 0.82 else (58, 10, 105)))
    rnd = random.Random(501); red, dark = [], []
    for (x, y) in scale_arcs(cr, 0.02, 0.84, 0.3, 0.92):
        t, b = cr.prof[x]; u = (x - cr.x0) / (cr.x1 - cr.x0); v = (y - t) / max(1, b - t)
        p = max(0.0, min(1.0, (0.6 - u) / 0.4 + (v - 0.6) * 0.8))
        (red if rnd.random() < p else dark).append((x, y))
    V.mark(dark, fixed=C(50, 10, 108)); V.mark(red, fixed=C(48, 40, 32))                  # dark margins softened (was L 42)
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.22, C(60, 14, 110))
    b = BEND[f]; m = C(36, 12, 110); rd = C(44, 40, 30)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=b * 0.6), fp.edge(cr, 0.02, 0.22, 4, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.2, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.86, 5, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {'mr_mekong_giant_catfish_swim_64x25_4f.png': mekong_giant_catfish, 'mr_giant_barb_swim_64x32_4f.png': giant_barb,
           'mr_giant_snakehead_swim_64x20_4f.png': giant_snakehead, 'mr_wallago_swim_64x20_4f.png': wallago,
           'mr_chinese_sturgeon_swim_64x18_4f.png': chinese_sturgeon, 'mr_grass_carp_swim_56x20_4f.png': grass_carp,
           'mr_bighead_carp_swim_56x24_4f.png': bighead_carp, 'mr_arapaima_swim_72x24_4f.png': arapaima}
RENAMED = {'mr_mekong_giant_catfish_swim_72x28_4f.png': 'mr_mekong_giant_catfish_swim_64x25_4f.png',
           'mr_giant_barb_swim_72x36_4f.png': 'mr_giant_barb_swim_64x32_4f.png',
           'mr_giant_snakehead_swim_66x20_4f.png': 'mr_giant_snakehead_swim_64x20_4f.png',
           'mr_wallago_swim_70x20_4f.png': 'mr_wallago_swim_64x20_4f.png',
           'mr_chinese_sturgeon_swim_72x20_4f.png': 'mr_chinese_sturgeon_swim_64x18_4f.png'}

if __name__ == '__main__':
    import re
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, fn in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
