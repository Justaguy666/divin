"""marsh swamp batch 3 (hand-drawn, ray fins from finkit, stepped smooth shading). Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from sp_d import dots
from sp_e import blob
from fs_b import bars
from fs_c import U, D
from finkit import caudal, edge_fin, adipose, ray_fin, pectoral_over, profile
from marks import ringed_spots, vermiculate, barbels, crosshatch, pale_spots


# ------------------------------------------------------------------ rudd 46x28
def rudd(f):
    W, H = 46, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 17), (12, 10, 20), (17, 8, 23), (25, 6, 24), (33, 6, 24), (38, 8, 23), (41, 10, 22), (43, 12, 20), (44, 13, 19), (45, 14, 18)])
    back, flank, belly = hx('3a4a2c'), hx('b8a85a'), hx('dcd2a0')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.85), dens=6, dark=0.93, light=1.07, seed=121)
    for x in range(14, 38, 3):
        for k, frac in enumerate((0.3, 0.5, 0.7)):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac))
            cr.mark_rel([(x + k % 2, y), (x + k % 2 + 1, y + 1)], 14, 1.0)
    cr.eye = (39, 12, hx('d84a2a'))
    fl = FL[f]; red = hx('d0402a'); org = hx('e06a38')
    fins = [caudal(9, 15, 7, 2, 6.5, 'forked', bend=BEND[f] * 0.8, col=hx('c0502e'), tip_col=hx('e07a48')),
            U(cr, 22, 30, [3, 4, 5, 5, 5, 4, 3, 3, 2], slant=1.6, flut=fl, col=hx('b04a2c'), tip_col=org),
            D(cr, 17, 27, [2, 3, 4, 4, 4, 4, 3, 3, 3, 2, 2], slant=1.8, flut=-fl, col=red, tip_col=org),
            D(cr, 29, 34, [3, 4, 5, 4, 3, 2], slant=1.4, flut=fl, col=red, tip_col=org)]
    pectoral_over(cr, 36, 17, 5, 2, hx('d86a40'), rim=hx('f0a070'), a=160, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ rosy bitterling 36x24
def rosy_bitterling(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 15), (11, 8, 17), (15, 7, 18), (22, 6, 18), (27, 7, 18), (30, 8, 17), (32, 9, 16), (33, 10, 15)])
    back, flank, belly = hx('2e5a54'), hx('d4607a'), hx('eebcb4')
    cr.shade_smooth([(0, back), (0.28, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.85), dens=7, dark=0.94, light=1.07, seed=122)
    cr.mark([(x, 11 + (1 if x > 24 else 0)) for x in range(12, 30)], hx('5ab8a8'), keep_shade=True, halo=False)   # blue-green posterior stripe
    cr.eye = (30, 10, hx('d84a40'))
    fl = FL[f]; pink = hx('e8a0a0')
    fins = [caudal(8, 12, 6, 2, 5, 'forked', bend=BEND[f] * 0.8, col=hx('d89090'), tip_col=hx('f0c0b8')),
            U(cr, 14, 25, [3, 4, 5, 5, 5, 5, 4, 4, 3, 3, 2, 2], slant=1.4, flut=fl, col=hx('d05a60'), tip_col=hx('f4e8e0'), band=(0.0, 0.4, hx('3a2a30'), 0.5)),
            D(cr, 13, 22, [2, 3, 3, 3, 3, 3, 2, 2, 2, 1], slant=1.6, flut=-fl, col=pink, tip_col=hx('f4e8e0')),
            D(cr, 25, 29, [2, 3, 3, 2, 2], slant=1.2, flut=fl, col=pink, tip_col=hx('f4e8e0'))]
    return cr.render(fins)


# ------------------------------------------------------------------ ruffe 38x24
def ruffe(f):
    W, H = 38, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 15), (11, 8, 17), (15, 6, 18), (22, 5, 19), (28, 6, 19), (32, 8, 18), (34, 10, 17), (35, 11, 16), (36, 12, 15)])
    back, flank, belly = hx('4a4428'), hx('9a8a48'), hx('d8cc90')
    cr.shade_smooth([(0, back), (0.32, flank), (0.72, belly)])
    texture(cr, dens=6, dark=0.9, light=1.06, seed=123)
    dots(cr, [0.18, 0.32, 0.46], 3, hx('2e2a18'), x0=11, x1=33, rel=False)                            # dark spots
    cr.eye = (32, 10, hx('c8c8a0'))
    fl = FL[f]; fc = hx('8a7a40'); tc = hx('c8b868')
    fins = [caudal(8, 12, 6, 2, 5, 'truncate', bend=BEND[f] * 0.7, col=fc, tip_col=tc),
            U(cr, 13, 30, [4, 5, 5, 5, 4, 4, 4, 4, 4, 4, 3, 3, 3, 3, 3, 2, 2, 2], slant=0.6, col=fc, tip_col=tc, spiny=True),
            D(cr, 11, 15, [2, 3, 3, 2, 2], slant=1.4, flut=-fl, col=hx('b8a860'), tip_col=tc),
            D(cr, 27, 31, [2, 3, 3, 2, 2], slant=1.2, flut=fl, col=hx('b8a860'), tip_col=tc)]
    return cr.render(fins)


# ------------------------------------------------------------------ sunbleak 36x24
def sunbleak(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 14), (11, 9, 15), (15, 8, 16), (22, 8, 17), (27, 8, 16), (30, 9, 15), (32, 10, 14), (33, 11, 13)])
    back, flank, belly = hx('4a5a44'), hx('b8c4b4'), hx('eef0e4')
    cr.shade_smooth([(0, back), (0.3, flank), (0.68, belly)])
    texture(cr, region=(0.2, 0.8), dens=8, dark=0.95, light=1.08, seed=124)
    cr.mark_rel([(x, 12) for x in range(11, 30)], 12, 0.8)                                                   # faint lateral line
    cr.eye = (30, 11, hx('e0e0c0'))
    fl = FL[f]; fc = mix(hx('a8b0a0'), (236, 246, 244), 0.25)
    fins = [caudal(8, 12, 6, 1.8, 5, 'forked', bend=BEND[f] * 0.8, col=fc, tip_col=hx('d8dccc')),
            U(cr, 17, 22, [2, 3, 3, 3, 2, 2], slant=1.4, flut=fl, col=fc, tip_col=hx('d8dccc')),
            D(cr, 14, 21, [1, 2, 3, 3, 3, 3, 2, 2], slant=1.6, flut=-fl, col=fc, tip_col=hx('d8dccc')),
            D(cr, 23, 27, [2, 3, 3, 2, 2], slant=1.2, flut=fl, col=fc, tip_col=hx('d8dccc'))]
    return cr.render(fins)


# ------------------------------------------------------------------ tench 50x28
def tench(f):
    W, H = 50, 28
    cr = Creature(W, H)
    cr.shape([(10, 10, 18), (13, 9, 20), (18, 7, 22), (27, 6, 23), (36, 6, 23), (42, 8, 22), (45, 10, 21), (47, 12, 19), (48, 13, 18), (49, 14, 17)])
    back, flank, belly = hx('2e3a1c'), hx('8a8a34'), hx('c4b060')
    cr.shade_smooth([(0, back), (0.32, flank), (0.74, belly)])
    texture(cr, dens=7, dark=0.92, light=1.08, seed=125)
    for x in range(14, 46, 3):
        for k, frac in enumerate((0.3, 0.5, 0.7)):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac))
            cr.mark_rel([(x + k % 2, y), (x + k % 2 + 1, y + 1)], 12, 1.0)
    cr.eye = (43, 11, hx('d84a28'))
    fl = FL[f]; fc = hx('4a4a24'); tc = hx('7a7a3c')
    fins = [caudal(10, 14, 8, 2.4, 7, 'truncate', bend=BEND[f] * 0.7, col=hx('3a4220'), tip_col=hx('8a8a48')),
            U(cr, 23, 33, [3, 5, 6, 6, 6, 6, 5, 4, 3, 3, 2], slant=0.8, col=hx('3a4220'), tip_col=hx('8a8a48')),
            D(cr, 14, 22, [2, 3, 4, 4, 4, 3, 3, 2, 2], slant=1.4, flut=-fl, col=hx('5a5a2a'), tip_col=tc),
            D(cr, 28, 35, [3, 5, 6, 6, 5, 4, 3, 2], slant=1.0, flut=fl, col=hx('4a4a24'), tip_col=hx('8a8a48'))]
    pectoral_over(cr, 40, 16, 5, 3, hx('6a6a30'), rim=hx('a0a060'), a=170, flap=fl)
    im = cr.render(fins)
    barbels(im, (48, 17), 2, 3, f % 3, col=(150, 150, 80, 255), spread=1.0)
    return im


# ------------------------------------------------------------------ three-spined stickleback 34x22
def three_spined_stickleback(f):
    W, H = 34, 22
    cr = Creature(W, H)
    cr.shape([(7, 9, 12), (10, 8, 13), (14, 7, 14), (21, 6, 15), (26, 7, 15), (29, 8, 14), (30, 9, 13), (31, 10, 12)])
    back, flank, belly = hx('4a5a30'), hx('a8b090'), hx('e4e6d4')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=7, dark=0.94, light=1.07, seed=126)
    for i, x in enumerate((13, 17, 21, 25)):
        t, b = cr.prof[x]
        cr.mark_rel([(x + (1 if y % 3 == 0 else 0), y) for y in range(t + 1, t + (b - t) // 2)], 16, 0.8)
    cr.eye = (28, 9, hx('5a9ac0'))
    fl = FL[f]; fc = mix(hx('9aa080'), (236, 246, 244), 0.2); sp = hx('7a8060')
    fins = [caudal(7, 10, 5, 1.6, 3.5, 'truncate', bend=BEND[f] * 0.7, col=fc, tip_col=hx('c8ccb0')),
            U(cr, 12, 14, [3, 4, 3], slant=0.4, col=sp, tip_col=hx('a8ac90'), spiny=True),
            U(cr, 16, 18, [3, 4, 3], slant=0.4, col=sp, tip_col=hx('a8ac90'), spiny=True),
            U(cr, 20, 25, [2, 3, 3, 3, 2, 2], slant=1.0, flut=fl, col=fc, tip_col=hx('c8ccb0')),
            D(cr, 13, 17, [2, 3, 3, 2, 2], slant=1.4, flut=-fl, col=fc, tip_col=hx('c8ccb0')),
            D(cr, 20, 24, [2, 3, 3, 2, 2], slant=1.0, flut=fl, col=fc, tip_col=hx('c8ccb0')),
            D(cr, 21, 23, [4, 5, 4], slant=0.2, col=sp, tip_col=hx('a8ac90'), spiny=True)]
    return cr.render(fins)


# ------------------------------------------------------------------ topmouth gudgeon 36x26
def topmouth_gudgeon(f):
    W, H = 36, 26
    cr = Creature(W, H)
    cr.shape([(8, 10, 16), (11, 9, 18), (15, 8, 19), (22, 7, 20), (27, 8, 20), (30, 9, 19), (32, 11, 18), (33, 12, 17), (34, 13, 16)])
    back, flank, belly = hx('3a4034'), hx('8a8c76'), hx('cfd0bc')
    cr.shade_smooth([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, region=(0.12, 0.88), dens=7, dark=0.93, light=1.06, seed=127)
    for x in range(12, 30, 3):
        for k, frac in enumerate((0.25, 0.42, 0.6)):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac))
            cr.mark_rel([(x + k % 2, y), (x + k % 2 + 1, y + 1)], 18, 1.0)                           # dark scale edges
    cr.eye = (30, 12, hx('c8c8b0'))
    fl = FL[f]; fc = hx('7a7c68'); tc = hx('a8aa94')
    fins = [caudal(8, 13, 6, 2, 5, 'forked', bend=BEND[f] * 0.8, col=fc, tip_col=tc),
            U(cr, 16, 22, [3, 4, 4, 4, 3, 3, 2], slant=1.2, flut=fl, col=fc, tip_col=tc),
            D(cr, 14, 19, [2, 3, 3, 3, 2, 2], slant=1.6, flut=-fl, col=hx('8a8c78'), tip_col=tc),
            D(cr, 24, 28, [2, 3, 3, 2, 2], slant=1.2, flut=fl, col=hx('8a8c78'), tip_col=tc)]
    return cr.render(fins)


# ------------------------------------------------------------------ pumpkinseed 42x30
def pumpkinseed(f):
    W, H = 42, 30
    cr = Creature(W, H)
    cr.shape([(8, 13, 18), (11, 10, 21), (15, 7, 24), (22, 5, 26), (29, 5, 26), (34, 7, 25), (37, 9, 24), (39, 11, 22), (40, 13, 20), (41, 14, 19)])
    back, flank, belly = hx('3a5a34'), hx('8a9a48'), hx('e07a2c')
    cr.shade_smooth([(0, back), (0.3, flank), (0.62, hx('d8962c')), (0.85, belly)])
    texture(cr, region=(0.1, 0.9), dens=6, dark=0.92, light=1.08, seed=128)
    dots(cr, [0.28, 0.42, 0.56], 3, hx('e8a040'), x0=12, x1=30, rel=False)                           # orange spots
    for (x, y) in [(36, 13), (37, 13), (38, 14), (36, 15), (37, 15), (38, 16)]:                          # blue-green cheek lines
        cr.mark([(x, y)], hx('4aa8a0'), keep_shade=True, halo=False)
    cr.mark_rel([(33, y) for y in range(13, 17)], 34, 0.9)                                           # black ear flap
    cr.mark([(34, 14)], hx('e04a30'), keep_shade=False)                                              # red ear spot
    cr.eye = (36, 11, hx('c8402a'))
    fl = FL[f]; fc = hx('8a8a40'); tc = hx('c8c070')
    fins = [caudal(8, 15, 6, 2, 6, 'emarginate', bend=BEND[f] * 0.8, col=hx('b88a3c'), tip_col=hx('e0b868')),
            U(cr, 18, 28, profile('rounded', 11, 5), slant=1.0, col=hx('7a8a3c'), tip_col=hx('c8a040'), spiny=True),
            U(cr, 27, 31, [3, 4, 4, 3, 2], slant=1.4, flut=fl, col=hx('8a9a48'), tip_col=hx('d8b050')),
            D(cr, 13, 19, [2, 3, 4, 4, 3, 2, 2], slant=1.4, flut=-fl, col=hx('d86a2c'), tip_col=hx('f0a050')),
            D(cr, 26, 31, [3, 4, 5, 4, 3, 2], slant=1.2, flut=fl, col=hx('d86a2c'), tip_col=hx('f0a050'))]
    pectoral_over(cr, 33, 18, 6, 3, hx('d89050'), rim=hx('f0c080'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ wels catfish 94x28
def wels_catfish(f):
    W, H = 94, 28
    cr = Creature(W, H)
    cr.shape([(10, 10, 18), (16, 9, 19), (28, 8, 20), (44, 7, 21), (60, 7, 21), (72, 7, 22), (80, 8, 22), (85, 10, 22), (88, 12, 21), (90, 14, 20), (91, 15, 19)])
    back, flank, belly = hx('1e2418'), hx('4a4a2a'), hx('b4aa78')
    cr.shade_smooth([(0, back), (0.4, flank), (0.78, belly)])
    texture(cr, dens=8, dark=0.9, light=1.06, seed=129)
    blotches = [(22, 0.3), (34, 0.5), (46, 0.3), (58, 0.55), (68, 0.35), (78, 0.5)]
    for x, v in blotches:
        t, b = cr.prof[x]; y = int(t + (b - t) * v)
        cr.mark_rel([(x + dx, y + dy) for dx in range(-2, 3) for dy in range(-1, 2)], 14, 0.9)
    cr.eye = (84, 12, hx('c8c070'))
    fl = FL[f]; fc = hx('3a3a22'); tc = hx('6a6a3c')
    fins = [caudal(10, 14, 10, 2.8, 6, 'rounded', bend=BEND[f] * 0.8, col=fc, tip_col=tc),
            U(cr, 70, 74, [2, 3, 3, 2, 1], slant=0.8, col=fc, tip_col=tc),
            D(cr, 18, 66, [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1], slant=1.0, flut=-fl * 0.5, col=hx('4a4a28'), tip_col=tc),
            D(cr, 72, 76, [2, 3, 3, 2, 2], slant=1.0, flut=fl, col=hx('4a4a28'), tip_col=tc)]
    pectoral_over(cr, 74, 18, 7, 3, hx('4a4a2a'), rim=hx('8a8450'), a=170, flap=fl)
    im = cr.render(fins)
    barbels(im, (91, 17), 2, 3, f % 3, col=(74, 74, 42, 255), spread=1.4)                          # two long maxillary barbels
    barbels(im, (90, 20), 3, 2, (f + 1) % 3, col=(150, 140, 100, 255), spread=1.0)                  # short chin barbels
    return im


SPECIES = {
    'ms_pumpkinseed_swim_42x30_4f.png': (pumpkinseed, 42, 30, 1),
    'ms_rosy_bitterling_swim_36x24_4f.png': (rosy_bitterling, 36, 24, 1),
    'ms_rudd_swim_46x28_4f.png': (rudd, 46, 28, 1),
    'ms_ruffe_swim_38x24_4f.png': (ruffe, 38, 24, 1),
    'ms_sunbleak_swim_36x24_4f.png': (sunbleak, 36, 24, 1),
    'ms_tench_swim_50x28_4f.png': (tench, 50, 28, 1),
    'ms_three_spined_stickleback_swim_34x22_4f.png': (three_spined_stickleback, 34, 22, 1),
    'ms_topmouth_gudgeon_swim_36x26_4f.png': (topmouth_gudgeon, 36, 26, 1),
    'ms_wels_catfish_swim_94x28_4f.png': (wels_catfish, 94, 28, 1),
}
