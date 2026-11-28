"""forest stream batch 2 (hand-drawn, pf/bw/ac style)."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import dfin, fin_col, BEND, FL
from sp_c import line
from sp_d import dots
from sp_e import blob
from PIL import Image


def bars(cr, xs, dl, ck=1.0, top=0.1, bot=0.85, wob=True):
    for i, x0 in enumerate(xs):
        t, b = cr.prof[x0]
        pts = []
        for y in range(t + 1, b):
            v = (y - t) / max(1, b - t)
            if top <= v <= bot: pts.append((x0 + ((1 if (y + i) % 4 == 0 else 0) if wob else 0), y))
        cr.mark_rel(pts, dl, ck)


# ------------------------------------------------------------------ fallfish 56x30
def fallfish(f):
    W, H = 56, 30
    cr = Creature(W, H)
    cr.shape([(10, 13, 17), (14, 12, 18), (20, 10, 21), (30, 9, 22), (40, 9, 21), (46, 10, 20), (49, 12, 19), (51, 13, 17), (52, 14, 16)])
    back, flank, belly = hx('5a5e3c'), hx('c0b896'), hx('ece6d8')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    for x in range(14, 46, 3):                                                      # big scales with dark crescents (upper side)
        for k, frac in enumerate((0.22, 0.38)):
            t, b = cr.prof[x]; y = int(round(t + (b - t) * frac)); xx = x + k
            cr.mark_rel([(xx, y), (xx + 1, y + 1)], 18, 1.0)
    texture(cr, region=(0.4, 0.75), dens=6, dark=0.93, light=1.06, seed=61)
    cr.eye = (48, 13, hx('c8a050'))
    fc = mix(hx('7e7e5a'), (236, 246, 244), 0.22)
    fins = [tail_fin(9, 15, 9, 1.8, 7, fc, edge=hx('b8b494'), fork=3, bend=BEND[f]),
            dfin(cr, {28: 3, 29: 5, 30: 5, 31: 4, 32: 3}, fc, up=True, flut=FL[f]),
            dfin(cr, {18: 2, 19: 3, 20: 3, 21: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {31: 2, 32: 3, 33: 2}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ fantail darter 34x22
def fantail_darter(f):
    W, H = 34, 22
    cr = Creature(W, H)
    cr.shape([(9, 10, 13), (12, 9, 14), (17, 8, 14), (23, 8, 14), (27, 9, 14), (29, 10, 13), (30, 11, 12)])
    back, flank, belly = hx('6a5a38'), hx('b49c6c'), hx('e6dcc0')
    cr.shade([(0, back), (0.34, flank), (0.74, belly)])
    texture(cr, dens=6, seed=62)
    bars(cr, [11, 14, 17, 20, 23], 18)
    cr.eye = (27, 10, hx('c8a050'))
    fc = mix(hx('a08a5a'), (236, 246, 244), 0.2)
    tail = tail_fin(8, 11, 6, 2.6, 4.5, fc, edge=hx('c8b488'), bend=BEND[f] * 0.7)
    d1 = dfin(cr, {x: 2 for x in range(19, 25)}, fc, up=True, flut=0)
    fins = [tail, d1, dfin(cr, {12: 3, 13: 4, 14: 4, 15: 3, 16: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {12: 2, 13: 2, 14: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {22: 2, 23: 3, 24: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in tail['px']:                                                      # fan tail crossed by dark bands
        if x % 2 == 0 and px[x, y][3]: px[x, y] = darken_lab(px[x, y][:3], 24, 1.0) + (px[x, y][3],)
    for x in range(19, 25, 2):                                                     # pale knobs on the spine tips
        t, b = cr.prof[x]
        if px[x, t - 2][3]: px[x, t - 2] = (244, 232, 190, 255)
    return im


# ------------------------------------------------------------------ greenside darter 36x24
def greenside_darter(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 14), (12, 10, 15), (18, 9, 16), (24, 9, 16), (28, 10, 15), (30, 11, 14), (31, 12, 13)])
    back, flank, belly = hx('4e5e30'), hx('9aae68'), hx('dce4b8')
    cr.shade([(0, back), (0.34, flank), (0.74, belly)])
    texture(cr, dens=6, seed=63)
    for i, x0 in enumerate([12, 15, 18, 21, 24]):                                  # five dark green V-blotches
        cr.mark_rel([(x0, 12), (x0 + 1, 13), (x0 + 2, 12), (x0 + 1, 14), (x0, 11), (x0 + 2, 11)], 22, 1.1)
    cr.eye = (28, 11, hx('c8a050'))
    green, greenE = hx('5aa83a'), hx('8cd060')
    fins = [tail_fin(8, 12, 6, 1.8, 4.5, green, edge=greenE, bend=BEND[f] * 0.7),
            dfin(cr, {x: 3 for x in range(19, 25)}, green, up=True, flut=0, edge=greenE),
            dfin(cr, {13: 3, 14: 3, 15: 3, 16: 2}, green, up=True, flut=FL[f], edge=greenE),
            dfin(cr, {13: 2, 14: 2, 15: 2}, green, up=False, flut=FL[f], edge=greenE),
            dfin(cr, {22: 3, 23: 4, 24: 3}, green, up=False, flut=-FL[f], edge=greenE)]
    return cr.render(fins)


# ------------------------------------------------------------------ logperch 46x24
def logperch(f):
    W, H = 46, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 14), (12, 10, 15), (18, 9, 16), (28, 9, 16), (35, 9, 15), (39, 10, 15), (41, 11, 14), (43, 12, 13)])
    back, flank, belly = hx('7a7438'), hx('d8c86a'), hx('f0ead0')
    cr.shade([(0, back), (0.34, flank), (0.74, belly)])
    texture(cr, dens=9, seed=64)
    for i, x0 in enumerate(range(11, 38, 3)):                                      # tiger bars, long and short alternating
        t, b = cr.prof[x0]
        ylim = b - 1 if i % 2 == 0 else int(t + (b - t) * 0.6)
        cr.mark_rel([(x0, y) for y in range(t + 1, ylim)], 30, 0.9)
    cr.eye = (39, 11, hx('c8a050'))
    fc = mix(hx('a89a5a'), (236, 246, 244), 0.25)
    d1 = dfin(cr, {x: 3 for x in range(24, 31)}, fc, up=True, flut=0, rim=hx('d87a3c'), rim_s=0.35)
    fins = [tail_fin(8, 12, 6, 1.6, 4.5, fc, edge=hx('c4b884'), bend=BEND[f] * 0.8), d1,
            dfin(cr, {x: 3 for x in range(14, 21)}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 2, 15: 2, 16: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {30: 3, 31: 4, 32: 4, 33: 3}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ longear sunfish 40x30
def longear_sunfish(f):
    W, H = 40, 30
    cr = Creature(W, H)
    cr.shape([(9, 12, 18), (11, 10, 20), (15, 8, 22), (21, 7, 23), (26, 8, 22), (30, 10, 20), (32, 12, 18), (33, 14, 16)])
    back, flank, belly = hx('4e6a5a'), hx('6e9a8a'), hx('e8823a')
    cr.shade([(0, back), (0.3, flank), (0.6, belly)])
    for (x, y) in [(13, 12), (16, 14), (19, 11), (22, 13), (14, 16), (18, 17), (25, 15), (21, 18), (17, 10), (24, 11)]:
        cr.mark([(x, y)], hx('e8903a'), keep_shade=True)                            # orange flecks
    for (x0, y0) in [(26, 15), (27, 17), (25, 13)]:                                 # turquoise wavy cheek lines
        cr.mark([(x0 + k, y0 + (k % 2)) for k in range(5)], hx('4cc8d8'), keep_shade=False)
    cr.mark_rel([(x, 12) for x in range(25, 30)] + [(x, 13) for x in range(26, 30)], 44, 0.6)   # long black ear flap
    cr.mark([(24, 12), (24, 13), (25, 14)], hx('b8d8c8'), keep_shade=False)          # its pale rim
    cr.eye = (30, 12, hx('c84030'))
    fc = mix(hx('5a7a6a'), (236, 246, 244), 0.18); orange = hx('e88a3c')
    fins = [tail_fin(8, 15, 6, 2.6, 5.5, fc, edge=hx('8ab0a0'), bend=BEND[f] * 0.8),
            dfin(cr, {x: 3 for x in range(18, 25)}, fc, up=True, flut=0),
            dfin(cr, {x: 4 for x in range(12, 18)}, fc, up=True, flut=FL[f]),
            dfin(cr, {x: (3 if x > 11 else 2) for x in range(10, 17)}, orange, up=False, flut=FL[f]),
            dfin(cr, {22: 3, 23: 3}, orange, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ longnose dace 38x24
def longnose_dace(f):
    W, H = 38, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 14), (12, 10, 15), (18, 9, 16), (26, 9, 16), (30, 10, 15), (32, 11, 15), (34, 12, 14), (35, 13, 13)])
    back, flank, belly = hx('5e5a36'), hx('b0905e'), hx('e8dcc0')
    cr.shade([(0, back), (0.34, flank), (0.74, belly)])
    texture(cr, dens=5, dark=0.8, seed=65)                                          # dark mottles
    cr.mark_rel([(16, 11), (17, 12), (22, 11), (23, 12), (27, 12), (13, 12)], 22, 1.0)
    cr.extra += [(35, 14, hx('c8504a') + (255,))]                                   # red lips
    cr.eye = (31, 11, hx('c8a050'))
    fc = mix(hx('9a8a5a'), (236, 246, 244), 0.2)
    fins = [tail_fin(8, 12, 7, 1.4, 5, fc, edge=hx('c4b488'), fork=2.4, bend=BEND[f]),
            dfin(cr, {20: 3, 21: 3, 22: 3, 23: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {15: 2, 16: 2, 17: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {23: 2, 24: 2}, mix(fc, hx('d05a40'), 0.5), up=False, flut=-FL[f]),
            dfin(cr, {28: 3, 29: 3}, fc, up=False, flut=FL[f])]                    # big paddle pectoral
    return cr.render(fins)


# ------------------------------------------------------------------ salamanders (side view, move / idle)
def salamander(f, mode, W, H, x0, x1, top_h, colours, spots, gills=None, folds=None, seed=0):
    """Body still; legs bend at elbow / knee with three toes on the floor; tail paddle is part of the body."""
    cr = Creature(W, H)
    base = H - 4                                                                     # belly row
    hgt = top_h
    pts = [(x0, base - 1, base - 1), (x0 + 4, base - 2, base), (x0 + 12, base - hgt + 1, base), (x1 - 12, base - hgt, base),
           (x1 - 6, base - hgt, base), (x1 - 3, base - hgt + 1, base), (x1, base - 2, base - 1)]
    cr.shape(pts)
    cr.shade([(0, colours[0]), (0.4, colours[1]), (0.8, colours[2])])
    texture(cr, dens=4, dark=0.82, light=1.12, seed=seed)
    cr.mark_rel(spots, 26, 1.0)
    if folds:
        cr.mark([(x, base - 1 + (1 if (x // 2) % 2 else 0)) for x in range(folds[0], folds[1])], mix(colours[1], (240, 220, 190), 0.35), keep_shade=False)
    cr.eye = (x1 - 3, base - hgt + 2, hx('c8a050'))
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    leg = darken_lab(colours[1], 12, 1.0) + (255,); toe = darken_lab(colours[1], 4, 1.0) + (255,)
    legd = darken_lab(colours[1], 22, 1.0) + (255,)
    for i, lx in enumerate((x0 + 12, x1 - 9)):
        dx = ph if i == 0 else -ph
        side = -1 if i == 0 else 1                                   # hind leg bends back, front leg forward
        elbow = (lx + side * 2, base + 1)
        foot = (lx + side + dx, H - 1)
        for p in line((lx, base), elbow) + line(elbow, foot):
            cr.extra.append((p[0], p[1], leg)); cr.extra.append((p[0] - side, p[1], legd))
        for k in (-1, 0, 1): cr.extra.append((foot[0] + k + side, H - 1, toe))
    if gills:
        sway = [0, 1, 0, -1][f] if mode == 'idle' else [0, 0, 1, 0][f]
        gx, gy = x1 - 6, base - hgt + 1
        g2 = mix(gills, (255, 190, 190), 0.35); g3 = darken_lab(gills, 14, 1.0)
        plumes = [[(0, -1), (0, -2), (-1, -3), (0, -3)], [(-2, -1), (-3, -2), (-3, -3), (-4, -3)], [(2, -1), (2, -2), (3, -3), (2, -3)]]
        for j, pl in enumerate(plumes):
            for k, (dx, dy) in enumerate(pl):
                c = g2 if k == len(pl) - 1 else gills if k % 2 == 0 else g3
                cr.extra.append((gx + dx + (sway if dy <= -3 else 0), gy + dy, c + (255,)))
    tail_wave = [0, -1, 0, -1][f] if mode == 'move' else [0, 0, -1, 0][f]
    fin = {}
    for x in range(x0, x0 + 10):                                                     # paddle tail crest, waving
        t, b = cr.prof[x]
        fin[(x, t - 1)] = 0.6                                                        # crest always touches the tail
        if tail_wave and x < x0 + 3:
            fin[(x, t - 2)] = 0.6                                                    # tip flicks up, stays attached
    t0, b0 = cr.prof[x0]
    for y in range(t0 - 1, b0 + 1):                                                  # crest wraps round the tail tip
        fin[(x0 - 1, y)] = 0.6
    return cr.render([dict(px=fin, col=colours[1], edge=colours[0], a0=230, a1=200)])


def hellbender(f, mode):
    W, H = 48, 12
    spots = [(14, 6), (19, 5), (24, 7), (29, 6), (34, 5), (38, 7), (21, 7), (31, 7)]
    return salamander(f, mode, W, H, 2, 46, 5, (hx('5a4428'), hx('8a6a3a'), hx('a07a44')), spots, folds=(12, 40), seed=71)


def mudpuppy(f, mode):
    W, H = 40, 16
    spots = [(10, 9), (14, 8), (18, 10), (22, 8), (26, 9), (30, 10), (16, 11), (24, 11)]
    return salamander(f, mode, W, H, 2, 37, 6, (hx('584e40'), hx('8a7c66'), hx('aa9a80')), spots, gills=hx('c83a3a'), seed=72)


# ------------------------------------------------------------------ mottled sculpin 38x16 (bottom fish, move / idle)
def mottled_sculpin(f, mode):
    W, H = 38, 16
    cr = Creature(W, H)
    cr.shape([(7, 10, 13), (10, 9, 14), (16, 8, 15), (24, 6, 15), (29, 6, 15), (32, 7, 15), (34, 9, 14), (35, 11, 13)])
    back, flank, belly = hx('5e5432'), hx('9a8a5a'), hx('d4c8a0')
    cr.shade([(0, back), (0.34, flank), (0.78, belly)])
    texture(cr, dens=4, dark=0.8, light=1.12, seed=73)
    bars(cr, [12, 17, 22], 22, top=0.0, bot=0.55)                                    # three dark saddles
    cr.eye = (31, 8, hx('c8a050'))
    ph = FL[f] if mode == 'move' else (FL[f] if f == 1 else 0)
    fc = mix(hx('8a7c50'), (236, 246, 244), 0.15)
    d1 = dfin(cr, {x: 2 for x in range(22, 27)}, fc, up=True, flut=0, rim=hx('e0903c'), rim_s=0.3)
    pect = {}
    for i in range(6):                                                               # huge fan pectoral crossed by dark bars
        x = 24 - i
        for y in range(11 - i // 2, 16):
            pect[(x, y + (ph if i > 3 and y < 15 else 0))] = 1 - i / 6
    fins = [tail_fin(6, 12, 5, 1.6, 3, fc, edge=hx('b4a47a'), bend=(BEND[f] * 0.5 if mode == 'move' else 0)), d1,
            dfin(cr, {x: 2 for x in range(11, 20)}, fc, up=True, flut=ph),
            dict(px=pect, col=fc, edge=hx('b4a47a'), a0=235, a1=205, rays=2)]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in pect:
        if 0 <= y < H and px[x, y][3] and (x + y) % 3 == 0: px[x, y] = darken_lab(px[x, y][:3], 22, 1.0) + (px[x, y][3],)
    for (x, y) in [(23, 4), (24, 4)]:
        if px[x, y][3]: px[x, y] = (40, 34, 24, px[x, y][3])                       # black spot on the first dorsal
    return im


# ------------------------------------------------------------------ eastern elliptio 24x12 (mussel, move / idle)
def elliptio_complanata(f, mode):
    W, H = 24, 12
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 1, 0][f] if mode == 'move' else 0
    foot = {}
    for x in range(14, 20 + creep):                                                  # pale muscular foot creeping in front
        for y in (9, 10, 11):
            if not (x == 19 + creep and y == 9): foot[(x, y)] = hx('e0c8a8') if y == 9 else hx('c8ae8c') if y == 10 else hx('a88e6c')
    for (x, y), c in foot.items(): px[x, y] = c + (255,)
    shell = {}
    for y in range(H):
        for x in range(W):
            # elongated trapezoid with a rounded front, lying on its edge
            cx, cy, rx, ry = 10.5, 6.5, 10.2, 4.3
            k = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
            if k <= 1 and y <= 10: shell[(x, y)] = k
    for (x, y), k in shell.items():
        v = min(1, max(0, (y - 2) / 9 * 0.6 + (14 - x) / 20 * 0.6))
        c = mix(hx('8a7a38'), hx('3a2c18'), v)
        if 0.3 < k < 0.4 or 0.62 < k < 0.72: c = darken_lab(c, 14, 1.0)              # concentric growth rings
        if y < 6 and 6 < x < 15 and (x - y) % 3 == 0: c = mix(c, hx('8aa84a'), 0.45)  # greenish rays near the beak
        edge = any((x + dx, y + dy) not in shell for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        px[x, y] = (darken_lab(c, 22, 0.9) if edge else c) + (255,)
    if mode == 'idle' and f == 2: px[20, 9] = hx('e0c8a8') + (255,)
    return im


SPECIES = {
    'fs_fallfish_swim_56x30_4f.png': (fallfish, 56, 30, 1),
    'fs_fantail_darter_swim_34x22_4f.png': (fantail_darter, 34, 22, 1),
    'fs_greenside_darter_swim_36x24_4f.png': (greenside_darter, 36, 24, 1),
    'fs_logperch_swim_46x24_4f.png': (logperch, 46, 24, 1),
    'fs_longear_sunfish_swim_40x30_4f.png': (longear_sunfish, 40, 30, 1),
    'fs_longnose_dace_swim_38x24_4f.png': (longnose_dace, 38, 24, 1),
    'fs_hellbender_move_48x12_4f.png': (hellbender, 48, 12, 2),
    'fs_mudpuppy_move_40x16_4f.png': (mudpuppy, 40, 16, 2),
    'fs_mottled_sculpin_move_38x16_4f.png': (mottled_sculpin, 38, 16, 2),
    'fs_elliptio_complanata_move_24x12_4f.png': (elliptio_complanata, 24, 12, 2),
}
