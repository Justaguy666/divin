"""Pearlscale - round 3, hand-painted to the approved Oranda R3 benchmark.  Its OWN body: a BALL (L/D ~1.3) with a small pointed
head set off by a slight dip at the nape and a thin peduncle; a raised PEARL on the scales in staggered rows (a bright bead with
its shadow under it), smaller and fewer toward the head, the back and the tail; a tall dorsal, a medium twin tail, long pelvics.
The game's pearlscale colours (sampled from the production sprite).  Experimental only - nothing goes into the game."""
import math, os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 48, 32
PAL = {
    '1': (227, 121, 67, 255), '2': (210, 94, 53, 255), '3': (205, 103, 56, 255), '4': (194, 122, 79, 255), 'L': (240, 142, 84, 255),
    'b': (220, 146, 98, 255),                                                                  # paler belly
    'O': (124, 35, 0, 255), 'o': (143, 81, 38, 255),
    'P': (255, 190, 138, 255), 's': (187, 77, 43, 255),                                         # pearl bead, its shadow
    'K': (24, 14, 10, 255), 'E': (252, 248, 240, 255), 'm': (106, 0, 0, 255), 'g': (183, 85, 45, 255),
    'a': (240, 168, 118, 255), 'c': (176, 90, 50, 255), 'd': (214, 130, 84, 255),             # pectoral over the flank
    'F': (219, 142, 96, 232), 'f': (236, 175, 130, 212), 'h': (236, 175, 130, 190), 't': (242, 206, 176, 156),
    'x': (204, 124, 80, 230), 'y': (214, 150, 106, 200), 'e': (212, 154, 110, 236), 'u': (230, 176, 134, 200),
}
# a ball: the back one high dome (peak x30-33, row 6), the belly a deep round bowl (row 27); a thin peduncle (x19, 4 rows); in
# front a slight dip at the nape (x40-42) and a small pointed head ending at x46
def _ball():
    """the ball drawn as a true round (centre 31,16.5; 11 x 10.5), a thin peduncle kept at x19-21, and a small pointed head added
    in front of it (x42-46) - so the outline is a curve everywhere, never a diamond"""
    T, Bt = {}, {}
    for x in range(19, 42):
        u = (x - 31) / 11.0; dy = 10.5 * math.sqrt(max(0.0, 1 - u * u))
        T[x] = int(round(16.5 - dy)); Bt[x] = int(round(16.5 + dy))
        if x <= 21: T[x] = min(T[x], 15 - (x - 19)); Bt[x] = max(Bt[x], 18 + (x - 19))
    for x, (a, b) in {42: (13, 21), 43: (13, 20), 44: (14, 20), 45: (15, 19), 46: (16, 18)}.items(): T[x], Bt[x] = a, b
    return T, Bt
TOP, BOT = _ball()
EYE = (43, 15)
GILL = [(40, 13), (39, 14), (39, 15), (39, 16), (39, 17), (39, 18), (39, 19), (40, 20)]
DORSAL = {0: (30, 31), 1: (28, 32), 2: (27, 33), 3: (26, 34), 4: (25, 34), 5: (24, 34), 6: (23, 29), 7: (22, 26), 8: (21, 24),
          9: (20, 23), 10: (19, 21)}
# tall, on the crown of the ball: a near-upright leading edge, a rounded top, the trailing edge sweeping down the back of the ball
DORSAL_RAYS = [((33, 6), (32, 1), 0), ((31, 6), (29, 1), 0), ((29, 7), (26, 3), 0.2), ((27, 7), (24, 5), 0.2), ((25, 8), (21, 8), 0.3)]
TAIL = {7: (8, 11), 8: (6, 14), 9: (5, 16), 10: (4, 17), 11: (4, 18), 12: (5, 19), 13: (6, 19), 14: (8, 19), 15: (10, 19),
        16: (12, 19), 17: (10, 19), 18: (8, 19), 19: (6, 19), 20: (5, 19), 21: (4, 18), 22: (4, 17), 23: (4, 16), 24: (5, 14),
        25: (6, 12), 26: (8, 10)}
# a medium twin tail: two rounded lobes of near-equal size, the lower one hanging a little lower; a shallow notch (apex x12)
TAIL_ROOT = (19, 16)
TAIL_RAYS = [((18, 15), (6, 8), -0.8), ((18, 15), (8, 12), -0.3), ((18, 17), (8, 20), 0.3), ((18, 17), (5, 23), 0.8)]
PELVIC = {27: (32, 35), 28: (31, 34), 29: (30, 33), 30: (30, 32), 31: (30, 31)}
# long pelvics hanging from under the ball
PELVIC_ROOT = (34, 26)
PELVIC_RAYS = [((34, 27), (30, 31), 0.2), ((34, 27), (32, 30), 0)]
ANAL = {24: (22, 25), 25: (21, 24), 26: (21, 23), 27: (21, 22)}
ANAL_ROOT = (24, 23)
ANAL_RAYS = [((24, 24), (21, 27), 0.1)]
PECT_BODY = {(38, 21): 'd', (39, 21): 'd', (38, 22): 'd', (35, 22): 'c', (36, 22): 'a', (37, 22): 'a',
             (34, 23): 'c', (35, 23): 'a', (36, 23): 'd', (37, 23): 'a', (38, 23): 'c', (34, 24): 'c', (35, 24): 'a', (36, 24): 'c'}
