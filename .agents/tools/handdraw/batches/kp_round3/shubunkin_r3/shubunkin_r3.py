"""Shubunkin - round 3 FINS on the approved body.  The body is the production body exactly (rendered by remake_v3_kp2 with no
fins: body_only_50x24.png); every fin is redrawn by hand to the Oranda R3 benchmark - masks drawn row by row, rays hand-placed and
curved from the fin root, tones by distance from the root, a rim on the free edge, a few black specks as on the photos.
Blue-grey fins (the production fin colours).  Experimental only - nothing goes into the game."""
import math, os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 50, 24
BODY = Image.open(os.path.join(OUT, 'body_only_50x24.png')).convert('RGBA')
PAL = {'F': (124, 148, 163, 230), 'f': (164, 185, 198, 208), 'h': (164, 185, 198, 186), 't': (193, 206, 213, 158),
       'x': (110, 134, 150, 228), 'y': (130, 152, 166, 200), 'e': (98, 120, 136, 232), 'u': (124, 148, 163, 200),
       'k': (24, 28, 34, 236),
       'a': (178, 198, 210, 255), 'b': (118, 140, 156, 255), 'c': (70, 88, 104, 255)}
# the Bristol tail: one fin of two BIG ROUNDED lobes (a heart), the notch between them shallow (apex x7, row 12)
TAIL = {1: (5, 8), 2: (3, 10), 3: (1, 12), 4: (0, 13), 5: (0, 14), 6: (0, 15), 7: (0, 16), 8: (1, 16), 9: (3, 16), 10: (5, 16),
        11: (6, 16), 12: (7, 16), 13: (5, 16), 14: (3, 16), 15: (2, 16), 16: (0, 16), 17: (0, 15), 18: (0, 14), 19: (0, 13), 20: (1, 12),
        21: (2, 10), 22: (4, 8)}
ROOT = (16, 12)
TAIL_TIPS = [(6, 1), (2, 3), (0, 6), (2, 9), (6, 11), (5, 13), (1, 15), (0, 18), (1, 20), (4, 22)]
DORSAL = {1: (30, 32), 2: (28, 33), 3: (27, 34), 4: (26, 35), 5: (24, 30), 6: (22, 24), 7: (20, 21)}
# a broad base along the back, the leading edge rising steeply to a rounded crest, the trailing edge sweeping back to a soft point
DORSAL_RAYS = [(34, 4), (33, 3), (33, 2), (32, 1), (31, 4), (30, 3), (30, 2), (28, 5), (28, 4), (27, 3), (25, 5), (24, 6), (22, 6), (21, 7)]
ANAL = {16: (18, 21), 17: (17, 22), 18: (17, 21), 19: (17, 19)}
ANAL_RAYS = [(21, 16), (20, 17), (19, 18)]
PELVIC = {18: (31, 34), 19: (30, 33), 20: (29, 32), 21: (29, 30)}
PELVIC_RAYS = [(33, 18), (32, 19), (31, 20), (30, 21)]
PECT_BODY = {(40, 13): 'b', (41, 13): 'b', (40, 14): 'b', (37, 14): 'c', (38, 14): 'a', (39, 14): 'a',
             (36, 15): 'c', (37, 15): 'a', (38, 15): 'b', (39, 15): 'a', (40, 15): 'c', (36, 16): 'c', (37, 16): 'a', (38, 16): 'c'}
PECT_OUT = {(38, 17): 'e', (39, 17): 'f', (40, 17): 'e', (36, 18): 'e', (37, 18): 'f', (38, 18): 'x', (39, 18): 'u',
            (36, 19): 'u', (37, 19): 'h', (38, 19): 'u', (37, 20): 't'}
SPECKS = [(5, 6), (11, 4), (9, 17), (3, 19), (2, 13), (30, 3), (19, 17), (31, 20)]
PH = (0, 1, 0, -1)


def body_px(): return {(x, y) for y in range(H) for x in range(W) if BODY.getpixel((x, y))[3]}


def curve(a, b, sag):
    (x0, y0), (x1, y1) = a, b; n = max(abs(x1 - x0), abs(y1 - y0)); pts = []
    for i in range(n + 1):
        t = i / n; pts.append((int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))))
    return pts


def paint(f=0):
    B = body_px(); out = {}; s = -PH[f]
    for (x, y), k in PECT_BODY.items():
        q = (x + (s if y >= 15 else 0), y)
        if q in B: out[q] = k
    def fin(mask, rays, root, near, mid, far):
        rs = set(rays)
        for p in mask:
            if p in B or p in out: continue
            d = math.hypot(p[0] - root[0], p[1] - root[1])
            k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
            if p in rs: k = 'x' if d < mid else 'y'
            if any(q not in mask and q not in B for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1))):
                k = 'e' if d < mid else 'u'
            out[p] = k
    def spans(sp): return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}
    for (x, y), k in PECT_OUT.items():
        q = (x + s, y)
        if q not in B: out[q] = k
    tail = spans(TAIL); rays = set()
    for tip in TAIL_TIPS:
        sag = 0.0 if abs(tip[1] - ROOT[1]) < 3 else (-1.0 if tip[1] < ROOT[1] else 1.0)
        rays |= set(curve(ROOT, tip, sag)[1:-1])
    def src(x, y):
        w = max(0.0, min(1.0, (16 - x) / 16.0)); d = PH[f] * (2.5 * w ** 1.5)
        lift = PH[f] * (1.2 * w if y < ROOT[1] else -1.0 * w)
        return (x, int(round(y + d + lift)))
    dest = {(x, y) for x in range(0, 18) for y in range(0, H) if src(x, y) in tail}
    fin(dest, [p for p in dest if src(*p) in rays], ROOT, near=4, mid=9, far=14)
    sw = lambda x, y: (x - int(round(PH[f] * 0.8 * (6 - y) / 5)) if y < 6 else x, y)
    fin({sw(*p) for p in spans(DORSAL)}, [sw(*p) for p in DORSAL_RAYS], (30, 6), near=2, mid=4, far=6)
    fin(spans(ANAL), ANAL_RAYS, (21, 15), near=2, mid=3, far=5)
    fin(spans(PELVIC), PELVIC_RAYS, (33, 17), near=2, mid=3, far=5)
    for p in SPECKS:
        if p in out and out[p] not in 'abc': out[p] = 'k'
    return out


def render(f=0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    for (x, y), k in paint(f).items():
        if 0 <= x < W and 0 <= y < H and (x, y) not in body_px(): px[x, y] = PAL[k]
    im.alpha_composite(BODY)
    for (x, y), k in paint(f).items():
        if k in 'abc' and (x, y) in body_px(): px[x, y] = PAL[k]
    return im


if __name__ == '__main__':
    sh = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
    for i in range(4): sh.paste(render(i), (i * W, 0))
    sh.save(os.path.join(OUT, 'shubunkin_r3_swim_50x24_4f.png')); print('ok')
