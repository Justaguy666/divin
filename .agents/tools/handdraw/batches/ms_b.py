"""marsh swamp batch 2 (hand-drawn, ray fins from finkit). Head = high x."""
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


# ------------------------------------------------------------------ golden shiner 46x28
def golden_shiner(f):
    W, H = 46, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (12, 10, 19), (17, 8, 22), (25, 6, 23), (33, 6, 23), (38, 8, 23), (41, 10, 22), (43, 12, 20), (44, 13, 19)])
    back, flank, belly = hx('3a4626'), hx('b4a64c'), hx('d4d2a4')
    cr.shade_smooth([(0, back), (0.28, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.85), dens=6, dark=0.93, light=1.07, seed=111)
    for x in range(14, 38, 3):                                                                              # scale crescents
        for k, frac in enumerate((0.25, 0.45)):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac))
            cr.mark_rel([(x + k, y), (x + k + 1, y + 1)], 20, 1.0)
    cr.eye = (38, 11, hx('e8d890'))
    fl = FL[f]; fo = hx('d88a3a'); fy = hx('e8b050')
    fins = [caudal(9, 14, 7, 2, 6.5, 'forked', bend=BEND[f] * 0.8, col=hx('c89a40'), tip_col=hx('e8a050')),
            U(cr, 20, 28, [3, 4, 5, 5, 5, 4, 3, 3, 2], slant=1.8, flut=fl, col=hx('b08a3c'), tip_col=fy),
            D(cr, 14, 25, [2, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2], slant=1.8, flut=-fl, col=fo, tip_col=fy),
            D(cr, 28, 33, [3, 4, 4, 4, 3, 2], slant=1.4, flut=fl, col=fo, tip_col=fy)]
    return cr.render(fins)


