"""forest stream batch 1 (hand-drawn, pf/bw/ac style). Water: green, fish band L ~52 -> pf-like complementary accents."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import dfin, fin_col, BEND, FL
from sp_c import line
from sp_d import dots
from sp_e import blob
from PIL import Image


# ------------------------------------------------------------------ shared: crayfish (side view, move / idle)
def crayfish(f, mode, W, H, body, claw, tip, leg, ant, big=1, mottle=None, seed=0, spot=None):
    """body = (pale, mid, low) colours; claw / tip / leg / ant colours; big = claw size 1 or 2."""
    cr = Creature(W, H)
    s = (W - 12) / 44.0
    P = lambda x: int(round(x * s))
    cr.shape([(P(12), H - 7, H - 5), (P(16), H - 8, H - 4), (P(22), H - 9, H - 4), (P(28), H - 10, H - 3), (P(30), H - 11, H - 3),
              (P(37), H - 11, H - 3), (P(40), H - 10, H - 4), (P(42), H - 8, H - 5), (P(44), H - 7, H - 6)])
    cr.shade([(0, body[0]), (0.45, body[1]), (0.8, body[2])], light=[(0, 0.95), (0.15, 1.08), (0.5, 1.0), (0.8, 0.88)])
    texture(cr, dens=5, dark=0.84, seed=seed)
    for x in (P(16), P(20), P(24), P(28)):
        t, b = cr.prof[x]; cr.mark_rel([(x, y) for y in range(t + 1, b)], 14, 1.0)
    cr.mark_rel([(x, H - 9) for x in range(P(31), P(40))], 10, 1.0)
    if mottle: cr.mark_rel(mottle, 20, 1.0)
    if spot: cr.mark(spot[0], spot[1], keep_shade=True)
    ex, ey = P(41), H - 9
    cr.eye = (ex, ey, None)
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    tw = [0, 0, 1, 0][f] if mode == 'idle' else [0, 1, 0, 1][f]
    a = ant + (220,)
    hx0 = P(44)
    for p in line((hx0, H - 7), (W - 1, 1 + tw)) + line((hx0 - 1, H - 7), (W - 3, 4 - tw)):
        cr.extra.append((p[0], p[1], a))
    lg = leg + (255,)
    # claws held forward: 2-px arm (merus + carpus) then a big palm with two fingers, outlined, coloured tips
    cd = darken_lab(claw, 14, 1.0); co = darken_lab(claw, 30, 0.9)
    arm = line((P(39), H - 4), (P(44), H - 6))
    pts = {}
    for (x, y) in arm: pts[(x, y)] = claw; pts[(x, y + 1)] = cd
    px0, py0 = P(44) + 1, H - 8 - big                       # palm top-left
    pw, ph_ = 3 + 2 * big, 2 + big
    for dx in range(pw):
        for dy in range(ph_):
            pts[(px0 + dx, py0 + dy)] = mix(claw, (250, 240, 220), 0.25) if dy == 0 else claw if dy < ph_ - 1 else cd
    fx = px0 + pw
    open_ = 1 if (mode == 'idle' and f == 2) else 0
    for k in range(2 + big):                                 # upper (dactyl) and lower (fixed) finger
        pts[(fx + k, py0 - open_ * (k > 0))] = tip if k >= 1 + big else claw
        pts[(fx + k, py0 + ph_ - 1)] = tip if k >= 1 + big else cd
    ring = {(x + dx, y + dy) for (x, y) in pts for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} - set(pts)
    for (x, y) in ring:
        if 0 <= x < W and 0 <= y < H and not cr.inside(x, y): cr.extra.append((x, y, co + (255,)))
    for (x, y), c in pts.items():
        if 0 <= x < W and 0 <= y < H: cr.extra.append((x, y, c + (255,)))
    for i, x in enumerate((P(31), P(34), P(37), P(40) - 1)):
        dx = ph if i % 2 == 0 else -ph
        for j, p in enumerate(line((x, H - 3), (x + dx, H - 1))):
            cr.extra.append((p[0], p[1], lg))
            if j == 0: cr.extra.append((p[0] + 1, p[1], darken_lab(leg, 16, 1.0) + (255,)))
    fan = {}
    for i in range(5):
        x = P(11) - i
        for y in range(H - 7 - i // 2 - (1 if i > 2 else 0), H - 4 + i // 2 + (1 if i > 2 else 0)):
            if y < H: fan[(x, y + (tw if i > 2 and mode == 'move' and y + tw < H else 0))] = 1 - i / 5
    return cr.render([dict(px=fan, col=body[1], edge=body[0], a0=240, a1=210)])


# ------------------------------------------------------------------ american brook lamprey 48x16
def american_brook_lamprey(f):
    W, H = 48, 16
    cr = Creature(W, H)
    cr.shape([(3, 8, 8), (6, 7, 9), (12, 6, 10), (30, 6, 10), (38, 6, 10), (42, 6, 10), (44, 7, 9), (45, 7, 9)])
    back, flank, belly = hx('5a5432'), hx('9a8e5c'), hx('d6ceaa')
    cr.shade([(0, back), (0.4, flank), (0.75, belly)])
    texture(cr, dens=8, seed=51)
    cr.mark([(x, 8) for x in range(33, 40) if x % 1 == 0 and x != 36], hx('3a3424'), keep_shade=False)   # 7 gill pores
    cr.mark_rel([(46, 8)], 20)
    cr.extra += [(46, 8, darken_lab(flank, 26, 0.9) + (255,)), (46, 7, darken_lab(flank, 18, 0.9) + (255,)), (46, 9, darken_lab(belly, 26, 0.9) + (255,))]
    cr.eye = (42, 7, hx('c8a050'))
    fc = mix(flank, (236, 246, 244), 0.15)
    cols = {}
    for x in range(4, 30):                                         # two low dorsals running into the tail fin, travelling wave
        t, b = cr.prof[x]
        hgt = (1 if 18 < x < 21 else 2) + (1 if math.sin(x / 2.6 - f * math.pi / 2) > 0.3 else 0)
        cols[x] = (t - 1, t - hgt)
    low = {x: (cr.prof[x][1] + 1, cr.prof[x][1] + 1 + (1 if math.sin(x / 2.6 - f * math.pi / 2) > 0 else 0)) for x in range(4, 14)}
    tail = {(x, y): 0.6 for x in (1, 2) for y in range(7, 10)}
    return cr.render([span_fin(cols, 'up', fc, edge=hx('c4ba90')), span_fin(low, 'down', fc), dict(px=tail, col=fc, edge=fc, a0=230, a1=200)])


# ------------------------------------------------------------------ american shad 60x32
def american_shad(f):
    W, H = 60, 32
    cr = Creature(W, H)
    cr.shape([(11, 14, 18), (14, 13, 20), (20, 10, 24), (28, 9, 25), (36, 9, 25), (43, 10, 24), (48, 12, 22), (51, 14, 20), (52, 15, 19)])
    back, flank, belly = hx('4a6a6c'), hx('c8d4d0'), hx('eef2ee')
    cr.shade([(0, back), (0.28, flank), (0.7, belly)])
    texture(cr, region=(0.15, 0.8), dens=5, dark=0.93, light=1.06, seed=52)     # fine silver scales
    cr.mark_rel(blob(43.5, 15.5, 1.3), 50, 0.6)                                    # black shoulder spot
    cr.mark_rel([(39, 16), (36, 16), (33, 16), (30, 16)], 34, 0.8)                 # row of four smaller spots
    cr.eye = (48, 15, hx('d8c070'))
    fc = fin_col(flank, 0.3)
    tail = tail_fin(10, 17, 10, 1.6, 8, fc, edge=darken_lab(fc, 26, 1.0), fork=3.6, bend=BEND[f])
    fins = [tail, dfin(cr, {28: 3, 29: 5, 30: 5, 31: 4, 32: 3}, fc, up=True, flut=FL[f]),
            dfin(cr, {x: 2 for x in range(16, 24)}, fc, up=False, flut=FL[f]),
            dfin(cr, {30: 2, 31: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for x in range(20, 46, 2):                                                    # saw-edged belly scutes
        t, b = cr.prof[x]
        if px[x, b + 1][3] == 0: px[x, b + 1] = darken_lab(belly, 22, 1.0) + (200,)
    return im


# ------------------------------------------------------------------ blacknose dace 36x24
def blacknose_dace(f):
    W, H = 36, 24
    cr = Creature(W, H)
    cr.shape([(9, 11, 13), (12, 10, 14), (18, 9, 15), (24, 9, 15), (28, 10, 14), (31, 11, 13), (32, 12, 12)])
    back, flank, belly = hx('66643c'), hx('c2b88a'), hx('f0ecdc')
    cr.shade([(0, back), (0.34, flank), (0.7, belly)])
    texture(cr, region=(0.05, 0.35), dens=5, seed=53)
    cr.mark_rel([(x, 12) for x in range(9, 33)], 36, 0.8)                         # bold black band snout -> tail
    cr.mark([(x, 13) for x in range(12, 27)], hx('d0783c'), keep_shade=True)      # rust breeding stripe under it
    cr.eye = (29, 11, hx('c8a050'))
    fc = mix(hx('8a8650'), (236, 246, 244), 0.25)
    fins = [tail_fin(8, 12, 7, 1.2, 4.5, fc, edge=hx('c8c49a'), fork=2.4, bend=BEND[f]),
            dfin(cr, {19: 3, 20: 3, 21: 3, 22: 2}, fc, up=True, flut=FL[f]),
            dfin(cr, {14: 2, 15: 2, 16: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {21: 2, 22: 2}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ bluehead chub 46x28 (breeding male)
def bluehead_chub(f):
    W, H = 46, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (12, 11, 17), (18, 9, 19), (26, 8, 20), (33, 8, 19), (37, 8, 18), (40, 10, 17), (42, 12, 16)])
    back, flank, belly = hx('5e6a46'), hx('c4c4a6'), hx('ece6dc')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    for x in range(12, 36, 2):                                                    # dark-edged scales (reticulate)
        for frac in (0.25, 0.45, 0.62):
            t, b = cr.prof[x]; cr.mark_rel([(x + (1 if frac == 0.45 else 0), int(round(t + (b - t) * frac)))], 16, 1.0)
    for x in range(14, 34):                                                       # rose lower sides
        t, b = cr.prof[x]
        for y in range(b - 3, b):
            if (x, y) in cr.body: cr.body[(x, y)] = mix(cr.body[(x, y)], hx('d87a7a'), 0.35)
    for x in range(35, 43):                                                       # turquoise head with crest
        t, b = cr.prof[x]
        for y in range(t, b + 1):
            if (x, y) in cr.body: cr.body[(x, y)] = mix(cr.body[(x, y)], hx('3aa8c8'), 0.55 * (1 - abs(x - 39) / 8))
    cr.mark_rel([(10, 14), (10, 15)], 26, 0.9)
    cr.eye = (39, 12, hx('c84030'))
    fc = mix(hx('7a7a52'), (236, 246, 244), 0.2)
    fins = [tail_fin(8, 14, 8, 1.6, 6, fc, edge=hx('b8b890'), fork=2.6, bend=BEND[f]),
            dfin(cr, {24: 3, 25: 5, 26: 5, 27: 4, 28: 3}, fc, up=True, flut=FL[f]),
            dfin(cr, {15: 2, 16: 3, 17: 3, 18: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {27: 2, 28: 3}, fc, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ central mudminnow 34x24
def central_mudminnow(f):
    W, H = 34, 24
    cr = Creature(W, H)
    cr.shape([(8, 10, 14), (10, 9, 15), (15, 8, 16), (22, 8, 16), (26, 9, 15), (28, 10, 14), (29, 11, 13)])
    back, flank, belly = hx('4e4a2c'), hx('8e8250'), hx('c8bc8a')
    cr.shade([(0, back), (0.34, flank), (0.76, belly)])
    texture(cr, dens=4, dark=0.82, light=1.1, seed=54)                            # mottled
    for x0 in (13, 18, 23):
        cr.mark_rel([(x0, y) for y in range(10, 15)], 12, 1.0)                    # three faint bars
    cr.mark_rel([(9, y) for y in range(10, 15)] + [(10, y) for y in range(10, 15)], 40, 0.7)   # bold black bar at the tail base
    cr.eye = (26, 10, hx('c8a050'))
    fy = hx('c8b25a')
    fins = [tail_fin(7, 12, 6, 2.6, 5, fy, edge=hx('dcc878'), bend=BEND[f] * 0.7),
            dfin(cr, {12: 2, 13: 4, 14: 4, 15: 4, 16: 3, 17: 2}, fy, up=True, flut=FL[f]),
            dfin(cr, {12: 2, 13: 3, 14: 3, 15: 2}, fy, up=False, flut=FL[f]),
            dfin(cr, {21: 2, 22: 3, 23: 2}, fy, up=False, flut=-FL[f])]
    return cr.render(fins)


# ------------------------------------------------------------------ central stoneroller 44x28 (breeding)
def central_stoneroller(f):
    W, H = 44, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 15), (12, 11, 16), (18, 9, 18), (26, 9, 18), (33, 9, 18), (37, 10, 17), (39, 11, 16), (40, 12, 15)])
    back, flank, belly = hx('5e5a36'), hx('a8915c'), hx('dcd0ac')
    cr.shade([(0, back), (0.34, flank), (0.72, belly)])
    texture(cr, dens=6, dark=0.82, seed=55)                                       # a few dark scales
    cr.eye = (36, 12, hx('c8a050'))
    fc = mix(hx('8a7c50'), (236, 246, 244), 0.2)
    dors = dfin(cr, {22: 3, 23: 5, 24: 5, 25: 4, 26: 3}, fc, up=True, flut=FL[f])
    anal = dfin(cr, {15: 2, 16: 3, 17: 3, 18: 2}, fc, up=False, flut=FL[f])
    fins = [tail_fin(8, 13, 7, 1.6, 5.5, fc, edge=hx('b8aa80'), fork=2.4, bend=BEND[f]), dors, anal,
            dfin(cr, {27: 2, 28: 2}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y), s in dors['px'].items():                                          # breeding dorsal: rust band + black band
        if px[x, y][3] == 0: continue
        if 0.35 < s < 0.65: px[x, y] = hx('d8763a') + (px[x, y][3],)
        elif 0.65 <= s < 0.85: px[x, y] = hx('3a3024') + (px[x, y][3],)
    for (x, y), s in anal['px'].items():
        if px[x, y][3] and s < 0.6: px[x, y] = hx('d8763a') + (px[x, y][3],)
    return im


# ------------------------------------------------------------------ creek chub 48x28
def creek_chub(f):
    W, H = 48, 28
    cr = Creature(W, H)
    cr.shape([(9, 12, 16), (12, 11, 17), (18, 9, 19), (26, 8, 20), (34, 8, 19), (39, 9, 18), (42, 11, 17), (44, 12, 16), (45, 13, 15)])
    back, flank, belly = hx('56603e'), hx('bcc0a0'), hx('eceee2')
    cr.shade([(0, back), (0.3, flank), (0.72, belly)])
    texture(cr, region=(0.1, 0.6), dens=7, seed=56)
    band = []
    for x in range(12, 42):
        t, b = cr.prof[x]; band.append((x, int(round(t + (b - t) * 0.48))))
    cr.mark_rel(band, 22, 1.0)                                                    # dusky lateral stripe
    cr.mark_rel(blob(10.5, 14, 1.2), 42, 0.7)                                     # black caudal spot
    cr.eye = (40, 12, hx('c8a050'))
    fc = mix(hx('7a8460'), (236, 246, 244), 0.22)
    dors = dfin(cr, {24: 3, 25: 5, 26: 5, 27: 4, 28: 3}, fc, up=True, flut=FL[f])
    fins = [tail_fin(8, 14, 8, 1.6, 6, fc, edge=hx('b4bc98'), fork=2.6, bend=BEND[f]), dors,
            dfin(cr, {16: 2, 17: 3, 18: 3, 19: 2}, fc, up=False, flut=FL[f]),
            dfin(cr, {27: 2, 28: 3}, fc, up=False, flut=-FL[f])]
    im = cr.render(fins)
    px = im.load()
    for (x, y) in [(24, 7), (24, 6), (25, 7)]:                                    # black spot at the front base of the dorsal
        if px[x, y][3]: px[x, y] = (50, 46, 34, px[x, y][3])
    return im


# ------------------------------------------------------------------ appalachian brook crayfish 52x18
def appalachian_brook_crayfish(f, mode):
    return crayfish(f, mode, 52, 18, (hx('b48a5a'), hx('8e6a42'), hx('6a4e30')), hx('c08a52'), hx('d0582c'), hx('c4a87e'), hx('b49a74'),
                    big=1, mottle=[(20, 11), (25, 10), (33, 9), (36, 11), (22, 13)], seed=57)


# ------------------------------------------------------------------ cambarus robustus 44x18 (big water crayfish)
def cambarus_robustus(f, mode):
    return crayfish(f, mode, 44, 18, (hx('9c8a5a'), hx('7a6a42'), hx('5a4c30')), hx('a08a52'), hx('e0682e'), hx('b4a27c'), hx('a49470'),
                    big=2, seed=58)


# ------------------------------------------------------------------ eastern musk turtle 32x16 (stinkpot)
def eastern_musk_turtle(f, mode):
    W, H = 32, 16
    shell = Creature(W, H)
    shell.shape([(5, 10, 11), (7, 7, 12), (10, 5, 12), (14, 4, 12), (18, 4, 12), (21, 6, 12), (23, 8, 11), (24, 10, 11)])
    shell.shade([(0, hx('3a3626')), (0.3, hx('5c5234')), (0.85, hx('403a28'))], light=[(0, 0.95), (0.12, 1.12), (0.4, 1.0), (0.7, 0.9)])
    texture(shell, region=(0.1, 0.8), dens=7, dark=0.86, seed=59)
    shell.mark([(x, 12) for x in range(8, 22)], hx('c8b060'), keep_shade=False)   # small yellowish plastron
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0
    skin_d = hx('3e3a30')
    for i, x in enumerate((8, 20)):
        dx = ph if i == 0 else -ph
        for p in line((x, 12), (x + dx, 15)) + line((x + 1, 12), (x + 1 + dx, 15)): shell.extra.append((p[0], p[1], skin_d + (255,)))
    shell.extra += [(4, 11, skin_d + (255,))]
    im = shell.render([])
    nod = [0, 0, 1, 0][f] if mode == 'idle' else 0
    head = Creature(W, H)
    head.shape([(23, 8 + nod, 12 + nod), (25, 7 + nod, 12 + nod), (29, 7 + nod, 12 + nod), (30, 8 + nod, 11 + nod), (31, 9 + nod, 11 + nod)])
    head.shade([(0, hx('3a3830')), (0.5, hx('504c40')), (0.85, hx('46423a'))])
    yel = hx('e8d060')
    head.mark([(x, 8 + nod) for x in (24, 25, 26)] + [(30, 9 + nod)], yel, keep_shade=False)   # upper yellow stripe, broken by the eye
    head.mark([(x, 11 + nod) for x in range(24, 30)], yel, keep_shade=False)                    # lower yellow stripe
    head.eye = (28, 10 + nod, hx('e0d8a8'))                          # 2-px eye (white over black) with a pale ring
    head.extra += [(28, 12 + nod, hx('a8a070') + (230,))]                             # chin barbel
    im.alpha_composite(head.render([]))
    return im


SPECIES = {
    'fs_american_brook_lamprey_swim_48x16_4f.png': (american_brook_lamprey, 48, 16, 1),
    'fs_american_shad_swim_60x32_4f.png': (american_shad, 60, 32, 1),
    'fs_blacknose_dace_swim_36x24_4f.png': (blacknose_dace, 36, 24, 1),
    'fs_bluehead_chub_swim_46x28_4f.png': (bluehead_chub, 46, 28, 1),
    'fs_central_mudminnow_swim_34x24_4f.png': (central_mudminnow, 34, 24, 1),
    'fs_central_stoneroller_swim_44x28_4f.png': (central_stoneroller, 44, 28, 1),
    'fs_creek_chub_swim_48x28_4f.png': (creek_chub, 48, 28, 1),
    'fs_appalachian_brook_crayfish_move_52x18_4f.png': (appalachian_brook_crayfish, 52, 18, 2),
    'fs_cambarus_robustus_move_44x18_4f.png': (cambarus_robustus, 44, 18, 2),
    'fs_eastern_musk_turtle_move_32x16_4f.png': (eastern_musk_turtle, 32, 16, 2),
}
