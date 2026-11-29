"""Ryukin - round 3, hand-painted to the approved Oranda R3 benchmark (same palette families, same outline rule, same fin
treatment).  Its OWN body: a small pointed head, a steep hump rising right behind the nape, a deep compact belly and a broad,
long double tail.  Red-and-white: red over the head, the hump and the back, white belly; red at the fin bases.
Experimental only - nothing goes into the game."""
import math, os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 48, 32
PAL = {
    '1': (238, 227, 221, 255), '2': (228, 212, 202, 255), '3': (218, 206, 198, 255), '4': (205, 191, 183, 255),
    'O': (161, 147, 138, 255), 'o': (190, 178, 171, 255),
    'r': (206, 72, 52, 255), 'l': (238, 112, 84, 255), 'R': (172, 50, 38, 255), 'S': (128, 30, 24, 255),
    'p': (230, 150, 128, 255),                                                            # red -> white blend pixel
    'K': (24, 18, 18, 255), 'E': (250, 248, 242, 255), 'm': (110, 40, 32, 255), 'g': (150, 40, 30, 255),
    'a': (236, 230, 228, 255), 'b': (198, 186, 180, 255), 'c': (166, 150, 142, 255),
    'F': (226, 214, 205, 236), 'f': (235, 225, 216, 206), 'h': (237, 231, 225, 176), 't': (241, 237, 233, 140),
    'x': (208, 196, 188, 226), 'y': (214, 206, 199, 186), 'e': (214, 196, 186, 230), 'u': (226, 214, 206, 196),
    'G': (214, 92, 70, 238), 'X': (186, 62, 46, 236),                                     # red fin base, red ray
}
# body: hump peaks at x32-34 (row 5), front slope steep (x35->x41, 6 rows down in 7 px), a little nape dip at x41-42 before the
# head, rear slope long and even down to the peduncle; belly deepest under the hump (row 26) - deep and short, not an oval
TOP = {20: 15, 21: 14, 22: 12, 23: 11, 24: 10, 25: 9, 26: 8, 27: 7, 28: 7, 29: 6, 30: 6, 31: 5, 32: 5, 33: 5, 34: 5, 35: 5,
       36: 5, 37: 6, 38: 7, 39: 8, 40: 9, 41: 10, 42: 11, 43: 12, 44: 13, 45: 15, 46: 16}
BOT = {20: 19, 21: 20, 22: 20, 23: 21, 24: 22, 25: 23, 26: 24, 27: 24, 28: 25, 29: 25, 30: 26, 31: 26, 32: 26, 33: 26, 34: 26,
       35: 26, 36: 26, 37: 25, 38: 25, 39: 24, 40: 24, 41: 23, 42: 22, 43: 21, 44: 20, 45: 19, 46: 18}
# every edge is a curve: the hump is a flat-topped dome (x31-36) that falls away faster and faster to the peduncle; in front it
# drops steeply then flattens into the nape (x41-42) so the small head sits low in front of it; the belly is a round bowl
# red covers the head and the hump; its lower edge wanders (not a band): low on the head, up under the dorsal, a red lobe down the
# flank behind the gill, rising again toward the tail
RED_LOW = {20: 16, 21: 16, 22: 15, 23: 15, 24: 14, 25: 14, 26: 14, 27: 15, 28: 16, 29: 18, 30: 19, 31: 20, 32: 20, 33: 19,
           34: 18, 35: 16, 36: 15, 37: 15, 38: 16, 39: 18, 40: 19, 41: 20, 42: 20, 43: 20, 44: 20, 45: 20, 46: 19}
# red's lower edge is a wandering line: a red saddle hangs down the mid flank (x29-34), white climbs up behind the gill (x36-37)
EYE = (42, 15)                        # highlight above, pupil below (house 2 px eye), in a pale ring
GILL = [(40, 13), (40, 14), (39, 15), (39, 16), (39, 17), (39, 18), (40, 19)]
DORSAL = {0: (31, 33), 1: (29, 34), 2: (28, 35), 3: (27, 36), 4: (26, 36), 5: (25, 36), 6: (24, 31), 7: (23, 28), 8: (22, 26),
          9: (21, 25), 10: (20, 23), 11: (20, 22), 12: (19, 20)}
# tall sail on the hump: leading edge nearly upright (x35-36), rounded crest, the trailing edge sweeping far back and ending in a
# soft point that hangs over the peduncle (19,12)
DORSAL_RAYS = [(35, 4), (35, 3), (34, 2), (34, 1), (32, 4), (32, 3), (31, 2), (31, 1), (30, 0),
               (29, 6), (29, 5), (28, 4), (28, 3), (26, 7), (25, 6), (24, 7), (23, 8), (22, 9), (21, 10)]
TAIL = {3: (5, 8), 4: (3, 11), 5: (2, 13), 6: (1, 15), 7: (1, 16), 8: (1, 17), 9: (2, 18), 10: (3, 19), 11: (3, 20), 12: (4, 20),
        13: (5, 20), 14: (6, 20), 15: (7, 20), 16: (8, 20), 17: (7, 20), 18: (5, 20), 19: (4, 20), 20: (3, 20), 21: (2, 20),
        22: (1, 19), 23: (1, 18), 24: (1, 17), 25: (1, 15), 26: (2, 14), 27: (2, 12), 28: (3, 10), 29: (5, 8), 30: (6, 7)}
