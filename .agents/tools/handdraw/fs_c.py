"""forest stream batch 3 (hand-drawn, pf/bw/ac style, ray fins from finkit)."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pfdraw import *
from sp_a import BEND, FL
from sp_d import dots
from fs_b import bars
from finkit import caudal, edge_fin, adipose, ray_fin, pectoral_over, profile


def U(cr, a, b, hs, **k):
    return edge_fin(cr, list(range(a, b + 1)), hs, up=True, **k)


def D(cr, a, b, hs, **k):
    return edge_fin(cr, list(range(a, b + 1)), hs, up=False, **k)


# ------------------------------------------------------------------ muskellunge 80x28
def muskellunge(f):
    W, H = 80, 28
    cr = Creature(W, H)
    cr.shape([(12, 12, 16), (16, 11, 17), (24, 10, 18), (38, 9, 19), (52, 9, 19), (62, 10, 18), (68, 11, 17), (73, 12, 16), (76, 13, 15)])
    back, flank, belly = hx('4a5a34'), hx('9aa476'), hx('dcdcb4')
    cr.shade([(0, back), (0.3, flank), (0.75, belly)])
    texture(cr, dens=8, seed=81)
    bars(cr, [17, 22, 27, 32, 37, 42, 47, 52, 57, 62], 20, top=0.12, bot=0.7)             # dark bars / blotches on the flank
    dots(cr, [0.78], 4, 14, x0=20, x1=60)
    cr.mark_rel([(73, 11), (74, 11), (75, 12)], 36, 0.8)                                  # mouth line
    cr.eye = (71, 11, hx('c8a050'))
    fc, rd = hx('8a8658'), hx('a8603a')
    fl = FL[f]
    fins = [caudal(12, 14, 10, 1.8, 7, 'forked', bend=BEND[f], col=fc, tip_col=rd, bars=(darken_lab(fc, 26, 1.0), 20)),
            U(cr, 19, 30, profile('rounded', 12, 7), slant=2.4, flut=fl, col=fc, tip_col=rd, bars=(darken_lab(fc, 26, 1.0), 25)),
            D(cr, 18, 27, profile('rounded', 10, 6), slant=2.2, flut=-fl, col=fc, tip_col=rd, bars=(darken_lab(fc, 26, 1.0), 25)),
            D(cr, 40, 44, [2, 3, 4, 3, 2], slant=1.6, flut=fl, col=hx('b8a070'), tip_col=hx('c8683a'))]
    pectoral_over(cr, 61, 16, 6, 3, hx('b8a070'), rim=hx('c8683a'), a=170, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ northern hog sucker 48x26
def northern_hog_sucker(f):
    W, H = 48, 26
    cr = Creature(W, H)
    cr.shape([(8, 11, 16), (11, 10, 17), (16, 9, 18), (24, 9, 18), (32, 9, 18), (38, 10, 17), (42, 11, 16), (45, 12, 15)])
    back, flank, belly = hx('4e4a2c'), hx('9a8a50'), hx('d8d0a0')
    cr.shade([(0, back), (0.34, flank), (0.78, belly)])
    texture(cr, dens=6, seed=82)
    bars(cr, [14, 20, 26, 32], 26, top=0.0, bot=0.6)                                      # four dark saddles
    for x in range(12, 40, 3):                                                            # pale-edged scale rows
        t, b = cr.prof[x]; cr.mark_rel([(x, t + (b - t) // 2 + 1), (x + 1, t + (b - t) // 2 + 1)], 10, 1.0)
    cr.mark_rel([(44, 15), (45, 15)], 34, 0.8)                                            # underslung mouth
    cr.eye = (41, 12, hx('c8a050'))
    fc, orange = hx('8a7a46'), hx('d87a38')
    fl = FL[f]
    fins = [caudal(8, 13, 8, 2, 6, 'forked', bend=BEND[f] * 0.8, col=hx('9a5a38'), tip_col=orange, rim=hx('7a3a24')),
            U(cr, 21, 31, profile('falcate', 11, 6), slant=1.8, flut=fl, col=fc, tip_col=hx('a0743c'), band=(0.7, 1.0, orange, 0.6)),
            D(cr, 25, 30, [2, 3, 4, 4, 3, 2], slant=1.4, flut=fl, col=hx('b88a46'), tip_col=orange),
            D(cr, 13, 18, [2, 3, 3, 3, 2, 2], slant=2.0, flut=-fl, col=hx('b88a46'), tip_col=orange)]
    pectoral_over(cr, 38, 15, 6, 3, hx('b88a46'), rim=orange, a=160, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ northern madtom 38x12 (move / idle)
def northern_madtom(f, mode):
    W, H = 38, 12
    cr = Creature(W, H)
    cr.shape([(7, 6, 10), (9, 5, 10), (13, 4, 11), (20, 4, 11), (26, 5, 11), (30, 5, 10), (33, 6, 10)])
    back, flank, belly = hx('4e4228'), hx('8a7a4c'), hx('d6c898')
    cr.shade([(0, back), (0.4, flank), (0.78, belly)])
    texture(cr, dens=7, seed=83)
    cr.mark_rel([(x, 8) for x in range(11, 31, 2)], 16, 1.0)                              # faint lateral dashes
    cr.mark_rel([(x, 5) for x in (14, 18, 22, 26)], 22, 1.0)
    cr.eye = (31, 6, None)
    bend = BEND[f] * 0.6 if mode == 'move' else 0
    fl = FL[f] if mode == 'move' else (FL[f] if f == 1 else 0)
    fc, pale = hx('7a6c40'), hx('d8c890')
    fins = [caudal(8, 8, 6, 1.8, 3.5, 'rounded', bend=bend, col=fc, tip_col=hx('b8a874')),
            U(cr, 21, 25, [2, 3, 3, 3, 2], slant=1.0, col=fc, tip_col=pale),
            adipose(cr, 9, 15, mix(fc, (60, 50, 30), 0.1), h=1),
            D(cr, 10, 15, [1, 2, 2, 2, 1, 1], slant=1.6, flut=fl, col=hx('9a8a58'), tip_col=pale)]
    im = cr.render(fins)
    px = im.load()
    bw = 0 if mode == 'move' else (f % 2)
    for (x, y) in [(34, 9 + bw), (35, 10 + bw), (36, 10 + bw), (34, 10), (35, 11), (33, 8)]:    # whisker barbels
        if 0 <= y < H and not px[x, y][3]: px[x, y] = (232, 220, 170, 255)
    for (x, y) in [(27, 11), (28, 11 + (1 if mode == 'move' and f in (1, 3) else 0))]:           # pectoral spine tip
        if 0 <= y < H and not px[x, y][3]: px[x, y] = (150, 130, 80, 255)
    return im


# ------------------------------------------------------------------ northern studfish 40x26
def northern_studfish(f):
    W, H = 40, 26
    cr = Creature(W, H)
    cr.shape([(8, 10, 14), (10, 9, 15), (15, 8, 16), (22, 8, 16), (28, 8, 16), (32, 9, 15), (35, 10, 14), (37, 11, 13)])
    back, flank, belly = hx('6a6e3a'), hx('b0b480'), hx('e6e4c0')
    cr.shade([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=7, seed=84)
    for row, frac in enumerate((0.38, 0.52, 0.66)):                                        # rows of dark dashes along the flank
        pts = []
        for x in range(11 + row % 2, 33, 3):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac)); pts += [(x, y), (x + 1, y)]
        cr.mark_rel(pts, 26, 0.9)
    cr.mark_rel([(x, 11) for x in range(14, 33)], 14, 0.9)                                 # pale-edged dark lateral stripe
    cr.eye = (34, 10, hx('c8a050'))
    fc, bl = hx('b4b87e'), hx('202418')
    fl = FL[f]
    tail = caudal(8, 12, 6, 2.5, 5.5, 'rounded', bend=BEND[f] * 0.8, col=hx('8a9a6a'), tip_col=hx('c8d4cc'), band=(0.12, 0.55, bl, 0.9))
    fins = [tail,
            U(cr, 13, 22, profile('rounded', 10, 5), slant=1.2, flut=fl, col=hx('a8b878'), tip_col=hx('dce8c0'), bars=(hx('4a5a30'), 22)),
            D(cr, 12, 20, profile('rounded', 9, 4), slant=1.4, flut=-fl, col=hx('a8b878'), tip_col=hx('dce8c0')),
            D(cr, 25, 28, [2, 3, 3, 2], slant=1.4, flut=fl, col=hx('b4b880'), tip_col=hx('e8ecd0'))]
    pectoral_over(cr, 33, 13, 4, 3, hx('b4b880'), rim=hx('dce8c0'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ rainbow darter 32x22 (breeding male)
def rainbow_darter(f):
    W, H = 32, 22
    cr = Creature(W, H)
    cr.shape([(8, 9, 13), (10, 8, 14), (14, 7, 15), (19, 7, 15), (24, 8, 14), (27, 8, 14), (29, 9, 13)])
    back, flank, belly = hx('4a6a3a'), hx('36a8a0'), hx('e88a3a')
    cr.shade([(0, back), (0.3, flank), (0.58, belly)])
    texture(cr, dens=8, seed=85)
    for x in (11, 15, 19, 23):                                                             # orange bars between blue-green bars
        t, b = cr.prof[x]
        cr.mark([(x, y) for y in range(t + 2, b)], hx('e8742e'), keep_shade=True)
    cr.mark([(x, 9 + (x // 3) % 2) for x in range(26, 30)], hx('2e9ad0'), keep_shade=False)  # blue cheek
    cr.eye = (27, 9, hx('d8b040'))
    fl = FL[f]
    blue, org = hx('2a7ac0'), hx('e0642c')
    fins = [caudal(8, 11, 5, 2.2, 4.5, 'truncate', bend=BEND[f] * 0.7, col=org, tip_col=hx('f09a58'), band=(0.45, 0.75, blue, 0.6)),
            U(cr, 20, 25, [3, 4, 4, 4, 3, 2], slant=1.0, col=blue, tip_col=hx('3aa0d8'), band=(0.0, 0.3, org, 0.8), spiny=True),
            U(cr, 12, 19, [3, 4, 5, 5, 5, 4, 3, 2], slant=1.4, flut=fl, col=org, tip_col=hx('e87a38'), band=(0.55, 0.85, blue, 0.7)),
            D(cr, 12, 17, [2, 3, 4, 4, 3, 2], slant=1.4, flut=fl, col=blue, tip_col=hx('3aa8d8'), band=(0.0, 0.3, hx('5ac8d0'), 0.5)),
            D(cr, 20, 22, [2, 3, 2], slant=1.6, flut=-fl, col=blue, tip_col=hx('3aa8d8'))]
    return cr.render(fins)


# ------------------------------------------------------------------ redline darter 32x20
def redline_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    cr.shape([(8, 8, 12), (10, 7, 13), (14, 6, 14), (19, 6, 14), (24, 7, 13), (27, 7, 13), (29, 8, 12)])
    back, flank, belly = hx('565a34'), hx('9a8a50'), hx('d88a48')
    cr.shade([(0, back), (0.3, flank), (0.6, belly)])
    texture(cr, dens=7, seed=86)
    bars(cr, [12, 16, 20, 24], 22, top=0.0, bot=0.5)                                       # dark saddles
    for row, y in enumerate((9, 11)):                                                      # red-orange dashed lines
        cr.mark([(x, y) for x in range(11 + row, 27, 2)], hx('d8482c'), keep_shade=False)
    cr.mark([(28, 11), (28, 12)], hx('d8482c'), keep_shade=False)
    cr.eye = (27, 8, hx('c8a050'))
    fl = FL[f]
    red, org = hx('b8402c'), hx('d8784a')
    fins = [caudal(8, 10, 5, 2.2, 4.5, 'truncate', bend=BEND[f] * 0.7, col=hx('9a6a44'), tip_col=red, spots=(hx('4a3a26'), 2, 2)),
            U(cr, 19, 24, [3, 4, 4, 4, 3, 2], slant=1.0, col=hx('7a6a40'), tip_col=hx('c0643a'), band=(0.55, 0.85, red, 0.8), spiny=True),
            U(cr, 12, 18, [3, 4, 4, 4, 4, 3, 2], slant=1.4, flut=fl, col=hx('a0743c'), tip_col=hx('c8583a'), band=(0.6, 0.9, hx('2a2a20'), 0.5)),
            D(cr, 12, 16, [2, 3, 3, 3, 2], slant=1.4, flut=fl, col=org, tip_col=red),
            D(cr, 21, 24, [2, 3, 3, 2], slant=1.6, flut=-fl, col=org, tip_col=red)]
    return cr.render(fins)


# ------------------------------------------------------------------ river redhorse 62x32
def river_redhorse(f):
    W, H = 62, 32
    cr = Creature(W, H)
    cr.shape([(11, 13, 19), (14, 12, 21), (20, 10, 23), (30, 9, 24), (42, 9, 24), (50, 10, 23), (55, 12, 21), (58, 13, 19), (59, 14, 18)])
    back, flank, belly = hx('7a5e32'), hx('c08a4e'), hx('e8cc98')
    cr.shade([(0, back), (0.3, flank), (0.76, belly)])
    texture(cr, dens=6, seed=87)
    for k, frac in enumerate((0.26, 0.42, 0.58)):                                          # big scales: pale-edged dark crescents
        for x in range(15 + k % 2 * 2, 52, 4):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac)); cr.mark_rel([(x, y), (x + 1, y + 1)], 15, 1.0)
    cr.mark_rel([(58, 17), (59, 17)], 34, 0.8)                                             # mouth
    cr.eye = (55, 14, hx('d89a30'))
    fl = FL[f]
    red, cop = hx('c0442c'), hx('c07a3c')
    fins = [caudal(11, 16, 10, 2.4, 7.5, 'forked', bend=BEND[f], col=hx('b0583a'), tip_col=red, rim=hx('8a2c1c'), rim_v=0.8),
            U(cr, 31, 41, [3, 5, 6, 7, 7, 7, 6, 6, 5, 4, 2], slant=2.4, flut=fl, col=hx('9a6a3c'), tip_col=hx('c05a38'), band=(0.75, 1.0, red, 0.6)),
            D(cr, 36, 41, [2, 3, 4, 4, 3, 2], slant=1.6, flut=fl, col=hx('c88a48'), tip_col=red),
            D(cr, 18, 24, profile('falcate', 7, 5), slant=2.2, flut=-fl, col=hx('c88a48'), tip_col=red)]
    pectoral_over(cr, 52, 18, 7, 3, hx('c88a48'), rim=red, a=170, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ rock bass 44x32
def rock_bass(f):
    W, H = 44, 32
    cr = Creature(W, H)
    cr.shape([(9, 13, 19), (11, 11, 21), (15, 9, 23), (23, 8, 24), (30, 8, 24), (34, 10, 22), (37, 12, 20), (38, 14, 18)])
    back, flank, belly = hx('4a5030'), hx('8c8248'), hx('d6cc98')
    cr.shade([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=5, seed=88)
    for x in range(12, 34, 3):                                                             # rows of dark spots (one per scale)
        for frac in (0.46, 0.62, 0.78):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac)); cr.mark_rel([(x + (1 if frac > 0.5 else 0), y)], 28, 0.9)
    cr.mark_rel([(33, 13), (34, 13), (33, 14), (34, 14), (33, 15)], 40, 0.8)                # opercle spot
    cr.mark_rel([(37, 17), (38, 17)], 30, 0.8)
    cr.eye = (35, 13, hx('c42828'))
    fl = FL[f]
    fc = hx('7a7440'); sp = darken_lab(fc, 26, 1.0)
    fins = [caudal(9, 16, 7, 2.5, 6.5, 'emarginate', bend=BEND[f] * 0.8, col=fc, tip_col=hx('a09250'), spots=(sp, 2, 2)),
            U(cr, 13, 21, profile('rounded', 9, 5), slant=1.2, flut=fl, col=fc, tip_col=hx('a09a58'), spots=(sp, 2, 2)),
            U(cr, 22, 32, [3, 4, 5, 5, 5, 5, 5, 4, 4, 3, 3], slant=0.8, col=hx('6a6a38'), tip_col=hx('8c8650'), spiny=True),
            D(cr, 12, 20, profile('rounded', 9, 4), slant=1.2, flut=fl, col=fc, tip_col=hx('a09a58'), spots=(sp, 2, 2)),
            D(cr, 26, 28, [2, 3, 2], slant=1.6, flut=-fl, col=fc)]
    return cr.render(fins)


# ------------------------------------------------------------------ rosyface shiner 36x24 (breeding male)
def rosyface_shiner(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 14), (10, 9, 15), (14, 8, 15), (20, 8, 15), (26, 9, 15), (29, 9, 14), (31, 10, 14), (32, 11, 13)])
    back, flank, belly = hx('566a44'), hx('c4c8c0'), hx('eee8e4')
    cr.shade([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.8), dens=8, dark=0.93, light=1.06, seed=89)
    cr.mark_rel([(x, 11) for x in range(11, 29)], 18, 0.8)                                  # faint dark lateral stripe
    cr.mark([(x, y) for x in range(27, 33) for y in range(10, 14) if (x, y) in cr.body], hx('e0707a'), keep_shade=True)   # rosy head
    cr.mark([(x, 14) for x in range(10, 16)], hx('e89a8a'), keep_shade=True)
    cr.eye = (30, 10, hx('c8a050'))
    fl = FL[f]
    fins = [caudal(8, 12, 7, 1.8, 5.5, 'forked', bend=BEND[f] * 0.8, col=hx('c88a8a'), tip_col=hx('e8c0b8')),
            U(cr, 18, 24, [3, 5, 6, 6, 5, 3, 2], slant=1.8, flut=fl, col=hx('d07878'), tip_col=hx('e8a0a0'), band=(0.0, 0.35, hx('d8483c'), 0.8)),
            D(cr, 19, 22, [2, 3, 3, 2], slant=1.6, flut=fl, col=hx('d88878'), tip_col=hx('e8a898')),
            D(cr, 11, 15, [2, 3, 3, 3, 2], slant=1.8, flut=-fl, col=hx('d88878'), tip_col=hx('e8a898'))]
    return cr.render(fins)


# ------------------------------------------------------------------ rosyside dace 38x26
def rosyside_dace(f):
    W, H = 38, 26
    cr = Creature(W, H)
    cr.shape([(9, 11, 16), (11, 10, 17), (16, 9, 18), (23, 9, 18), (29, 10, 18), (33, 11, 17), (35, 12, 16), (36, 13, 15)])
    back, flank, belly = hx('4a5238'), hx('9ab4b4'), hx('e8a06a')
    cr.shade([(0, back), (0.3, flank), (0.62, belly)])
    texture(cr, region=(0.15, 0.8), dens=8, dark=0.93, light=1.06, seed=90)
    cr.mark_rel([(x, 12) for x in range(11, 33)], 26, 0.8)                                   # dark lateral band
    cr.mark([(x, 15) for x in range(12, 31)], hx('e8884a'), keep_shade=True)                  # rosy / orange flank under it
    cr.mark([(33, 14), (34, 14), (34, 15)], hx('e0643c'), keep_shade=False)                    # red-orange at the head
    cr.mark_rel([(35, 15), (36, 14)], 32, 0.8)                                                 # oblique mouth
    cr.eye = (33, 12, hx('c8a050'))
    fl = FL[f]
    fins = [caudal(9, 14, 7, 2, 6, 'forked', bend=BEND[f] * 0.8, col=hx('b09a7a'), tip_col=hx('d8c8a8')),
            U(cr, 20, 26, [3, 4, 5, 5, 4, 3, 2], slant=1.6, flut=fl, col=hx('b0a078'), tip_col=hx('d8c8a0'), band=(0.0, 0.3, hx('e0884a'), 0.7)),
            D(cr, 22, 25, [2, 3, 4, 3], slant=1.6, flut=fl, col=hx('e0884a'), tip_col=hx('f0b878')),
            D(cr, 13, 18, [2, 3, 4, 4, 3, 2], slant=1.8, flut=-fl, col=hx('e0984e'), tip_col=hx('f0c080'))]
    return cr.render(fins)


SPECIES = {
    'fs_muskellunge_swim_80x28_4f.png': (muskellunge, 80, 28, 1),
    'fs_northern_hog_sucker_swim_48x26_4f.png': (northern_hog_sucker, 48, 26, 1),
    'fs_northern_madtom_move_38x12_4f.png': (northern_madtom, 38, 12, 2),
    'fs_northern_studfish_swim_40x26_4f.png': (northern_studfish, 40, 26, 1),
    'fs_rainbow_darter_swim_32x22_4f.png': (rainbow_darter, 32, 22, 1),
    'fs_redline_darter_swim_32x20_4f.png': (redline_darter, 32, 20, 1),
    'fs_river_redhorse_swim_62x32_4f.png': (river_redhorse, 62, 32, 1),
    'fs_rock_bass_swim_44x32_4f.png': (rock_bass, 44, 32, 1),
    'fs_rosyface_shiner_swim_36x24_4f.png': (rosyface_shiner, 36, 24, 1),
    'fs_rosyside_dace_swim_38x26_4f.png': (rosyside_dace, 38, 26, 1),
}
