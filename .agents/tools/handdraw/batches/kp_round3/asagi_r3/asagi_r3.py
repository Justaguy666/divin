"""Asagi - round 3, to the Oranda R3 / Butterfly koi R6 benchmark.  Its OWN build: the slenderest koi (L/D ~3.4), an even arc
over the middle, a small clean head; a low dorsal, round pectorals with an orange base (motoaka), a moderately forked tail.
Pattern: ASAGI - an indigo back covered by a pale scale NET (a diamond lattice, the asagi's signature), a clean pale head with an
orange cheek, and orange (hi) along the lower flank whose edge wanders and tapers toward head and tail; the colours sampled from
the production asagi.  No back highlight.  Experimental only - nothing goes into the game."""
import math, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'butterfly_koi_r6'))
from butterfly_koi_r6 import curve, rayset, lobe
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 56, 24
PAL = {
    '1': (116, 143, 165, 255), '2': (100, 127, 150, 255), 'N': (88, 115, 137, 255),            # indigo back; N = the darker scale centres
    'O': (24, 51, 69, 255), 'o': (133, 61, 40, 255),
    'R': (205, 119, 93, 255), 'G': (183, 102, 80, 255), 'D': (162, 85, 67, 255),              # orange hi, its belly shades
    'w': (226, 222, 214, 255), 'v': (206, 200, 190, 255), 'Q': (120, 112, 104, 255),          # the pale head
    'K': (20, 18, 18, 255), 'E': (252, 252, 250, 255), 'g': (88, 101, 111, 255), 'm': (150, 91, 73, 255), 'r': (226, 200, 186, 255),
    'F': (214, 150, 124, 236), 'f': (230, 183, 162, 214), 'h': (232, 204, 187, 190), 't': (240, 226, 214, 156),
    'x': (196, 128, 100, 230), 'y': (214, 160, 136, 200), 'e': (236, 206, 190, 238), 'u': (242, 222, 210, 204),
    'p': (236, 190, 166, 255), 'q': (206, 140, 112, 255), 'Z': (150, 91, 73, 255),
    'S': (133, 61, 40, 255), 'k': (0, 0, 0, 255), 'n': (0, 0, 0, 255), 'J': (0, 0, 0, 255), 'X': (0, 0, 0, 255), 'W': (0, 0, 0, 255),
}
X0, X1, CY = 14, 52, 11.6


# the profile: the slenderest koi - an even arc over the middle (x33), the rear tapering long (exponent 1.5), the front
# rounding (exponent 1.8) to a small snout; 5.8 px above the axis, 6.0 below
def _body():
    T, Bt = {}, {}
    for x in range(X0, X1 + 1):
        if x < 33: u, n = (33.0 - x) / 19.5, 1.5
        else: u, n = (x - 33.0) / 20.0, 1.8
        k = max(0.0, 1 - u ** n) ** (1 / n)
        up = max(1.6 if x < 33 else 1.0, 5.8 * k); dn = max(1.6 if x < 33 else 1.0, 6.0 * k)
        T[x] = int(round(11.6 - up)); Bt[x] = int(round(11.6 + dn))
    return T, Bt
TOP, BOT = _body()
EYE = (49, 11)
GILL = [(45, 8), (44, 9), (44, 10), (44, 11), (44, 12), (44, 13), (44, 14), (45, 15), (45, 16)]
# the asagi pattern
HEAD_X = 46                                          # the pale head starts here (its edge wanders)
WOB = (0, 1, 0, -1, 1, 0, -1, 0)
CHEEK = {(47, 12), (48, 12), (47, 13), (48, 13), (49, 13), (48, 14)}                            # orange on the cheek
HI = []
SUMI = set()
# FINS - all one membrane each
DORSAL_H = {22: 1, 23: 1, 24: 2, 25: 2, 26: 2, 27: 2, 28: 3, 29: 3, 30: 3, 31: 3, 32: 3, 33: 3, 34: 3, 35: 2}
# low (3 px) and long, over the middle
TAIL_MASK = (lobe((14, 10.5), (8, 5), (1, 3), 2.0, 1.5, tip=1.2) | lobe((14, 12.5), (8, 18), (1, 20), 2.1, 1.6, tip=1.3)
             | lobe((15, 11.5), (12, 11.5), (9, 11.5), 2.3, 0.2, tip=1.5))
