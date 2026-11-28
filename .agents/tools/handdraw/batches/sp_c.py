import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import dfin, fin_col, BEND, FL
from sp_b import jit, _phase
from PIL import Image


def line(p0, p1):
    (x0, y0), (x1, y1) = p0, p1
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n))) for i in range(n + 1)]


# ------------------------------------------------------------------ florida flagfish 36x28
def florida_flagfish(f):
    W, H = 36, 28
    cr = Creature(W, H)
    cr.shape([(8, 11, 16), (10, 9, 18), (14, 7, 20), (20, 7, 21), (25, 8, 20), (28, 10, 18), (30, 12, 16), (31, 13, 15)])
    back, flank, belly = hx('56663a'), hx('98a868'), hx('d8d6a2')
    cr.shade([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=9, seed=21)
    red = hx('c8442e')
    for row, (x0, x1) in zip([11, 13], [(13, 25), (11, 26)]):
        cr.mark([(x, row) for x in range(x0, x1 + 1) if (x + row // 2) % 3 == 0], red, keep_shade=False)
    for row, (x0, x1) in zip([16, 18], [(11, 26), (13, 24)]):        # the two continuous red flag lines
        cr.mark([(x, row) for x in range(x0, x1 + 1)], red, keep_shade=False)
    cr.mark_rel([(18, 13), (19, 13), (18, 14), (19, 14), (20, 14), (19, 12)], 40, 0.8)
    cr.eye = (28, 12, hx('c8a050'))
    fc = fin_col(flank, 0.3); tang = hx('d8803c')
    dors = dfin(cr, {x: (3 if x < 15 else 4 if x < 21 else 5) for x in range(12, 25)}, fc, up=True, flut=FL[f], rim=hx('d0603a'), rim_s=0.2)
    fins = [tail_fin(7, 14, 7, 3, 6, fc, rim=hx('d0603a'), rim_s=0.15, bend=BEND[f] * 0.8),
            dors,
            dfin(cr, {x: (2 if x < 13 else 4) for x in range(11, 20)}, tang, up=False, flut=FL[f], edge=hx('e8a060')),
            dfin(cr, {23: 2, 24: 3}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(22, 3), (23, 3), (22, 4)]:          # black spot on the rear dorsal
        yy = y - FL[f] if x > 20 else y
        if 0 <= yy < H and px[x, yy][3]: px[x, yy] = (52, 46, 34, px[x, yy][3])
    for (x, y) in [(4, 12), (3, 15), (5, 17), (16, 23), (18, 24)]:   # red dots on tail / anal
        if 0 <= y < H and px[x, y][3]: px[x, y] = (200, 80, 50, px[x, y][3])
    return im


# ------------------------------------------------------------------ florida gar 62x26
def florida_gar(f):
    W, H = 62, 26
    cr = Creature(W, H)
    cr.shape([(9, 12, 15), (12, 11, 16), (20, 10, 17), (40, 10, 17), (48, 10, 16), (52, 11, 15), (56, 12, 14), (60, 12, 14), (61, 13, 13)])
    back, flank, belly = hx('5c5636'), hx('9c8c5e'), hx('e2d8b2')
    cr.shade([(0, back), (0.34, flank), (0.7, belly)])
    texture(cr, dens=9, dark=0.88, seed=22)
    spots = [(13, 12), (17, 14), (21, 11), (24, 14), (28, 12), (31, 15), (35, 11), (38, 13), (42, 11), (45, 14), (49, 12), (54, 12), (57, 13), (26, 15), (33, 13)]
    pts = []
    for (x, y) in spots: pts += [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)]
    cr.mark_rel(pts, 28, 0.9)
    cr.mark([(x, 14) for x in range(14, 50) if x % 3 != 0], hx('cfc39a'), keep_shade=False)   # pale side stripe
    cr.eye = (51, 12, hx('c8a050'))
    fc = mix(hx('8a7a50'), (236, 246, 244), 0.15)
    tail = tail_fin(8, 13, 7, 2, 5, fc, edge=hx('b8a878'), bend=BEND[f] * 0.7)
    dors = dfin(cr, {13: 2, 14: 4, 15: 4, 16: 3}, fc, up=True, flut=FL[f])
    anal = dfin(cr, {13: 2, 14: 3, 15: 3, 16: 2}, fc, up=False, flut=FL[f])
    pelv = dfin(cr, {30: 2, 31: 2}, fc, up=False, flut=-FL[f])
    im = cr.render([tail, dors, anal, pelv])
    px = im.load()
    for (x, y) in list(tail['px']) + list(dors['px']) + list(anal['px']):     # spotted fins
        if (x * 5 + y * 3) % 7 == 0 and px[x, y][3]: px[x, y] = (70, 62, 40, px[x, y][3])
    return im


# ------------------------------------------------------------------ golden dorado 64x30
def golden_dorado(f):
    W, H = 64, 30
    cr = Creature(W, H)
    cr.shape([(10, 13, 17), (14, 12, 18), (20, 9, 21), (30, 8, 22), (42, 8, 22), (50, 9, 21), (55, 11, 19), (58, 13, 17), (59, 14, 16)])
    back, flank, belly = hx('6a4c14'), hx('d4a43c'), hx('e8cf80')
    cr.shade([(0, back), (0.3, flank), (0.74, belly)])
    texture(cr, dens=8, dark=0.9, light=1.08, seed=23)
    for k, frac in enumerate([0.3, 0.46, 0.62]):
        pts = []
        for x in range(15 + k % 2, 52, 3):
            t, b = cr.prof[x]
            y = int(round(t + (b - t) * frac)); pts += [(x, y), (x + 1, y)]
        cr.mark_rel(pts, 24, 1.0)
    cr.mark_rel([(x, 15) for x in range(10, 15)] + [(10, 14), (11, 16)], 36, 0.8)
    cr.eye = (54, 13, hx('d89a30'))
    gold = hx('d8a43c'); red = hx('d85a30')
    fins = [tail_fin(9, 15, 9, 1.8, 7, red, edge=hx('e8904a'), fork=2.6, bend=BEND[f]),
            dfin(cr, {33: 3, 34: 5, 35: 5, 36: 4, 37: 3, 38: 2}, gold, up=True, flut=FL[f], rim=hx('e0c060'), rim_s=0.2),
            dfin(cr, {16: 2}, hx('e07a30'), up=True),
            dfin(cr, {19: 2, 20: 3, 21: 3, 22: 2}, gold, up=False, flut=FL[f], edge=red),
            dfin(cr, {39: 2, 40: 3, 41: 2}, gold, up=False, flut=-FL[f], edge=red)]
    im = cr.render(fins)
    px = im.load()
    for i in range(1, 8):           # black streak through the middle of the tail
        y = int(round(15 + BEND[f] * (i / 9) ** 1.5)); x = 9 - i
        if px[x, y][3]: px[x, y] = (70, 34, 20, px[x, y][3])
    return im


# ------------------------------------------------------------------ gulf sturgeon 78x26
def gulf_sturgeon(f):
    W, H = 78, 26
    cr = Creature(W, H)
    cr.shape([(10, 12, 15), (14, 11, 16), (24, 9, 18), (40, 8, 19), (54, 9, 19), (62, 11, 18), (68, 13, 17), (72, 14, 16), (76, 15, 16)])
    back, flank, belly = hx('56503e'), hx('a49678'), hx('e6e0cc')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, dens=7, dark=0.88, seed=24)
    scute = hx('e2d8bc')
    for x in range(16, 64, 4):
        t, b = cr.prof[x]
        cr.mark([(x, t + 1), (x + 1, t + 1)], scute, keep_shade=False)
        m = int(round(t + (b - t) * 0.5)); cr.mark([(x + 2, m), (x + 3, m)], scute, keep_shade=False)
        if 20 < x < 58: cr.mark([(x, b - 1)], scute, keep_shade=False)
    cr.mark_rel([(x, int(round(cr.prof[x][0] + (cr.prof[x][1] - cr.prof[x][0]) * 0.5)) + 1) for x in range(16, 64) if x % 4 in (2, 3)], 16, 1.0)
    cr.eye = (64, 13, None)
    bar = hx('b8a890') + (230,)
    cr.extra += [(69, 18, bar), (69, 19, bar), (71, 18, bar), (71, 19, bar)]
    fc = mix(hx('7a705a'), (236, 246, 244), 0.15)
    fins = [tail_fin(9, 13, 9, 1.5, 4.5, fc, edge=hx('a89c80'), fork=1.4, bend=BEND[f] * 0.7, lobe_hi=3.5, lobe_lo=-1.5),
            dfin(cr, {18: 2, 19: 3, 20: 3, 21: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {17: 2, 18: 3, 19: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {28: 2, 29: 2}, fc, up=False, flut=-FL[f]),
            dfin(cr, {54: 2, 55: 3, 56: 3}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ ironcolor shiner 36x26
def ironcolor_shiner(f):
    W, H = 36, 26
    cr = Creature(W, H)
    cr.shape([(9, 12, 14), (12, 11, 15), (18, 9, 16), (25, 9, 16), (29, 10, 15), (32, 12, 14), (33, 13, 13)])
    back, flank, belly = hx('86703a'), hx('d2bc7c'), hx('f2ece0')
    cr.shade([(0, back), (0.34, flank), (0.7, belly)])
    texture(cr, region=(0.05, 0.4), dens=6, seed=25)
    cr.mark_rel([(x, 13) for x in range(9, 34)], 34, 0.8)
    cr.mark([(x, 12) for x in range(12, 30)], hx('e8d8a8'), keep_shade=False)
    cr.eye = (30, 12, hx('c8a050'))
    tang = hx('e0905a'); fc = fin_col(hx('d2bc7c'), 0.3)
    fins = [tail_fin(8, 13, 7, 1.2, 5, fc, edge=tang, fork=2.4, bend=BEND[f]),
            dfin(cr, {19: 3, 20: 4, 21: 4, 22: 3, 23: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 2, 15: 3, 16: 3, 17: 2}, tang, up=False, flut=FL[f]),
            dfin(cr, {21: 2, 22: 2}, tang, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ lake chubsucker 44x30
def lake_chubsucker(f):
    W, H = 44, 30
    cr = Creature(W, H)
    cr.shape([(9, 13, 17), (12, 11, 19), (18, 9, 21), (26, 8, 21), (32, 9, 20), (36, 11, 19), (38, 12, 18), (40, 14, 16), (41, 14, 15)])
    back, flank, belly = hx('5a5a34'), hx('aaae86'), hx('e6e8da')
    cr.shade([(0, back), (0.32, flank), (0.72, belly)])
    texture(cr, dens=8, seed=26)
    band = []
    for x in range(10, 38):
        t, b = cr.prof[x]; m = int(round(t + (b - t) * 0.5)); band += [(x, m), (x, m - 1)]
    cr.mark_rel(band, 32, 1.0)
    cr.eye = (35, 13, hx('c8a050'))
    fc = fin_col(flank, 0.3); tang = hx('d89060')
    fins = [tail_fin(8, 15, 8, 1.6, 6, fc, edge=hx('c8c4a0'), fork=2.4, bend=BEND[f]),
            dfin(cr, {18: 3, 19: 6, 20: 6, 21: 5, 22: 4, 23: 3, 24: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 2, 15: 3, 16: 3, 17: 2}, tang, up=False, flut=FL[f]),
            dfin(cr, {23: 2, 24: 3, 25: 2}, tang, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ moenkhausia bonita 38x28
def moenkhausia_bonita(f):
    W, H = 38, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (11, 11, 17), (15, 8, 19), (21, 7, 20), (26, 8, 19), (29, 10, 18), (31, 11, 17), (33, 13, 15), (34, 14, 14)])
    back, flank, belly = hx('6a7838'), hx('bcc46c'), hx('9ec4d8')
    cr.shade([(0, back), (0.3, flank), (0.66, belly)])
    texture(cr, dens=8, dark=0.92, light=1.1, seed=27)
    cr.mark([(x, 12) for x in range(14, 27)], hx('e8f0c8'), keep_shade=False)          # pale shine line
    cr.mark_rel([(9, 13), (9, 14), (9, 15), (10, 13), (10, 14), (10, 15), (11, 14), (12, 14)], 40, 0.8)
    cr.mark_rel([(25, 11), (25, 12), (26, 12)], 22)                                       # humeral comma
    cr.eye = (30, 13, hx('5aa0e0'))
    fc = fin_col(flank, 0.3); white = hx('f0f2ea'); red = hx('e0402c')
    tail = tail_fin(8, 14, 8, 1.5, 6, fc, edge=red, fork=2.2, bend=BEND[f])
    fins = [tail,
            dfin(cr, {19: 3, 20: 5, 21: 5, 22: 4, 23: 3}, fc, up=True, flut=FL[f], rim=white, rim_s=0.25),
            dfin(cr, {13: 1}, fc, up=True),
            dfin(cr, {14: 2, 15: 3, 16: 4, 17: 4, 18: 3, 19: 2}, fc, up=False, flut=FL[f], rim=white, rim_s=0.25)]
    im = cr.render(fins)
    px = im.load()
    for i in range(1, 4):            # the black wedge runs into the tail base
        for dy in (-1, 0, 1):
            y = int(round(14 + dy + BEND[f] * (i / 8) ** 1.5)); x = 8 - i
            if px[x, y][3] and abs(dy) <= 1 - (i == 3): px[x, y] = (54, 52, 34, px[x, y][3])
    return im


# ------------------------------------------------------------------ pacu 58x42
def pacu(f):
    W, H = 58, 42
    cr = Creature(W, H)
    cr.shape([(10, 17, 24), (13, 14, 27), (18, 9, 32), (26, 6, 34), (34, 6, 34), (40, 8, 33), (45, 12, 31), (48, 15, 28), (50, 18, 25), (51, 20, 23)])
    # one silver-bronze body (photo): value falls smoothly from back to belly, no separate colour bands
    c0, c1 = hx('585c54'), hx('b4b4a2')
    cr.shade_smooth([(0, c0), (0.35, mix(c0, c1, 0.55)), (0.6, c1)], steps=9, hold=(0.2, 0.2))   # stepped ramp like bw
    texture(cr, dens=14, dark=0.94, light=1.05, seed=28)
    # faint golden wash on the throat / chest (lower head)
    for x in range(34, 48):
        t, b = cr.prof[x]
        for y in range(b - 6, b):
            k = (1 - (b - y) / 7) * (1 - abs(x - 41) / 8) * 0.55
            if k > 0.08: cr.body[(x, y)] = mix(cr.body[(x, y)], hx('c8b06c'), k)
    cr.eye = (44, 16, hx('c8a050'))
    dark = mix(hx('3c4248'), (236, 246, 244), 0.1); orange = hx('e08a3c')
    fins = [tail_fin(9, 20, 9, 2.5, 9, dark, edge=hx('5a6066'), fork=3, bend=BEND[f] * 0.7),
            dfin(cr, {27: 3, 28: 6, 29: 6, 30: 5, 31: 4, 32: 3}, dark, up=True, flut=FL[f]),
            dfin(cr, {14: 1}, dark, up=True),
            dfin(cr, {x: 3 + (1 if x < 20 else 0) for x in range(14, 25)}, dark, up=False, flut=FL[f]),
            dfin(cr, {32: 2, 33: 3, 34: 3}, mix(dark, hx('c8a050'), 0.35), up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ florida cave crayfish 52x18 (move / idle)
def florida_cave_crayfish(f, mode):
    W, H = 52, 18
    cr = Creature(W, H)
    # carapace (x 29-42) + abdomen (x 12-28) in one profile; tail fan as a fin
    cr.shape([(12, 11, 13), (16, 10, 14), (22, 10, 14), (28, 9, 15), (30, 7, 15), (36, 7, 15), (40, 8, 14), (42, 10, 13), (44, 11, 12)])
    pale, mid, low = hx('f2e6e2'), hx('e2ccc8'), hx('c8b0ae')
    cr.shade([(0, pale), (0.45, mid), (0.8, low)], light=[(0, 0.95), (0.15, 1.05), (0.5, 1.0), (0.8, 0.9)])
    for x in (16, 20, 24, 28):                     # abdomen segment grooves
        t, b = cr.prof[x]; cr.mark_rel([(x, y) for y in range(t + 1, b)], 10, 1.0)
    cr.mark_rel([(x, 11) for x in range(31, 40)], 8, 1.0)   # cervical groove line
    cr.eye = None
    cr.ol_top = cr.ol_side = 24; cr.ol_bottom = 26
    leg = darken_lab(mid, 12, 1.0) + (255,)
    ant = darken_lab(mid, 8, 1.0) + (220,)
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    tw = [0, 0, 1, 0][f] if mode == 'idle' else [0, 1, 0, 1][f]
    # antennae: two long thin whips forward-up
    for p in line((44, 11), (51, 3 + tw)) + line((43, 11), (50, 7 - tw)): cr.extra.append((p[0], p[1], ant))
    # slender claws held forward (arm + pincer)
    claw = darken_lab(pale, 6, 1.0) + (255,); clawd = darken_lab(mid, 16, 1.0) + (255,)
    for p in line((40, 14), (45, 13)): cr.extra.append((p[0], p[1], leg))
    for p in [(46, 12), (47, 12), (48, 12), (49, 12), (46, 13), (47, 13), (48, 13)]: cr.extra.append((p[0], p[1], claw))
    for p in [(46, 14), (47, 14), (48, 14 - tw)]: cr.extra.append((p[0], p[1], clawd))
    cr.extra.append((50, 12, clawd))
    # four walking legs, one by one, alternating
    for i, x in enumerate((31, 34, 37, 40)):
        dx = ph if i % 2 == 0 else -ph
        for p in line((x, 15), (x + dx, 17)): cr.extra.append((p[0], p[1], leg))
    fan = {}
    for i in range(5):
        x = 11 - i
        for y in range(11 - i // 2 - (1 if i > 2 else 0), 14 + i // 2 + (1 if i > 2 else 0)):
            fan[(x, y + (tw if i > 2 and mode == 'move' else 0))] = 1 - i / 5
    fins = [dict(px=fan, col=mid, edge=pale, a0=235, a1=200)]
    return cr.render(fins)


# ------------------------------------------------------------------ loggerhead musk turtle 36x16 (move / idle)
def loggerhead_musk_turtle(f, mode):
    W, H = 36, 16
    shell = Creature(W, H)
    shell.shape([(6, 10, 11), (8, 7, 12), (11, 5, 12), (15, 3, 12), (17, 3, 12), (21, 4, 12), (24, 6, 12), (26, 8, 11), (27, 10, 11)])
    s_back, s_mid, s_low = hx('7a4e2a'), hx('b0743e'), hx('8a6034')
    shell.shade([(0, s_back), (0.3, s_mid), (0.85, s_low)], light=[(0, 0.95), (0.12, 1.08), (0.4, 1.0), (0.7, 0.92)])
    texture(shell, region=(0.1, 0.8), dens=5, dark=0.8, seed=29)
    for x in (11, 16, 21):                                   # dark-edged scutes
        t, b = shell.prof[x]; shell.mark_rel([(x, y) for y in range(t + 1, b - 1)], 22, 1.0)
    shell.mark_rel([(x, 9) for x in range(9, 26)], 18, 1.0)
    shell.mark_rel([(13, 6), (14, 7), (18, 5), (19, 6), (23, 7), (9, 9)], 26, 1.0)   # streaks
    shell.mark([(x, 12) for x in range(9, 25)], hx('d8c070'), keep_shade=False)       # yellowish plastron rim
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    nod = [0, 0, 1, 0][f] if mode == 'idle' else 0
    skin, skin_d = hx('a89a8c'), hx('6e6258')
    legs = []
    for i, x in enumerate((9, 23)):
        dx = ph if i == 0 else -ph
        for p in line((x, 12), (x + dx, 15)) + line((x + 1, 12), (x + 1 + dx, 15)):
            legs.append((p[0], p[1], skin_d + (255,)))
    legs += [(5, 12, skin_d + (255,)), (4, 12, skin + (255,))]      # short tail
    shell.extra += legs
    im = shell.render([])
    head = Creature(W, H)
    head.shape([(26, 8 + nod, 12 + nod), (29, 7 + nod, 12 + nod), (32, 7 + nod, 11 + nod), (34, 8 + nod, 11 + nod), (35, 9 + nod, 10 + nod)])
    head.shade([(0, hx('9a8a80')), (0.5, hx('c2b0a4')), (0.85, hx('a89a8c'))])
    head.mark_rel([(28, 9 + nod), (30, 8 + nod), (31, 10 + nod), (33, 9 + nod), (29, 11 + nod)], 30, 1.0)
    head.eye = (32, 9 + nod, hx('c8a050'))
    head.extra += [(31, 13 + nod, skin + (230,)), (33, 12 + nod, skin + (230,))]   # chin barbels
    him = head.render([])
    im.alpha_composite(him)
    return im


SPECIES = {
    'cs_florida_flagfish_swim_36x28_4f.png': (florida_flagfish, 36, 28, 1),
    'cs_florida_gar_swim_62x26_4f.png': (florida_gar, 62, 26, 1),
    'cs_golden_dorado_swim_64x30_4f.png': (golden_dorado, 64, 30, 1),
    'cs_gulf_sturgeon_swim_78x26_4f.png': (gulf_sturgeon, 78, 26, 1),
    'cs_ironcolor_shiner_swim_36x26_4f.png': (ironcolor_shiner, 36, 26, 1),
    'cs_lake_chubsucker_swim_44x30_4f.png': (lake_chubsucker, 44, 30, 1),
    'cs_moenkhausia_bonita_swim_38x28_4f.png': (moenkhausia_bonita, 38, 28, 1),
    'cs_pacu_swim_58x42_4f.png': (pacu, 58, 42, 1),
    'cs_florida_cave_crayfish_move_52x18_4f.png': (florida_cave_crayfish, 52, 18, 2),
    'cs_loggerhead_musk_turtle_move_36x16_4f.png': (loggerhead_musk_turtle, 36, 16, 2),
}
