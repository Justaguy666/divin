"""Taisho Sanke - round 3, to the Oranda R3 / Butterfly koi R6 benchmark.  Its OWN build, apart from the kohaku: a more robust
body (L/D ~2.6, the back highest over the middle, a deeper belly, a shorter blunter head), a taller dorsal, bigger pectorals with
the sanke's black TEJIMA stripes, a broader tail with rounder lobes and a shallower notch.  Pattern: white ground, red (hi) on the
head, a big saddle and a rear patch, and SUMI - three small black marks on the upper body only (none on the head), one riding on
the red.  Experimental only - nothing goes into the game."""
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
    'k': (30, 28, 34, 255), 'n': (58, 54, 62, 255), 'X': (44, 44, 52, 236), 'W': (70, 72, 80, 255),
    'p': (240, 242, 246, 255), 'q': (214, 220, 228, 255), 'Z': (150, 160, 174, 255),
}
X0, X1, CY = 14, 52, 11.6


# the profile: a robust koi - an asymmetric oval set by hand: the rear half tapers long (exponent 1.5) into a 4-row peduncle,
# the front half (exponent 1.75) rounds down to a small round snout; the back 7 px above the axis, the belly 7.4 below
def _body():
    T, Bt = {}, {}
    for x in range(X0, X1 + 1):
        if x < 34: u, n = (34.0 - x) / 20.5, 1.5
        else: u, n = (x - 34.0) / 18.8, 1.75
        k = max(0.0, 1 - u ** n) ** (1 / n)
        up = max(2.0 if x < 34 else 1.0, 7.0 * k); dn = max(2.0 if x < 34 else 1.0, 7.4 * k)
        T[x] = int(round(11.6 - up)); Bt[x] = int(round(11.6 + dn))
    return T, Bt
TOP, BOT = _body()
EYE = (49, 11)
GILL = [(45, 8), (44, 9), (44, 10), (44, 11), (44, 12), (44, 13), (44, 14), (45, 15), (45, 16)]
# the sanke pattern, hand-drawn {row: (x0, x1)}
HI = [{8: (45, 48), 9: (44, 49), 10: (45, 48)},                                               # red on the head (clear of the eye)
      {5: (28, 34), 6: (26, 37), 7: (25, 38), 8: (26, 37), 9: (28, 35), 10: (29, 33)},           # the big saddle
      {8: (19, 22), 9: (18, 23), 10: (19, 22)}]                                                 # the rear patch
SUMI = {(40, 6), (41, 6), (40, 7), (41, 7), (42, 7),          # on the white behind the head
        (32, 7), (33, 7), (33, 8),                            # riding on the red saddle
        (24, 8), (25, 8), (25, 9)}                            # on the white before the rear patch
# FINS - all one membrane each
DORSAL_H = {22: 1, 23: 2, 24: 2, 25: 3, 26: 3, 27: 3, 28: 4, 29: 4, 30: 4, 31: 5, 32: 5, 33: 5, 34: 5, 35: 4}
# taller than the kohaku's (5 px at the front), still long: a steep leading edge at x35, the top falling back to x22
TAIL_MASK = (lobe((14, 10), (8, 5), (2, 4), 2.4, 1.8, tip=1.6) | lobe((14, 13), (8, 18), (2, 19), 2.5, 1.9, tip=1.7)
             | lobe((15, 11.5), (10, 11.5), (6, 11.5), 2.8, 0.2, tip=2.0))
# broader lobes with round ends and a shallow notch (apex ~x6)
TAIL_ROOT = (14, 11.5)
TAIL_RAYS = [((13, 10), (2, 4), -0.9), ((13, 11), (7, 8), -0.3), ((13, 12), (7, 15), 0.3), ((13, 13), (2, 19), 0.9)]
PECT = {16: (41, 44), 17: (39, 44), 18: (37, 43), 19: (36, 42), 20: (36, 41), 21: (37, 39)}
# a round fan from behind the gill (x44, rows 14-16), lying back over the lower flank and spilling just below the belly
PECT_ROOT = (44, 16)
PECT_RAYS = [((43, 16), (37, 20), 0.3)]          # its base drawn as the black tejima stripe
PELVIC = {20: (31, 34), 21: (30, 33), 22: (30, 32)}
PELVIC_ROOT = (34, 19)
ANAL = {16: (17, 19), 17: (16, 20), 18: (16, 18)}
ANAL_ROOT = (20, 16)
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
            if (x, y) in SUMI: c = 'k' if dt <= 1 or (x, y - 1) in SUMI else 'n'
            img[(x, y)] = c
    for q in GILL: img[q] = 'g' if img.get(q) not in ('R', 'J', 'G') else 'G'
    ex, ey = EYE; img[(ex, ey - 1)] = 'E'; img[(ex, ey)] = 'K'
    out = {}
    for (x, y), c in img.items():
        if c in 'KE': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'S' if c in 'RJG' else 'k' if c in 'kn' else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'o')
        else: out[(x, y)] = c
    sy = BOT[X1] - 1
    out[(X1, sy)] = 'm'
    for q in curve((X1 - 1, BOT[X1 - 1] + 1), (X1 + 1 - PH[f], BOT[X1 - 1] + 2), 0):
        if q not in B: out[q] = 'r'

    def fin(mask, rays, root, near, mid, far, src, over_body=False, black=False):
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
                    out[(x, y)] = 'Z' if edge else (('W' if black else 'q') if sp in rays else 'p'); continue
                k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
                if sp in rays: k = 'X' if (black and d < 5) else ('x' if d < mid else 'y')
                if edge and k != 'X': k = 'e' if d < mid else 'u'
                out[(x, y)] = k
    fin(spans(PECT), rayset(PECT_RAYS), PECT_ROOT, 2, 4, 6, swing(f, PECT_ROOT, 10, phase=-1, bend=0.2), over_body=True, black=True)
    fin(spans(PELVIC), rayset([((33, 20), (30, 22), 0)]), PELVIC_ROOT, 2, 3, 5, swing(f, PELVIC_ROOT, 8))
    fin(spans(ANAL), rayset([((19, 16), (16, 18), 0)]), ANAL_ROOT, 2, 3, 5, swing(f, ANAL_ROOT, 7))
    dm = {(x, y) for x, hgt in DORSAL_H.items() for y in range(TOP[x] - hgt, TOP[x])}
    dr = rayset([((35, TOP[35]), (34, TOP[34] - 4), 0), ((31, TOP[31]), (29, TOP[29] - 3), 0), ((27, TOP[27]), (24, TOP[24] - 2), 0)])
    fin(dm, dr, (30, TOP[30]), 2, 4, 6, swing(f, (30, TOP[30]), 5, phase=-1, bend=0.2))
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
    sh.save(os.path.join(OUT, 'taisho_sanke_r3_swim_56x24_4f.png')); print('ok', TOP, BOT)