# moderately forked (notch apex ~x8), lighter lobes for the slender body
TAIL_ROOT = (14, 11.5)
TAIL_RAYS = [((13, 10), (2, 4), -0.9), ((13, 11), (7, 8), -0.3), ((13, 12), (7, 15), 0.3), ((13, 13), (2, 19), 0.9)]
PECT = {16: (41, 45), 17: (39, 45), 18: (37, 44), 19: (36, 43), 20: (35, 42), 21: (36, 40), 22: (37, 38)}
# a round fan from behind the gill (x44, rows 14-16), lying back over the lower flank and spilling just below the belly
PECT_ROOT = (44, 16)
PECT_RAYS = [((43, 16), (37, 20), 0.3), ((43, 17), (39, 21), 0.1)]
PELVIC = {19: (31, 34), 20: (30, 33), 21: (30, 32)}
PELVIC_ROOT = (34, 18)
ANAL = {15: (16, 18), 16: (16, 20), 17: (16, 18)}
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
    B = body_px(); img = {}
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        lat = int(round(CY + 0.8 + 1.3 * math.sin(x * 0.55)))                          # the blue / orange border wanders
        ow = 0 if (x < 18 or x > 45) else 1 if (x < 22 or x > 42) else 2 if (x < 26 or x > 39) else 3   # orange tapers both ways
        for y in range(t, b + 1):
            dt, db = y - t, b - y
            if x >= HEAD_X + WOB[y % 8]:                                                # the pale head
                c = 'v' if db <= 2 else 'w'
                if (x, y) in CHEEK: c = 'R'
            elif y <= lat:                                                              # indigo back: the net = pale edges around
                r = (y - 6) // 2                                                        # darker scale centres in staggered rows
                c = 'N' if (y % 2 == 0 and (x + (r % 2) * 2) % 4 == 0 and dt >= 2) else ('2' if dt == 1 else '1')
            elif y <= lat + ow and db >= 2:                                             # orange hi along the lower flank
                c = 'R' if y < lat + ow else 'G'
            else:                                                                       # the cream belly
                c = 'v' if db <= 1 else 'w'
            img[(x, y)] = c
    for q in GILL: img[q] = 'g' if img.get(q) in ('1', '2', 'N') else 'v'
    ex, ey = EYE; img[(ex, ey - 1)] = 'E'; img[(ex, ey)] = 'K'
    out = {}
    for (x, y), c in img.items():
        if c in 'KE': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'S' if c in 'RGD' else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'Q') if c in 'wv' else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'o')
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
                    out[(x, y)] = 'k' if (black and d < 3.2) else ('Z' if edge else ('q' if sp in rays else 'p')); continue
                k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
                if sp in rays: k = 'x' if d < mid else 'y'
                if black and d < 3.2: k = 'X'
                if edge and k != 'X': k = 'e' if d < mid else 'u'
                out[(x, y)] = k
    fin(spans(PECT), rayset(PECT_RAYS), PECT_ROOT, 2, 4, 6, swing(f, PECT_ROOT, 10, phase=-1, bend=0.2), over_body=True)
    fin(spans(PELVIC), rayset([((33, 19), (30, 21), 0)]), PELVIC_ROOT, 2, 3, 5, swing(f, PELVIC_ROOT, 8))
    fin(spans(ANAL), rayset([((19, 15), (16, 17), 0)]), ANAL_ROOT, 2, 3, 5, swing(f, ANAL_ROOT, 7))
    dm = {(x, y) for x, hgt in DORSAL_H.items() for y in range(TOP[x] - hgt, TOP[x])}
    dr = rayset([((34, TOP[34]), (33, TOP[33] - 3), 0), ((30, TOP[30]), (28, TOP[28] - 3), 0), ((26, TOP[26]), (24, TOP[24] - 2), 0)])
    fin(dm, dr, (28, TOP[28]), 2, 4, 6, swing(f, (28, TOP[28]), 5, phase=-1, bend=0.2))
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
    sh.save(os.path.join(OUT, 'asagi_r3_swim_56x24_4f.png')); print('ok', TOP, BOT)
