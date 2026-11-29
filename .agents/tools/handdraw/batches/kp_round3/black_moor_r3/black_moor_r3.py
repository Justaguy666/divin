"""Black Moor - round 3, hand-painted to the approved Oranda R3 benchmark.  Its OWN body: a deep egg body, a blunt head carrying
a TELESCOPE EYE - a domed bulb that stands out of the head line above and in front - a moderate dorsal and a balanced double tail
(two lobes of near-equal size, not mirror copies).  The game's black-moor colours (sampled from round 2): velvet black body with a
cool top light and a bronze sheen low on the flank, dark translucent fins with bronze rims.
Experimental only - nothing goes into the game."""
import math, os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 48, 32
PAL = {
    '1': (37, 40, 48, 255), '2': (54, 58, 68, 255), '3': (22, 26, 33, 255), '4': (46, 33, 24, 255), 'B': (62, 42, 27, 255),
    'O': (19, 21, 27, 255), 'o': (31, 22, 16, 255),
    'v': (12, 13, 16, 255), 'M': (96, 80, 64, 255), 'N': (64, 56, 50, 255), 'K': (6, 6, 8, 255), 'E': (226, 222, 214, 255),
    'm': (10, 10, 12, 255), 'g': (58, 46, 38, 255),
    'a': (64, 68, 78, 255), 'b': (46, 49, 58, 255), 'c': (100, 75, 54, 255),
    'F': (41, 44, 52, 232), 'f': (41, 44, 52, 212), 'h': (44, 46, 54, 194), 't': (86, 67, 55, 172),
    'x': (66, 68, 78, 226), 'y': (72, 72, 80, 198), 'e': (100, 75, 54, 226), 'u': (86, 67, 55, 192),
}
# an egg: deepest under the dorsal (x28-34), the back rolling down into a short tapered snout (x45-46) under the eye
TOP = {20: 15, 21: 14, 22: 12, 23: 11, 24: 10, 25: 9, 26: 9, 27: 8, 28: 8, 29: 7, 30: 7, 31: 7, 32: 7, 33: 7, 34: 7, 35: 8,
       36: 8, 37: 9, 38: 9, 39: 10, 40: 11, 41: 12, 42: 13, 43: 14, 44: 15, 45: 15, 46: 16}
BOT = {20: 19, 21: 20, 22: 21, 23: 22, 24: 23, 25: 23, 26: 24, 27: 25, 28: 25, 29: 26, 30: 26, 31: 26, 32: 26, 33: 26, 34: 25,
       35: 25, 36: 24, 37: 23, 38: 23, 39: 22, 40: 22, 41: 21, 42: 21, 43: 20, 44: 20, 45: 19, 46: 18}
# the telescope eye (x40..46, rows 9..14): a big round bulb that stands clear of the head line above (rows 9-12) and in
# front (x45-46);
# dark rim, a bronze iris, a big pupil with one highlight
EYE = {9:  ".vvvv..",
       10: "vMMNMv.",
       11: "vNKKEMv",
       12: "vMKKKNv",
       13: ".vNMMNv",
       14: "..vvvv."}
# the bronze sheen: an irregular patch low on the flank behind the gill, thinning toward the tail
SHEEN = {(30, 21), (31, 21), (32, 21), (33, 21), (34, 21), (29, 22), (30, 22), (31, 22), (32, 22), (33, 22), (34, 22), (35, 22),
         (27, 22), (26, 23), (27, 23), (28, 23), (29, 23), (30, 23), (31, 23), (32, 23), (33, 23), (34, 23), (23, 21), (24, 22),
         (25, 22), (35, 21), (36, 21), (37, 20), (36, 20)}
GILL = [(40, 16), (39, 17), (39, 18), (39, 19), (40, 20)]
DORSAL = {2: (30, 32), 3: (28, 34), 4: (27, 35), 5: (26, 35), 6: (25, 35), 7: (24, 30), 8: (23, 27), 9: (22, 25), 10: (21, 23),
          11: (20, 21), 12: (20, 21)}
DORSAL_RAYS = [(34, 6), (34, 5), (33, 4), (33, 3), (32, 2), (31, 6), (31, 5), (30, 4), (30, 3), (28, 7), (28, 6), (27, 5), (27, 4),
               (26, 8), (25, 8), (24, 8), (23, 9), (22, 10)]
TAIL = {6: (6, 9), 7: (4, 12), 8: (3, 14), 9: (2, 15), 10: (2, 17), 11: (2, 18), 12: (3, 19), 13: (4, 20), 14: (5, 20), 15: (7, 20),
        16: (9, 20), 17: (10, 20), 18: (8, 20), 19: (6, 20), 20: (4, 20), 21: (3, 20), 22: (2, 19), 23: (2, 18), 24: (2, 17),
        25: (2, 15), 26: (3, 14), 27: (4, 12), 28: (6, 10), 29: (7, 8)}
