"""forest stream batch 4 (hand-drawn, ray fins from finkit, extra marks from marks.py). Head = high x."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from sp_d import dots
from sp_e import blob
from fs_b import bars
from fs_c import U, D
from fs_a import crayfish
from finkit import caudal, edge_fin, adipose, ray_fin, pectoral_over, profile
from marks import ringed_spots, vermiculate, barbels, crosshatch, pale_spots


# ------------------------------------------------------------------ saffron shiner 36x26
def saffron_shiner(f):
    W, H = 36, 26
    cr = Creature(W, H)
    cr.shape([(8, 10, 15), (10, 9, 16), (14, 8, 17), (20, 8, 17), (26, 9, 17), (29, 9, 16), (31, 10, 15), (32, 11, 14)])
    back, flank, belly = hx('5a5430'), hx('d4602c'), hx('f0a848')
    cr.shade([(0, back), (0.28, flank), (0.7, belly)])
    texture(cr, region=(0.2, 0.8), dens=8, dark=0.9, light=1.06, seed=91)
    cr.mark_rel([(x, 11) for x in range(11, 30)], 30, 0.9)                                   # dark lateral band
    cr.mark([(x, 12) for x in range(12, 30)], hx('f4e8c8'), keep_shade=True)                  # pale line under it
    cr.eye = (30, 10, hx('c8a050'))
    fl = FL[f]; yel, org = hx('e8a838'), hx('e0702c')
    fins = [caudal(8, 12, 7, 1.8, 5.5, 'forked', bend=BEND[f] * 0.8, col=hx('d8a040'), tip_col=hx('b88a38')),
            U(cr, 17, 24, [3, 5, 6, 6, 5, 4, 3, 2], slant=1.8, flut=fl, col=yel, tip_col=hx('f0c860'), band=(0.0, 0.3, org, 0.7)),
            D(cr, 19, 22, [2, 3, 3, 2], slant=1.6, flut=fl, col=org, tip_col=yel),
            D(cr, 10, 15, [2, 3, 3, 3, 2, 2], slant=1.8, flut=-fl, col=yel, tip_col=org)]
    return cr.render(fins)


# ------------------------------------------------------------------ brook trout 58x26
def salvelinus_fontinalis(f):
    W, H = 58, 26
    cr = Creature(W, H)
    cr.shape([(11, 10, 16), (14, 9, 17), (20, 8, 19), (30, 7, 20), (42, 7, 20), (48, 8, 19), (52, 9, 18), (55, 10, 17), (56, 11, 16)])
    back, flank, belly = hx('34402a'), hx('6e7c48'), hx('d8602e')
    cr.shade([(0, back), (0.34, flank), (0.68, belly)])
    texture(cr, dens=7, seed=92)
    vermiculate(cr, 15, 47, (0.14, 0.26), col_dl=-26, seed=2)                                 # pale worm marks on the back
    red_pts = [(19, 14), (25, 13), (30, 15), (36, 13), (43, 14), (23, 16), (33, 17), (40, 16)]
    ringed_spots(cr, red_pts, hx('d83a28'), hx('6a98b8'))                                     # red spots with blue halos
    pale_spots(cr, [(16, 12), (20, 11), (25, 11), (30, 11), (35, 11), (40, 11), (45, 12), (46, 15), (49, 12)], hx('e8e0a0'))
    cr.eye = (52, 10, hx('d8c890'))
    fl = FL[f]
    fin = hx('5a5c36'); red = hx('d8502c'); wh = (244, 240, 226); blk = (24, 20, 16)
    fins = [caudal(10, 13, 8, 2.4, 7, 'emarginate', bend=BEND[f], col=hx('7a6a3c'), tip_col=hx('b8583a'), spots=(darken_lab(fin, 22, 1.0), 2, 2)),
            U(cr, 28, 39, profile('rounded', 12, 6), slant=1.8, flut=fl, col=fin, tip_col=hx('7a7040'), spots=(hx('b8b078'), 2, 2)),
            adipose(cr, 14, 17, hx('5a4a2c'), h=1),
            D(cr, 30, 36, [2, 3, 4, 4, 4, 3, 2], slant=1.6, flut=fl, col=red, tip_col=hx('e87a44'), lead=(wh, blk, 'last')),
            D(cr, 15, 22, [2, 3, 4, 4, 4, 3, 3, 2], slant=2.0, flut=-fl, col=red, tip_col=hx('e87a44'), lead=(wh, blk, 'last'))]
    pectoral_over(cr, 49, 15, 6, 3, red, rim=hx('f0b070'), a=170, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ sauger 62x26
def sauger(f):
    W, H = 62, 26
    cr = Creature(W, H)
    cr.shape([(10, 10, 16), (14, 9, 17), (20, 8, 19), (30, 7, 20), (42, 7, 20), (50, 8, 19), (55, 9, 18), (58, 10, 17), (59, 11, 16)])
    back, flank, belly = hx('5a4a2c'), hx('a89058'), hx('e8e4cc')
    cr.shade([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=6, seed=93)
    bars(cr, [17, 24, 31, 38, 45], 24, top=0.0, bot=0.55)                                     # saddles
    dots(cr, [0.5, 0.62], 4, 18, x0=14, x1=50)
    cr.eye = (55, 10, hx('d8e0c0'))
    fl = FL[f]
    fin = hx('8a7a4c'); sp = hx('2e261a')
    fins = [caudal(10, 13, 8, 2.2, 6.5, 'forked', bend=BEND[f], col=fin, tip_col=hx('b0a070'), spots=(sp, 2, 2)),
            U(cr, 38, 48, [3, 5, 6, 7, 7, 6, 6, 5, 4, 3, 2], slant=0.9, flut=fl, col=fin, tip_col=hx('a09060'), spiny=True, spots=(sp, 2, 2)),
            U(cr, 24, 35, profile('rounded', 12, 5), slant=1.6, flut=fl, col=fin, tip_col=hx('a09060'), spots=(sp, 2, 2)),
            D(cr, 38, 43, [2, 3, 4, 4, 3, 2], slant=1.4, flut=fl, col=hx('c8c4a0'), tip_col=hx('e8e4cc')),
            D(cr, 15, 22, [2, 3, 4, 4, 4, 3, 3, 2], slant=2.0, flut=-fl, col=fin, tip_col=hx('a09060'))]
    pectoral_over(cr, 51, 15, 6, 3, hx('a89058'), rim=hx('d8c890'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ smallmouth bass 60x32
def smallmouth_bass(f):
    W, H = 60, 32
    cr = Creature(W, H)
    cr.shape([(11, 13, 20), (14, 11, 22), (20, 9, 24), (30, 8, 25), (42, 8, 25), (50, 9, 24), (55, 11, 22), (58, 13, 20), (59, 14, 19)])
    back, flank, belly = hx('5a4a28'), hx('9a8448'), hx('dcd4a0')
    cr.shade([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, dens=5, seed=94)
    bars(cr, [17, 22, 27, 32, 37, 42, 47], 26, top=0.0, bot=0.78)                              # vertical bars
    cr.mark_rel([(x, 14 + (x - 50) // 3) for x in range(50, 57)], 36, 0.8)                     # cheek stripes from the eye
    cr.mark_rel([(x, 16 + (x - 50) // 3) for x in range(50, 56)], 30, 0.8)
    cr.eye = (53, 12, hx('c83a22'))
    fl = FL[f]
    fin = hx('7a6a3c'); amber = hx('c89a48'); dk = darken_lab(fin, 24, 1.0)
    fins = [caudal(11, 16, 8, 2.6, 7.5, 'emarginate', bend=BEND[f], col=fin, tip_col=amber, band=(0.55, 0.8, dk, 0.55), rim=hx('f0e8c0'), rim_v=0.9),
            U(cr, 37, 48, [3, 4, 5, 6, 6, 6, 5, 5, 4, 3, 3, 2], slant=0.9, col=fin, tip_col=hx('9a8a50'), spiny=True),
            U(cr, 22, 36, profile('rounded', 15, 5), slant=1.6, flut=fl, col=fin, tip_col=hx('9a8a50'), spots=(dk, 3, 2)),
            D(cr, 18, 28, profile('rounded', 11, 5), slant=1.8, flut=-fl, col=fin, tip_col=hx('9a8a50')),
            D(cr, 38, 43, [2, 3, 4, 4, 3, 2], slant=1.4, flut=fl, col=hx('b0a070'), tip_col=hx('d8d0a0'))]
    pectoral_over(cr, 50, 18, 6, 3, hx('a09860'), rim=amber, a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ southern redbelly dace 36x24
def southern_redbelly_dace(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(8, 9, 14), (10, 8, 15), (14, 8, 16), (20, 8, 16), (26, 9, 16), (29, 9, 15), (31, 10, 14), (32, 10, 13)])
    back, flank, belly = hx('5a5c30'), hx('c8cab0'), hx('e0402a')
    cr.shade([(0, back), (0.34, flank), (0.62, belly)])
    texture(cr, region=(0.2, 0.7), dens=9, dark=0.92, light=1.06, seed=95)
    cr.mark_rel([(x, 10) for x in range(10, 31)], 34, 0.9)                                     # upper black stripe
    cr.mark_rel([(x, 12) for x in range(10, 31)], 34, 0.9)                                     # lower black stripe, silver between
    cr.mark([(x, 14) for x in range(11, 31)], hx('f05a38'), keep_shade=False)                  # red belly band
    cr.mark([(x, 15) for x in range(12, 29)], hx('e84028'), keep_shade=False)
    cr.eye = (30, 9, hx('c8a050'))
    fl = FL[f]; yel = hx('e0c050')
    fins = [caudal(8, 11, 7, 1.8, 5.5, 'forked', bend=BEND[f] * 0.8, col=hx('c8b464'), tip_col=hx('a09050')),
            U(cr, 17, 22, [3, 5, 5, 5, 3, 2], slant=1.6, flut=fl, col=yel, tip_col=hx('f0d878'), band=(0.0, 0.3, hx('e05a30'), 0.7)),
            D(cr, 18, 21, [2, 3, 3, 2], slant=1.6, flut=fl, col=yel, tip_col=hx('f0d878')),
            D(cr, 10, 14, [2, 3, 3, 2, 2], slant=1.8, flut=-fl, col=yel, tip_col=hx('f0d878'))]
    return cr.render(fins)


# ------------------------------------------------------------------ stonecat 46x16 (move / idle)
def stonecat(f, mode):
    W, H = 46, 16
    cr = Creature(W, H)
    cr.shape([(8, 6, 13), (10, 5, 14), (14, 4, 15), (21, 4, 15), (29, 4, 15), (34, 5, 15), (38, 6, 14), (41, 7, 13)])
    back, flank, belly = hx('4a4026'), hx('8a7a4c'), hx('d6c892')
    cr.shade([(0, back), (0.4, flank), (0.8, belly)])
    texture(cr, dens=7, seed=96)
    cr.mark_rel([(x, 7) for x in range(14, 36, 2)], 14, 1.0)
    cr.eye = (37, 7, hx('e8dc9c'))
    bend = BEND[f] * 0.6 if mode == 'move' else 0
    fl = FL[f] if mode == 'move' else (FL[f] if f == 1 else 0)
    fc, pale = hx('6a5c36'), hx('b8a874')
    fins = [caudal(9, 9, 7, 2.2, 4.5, 'rounded', bend=bend, col=fc, tip_col=pale),
            adipose(cr, 9, 20, mix(fc, (50, 42, 26), 0.1), h=1),                               # long adipose running into the tail
            U(cr, 28, 33, [2, 3, 4, 4, 3, 2], slant=0.8, col=fc, tip_col=pale),
            D(cr, 10, 17, [1, 2, 2, 2, 2, 2, 1, 1], slant=1.8, flut=fl, col=hx('8a7a4c'), tip_col=pale)]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(32, 12 + (1 if mode == 'move' and f in (1, 3) else 0)), (33, 13)]:         # pectoral spine
        if 0 <= y < H and not px[x, y][3]: px[x, y] = (150, 130, 80, 255)
    barbels(im, (41, 11), 4, 4, 0 if mode == 'move' else (f % 3), spread=1.3)
    return im


# ------------------------------------------------------------------ tangerine darter 42x26
def tangerine_darter(f):
    W, H = 42, 26
    cr = Creature(W, H)
    cr.shape([(9, 11, 15), (11, 10, 16), (16, 9, 17), (24, 9, 17), (32, 9, 17), (36, 10, 16), (39, 11, 15), (40, 12, 14)])
    back, flank, belly = hx('6a5a34'), hx('c8a458'), hx('e8842c')
    cr.shade([(0, back), (0.32, flank), (0.62, belly)])
    texture(cr, dens=7, seed=97)
    for x in range(13, 36, 3):                                                                # row of dark blotches on the lateral line
        cr.mark_rel([(x, 13), (x + 1, 13), (x, 14), (x + 1, 14)], 34, 0.8)
    cr.mark([(x, 16) for x in range(12, 36)], hx('f08a2c'), keep_shade=True)                  # tangerine belly stripe
    cr.mark_rel([(x, 10) for x in range(14, 34, 5)], 20, 1.0)
    cr.eye = (36, 11, hx('c8a050'))
    fl = FL[f]; org = hx('e8822c')
    fins = [caudal(9, 13, 6, 2.2, 5, 'truncate', bend=BEND[f] * 0.7, col=hx('b09a58'), tip_col=hx('d8b060'), band=(0.6, 0.85, org, 0.8)),
            U(cr, 26, 33, [3, 4, 5, 5, 5, 4, 3, 2], slant=0.9, col=hx('9a8a50'), tip_col=hx('c8a458'), band=(0.7, 1.0, org, 0.9), spiny=True),
            U(cr, 17, 25, profile('rounded', 9, 4), slant=1.4, flut=fl, col=hx('a89a58'), tip_col=hx('d0b060'), band=(0.7, 1.0, org, 0.9)),
            D(cr, 21, 24, [2, 3, 3, 2], slant=1.4, flut=fl, col=org, tip_col=hx('f0a850')),
            D(cr, 12, 17, [2, 3, 3, 3, 2, 2], slant=1.8, flut=-fl, col=org, tip_col=hx('f0a850'))]
    pectoral_over(cr, 34, 14, 5, 3, hx('c8a458'), rim=org, a=140, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ tessellated darter 32x20
def tessellated_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    cr.shape([(8, 8, 12), (10, 7, 13), (14, 6, 14), (19, 6, 14), (24, 7, 13), (27, 7, 13), (29, 8, 12)])
    back, flank, belly = hx('6a5c3c'), hx('b09a68'), hx('dcd0a8')
    cr.shade([(0, back), (0.34, flank), (0.74, belly)])
    texture(cr, dens=6, seed=98)
    crosshatch(cr, 11, 27, (0.3, 0.55), dl=26)                                               # W / X tessellation
    cr.mark_rel([(x, 6) for x in (12, 16, 20, 24)], 26, 1.0)
    cr.eye = (27, 8, hx('c8a050'))
    fl = FL[f]; fc = hx('9a8a5c'); sp = darken_lab(fc, 26, 1.0)
    fins = [caudal(8, 10, 5, 2.0, 5, 'fan', bend=BEND[f] * 0.7, col=fc, tip_col=hx('c4b484'), spots=(sp, 2, 2)),
            U(cr, 19, 24, [3, 4, 4, 4, 3, 2], slant=0.9, col=fc, tip_col=hx('b0a070'), spiny=True),
            U(cr, 12, 18, profile('rounded', 7, 4), slant=1.4, flut=fl, col=fc, tip_col=hx('b0a070'), spots=(sp, 2, 2)),
            D(cr, 12, 16, [2, 3, 3, 3, 2], slant=1.6, flut=fl, col=hx('b4a474'), tip_col=hx('d8ccA0')),
            D(cr, 20, 22, [2, 3, 2], slant=1.6, flut=-fl, col=hx('b4a474'))]
    pectoral_over(cr, 25, 12, 5, 4, hx('b8a878'), rim=hx('dcd0a8'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ walleye 66x28
def walleye(f):
    W, H = 66, 28
    cr = Creature(W, H)
    cr.shape([(11, 11, 17), (15, 10, 18), (21, 9, 20), (31, 8, 21), (44, 8, 21), (52, 9, 20), (58, 10, 19), (61, 11, 18), (62, 12, 17)])
    back, flank, belly = hx('4e4428'), hx('a8903e'), hx('ece8d0')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, dens=6, seed=99)
    bars(cr, [18, 26, 34, 42, 50], 22, top=0.0, bot=0.5)                                     # saddles
    cr.eye = (58, 11, hx('e8f0d8'))                                                            # big glassy eye
    cr.extra += [(57, 11, hx('c8d4b0') + (255,)), (57, 12, hx('c8d4b0') + (255,))]
    fl = FL[f]; fin = hx('7a6a3c'); dk = hx('26201a')
    tail = caudal(11, 14, 9, 2.4, 7.5, 'forked', bend=BEND[f], col=fin, tip_col=hx('b09e5c'), spots=(dk, 2, 3))
    for (x, y), (c, a) in list(tail['pxc'].items()):                                           # white tip of the lower lobe
        if y > 14 + 3.5 and x < 11 - 6: tail['pxc'][(x, y)] = (hx('f4f0dc'), 236)
    sp1 = U(cr, 42, 52, [3, 5, 6, 7, 7, 7, 6, 6, 5, 3, 2], slant=0.9, flut=fl, col=hx('8a7c48'), tip_col=hx('a89a60'), spiny=True)
    for (x, y), (c, a) in list(sp1['pxc'].items()):                                            # black blotch at the rear of the spiny dorsal
        if 42 <= x <= 47 and y >= 3: sp1['pxc'][(x, y)] = (darken_lab(c, 30, 1.0), a)
    fins = [tail, sp1,
            U(cr, 26, 38, profile('rounded', 13, 5), slant=1.6, flut=fl, col=hx('8a7c48'), tip_col=hx('a89a60'), spots=(dk, 2, 2)),
            D(cr, 42, 47, [2, 3, 4, 4, 3, 2], slant=1.4, flut=fl, col=hx('c8c0a0'), tip_col=hx('ece8d0')),
            D(cr, 16, 25, [2, 3, 4, 4, 4, 4, 3, 3, 2], slant=2.0, flut=-fl, col=hx('9a8c58'), tip_col=hx('f4f0dc'))]
    pectoral_over(cr, 54, 16, 6, 3, hx('a89a60'), rim=hx('d8c890'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ warpaint shiner 40x28
def warpaint_shiner(f):
    W, H = 40, 28
    cr = Creature(W, H)
    cr.shape([(9, 11, 17), (11, 10, 18), (16, 9, 19), (23, 9, 19), (30, 10, 19), (34, 10, 18), (36, 11, 17), (37, 12, 16)])
    back, flank, belly = hx('566a40'), hx('b8c4b0'), hx('ece8e0')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, region=(0.15, 0.8), dens=8, dark=0.93, light=1.06, seed=100)
    cr.mark_rel([(x, 13) for x in range(11, 33)], 22, 0.8)                                    # faint lateral stripe
    pale_spots(cr, [(x, 12) for x in range(12, 32)], hx('f0f0e0'))
    cr.mark([(33, 13), (34, 13), (33, 14), (34, 14), (33, 15)], hx('e0402a'), keep_shade=False)   # red war paint behind the eye
    cr.mark([(35, 14), (35, 15), (34, 16)], hx('f0883c'), keep_shade=False)
    cr.eye = (34, 11, hx('d8b040'))
    fl = FL[f]; org = hx('e0642c')
    fins = [caudal(9, 14, 7, 2.0, 6, 'forked', bend=BEND[f] * 0.8, col=hx('b0b0a0'), tip_col=hx('8a8a7a')),
            U(cr, 20, 27, [3, 5, 6, 6, 5, 4, 3, 2], slant=1.8, flut=fl, col=hx('a8a898'), tip_col=hx('c8c8b8'), band=(0.0, 0.3, org, 0.6)),
            D(cr, 22, 26, [2, 3, 4, 3, 2], slant=1.6, flut=fl, col=org, tip_col=hx('f09858')),
            D(cr, 12, 17, [2, 3, 3, 3, 2, 2], slant=1.8, flut=-fl, col=hx('b0b0a0'), tip_col=hx('d0d0c0'))]
    return cr.render(fins)


# ------------------------------------------------------------------ white sucker 54x26
def white_sucker(f):
    W, H = 54, 26
    cr = Creature(W, H)
    cr.shape([(10, 11, 16), (13, 10, 17), (18, 9, 18), (28, 9, 18), (38, 9, 18), (44, 10, 17), (48, 11, 16), (51, 12, 15)])
    back, flank, belly = hx('565a34'), hx('b4b490'), hx('eae6d4')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, dens=6, seed=101)
    for x in range(14, 46, 3):                                                                # scale rows
        t, b = cr.prof[x]; cr.mark_rel([(x, t + (b - t) // 2), (x + 1, t + (b - t) // 2 + 1)], 14, 1.0)
    cr.mark([(x, 14) for x in range(18, 44)], hx('d8b4ac'), keep_shade=True)                  # faint pink-lavender sheen
    cr.eye = (47, 12, hx('c8a050'))
    fl = FL[f]; fc = hx('8a8a62')
    fins = [caudal(10, 13, 8, 2.2, 6.5, 'forked', bend=BEND[f], col=hx('8a8a68'), tip_col=hx('aaaa8a')),
            U(cr, 24, 35, profile('square', 12, 5), slant=1.8, flut=fl, col=fc, tip_col=hx('a8a884')),
            D(cr, 26, 31, [2, 3, 4, 4, 3, 2], slant=1.6, flut=fl, col=hx('b4b08c'), tip_col=hx('d4d0b0')),
            D(cr, 12, 17, profile('falcate', 6, 4), slant=2.0, flut=-fl, col=hx('b4b08c'), tip_col=hx('d4d0b0'))]
    pectoral_over(cr, 43, 15, 6, 3, hx('b4b08c'), rim=hx('d4d0b0'), a=150, flap=fl)
    return cr.render(fins)


# ------------------------------------------------------------------ rusty crayfish 52x18 (move / idle)
def rusty_crayfish(f, mode):
    return crayfish(f, mode, 52, 18, (hx('c4905a'), hx('a46a3e'), hx('7a4c2c')), hx('c0804a'), hx('2c2018'), hx('c8a070'), hx('b89868'),
                    big=2, seed=102, spot=([(24, 10), (25, 10), (29, 9), (30, 9), (24, 12), (29, 12)], hx('a8381e')),
                    mottle=[(20, 11), (33, 11), (22, 13)])


SPECIES = {
    'fs_rusty_crayfish_move_52x18_4f.png': (rusty_crayfish, 52, 18, 2),
    'fs_saffron_shiner_swim_36x26_4f.png': (saffron_shiner, 36, 26, 1),
    'fs_salvelinus_fontinalis_swim_58x26_4f.png': (salvelinus_fontinalis, 58, 26, 1),
    'fs_sauger_swim_62x26_4f.png': (sauger, 62, 26, 1),
    'fs_smallmouth_bass_swim_60x32_4f.png': (smallmouth_bass, 60, 32, 1),
    'fs_southern_redbelly_dace_swim_36x24_4f.png': (southern_redbelly_dace, 36, 24, 1),
    'fs_stonecat_move_46x16_4f.png': (stonecat, 46, 16, 2),
    'fs_tangerine_darter_swim_42x26_4f.png': (tangerine_darter, 42, 26, 1),
    'fs_tessellated_darter_swim_32x20_4f.png': (tessellated_darter, 32, 20, 1),
    'fs_walleye_swim_66x28_4f.png': (walleye, 66, 28, 1),
    'fs_warpaint_shiner_swim_40x28_4f.png': (warpaint_shiner, 40, 28, 1),
    'fs_white_sucker_swim_54x26_4f.png': (white_sucker, 54, 26, 1),
}
