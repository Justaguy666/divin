"""Oranda - round 3 prototype (Khoi, 29 Nov 2026).  The WHOLE sprite is painted by hand, pixel by pixel, with the game's palette
(colours sampled from the round-2 oranda) and the game's outline rule (an edge pixel = a darker shade of its own region).  No shared
renderer: Vol and pal.fins_v2 (which gave every fin the same straight rays and two hard colour bands) are not used.
Experimental only - writes to this folder, never to the game."""
import math, os, sys
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 48, 32
# ---------------------------------------------------------------- palette (rgba)
PAL = {
    '1': (238, 227, 221, 255), '2': (228, 212, 202, 255), '3': (218, 206, 198, 255), '4': (205, 191, 183, 255),   # white body ramp
    'O': (161, 147, 138, 255), 'o': (190, 178, 171, 255),                                                       # body outline top / belly
    'r': (203, 77, 57, 255), 'l': (240, 116, 88, 255), 'R': (168, 52, 40, 255), 'Q': (112, 26, 20, 255),         # wen red, lump lit / shade, outline
    'p': (226, 136, 116, 255), 'q': (240, 204, 192, 255), 'P': (176, 96, 82, 255), 'S': (138, 36, 28, 255),                              # wen pink, pale wen, pink outline
    'K': (24, 18, 18, 255), 'E': (250, 248, 242, 255), 'n': (214, 150, 132, 255), 'm': (120, 60, 52, 255),        # eye, socket, mouth
    'g': (198, 184, 176, 255),                                                                                  # gill line
    'a': (236, 230, 228, 255), 'b': (198, 186, 180, 255), 'c': (166, 150, 142, 255),                            # pectoral over the body
    'F': (226, 214, 205, 236), 'f': (235, 225, 216, 206), 'h': (237, 231, 225, 176), 't': (241, 237, 233, 140),  # fin membrane root -> tip
    'x': (208, 196, 188, 226), 'y': (214, 206, 199, 186), 'e': (214, 196, 186, 230), 'u': (226, 214, 206, 196),  # rays near / far, rim near / far
}
# ---------------------------------------------------------------- the body silhouette (round 2 proportions kept; the hood reshaped)
TOP = {20: 15, 21: 15, 22: 14, 23: 13, 24: 12, 25: 12, 26: 11, 27: 11, 28: 10, 29: 10, 30: 10, 31: 9, 32: 9, 33: 9, 34: 9, 35: 9, 36: 9,
       37: 9, 38: 8, 39: 7, 40: 6, 41: 5, 42: 5, 43: 6, 44: 5, 45: 5, 46: 6, 47: 8}
BOT = {20: 19, 21: 19, 22: 19, 23: 19, 24: 19, 25: 19, 26: 20, 27: 21, 28: 22, 29: 22, 30: 23, 31: 23, 32: 24, 33: 24, 34: 24, 35: 24,
       36: 24, 37: 24, 38: 24, 39: 23, 40: 23, 41: 22, 42: 22, 43: 21, 44: 20, 45: 19, 46: 17, 47: 14}
# the back line rises without a step into the hood (x37 9 -> x38 8 -> x39 7 -> x40 6): the wen is the head swelling, not a lid; two
# soft lumps (x41-42, x44-45) and a dip (x43) on its crown; the hood swells forward over the face (x46-47) and down over the cheek
# ---------------------------------------------------------------- the hood, painted (x37..47, rows 5..17); '.' = the plain body
HOOD = {5:  "....rr.rr..",
        6:  "...prrlrrl.",
        7:  "..pRrlrRrl.",
        8:  ".qprRrlrlRr",
        9:  ".qprlrRrRrl",
        10: ".qpprRrlrrR",
        11: "..qpprlrRpp",
        12: "...pprRpq1q",
        13: ".....pEq1pq",
        14: ".....nKnq1m",
        15: "......np1q.",
        16: ".......qpq.",
        17: "........1q."}
# red lumps on the crown fade through pink lumps into PALE lumps on the cheek around and in front of the eye: the wen's texture runs
# on past its red, so the growth reads as one swollen head (red on top, as on a red-cap) - not a red lid with a hard edge
GILL = [(41, 16), (41, 17), (40, 18), (40, 19), (40, 20)]                                    # the gill cover's rear edge, bowed back
# ---------------------------------------------------------------- fins, drawn row by row ('#' = fin), rays by hand
DORSAL = {2: (32, 34), 3: (31, 36), 4: (30, 36), 5: (29, 37), 6: (28, 37), 7: (28, 37), 8: (27, 37), 9: (26, 30), 10: (25, 27),
          11: (24, 25), 12: (23, 23)}
