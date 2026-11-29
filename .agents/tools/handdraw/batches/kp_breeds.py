"""kp_breeds - the fancy goldfish breeds of the koi pond, HAND-DRAWN pixel by pixel (Khoi's brief, 29 Nov 2026).
Anatomy comes from silhouette, proportions, head and fins - not colour:
  ryukin      short deep body, a HUMP high behind a small low pointed head (the nape drops 2 px at once), a narrow peduncle and a
              broad double tail: an upper lobe rising and a longer lower lobe hanging
  ranchu      NO dorsal, one continuous arch from the peduncle over the back to the head, deep compact body, a blunt face, the WEN
              as lumps on the head (also in the silhouette), a short double tail pointing DOWN, rounded fins on the underside
  black moor  deep egg body, big protruding TELESCOPE eyes (a 5 px dome that breaks the head outline), a broad flowing double tail
  oranda      rounded deep body, the WEN as a raised cap over the upper head (it lifts the head outline), a dorsal, a long drooping
              double tail
All share the 48x32 frame and pixel density (body 25-28 px).  Bodies: TOP / BOT = the top and bottom row of every column, chosen as
pixel-art curves (runs that lengthen toward the flat of a curve; S-curves with long runs at both ends; no long 1-1-1 diagonals).
Fins: hand-written row spans {y: (x0, x1)}.  Rendering is the house one (Vol rows, per-pixel outline, fins_v2), colours restrained,
no scale lattice.  Animation A-B-A-C (frame 2 = frame 0): the caudal lobes swing up / down from the root, the pectorals swing
back / forward in the OPPOSITE phase; the body never moves."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from kp_common import fin_fx

W, H = 48, 32
PH = (0, 1, 0, -1)                                  # A-B-A-C


def body(cr, top, bot):
    xs = sorted(top)
    cr.prof = {x: (top[x], bot[x]) for x in xs}
    cr.x0, cr.x1 = xs[0], xs[-1]


def spans_px(cr, spans):
    return {(x, y) for y, (a, b) in spans.items() for x in range(a, b + 1)}


def tail_frame(cr, spans, f, root, amp=1.6):
    """the caudal lobe swings about its root column: a pixel at x moves by amp * phase * ((root - x) / reach) ** 1.2 rows"""
    d = PH[f] * amp; pts = spans_px(cr, spans); reach = max(1, root - min(x for x, _ in pts))
    out = {}
    for x, y in pts:
        w = max(0.0, min(1.0, (root - x) / reach)) ** 1.2
        out[(x, y - int(round(d * w)))] = 1.0
    return dict(px={p: 1.0 for p in out if p not in cr.body and 0 <= p[0] < W and 0 <= p[1] < H}, col=(0, 0, 0))


def hang_frame(cr, spans, f, amp=1.0, phase=-1):
    """a hanging fin (pectoral / pelvic / anal) swings its tip back / forward: x moves by amp * phase * depth below its root row"""
    d = PH[f] * amp * phase; pts = spans_px(cr, spans); y0 = min(y for _, y in pts); h = max(1, max(y for _, y in pts) - y0)
    out = {(x - int(round(d * (y - y0) / h)), y) for x, y in pts}
    return dict(px={p: 1.0 for p in out if p not in cr.body and 0 <= p[0] < W and 0 <= p[1] < H}, col=(0, 0, 0))


def still(cr, spans, f=0, sway=0.0):
    """dorsal: the free tip leans back 1 px on frame 1 and forward on frame 3 (sway), the base stays"""
    pts = spans_px(cr, spans); y1 = max(y for _, y in pts); h = max(1, y1 - min(y for _, y in pts))
    d = PH[f] * sway
    out = {(x - int(round(d * (y1 - y) / h)), y) for x, y in pts}
    return dict(px={p: 1.0 for p in out if p not in cr.body and 0 <= p[0] < W and 0 <= p[1] < H}, col=(0, 0, 0))


def lumps(V, pts):
    """wen texture: a lit pixel with its shadow under it - small, few, restrained"""
    V.mark(pts, dk=1); V.mark([(x, y + 1) for x, y in pts], dk=-1)


# ============================================================= RYUKIN
RYU_TOP = {20: 15, 21: 15, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 9, 28: 8, 29: 8, 30: 8, 31: 7, 32: 7, 33: 7, 34: 6, 35: 6,
           36: 6, 37: 6, 38: 6, 39: 7, 40: 8, 41: 10, 42: 11, 43: 11, 44: 12, 45: 13, 46: 15}
RYU_BOT = {20: 19, 21: 19, 22: 21, 23: 23, 24: 24, 25: 25, 26: 25, 27: 26, 28: 26, 29: 27, 30: 27, 31: 27, 32: 27, 33: 27, 34: 27,
           35: 27, 36: 27, 37: 26, 38: 26, 39: 25, 40: 25, 41: 24, 42: 23, 43: 22, 44: 21, 45: 19, 46: 17}
# the rear is BLUNT: the body is nearly full depth 4 px in front of the neck (2-2 jumps, then 1-1-2-2 runs) - a short deep ball;
# the hump a 5 px crown (x34-38) that drops 2 px at the nape onto a small low head (top 11-13)
RYU_WHITE = {46: 16, 45: 18, 44: 20, 43: 21, 42: 21, 41: 22, 40: 22, 39: 23, 38: 23, 37: 23, 36: 24, 35: 24, 34: 24, 33: 24, 32: 25,
             31: 25, 30: 25, 29: 26, 28: 26}
RYU_DORSAL = {0: (36, 37), 1: (35, 38), 2: (34, 38), 3: (33, 38), 4: (31, 38), 5: (29, 37), 6: (28, 33), 7: (27, 30), 8: (26, 27), 9: (25, 25)}
RYU_UPPER = {5: (2, 4), 6: (1, 6), 7: (1, 7), 8: (1, 9), 9: (1, 10), 10: (1, 12), 11: (1, 14), 12: (1, 15), 13: (2, 17), 14: (2, 19),
             15: (3, 19), 16: (4, 19), 17: (6, 19)}
RYU_LOWER = {18: (8, 19), 19: (6, 19), 20: (4, 19), 21: (3, 18), 22: (2, 17), 23: (1, 16), 24: (1, 15), 25: (1, 14), 26: (1, 13),
             27: (1, 11), 28: (1, 10), 29: (2, 8), 30: (3, 6)}
# one broad FAN from the 5 px peduncle: the upper lobe rises (its top edge ~2:1 from the root), the lower lobe longer and hanging;
# each lobe's trailing edge is convex and a V notch 7 px deep at row 18 splits them
RYU_PELVIC = {28: (35, 38), 29: (34, 38), 30: (33, 37), 31: (33, 35)}
RYU_ANAL = {26: (24, 26), 27: (23, 27), 28: (22, 26), 29: (21, 25), 30: (21, 23)}
RYU_PECT = {24: (41, 43), 25: (40, 42), 26: (39, 41), 27: (39, 40)}


def ryukin(f):
    cr = Creature(W, H); body(cr, RYU_TOP, RYU_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (90, 6, 60) if y >= RYU_WHITE.get(x, 99) else (50, 64, 38))
    V.mark([(41, y) for y in range(12, 20)] + [(40, 20), (40, 21)], dk=-1)                    # gill cover, bowed back
    V.apply(); finish(cr)
    cr.eye = (43, 14, C(64, 40, 45))
    fins = [tail_frame(cr, RYU_UPPER, f, 19), tail_frame(cr, RYU_LOWER, f, 19), still(cr, RYU_DORSAL, f, 0.6),
            hang_frame(cr, RYU_PELVIC, f, 0.6, phase=1), hang_frame(cr, RYU_ANAL, f, 0.6, phase=1), hang_frame(cr, RYU_PECT, f, 1.0, phase=-1)]
    fin_fx(fins, C(58, 56, 40), C(80, 30, 28), rim=C(52, 60, 36), alpha=(222, 150), tip_from=0.6)
    return cr.render(fins)


# ============================================================= RANCHU
RAN_TOP = {19: 19, 20: 19, 21: 17, 22: 15, 23: 14, 24: 13, 25: 12, 26: 11, 27: 11, 28: 10, 29: 10, 30: 9, 31: 9, 32: 9, 33: 8, 34: 8,
           35: 8, 36: 8, 37: 8, 38: 9, 39: 8, 40: 9, 41: 9, 42: 8, 43: 9, 44: 10, 45: 12, 46: 14, 47: 16}
RAN_BOT = {19: 22, 20: 22, 21: 23, 22: 24, 23: 25, 24: 25, 25: 26, 26: 26, 27: 26, 28: 27, 29: 27, 30: 27, 31: 27, 32: 27, 33: 27,
           34: 27, 35: 27, 36: 27, 37: 27, 38: 26, 39: 26, 40: 25, 41: 25, 42: 24, 43: 23, 44: 22, 45: 21, 46: 19, 47: 18}
# DEEP and COMPACT (29 px, 20 deep), NO dorsal: one long arch over the back (crown x33-37) with no hump, the rear falling steeply
# (2-2 drops) onto a LOW 4 px neck (rows 19-22) so the tail hangs below the mid-line; the wen bumps x39 / x42 break the head line
RAN_UPPER = {y + 3: (a, b) for y, (a, b) in {15: (13, 17), 16: (10, 18), 17: (8, 18), 18: (6, 18), 19: (5, 18), 20: (5, 17), 21: (6, 14)}.items()}
RAN_LOWER = {y + 3: (a, b) for y, (a, b) in {22: (15, 18), 23: (11, 18), 24: (9, 17), 25: (7, 16), 26: (6, 15), 27: (6, 13), 28: (7, 11)}.items()}
RAN_ANAL = {26: (22, 25), 27: (21, 25), 28: (21, 24), 29: (22, 23)}
RAN_PELVIC = {28: (34, 37), 29: (33, 37), 30: (33, 36), 31: (34, 35)}
RAN_PECT = {25: (41, 43), 26: (40, 42), 27: (39, 41), 28: (39, 40)}
RAN_WEN = [(40, 10), (43, 10), (41, 12), (44, 12), (46, 15), (42, 15), (45, 17)]


def ranchu(f):
    cr = Creature(W, H); body(cr, RAN_TOP, RAN_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        hx = 38 + abs(y - 14) // 3 + (0, 1, 0, 0, 1)[y % 5]                                    # the red head / wen, a broken curved edge
        if x > hx: return (50, 62, 38)
        if x == hx: return (58, 62, 48)
        return (84, 34, 80) if v > 0.8 else (74, 54, 70)
    V.fill(col)
    lumps(V, RAN_WEN)
    V.apply(); finish(cr)
    cr.eye = (44, 15, C(62, 40, 45))
    fins = [tail_frame(cr, RAN_UPPER, f, 18, 1.3), tail_frame(cr, RAN_LOWER, f, 18, 1.3),
            hang_frame(cr, RAN_PELVIC, f, 0.6, phase=1), hang_frame(cr, RAN_ANAL, f, 0.6, phase=1), hang_frame(cr, RAN_PECT, f, 1.0, phase=-1)]
    fin_fx(fins, C(82, 32, 75), C(90, 14, 80), rim=C(74, 40, 70), alpha=(214, 160))
    return cr.render(fins)


# ============================================================= BLACK MOOR
MOR_TOP = {22: 15, 23: 15, 24: 13, 25: 12, 26: 11, 27: 10, 28: 9, 29: 9, 30: 8, 31: 8, 32: 7, 33: 7, 34: 7, 35: 7, 36: 7, 37: 8,
           38: 10, 39: 11, 40: 10, 41: 9, 42: 9, 43: 9, 44: 10, 45: 14}
MOR_BOT = {22: 19, 23: 19, 24: 21, 25: 22, 26: 23, 27: 24, 28: 25, 29: 25, 30: 26, 31: 26, 32: 26, 33: 27, 34: 27, 35: 27, 36: 26,
           37: 26, 38: 26, 39: 25, 40: 24, 41: 23, 42: 22, 43: 21, 44: 20, 45: 16}
# SHORT and DEEP (24 px, 21 deep): an egg, the crown at mid-body; the head line drops to row 11 behind the eye so the telescope dome
# (rows 9-13, x40-44) stands 2 px clear above it and pokes forward past the face
# the telescope eye: a 5 px dome centred (42, 11) that lifts the head outline (columns 40-44) - ring / iris / pupil / glint
EYE_RING = [(41, 9), (42, 9), (43, 9), (40, 10), (44, 10), (40, 11), (44, 11), (40, 12), (44, 12), (41, 13), (42, 13), (43, 13)]
EYE_IRIS = [(41, 10), (42, 10), (43, 10), (41, 11), (43, 11), (41, 12), (42, 12), (43, 12)]
EYE_PUPIL = [(42, 11), (42, 12)]
EYE_GLINT = [(43, 10)]
MOR_DORSAL = {1: (34, 35), 2: (33, 36), 3: (32, 36), 4: (30, 36), 5: (29, 36), 6: (27, 36), 7: (26, 35), 8: (25, 31), 9: (24, 28),
              10: (23, 26), 11: (22, 24)}
MOR_UPPER = {4: (3, 5), 5: (2, 7), 6: (1, 8), 7: (1, 10), 8: (1, 11), 9: (1, 13), 10: (1, 14), 11: (2, 16), 12: (2, 17), 13: (3, 19),
             14: (4, 19), 15: (5, 19), 16: (7, 19)}
MOR_LOWER = {17: (10, 19), 18: (7, 19), 19: (5, 19), 20: (3, 19), 21: (2, 18), 22: (1, 17), 23: (1, 16), 24: (1, 14), 25: (1, 13),
             26: (2, 11), 27: (2, 10), 28: (2, 8), 29: (3, 7), 30: (4, 5)}
# a broad flowing double fan, the two lobes alike (moor), a notch 14 px deep at row 17, the trailing edge with soft scallops
MOR_PELVIC = {28: (34, 37), 29: (33, 37), 30: (33, 36), 31: (34, 35)}
MOR_ANAL = {26: (26, 28), 27: (25, 29), 28: (24, 28), 29: (24, 27), 30: (24, 25)}
MOR_PECT = {24: (41, 42), 25: (40, 42), 26: (39, 41), 27: (39, 40)}


def black_moor(f):
    cr = Creature(W, H); body(cr, MOR_TOP, MOR_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        e = 0.6 + 0.9 * abs(u - 0.45) ** 1.6                                                     # a dark bronze glow low on the flank
        if v > e + 0.14: return (26, 16, 62)
        return (21, 10, 62) if v > e and (x + y) % 2 == 0 else (16, 6, 280)
    V.fill(col)
    V.mark(EYE_RING, fixed=C(46, 30, 62)); V.mark(EYE_IRIS, fixed=C(22, 14, 50)); V.mark(EYE_PUPIL, fixed=C(6, 2, 280))
    V.mark(EYE_GLINT, fixed=C(92, 4, 90))
    V.apply(); finish(cr)
    fins = [tail_frame(cr, {y: (a + 2, b + 2) for y, (a, b) in MOR_UPPER.items()}, f, 21), tail_frame(cr, {y: (a + 2, b + 2) for y, (a, b) in MOR_LOWER.items()}, f, 21),
            still(cr, MOR_DORSAL, f, 0.6),
            hang_frame(cr, MOR_PELVIC, f, 0.6, phase=1), hang_frame(cr, MOR_ANAL, f, 0.6, phase=1), hang_frame(cr, MOR_PECT, f, 1.0, phase=-1)]
    fin_fx(fins, C(18, 6, 280), C(30, 12, 60), rim=C(34, 18, 65), alpha=(226, 150), tip_from=0.65)
    return cr.render(fins)


# ============================================================= ORANDA
ORA_TOP = {20: 15, 21: 15, 22: 14, 23: 13, 24: 12, 25: 12, 26: 11, 27: 11, 28: 10, 29: 10, 30: 10, 31: 9, 32: 9, 33: 9, 34: 9, 35: 9,
           36: 9, 37: 9, 38: 8, 39: 7, 40: 6, 41: 5, 42: 5, 43: 5, 44: 6, 45: 7, 46: 9, 47: 13}
ORA_BOT = {20: 19, 21: 19, 22: 19, 23: 19, 24: 19, 25: 19, 26: 20, 27: 21, 28: 22, 29: 22, 30: 23, 31: 23, 32: 24, 33: 24, 34: 24,
           35: 24, 36: 24, 37: 24, 38: 24, 39: 23, 40: 23, 41: 22, 42: 22, 43: 21, 44: 20, 45: 19, 46: 17, 47: 15}
ORA_CAP = {37: 9, 38: 10, 39: 11, 40: 11, 41: 12, 42: 12, 43: 12, 44: 12, 45: 13, 46: 13, 47: 14}     # the cap: rows above these
# the wen: ONE rounded dome (crown x41-43) 4 px above the back line, its rear edge sloping, a raspberry of small lumps inside
ORA_WEN = [(41, 6), (43, 7), (39, 8), (45, 9), (41, 9), (43, 10), (46, 11)]
ORA_DORSAL = {4: (33, 34), 5: (32, 35), 6: (31, 36), 7: (29, 36), 8: (27, 36), 9: (26, 30), 10: (24, 27), 11: (23, 24)}
ORA_UPPER = {12: (9, 14), 13: (5, 17), 14: (3, 19), 15: (2, 19), 16: (1, 19), 17: (1, 19), 18: (1, 19), 19: (2, 18), 20: (3, 18)}
ORA_LOWER = {21: (8, 19), 22: (5, 19), 23: (3, 18), 24: (2, 17), 25: (2, 16), 26: (2, 15), 27: (3, 13), 28: (3, 11), 29: (4, 9), 30: (5, 7)}
# a long drooping fan: the upper lobe level then curving down, the lower lobe hanging lowest; a V notch 7 px deep at row 21
ORA_PELVIC = {25: (35, 37), 26: (34, 37), 27: (34, 36), 28: (35, 35)}
ORA_ANAL = {22: (26, 27), 23: (25, 28), 24: (24, 28), 25: (24, 27), 26: (24, 25)}
ORA_PECT = {23: (41, 42), 24: (40, 42), 25: (39, 41), 26: (39, 40)}


def oranda(f):
    cr = Creature(W, H); body(cr, ORA_TOP, ORA_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        cap = ORA_CAP.get(x)
        if cap is not None and (y < cap or (y == cap and (x + y) % 2 == 0)): return (50, 62, 38)      # the red cap
        return (86, 8, 60) if v < 0.3 else (91, 5, 60)
    V.fill(col)
    lumps(V, ORA_WEN)
    V.mark([(42, y) for y in range(14, 20)] + [(41, 20)], dk=-1)                               # gill cover
    V.apply(); finish(cr)
    cr.eye = (44, 14, C(64, 44, 50))
    fins = [tail_frame(cr, ORA_UPPER, f, 19, 1.4), tail_frame(cr, ORA_LOWER, f, 19, 1.4), still(cr, ORA_DORSAL, f, 0.6),
            hang_frame(cr, ORA_PELVIC, f, 0.6, phase=1), hang_frame(cr, ORA_ANAL, f, 0.6, phase=1), hang_frame(cr, ORA_PECT, f, 1.0, phase=-1)]
    fin_fx(fins, C(90, 6, 70), C(92, 4, 80), rim=C(80, 10, 60), alpha=(214, 130))
    return cr.render(fins)


SPECIES = {'kp_ryukin_swim_48x32_4f.png': (ryukin, W, H, 1), 'kp_ranchu_swim_48x32_4f.png': (ranchu, W, H, 1),
           'kp_black_moor_swim_48x32_4f.png': (black_moor, W, H, 1), 'kp_oranda_swim_48x32_4f.png': (oranda, W, H, 1)}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT
    out = os.environ.get('ART_OUT', os.path.join(OUT, 'art'))
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