PECT_OUT = {(36, 25): 'e', (37, 25): 'u', (34, 25): 'e', (35, 25): 'f', (33, 25): 'u', (35, 26): 'u'}
PH = (0, 1, 0, -1)


def body_px(): return {(x, y) for x in TOP for y in range(TOP[x], BOT[x] + 1)}
def spans(sp): return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}


def curve(a, b, sag):
    (x0, y0), (x1, y1) = a, b; n = max(1, abs(x1 - x0), abs(y1 - y0)); pts = []
    for i in range(n + 1):
        t = i / n; pts.append((int(round(x0 + (x1 - x0) * t)), int(round(y0 + (y1 - y0) * t + sag * 4 * t * (1 - t)))))
    return pts


def rayset(rays):
    r = set()
    for a, b, sag in rays: r |= set(curve(a, b, sag)[1:])
    return r


def swing(f, root, deg, phase=1, bend=0.0):
    a = math.radians(deg * PH[f] * phase)
    def src(x, y):
        dx, dy = x - root[0], y - root[1]; r = math.hypot(dx, dy); aa = -a * (1 + bend * r / 10.0)
        return (int(round(root[0] + dx * math.cos(aa) - dy * math.sin(aa))), int(round(root[1] + dx * math.sin(aa) + dy * math.cos(aa))))
    return src


def pearls(B):
    """staggered rows of beads (every 3rd row, each row shifted half a step), following the ball; none on the head, the peduncle
    or within 2 px of the outline, thinner toward the head and the tail; the bead's shadow is the pixel under it"""
    beads = set()
    for r, y in enumerate(range(8, 26, 3)):
        for x in range(21 + (r % 2) * 2, 40, 3):
            if (x, y) not in B or y - TOP[x] < 2 or BOT[x] - y < 3: continue
            if x < 23 or x > 38: continue
            if (x < 24 or x > 36) and r % 2: continue
            beads.add((x, y))
    return beads


def paint(f=0):
    B = body_px(); img = {}
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y; c = '1'
            if dt == 1: c = '2'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if 1 <= db <= 3 and 24 <= x <= 38: c = 'b'
            if db == 1: c = '4'
            img[(x, y)] = c
    for (x, y) in pearls(B):
        img[(x, y)] = 'P'
        if (x, y + 1) in B: img[(x, y + 1)] = 's'
    for q in GILL: img[q] = 'g'
    ex, ey = EYE; img[(ex, ey - 1)] = 'E'; img[(ex, ey)] = 'K'
    s = -PH[f]
    for (x, y), k in PECT_BODY.items():
        q = (x + (s if y >= 23 else 0), y)
        if q in B: img[q] = k
    out = {}
    for (x, y), c in img.items():
        if c in 'KE': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'O' if y <= (TOP[x] + BOT[x]) / 2 else 'o'
        else: out[(x, y)] = c
    out[(46, 17)] = 'm'

    def fin(mask, rays, root, near, mid, far, src):
        xs = [p[0] for p in mask]; ys = [p[1] for p in mask]
        for y in range(max(0, min(ys) - 4), min(H, max(ys) + 5)):
            for x in range(max(0, min(xs) - 4), min(W, max(xs) + 5)):
                sp = src(x, y)
                if sp not in mask or (x, y) in B or (x, y) in out: continue
                d = math.hypot(sp[0] - root[0], sp[1] - root[1])
                k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
                if sp in rays: k = 'x' if d < mid else 'y'
                if any(q not in mask for q in ((sp[0] + 1, sp[1]), (sp[0] - 1, sp[1]), (sp[0], sp[1] + 1), (sp[0], sp[1] - 1))):
                    k = 'e' if d < mid else 'u'
                out[(x, y)] = k
    for (x, y), k in PECT_OUT.items():
        q = (x + s, y)
        if q not in B: out[q] = k
    fin(spans(PELVIC), rayset(PELVIC_RAYS), PELVIC_ROOT, 2, 4, 6, swing(f, PELVIC_ROOT, 8, phase=1, bend=0.2))
    fin(spans(ANAL), rayset(ANAL_RAYS), ANAL_ROOT, 2, 3, 5, swing(f, ANAL_ROOT, 6, phase=1))
    fin(spans(DORSAL), rayset(DORSAL_RAYS), (30, 7), 3, 5, 8, swing(f, (30, 7), 6, phase=-1, bend=0.2))
    def tsrc(x, y):
        w = max(0.0, min(1.0, (19 - x) / 15.0)); k = PH[f]
        wave = 2.6 * w ** 2 - 0.7 * math.sin(math.pi * w)
        return (x, int(round(y + k * wave + k * (1.1 * w ** 1.3 if y < TAIL_ROOT[1] else -0.9 * w ** 1.3))))
    fin(spans(TAIL), rayset(TAIL_RAYS), TAIL_ROOT, 4, 8, 12, tsrc)
    return out


def render(f=0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    for (x, y), k in paint(f).items():
        if 0 <= x < W and 0 <= y < H: px[x, y] = PAL[k]
    return im


if __name__ == '__main__':
    sh = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
    for i in range(4): sh.paste(render(i), (i * W, 0))
    sh.save(os.path.join(OUT, 'pearlscale_r3_swim_48x32_4f.png')); print('ok')
