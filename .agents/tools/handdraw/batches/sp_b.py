import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import dfin, fin_col, BEND, FL


def jit(i, a=1):
    """deterministic small wobble so bars do not look ruler-made"""
    return [0, 1, 0, -1, 1, 0, -1, 0][i % 8] * a


# ------------------------------------------------------------------ banded knifefish 50x20
def banded_knifefish(f):
    W, H = 50, 20
    cr = Creature(W, H)
    cr.shape([(3, 10, 10), (8, 9, 11), (16, 7, 12), (26, 6, 13), (36, 5, 13), (42, 6, 13), (45, 7, 12), (46, 8, 11), (47, 9, 10)])
    back, flank, belly = hx('86542e'), hx('c88c56'), hx('e8c69a')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, dens=8, seed=2)
    band = hx('5a3018')
    for i, x0 in enumerate(range(8, 42, 5)):
        pts = []
        for y in range(5, 14):
            xx = x0 + int(round((13 - y) * -0.55)) + (jit(i) if y < 8 else 0)
            pts += [(xx, y), (xx + 1, y)]
        cr.mark_rel(pts, 20, 1.0)
    cr.eye = (43, 9, None)
    rib = fin_col(flank, 0.35)
    cols = {}
    for x in range(9, 41):
        hgt = 2 + int(round(math.sin(x / 3.2 - f * math.pi / 2)))
        t, b = cr.prof[x]
        cols[x] = (b + 1, b + max(1, hgt))
    fins = [span_fin(cols, 'down', rib, edge=hx('e0a468'), rim=hx('e09a58'), rim_s=0.3, rays=2)]
    return cr.render(fins)


# ------------------------------------------------------------------ chanchito 42x32
def chanchito(f):
    W, H = 42, 32
    cr = Creature(W, H)
    cr.shape([(9, 13, 19), (12, 11, 21), (16, 8, 23), (22, 7, 24), (28, 7, 23), (32, 9, 21), (35, 12, 19), (36, 14, 17)])
    back, flank, belly = hx('6c6a3c'), hx('cab86a'), hx('ece0a6')
    cr.shade([(0, back), (0.3, flank), (0.76, belly)])
    texture(cr, dens=9, seed=3)
    bar = hx('4e4c30')
    for i, x0 in enumerate([12, 16, 20, 25, 29]):
        t, b = cr.prof[x0]
        pts = [(x0 + (jit(i + y) if y % 4 == 0 else 0), y) for y in range(t + 2, b - 2)]
        cr.mark_rel(pts, 18, 1.0)
    cr.mark_rel([(x, y) for x in range(21, 25) for y in range(14, 18) if (x, y) not in ((21, 14), (24, 17))], 40, 0.8)
    turq = hx('4cc8c8')
    cr.mark([(32, 15), (33, 17), (31, 18), (34, 15)], turq, halo=False)
    cr.eye = (33, 13, hx('c84030'))
    fc = fin_col(flank, 0.3)
    dorsal = {x: (3 if x < 24 else 4 if x < 28 else 5) for x in range(13, 31)}
    fins = [
        tail_fin(8, 16, 7, 2.5, 5.5, fc, edge=hx('d86a4c'), rim=hx('d0503a'), rim_s=0.12, bend=BEND[f] * 0.8),
        dfin(cr, dorsal, fc, up=True, flut=FL[f], edge=fin_col(fc, 0.3), rim=hx('d0503a'), rim_s=0.2),
        dfin(cr, {x: (2 if x < 15 else 4 if x < 19 else 5) for x in range(12, 21)}, fc, up=False, flut=FL[f], rim=hx('d0503a'), rim_s=0.2),
        dfin(cr, {27: 2, 28: 3, 29: 3}, fc, up=False, flut=-FL[f]),
    ]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(27, 4), (29, 3), (14, 26), (16, 27)]:   # dark spots on the rear soft lobes
        yy = y + (FL[f] if x > 20 or x < 18 else 0)
        if 0 <= yy < H and px[x, yy][3]: px[x, yy] = (120, 104, 70, px[x, yy][3])
    return im


