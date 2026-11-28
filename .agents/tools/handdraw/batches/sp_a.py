import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *

BEND = [0, -1.6, 0, 1.6]      # A-B-A-C tail beat
FL = [0, 1, 0, -1]            # fin flutter phase


def dfin(cr, heights, col, up=True, flut=0, **kw):
    """Dorsal (up) / anal-pelvic (down) fin from {x: height}; rear third flutters by flut px."""
    xs = sorted(heights); cols = {}
    n = len(xs)
    for i, x in enumerate(xs):
        t, b = cr.prof[x]
        hgt = heights[x] + (flut if i >= n * 2 // 3 else 0)
        if hgt <= 0: continue
        if up: cols[x] = (t - 1, t - hgt)
        else: cols[x] = (b + 1, b + hgt)
    return span_fin(cols, 'up' if up else 'down', col, **kw)


def fin_col(body, k=0.35):
    return mix(body, (236, 246, 244), k * 0.5)


# ------------------------------------------------------------------ Buenos Aires tetra 40x28
def buenos_aires_tetra(f):
    W, H = 40, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (11, 11, 17), (15, 9, 19), (21, 8, 20), (27, 8, 19), (31, 10, 18), (33, 11, 17), (35, 13, 16), (36, 14, 15)])
    back, flank, belly = hx('56707c'), hx('bcd2d6'), hx('eef4f2')
    cr.shade([(0, back), (0.28, flank), (0.74, belly)])
    texture(cr, region=(0.15, 0.7), dens=10, dark=0.92, light=1.06, seed=11)
    # faint silver-blue lateral line
    cr.mark([(x, 13) for x in range(13, 29)], hx('9cc8dc'), halo=False)
    # humeral spot
    cr.mark_rel([(26, 11), (26, 12), (27, 12)], 20)
    # black cross on the peduncle: wedge + upright bar
    cr.mark_rel([(9, 13), (9, 14), (9, 15), (10, 13), (10, 14), (10, 15), (11, 14)], 42, 0.8)
    cr.mark_rel([(12, y) for y in range(12, 17)], 26, 0.9)
    cr.eye = (32, 13, hx('c83a2e'))
    red, redE = hx('d8443a'), hx('f08a70')
    clear = fin_col(flank, 0.45)
    fins = [
        tail_fin(8, 14, 8, 1.5, 6, red, edge=redE, fork=2.2, bend=BEND[f]),
        dfin(cr, {19: 3, 20: 5, 21: 5, 22: 4, 23: 3, 24: 2}, clear, up=True, flut=FL[f]),
        dfin(cr, {12: 1}, red, up=True),                                   # adipose
        dfin(cr, {14: 2, 15: 3, 16: 4, 17: 4, 18: 3, 19: 3, 20: 2, 21: 2}, fin_col(red, 0.25), up=False, flut=FL[f], edge=redE),
        dfin(cr, {24: 2, 25: 3, 26: 2}, red, up=False, flut=-FL[f], edge=redE),
    ]
    im = cr.render(fins)
    # black streak through the tail centre
    px = im.load()
    for i in range(1, 7):
        y = int(round(14 + BEND[f] * (i / 7) ** 1.5))
        x = 8 - i
        if px[x, y][3]: px[x, y] = (96, 40, 36, max(150, 230 - i * 12))
    return im


# ------------------------------------------------------------------ coastal shiner 38x26
def coastal_shiner(f):
    W, H = 38, 26
    cr = Creature(W, H)
    cr.shape([(9, 12, 14), (12, 11, 15), (17, 10, 16), (24, 9, 16), (29, 9, 16), (32, 10, 15), (34, 12, 14)])
    back, flank, belly = hx('7e7258'), hx('cfc6ae'), hx('f2eee4')
    cr.shade([(0, back), (0.34, flank), (0.7, belly)])
    texture(cr, region=(0.1, 0.45), dens=7, seed=10)
    # one dusky lateral band from the gill to a round black caudal spot
    cr.mark_rel([(x, 13) for x in range(11, 34)], 32, 1.0, hue_to=hx('3c5a80'), hue_w=0.35)
    cr.mark_rel([(x, 12) for x in range(15, 30)], 14, 1.0, hue_to=hx('5a7aa0'), hue_w=0.3)
    cr.mark_rel([(10, 12), (11, 12), (10, 13), (11, 13), (12, 13), (10, 14), (11, 14)], 34, 0.8)
    cr.eye = (31, 12, None)
    sand = mix(hx('d8b878'), (240, 240, 230), 0.2)
    fins = [
        tail_fin(8, 13, 8, 1.2, 5.5, sand, edge=fin_col(sand, 0.4), fork=2.4, bend=BEND[f]),
        dfin(cr, {20: 3, 21: 4, 22: 4, 23: 3, 24: 2}, sand, up=True, flut=FL[f]),
        dfin(cr, {14: 2, 15: 3, 16: 3, 17: 2}, sand, up=False, flut=FL[f]),
        dfin(cr, {22: 2, 23: 2}, sand, up=False, flut=-FL[f]),
    ]
    return cr.render(fins)


SPECIES = {
    'cs_buenos_aires_tetra_swim_40x28_4f.png': (buenos_aires_tetra, 40, 28, 1),
    'cs_coastal_shiner_swim_38x26_4f.png': (coastal_shiner, 38, 26, 1),
}