# ------------------------------------------------------------------ grass pickerel 52x22
def grass_pickerel(f):
    W, H = 52, 22
    cr = Creature(W, H)
    cr.shape([(8, 9, 13), (12, 8, 14), (18, 7, 15), (28, 6, 16), (38, 6, 16), (44, 7, 15), (48, 8, 14), (49, 9, 13)])
    back, flank, belly = hx('2e3a1e'), hx('6a7a3c'), hx('d6d098')
    cr.shade_smooth([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=6, seed=112)
    for i, x in enumerate(range(14, 42, 4)):                                                                # wavy pale bars between dark ones
        t, b = cr.prof[x]
        pts = [(x + (1 if (y + i) % 3 == 0 else 0), y) for y in range(t + 2, b - 2)]
        cr.mark(pts, hx('b8c488'), keep_shade=True, halo=False)
    cr.mark_rel([(46, y) for y in range(12, 16)], 38, 1.0)                                                   # dark teardrop under the eye
    cr.mark_rel([(45, 11), (44, 11)], 38, 1.0)
    cr.eye = (46, 9, hx('d8b040'))
    fl = FL[f]; fc = hx('9a6a3a'); red = hx('c86a36')
    fins = [caudal(8, 11, 7, 2.2, 5.5, 'forked', bend=BEND[f] * 0.8, col=fc, tip_col=red),
            U(cr, 14, 21, profile('rounded', 8, 5), slant=1.8, flut=fl, col=fc, tip_col=red),
            D(cr, 15, 21, profile('rounded', 7, 4), slant=1.8, flut=-fl, col=fc, tip_col=red),
            D(cr, 30, 34, [2, 3, 3, 3, 2], slant=1.4, flut=fl, col=hx('b08048'), tip_col=red)]
    return cr.render(fins)


# ------------------------------------------------------------------ mandarin fish 54x34
def mandarin_fish(f):
    W, H = 54, 34
    cr = Creature(W, H)
    cr.shape([(10, 14, 21), (13, 12, 24), (19, 9, 27), (27, 8, 28), (36, 8, 28), (43, 9, 27), (48, 11, 25), (50, 13, 23), (51, 14, 21)])
    back, flank, belly = hx('36361a'), hx('8c8236'), hx('c6bd76')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=5, seed=113)
    rg = random.Random(3)
    for i in range(26):                                                                                     # dark blotchy network
        x = rg.randint(14, 42); t, b = cr.prof[x]; y = rg.randint(t + 2, b - 4)
        cr.mark_rel([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)] + ([(x + 2, y)] if i % 2 else []), 30, 1.0)
    for k in range(10):                                                                                     # band from the dorsal through the eye
        cr.mark_rel([(41 + k // 2, 12 - 1 + k)], 34, 1.0)
        cr.mark_rel([(42 + k // 2, 12 - 1 + k)], 34, 1.0)
    cr.eye = (47, 12, hx('e8d078'))
    fl = FL[f]; fc = hx('9a8a38'); pale = hx('d0c068'); dk = darken_lab(fc, 28, 1.0)
    fins = [caudal(10, 17, 8, 3.2, 6, 'rounded', bend=BEND[f] * 0.8, col=fc, tip_col=pale, spots=(dk, 3, 2)),
            U(cr, 24, 38, profile('rounded', 15, 6), slant=0.9, col=fc, tip_col=pale, spiny=True, spots=(dk, 3, 3)),
            U(cr, 14, 24, profile('rounded', 11, 5), slant=1.8, flut=fl, col=fc, tip_col=pale, spots=(dk, 3, 2)),
            D(cr, 13, 22, profile('rounded', 10, 6), slant=1.8, flut=-fl, col=fc, tip_col=pale, spots=(dk, 3, 2)),
            D(cr, 32, 36, [3, 4, 4, 3, 2], slant=1.2, flut=fl, col=hx('b0a040'), tip_col=pale)]
    pectoral_over(cr, 44, 18, 6, 3, hx('b8a850'), rim=hx('e0d080'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ medaka 32x22
def medaka(f):
    W, H = 32, 22
    cr = Creature(W, H)
    cr.shape([(7, 9, 13), (10, 8, 14), (15, 7, 15), (21, 7, 15), (25, 8, 15), (27, 9, 14), (28, 10, 13)])
    back, flank, belly = hx('5a5c38'), hx('b0aa72'), hx('dcd6b0')
    cr.shade_smooth([(0, back), (0.28, flank), (0.7, belly)])
    texture(cr, region=(0.2, 0.8), dens=9, dark=0.95, light=1.05, seed=114)
    cr.mark([(x, 9) for x in range(9, 26)], hx('8a8a58'), keep_shade=True, halo=False)                       # dark back line
    cr.mark([(x, 11) for x in range(10, 25, 2)], hx('f4f0d0'), keep_shade=True, halo=False)
    cr.eye = (26, 9, hx('e8e0a0'))
    fl = FL[f]; fc = mix(hx('c8c8a0'), (236, 246, 244), 0.35)
    fins = [caudal(7, 11, 5, 2.2, 3.5, 'rounded', bend=BEND[f] * 0.7, col=fc, tip_col=hx('e8e4c0')),
            U(cr, 9, 12, [2, 3, 3, 2], slant=1.2, flut=fl, col=fc, tip_col=hx('e8e4c0')),
            D(cr, 10, 21, [1, 2, 3, 3, 3, 3, 3, 3, 2, 2, 1, 1], slant=1.6, flut=-fl, col=fc, tip_col=hx('e8e4c0')),
            D(cr, 21, 24, [2, 2, 2, 2], slant=1.2, flut=fl, col=fc, tip_col=hx('e8e4c0'))]
    return cr.render(fins)


# ------------------------------------------------------------------ ninespine stickleback 34x20
def ninespine_stickleback(f):
    W, H = 34, 20
    cr = Creature(W, H)
    cr.shape([(7, 9, 11), (10, 8, 12), (14, 7, 13), (21, 6, 14), (26, 7, 14), (29, 8, 13), (30, 9, 12)])
    back, flank, belly = hx('3e4a24'), hx('8a8a48'), hx('d8d4a0')
    cr.shade_smooth([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=6, seed=115)
    bars(cr, [11, 15, 19, 23], 22, top=0.05, bot=0.6, wob=True)
    dots(cr, [0.35, 0.5], 4, hx('c8c070'), x0=12, x1=26, rel=False)
    cr.eye = (28, 9, hx('d8c050'))
    fl = FL[f]; fc = mix(hx('8a8a50'), (236, 246, 244), 0.2)
    fins = [caudal(7, 10, 5, 1.6, 3.5, 'truncate', bend=BEND[f] * 0.7, col=fc, tip_col=hx('b8b888')),
            U(cr, 12, 15, [3, 3, 3, 3], slant=0.4, col=hx('6a6a38'), tip_col=hx('9a9a58'), spiny=True),
            U(cr, 16, 19, [3, 3, 3, 3], slant=0.4, col=hx('6a6a38'), tip_col=hx('9a9a58'), spiny=True),
            U(cr, 20, 22, [3, 3, 2], slant=0.4, col=hx('6a6a38'), tip_col=hx('9a9a58'), spiny=True),
            U(cr, 10, 12, [2, 3, 2], slant=1.2, flut=fl, col=fc, tip_col=hx('b8b888')),
            D(cr, 10, 14, [2, 3, 3, 2, 2], slant=1.6, flut=-fl, col=fc, tip_col=hx('b8b888')),
            D(cr, 22, 25, [3, 3, 2, 2], slant=0.6, col=hx('6a6a38'), tip_col=hx('9a9a58'), spiny=True)]
    return cr.render(fins)


# ------------------------------------------------------------------ northern pike 78x26
def northern_pike(f):
    W, H = 78, 26
    cr = Creature(W, H)
    cr.shape([(11, 10, 15), (15, 9, 16), (24, 8, 17), (38, 8, 18), (54, 8, 18), (64, 9, 17), (70, 10, 16), (74, 11, 15), (76, 12, 14)])
    back, flank, belly = hx('2e4020'), hx('6a8040'), hx('dcdcae')
    cr.shade_smooth([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=7, seed=116)
    rg = random.Random(5)
    for r, frac in enumerate((0.3, 0.5, 0.68)):                                                              # rows of pale bean spots
        for x in range(16 + r * 2, 66, 5):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac)) + rg.choice((0, 0, 1))
            cr.mark([(x, y), (x + 1, y)], hx('c8d08c'), keep_shade=True, halo=False)
    for x in range(66, 74):                                                                                  # head: pale dashes on the gill cover
        t, b = cr.prof[x]
        if x % 2 == 0: cr.mark([(x, t + 5)], hx('b8c888'), keep_shade=True, halo=False)
    cr.eye = (71, 10, hx('d8b040'))
    fl = FL[f]; fc = hx('8a6a3a'); red = hx('b8683a'); dk = darken_lab(fc, 26, 1.0)
    fins = [caudal(11, 12, 9, 2.4, 6.5, 'forked', bend=BEND[f], col=fc, tip_col=red, spots=(dk, 3, 3)),
            U(cr, 15, 25, profile('rounded', 11, 6), slant=2.0, flut=fl, col=fc, tip_col=red, spots=(dk, 3, 3)),
            D(cr, 17, 26, profile('rounded', 10, 5), slant=1.8, flut=-fl, col=fc, tip_col=red, spots=(dk, 3, 3)),
            D(cr, 46, 52, [2, 3, 4, 4, 3, 3, 2], slant=1.6, flut=fl, col=hx('a87a44'), tip_col=red)]
    pectoral_over(cr, 60, 16, 6, 3, hx('a87a44'), rim=red, a=160, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ northern redbelly dace 36x24
def northern_redbelly_dace(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 9, 14), (10, 8, 15), (14, 8, 16), (20, 8, 16), (26, 9, 16), (29, 9, 15), (31, 10, 14), (32, 10, 13)])
    back, flank, belly = hx('4a4a24'), hx('b4b070'), hx('e8c050')
    cr.shade_smooth([(0, back), (0.34, flank), (0.68, belly)])
    texture(cr, region=(0.2, 0.7), dens=9, dark=0.92, light=1.06, seed=117)
    cr.mark_rel([(x, 10) for x in range(10, 31)], 32, 0.9)                                                  # dark upper stripe
    cr.mark_rel([(x, 12) for x in range(11, 31)], 28, 0.9)                                                  # fainter lower stripe
    cr.mark([(x, 14) for x in range(12, 30)], hx('e05a2c'), keep_shade=False)                              # red belly
    cr.mark([(x, 15) for x in range(13, 28)], hx('d8441e'), keep_shade=False)
    cr.eye = (30, 9, hx('c8a050'))
    fl = FL[f]; yel = hx('e8c458')
    fins = [caudal(8, 11, 7, 1.8, 5.5, 'forked', bend=BEND[f] * 0.8, col=hx('b8b068'), tip_col=hx('d8c070')),
            U(cr, 17, 22, [3, 5, 5, 5, 3, 2], slant=1.6, flut=fl, col=yel, tip_col=hx('f4dc78'), band=(0.0, 0.3, hx('e06a38'), 0.6)),
            D(cr, 18, 21, [2, 3, 3, 2], slant=1.6, flut=fl, col=yel, tip_col=hx('f4dc78')),
            D(cr, 10, 14, [2, 3, 3, 2, 2], slant=1.8, flut=-fl, col=yel, tip_col=hx('f4dc78'))]
    return cr.render(fins)


# ------------------------------------------------------------------ northern snakehead 62x24
def northern_snakehead(f):
    W, H = 62, 24
    cr = Creature(W, H)
    cr.shape([(9, 10, 14), (12, 9, 15), (18, 8, 16), (30, 7, 17), (44, 7, 17), (52, 8, 16), (57, 9, 15), (59, 10, 14), (60, 11, 13)])
    back, flank, belly = hx('3a3622'), hx('8a7a4a'), hx('d8cc98')
    cr.shade_smooth([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=6, seed=118)
    rg = random.Random(9)
    for i in range(18):                                                                                      # big dark blotches with pale rings
        x = 13 + i * 2 + rg.randint(0, 1); t, b = cr.prof[x]; y = rg.randint(t + 2, b - 3)
        cr.mark_rel([(x, y), (x + 1, y), (x + 1, y + 1), (x + 2, y + 1)], 30, 1.0)
    for k in range(6):                                                                                       # two dark stripes behind the eye
        cr.mark_rel([(50 + k, 11 + k // 3)], 28, 1.0)
    cr.eye = (56, 10, hx('d8b040'))
    fl = FL[f]; fc = hx('6a5a34'); pale = hx('a0905a'); dk = darken_lab(fc, 26, 1.0)
    fins = [caudal(9, 12, 7, 2.2, 4.5, 'rounded', bend=BEND[f] * 0.8, col=fc, tip_col=pale, bars=(dk, 20)),
            U(cr, 12, 52, profile('square', 41, 3), slant=0.3, flut=fl, col=fc, tip_col=pale),
            D(cr, 18, 46, profile('square', 29, 3), slant=0.3, flut=-fl, col=fc, tip_col=pale),
            D(cr, 47, 50, [3, 3, 3, 2], slant=1.2, flut=fl, col=hx('8a7a46'), tip_col=pale)]
    pectoral_over(cr, 51, 15, 5, 3, hx('8a7a46'), rim=hx('b0a060'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ okefenokee pygmy sunfish 30x24
def okefenokee_pygmy_sunfish(f):
    W, H = 30, 24
    cr = Creature(W, H)
    cr.shape([(7, 10, 15), (9, 8, 17), (13, 7, 18), (18, 7, 18), (22, 8, 18), (24, 9, 17), (25, 10, 16)])
    back, flank, belly = hx('1a2030'), hx('2a3a58'), hx('3c4c64')
    cr.shade_smooth([(0, back), (0.34, flank), (0.78, belly)])
    texture(cr, dens=6, seed=119)
    rg = random.Random(2)
    pts = []
    for fr in (0.3, 0.5, 0.68):
        for x in range(10, 23, 3):
            t, b = cr.prof[x]; pts.append((x + rg.choice((0, 1)), int(round(t + (b - t) * fr))))
    cr.mark(pts, hx('7ac8e8'), keep_shade=False)                                                             # blue-white sparkles
    cr.eye = (23, 11, hx('e8f0f8'))
    fl = FL[f]; fc = hx('2a4a78'); edge = hx('6ac0f0')
    fins = [caudal(7, 12, 5, 3, 4.5, 'rounded', bend=BEND[f] * 0.7, col=fc, tip_col=edge, rim=edge, rim_v=0.9),
            U(cr, 11, 20, profile('rounded', 10, 6), slant=1.4, flut=fl, col=fc, tip_col=edge, rim=edge, rim_v=0.9),
            D(cr, 11, 18, profile('rounded', 8, 4), slant=1.4, flut=-fl, col=fc, tip_col=edge, rim=edge, rim_v=0.9),
            D(cr, 20, 23, [3, 3, 3, 2], slant=1.2, flut=fl, col=fc, tip_col=edge)]
    return cr.render(fins)


# ------------------------------------------------------------------ paradise fish 46x30
def paradise_fish(f):
    W, H = 46, 30
    cr = Creature(W, H)
    cr.shape([(9, 12, 17), (12, 10, 19), (17, 8, 22), (25, 8, 23), (32, 8, 23), (37, 9, 22), (40, 11, 20), (41, 12, 18)])
    back, flank, belly = hx('2a4a78'), hx('c85a3a'), hx('e8a070')
    cr.shade_smooth([(0, back), (0.25, flank), (0.7, belly)])
    texture(cr, dens=6, seed=120)
    for x in range(13, 38, 4):                                                                              # blue-white bars alternating with red
        t, b = cr.prof[x]
        cr.mark([(x + (1 if y % 3 == 0 else 0), y) for y in range(t + 1, b - 1)], hx('5a86c0'), keep_shade=True, halo=False)
    cr.mark_rel([(x, 12) for x in range(36, 40)], 30, 1.0)                                                   # dark eye stripe
    cr.mark_rel([(37, y) for y in range(8, 18)], 30, 0.9)
    cr.eye = (38, 12, hx('e8f0f0'))
    fl = FL[f]; red = hx('d04a30'); blue = hx('4a78b8')
    fins = [caudal(10, 14, 9, 2.4, 7, 'lyre', bend=BEND[f] * 0.9, col=red, tip_col=hx('e8a070'), band=(0.0, 0.5, blue, 0.5)),
            U(cr, 16, 30, profile('falcate', 15, 7), slant=1.8, flut=fl, col=hx('c04a38'), tip_col=hx('e8a070'), band=(0.2, 0.7, blue, 0.5)),
            D(cr, 14, 30, profile('falcate', 17, 6), slant=2.2, flut=-fl, col=hx('c04a38'), tip_col=hx('e8a070'), band=(0.2, 0.7, blue, 0.5)),
            D(cr, 32, 37, [3, 5, 7, 7, 5, 3], slant=1.0, flut=fl, col=hx('d85a3c'), tip_col=hx('f0b080'))]
    pectoral_over(cr, 36, 17, 6, 3, hx('d8785a'), rim=hx('f0b080'), a=150, flap=fl)
    return cr.render(fins)


SPECIES = {
    'ms_golden_shiner_swim_46x28_4f.png': (golden_shiner, 46, 28, 1),
    'ms_grass_pickerel_swim_52x22_4f.png': (grass_pickerel, 52, 22, 1),
    'ms_mandarin_fish_swim_54x34_4f.png': (mandarin_fish, 54, 34, 1),
    'ms_medaka_swim_32x22_4f.png': (medaka, 32, 22, 1),
    'ms_ninespine_stickleback_swim_34x20_4f.png': (ninespine_stickleback, 34, 20, 1),
    'ms_northern_pike_swim_78x26_4f.png': (northern_pike, 78, 26, 1),
    'ms_northern_redbelly_dace_swim_36x24_4f.png': (northern_redbelly_dace, 36, 24, 1),
    'ms_northern_snakehead_swim_62x24_4f.png': (northern_snakehead, 62, 24, 1),
    'ms_okefenokee_pygmy_sunfish_swim_30x24_4f.png': (okefenokee_pygmy_sunfish, 30, 24, 1),
    'ms_paradise_fish_swim_46x30_4f.png': (paradise_fish, 46, 30, 1),
}