DORSAL_RAYS = [(36, 8), (36, 7), (35, 6), (35, 5), (34, 4), (34, 3),              # the leading rays, long and nearly upright
               (33, 8), (33, 7), (32, 6), (32, 5), (31, 4),
               (30, 8), (29, 7), (29, 6), (28, 6),
               (28, 9), (27, 9), (26, 10), (25, 10), (24, 11)]                    # the trailing rays lie back along the body
# a broad base along the back (x23-37), the leading edge curving up (37,8 -> 36,5 -> 34,3), a rounded crest, the trailing edge
# sweeping back and down past the base into a short soft tip at (23,12) - rays lean back with it
TAIL = {10: (10, 15), 11: (7, 17), 12: (4, 18), 13: (2, 19), 14: (0, 19), 15: (0, 19), 16: (1, 19), 17: (3, 19), 18: (6, 19),
        19: (11, 19), 20: (8, 19), 21: (5, 18), 22: (3, 17), 23: (2, 16), 24: (1, 15), 25: (1, 14), 26: (1, 13), 27: (2, 12),
        28: (2, 10), 29: (3, 5), 30: (4, 4)}
TAIL_EXTRA = [(8, 29), (9, 29)]                                                    # the lower lobe's trailing edge waves (a scallop)
# the upper lobe is a narrower ribbon that droops at its end (rows 14-16 reach x0); the lower lobe is a broad fan sweeping down;
# a notch at row 19 (apex x11) and a FOLD line where the two lobes overlap; rays are continuous lines fanning from the root
TAIL_RAYS = [(18, 14), (17, 13), (16, 13), (15, 12), (14, 12), (13, 12), (12, 12), (11, 12), (10, 12), (9, 12), (8, 13), (7, 13), (6, 13),
             (5, 14), (4, 14), (3, 14),
             (18, 16), (17, 16), (16, 16), (15, 16), (14, 16), (13, 16), (12, 16), (11, 16), (10, 16), (9, 16), (8, 16), (7, 16), (6, 16),
             (5, 16), (4, 16), (3, 16),
             (18, 18), (17, 18), (16, 18), (15, 18), (14, 19), (13, 19), (12, 19),                                      # the fold
             (18, 20), (17, 20), (16, 21), (15, 21), (14, 22), (13, 22), (12, 23), (11, 23), (10, 24), (9, 24), (8, 25), (7, 25),
             (6, 26), (5, 26), (4, 27),
             (18, 22), (17, 22), (16, 23), (15, 24), (14, 24), (13, 25), (12, 26), (11, 26), (10, 27), (9, 28), (8, 28)]
ROOT = (19, 17)
PELVIC = {23: (28, 30), 24: (26, 29), 25: (25, 28), 26: (25, 26)}
PELVIC_RAYS = [(29, 23), (28, 24), (27, 25), (26, 26)]
ANAL = {20: (23, 26), 21: (21, 25), 22: (21, 23), 23: (21, 22)}
ANAL_RAYS = [(25, 20), (24, 21), (23, 21), (22, 22)]
# the pectoral: a swept fan rooted right behind the gill (x38-39, row 19), lying back along the lower flank: a cool membrane (a),
# two rays (b) fanning from the root and a soft dark contour (c) all round its free edge so the fan shape reads on the white body;
# its tip spills below the belly line
PECT_BODY = {(38, 19): 'b', (39, 19): 'b', (39, 20): 'b',
             (35, 20): 'c', (36, 20): 'a', (37, 20): 'a', (38, 20): 'a',
             (33, 21): 'c', (34, 21): 'a', (35, 21): 'a', (36, 21): 'b', (37, 21): 'a', (38, 21): 'c',
             (32, 22): 'c', (33, 22): 'a', (34, 22): 'b', (35, 22): 'a', (36, 22): 'a', (37, 22): 'c',
             (31, 23): 'c', (32, 23): 'a', (33, 23): 'b', (34, 23): 'a', (35, 23): 'a', (36, 23): 'c',
             (32, 24): 'c', (33, 24): 'a', (34, 24): 'b', (35, 24): 'c'}
PECT_OUT = {(31, 25): 'e', (32, 25): 'f', (33, 25): 'x', (34, 25): 'f', (35, 25): 'e',
            (31, 26): 'u', (32, 26): 'h', (33, 26): 'y', (34, 26): 'u', (32, 27): 'u', (33, 27): 't'}

PH = (0, 1, 0, -1)


def body_px():
    return {(x, y) for x in TOP for y in range(TOP[x], BOT[x] + 1)}