# ------------------------------------------------------------------ common snook 64x30
def common_snook(f):
    W, H = 64, 30
    cr = Creature(W, H)
    cr.shape([(10, 13, 17), (14, 12, 18), (20, 10, 20), (30, 9, 21), (40, 9, 21), (48, 10, 20), (53, 11, 19),
              (56, 13, 19), (58, 14, 18), (60, 15, 18), (61, 16, 18)])
    back, flank, belly = hx('5a6448'), hx('b4bca4'), hx('e6e8dc')
    cr.shade([(0, back), (0.4, flank), (0.74, belly)])
    texture(cr, region=(0.15, 0.6), dens=11, dark=0.9, light=1.06, seed=4)
    line = []
    for x in range(12, 56):
        t, b = cr.prof[x]
        line.append((x, int(round(t + (b - t) * 0.47))))
    cr.mark_rel(line, 24, 1.0)
    cr.eye = (56, 15, None)
    amber, amberE = hx('c8c05a'), hx('e8e09a')
    fc = fin_col(flank, 0.35)
    fins = [
        tail_fin(9, 15, 9, 1.8, 7, amber, edge=amberE, fork=2.6, bend=BEND[f]),
        dfin(cr, {34: 3, 35: 5, 36: 5, 37: 4, 38: 4, 39: 3, 40: 2}, fc, up=True, flut=0),
        dfin(cr, {22: 2, 23: 3, 24: 3, 25: 3, 26: 3, 27: 2, 28: 2}, fc, up=True, flut=FL[f], rim=amber, rim_s=0.2),
        dfin(cr, {18: 2, 19: 3, 20: 3, 21: 2}, amber, up=False, flut=FL[f], edge=amberE),
        dfin(cr, {42: 2, 43: 3, 44: 2}, amber, up=False, flut=-FL[f], edge=amberE),
    ]
    im = cr.render(fins)
    px = im.load()
    for i in range(1, 6):    # lateral line runs on into the tail
        y = int(round(15 + BEND[f] * (i / 9) ** 1.5)); x = 9 - i
        if px[x, y][3]: px[x, y] = (140, 130, 70, px[x, y][3])
    return im


