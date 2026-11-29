"""Kohaku - round 3, to the Oranda R3 / Butterfly koi R6 benchmark (house palette, outline rule, membranes with a few rays, fins
bend from the root).  Its own build: a classic short-finned koi - a full torpedo (L/D ~3), the back highest a little ahead of the
middle, a round head with short barbels; a long LOW dorsal, round fan pectorals, a moderately forked tail with rounded lobes.
Pattern: KOHAKU - clean white with three hand-drawn hi (red) steps: a cap over the head, a big saddle on the back, a smaller patch
before the tail, white between them and a clean white odome before the tail; red stays above the lateral line.
Experimental only - nothing goes into the game."""
import math, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'butterfly_koi_r6'))
from butterfly_koi_r6 import curve, rayset, lobe
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 56, 24
PAL = {
    '1': (247, 243, 234, 255), '2': (234, 228, 216, 255), '3': (224, 217, 204, 255), '4': (210, 202, 190, 255), 'L': (253, 251, 246, 255),
    'O': (126, 118, 110, 255), 'o': (156, 148, 138, 255),
    'R': (224, 58, 34, 255), 'J': (242, 96, 62, 255), 'G': (190, 42, 26, 255), 'S': (126, 26, 16, 255),
    'K': (20, 18, 18, 255), 'E': (252, 252, 250, 255), 'g': (204, 196, 186, 255), 'm': (160, 120, 112, 255), 'r': (228, 210, 196, 255),
    'F': (196, 206, 218, 240), 'f': (220, 227, 235, 218), 'h': (234, 239, 244, 192), 't': (242, 245, 248, 156),
    'x': (172, 186, 202, 236), 'y': (200, 210, 222, 204), 'e': (238, 242, 246, 242), 'u': (246, 248, 250, 210),
    'p': (240, 242, 246, 255), 'q': (214, 220, 228, 255), 'Z': (150, 160, 174, 255),
}
X0, X1, CY = 14, 52, 11.6


# the profile, drawn by hand: a 4-row peduncle; the back rising in steps that lengthen toward its high point (x32-40, row 5),
# then the head rolling down in shortening steps to a small round snout (x52, rows 11-12); the belly a long shallow bowl
TOP = dict(zip(range(X0, X1 + 1), [10, 10, 10, 9, 9, 9, 8, 8, 8, 7, 7, 7, 7, 6, 6, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 9, 9, 10, 11]))
BOT = dict(zip(range(X0, X1 + 1), [13, 13, 14, 14, 14, 15, 15, 15, 16, 16, 16, 16, 17, 17, 17, 17, 17, 17, 18, 18, 18, 18, 18, 18, 17, 17, 17, 17, 17, 16, 16, 16, 15, 15, 15, 14, 14, 13, 12]))
EYE = (49, 11)
GILL = [(45, 8), (44, 9), (44, 10), (44, 11), (44, 12), (44, 13), (45, 14), (45, 15)]
# the kohaku pattern, hand-drawn {row: (x0, x1)}: three steps of red
HI = [{8: (45, 48), 9: (44, 50), 10: (45, 48)},                                               # the cap on the head (clear of the eye)
      {5: (31, 39), 6: (28, 41), 7: (27, 41), 8: (28, 40), 9: (29, 38), 10: (31, 35)},           # the saddle over the back
      {7: (23, 25), 8: (20, 25), 9: (19, 25), 10: (20, 24)}]                                     # the small rear step, white odome after it
# FINS - all one membrane each
DORSAL_H = {22: 1, 23: 1, 24: 2, 25: 2, 26: 2, 27: 2, 28: 3, 29: 3, 30: 3, 31: 3, 32: 3, 33: 4, 34: 4, 35: 4, 36: 3}
# long and LOW, from the back's high point (x36, a steep short leading edge) back to x22 - the classic koi dorsal
TAIL_MASK = (lobe((14, 10), (8, 5), (1, 3), 2.2, 1.5, tip=1.3) | lobe((14, 13), (8, 18), (1, 20), 2.3, 1.6, tip=1.4)
             | lobe((15, 11.5), (11, 11.5), (8, 11.5), 2.5, 0.2, tip=1.6))
# moderately forked: two rounded lobes, the notch apex at x8; shorter than a longfin's
TAIL_ROOT = (14, 11.5)
TAIL_RAYS = [((13, 10), (2, 4), -0.9), ((13, 11), (7, 8), -0.3), ((13, 12), (7, 15), 0.3), ((13, 13), (2, 19), 0.9)]
PECT = {15: (41, 44), 16: (39, 44), 17: (38, 43), 18: (37, 42), 19: (38, 40)}
# a round fan from behind the gill (x44, rows 14-16), lying back over the lower flank and spilling just below the belly
PECT_ROOT = (44, 15)
PECT_RAYS = [((43, 15), (38, 18), 0.3), ((43, 15), (40, 19), 0.1), ((43, 15), (38, 16), 0)]
PELVIC = {19: (31, 34), 20: (30, 33), 21: (30, 32)}
PELVIC_ROOT = (34, 18)
ANAL = {16: (18, 21), 17: (17, 21), 18: (17, 19)}
ANAL_ROOT = (21, 15)
PH = (0, 1, 0, -1)