def paint(f=0):
    B = body_px(); img = {}
    # body ramp: the row under the top edge a step darker, the belly darkening over the lower 0.42, the peduncle a step darker
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y
            c = '1'
            if dt == 1 and h >= 6: c = '2'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if db == 1: c = '4'
            if x <= 22 and c in '12': c = '2' if c == '1' else '3'
            img[(x, y)] = c
    for y, row in HOOD.items():
        for i, ch in enumerate(row):
            if ch != '.' and (37 + i, y) in B: img[(37 + i, y)] = ch
    for p, k in (((36, 9), 'q'), ((36, 10), 'p'), ((37, 12), 'q'), ((38, 13), 'q')):
        if p in B: img[p] = k
    for p in GILL: img[p] = 'g'
    # the pectoral over the flank, swept back on frame 1 / forward on frame 3 (its root stays)
    s = -PH[f]
    for (x, y), k in PECT_BODY.items():
        q = (x + (s if y >= 22 else 0), y)
        if q in B: img[q] = k
    # outline: every body pixel with an open side takes its region's dark shade
    special = {'K', 'E', 'm'}
    out = {}
    for (x, y), c in img.items():
        if c in special: out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            if c in 'rlRQ': out[(x, y)] = 'S'
            elif c in 'pqP' and y < 13: out[(x, y)] = 'P'
            else: out[(x, y)] = 'O' if y <= (TOP[x] + BOT[x]) / 2 else 'o'
        else: out[(x, y)] = c
    # fins (behind the body): hand-drawn masks, tones by distance from the fin root, rims on the outer edge, rays as drawn
    def fin(mask, rays, root, near=4, mid=9, far=14):
        rs = set(rays)
        for p in mask:
            if p in B: continue
            d = math.hypot(p[0] - root[0], p[1] - root[1])
            k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
            if p in rs: k = 'x' if d < mid else 'y'
            edge = any(q not in mask and q not in B for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)))
            if edge: k = 'e' if d < mid else 'u'
            if p not in out: out[p] = k
    def spans(sp): return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}
    # caudal: one fin; on frame 1 the lobes curl UP and the lower lobe opens, on frame 3 they droop and the upper lobe folds down
    tail = spans(TAIL) | set(TAIL_EXTRA); rays = list(TAIL_RAYS)
    def bend(p):
        x, y = p; w = max(0.0, min(1.0, (19 - x) / 19.0))
        d = PH[f] * (3.0 * w ** 1.5)                                  # curvature: the tip moves 2 px, the middle < 1
        lift = PH[f] * (1.4 * w if y < ROOT[1] else -1.0 * w)          # the lobes open (frame 1) / close (frame 3) about the notch
        return (x, int(round(y - d - lift)))
    # sample BACKWARDS (destination -> source) so the bent tail has no holes or split streaks
    def src(x, y):
        w = max(0.0, min(1.0, (19 - x) / 19.0)); d = PH[f] * (3.0 * w ** 1.5)
        lift = PH[f] * (1.4 * w if y < ROOT[1] else -1.0 * w)
        return (x, int(round(y + d + lift)))
    rs = set(rays)
    dest = {(x, y) for x in range(0, 21) for y in range(0, H) if src(x, y) in tail}
    fin(dest, [p for p in dest if src(*p) in rs], ROOT, near=4, mid=10, far=16)
    dsw = PH[f]
    dors = {(x - int(round(dsw * 0.8 * (12 - y) / 9)) if y < 9 else x, y) for x, y in spans(DORSAL)}
    fin(dors, [(x - int(round(dsw * 0.8 * (12 - y) / 9)) if y < 9 else x, y) for x, y in DORSAL_RAYS], (31, 10), near=3, mid=6, far=9)
    fin(spans(PELVIC), PELVIC_RAYS, (30, 22), near=2, mid=4, far=6)
    fin(spans(ANAL), ANAL_RAYS, (25, 19), near=2, mid=4, far=6)
    for (x, y), c in list(out.items()):
        if (x, y) in B and c in 'Oo':
            opens = [q for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q not in B]
            if opens and all(q in out for q in opens): out[(x, y)] = '3' if y < 20 else '4'
    for (x, y), k in PECT_OUT.items():
        q = (x + s, y)
        if q not in B: out[q] = k
    return out


def render(f=0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    for (x, y), k in paint(f).items():
        if 0 <= x < W and 0 <= y < H: px[x, y] = PAL[k]
    return im


if __name__ == '__main__':
    sheet = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
    for i in range(4): sheet.paste(render(i), (i * W, 0))
    sheet.save(os.path.join(OUT, 'oranda_r3_swim_48x32_4f.png')); print('ok')
