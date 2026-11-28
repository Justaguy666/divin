"""marsh swamp batch 1 (hand-drawn, pf/bw/ac style, ray fins from finkit). Head = high x."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from sp_d import dots
from sp_e import blob
from fs_b import bars
from fs_c import U, D
from finkit import caudal, edge_fin, adipose, ray_fin, pectoral_over, profile
from marks import ringed_spots, vermiculate, barbels, crosshatch, pale_spots


def wave_fold(cr, x0, x1, f, h, col, edge, up=True, per=2.6):
    """Low continuous fin fold on an eel-like body: travelling wave of 1 px steps."""
    cols = {}
    for x in range(x0, x1):
        t, b = cr.prof[x]
        hg = h + (1 if math.sin(x / per - f * math.pi / 2) > 0.3 else 0)
        cols[x] = (t - 1, t - hg) if up else (b + 1, b + hg)
    return span_fin(cols, 'up' if up else 'down', col, edge=edge)


# ------------------------------------------------------------------ amur sleeper 40x26
def amur_sleeper(f):
    W, H = 40, 26
    cr = Creature(W, H)
    cr.shape([(7, 11, 15), (10, 10, 16), (15, 9, 17), (22, 8, 18), (28, 8, 18), (32, 8, 17), (35, 9, 16), (36, 10, 15)])
    back, flank, belly = hx('3a3a22'), hx('6c6438'), hx('a29a62')
    cr.shade_smooth([(0, back), (0.34, flank), (0.76, belly)])
    texture(cr, dens=6, seed=101)
    for (x, y) in [(13, 12), (16, 14), (19, 11), (22, 13), (25, 15), (27, 11), (30, 13), (17, 16)]:          # dark mottling
        cr.mark_rel([(x, y), (x + 1, y)], 22, 1.0)
    dots(cr, [0.7], 5, hx('c8a850'), x0=12, x1=30, rel=False)                                              # golden speckles
    cr.eye = (32, 10, hx('d0a040'))
    fl = FL[f]; fc = hx('6a5c34'); pale = hx('9a8a54'); dk = darken_lab(fc, 26, 1.0)
    fins = [caudal(7, 13, 6, 2.5, 5, 'rounded', bend=BEND[f] * 0.7, col=fc, tip_col=pale, bars=(dk, 20)),
            U(cr, 22, 28, [2, 3, 4, 4, 3, 3, 2], slant=0.9, col=fc, tip_col=pale, spiny=True),
            U(cr, 11, 20, [2, 3, 4, 4, 4, 4, 3, 3, 2, 2], slant=1.6, flut=fl, col=fc, tip_col=pale, spots=(dk, 3, 2)),
            D(cr, 11, 19, [2, 3, 3, 3, 3, 3, 2, 2, 1], slant=1.6, flut=-fl, col=fc, tip_col=pale),
            D(cr, 24, 28, [2, 3, 3, 2, 2], slant=1.2, flut=fl, col=hx('8a7a46'), tip_col=pale)]
    pectoral_over(cr, 31, 14, 7, 4, hx('8a7a46'), rim=hx('c8a850'), a=170, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ asian swamp eel 58x16
def asian_swamp_eel(f):
    W, H = 58, 16
    cr = Creature(W, H)
    cr.shape([(2, 8, 8), (6, 7, 9), (12, 6, 10), (30, 5, 11), (44, 5, 11), (50, 5, 11), (54, 6, 10), (55, 6, 10)])
    back, flank, belly = hx('5a3a1e'), hx('a47040'), hx('e2bc78')
    cr.shade_smooth([(0, back), (0.36, flank), (0.78, belly)])
    texture(cr, dens=7, seed=102)
    for x in range(8, 48, 5):                                                                                # dark mottling
        t, b = cr.prof[x]
        cr.mark_rel([(x, t + 2), (x + 1, t + 2), (x + 2, t + 3)], 18, 0.9)
    dots(cr, [0.62], 6, hx('f0d49a'), x0=10, x1=46, rel=False)                                                # pale flecks on the lower flank
    cr.eye = (51, 7, hx('e8d090'))
    fc = mix(flank, (60, 40, 24), 0.2)
    fins = [wave_fold(cr, 3, 52, f, 1, fc, hx('7a5430')), wave_fold(cr, 3, 46, f, 1, fc, hx('7a5430'), up=False)]
    return cr.render(fins)


# ------------------------------------------------------------------ banded killifish 36x24
def banded_killifish(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 14), (11, 9, 15), (16, 8, 15), (22, 8, 16), (27, 9, 15), (30, 10, 14), (31, 11, 13)])
    back, flank, belly = hx('5a6038'), hx('b4b684'), hx('eae8cc')
    cr.shade_smooth([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, region=(0.2, 0.8), dens=7, dark=0.94, light=1.05, seed=103)
    bars(cr, list(range(11, 30, 2)), 28, top=0.1, bot=0.82)                                                  # narrow dark bars
    cr.mark([(x, 10) for x in range(29, 32)], hx('c8c8a0'), keep_shade=True)
    cr.eye = (28, 10, hx('c8a050'))
    fl = FL[f]; fc = mix(hx('7a7c4c'), (236, 246, 244), 0.12)
    fins = [caudal(8, 12, 6, 2.2, 3.5, 'rounded', bend=BEND[f] * 0.7, col=fc, tip_col=hx('a8aa78'), bars=(hx('4a4c2c'), 20)),
            U(cr, 13, 18, [2, 3, 4, 4, 3, 2], slant=1.6, flut=fl, col=fc, tip_col=hx('d0d0a0')),
            D(cr, 12, 17, [2, 3, 3, 3, 2, 2], slant=1.6, flut=-fl, col=fc, tip_col=hx('d0d0a0')),
            D(cr, 22, 25, [2, 3, 2, 2], slant=1.4, flut=fl, col=fc, tip_col=hx('d0d0a0'))]
    return cr.render(fins)


# ------------------------------------------------------------------ black bullhead 50x24
def black_bullhead(f):
    W, H = 50, 24
    cr = Creature(W, H)
    cr.shape([(9, 10, 15), (12, 9, 16), (17, 8, 17), (26, 7, 18), (36, 7, 18), (41, 8, 17), (44, 9, 16), (45, 10, 15)])
    back, flank, belly = hx('2e3220'), hx('5a5a30'), hx('c8c27a')
    cr.shade_smooth([(0, back), (0.4, flank), (0.78, belly)])
    texture(cr, dens=7, seed=104)
    cr.mark_rel([(x, 14) for x in range(16, 40, 3)], 14, 0.8)
    cr.eye = (41, 10, hx('d8d090'))
    fl = FL[f]; fc = hx('4a4a28'); pale = hx('8a8450')
    fins = [caudal(9, 12, 7, 2.2, 4.5, 'truncate', bend=BEND[f] * 0.8, col=fc, tip_col=pale, band=(0.0, 0.25, hx('9a9460'), 0.5)),
            U(cr, 28, 34, [2, 4, 5, 5, 4, 3, 2], slant=1.0, col=fc, tip_col=pale, spiny=True),
            adipose(cr, 12, 17, mix(fc, (50, 50, 30), 0.1), h=1),
            D(cr, 12, 22, [2, 2, 3, 3, 3, 3, 3, 3, 2, 2, 1], slant=1.6, flut=-fl, col=fc, tip_col=pale),
            D(cr, 27, 31, [2, 3, 3, 2, 2], slant=1.2, flut=fl, col=fc, tip_col=pale)]
    pectoral_over(cr, 36, 14, 5, 2, hx('5a5a30'), rim=hx('a0a060'), a=170, flap=fl)
    im = cr.render(fins)
    barbels(im, (45, 12), 4, 4, f % 3, col=(190, 184, 130, 255), spread=1.7)
    return im


# ------------------------------------------------------------------ blackbanded sunfish 36x30
def blackbanded_sunfish(f):
    W, H = 36, 30
    cr = Creature(W, H)
    cr.shape([(8, 12, 18), (11, 9, 21), (15, 7, 24), (21, 6, 25), (26, 6, 25), (29, 8, 23), (31, 10, 21), (32, 12, 19)])
    back, flank, belly = hx('3a3a22'), hx('8a8a48'), hx('c8c88a')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=5, seed=105)
    for x0, w in [(13, 1), (17, 1), (21, 1), (25, 1)]:                                                     # black bars
        t, b = cr.prof[x0]
        cr.mark_rel([(x0, y) for y in range(t + 1, b)], 36, 1.0)
    cr.mark_rel([(30, y) for y in range(11, 19)], 36, 1.0)                                                 # eye bar
    dots(cr, [0.35, 0.55], 4, hx('d8e0b0'), x0=14, x1=27, rel=False)                                        # pale flecks between bars
    cr.eye = (29, 12, hx('c83a22'))
    fl = FL[f]; fc = hx('5a5a30'); pale = hx('b0b070'); dk = darken_lab(fc, 28, 1.0)
    fins = [caudal(8, 15, 6, 2.6, 5.5, 'rounded', bend=BEND[f] * 0.8, col=fc, tip_col=pale, bars=(dk, 20)),
            U(cr, 20, 25, [3, 4, 5, 5, 4, 3], slant=1.0, col=fc, tip_col=pale, spiny=True),
            U(cr, 12, 20, profile('rounded', 9, 8), slant=2.0, flut=fl, col=fc, tip_col=pale, bars=(dk, 25)),
            D(cr, 12, 21, profile('rounded', 10, 8), slant=2.0, flut=-fl, col=fc, tip_col=pale, bars=(dk, 25)),
            D(cr, 25, 29, [3, 4, 5, 4, 3], slant=1.4, flut=fl, col=hx('8a8a48'), tip_col=pale)]
    pectoral_over(cr, 28, 17, 5, 3, hx('9a9a60'), rim=hx('c8c890'), a=140, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ bluespotted sunfish 36x30
def bluespotted_sunfish(f):
    W, H = 36, 30
    cr = Creature(W, H)
    cr.shape([(8, 12, 18), (11, 9, 21), (15, 7, 24), (21, 6, 25), (26, 6, 25), (29, 8, 23), (31, 10, 21), (32, 12, 19)])
    back, flank, belly = hx('1e2430'), hx('34425a'), hx('4a5c64')
    cr.shade_smooth([(0, back), (0.34, flank), (0.78, belly)])
    texture(cr, dens=5, seed=106)
    import random; rg = random.Random(7)
    pts = [(x + rg.choice((0, 0, 1)), int(round(cr.prof[x][0] + (cr.prof[x][1] - cr.prof[x][0]) * (fr + rg.choice((-0.04, 0, 0.04)))))) for fr, xs in [(0.28, range(13, 30, 3)), (0.5, range(14, 30, 4)), (0.7, range(13, 29, 3))] for x in xs if rg.random() > 0.2]
    cr.mark(pts, hx('8ec8d8'), keep_shade=False)                                                             # pale blue spots
    cr.mark([(29, 17), (30, 18)], hx('4a6a74'), keep_shade=False)
    cr.eye = (29, 12, hx('d85a2a'))
    fl = FL[f]; fc = hx('2c3850'); pale = hx('5a7a8a'); dk = darken_lab(fc, 20, 1.0)
    fins = [caudal(8, 15, 6, 2.6, 5.5, 'rounded', bend=BEND[f] * 0.8, col=fc, tip_col=pale, spots=(hx('7ab8c8'), 2, 2)),
            U(cr, 20, 25, [3, 4, 5, 5, 4, 3], slant=1.0, col=fc, tip_col=pale, spiny=True),
            U(cr, 12, 20, profile('rounded', 9, 8), slant=2.0, flut=fl, col=fc, tip_col=pale, spots=(hx('7ab8c8'), 3, 2)),
            D(cr, 12, 21, profile('rounded', 10, 8), slant=2.0, flut=-fl, col=fc, tip_col=pale, spots=(hx('7ab8c8'), 3, 2)),
            D(cr, 25, 29, [3, 4, 5, 4, 3], slant=1.4, flut=fl, col=hx('34425a'), tip_col=pale)]
    pectoral_over(cr, 28, 17, 5, 3, hx('5a7a8a'), rim=hx('9ac8d8'), a=140, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ crucian carp 46x30
def crucian_carp(f):
    W, H = 46, 30
    cr = Creature(W, H)
    cr.shape([(9, 12, 18), (12, 10, 21), (17, 7, 24), (25, 5, 26), (33, 5, 26), (38, 7, 25), (41, 9, 24), (43, 11, 22), (44, 12, 20), (45, 13, 19)])
    back, flank, belly = hx('3c3a1e'), hx('a88640'), hx('d4ba78')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.85), dens=6, dark=0.92, light=1.07, seed=107)
    for x in range(14, 40, 3):                                                                               # big scales: dark crescents
        for k, frac in enumerate((0.2, 0.4, 0.6)):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac)); xx = x + (k % 2) * 1
            cr.mark_rel([(xx, y), (xx + 1, y + 1)], 18, 1.0)
    cr.mark_rel([(15, 15), (15, 16), (16, 16)], 36, 1.0)                                                     # dark spot at the tail base
    cr.eye = (38, 11, hx('c8a050'))
    fl = FL[f]; fc = hx('8a7a3c'); pale = hx('c8a860')
    fins = [caudal(9, 15, 7, 2.2, 6, 'emarginate', bend=BEND[f] * 0.8, col=fc, tip_col=pale),
            U(cr, 14, 33, profile('rounded', 20, 7), slant=2.0, flut=fl, col=fc, tip_col=pale),
            D(cr, 14, 21, profile('rounded', 8, 5), slant=1.8, flut=-fl, col=hx('a88a48'), tip_col=hx('d8b068')),
            D(cr, 27, 32, [3, 4, 5, 5, 4, 3], slant=1.4, flut=fl, col=hx('b09040'), tip_col=hx('e0b070'))]
    return cr.render(fins)


# ------------------------------------------------------------------ european bitterling 36x24
def european_bitterling(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 14), (11, 8, 16), (16, 6, 18), (22, 6, 18), (27, 8, 17), (30, 9, 16), (31, 10, 15)])
    back, flank, belly = hx('4a5a50'), hx('b4bcb4'), hx('ecece4')
    cr.shade_smooth([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, region=(0.15, 0.85), dens=5, dark=0.94, light=1.06, seed=108)
    cr.mark_rel([(x, 11 + (x - 22) // 8 if x > 22 else 11) for x in range(9, 24)], 22, 0.9)                  # iridescent green-blue stripe
    cr.mark([(x, 11) for x in range(10, 22)], hx('7ec8b8'), keep_shade=True)
    cr.eye = (28, 9, hx('d83a22'))
    fl = FL[f]; fc = mix(hx('a0a89c'), (236, 246, 244), 0.25); red = hx('d85a3c')
    fins = [caudal(8, 12, 7, 1.8, 5, 'forked', bend=BEND[f] * 0.8, col=fc, tip_col=hx('c8d0c4')),
            U(cr, 15, 23, [3, 4, 5, 5, 4, 4, 3, 2], slant=1.6, flut=fl, col=fc, tip_col=hx('e0b0a0'), band=(0.0, 0.3, red, 0.55)),
            D(cr, 14, 20, [2, 3, 3, 3, 3, 2], slant=1.6, flut=-fl, col=fc, tip_col=hx('e0b0a0')),
            D(cr, 21, 25, [2, 3, 3, 2, 2], slant=1.4, flut=fl, col=fc, tip_col=hx('e0b0a0'))]
    return cr.render(fins)


# ------------------------------------------------------------------ european eel 66x18
def european_eel(f):
    W, H = 66, 18
    cr = Creature(W, H)
    cr.shape([(2, 9, 9), (6, 8, 10), (12, 7, 11), (34, 6, 12), (50, 6, 12), (57, 6, 12), (61, 7, 11), (62, 8, 10)])
    back, flank, belly = hx('2a2c1e'), hx('6a6a3c'), hx('d8d49a')
    cr.shade_smooth([(0, back), (0.4, flank), (0.74, belly)])
    texture(cr, dens=8, seed=109)
    cr.mark([(x, 10) for x in range(56, 60)], hx('e0dca8'), keep_shade=True)
    cr.mark_rel([(x, 9) for x in range(50, 53)], 30, 0.8)                                                   # gill slit
    cr.eye = (59, 8, hx('e8e4b0'))
    fc = mix(back, (80, 76, 44), 0.3)
    fins = [wave_fold(cr, 3, 56, f, 1, fc, hx('4a4a2a')), wave_fold(cr, 3, 50, f, 1, fc, hx('4a4a2a'), up=False)]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(49, 12), (50, 13)]:                                                                     # small pectoral
        if not px[x, y][3]: px[x, y] = (130, 128, 80, 255)
    return im


# ------------------------------------------------------------------ european perch 48x28
def european_perch(f):
    W, H = 48, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 17), (12, 10, 19), (17, 8, 22), (25, 6, 24), (33, 6, 24), (39, 7, 23), (43, 9, 21), (45, 11, 19), (46, 12, 18)])
    back, flank, belly = hx('3a4a2a'), hx('7a8a3c'), hx('e2dca0')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=5, seed=110)
    bars(cr, [17, 21, 25, 29, 33, 37], 24, top=0.05, bot=0.72)                                              # 6 dark bars
    cr.eye = (42, 11, hx('e8a830'))
    fl = FL[f]; red, orn = hx('c8402a'), hx('d86a30')
    fins = [caudal(9, 14, 7, 2.2, 6, 'emarginate', bend=BEND[f] * 0.8, col=hx('b05a30'), tip_col=red),
            U(cr, 28, 38, profile('rounded', 11, 6), slant=1.0, col=hx('6a7a40'), tip_col=hx('8a9a50'), spiny=True),
            U(cr, 15, 24, profile('rounded', 10, 5), slant=1.8, flut=fl, col=hx('7a8a3c'), tip_col=hx('b0a040')),
            D(cr, 13, 20, [2, 3, 4, 4, 4, 3, 3, 2], slant=1.8, flut=-fl, col=orn, tip_col=red),
            D(cr, 27, 34, [2, 3, 4, 4, 4, 3, 3, 2], slant=1.4, flut=fl, col=orn, tip_col=red)]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(36, 6), (37, 6), (37, 7)]:                                                              # dark blotch at the end of the front dorsal
        if px[x, y][3]: px[x, y] = (30, 40, 24, px[x, y][3])
    return im


SPECIES = {
    'ms_amur_sleeper_swim_40x26_4f.png': (amur_sleeper, 40, 26, 1),
    'ms_asian_swamp_eel_swim_58x16_4f.png': (asian_swamp_eel, 58, 16, 1),
    'ms_banded_killifish_swim_36x24_4f.png': (banded_killifish, 36, 24, 1),
    'ms_black_bullhead_swim_50x24_4f.png': (black_bullhead, 50, 24, 1),
    'ms_blackbanded_sunfish_swim_36x30_4f.png': (blackbanded_sunfish, 36, 30, 1),
    'ms_bluespotted_sunfish_swim_36x30_4f.png': (bluespotted_sunfish, 36, 30, 1),
    'ms_crucian_carp_swim_46x30_4f.png': (crucian_carp, 46, 30, 1),
    'ms_european_bitterling_swim_36x24_4f.png': (european_bitterling, 36, 24, 1),
    'ms_european_eel_swim_66x18_4f.png': (european_eel, 66, 18, 1),
    'ms_european_perch_swim_48x28_4f.png': (european_perch, 48, 28, 1),
}
