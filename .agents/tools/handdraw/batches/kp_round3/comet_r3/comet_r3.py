"""Comet goldfish - round 3, to the Oranda R3 / Butterfly koi R6 benchmark.  Its OWN build: the slim single-tailed goldfish -
a streamlined body (L/D ~3), the back highest at mid-body, a small head; a tall dorsal, long pelvics and the comet's long, DEEPLY
FORKED single tail (about a third of the body).  Colour: orange-red with a paler orange belly that tapers to both ends, translucent
orange-grey fins (production palette).  No back highlight.  Experimental only - nothing goes into the game."""
import math, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'butterfly_koi_r6'))
from butterfly_koi_r6 import curve, rayset, lobe
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 46, 24
PAL = {
    '1': (235, 115, 67, 255), '2': (217, 98, 58, 255), '3': (212, 97, 56, 255), '4': (194, 82, 50, 255), 'b': (217, 140, 84, 255),
    's': (0, 0, 0, 255), 'L': (0, 0, 0, 255),
    'O': (111, 0, 0, 255), 'o': (153, 74, 45, 255),
    'R': (0, 0, 0, 255), 'J': (0, 0, 0, 255), 'G': (0, 0, 0, 255), 'S': (0, 0, 0, 255), 'k': (0, 0, 0, 255), 'n': (0, 0, 0, 255),
    'K': (20, 12, 10, 255), 'E': (252, 248, 240, 255), 'g': (194, 70, 50, 255), 'm': (131, 24, 0, 255), 'r': (0, 0, 0, 255),
    'F': (200, 120, 86, 236), 'f': (207, 131, 97, 212), 'h': (214, 150, 118, 190), 't': (224, 176, 150, 152),
    'x': (184, 104, 72, 230), 'y': (196, 124, 92, 198), 'e': (220, 160, 130, 236), 'u': (230, 182, 160, 200),
    'X': (0, 0, 0, 255), 'W': (0, 0, 0, 255),
    'p': (240, 152, 104, 255), 'q': (214, 112, 72, 255), 'Z': (153, 74, 45, 255),
}
X0, X1, CY = 13, 43, 12.2


# the profile: streamlined but arched - the back highest at mid-body (x28), the rear tapering (exponent 1.7) to a slim
# peduncle, the front an ellipse rounding to a small snout; 5.6 px above the axis, 5 below
def _body():
    T, Bt = {}, {}
    for x in range(X0, X1 + 1):
        if x < 28: u, n = (28.0 - x) / 15.5, 1.7
        else: u, n = (x - 28.0) / 15.8, 2.0
        k = max(0.0, 1 - u ** n) ** (1 / n)
        up = max(1.5 if x < 28 else 0.8, 5.6 * k); dn = max(1.5 if x < 28 else 0.8, 5.0 * k)
        T[x] = int(round(11.6 - up)); Bt[x] = int(round(11.6 + dn))
    return T, Bt
TOP, BOT = _body()
EYE = (40, 11)
GILL = [(37, 9), (36, 10), (36, 11), (36, 12), (36, 13), (36, 14), (37, 15)]
# no pattern: one orange-red, a paler belly
HI = []
SUMI = set()
NET = set()
# FINS - all one membrane each
DORSAL_H = {20: 1, 21: 2, 22: 2, 23: 3, 24: 3, 25: 4, 26: 4, 27: 5, 28: 5, 29: 5, 30: 4}
# tall: a steep leading edge at x30, the top sloping back to x20
TAIL_MASK = (lobe((13, 10.5), (7, 6), (0, 3), 1.8, 1.1, tip=0.7) | lobe((13, 12.5), (7, 17), (0, 20), 1.9, 1.2, tip=0.8)
             | lobe((14, 11.5), (12, 11.5), (10, 11.5), 1.8, 0.0, tip=1.3))
# the comet's tail: one fin, long (about a third of the body) and DEEPLY forked - two long lobes ending in points, the notch apex ~x10
TAIL_ROOT = (13, 11.5)
TAIL_RAYS = [((12, 11), (1, 4), -0.8), ((12, 12), (1, 19), 0.8)]
PECT = {14: (34, 36), 15: (32, 36), 16: (31, 35), 17: (30, 34), 18: (31, 32)}
PECT_ROOT = (36, 14)
PECT_RAYS = [((35, 14), (31, 17), 0.2)]
PELVIC = {18: (27, 30), 19: (26, 29), 20: (25, 28), 21: (25, 27), 22: (25, 26)}
# long pelvics
PELVIC_ROOT = (30, 17)
ANAL = {16: (17, 20), 17: (16, 19), 18: (16, 17)}
ANAL_ROOT = (20, 15)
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
    B = body_px(); img = {}; his = set().union(*[spans(h) for h in HI]) if HI else set()
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y; c = '1'
            if dt == 1: c = '2'
            if (x, y) in NET and dt >= 4 and db > n: c = 's'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if db == 1: c = '4'
            if (x, y) in his:
                c = 'J' if dt == 2 else 'R'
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
    pass                                                                            # no barbels on a goldfish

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
                    out[(x, y)] = 'k' if (black and d < 3.2) else ('Z' if edge else ('q' if sp in rays else 'p')); continue
                k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
                if sp in rays: k = 'x' if d < mid else 'y'
                if black and d < 3.2: k = 'X'
                if edge and k != 'X': k = 'e' if d < mid else 'u'
                out[(x, y)] = k
    fin(spans(PECT), rayset(PECT_RAYS), PECT_ROOT, 2, 4, 6, swing(f, PECT_ROOT, 10, phase=-1, bend=0.2), over_body=True)
    fin(spans(PELVIC), rayset([((29, 18), (25, 22), 0.3)]), PELVIC_ROOT, 2, 3, 5, swing(f, PELVIC_ROOT, 8))
    fin(spans(ANAL), rayset([((19, 16), (16, 18), 0)]), ANAL_ROOT, 2, 3, 5, swing(f, ANAL_ROOT, 7))
    dm = {(x, y) for x, hgt in DORSAL_H.items() for y in range(TOP[x] - hgt, TOP[x])}
    dr = rayset([((29, TOP[29]), (28, TOP[28] - 5), 0), ((26, TOP[26]), (24, TOP[24] - 3), 0), ((23, TOP[23]), (21, TOP[21] - 2), 0)])
    fin(dm, dr, (26, TOP[26]), 2, 4, 6, swing(f, (26, TOP[26]), 6, phase=-1, bend=0.2))
    def tsrc(x, y):
        w = max(0.0, min(1.0, (13 - x) / 13.0)); k = PH[f]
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
    sh.save(os.path.join(OUT, 'comet_r3_swim_46x24_4f.png')); print('ok', TOP, BOT)
