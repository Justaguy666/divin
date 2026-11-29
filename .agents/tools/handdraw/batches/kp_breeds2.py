"""kp_breeds2 - goldfish breeds, anatomical revision round 2 (Khoi, 29 Nov 2026).  Hand-drawn pixel by pixel, 48x32, house style
(Vol rows, per-pixel outline, fins_v2 colour / rays / rim).  Output _out/art2 (production sprites untouched).
FIN SYSTEM - every fin its own anatomy, drawn row by row:
  caudal   ONE connected fin: a base that wraps the peduncle end (a little taller than it), flaring into an upper and a lower lobe
           with convex outer contours (steep near the root, flatter toward the tip) and a V notch in the middle of the trailing edge
  dorsal   a broad base along the back (10-12 px), a rounded leading edge, a convex crest running back into a short pennant
  pectoral a small fan rooted IMMEDIATELY behind the gill cover on the lower flank, lying over the body: a dark root, a membrane, one
           ray, a light edge (painted over the body with its own tones) - it swings back / forward opposite to the tail
  pelvic   a small rounded fan under the chest
  anal     a rounded fan on the posterior underside, clear of the pelvic in front and of the caudal lower lobe behind
Animation A-B-A-C (frame 2 = frame 0): the caudal bends about its root, the pectorals sweep in the opposite phase, dorsal / pelvic /
anal tips sway 1 px; roots never move, the body never moves."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, mix
from kp_common import fin_fx

W, H = 48, 32
PH = (0, 1, 0, -1)


def body(cr, top, bot):
    xs = sorted(top); cr.prof = {x: (top[x], bot[x]) for x in xs}; cr.x0, cr.x1 = xs[0], xs[-1]


def spans(sp):
    return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}


def small(ax, ay, rows):
    """a small hand-drawn fin hung from (ax, ay): rows = [(dx0, dx1), ...] for dy = 0, 1, ..."""
    return {(ax + dx, ay + dy) for dy, (a, b) in enumerate(rows) for dx in range(a, b + 1)}


def fin(cr, pts):
    return dict(px={p: 1.0 for p in pts if p not in cr.body and 0 <= p[0] < W and 0 <= p[1] < H}, col=(0, 0, 0))


def bend(pts, f, root, amp):
    """caudal: a pixel at x moves amp * phase * ((root - x) / reach) ** 1.2 rows - the root column stays"""
    d = PH[f] * amp; reach = max(1, root - min(x for x, _ in pts))
    return {(x, y - int(round(d * max(0.0, min(1.0, (root - x) / reach)) ** 1.2))) for x, y in pts}


def sway(pts, f, amp, rooty, down=True):
    """dorsal / pelvic / anal: the free tip leans back (frame 1) / forward (frame 3) by up to amp px, the root row stays"""
    ys = [y for _, y in pts]; far = max(ys) if down else min(ys); span = max(1, abs(far - rooty))
    d = PH[f] * amp
    return {(x - int(round(d * abs(y - rooty) / span)), y) for x, y in pts}


PECT = [[(-1, 'b'), (0, 'b')], [(-4, 'm'), (-3, 'm'), (-2, 'm'), (-1, 'r'), (0, 'b')],
        [(-6, 'e'), (-5, 'm'), (-4, 'm'), (-3, 'r'), (-2, 'm'), (-1, 'm')], [(-7, 'e'), (-6, 'e'), (-5, 'm'), (-4, 'm'), (-3, 'e')],
        [(-6, 'e'), (-5, 'e')]]
# a SWEPT fan lying back along the lower flank (8 long, 5 deep): the root (b) right behind the gill, one ray (r), a light rounded
# edge (e); its lower-rear part comes out below the belly line. Swept back, never hanging straight down (that reads as a leg)


def pectoral(cr, f, bx, by, col, dark, light, a=0.6):
    """the pectoral: a small fan rooted at (bx, by) just behind the gill on the low flank, pointing back-down so its lower half hangs
    below the belly line.  Over the body its tones are mixed into the flank colour (root darker, membrane, one ray, a light edge);
    below the belly it is a translucent fin of the same tones.  Frame 1 sweeps it back (lower rows 1 px back), frame 3 forward -
    opposite to the tail.  Returns the out-of-body part as a fin (pxc)."""
    s = -PH[f]; out = {}
    tone = {'b': (dark, 0.55, 226), 'm': (col, a, 206), 'r': (dark, 0.45, 220), 'e': (light, 0.7, 190)}
    for dy, row in enumerate(PECT):
        sh = s * (1 if dy >= 3 else 0)
        for dx, k in row:
            p = (bx + dx + sh, by + dy); c, t, al = tone[k]
            if p in cr.body: cr.marks[p] = mix(cr.body[p], c, t)
            elif 0 <= p[0] < W and 0 <= p[1] < H: out[p] = (c, al)
    return dict(px={p: 1.0 for p in out}, pxc=out, col=(0, 0, 0), norim=True)


def gill(V, pts):
    V.mark(pts, dk=-1)


# ============================================================= RYUKIN  (kept: the deep ball, the hump, the small low head)
# revised: the rear now narrows through a concave THROAT into the peduncle (runs 3-2 then single steps) instead of a step
RYU_TOP = {19: 15, 20: 15, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 9, 28: 8, 29: 8, 30: 8, 31: 7, 32: 7, 33: 7, 34: 6,
           35: 6, 36: 6, 37: 6, 38: 6, 39: 7, 40: 8, 41: 10, 42: 11, 43: 11, 44: 12, 45: 13, 46: 15}
RYU_BOT = {19: 19, 20: 19, 21: 20, 22: 22, 23: 23, 24: 24, 25: 25, 26: 25, 27: 26, 28: 26, 29: 27, 30: 27, 31: 27, 32: 27, 33: 27,
           34: 27, 35: 27, 36: 27, 37: 26, 38: 26, 39: 25, 40: 25, 41: 24, 42: 23, 43: 22, 44: 21, 45: 19, 46: 17}
# the rear stays BLUNT (full depth 8 px in front of the neck) - the throat column x21 (14..20) eases the step into the 5 px neck
RYU_WHITE = {46: 16, 45: 18, 44: 20, 43: 21, 42: 21, 41: 22, 40: 22, 39: 23, 38: 23, 37: 23, 36: 24, 35: 24, 34: 24, 33: 24, 32: 25,
             31: 25, 30: 25, 29: 25, 28: 25}
# caudal: broad and flowing, the lower lobe longer and drooping; the base wraps the peduncle (rows 13-20 at x18-19)
RYU_TAIL = {4: (2, 3), 5: (1, 5), 6: (1, 7), 7: (1, 10), 8: (1, 12), 9: (1, 14), 10: (2, 16), 11: (2, 17), 12: (3, 18), 13: (4, 19),
            14: (6, 19), 15: (8, 19), 16: (10, 19), 17: (13, 19), 18: (11, 19), 19: (8, 19), 20: (6, 19), 21: (5, 18), 22: (4, 18),
            23: (3, 17), 24: (2, 16), 25: (2, 15), 26: (1, 13), 27: (1, 12), 28: (1, 10), 29: (2, 8), 30: (3, 5)}
RYU_DORSAL = {0: (35, 37), 1: (33, 38), 2: (31, 38), 3: (30, 38), 4: (29, 38), 5: (27, 37), 6: (26, 34), 7: (25, 31), 8: (25, 28),
              9: (24, 26), 10: (24, 25)}


def ryukin(f, parts=None):
    cr = Creature(W, H); body(cr, RYU_TOP, RYU_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (90, 6, 60) if y >= RYU_WHITE.get(x, 99) else (50, 64, 38))
    gill(V, [(41, y) for y in range(12, 20)] + [(40, 20), (40, 21)])
    V.apply(); finish(cr)
    cr.eye = (43, 14, C(64, 40, 45))
    pect = pectoral(cr, f, 40, 23, C(56, 58, 38), C(42, 56, 34), C(82, 26, 34), a=0.75)
    P = dict(caudal=bend(spans(RYU_TAIL), f, 19, 1.6), dorsal=sway(spans(RYU_DORSAL), f, 0.6, 6, down=False),
             pelvic=sway(small(34, 28, [(-5, 0), (-5, -2), (-5, -4)]), f, 0.6, 28),
             anal=sway(small(28, 26, [(-4, 0), (-6, 0), (-6, -2), (-5, -4)]), f, 0.6, 26))
    if parts is not None: parts.update(P); parts['pectoral'] = set(pect['px']) | {p for p, c in cr.marks.items()}
    fins = [fin(cr, P[k]) for k in ('caudal', 'dorsal', 'pelvic', 'anal')]
    fin_fx(fins, C(58, 56, 40), C(80, 30, 28), rim=C(52, 60, 36), alpha=(222, 150), tip_from=0.6)
    return cr.render(fins + [pect])


# ============================================================= RANCHU  (kept: no dorsal, the long arch, the low neck)
# revised: the head - 2 px wen lumps on the head line (x39-40, x42-43) and a brow lump (x45-46), a blunt 6 px face with a mouth
# notch; the wen covers the head top AND the cheeks, its edge broken, a raspberry of 2x2 lumps (lit top / shaded bottom) inside
RAN_TOP = {19: 19, 20: 19, 21: 17, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 11, 28: 10, 29: 10, 30: 9, 31: 9, 32: 9, 33: 8, 34: 8,
           35: 8, 36: 8, 37: 8, 38: 9, 39: 8, 40: 8, 41: 9, 42: 8, 43: 8, 44: 9, 45: 10, 46: 11, 47: 14}
RAN_BOT = {19: 22, 20: 22, 21: 23, 22: 24, 23: 25, 24: 25, 25: 26, 26: 26, 27: 26, 28: 27, 29: 27, 30: 27, 31: 27, 32: 27, 33: 27,
           34: 27, 35: 27, 36: 27, 37: 27, 38: 26, 39: 26, 40: 25, 41: 25, 42: 24, 43: 23, 44: 22, 45: 21, 46: 20, 47: 19}
RAN_LUMPS = [(39, 10), (42, 10), (45, 12), (40, 13), (43, 13), (46, 15), (41, 16), (44, 16), (42, 19), (45, 18)]
# caudal: short, pointing DOWN-back from the low neck; one fin, the upper lobe shorter, the notch at row 24-25
RAN_TAIL = {17: (15, 17), 18: (12, 18), 19: (10, 18), 20: (8, 18), 21: (7, 18), 22: (6, 18), 23: (6, 17), 24: (7, 15), 25: (11, 16),
            26: (9, 17), 27: (8, 17), 28: (7, 16), 29: (7, 14), 30: (8, 12), 31: (9, 10)}


def ranchu(f, parts=None):
    cr = Creature(W, H); body(cr, RAN_TOP, RAN_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        hx = 37 + abs(y - 13) // 3 + (0, 1, 0, 1, 1, 0, 0)[y % 7]                                 # the wen over head top and cheeks
        if x > hx: return (50, 62, 38)
        if x == hx: return (58, 62, 48)
        return (84, 34, 80) if v > 0.8 else (74, 54, 70)
    V.fill(col)
    V.mark([p for x, y in RAN_LUMPS for p in ((x, y), (x + 1, y))], dk=1)
    V.mark([p for x, y in RAN_LUMPS for p in ((x, y + 1), (x + 1, y + 1))], dk=-1)
    V.mark([(47, 18)], dk=-3)                                                                    # the mouth
    V.apply(); finish(cr)
    cr.eye = (44, 15, C(62, 40, 45))
    pect = pectoral(cr, f, 39, 23, C(84, 26, 74), C(62, 46, 62), C(94, 8, 85))
    P = dict(caudal=bend(spans(RAN_TAIL), f, 18, 1.2),
             pelvic=sway(small(34, 28, [(-5, 0), (-5, -1), (-4, -3)]), f, 0.6, 28),
             anal=sway(spans({26: (21, 24), 27: (20, 25), 28: (20, 24), 29: (21, 22)}), f, 0.6, 26))
    if parts is not None: parts.update(P); parts['pectoral'] = set(pect['px']) | {p for p, c in cr.marks.items()}
    fins = [fin(cr, P[k]) for k in ('caudal', 'pelvic', 'anal')]
    fin_fx(fins, C(82, 32, 75), C(90, 14, 80), rim=C(74, 40, 70), alpha=(214, 160))
    return cr.render(fins + [pect])


# ============================================================= BLACK MOOR
# revised: its OWN body - an even egg (the crown a long flat arch at row 9, no hump), 26 px x 18, a blunt head carrying the eye;
# the eye a ROUND 6x6 eyeball (corners cut) standing 2-3 px above the head line and forward over the face: rim lit upper-front /
# dark lower-back, a dark iris, a 2x2 pupil, one glint
MOR_TOP = {21: 15, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 10, 28: 10, 29: 9, 30: 9, 31: 9, 32: 9, 33: 9, 34: 9, 35: 9, 36: 9,
           37: 10, 38: 10, 39: 11, 40: 9, 41: 8, 42: 8, 43: 8, 44: 8, 45: 9, 46: 15}
MOR_BOT = {21: 19, 22: 19, 23: 20, 24: 21, 25: 22, 26: 23, 27: 24, 28: 24, 29: 25, 30: 25, 31: 26, 32: 26, 33: 26, 34: 26, 35: 26,
           36: 26, 37: 25, 38: 25, 39: 24, 40: 24, 41: 23, 42: 22, 43: 21, 44: 20, 45: 19, 46: 17}
EYE = {(x, y) for y, (a, b) in {8: (41, 44), 9: (40, 45), 10: (40, 45), 11: (40, 45), 12: (40, 45), 13: (41, 44)}.items() for x in range(a, b + 1)}
EYE_IN = {(x, y) for y in range(9, 13) for x in range(41, 45)}
EYE_PUPIL = {(42, 10), (43, 10), (42, 11), (43, 11)}
MOR_TAIL = {4: (3, 4), 5: (2, 6), 6: (1, 9), 7: (1, 12), 8: (1, 14), 9: (1, 16), 10: (2, 18), 11: (2, 19), 12: (3, 20), 13: (4, 21),
            14: (6, 21), 15: (8, 21), 16: (11, 21), 17: (14, 21), 18: (11, 21), 19: (8, 21), 20: (6, 21), 21: (4, 21), 22: (3, 20),
            23: (2, 19), 24: (2, 18), 25: (1, 16), 26: (1, 14), 27: (1, 12), 28: (1, 9), 29: (2, 6), 30: (3, 4)}
MOR_DORSAL = {3: (33, 35), 4: (31, 36), 5: (30, 37), 6: (29, 37), 7: (28, 37), 8: (27, 37), 9: (26, 28), 10: (25, 26)}


def black_moor(f, parts=None):
    cr = Creature(W, H); body(cr, MOR_TOP, MOR_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        e = 0.6 + 0.9 * abs(u - 0.45) ** 1.6
        if v > e + 0.14: return (26, 16, 62)
        return (21, 10, 62) if v > e and (x + y) % 2 == 0 else (16, 6, 280)
    V.fill(col)
    for p in EYE - EYE_IN:                                                                       # the eyeball rim: lit upper-front, dark lower-back
        lit = (p[0] - 42.5) - (p[1] - 10.5) > 0
        V.mark([p], fixed=C(54, 34, 64) if lit else C(34, 24, 58))
    V.mark(list(EYE_IN - EYE_PUPIL), fixed=C(24, 16, 52)); V.mark(list(EYE_PUPIL), fixed=C(6, 2, 280))
    V.mark([(43, 10)], fixed=C(94, 4, 90)); V.mark([(44, 9)], fixed=C(40, 22, 60))
    V.apply(); finish(cr)
    pect = pectoral(cr, f, 39, 22, C(36, 14, 60), C(10, 4, 280), C(50, 24, 62), a=0.7)
    P = dict(caudal=bend(spans(MOR_TAIL), f, 21, 1.6), dorsal=sway(spans(MOR_DORSAL), f, 0.6, 8, down=False),
             pelvic=sway(small(34, 27, [(-5, 0), (-5, -2), (-5, -4)]), f, 0.6, 27),
             anal=sway(small(28, 25, [(-4, 0), (-6, 0), (-6, -2), (-5, -4)]), f, 0.6, 25))
    if parts is not None: parts.update(P); parts['pectoral'] = set(pect['px']) | {p for p, c in cr.marks.items()}
    fins = [fin(cr, P[k]) for k in ('caudal', 'dorsal', 'pelvic', 'anal')]
    fin_fx(fins, C(18, 6, 280), C(30, 12, 60), rim=C(34, 18, 65), alpha=(226, 150), tip_from=0.65)
    return cr.render(fins + [pect])


# ============================================================= ORANDA  (kept: the rounded body)
# revised: the WEN grows out of the head - the dome continues the head curve and overhangs the face (x46-47), it wraps the cheek in
# front of the eye (down to row 16), its lower edge is broken by lumps (pink transition pixels) and a raspberry of lumps fills it;
# the dorsal a rounded fan on a broad base; the tail one long drooping fin
ORA_TOP = {20: 15, 21: 15, 22: 14, 23: 13, 24: 12, 25: 12, 26: 11, 27: 11, 28: 10, 29: 10, 30: 10, 31: 9, 32: 9, 33: 9, 34: 9, 35: 9,
           36: 9, 37: 9, 38: 8, 39: 7, 40: 6, 41: 6, 42: 5, 43: 6, 44: 5, 45: 5, 46: 6, 47: 8}
ORA_BOT = {20: 19, 21: 19, 22: 19, 23: 19, 24: 19, 25: 19, 26: 20, 27: 21, 28: 22, 29: 22, 30: 23, 31: 23, 32: 24, 33: 24, 34: 24,
           35: 24, 36: 24, 37: 24, 38: 24, 39: 23, 40: 23, 41: 22, 42: 22, 43: 21, 44: 20, 45: 19, 46: 17, 47: 12}
# the wen: lumps in the outline (x42, x44-45), and it OVERHANGS the face - column 47 is only the hood (rows 8-12), the face and mouth
# sit recessed under it at x46; it wraps the cheek in front of the eye; its colour grows out of the head: deep red core, orange-red lumps, a pink edge dithered into the white
ORA_CAP = {38: 10, 39: 11, 40: 12, 41: 12, 42: 12, 43: 13, 44: 14, 45: 16, 46: 16, 47: 13}
ORA_LUMPS = [(40, 7), (42, 6), (44, 6), (46, 7), (39, 9), (41, 9), (43, 9), (45, 9), (47, 10), (44, 11), (46, 11)]
ORA_TAIL = {11: (8, 13), 12: (4, 17), 13: (2, 19), 14: (1, 19), 15: (1, 19), 16: (1, 19), 17: (1, 19), 18: (2, 19), 19: (3, 19),
            20: (6, 19), 21: (10, 19), 22: (7, 19), 23: (4, 18), 24: (3, 17), 25: (2, 16), 26: (2, 15), 27: (2, 14), 28: (3, 12),
            29: (3, 10), 30: (4, 8), 31: (5, 6)}
ORA_DORSAL = {4: (32, 34), 5: (30, 35), 6: (29, 36), 7: (28, 36), 8: (27, 36), 9: (26, 30), 10: (25, 27), 11: (24, 25)}


def oranda(f, parts=None):
    cr = Creature(W, H); body(cr, ORA_TOP, ORA_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        cap = ORA_CAP.get(x)
        if cap is not None and y < cap:
            d = cap - y
            if d == 1: return (74, 36, 38) if (x + y) % 2 == 0 else (62, 52, 40)             # the edge: pink / orange-red
            if d == 2: return (58, 58, 42)                                                     # orange-red
            return (50, 62, 38)                                                                # the core
        if cap is not None and y == cap and (x + y) % 2 == 0: return (82, 22, 40)            # pink dithered into the white
        return (86, 8, 60) if v < 0.3 else (91, 5, 60)
    V.fill(col)
    V.mark([(x, y) for x, y in ORA_LUMPS], dk=2)
    V.mark([(x, y + 1) for x, y in ORA_LUMPS], dk=-1)
    V.mark([(46, 17)], dk=-3)                                                                    # the mouth under the hood
    gill(V, [(41, y) for y in range(15, 21)])
    V.apply(); finish(cr)
    cr.eye = (43, 15, C(64, 44, 50))
    pect = pectoral(cr, f, 40, 20, C(78, 6, 250), C(64, 8, 250), C(96, 3, 90), a=0.6)
    P = dict(caudal=bend(spans(ORA_TAIL), f, 19, 1.5), dorsal=sway(spans(ORA_DORSAL), f, 0.6, 8, down=False),
             pelvic=sway(small(35, 25, [(-5, 0), (-5, -2), (-5, -4)]), f, 0.6, 25),
             anal=sway(small(29, 23, [(-4, 0), (-6, 0), (-6, -2), (-5, -4)]), f, 0.6, 23))
    if parts is not None: parts.update(P); parts['pectoral'] = set(pect['px']) | {p for p, c in cr.marks.items()}
    fins = [fin(cr, P[k]) for k in ('caudal', 'dorsal', 'pelvic', 'anal')]
    fin_fx(fins, C(90, 6, 70), C(92, 4, 80), rim=C(80, 10, 60), alpha=(214, 130))
    return cr.render(fins + [pect])


BREEDS = {'ryukin': ryukin, 'ranchu': ranchu, 'black_moor': black_moor, 'oranda': oranda}
SHAPES = {'ryukin': (RYU_TOP, RYU_BOT), 'ranchu': (RAN_TOP, RAN_BOT), 'black_moor': (MOR_TOP, MOR_BOT), 'oranda': (ORA_TOP, ORA_BOT)}
PECT_AT = {'ryukin': (39, 19), 'ranchu': (38, 20), 'black_moor': (38, 19), 'oranda': (40, 18)}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT
    out = os.environ.get('ART_OUT', os.path.join(OUT, 'art2'))
    for n, fn in BREEDS.items():
        name = 'kp_%s_swim_48x32_4f.png' % n
        sheet([[fn(i) for i in range(4)]], W, H).save(os.path.join(out, name)); print('built', name)