def body_px(): return {(x, y) for x in TOP for y in range(TOP[x], BOT[x] + 1)}
def spans(sp): return {(x, y) for y, (a, b) in sp.items() for x in range(a, b + 1)}


def swing(f, root, deg, phase=1, bend=0.0):
    a = math.radians(deg * PH[f] * phase)
    def src(x, y):
        dx, dy = x - root[0], y - root[1]; r = math.hypot(dx, dy); aa = -a * (1 + bend * r / 10.0)
        return (int(round(root[0] + dx * math.cos(aa) - dy * math.sin(aa))), int(round(root[1] + dx * math.sin(aa) + dy * math.cos(aa))))
    return src


def paint(f=0):
    B = body_px(); img = {}; his = set().union(*[spans(h) for h in HI])
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y; c = '1'
            if dt == 1: c = '2'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if db == 1: c = '4'
            if (x, y) in his:
                c = 'R'
                if (x, y + 1) not in his and (x, y + 1) in B: c = 'G'
            img[(x, y)] = c
    for q in GILL: img[q] = 'g' if img.get(q) not in ('R', 'J', 'G') else 'G'
    ex, ey = EYE; img[(ex, ey - 1)] = 'E'; img[(ex, ey)] = 'K'
    out = {}
    for (x, y), c in img.items():
        if c in 'KE': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'S' if c in 'RJG' else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'o')
        else: out[(x, y)] = c
    sy = BOT[X1] - 1
    out[(X1, sy)] = 'm'
    for q in curve((X1 - 1, BOT[X1 - 1] + 1), (X1 + 1 - PH[f], BOT[X1 - 1] + 2), 0):
        if q not in B: out[q] = 'r'

    def fin(mask, rays, root, near, mid, far, src, over_body=False):
        xs = [p[0] for p in mask]; ys = [p[1] for p in mask]
        for y in range(max(0, min(ys) - 4), min(H, max(ys) + 5)):
            for x in range(max(0, min(xs) - 4), min(W, max(xs) + 5)):
                sp = src(x, y)
                if sp not in mask: continue
                if (x, y) in B and not over_body: continue
                if (x, y) in out and (x, y) not in B: continue
                d = math.hypot(sp[0] - root[0], sp[1] - root[1])
                edge = any(q not in mask for q in ((sp[0] + 1, sp[1]), (sp[0] - 1, sp[1]), (sp[0], sp[1] + 1), (sp[0], sp[1] - 1)))
                if (x, y) in B:
                    out[(x, y)] = 'Z' if edge else ('q' if sp in rays else 'p'); continue
                k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
                if sp in rays: k = 'x' if d < mid else 'y'
                if edge: k = 'e' if d < mid else 'u'
                out[(x, y)] = k
    fin(spans(PECT), rayset(PECT_RAYS), PECT_ROOT, 2, 4, 6, swing(f, PECT_ROOT, 10, phase=-1, bend=0.2), over_body=True)
    fin(spans(PELVIC), rayset([((33, 19), (30, 21), 0)]), PELVIC_ROOT, 2, 3, 5, swing(f, PELVIC_ROOT, 8))
    fin(spans(ANAL), rayset([((20, 16), (17, 18), 0)]), ANAL_ROOT, 2, 3, 5, swing(f, ANAL_ROOT, 7))
    dm = {(x, y) for x, hgt in DORSAL_H.items() for y in range(TOP[x] - hgt, TOP[x])}
    dr = rayset([((35, TOP[35]), (34, TOP[34] - 4), 0), ((31, TOP[31]), (29, TOP[29] - 3), 0), ((27, TOP[27]), (24, TOP[24] - 2), 0)])
    fin(dm, dr, (30, TOP[30]), 2, 3, 5, swing(f, (30, TOP[30]), 5, phase=-1, bend=0.2))
    def tsrc(x, y):
        w = max(0.0, min(1.0, (14 - x) / 14.0)); k = PH[f]
        wave = 2.4 * w ** 2 - 0.7 * math.sin(math.pi * w)
        return (x, int(round(y + k * wave + k * (1.0 * w ** 1.3 if y < TAIL_ROOT[1] + 0.5 else -0.8 * w ** 1.3))))
    fin(TAIL_MASK, rayset(TAIL_RAYS), TAIL_ROOT, 3, 7, 11, tsrc)
    return out


def render(f=0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    for (x, y), k in paint(f).items():
        if 0 <= x < W and 0 <= y < H: px[x, y] = PAL[k]
    return im


if __name__ == '__main__':
    sh = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
    for i in range(4): sh.paste(render(i), (i * W, 0))
    sh.save(os.path.join(OUT, 'kohaku_r3_swim_56x24_4f.png')); print('ok', TOP, BOT)
