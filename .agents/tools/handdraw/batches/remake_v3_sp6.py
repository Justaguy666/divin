"""Remake v3, cold seep batch 6 (crustaceans, 'move' sheets: rows move + idle, crabs + wave): scarlet shrimp, red deepsea crab,
tanner crab, deep-sea spiny king crab, deep-sea spider crab, yeti crab, white squat lobster, giant amphipod.  Built with their own
builds (rule A) on the approved code: bb7 prawn() for the scarlet shrimp; the crabs on Khoi's front-on crab layout (ms7 crab(),
generalised here as crab_n(): any number of walking legs, optional eyes, leg spines) - each with its own carapace, legs and claws:
the red crab a WIDE smooth hexagon with heavy claws; the tanner crab a flat pale shield on very LONG thin legs with slim claws; the
king crab a small SPINY crimson heart on THREE pairs of thick spiny legs, small claws (a lithodid); the spider crab a SPINY orange
PEAR with two rostral HORNS on four pairs of very long thin legs; the yeti crab a white oval, EYELESS, three leg pairs and long
HAIRY arms that 'dance' (wave row).  The squat lobster (Munidopsis) side-on, IVORY, spiny, tiny pale eyes, long spiny arms held
forward low (not the cw orange-and-blue one held up); the amphipod side-on, an ARCHED peach-orange shell of segments with big coxal
plates and many thin legs.  No mouths (rule G).
Photos: Wikimedia Commons - NOAA Fisheries / Okeanos, NHM Denmark, MNHN, Senckenberg, Thurber et al. 2011 (Kiwa puravida), FMIB
(26 Nov 2026); refs in Claude outputs/pipeline_study/refs_sp6.
usage: python remake_v3_sp6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_cs8 import gait
from remake_v3_bb7 import prawn
from remake_v3_ms7 import ring_claw

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def _floor(im):
    W, H = im.size; bb = im.getbbox()
    if bb and bb[3] < H:
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(im, (0, H - bb[3])); return out
    return im


def crab_n(f, md, W, H, x0, x1, top, bot, fillc, mottle, legc, knees, feet, root_y, legw, claw, eyes=None, spines=None,
           extra=None):
    """ms7 crab() (Khoi's front-on crab layout) with len(knees) walking legs a side, eyes optional (None: eyeless), leg spines
    (colour) on the thighs; move: legs step in alternating pairs; idle: eyes blink up; wave: the claws lift"""
    cr = Creature(W, H); floor = H - 1; mir = lambda x: W - 1 - x
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -2, -1), frac=0.5, tail_steps=0)
    V.fill(lambda x, y, u, v: fillc)
    if mottle: V.mark(dots(cr, 0.12, 0.88, 0.1, 0.6, 3, 2, seed=mottle), dk=-1)
    for x in (cr.x0, cr.x1): V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], dk=-1)
    V.apply(); finish(cr)
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    l1, d1, l2, d2 = legc
    legs = []
    for i in range(len(knees)):
        dx = st if i % 2 == 0 else -st
        lc, dc = (l1, d1) if i % 2 else (l2, d2)
        up = line((x0 + 1, root_y + i), knees[i])
        for k, (x, y) in enumerate(up):
            legs += [(x, y, A(lc)), (x, y + 1, A(dc))]
            if spines and k % 2 == 1 and k < len(up) - 1: legs.append((x, y - 1, A(spines)))
        dn = line(knees[i], (feet[i] + dx, floor))
        for j, (x, y) in enumerate(dn):
            legs.append((x, y, A(lc)))
            if j < len(dn) * legw: legs.append((x - 1, y, A(dc)))
    for (x, y, c) in legs: cr.extra += [(x, y, c), (mir(x), y, c)]
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    for side in (-1, 1): cr.extra += claw(side, lift, md, f, mir)
    if eyes:
        up = 1 if (md == 'idle' and f in (1, 2)) else 0
        ex, ey = eyes
        for e in (ex, mir(ex)):
            cr.extra += [(e, ey + 1, A(d1)), (e, ey - up, A(EYE_K)), (e, ey - 1 - up, A(EYE_W))]
    if extra: extra(cr, mir, f, md)
    return cr.render([])


def edge_bumps(im, x0, x1, every, col, rows=1):
    """spines / tubercles standing on the carapace top edge"""
    px = im.load(); W, H = im.size
    for x in range(x0, x1 + 1, every):
        for y in range(H):
            if px[x, y][3] == 255:
                for k in range(1, rows + 1):
                    if y - k >= 0 and px[x, y - k][3] == 0: px[x, y - k] = A(col)
                break


# ------------------------------------------------------------------------------------------------ scarlet shrimp 46x18
# photos (Aristaeopsis edwardsiana, carabinero; FMIB Princesse-Alice plate, market photos): a big deep-water prawn, ALL deep SCARLET
# red, a smooth high carapace with a long, slightly UPTURNED rostrum, a strong segmented abdomen and tail fan; long red antennae
# swept forward; thin red legs.
def scarlet_shrimp(f, md='move'):
    return prawn(f, md, 46, 18, 6, 32, top=[(0, 9.4), (0.25, 7), (0.45, 5.8), (0.7, 5.6), (0.9, 6.2), (1, 7.4)],
                 bot=[(0, 11), (0.4, 12.6), (0.85, 12.4), (1, 10.6)],
                 body_c=(44, 64, 30), leg=C(48, 54, 30), ant=C(52, 48, 30),
                 rostrum=[(1, 0), (2, 0), (3, -1), (4, -1), (5, -1), (6, -2)], seg=(0.12, 0.24, 0.36, 0.48))


# ------------------------------------------------------------------------------------------------ red deepsea crab 44x22
# photos (Chaceon quinquedens; NOAA Fisheries, Okeanos): a WIDE, smooth, HEXAGONAL carapace with small teeth on the front edges,
# ORANGE-RED to deep buff, paler below; HEAVY CLAWS held in front with dark tips; four pairs of long flattened walking legs.
def red_deepsea_crab(f, md='move'):
    W, H = 44, 22

    def claw(side, lift, md, f, mir):
        x0 = 9 if side < 0 else mir(9) - 5; cy = 14 - lift
        cl, cm, tip = C(58, 54, 46), C(48, 54, 44), C(16, 8, 40)
        pts = [(x0 + dx, cy + dy, cl if dy == 0 else cm) for dx in range(6) for dy in range(3) if not (dx in (0, 5) and dy in (0, 2))]
        xi = x0 + 6 if side < 0 else x0 - 1
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, tip), (xi, cy + 2, tip), (xi, cy + 1, tip)]
        return ring_claw(pts, C(28, 40, 40))
    im = crab_n(f, md, W, H, 12, 31,
                top=[(0, 12.4), (0.1, 9.6), (0.3, 8), (0.5, 7.6), (0.7, 8), (0.9, 9.6), (1, 12.4)],
                bot=[(0, 13.4), (0.15, 14.6), (0.5, 15.4), (0.85, 14.6), (1, 13.4)],
                fillc=(54, 58, 46), mottle=361, legc=(C(56, 52, 46), C(42, 46, 42), C(52, 50, 44), C(38, 44, 40)),
                knees=[(9, 10), (6, 11), (4, 13), (2, 15)], feet=[8, 5, 3, 1], root_y=11, legw=0.6, claw=claw, eyes=(19, 8))
    edge_bumps(im, 13, 17, 2, C(44, 50, 42)); edge_bumps(im, 26, 30, 2, C(44, 50, 42))                # the front-edge teeth
    return im


# ------------------------------------------------------------------------------------------------ tanner crab 44x16
# photos (Chionoecetes tanneri; museum specimens): a FLAT, rounded-triangular carapace covered in small TUBERCLES, PALE ORANGE-TAN;
# very LONG, thin, flattened walking legs spread wide (a snow crab); slim claws with paler tips.
def tanner_crab(f, md='move'):
    W, H = 44, 16

    def claw(side, lift, md, f, mir):
        x0 = 12 if side < 0 else mir(12) - 4; cy = 10 - lift
        cl, cm, tip = C(70, 30, 62), C(60, 32, 60), C(86, 12, 80)
        pts = [(x0 + dx, cy + dy, cl if dy == 0 else cm) for dx in range(5) for dy in range(2)]
        xi = x0 + 5 if side < 0 else x0 - 1
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, tip), (xi, cy + 1, tip), (xi + (1 if side < 0 else -1), cy + 1, tip)]
        return ring_claw(pts, C(40, 30, 55))
    im = crab_n(f, md, W, H, 15, 28,
                top=[(0, 8), (0.1, 6.2), (0.3, 4.8), (0.5, 4.2), (0.7, 4.8), (0.9, 6.2), (1, 8)],
                bot=[(0, 8.8), (0.2, 9.6), (0.5, 10.2), (0.8, 9.6), (1, 8.8)],
                fillc=(64, 34, 62), mottle=None, legc=(C(68, 30, 62), C(54, 32, 58), C(64, 30, 60), C(50, 30, 56)),
                knees=[(11, 4), (7, 4), (4, 5), (1, 7)], feet=[8, 5, 2, 0], root_y=7, legw=0.25, claw=claw, eyes=(19, 3))
    px = im.load(); rng = random.Random(362)
    for _ in range(9):                                                                               # tubercles
        x = rng.randint(17, 26); y = rng.randint(5, 8)
        if px[x, y][3] == 255: px[x, y] = A(C(76, 24, 66))
    return im


# ------------------------------------------------------------------------------------------------ deep-sea spiny king crab 44x22
# photos (Paralomis multispina; NHM Denmark specimen, NOAA seafloor): a lithodid - a SMALL, rounded HEART-shaped carapace bristling
# with SPINES, deep CRIMSON (pale buff when preserved); only THREE pairs of walking legs show, long, thick and SPINY, bent high at
# the knee; small claws, the right one larger.
def spiny_king_crab(f, md='move'):
    W, H = 44, 22

    def claw(side, lift, md, f, mir):
        w = 4 if side < 0 else 3
        x0 = 14 if side < 0 else mir(14) - (w - 1); cy = 13 - lift
        cl, cm, tip = C(40, 50, 25), C(32, 46, 24), C(70, 20, 60)
        pts = [(x0 + dx, cy + dy, cl if dy == 0 else cm) for dx in range(w) for dy in range(2)]
        xi = x0 + w if side < 0 else x0 - 1
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, tip), (xi, cy + 1, tip)]
        return ring_claw(pts, C(20, 30, 25))
    im = crab_n(f, md, W, H, 14, 29,
                top=[(0, 12), (0.1, 9), (0.3, 7), (0.5, 7.4), (0.7, 7), (0.9, 9), (1, 12)],
                bot=[(0, 13), (0.2, 14.6), (0.5, 15.8), (0.8, 14.6), (1, 13)],
                fillc=(38, 50, 25), mottle=None, legc=(C(42, 48, 25), C(28, 40, 24), C(38, 46, 25), C(26, 38, 24)),
                knees=[(10, 7), (6, 8), (3, 11)], feet=[9, 5, 2], root_y=11, legw=0.5, claw=claw, eyes=(20, 8),
                spines=C(62, 28, 45))
    edge_bumps(im, 15, 28, 2, C(62, 28, 45))
    px = im.load(); rng = random.Random(363)
    for _ in range(12):                                                                              # spines on the carapace
        x = rng.randint(15, 28); y = rng.randint(8, 14)
        if px[x, y][3] == 255: px[x, y] = A(C(62, 30, 45))
    return im


# ------------------------------------------------------------------------------------------------ deep-sea spider crab 46x26
# photos (Rochinia crassa, inflated spiny crab; NOAA NEFSC): a round PEAR-shaped carapace COVERED IN SPINES, ORANGE; TWO short
# divergent rostral HORNS at the front; FOUR pairs of very LONG, THIN legs; long thin claws held low in front.
def deep_sea_spider_crab(f, md='move'):
    W, H = 46, 26

    def claw(side, lift, md, f, mir):
        cl, cm, tip = C(62, 50, 52), C(52, 50, 50), C(80, 20, 70)
        xs = 18 if side < 0 else mir(18)
        arm = line((xs, 16), (xs - side * -3 if False else xs + (3 if side < 0 else -3), 21 - lift))
        pts = []
        for (x, y) in arm: pts += [(x, y, cl), (x + (1 if side < 0 else -1), y, cm)]
        xe, ye = arm[-1]
        pts += [(xe, ye + 1, tip), (xe + (1 if side < 0 else -1), ye + 1, tip)]
        if md == 'idle' and f == 2: pts += [(xe + (2 if side < 0 else -2), ye, tip)]
        return ring_claw(pts, C(32, 40, 45))

    def horns(cr, mir, f, md):
        for (x, y) in ((22, 9), (21, 8)):
            cr.extra += [(x, y, A(C(58, 52, 50))), (mir(x), y, A(C(58, 52, 50)))]
    im = crab_n(f, md, W, H, 16, 29,
                top=[(0, 14), (0.12, 11.4), (0.3, 10), (0.5, 9.6), (0.7, 10), (0.88, 11.4), (1, 14)],
                bot=[(0, 15), (0.1, 16.6), (0.3, 17.4), (0.5, 17.6), (0.7, 17.4), (0.9, 16.6), (1, 15)],
                fillc=(58, 54, 52), mottle=None, legc=(C(60, 50, 52), C(46, 46, 48), C(56, 48, 50), C(42, 44, 46)),
                knees=[(12, 12), (8, 12), (5, 14), (2, 16)], feet=[10, 7, 4, 0], root_y=14, legw=0.2, claw=claw, eyes=(20, 12),
                extra=horns)
    edge_bumps(im, 16, 29, 2, C(74, 30, 60))
    px = im.load(); rng = random.Random(364)
    for _ in range(14):                                                                              # the spiny surface
        x = rng.randint(17, 28); y = rng.randint(11, 17)
        if px[x, y][3] == 255: px[x, y] = A(C(74, 30, 60))
    return im


# ------------------------------------------------------------------------------------------------ yeti crab 30x16
# photos (Kiwa puravida; Thurber et al. 2011, Costa Rica seeps): a CREAMY WHITE oval carapace, EYELESS; three pairs of short walking
# legs; long ARMS covered in dense pale-GOLDEN SETAE (it farms bacteria on them) held out and bent down; it 'DANCES', waving the
# arms rhythmically to stir the seep water (wave row).
def yeti_eyes(cr, mir, f, md):
    """Kiwa eyes are reduced and unpigmented (Khoi 26 Nov: 'it is missing its eyes'): a small PALE eye with a dark ring on each
    side under the front edge, blinking up in idle like the other crabs"""
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for e in (12, mir(12)):
        cr.extra += [(e, 9 - up, A(C(92, 16, 40))), (e, 10 - up, A(C(40, 14, 60))), (e - (1 if e < 15 else -1), 9 - up, A(C(40, 14, 60)))]


def yeti_crab(f, md='move'):
    """v4 (Khoi 26 Nov: v3 was a top-down view, not the game's view): front-on like the other crabs (the museum front photo) - the
    cream carapace on top, the two long HAIRY ARMS coming down IN FRONT of the body like '( )' to the mud, the claws curling IN at
    the bottom; golden setae stand out along the outer edge; three pairs of legs spread out behind the arms.  wave: the arms lift
    and swing out and in (its 'dance')."""
    W, H = 30, 20
    arm_l, arm_m, arm_d, seta, tip = C(88, 8, 85), C(78, 10, 82), C(64, 12, 78), C(80, 42, 85), C(94, 6, 85)

    def claw(side, lift, md, f, mir):
        sw = [0, 1, 0, -1][f] if md == 'wave' else ([0, 0, 1, 0][f] if md == 'idle' else 0)
        lf = lift
        P = (line((12, 10), (9, 11 - lf)) + line((9, 11 - lf), (7 - sw, 14 - lf))[1:]
             + line((7 - sw, 14 - lf), (8 - sw, 18 - lf))[1:])
        pts = []
        for (x, y) in P: pts += [(x, y, arm_l), (x + 1, y, arm_m), (x, y + 1, arm_d)]
        for k, (x, y) in enumerate(P[1:-1]):                                                         # setae, outer side
            if k % 2 == 0: pts.append((x - 1, y, seta))
            if k % 3 == 2: pts.append((x - 2, y + 1, seta))
        tx, ty = P[-1]
        pts += [(tx + 1, ty + 1, tip), (tx + 2, ty + 1, tip), (tx + 3, ty, arm_m), (tx, ty + 1, arm_d)]   # claw curling in
        pts = [(x, y, c) for (x, y, c) in pts if 0 <= y < H and 0 <= x < W]
        if side > 0: pts = [(mir(x), y, c) for (x, y, c) in pts]
        return [(x, y, A(c)) for (x, y, c) in pts]
    return crab_n(f, md, W, H, 9, 20,
                  top=[(0, 9.6), (0.15, 6.4), (0.5, 5.4), (0.85, 6.4), (1, 9.6)],
                  bot=[(0, 10.6), (0.3, 11.8), (0.5, 12.2), (0.7, 11.8), (1, 10.6)],
                  fillc=(84, 8, 85), mottle=367, legc=(C(80, 10, 85), C(64, 12, 80), C(76, 10, 85), C(60, 12, 80)),
                  knees=[(6, 8), (4, 9), (2, 11)], feet=[4, 2, 0], root_y=8, legw=0.5, claw=claw, eyes=None,
                  extra=yeti_eyes)


# ------------------------------------------------------------------------------------------------ white squat lobster 42x22
# photos (Munidopsis spp.; MNHN specimens, NOAA seep surveys, Munida-like squat lobsters): side-on, raised HIGH on long legs - an
# IVORY carapace, a little convex, with a pointed ROSTRUM and TINY PALE eyes; the ABDOMEN FOLDED UNDER as a rounded segmented rear
# with the tail fan tucked; very LONG slim chelipeds stretched FORWARD, a long claw; three long walking legs SPREAD fore and aft
# to the mud (the front one reaching forward, the back ones trailing); long thin antennae.
def white_squat_lobster(f, md='move'):
    """v3 (Khoi 26 Nov: v1 and v2 not right): the body raised high, the legs long and spread like the photos"""
    W, H = 42, 22
    st, tw = gait(f, md)
    cr = Creature(W, H)
    outline(cr, 8, 26, top=[(0, 8.6), (0.25, 6.4), (0.5, 5.4), (0.8, 5), (1, 6.4)],
            bot=[(0, 10.4), (0.15, 12.4), (0.32, 12.6), (0.5, 11), (0.8, 10.4), (1, 8.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (86, 8, 75) if v < 0.55 else (76, 12, 70))
    for u in (0.08, 0.18, 0.28): x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)   # abdomen
    xg = at(cr, 0.5); V.mark([(xg, y) for y in range(cr.prof[xg][0] + 1, cr.prof[xg][1] - 1)], dk=-2)   # the carapace's rear edge
    V.apply(); finish(cr)
    lt, mc, dk, ol = A(C(84, 10, 75)), A(C(72, 12, 72)), A(C(58, 14, 68)), A(C(40, 14, 65))
    yc = cr.prof[cr.x0][1]
    cr.extra += [(cr.x0 + 1, yc + 1, mc), (cr.x0 + 2, yc + 1, mc), (cr.x0 + 3, yc + 1, dk)]           # the tucked tail fan
    t = cr.prof[cr.x1][0]
    for (dx, dy) in ((1, 0), (2, 0), (3, 0), (4, -1)): cr.extra.append((cr.x1 + dx, t + dy, A(C(80, 10, 75))))   # the rostrum
    cr.extra += [(cr.x1 + 1, t + 1, A(C(90, 20, 50))), (cr.x1, t + 1, A(C(36, 14, 60))), (cr.x1 + 1, t + 2, A(C(36, 14, 60)))]   # small pale eye, dark ring
    for p in line((cr.x1 + 1, t + 1), (W - 2, 0 + tw)):                                             # long thin antennae
        if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(C(78, 10, 75), 190)))
    lift = 1 if (md == 'idle' and f == 2) else 0
    spn = A(C(94, 6, 75)); jt = A(C(56, 14, 68))
    b = cr.prof[cr.x1 - 1][1]
    el = (cr.x1 + 5, b - 1 - lift); wr = (W - 13, b - 2 - lift)                                       # merus up to the elbow, carpus on
    path = line((cr.x1 - 1, b), el) + line(el, wr)[1:]
    for i, (x, y) in enumerate(path):
        cr.extra += [(x, y, lt), (x, y + 1, mc)]
        if i % 3 == 2: cr.extra.append((x, y - 1, spn))                                              # small spines along the top
    cr.extra += [(el[0], el[1], jt), (wr[0], wr[1] + 1, jt)]                                         # the joints
    wx, wy = wr                                                                                       # the long slender chela
    for dx in range(1, 7): cr.extra += [(wx + dx, wy, lt), (wx + dx, wy + 1, mc)]                    # the palm (propodus), 2 px
    cr.extra.append((wx + 3, wy - 1, spn))
    for dx, dy, c in ((7, 0, lt), (8, 0, lt), (9, 1, lt), (10, 1, mc), (11, 2, dk),                  # the fixed finger, curving down
                      (7, 1, mc), (8, 2, mc), (9, 2, mc), (10, 2, dk)):                              # the closing dactyl under it
        cr.extra.append((wx + dx, wy + dy, c))
    legs = [((0.78, 0), (6, -4), (9, 0)), ((0.62, 0), (3, -3), (2, 0)), ((0.46, 0), (-2, -3), (-5, 0))]   # spread fore and aft
    for i, ((u, _), (kx, ky), (fx_, _f)) in enumerate(legs):
        x = at(cr, u); bb = cr.prof[x][1]; d = st if i % 2 == 0 else -st
        knee = (x + kx, bb + 3 + ky + 3)
        for p in line((x, bb), knee): cr.extra += [(p[0], p[1], lt), (p[0], p[1] + 1, mc)]
        for p in line(knee, (x + fx_ + d, H - 1)): cr.extra.append((p[0], p[1], mc))
    return _floor(cr.render([]))


# ------------------------------------------------------------------------------------------------ giant amphipod 38x18
# photos (Eurythenes gryllus; Senckenberg, NHM specimens, Castelnau plate): side-on - a big hump-backed AMPHIPOD, the body an ARCHED,
# laterally flattened shell of overlapping SEGMENT plates, PEACH-ORANGE to red-orange; deep COXAL PLATES skirting the front legs;
# many thin legs; two pairs of antennae forward; the tail (urosome) CURLED DOWN behind with small uropods; a pale long eye.
def giant_amphipod(f, md='move'):
    W, H = 38, 18
    st, tw = gait(f, md)
    cr = Creature(W, H)
    outline(cr, 5, 33, top=[(0, 10), (0.15, 7), (0.35, 5), (0.55, 4.4), (0.75, 5), (0.9, 6.4), (1, 8.4)],
            bot=[(0, 12.6), (0.2, 13.2), (0.5, 13.6), (0.8, 13), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (68, 34, 62) if v < 0.7 else (60, 38, 58))
    for u in (0.14, 0.26, 0.38, 0.5, 0.6, 0.7, 0.8, 0.88):                                          # segment plates
        x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1] - 1)], dk=-2)
    V.mark([(x, ypos(cr, x, 0.7)) for x in range(at(cr, 0.46), at(cr, 0.9))], dk=-2)                  # top of the coxal plates
    V.apply(); finish(cr)
    legc, legd = A(C(66, 34, 60), 230), A(C(54, 36, 56), 230)
    for i, u in enumerate((0.84, 0.74, 0.64, 0.54)):                                                 # front legs, forward-down
        x = at(cr, u); b = cr.prof[x][1]; d = st if i % 2 == 0 else -st
        for p in line((x, b + 1), (x + 2 + d, H - 1)): cr.extra.append((p[0], p[1], legc))
    for i, u in enumerate((0.42, 0.32, 0.22)):                                                       # hind legs, back-down
        x = at(cr, u); b = cr.prof[x][1]; d = -st if i % 2 == 0 else st
        for p in line((x, b + 1), (x - 2 + d, H - 1)): cr.extra.append((p[0], p[1], legd))
    yc = cr.prof[cr.x0][1]
    for (x, y) in ((cr.x0 - 1, yc - 1), (cr.x0 - 2, yc), (cr.x0 - 2, yc + 1), (cr.x0 - 3, yc + 2), (cr.x0 - 2, yc + 2)):  # curled urosome
        cr.extra.append((x, y, A(C(62, 36, 60))))
    for (x, y) in ((cr.x0 - 4, yc + 3), (cr.x0 - 2, yc + 3)): cr.extra.append((x, y, A(C(70, 30, 62), 220)))   # uropods
    t = cr.prof[cr.x1][0]
    for k, (ex, ey) in enumerate(((W - 1, t - 4 - tw), (W - 2, t + 3 + tw))):                         # two pairs of antennae
        for p in line((cr.x1, t + 1 + k), (ex, ey)):
            if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(C(70, 30, 62), 210)))
    xe = at(cr, 0.95); cr.extra += [(xe, cr.prof[xe][0] + 1, A(C(88, 12, 40))), (xe, cr.prof[xe][0] + 2, A(C(76, 18, 40)))]   # pale eye
    return _floor(cr.render([]))


SPECIES = {
    'sp_scarlet_shrimp_move_46x18_4f.png': (scarlet_shrimp, 46, 18, 2),
    'sp_red_deepsea_crab_move_44x22_4f.png': (red_deepsea_crab, 44, 22, 3),
    'sp_tanner_crab_move_44x16_4f.png': (tanner_crab, 44, 16, 3),
    'sp_spiny_king_crab_move_44x22_4f.png': (spiny_king_crab, 44, 22, 3),
    'sp_deep_sea_spider_crab_move_46x26_4f.png': (deep_sea_spider_crab, 46, 26, 3),
    'sp_yeti_crab_move_30x20_4f.png': (yeti_crab, 30, 20, 3),
    'sp_white_squat_lobster_move_42x22_4f.png': (white_squat_lobster, 42, 22, 2),
    'sp_giant_amphipod_move_38x18_4f.png': (giant_amphipod, 38, 18, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