# ------------------------------------------------------------------ curimbata 58x34
def curimbata(f):
    W, H = 58, 34
    cr = Creature(W, H)
    cr.shape([(11, 15, 19), (14, 13, 21), (20, 10, 24), (28, 8, 25), (36, 8, 25), (44, 10, 24), (49, 13, 23), (52, 15, 21), (54, 16, 19)])
    back, flank, belly = hx('4a5040'), hx('9ea48c'), hx('dcdecc')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, dens=10, dark=0.9, seed=5)
    for x in range(15, 48):
        t, b = cr.prof[x]
        if x % 3: cr.mark([(x, t + (b - t) * 30 // 100)], hx('5e6450'), halo=False)
        if x % 3 != 1 and x < 46: cr.mark([(x, t + (b - t) * 48 // 100)], hx('6e7460'), halo=False)
        if x % 3 != 2 and 14 < x < 44: cr.mark([(x, t + (b - t) * 66 // 100)], hx('8a8e78'), halo=False)
    cr.eye = (49, 15, None)
    cr.extra += [(55, 17, hx('e6bcae')), (55, 18, hx('d6a294')), (54, 19, hx('e6bcae'))]
    fc = mix(hx('6c705c'), (236, 246, 244), 0.25); sand = hx('d8904a')
    dorsal = dfin(cr, {26: 3, 27: 6, 28: 6, 29: 5, 30: 4, 31: 3, 32: 2}, fc, up=True, flut=FL[f], rim=hx('3c4650'), rim_s=0.15)
    tail = tail_fin(10, 17, 10, 2, 8, hx('8e927c'), edge=hx('d8a060'), fork=3, bend=BEND[f])
    fins = [tail, dorsal,
            dfin(cr, {15: 2, 16: 3, 17: 3, 18: 3, 19: 2}, sand, up=False, flut=FL[f]),
            dfin(cr, {30: 2, 31: 3, 32: 2}, sand, up=False, flut=-FL[f]),
            dfin(cr, {16: 1}, fc, up=True)]
    im = cr.render(fins)
    px = im.load()
    # bold dark zigzag bands across the tail lobes
    for (x, y) in tail['px']:
        yy = y - 17 - BEND[f] * ((10 - x) / 9) ** 1.5
        if (x + int(abs(yy)) * 1) % 3 == 0 and px[x, y][3] and abs(yy) > 1.5 and x < 8:
            px[x, y] = (88, 92, 78, px[x, y][3])
    return im


# ------------------------------------------------------------------ crawlers
def _phase(f, mode):
    return (BEND[f] * 0.6, FL[f]) if mode == 'move' else (BEND[f] * 0.3 if f % 2 else 0, FL[f] if f == 1 else 0)


def cambeva(f, mode):
    W, H = 42, 12
    cr = Creature(W, H)
    cr.shape([(6, 7, 9), (10, 6, 10), (20, 5, 11), (32, 5, 11), (36, 6, 11), (38, 7, 10), (39, 8, 10)])
    back, flank, belly = hx('6a5236'), hx('b8986c'), hx('dccaa4')
    cr.shade([(0, back), (0.35, flank), (0.78, belly)])
    texture(cr, region=(0.1, 0.7), dens=5, dark=0.82, seed=6)
    blot = hx('3a2c1e')
    cr.mark_rel([(12, 7), (13, 7), (13, 8), (18, 6), (19, 6), (19, 7), (24, 8), (25, 8), (25, 7), (30, 6), (31, 6), (34, 8)], 20, 1.0)
    cr.eye = (35, 7, None)
    bend, fl = _phase(f, mode)
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(5, 8, 5, 1.2, 2.6, fc, bend=bend),
            dfin(cr, {12: 1, 13: 2, 14: 2, 15: 1}, fc, up=True, flut=fl)]
    bc = hx('8a7050') + (220,)
    wig = [0, 1, 0, -1][f] if mode == 'move' else [0, 0, 1, 0][f]
    for i, (dx, dy) in enumerate([(1, 0), (2, 0), (3, -1)]):
        cr.extra.append((39 + dx, 8 + dy + (wig if i == 2 else 0), bc))
    for i, (dx, dy) in enumerate([(1, 1), (2, 2)]):
        cr.extra.append((38 + dx, 9 + dy - (wig if i == 1 and wig > 0 else 0), bc))
    return cr.render(fins)


def cascarudo(f, mode):
    W, H = 46, 16
    cr = Creature(W, H)
    cr.shape([(7, 8, 12), (10, 7, 13), (18, 5, 14), (30, 5, 15), (36, 6, 15), (39, 8, 14), (40, 9, 13)])
    back, flank, belly = hx('4c4030'), hx('7a6a4c'), hx('ae9a74')
    cr.shade([(0, back), (0.3, flank), (0.8, belly)])
    texture(cr, dens=6, dark=0.84, light=1.12, seed=7)
    seam = []
    for x in range(10, 37):
        t, b = cr.prof[x]; seam.append((x, (t + b) // 2))
    cr.mark(seam, hx('9a8c66'), keep_shade=False)
    plate = hx('3a3022')
    for x0 in range(11, 37, 3):     # slanted plate joins above and below the seam
        t, b = cr.prof[x0]; m = (t + b) // 2
        cr.mark_rel([(x0 + (m - y) // 2, y) for y in range(t + 1, m)], 12, 1.0)
        cr.mark_rel([(x0 - (y - m) // 2, y) for y in range(m + 1, b - 1)], 12, 1.0)
    cr.eye = (37, 9, hx('c8a050'))
    bend, fl = _phase(f, mode)
    fc = fin_col(flank, 0.35)
    fins = [tail_fin(6, 10, 6, 1.8, 4.2, mix(hx('5a4c36'), (236, 246, 244), 0.2), bend=bend),
            dfin(cr, {24: 2, 25: 3, 26: 2}, fc, up=True, flut=fl),
            dfin(cr, {13: 1}, fc, up=True)]
    bc = hx('b0a48c') + (215,)
    wig = [0, 1, 0, -1][f] if mode == 'move' else [0, 0, 1, 0][f]
    for (x, y) in [(41, 11), (42, 11), (43, 12), (44, 12 + wig)]: cr.extra.append((x, y, bc))
    for (x, y) in [(41, 12), (42, 13), (43, 14 - (1 if wig > 0 else 0))]: cr.extra.append((x, y, bc))
    return cr.render(fins)


def cascudo(f, mode):
    W, H = 48, 22
    cr = Creature(W, H)
    cr.shape([(9, 15, 18), (13, 13, 20), (20, 10, 21), (28, 9, 21), (36, 10, 21), (41, 13, 21), (44, 16, 21), (45, 18, 20)])
    back, flank, belly = hx('76603f'), hx('b89a70'), hx('dcc8a2')
    cr.shade([(0, back), (0.32, flank), (0.78, belly)])
    texture(cr, dens=8, seed=8)
    spots = [(x, y) for (x, y) in cr.body if 12 < x < 43 and ((x * 7 + y * 13) % 11 == 0) and cr.prof[x][0] < y < cr.prof[x][1] - 1]
    cr.mark_rel(spots, 22, 1.0)
    cr.eye = (41, 14, None)
    bend, fl = _phase(f, mode)
    fc = fin_col(flank, 0.3)
    sail = {23: 3, 24: 5, 25: 7, 26: 7, 27: 7, 28: 6, 29: 6, 30: 5, 31: 4, 32: 3, 33: 2}
    fins = [tail_fin(8, 17, 7, 1.5, 3.2, fc, fork=1.6, bend=bend, lobe_lo=1.2),
            dfin(cr, sail, fc, up=True, flut=fl, edge=fin_col(fc, 0.3)),
            dfin(cr, {14: 1}, fc, up=True)]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(25, 5), (27, 3), (26, 6), (29, 5), (31, 7), (24, 8), (28, 7), (4, 15), (2, 17), (5, 18), (3, 20)]:
        if px[x, y][3]: px[x, y] = (110, 88, 62, px[x, y][3])
    return im


def fat_sleeper(f, mode):
    W, H = 42, 22
    cr = Creature(W, H)
    cr.shape([(8, 11, 16), (11, 10, 18), (16, 8, 20), (24, 7, 21), (30, 8, 21), (34, 10, 20), (37, 13, 18), (38, 15, 17)])
    back, flank, belly = hx('3a3026'), hx('76654c'), hx('b4a486')
    cr.shade([(0, back), (0.32, flank), (0.78, belly)])
    texture(cr, dens=5, dark=0.8, light=1.15, seed=9)
    cr.mark_rel([(14, 12), (15, 12), (18, 10), (19, 11), (21, 14), (22, 14), (25, 11), (17, 16), (27, 15), (12, 14), (24, 17), (20, 18)], 14, 1.0)
    cr.mark([(16, 14), (23, 12), (26, 16)], hx('9a8a6a'), halo=False)
    cr.mark([(30, 13), (31, 13), (30, 14), (31, 14)], hx('3c9ee4'), keep_shade=False)
    cr.eye = (35, 13, hx('c8a050'))
    bend, fl = _phase(f, mode)
    fc = fin_col(flank, 0.3)
    rim = hx('c8703c')
    fins = [tail_fin(7, 14, 6, 2.5, 5, fc, rim=rim, rim_s=0.12, bend=bend),
            dfin(cr, {26: 3, 27: 4, 28: 4, 29: 3}, fc, up=True, flut=0),
            dfin(cr, {15: 3, 16: 4, 17: 4, 18: 4, 19: 3, 20: 2}, fc, up=True, flut=fl, rim=rim, rim_s=0.25)]
    return cr.render(fins)


SPECIES = {
    'cs_banded_knifefish_swim_50x20_4f.png': (banded_knifefish, 50, 20, 1),
    'cs_chanchito_swim_42x32_4f.png': (chanchito, 42, 32, 1),
    'cs_common_snook_swim_64x30_4f.png': (common_snook, 64, 30, 1),
    'cs_curimbata_swim_58x34_4f.png': (curimbata, 58, 34, 1),
    'cs_cambeva_move_42x12_4f.png': (cambeva, 42, 12, 2),
    'cs_cascarudo_move_46x16_4f.png': (cascarudo, 46, 16, 2),
    'cs_cascudo_move_48x22_4f.png': (cascudo, 48, 22, 2),
    'cs_fat_sleeper_move_42x22_4f.png': (fat_sleeper, 42, 22, 2),
}