TAIL_EXTRA = [(1, 10), (1, 11), (1, 24)]
ROOT = (20, 17)
# balanced: the lobes are near equal (upper reaches row 6, lower row 29) but their edges differ - the upper lobe's tip is pointed,
# the lower lobe's edge is fuller; a notch at row 17 (apex x10)
TAIL_TIPS = [(6, 6), (3, 8), (2, 11), (5, 14), (9, 16), (7, 18), (3, 21), (2, 24), (3, 27), (6, 29)]
PELVIC = {26: (28, 30), 27: (27, 30), 28: (26, 29), 29: (26, 27)}
PELVIC_RAYS = [(29, 27), (28, 28), (27, 29)]
ANAL = {22: (22, 25), 23: (21, 25), 24: (20, 24), 25: (20, 22)}
ANAL_RAYS = [(24, 23), (23, 24), (22, 25)]
PECT_BODY = {(38, 19): 'b', (39, 19): 'b', (38, 20): 'b',
             (35, 20): 'c', (36, 20): 'a', (37, 20): 'a',
             (34, 21): 'c', (35, 21): 'a', (36, 21): 'b', (37, 21): 'a', (38, 21): 'c',
             (33, 22): 'c', (34, 22): 'a', (35, 22): 'b', (36, 22): 'a', (37, 22): 'c',
             (33, 23): 'c', (34, 23): 'a', (35, 23): 'b', (36, 23): 'c',
             (33, 24): 'c', (34, 24): 'a', (35, 24): 'c'}
PECT_OUT = {(36, 25): 'u', (34, 26): 'e', (35, 26): 'f', (36, 26): 'e', (32, 27): 'e', (33, 27): 'f', (34, 27): 'x', (35, 27): 'e',
            (32, 28): 'u', (33, 28): 'h', (34, 28): 'u', (33, 29): 't'}
PH = (0, 1, 0, -1)


def eye_px(): return {(40 + i, y) for y, row in EYE.items() for i, ch in enumerate(row) if ch != '.'}
def body_px(): return {(x, y) for x in TOP for y in range(TOP[x], BOT[x] + 1)} | eye_px()


def curve(a, b, sag):
    (x0, y0), (x1, y1) = a, b; n = max(abs(x1 - x0), abs(y1 - y0)); pts = []
    for i in range(n + 1):
        t = i / n; pts.append((int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))))
    return pts


def paint(f=0):
    B = body_px(); img = {}
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y; c = '1'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if (x, y) in SHEEN: c = 'B' if (x + y) % 3 else '4'
            if db == 1: c = '4'
            img[(x, y)] = c
    for p in GILL: img[p] = 'g'
    s = -PH[f]
    for (x, y), k in PECT_BODY.items():
        q = (x + (s if y >= 22 else 0), y)
        if q in B: img[q] = k
    E = eye_px(); out = {}
    for (x, y), c in img.items():
        if (x, y) in E: continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'O' if y <= (TOP[x] + BOT[x]) / 2 else 'o'
        else: out[(x, y)] = c
    for y, row in EYE.items():
        for i, ch in enumerate(row):
            if ch != '.': out[(40 + i, y)] = ch
    out[(46, 18)] = 'm'; out[(45, 19)] = 'm'                           # the mouth at the tip of a short snout

    def fin(mask, rays, root, near, mid, far):
        rs = set(rays)
        for p in mask:
            if p in B: continue
            d = math.hypot(p[0] - root[0], p[1] - root[1])
            k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
            if p in rs: k = 'x' if d < mid else 'y'
            if any(q not in mask and q not in B for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))):
                k = 'e' if d < mid else 'u'
            if p not in out: out[p] = k
    def spans(sp): return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}
    tail = spans(TAIL) | set(TAIL_EXTRA); rays = set()
    for tip in TAIL_TIPS:
        sag = 0.0 if abs(tip[1] - ROOT[1]) < 3 else (-1.2 if tip[1] < ROOT[1] else 1.2)
        rays |= set(curve(ROOT, tip, sag)[1:-1])
    def src(x, y):
        w = max(0.0, min(1.0, (20 - x) / 20.0)); d = PH[f] * (3.0 * w ** 1.5)
        lift = PH[f] * (1.4 * w if y < ROOT[1] else -1.2 * w)
        return (x, int(round(y + d + lift)))
    dest = {(x, y) for x in range(0, 22) for y in range(0, H) if src(x, y) in tail}
    fin(dest, [p for p in dest if src(*p) in rays], ROOT, near=5, mid=11, far=17)
    sw = lambda x, y: (x - int(round(PH[f] * 0.8 * (7 - y) / 5)) if y < 7 else x, y)
    fin({sw(*p) for p in spans(DORSAL)}, [sw(*p) for p in DORSAL_RAYS], (30, 9), near=3, mid=6, far=9)
    fin(spans(PELVIC), PELVIC_RAYS, (29, 25), near=2, mid=3, far=5)
    fin(spans(ANAL), ANAL_RAYS, (24, 21), near=2, mid=3, far=5)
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
    sh = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
    for i in range(4): sh.paste(render(i), (i * W, 0))
    sh.save(os.path.join(OUT, 'black_moor_r3_swim_48x32_4f.png')); print('ok')
