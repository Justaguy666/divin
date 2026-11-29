"""Ranchu - round 3, hand-painted to the approved Oranda R3 benchmark.  Its OWN body: one unbroken dorsal arch from the wen to
the tail with no dorsal fin, a deep egg body, a thick peduncle that bends DOWN, a short tail held low and pointing down-back,
and a lion-head wen that wraps the whole head and the cheeks so the eye sits sunk in it.  The game's colours: gold body,
pale belly, red wen.
Experimental only - nothing goes into the game."""
import math, os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 48, 32
PAL = {   # the game's ranchu colours (sampled from the round-2 ranchu): gold body, pale belly, red wen
    '1': (238, 167, 88, 255), '2': (218, 148, 76, 255), '3': (218, 148, 76, 255), '4': (222, 184, 131, 255),
    'O': (137, 81, 0, 255), 'o': (203, 165, 116, 255),
    'w': (203, 77, 57, 255), 'L': (225, 96, 73, 255), 'D': (181, 60, 46, 255), 'S': (111, 4, 0, 255),
    'q': (220, 106, 60, 255), 'P': (198, 88, 49, 255),
    'K': (24, 18, 18, 255), 'E': (250, 248, 242, 255), 'm': (97, 0, 0, 255), 'g': (198, 129, 64, 255),
    'a': (246, 192, 124, 255), 'b': (212, 150, 84, 255), 'c': (176, 110, 40, 255),
    'F': (227, 171, 113, 228), 'f': (239, 197, 146, 206), 'h': (239, 197, 146, 186), 't': (242, 224, 200, 166),
    'x': (216, 175, 125, 214), 'y': (216, 175, 125, 190), 'e': (210, 160, 104, 226), 'u': (227, 171, 113, 196),
}
# the back is ONE arch: it climbs from the bent-down peduncle, runs long and level over the middle and rolls straight into the
# wen (x39 lump) with no nape step; the belly is a deep round bowl; the head front is blunt (x46 rows 15-18)
TOP = {18: 17, 19: 16, 20: 15, 21: 13, 22: 12, 23: 11, 24: 10, 25: 10, 26: 9, 27: 9, 28: 9, 29: 8, 30: 8, 31: 8, 32: 8, 33: 8,
       34: 8, 35: 9, 36: 9, 37: 9, 38: 8, 39: 7, 40: 7, 41: 7, 42: 8, 43: 9, 44: 10, 45: 12, 46: 14}
BOT = {18: 22, 19: 23, 20: 23, 21: 24, 22: 24, 23: 25, 24: 25, 25: 25, 26: 26, 27: 26, 28: 26, 29: 26, 30: 26, 31: 26, 32: 26,
       33: 25, 34: 25, 35: 25, 36: 24, 37: 24, 38: 23, 39: 23, 40: 22, 41: 22, 42: 21, 43: 20, 44: 20, 45: 19, 46: 18}
# the wen, painted (x36..46, rows 8..20): lumps of lit / mid / shade orange over the crown, the cheeks and the jaw, fading at the
# back and under the jaw through a pale band into the white body; the eye is a small dark point sunk among the lumps
HOOD = {7:  "......LwL.....",
        8:  ".....wLwDwL...",
        9:  "....wDwLwwLw..",
        10: "..qqwLwDwLwDL.",
        11: ".q.qwwDwLwDwwL",
        12: "...qqwLwwDwLwD",
        13: ".....qwDLwwDwL",
        14: ".....qwLwDwLww",
        15: "......qwLEwwDL",
        16: "......qDwKwLwD",
        17: ".......qwLwDwL",
        18: ".......qwwDwLm",
        19: "........qwLwq.",
        20: ".........qwq..",
        21: "..........q..."}
