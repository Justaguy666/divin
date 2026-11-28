import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import dfin, fin_col, BEND, FL
from sp_b import jit, _phase
from sp_c import line
from sp_d import dots
from PIL import Image


def blob(cx, cy, r):
    return [(x, y) for x in range(int(cx - r - 1), int(cx + r + 2)) for y in range(int(cy - r - 1), int(cy + r + 2))
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 0.3]


# ------------------------------------------------------------------ spotted pyrrhulina 38x26
def spotted_pyrrhulina(f):
    W, H = 38, 26
    cr = Creature(W, H)
    cr.shape([(9, 12, 14), (12, 11, 15), (18, 10, 16), (25, 10, 16), (29, 11, 15), (32, 12, 14), (33, 12, 13)])
    back, flank, belly = hx('8a7246'), hx('d4c09a'), hx('f0eadc')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, dens=9, seed=41)
    cr.mark_rel([(x, 12) for x in range(26, 34)], 34, 0.8)                     # eye stripe snout -> gill
    rust = hx('c0583a')
    cr.mark([(x, 13) for x in range(12, 25, 3)] + [(x, 14) for x in range(13, 24, 3)], rust, keep_shade=False)
    cr.eye = (30, 12, hx('c8a050'))
    fc = fin_col(flank, 0.3); tang = hx('e08848')
    tail = tail_fin(8, 13, 7, 1.3, 4.5, fc, edge=hx('dccaa8'), fork=1.8, bend=BEND[f], lobe_hi=1.5)
    dors = dfin(cr, {21: 2, 22: 3, 23: 3, 24: 2}, fc, up=True, flut=FL[f])
    fins = [tail, dors,
            dfin(cr, {14: 2, 15: 3, 16: 3, 17: 2}, tang, up=False, flut=FL[f]),
            dfin(cr, {22: 2, 23: 2}, tang, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(22, 8), (23, 8), (22, 7)]:                                # black spot on the dorsal
        yy = y - (FL[f] if x >= 23 else 0)
        if 0 <= yy < H and px[x, yy][3]: px[x, yy] = (48, 40, 30, px[x, yy][3])
    return im


# ------------------------------------------------------------------ spotted sunfish 40x30
def spotted_sunfish(f):
    W, H = 40, 30
    cr = Creature(W, H)
    cr.shape([(9, 12, 18), (11, 10, 20), (15, 8, 22), (21, 7, 23), (26, 8, 22), (30, 10, 21), (32, 11, 20), (34, 13, 18), (35, 14, 16)])
    back, flank, belly = hx('3e4432'), hx('6e7454'), hx('9a8a62')
    cr.shade([(0, back), (0.32, flank), (0.76, belly)])
    texture(cr, dens=4, dark=0.78, light=1.1, seed=42)                    # peppered with black specks
    cr.mark_rel([(25, 12), (26, 12), (27, 12), (25, 13), (26, 13), (27, 13)], 30, 0.8)   # short black ear flap
    cr.mark([(24, 12), (24, 13), (28, 12), (28, 13), (26, 11), (26, 14)], hx('b8b88c'), keep_shade=False)   # its pale rim
    for x in range(22, 31):                                                  # faint rust breast
        t, b = cr.prof[x]
        for y in range(b - 4, b):
            if (x, y) in cr.body: cr.body[(x, y)] = mix(cr.body[(x, y)], hx('a85a34'), 0.3)
    cr.eye = (29, 12, hx('c84030'))
    fc = mix(hx('4a4c3a'), (236, 246, 244), 0.12)
    fins = [tail_fin(8, 15, 6, 2.5, 5.5, fc, edge=hx('6a6a52'), bend=BEND[f] * 0.8),
            dfin(cr, {x: 3 for x in range(17, 24)}, fc, up=True, flut=0),
            dfin(cr, {x: (4 if x > 12 else 3) for x in range(11, 17)}, fc, up=True, flut=FL[f]),
            dfin(cr, {x: (2 if x < 12 else 4) for x in range(10, 17)}, fc, up=False, flut=FL[f]),
            dfin(cr, {22: 3, 23: 3}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ striped mullet 50x24 (Mugil cephalus)
def striped_mullet(f):
    W, H = 50, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 14), (13, 10, 15), (20, 8, 16), (30, 8, 17), (38, 8, 16), (42, 9, 16), (44, 10, 15), (45, 11, 14)])
    back, flank, belly = hx('4e5c62'), hx('b6c0c2'), hx('eaeeee')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, region=(0.1, 0.7), dens=7, dark=0.93, light=1.05, seed=43)
    for frac in (0.32, 0.5, 0.66):                                          # thin dark scale stripes
        pts = []
        for x in range(12, 42):
            t, b = cr.prof[x]; pts.append((x, int(round(t + (b - t) * frac))))
        cr.mark_rel(pts, 16, 1.0)
    cr.mark_rel([(36, 11), (37, 11)], 30, 0.8)                              # dark spot at the pectoral base
    cr.eye = (41, 11, hx('c8a050'))
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(8, 12, 8, 1.4, 6, fc, edge=hx('c8d0d0'), fork=2.8, bend=BEND[f]),
            dfin(cr, {29: 2, 30: 3, 31: 3, 32: 2}, fc, up=True, flut=0),
            dfin(cr, {17: 2, 18: 3, 19: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {16: 2, 17: 3, 18: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {30: 2, 31: 2}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ suwannee bass 48x28
def suwannee_bass(f):
    W, H = 48, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (12, 11, 18), (18, 9, 20), (26, 8, 21), (33, 8, 20), (38, 9, 19), (41, 10, 18), (43, 12, 17), (44, 14, 16)])
    back, flank, belly = hx('5a5430'), hx('aa9a5a'), hx('dcd2a4')
    cr.shade([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=8, seed=44)
    for i, x0 in enumerate(range(13, 37, 4)):                               # row of dark lateral blotches
        cr.mark_rel(blob(x0 + 0.5, 14 + (i % 2) * 0.5, 1.3), 30, 0.9)
    for x in range(34, 45):                                                  # turquoise chin, cheek and breast
        t, b = cr.prof[x]
        for y in range(b - 5, b):
            k = 0.8 * (1 - (b - y) / 6)
            if (x, y) in cr.body: cr.body[(x, y)] = mix(cr.body[(x, y)], hx('3ca8b8'), k)
    cr.eye = (40, 12, hx('c84030'))
    cr.extra += [(45, 15, darken_lab(belly, 24, 1.0) + (255,))]             # big jaw corner
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(8, 14, 7, 2, 6, fc, edge=hx('cbbf8a'), fork=1.2, bend=BEND[f] * 0.8),
            dfin(cr, {x: 3 for x in range(24, 31)}, fc, up=True, flut=0),
            dfin(cr, {x: (4 if x > 15 else 3) for x in range(14, 24)}, fc, up=True, flut=FL[f]),
            dfin(cr, {x: (2 if x < 15 else 3) for x in range(13, 19)}, fc, up=False, flut=FL[f]),
            dfin(cr, {31: 2, 32: 3, 33: 2}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ swamp darter 32x20
def swamp_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    cr.shape([(7, 10, 12), (10, 9, 13), (15, 8, 14), (21, 8, 14), (25, 9, 14), (27, 10, 13), (28, 11, 12)])
    back, flank, belly = hx('7a6a42'), hx('c4b080'), hx('ece4cc')
    cr.shade([(0, back), (0.36, flank), (0.74, belly)])
    texture(cr, dens=5, dark=0.82, seed=45)
    for x0 in (9, 13, 17, 21):                                               # four square saddle-blotches
        cr.mark_rel([(x0, 10), (x0 + 1, 10), (x0, 11), (x0 + 1, 11), (x0 + 1, 12)], 28, 0.9)
    cr.mark_rel([(25, 12), (25, 13)], 30, 0.8)                               # teardrop under the eye
    cr.mark_rel([(8, 10), (8, 11), (8, 12)], 28, 0.8)                        # bar on the tail base
    cr.eye = (25, 10, hx('c8a050'))
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(6, 11, 5, 1.6, 3.5, fc, edge=hx('dccaa8'), bend=BEND[f] * 0.7),
            dfin(cr, {18: 2, 19: 3, 20: 2}, fc, up=True, flut=0),
            dfin(cr, {12: 2, 13: 2, 14: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {11: 2, 12: 2, 13: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {21: 3, 22: 4, 23: 4, 24: 3}, fc, up=False, flut=-FL[f])]   # big fan pectorals it perches on
    return cr.render(fins)


# ------------------------------------------------------------------ three spot piau 50x24 (Leporinus friderici)
def three_spot_piau(f):
    W, H = 50, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 14), (13, 10, 15), (20, 8, 17), (30, 8, 17), (37, 9, 16), (41, 10, 15), (43, 11, 14), (44, 12, 13)])
    back, flank, belly = hx('6a6a4a'), hx('c4c09c'), hx('ecead8')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, dens=8, seed=46)
    for x0 in (17, 27, 37):                                                  # three faint saddles
        cr.mark_rel([(x0, 9), (x0 + 1, 9), (x0, 10)], 12, 1.0)
    for cx in (14.5, 24.5, 34.5):                                            # three round black spots
        cr.mark_rel(blob(cx, 12.5, 1.6), 58, 0.5)
    cr.eye = (40, 11, hx('c8a050'))
    tang = hx('e0a24a'); fc = mix(tang, (236, 246, 244), 0.25)
    fins = [tail_fin(8, 12, 8, 1.5, 6, fc, edge=tang, fork=2.6, bend=BEND[f]),
            dfin(cr, {26: 3, 27: 5, 28: 5, 29: 4, 30: 3}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 1}, tang, up=True),
            dfin(cr, {15: 2, 16: 3, 17: 3, 18: 2}, tang, up=False, flut=FL[f]),
            dfin(cr, {30: 2, 31: 2}, tang, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ tidewater silverside 38x24
def tidewater_silverside(f):
    W, H = 38, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 12), (12, 10, 13), (18, 9, 14), (25, 9, 14), (29, 10, 14), (31, 11, 13), (32, 11, 12)])
    back, flank, belly = hx('7e8a5a'), hx('d6dcc0'), hx('eef0e2')
    cr.shade([(0, back), (0.34, flank), (0.7, belly)])
    cr.mark([(x, 12) for x in range(11, 30)], hx('f6fbf8'), keep_shade=False)             # bright silver racing stripe
    cr.mark_rel([(x, 11) for x in range(13, 28)], 18, 1.0)                                # its dark upper edge
    cr.eye = (29, 11, hx('d8d8c8'))
    cr.extra.append((30, 11, (238, 240, 232, 255)))                                       # big eye
    fc = mix(hx('d6dcc0'), (240, 244, 236), 0.2)
    fins = [tail_fin(8, 11, 7, 1.0, 5, fc, edge=hx('e4e8d8'), fork=3.2, bend=BEND[f]),
            dfin(cr, {22: 2, 23: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {15: 2, 16: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {x: 2 for x in range(13, 21)}, fc, up=False, flut=FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ yellowtail lambari 42x30 (Astyanax lacustris)
def yellowtail_lambari(f):
    W, H = 42, 30
    cr = Creature(W, H)
    cr.shape([(10, 13, 17), (13, 12, 18), (17, 9, 21), (23, 8, 22), (28, 9, 21), (32, 11, 20), (34, 12, 19), (36, 14, 17), (37, 15, 16)])
    back, flank, belly = hx('5e6a70'), hx('c8d0d0'), hx('eef2f0')
    cr.shade([(0, back), (0.3, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.75), dens=5, dark=0.92, light=1.07, seed=47)        # fine silver scales
    cr.mark_rel([(27, 12), (28, 12), (29, 12), (27, 13), (28, 13)], 34, 0.8)        # oval humeral blotch
    cr.mark_rel([(11, 15), (12, 14), (12, 15), (12, 16), (13, 15)], 40, 0.8)        # diamond on the tail base
    cr.mark_rel([(x, 15) for x in range(14, 27)], 10, 1.0)                           # faint dusky midline
    cr.eye = (33, 13, hx('d8a040'))
    yel, yelE = hx('e8c02e'), hx('f2d860')
    fc = fin_col(flank, 0.3)
    fins = [tail_fin(9, 15, 8, 1.6, 7, yel, edge=yelE, fork=2.6, bend=BEND[f]),
            dfin(cr, {21: 3, 22: 5, 23: 5, 24: 4, 25: 3}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 2}, yel, up=True),
            dfin(cr, {x: (3 if x < 18 else 2) for x in range(13, 22)}, yel, up=False, flut=FL[f], edge=yelE),
            dfin(cr, {26: 2, 27: 3}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ southern flounder 42x22 (move / idle)
def southern_flounder(f, mode):
    W, H = 42, 22
    cr = Creature(W, H)
    # flat oval lying on the sand, eyed side up; lowest pixel on y = H-1
    cr.shape([(7, 13, 18), (10, 11, 19), (15, 9, 20), (22, 8, 20), (28, 9, 20), (32, 10, 19), (35, 12, 18), (36, 14, 17)])
    back, mid, low = hx('6e5a3a'), hx('a88c5e'), hx('8a7048')
    cr.shade([(0, back), (0.3, mid), (0.85, low)])
    texture(cr, dens=5, dark=0.84, light=1.1, seed=48)
    for (cx, cy, r) in [(14, 13, 1.6), (22, 15, 1.8), (29, 12, 1.4), (19, 18, 1.2), (26, 18, 1.2)]:
        cr.mark_rel(blob(cx, cy, r), 18, 1.0)                                # big soft blotches
    for (cx, cy) in [(17, 14.5), (25, 13)]:                                  # two pale-ringed dark ocelli
        cr.mark([p for p in blob(cx, cy, 1.6) if p not in blob(cx, cy, 0.8)], hx('d8c8a0'), keep_shade=False)
        cr.mark_rel(blob(cx, cy, 0.8), 38, 0.7)
    cr.eye = (33, 12, hx('c8a050'))
    cr.extra += [(32, 13, EYE_W + (255,)), (32, 14, EYE_K + (255,))]          # second eye close by, same 2-px core
    # fringe dorsal (top edge) and anal (bottom edge) rippling along the body
    ph = f if mode == 'move' else (f % 2)
    top, bot = {}, {}
    for x in range(10, 33):
        t, b = cr.prof[x]
        hgt = 1 + (1 if math.sin(x / 2.0 - ph * math.pi / 2) > 0 else 0)
        top[x] = (t - 1, t - hgt)
    for x in range(12, 30):
        t, b = cr.prof[x]
        if b + 1 < H: bot[x] = (b + 1, b + 1)
    fc = mix(hx('a88c5e'), (236, 246, 244), 0.12)
    fins = [span_fin(top, 'up', fc, edge=hx('c4ac80')), span_fin(bot, 'down', fc),
            tail_fin(6, 16, 5, 1.6, 3.5, fc, edge=hx('c4ac80'), bend=(BEND[f] * 0.5 if mode == 'move' else 0))]
    im = cr.render(fins)
    return im


# ------------------------------------------------------------------ toad headed turtle 42x14 (move / idle)
def toad_headed_turtle(f, mode):
    W, H = 42, 14
    shell = Creature(W, H)
    shell.shape([(5, 8, 9), (8, 6, 10), (12, 4, 10), (20, 3, 10), (27, 4, 10), (30, 6, 10), (32, 8, 9)])
    shell.shade([(0, hx('4a4430')), (0.3, hx('6c6240')), (0.85, hx('4e4632'))], light=[(0, 0.95), (0.12, 1.08), (0.4, 1.0), (0.7, 0.9)])
    texture(shell, region=(0.1, 0.8), dens=6, dark=0.84, seed=49)
    for x in (12, 18, 24):
        t, b = shell.prof[x]; shell.mark_rel([(x, y) for y in range(t + 1, b - 1)], 16, 1.0)
    shell.mark([(x, 10) for x in range(8, 30)], hx('d8c46a'), keep_shade=False)          # yellow plastron rim
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    skin, skin_d = hx('8a8a68'), hx('5a5a44')
    for i, x in enumerate((9, 27)):
        dx = ph if i == 0 else -ph
        for p in line((x, 10), (x + dx, 13)) + line((x + 1, 10), (x + 1 + dx, 13)):
            shell.extra.append((p[0], p[1], skin_d + (255,)))
    shell.extra += [(4, 9, skin_d + (255,)), (3, 10, skin + (255,))]
    im = shell.render([])
    look = [0, 0, 1, 0][f] if mode == 'idle' else 0
    head = Creature(W, H)
    # broad flat toad-like head on a long side neck
    head.shape([(31, 8, 10), (34, 7 - look, 10), (37, 6 - look, 10), (39, 7 - look, 10), (40, 8 - look, 9)])
    head.shade([(0, hx('6a6a52')), (0.45, hx('9a9a78')), (0.75, hx('e0d07a'))])            # pale yellow jaw and throat
    head.eye = (37, 7 - look, hx('c8a050'))
    head.extra += [(37, 11, hx('d8c870') + (230,)), (38, 11, hx('d8c870') + (230,))]      # two small chin barbels
    im.alpha_composite(head.render([]))
    return im


SPECIES = {
    'cs_spotted_pyrrhulina_swim_38x26_4f.png': (spotted_pyrrhulina, 38, 26, 1),
    'cs_spotted_sunfish_swim_40x30_4f.png': (spotted_sunfish, 40, 30, 1),
    'cs_striped_mullet_swim_50x24_4f.png': (striped_mullet, 50, 24, 1),
    'cs_suwannee_bass_swim_48x28_4f.png': (suwannee_bass, 48, 28, 1),
    'cs_swamp_darter_swim_32x20_4f.png': (swamp_darter, 32, 20, 1),
    'cs_three_spot_piau_swim_50x24_4f.png': (three_spot_piau, 50, 24, 1),
    'cs_tidewater_silverside_swim_38x24_4f.png': (tidewater_silverside, 38, 24, 1),
    'cs_yellowtail_lambari_swim_42x30_4f.png': (yellowtail_lambari, 42, 30, 1),
    'cs_southern_flounder_move_42x22_4f.png': (southern_flounder, 42, 22, 2),
    'cs_toad_headed_turtle_move_42x14_4f.png': (toad_headed_turtle, 42, 14, 2),
}
