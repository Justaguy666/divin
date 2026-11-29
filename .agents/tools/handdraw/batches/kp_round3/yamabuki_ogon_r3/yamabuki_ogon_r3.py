"""Yamabuki Ogon - round 3, to the Oranda R3 / Butterfly koi R6 benchmark.  Its OWN build: a deep, evenly rounded koi whose
high point sits a little BEHIND the middle, with a longer, more tapered head; a medium dorsal, big metallic pectorals, a wide tail
with a shallow notch.  Colour: one solid metallic gold (production palette) - a bright sheen along the back, a faint scale net
(fukurin) on the flank as sparse darker-gold diamonds, a paler gold belly, gold-tinted fins.  Experimental only."""
import math, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'butterfly_koi_r6'))
from butterfly_koi_r6 import curve, rayset, lobe
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 56, 24
PAL = {
    '1': (239, 191, 101, 255), '2': (221, 167, 68, 255), '3': (220, 171, 88, 255), '4': (226, 196, 140, 255), 'L': (252, 226, 150, 255),
    's': (224, 172, 80, 255), 'b': (240, 208, 148, 255),
    'O': (149, 106, 3, 255), 'o': (150, 123, 73, 255),
    'R': (0, 0, 0, 255), 'J': (0, 0, 0, 255), 'G': (0, 0, 0, 255), 'S': (0, 0, 0, 255), 'k': (0, 0, 0, 255), 'n': (0, 0, 0, 255),
    'K': (20, 16, 10, 255), 'E': (252, 250, 240, 255), 'g': (204, 148, 58, 255), 'm': (150, 100, 40, 255), 'r': (232, 200, 150, 255),
    'F': (232, 192, 112, 236), 'f': (240, 210, 140, 214), 'h': (244, 222, 166, 190), 't': (248, 234, 196, 156),
    'x': (214, 170, 90, 232), 'y': (226, 190, 120, 200), 'e': (250, 232, 180, 240), 'u': (252, 240, 206, 206),
    'X': (0, 0, 0, 255), 'W': (0, 0, 0, 255),
    'p': (250, 226, 160, 255), 'q': (226, 184, 104, 255), 'Z': (170, 128, 50, 255),
}
X0, X1, CY = 14, 52, 11.6


# the profile: a deep koi with its high point a little behind the middle (x32): the rear 18.5 px and the front 21 px both
# tapering evenly (exponent 1.6), so the head comes out longer and more tapered than the other koi's; 6.9 px above, 7.1 below
def _body():
    T, Bt = {}, {}
    for x in range(X0, X1 + 1):
        if x < 32: u, n = (32.0 - x) / 18.5, 1.6
        else: u, n = (x - 32.0) / 21.0, 1.6
        k = max(0.0, 1 - u ** n) ** (1 / n)
        up = max(1.8 if x < 32 else 1.0, 6.9 * k); dn = max(1.8 if x < 32 else 1.0, 7.1 * k)
        T[x] = int(round(11.6 - up)); Bt[x] = int(round(11.6 + dn))
    return T, Bt
TOP, BOT = _body()
EYE = (49, 11)
GILL = [(45, 8), (44, 9), (44, 10), (44, 11), (44, 12), (44, 13), (44, 14), (45, 15), (45, 16)]
# no pattern: one metallic gold; the fukurin scale net = sparse darker-gold diamonds on the mid flank only
HI = []
SUMI = set()
NET = {(x, y) for y in range(8, 16) for x in range(20, 44) if (y % 2 == 0 and (x + (y // 2) * 2) % 4 == 0)}
# FINS - all one membrane each
DORSAL_H = {21: 1, 22: 2, 23: 2, 24: 3, 25: 3, 26: 3, 27: 4, 28: 4, 29: 4, 30: 4, 31: 4, 32: 4, 33: 3}
# medium (4 px), set back over the high point (x21-33)
TAIL_MASK = (lobe((14, 10), (8, 4), (2, 3), 2.5, 1.9, tip=1.6) | lobe((14, 13), (8, 19), (2, 20), 2.6, 2.0, tip=1.7)
             | lobe((15, 11.5), (10, 11.5), (7, 11.5), 2.8, 0.2, tip=2.1))
# wide, two broad lobes, a shallow notch (apex ~x7)
TAIL_ROOT = (14, 11.5)
TAIL_RAYS = [((13, 10), (2, 4), -0.9), ((13, 11), (7, 8), -0.3), ((13, 12), (7, 15), 0.3), ((13, 13), (2, 19), 0.9)]
PECT = {16: (41, 45), 17: (39, 45), 18: (37, 44), 19: (36, 43), 20: (35, 42), 21: (36, 40), 22: (37, 38)}
# a round fan from behind the gill (x44, rows 14-16), lying back over the lower flank and spilling just below the belly
PECT_ROOT = (44, 16)
PECT_RAYS = [((43, 16), (37, 20), 0.3), ((43, 17), (39, 21), 0.1)]
PELVIC = {20: (31, 34), 21: (30, 33), 22: (30, 32)}
PELVIC_ROOT = (34, 19)
ANAL = {16: (16, 19), 17: (16, 20), 18: (16, 18)}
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
    B = body_px(); img = {}; his = set().union(*[spans(h) for h in HI]) if HI else set()
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y; c = '1'
            if dt == 1: c = '2'
            if (x, y) in NET and dt >= 4 and db > n: c = 's'
            if db == 2 and 25 <= x <= 42: c = 'b'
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
    fin(spans(PELVIC), rayset([((33, 20), (30, 22), 0)]), PELVIC_ROOT, 2, 3, 5, swing(f, PELVIC_ROOT, 8))
    fin(spans(ANAL), rayset([((19, 16), (16, 18), 0)]), ANAL_ROOT, 2, 3, 5, swing(f, ANAL_ROOT, 7))
    dm = {(x, y) for x, hgt in DORSAL_H.items() for y in range(TOP[x] - hgt, TOP[x])}
    dr = rayset([((32, TOP[32]), (31, TOP[31] - 4), 0), ((28, TOP[28]), (26, TOP[26] - 3), 0), ((24, TOP[24]), (22, TOP[22] - 2), 0)])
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
    sh.save(os.path.join(OUT, 'yamabuki_ogon_r3_swim_56x24_4f.png')); print('ok', TOP, BOT)