# (x33..46) the lion head: the wen's back edge is ragged - pale lumps trail back over the crown (x34-36); lumps swell a little ABOVE the back line (x39-41) and wrap the crown, the cheek and the jaw; the eye sits deep
GILL = [(38, 19), (38, 20), (37, 21), (37, 22)]
TAIL = {16: (10, 15), 17: (7, 16), 18: (5, 17), 19: (4, 17), 20: (4, 17), 21: (5, 17), 22: (7, 17), 23: (8, 17), 24: (6, 17),
        25: (5, 17), 26: (4, 16), 27: (4, 15), 28: (4, 14), 29: (5, 13), 30: (7, 11)}
TAIL_EXTRA = [(3, 20), (3, 28)]
ROOT = (18, 20)
# short tail held LOW, the whole fan below the body's midline and angled down-back; a shallow notch at rows 22-23
TAIL_TIPS = [(10, 16), (5, 18), (4, 20), (7, 23), (5, 25), (4, 27), (5, 29), (7, 30)]
PELVIC = {26: (29, 31), 27: (28, 31), 28: (27, 30), 29: (27, 28)}
PELVIC_RAYS = [(30, 27), (29, 28), (28, 29)]
ANAL = {24: (20, 22), 25: (19, 22), 26: (18, 21), 27: (18, 19)}
ANAL_RAYS = [(21, 25), (20, 26), (19, 27)]
PECT_BODY = {(37, 21): 'b', (38, 21): 'b', (37, 22): 'b',
             (34, 22): 'c', (35, 22): 'a', (36, 22): 'a',
             (33, 23): 'c', (34, 23): 'a', (35, 23): 'b', (36, 23): 'a', (37, 23): 'c',
             (32, 24): 'c', (33, 24): 'a', (34, 24): 'b', (35, 24): 'a', (36, 24): 'c',
             (32, 25): 'c', (33, 25): 'a', (34, 25): 'c'}
PECT_OUT = {(31, 26): 'e', (32, 26): 'f', (33, 26): 'x', (34, 26): 'f', (35, 26): 'e',
            (31, 27): 'u', (32, 27): 'h', (33, 27): 'y', (34, 27): 'u', (32, 28): 'u', (33, 28): 't'}
PH = (0, 1, 0, -1)


def body_px(): return {(x, y) for x in TOP for y in range(TOP[x], BOT[x] + 1)}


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
            if dt == 1 and h >= 6: c = '2'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if db == 1: c = '4'
            if x <= 21 and c in '12': c = '2' if c == '1' else '3'
            img[(x, y)] = c
    for y, row in HOOD.items():
        for i, ch in enumerate(row):
            if ch != '.' and (33 + i, y) in B: img[(33 + i, y)] = ch
    for p in GILL: img[p] = 'g'
    s = -PH[f]
    for (x, y), k in PECT_BODY.items():
        q = (x + (s if y >= 23 else 0), y)
        if q in B: img[q] = k
    out = {}
    for (x, y), c in img.items():
        if c in 'KEm': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'S' if c in 'wLD' else 'P' if c == 'q' and y < 14 else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'o')
        else: out[(x, y)] = c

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
        sag = 0.0 if abs(tip[1] - ROOT[1]) < 3 else (-1.0 if tip[1] < ROOT[1] else 1.0)
        rays |= set(curve(ROOT, tip, sag)[1:-1])
    def src(x, y):
        w = max(0.0, min(1.0, (18 - x) / 15.0)); d = PH[f] * (2.5 * w ** 1.5)
        lift = PH[f] * (1.2 * w if y < 23 else -1.0 * w)
        return (x, int(round(y + d + lift)))
    dest = {(x, y) for x in range(0, 20) for y in range(0, H) if src(x, y) in tail}
    fin(dest, [p for p in dest if src(*p) in rays], ROOT, near=4, mid=8, far=12)
    fin(spans(PELVIC), PELVIC_RAYS, (30, 25), near=2, mid=3, far=5)
    fin(spans(ANAL), ANAL_RAYS, (21, 23), near=2, mid=3, far=5)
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
    sh.save(os.path.join(OUT, 'ranchu_r3_swim_48x32_4f.png')); print('ok')