TAIL_EXTRA = [(4, 2), (0, 7), (0, 23), (0, 24)]          # the lobes' tips flare a pixel further
ROOT = (20, 17)
# hand-picked ray ends on the free edge; each ray is drawn as a gentle curve (it sags toward the lobe's outer edge)
TAIL_TIPS = [(5, 3), (2, 5), (1, 8), (3, 11), (5, 14), (8, 16), (5, 18), (2, 21), (1, 24), (2, 27), (5, 29)]
PELVIC = {26: (31, 33), 27: (30, 33), 28: (29, 32), 29: (29, 30)}
PELVIC_RAYS = [(32, 27), (31, 28), (30, 29)]
ANAL = {23: (22, 26), 24: (21, 25), 25: (20, 24), 26: (20, 22)}
ANAL_RAYS = [(25, 23), (24, 24), (23, 25), (22, 26)]
PECT_BODY = {(39, 20): 'b', (40, 21): 'b', (39, 21): 'b',
             (36, 21): 'c', (37, 21): 'a', (38, 21): 'a',
             (35, 22): 'c', (36, 22): 'a', (37, 22): 'b', (38, 22): 'a', (39, 22): 'c',
             (34, 23): 'c', (35, 23): 'a', (36, 23): 'b', (37, 23): 'a', (38, 23): 'c',
             (34, 24): 'c', (35, 24): 'a', (36, 24): 'b', (37, 24): 'c'}
PECT_OUT = {(33, 25): 'e', (34, 25): 'f', (35, 25): 'x', (36, 25): 'f', (37, 25): 'e',
            (33, 26): 'u', (34, 26): 'h', (35, 26): 'y', (36, 26): 'u', (34, 27): 'u', (35, 27): 't'}
PH = (0, 1, 0, -1)


def body_px(): return {(x, y) for x in TOP for y in range(TOP[x], BOT[x] + 1)}


def curve(a, b, sag):
    (x0, y0), (x1, y1) = a, b; n = max(abs(x1 - x0), abs(y1 - y0)); pts = []
    for i in range(n + 1):
        t = i / n; x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)
        pts.append((int(round(x)), int(round(y))))
    return pts


def paint(f=0):
    B = body_px(); img = {}
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y; red = y <= RED_LOW[x]
            if red:
                c = 'r'
                if db <= n and y < RED_LOW[x]: c = 'R'                          # red on the lower body sits in the belly shade
                if y == RED_LOW[x] and (x + y) % 2 and x < 40: c = 'p'          # broken lower edge melts into the white
            else:
                c = '1'
                if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
                if db == 1: c = '4'
            if x <= 22 and c in '12': c = '2' if c == '1' else '3'
            img[(x, y)] = c
    ex, ey = EYE
    for q in ((ex - 1, ey), (ex + 1, ey), (ex, ey + 1), (ex - 1, ey - 1), (ex + 1, ey - 1)): img[q] = 'p'
    img[(ex, ey - 1)] = 'E'; img[(ex, ey)] = 'K'
    for q in GILL: img[q] = 'g' if img.get(q) in ('r', 'R', 'l') else 'O'
    s = -PH[f]
    for (x, y), k in PECT_BODY.items():
        q = (x + (s if y >= 22 else 0), y)
        if q in B: img[q] = k
    out = {}
    for (x, y), c in img.items():
        if c in 'KEm': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'S' if c in 'rlRp' else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'o')
        else: out[(x, y)] = c
    out[(46, 17)] = 'm'

    def fin(mask, rays, root, near, mid, far, red=0):
        rs = set(rays)
        for p in mask:
            if p in B: continue
            d = math.hypot(p[0] - root[0], p[1] - root[1])
            k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
            if p in rs: k = 'x' if d < mid else 'y'
            if p in rs and d < red: k = 'X'
            elif d < red * 0.3: k = 'G'
            if any(q not in mask and q not in B for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))):
                k = 'e' if d < mid else 'u'
            if p not in out: out[p] = k
    def spans(sp): return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}

    tail = spans(TAIL) | set(TAIL_EXTRA)
    rays = set()
    for tip in TAIL_TIPS:
        sag = 0.0 if abs(tip[1] - ROOT[1]) < 3 else (-1.2 if tip[1] < ROOT[1] else 1.2)
        rays |= set(curve(ROOT, tip, sag)[1:-1])
    def src(x, y):
        w = max(0.0, min(1.0, (20 - x) / 20.0)); d = PH[f] * (3.0 * w ** 1.5)
        lift = PH[f] * (1.6 * w if y < ROOT[1] else -1.2 * w)
        return (x, int(round(y + d + lift)))
    dest = {(x, y) for x in range(0, 22) for y in range(0, H) if src(x, y) in tail}
    fin(dest, [p for p in dest if src(*p) in rays], ROOT, near=5, mid=11, far=17, red=5.5)
    sw = lambda x, y: (x - int(round(PH[f] * 1.0 * (8 - y) / 8)) if y < 8 else x, y)
    fin({sw(*p) for p in spans(DORSAL)}, [sw(*p) for p in DORSAL_RAYS], (30, 7), near=3, mid=6, far=9, red=4.0)
    fin(spans(PELVIC), PELVIC_RAYS, (32, 25), near=2, mid=3, far=5)
    fin(spans(ANAL), ANAL_RAYS, (25, 22), near=2, mid=3, far=5)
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
    sh.save(os.path.join(OUT, 'ryukin_r3_swim_48x32_4f.png')); print('ok')
