import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import dfin, fin_col, BEND, FL
from sp_b import jit, _phase
from sp_c import line
from PIL import Image


def dots(cr, rows, step, col_or_dl, x0=None, x1=None, rel=True, ck=1.0, stagger=True):
    pts = []
    for k, frac in enumerate(rows):
        for x in range((x0 or cr.x0 + 2) + (k % 2 if stagger else 0), (x1 or cr.x1 - 3), step):
            t, b = cr.prof[x]
            pts.append((x, int(round(t + (b - t) * frac))))
    if rel: cr.mark_rel(pts, col_or_dl, ck)
    else: cr.mark(pts, col_or_dl, keep_shade=False)
    return pts


# ------------------------------------------------------------------ pearl cichlid 40x28 (Geophagus brasiliensis)
def pearl_cichlid(f):
    W, H = 40, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 17), (11, 10, 19), (15, 8, 21), (21, 7, 22), (26, 7, 21), (30, 8, 19), (32, 10, 17), (33, 12, 15), (34, 13, 14)])
    back, flank, belly = hx('76662c'), hx('ceae46'), hx('ead890')
    cr.shade([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=10, seed=31)
    spang = hx('a6d8e6')
    for k, frac in enumerate([0.3, 0.45, 0.6, 0.75]):
        pts = []
        for x in range(11 + k % 2 * 2, 30, 3):
            t, b = cr.prof[x]; pts.append((x, int(round(t + (b - t) * frac))))
        cr.mark(pts, spang, keep_shade=False)
    cr.mark_rel([(19, 13), (20, 13), (19, 14), (20, 14), (21, 14), (20, 15)], 42, 0.8)      # mid-lateral blotch
    cr.mark_rel([(31, 10), (31, 11), (31, 13), (31, 14), (32, 15)], 30, 0.9)                # bar through the eye
    cr.eye = (31, 12, hx('d8a040'))
    fy = hx('d8b45a'); red = hx('d4583c')
    dors = dfin(cr, {x: (3 if x < 16 else 4 if x < 24 else 5) for x in range(12, 29)}, fy, up=True, flut=FL[f], rim=red, rim_s=0.22)
    tail = tail_fin(8, 14, 7, 2.5, 6, fy, edge=hx('e09050'), rim=red, rim_s=0.12, bend=BEND[f] * 0.8)
    anal = dfin(cr, {x: (2 if x < 14 else 4 if x < 18 else 5) for x in range(11, 20)}, fy, up=False, flut=FL[f], rim=red, rim_s=0.22)
    pelv = dfin(cr, {25: 3, 26: 4, 27: 3}, hx('e8c060'), up=False, flut=-FL[f])
    im = cr.render([tail, dors, anal, pelv])
    px = im.load()
    for (x, y) in list(dors['px']) + list(tail['px']) + list(anal['px']):    # blue spangle rows on the fins
        if (x * 3 + y * 5) % 9 == 0 and px[x, y][3]: px[x, y] = spang + (px[x, y][3],)
    return im


# ------------------------------------------------------------------ pike cichlid 48x22 (Crenicichla lepidota)
def pike_cichlid(f):
    W, H = 48, 22
    cr = Creature(W, H)
    cr.shape([(8, 10, 13), (12, 9, 14), (20, 8, 15), (32, 8, 15), (38, 9, 15), (42, 10, 15), (44, 11, 14), (45, 12, 14)])
    back, flank, belly = hx('5c6244'), hx('a8a684'), hx('dcd8c0')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, dens=9, seed=32)
    cr.mark_rel([(x, 11) for x in range(12, 46)] + [(x, 12) for x in range(36, 46)], 24, 1.0)
    cr.mark([(33, 11), (34, 11), (32, 12), (35, 12), (33, 13), (34, 13)], hx('d8b040'), keep_shade=False)   # gold ring
    cr.mark_rel([(33, 12), (34, 12)], 46, 0.6)                                                               # black ocellus
    cr.mark_rel([(9, 11), (10, 11), (9, 12), (10, 12)], 40, 0.7)                                           # tail-base spot
    cr.eye = (42, 11, hx('c84030'))
    cr.extra += [(46, 14, darken_lab(belly, 20, 1.0) + (255,)), (46, 13, darken_lab(back, 8, 1.0) + (255,))]  # projecting lower jaw
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(7, 11, 7, 2, 4.5, fc, edge=hx('c8c4a0'), bend=BEND[f] * 0.8),
            dfin(cr, {x: 2 for x in range(12, 39)}, fc, up=True, flut=FL[f], rim=hx('c86a3c'), rim_s=0.3),
            dfin(cr, {x: 2 for x in range(11, 19)}, fc, up=False, flut=FL[f]),
            dfin(cr, {34: 2, 35: 2}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ pintado 86x28 (Pseudoplatystoma corruscans)
def pintado(f):
    W, H = 86, 28
    cr = Creature(W, H)
    cr.shape([(12, 12, 15), (16, 11, 16), (26, 9, 18), (40, 8, 19), (54, 8, 19), (64, 9, 19), (70, 11, 18), (75, 13, 18), (79, 14, 17), (81, 15, 16)])
    back, flank, belly = hx('6a6458'), hx('c8c6b6'), hx('ecece2')
    cr.shade([(0, back), (0.36, flank), (0.72, belly)])
    texture(cr, dens=10, seed=33)
    spots = [(15, 12), (20, 11), (24, 13), (28, 10), (31, 14), (35, 11), (38, 15), (42, 10), (45, 13), (49, 9), (52, 14), (56, 11),
             (59, 15), (62, 11), (66, 13), (69, 12), (73, 14), (76, 15), (34, 16), (47, 16), (58, 17), (26, 15)]
    pts = []
    for (x, y) in spots: pts += [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
    cr.mark_rel(pts, 32, 0.9)
    cr.eye = (74, 14, None)
    bar = darken_lab(hx('c8c6b6'), 10, 1.0) + (230,)
    wig = [0, 1, 0, -1][f]
    for p in line((78, 17), (66, 22 + (wig > 0))) + line((80, 16), (72, 24)) + line((77, 17), (73, 20)):
        cr.extra.append((p[0], p[1], bar))
    fc = mix(hx('8a8678'), (236, 246, 244), 0.15)
    tail = tail_fin(11, 13, 10, 1.6, 7, fc, edge=hx('aaa696'), fork=2.6, bend=BEND[f] * 0.7)
    dors = dfin(cr, {46: 3, 47: 6, 48: 6, 49: 5, 50: 3}, fc, up=True, flut=FL[f])
    fins = [tail, dors, dfin(cr, {x: 2 for x in range(21, 27)}, fc, up=True),
            dfin(cr, {18: 2, 19: 3, 20: 3, 21: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {40: 2, 41: 3, 42: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in list(tail['px']) + list(dors['px']):
        if (x * 7 + y * 3) % 8 == 0 and px[x, y][3]: px[x, y] = (70, 66, 56, px[x, y][3])
    return im


# ------------------------------------------------------------------ piracanjuba 62x30 (Brycon orbignyanus)
def piracanjuba(f):
    W, H = 62, 30
    cr = Creature(W, H)
    cr.shape([(10, 13, 17), (14, 12, 18), (20, 9, 21), (30, 8, 22), (40, 8, 22), (48, 9, 21), (53, 11, 19), (56, 13, 17), (57, 14, 16)])
    back, flank, belly = hx('686a3a'), hx('c2c2a2'), hx('ecebe0')
    cr.shade([(0, back), (0.32, flank), (0.72, belly)])
    texture(cr, dens=9, seed=34)
    cr.mark_rel([(18, 10), (24, 9), (29, 10), (35, 9), (41, 10), (46, 11), (21, 12), (32, 12), (38, 11)], 26, 1.0)
    cr.mark_rel([(47, 12), (48, 12), (49, 12), (47, 13), (48, 13), (49, 13), (48, 14)], 34, 0.9)              # humeral blotch
    cr.eye = (53, 13, hx('c8a050'))
    red = hx('d0402c'); fc = fin_col(flank, 0.3)
    fins = [tail_fin(9, 15, 9, 1.8, 7, red, edge=hx('e07a58'), fork=2.6, bend=BEND[f]),
            dfin(cr, {33: 3, 34: 5, 35: 5, 36: 4, 37: 3, 38: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {16: 2}, red, up=True),
            dfin(cr, {x: (3 if x < 20 else 2) for x in range(15, 25)}, red, up=False, flut=FL[f], edge=hx('e07a58')),
            dfin(cr, {40: 2, 41: 3, 42: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for i in range(1, 8):
        y = int(round(15 + BEND[f] * (i / 9) ** 1.5)); x = 9 - i
        if px[x, y][3]: px[x, y] = (70, 34, 24, px[x, y][3])
    return im


# ------------------------------------------------------------------ piraputanga 56x28 (Brycon hilarii)
def piraputanga(f):
    W, H = 56, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (13, 11, 17), (19, 9, 19), (28, 8, 20), (38, 8, 20), (45, 9, 19), (49, 11, 17), (52, 13, 15)])
    back, flank, belly = hx('566878'), hx('c2ccd0'), hx('eef2f2')
    cr.shade([(0, back), (0.32, flank), (0.7, belly)])
    texture(cr, region=(0.2, 0.7), dens=6, dark=0.92, light=1.06, seed=35)       # fine silver scales
    line_pts = []
    for x in range(10, 34):
        t, b = cr.prof[x]; line_pts.append((x, int(round(t + (b - t) * 0.52))))
    cr.mark_rel(line_pts, 28, 1.0)
    cr.mark_rel([(42, 11), (43, 11), (42, 12)], 22)
    cr.eye = (49, 12, hx('c8a050'))
    red = hx('d4402e'); fc = fin_col(flank, 0.3)
    fins = [tail_fin(8, 14, 8, 1.6, 6.5, red, edge=hx('e47a5c'), fork=2.6, bend=BEND[f]),
            dfin(cr, {30: 3, 31: 4, 32: 4, 33: 3, 34: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 2}, red, up=True),
            dfin(cr, {x: 2 for x in range(14, 23)}, fc, up=False, flut=FL[f], rim=hx('d8a040'), rim_s=0.3),
            dfin(cr, {36: 2, 37: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for i in range(1, 7):
        y = int(round(14 + BEND[f] * (i / 8) ** 1.5)); x = 8 - i
        if px[x, y][3]: px[x, y] = (64, 34, 30, px[x, y][3])
    return im


# ------------------------------------------------------------------ redbreast sunfish 44x32 (Lepomis auritus)
def redbreast_sunfish(f):
    W, H = 44, 32
    cr = Creature(W, H)
    cr.shape([(9, 13, 19), (11, 11, 21), (15, 9, 23), (22, 8, 24), (28, 8, 23), (32, 10, 22), (35, 12, 21), (37, 14, 19), (38, 15, 17)])
    back, flank, belly = hx('5a6038'), hx('a69452'), hx('e07a3a')
    cr.shade([(0, back), (0.3, flank), (0.62, belly)])
    texture(cr, dens=9, seed=36)
    cr.mark([(14, 13), (18, 11), (21, 15), (16, 17), (24, 12), (26, 16), (20, 19)], hx('d86a3c'), keep_shade=True)   # coral flank spots
    cr.mark_rel([(x, 13) for x in range(26, 31)] + [(x, 14) for x in range(25, 31)], 42, 0.7)                     # long black ear flap
    cr.mark([(31, 16), (32, 16), (33, 17), (31, 18), (32, 18)], hx('4cb8c8'), keep_shade=False)                    # turquoise cheek streaks
    cr.eye = (33, 13, hx('c84030'))
    fc = mix(hx('8a8048'), (236, 246, 244), 0.15); orange = hx('e08848')
    fins = [tail_fin(8, 16, 7, 2.5, 6, fc, edge=hx('c89a58'), fork=1.4, bend=BEND[f] * 0.8),
            dfin(cr, {x: 3 for x in range(22, 29)}, fc, up=True, flut=0),
            dfin(cr, {x: (4 if x > 15 else 3) for x in range(13, 22)}, fc, up=True, flut=FL[f]),
            dfin(cr, {x: (2 if x < 13 else 4) for x in range(11, 19)}, orange, up=False, flut=FL[f]),
            dfin(cr, {26: 3, 27: 4, 28: 3}, orange, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ sailfin molly 40x32 (Poecilia latipinna male)
def sailfin_molly(f):
    W, H = 40, 32
    cr = Creature(W, H)
    cr.shape([(8, 16, 20), (10, 15, 21), (14, 13, 23), (20, 12, 23), (26, 13, 22), (30, 15, 21), (32, 17, 19), (33, 18, 18)])
    back, flank, belly = hx('6a6840'), hx('aaa274'), hx('dcd8b6')
    cr.shade([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=10, seed=37)
    dots(cr, [0.32, 0.55, 0.75], 3, 24, x0=10, x1=29)
    cr.eye = (30, 17, hx('c8a050'))
    fc = mix(hx('8a8656'), (236, 246, 244), 0.18); amber = hx('e0a040')
    sail = {x: max(2, 10 - abs(x - 18) // 2 - (x - 22 if x > 22 else 0) // 2) for x in range(11, 29)}
    dors = dfin(cr, sail, fc, up=True, flut=FL[f], rim=amber, rim_s=0.15)
    tail = tail_fin(7, 18, 6, 3, 6, fc, edge=amber, rim=amber, rim_s=0.15, bend=BEND[f] * 0.7)
    fins = [tail, dors,
            dfin(cr, {14: 2, 15: 3, 16: 3, 17: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {22: 2, 23: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in dors['px']:      # rows of dark dots on the sail
        yy = y
        if (x % 4 == 1 and y % 3 == 0) and px[x, yy][3] and dors['px'][(x, y)] > 0.25: px[x, yy] = (82, 76, 52, px[x, yy][3])
    return im


# ------------------------------------------------------------------ seminole killifish 40x26 (Fundulus seminolis)
def seminole_killifish(f):
    W, H = 40, 26
    cr = Creature(W, H)
    cr.shape([(8, 11, 14), (11, 10, 15), (17, 9, 16), (24, 9, 16), (30, 10, 15), (33, 11, 14), (34, 11, 13), (35, 11, 12)])
    back, flank, belly = hx('786e46'), hx('b8b088'), hx('e8e4d0')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, dens=8, seed=38)
    dots(cr, [0.4, 0.68], 3, 22, x0=10, x1=22)
    cr.eye = (31, 11, hx('c8a050'))
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(7, 12, 6, 2.5, 4.5, fc, edge=darken_lab(fc, 18, 1.0), bend=BEND[f] * 0.8),
            dfin(cr, {12: 2, 13: 3, 14: 3, 15: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {12: 2, 13: 3, 14: 3, 15: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {22: 2, 23: 2}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ pantanal crab 38x20, front view, rows move / idle / wave
def pantanal_crab(f, mode):
    W, H = 38, 20
    cr = Creature(W, H)
    cr.shape([(9, 9, 12), (11, 7, 13), (14, 6, 14), (19, 5, 14), (24, 6, 14), (27, 7, 13), (29, 9, 12)])
    back, mid, low = hx('a8341e'), hx('d4502e'), hx('8a2a1a')
    cr.shade([(0, back), (0.3, mid), (0.8, low)], light=[(0, 0.95), (0.12, 1.1), (0.4, 1.0), (0.75, 0.9)])
    texture(cr, region=(0.1, 0.7), dens=7, dark=0.86, seed=39)
    cr.mark_rel([(17, 8), (18, 9), (21, 9), (22, 8)], 18, 1.0)        # carapace grooves
    cr.eye = None
    leg = darken_lab(hx('b03c22'), 10, 1.0) + (255,)
    joint = darken_lab(hx('b03c22'), 22, 1.0) + (255,)
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    # eyes on short stalks
    eyes = []
    up = 1 if (mode == 'idle' and f in (1, 2)) else 0            # idle: eye stalks lift and drop (alert)
    for ex in (16, 23):
        eyes += [(ex, 4, joint), (ex, 3 - up, joint), (ex, 3 - up, (24, 16, 12, 255)), (ex, 2 - up, (238, 226, 210, 255))]
    # four jointed walking legs each side: knee up-out, foot on the floor (y = H-1)
    legs = []
    front = darken_lab(hx('c84a2a'), 0, 1.0) + (255,); frontd = darken_lab(hx('c84a2a'), 16, 1.0) + (255,)
    back_ = darken_lab(hx('a83a20'), 10, 1.0) + (255,); backd = darken_lab(hx('a83a20'), 24, 1.0) + (255,)
    knees = [(8, 7), (6, 9), (4, 11), (3, 13)]
    feet = [8, 5, 2, 0]
    for i in range(4):
        dx = ph if i % 2 == 0 else -ph
        lc, dc = (front, frontd) if i % 2 else (back_, backd)
        k = knees[i]
        for (x, y) in line((10, 9 + i), k):
            legs += [(x, y, lc), (x, y + 1, dc)]                     # thick upper segment (merus)
        dn = line(k, (feet[i] + dx, 19))
        for j, (x, y) in enumerate(dn):
            legs.append((x, y, lc))
            if j < len(dn) * 0.6: legs.append((x - 1, y, dc))          # thick upper half, slim tip
    for (x, y, c) in legs:
        cr.extra.append((x, y, c)); cr.extra.append((37 - x, y, c))
    # claws: arm + palm (orange-red) with dark fingertips; in 'wave' only the claws lift
    lift = [0, 1, 3, 1][f] if mode == 'wave' else 0
    claw, clawl, clawd, tip = hx('f08a4c'), hx('fcc08a'), hx('c85a30'), hx('3a1a12')
    def claw_pts(side):
        # big palm 5x3 held in front, below the carapace rim, fingers pointing to the middle
        x0 = 9 if side < 0 else 24
        pts = []
        for dx in range(5):
            for dy in range(3):
                c = clawl if dy == 0 else claw if dy == 1 else clawd
                if (dx in (0, 4)) and dy != 1: continue
                pts.append((x0 + dx, 14 + dy, c))
        xi = x0 + 5 if side < 0 else x0 - 1
        xt = xi + (1 if side < 0 else -1)
        o = 1 if (mode == 'idle' and f == 2) else 0
        pts += [(xi, 14 - o, claw), (xi, 16, clawd), (xt, 14 - o, tip), (xt, 16, tip)]
        return [(x, y - lift, c) for (x, y, c) in pts]
    for side in (-1, 1):
        pts = claw_pts(side); S = {(x, y) for (x, y, _) in pts}
        ring = {(x + dx, y + dy) for (x, y) in S for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} - S
        for (x, y) in ring:
            if 0 <= y < 19: cr.extra.append((x, y, darken_lab(hx('b03c22'), 26, 1.0) + (255,)))
        for (x, y, c) in pts: cr.extra.append((x, y, c + (255,)))
    for p in eyes: cr.extra.append(p)
    return cr.render([])


# ------------------------------------------------------------------ rasp elimia 30x16 (move / idle)
def rasp_elimia(f, mode):
    W, H = 30, 16
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    px = im.load()
    creep = [0, 1, 1, 0][f] if mode == 'move' else 0
    tw = [0, 1, 0, -1][f] if mode == 'idle' else [0, 0, 1, 0][f]
    foot, footl, footd, footo = hx('c4bcac'), hx('dcd6c8'), hx('9e9686'), hx('6a6256')
    # foot: long sole on the floor, rounded front that creeps 1 px when moving
    sole = {}
    for x in range(6, 25 + creep):
        for y in (13, 14, 15):
            if (x == 6 and y == 13) or (x == 24 + creep and y == 13): continue
            sole[(x, y)] = footl if y == 13 else foot if y == 14 else footd
    # neck + head rising from under the shell aperture to the front
    for (x, y) in [(18, 12), (19, 12), (20, 12), (21, 12), (22, 12), (23, 12), (20, 11), (21, 11), (22, 11), (23, 11), (24, 11), (24, 12)]:
        sole[(x + creep, y)] = footl if y == 11 else foot
    for (x, y), c in sole.items():
        edge = any((x + dx, y + dy) not in sole for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        px[x, y] = (darken_lab(c, 24, 0.9) if edge and y != 15 else c) + (255,)
    for x in range(6, 25 + creep): px[x, 15] = footo + (255,)
    px[24 + creep, 11] = (24, 18, 14, 255)                         # eye at the tentacle base
    for p in line((25 + creep, 11), (29, 7 + tw)) + line((24 + creep, 10), (26, 6 - tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = footd + (235,)
    # turreted shell, apex up-left, base (aperture) resting on the foot behind the neck
    ax, ay, bx, by = 2.5, 1.5, 15.0, 9.5
    L = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L
    olive, olive_l, olive_d = hx('8a7a46'), hx('b6a66a'), hx('54482a')
    shell = {}
    for y in range(H):
        for x in range(W):
            t = ((x + 0.5 - ax) * ux + (y + 0.5 - ay) * uy) / L
            d = (x + 0.5 - ax) * (-uy) + (y + 0.5 - ay) * ux
            if not (0 <= t <= 1.12) or y > 13: continue
            r = 0.7 + 4.3 * min(t, 1.0) - (2.2 * (t - 1.0) / 0.12 if t > 1.0 else 0)
            if abs(d) <= r:
                v = (d / max(r, 0.5) + 1) / 2
                c = olive_l if v < 0.3 else olive if v < 0.72 else olive_d
                if (t * L) % 3.0 < 0.8: c = darken_lab(c, 16, 1.0)                 # sutures between whorls
                elif int(t * L * 2 + d) % 3 == 0: c = darken_lab(c, 8, 1.0)       # axial ribs
                shell[(x, y)] = c
    for (x, y), c in shell.items():
        edge = any((x + dx, y + dy) not in shell for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        px[x, y] = (darken_lab(c, 26, 0.9) if edge else c) + (255,)
    for (x, y) in [(16, 12), (17, 12), (17, 11)]:                    # dark aperture lip where the neck comes out
        px[x, y] = hx('2c2418') + (255,)
    for (x, y) in [(8, 13), (9, 13), (9, 12)]:                      # tear-drop operculum on the rear foot
        px[x, y] = hx('6a4a28') + (255,)
    return im


SPECIES = {
    'cs_pearl_cichlid_swim_40x28_4f.png': (pearl_cichlid, 40, 28, 1),
    'cs_pike_cichlid_swim_48x22_4f.png': (pike_cichlid, 48, 22, 1),
    'cs_pintado_swim_86x28_4f.png': (pintado, 86, 28, 1),
    'cs_piracanjuba_swim_62x30_4f.png': (piracanjuba, 62, 30, 1),
    'cs_piraputanga_swim_56x28_4f.png': (piraputanga, 56, 28, 1),
    'cs_redbreast_sunfish_swim_44x32_4f.png': (redbreast_sunfish, 44, 32, 1),
    'cs_sailfin_molly_swim_40x32_4f.png': (sailfin_molly, 40, 32, 1),
    'cs_seminole_killifish_swim_40x26_4f.png': (seminole_killifish, 40, 26, 1),
    'cs_pantanal_crab_move_38x20_4f.png': (pantanal_crab, 38, 20, 3),
    'cs_rasp_elimia_move_30x16_4f.png': (rasp_elimia, 30, 16, 2),
}
