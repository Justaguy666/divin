"""Butterfly koi - ROUND 6 (Khoi, 29 Nov): the whole fin system redesigned as one structure, after the Kloubec Longfin judging
guide - the pectorals stand off the body on a SHOULDER and are the signature fin; the tail is about as long as the pectorals; the
dorsal is long and low and starts just behind the shoulder; pelvic and anal compact.  Body, Sanke pattern, 64x28 kept.
Earlier: round 2.2 / r5 (Khoi, 29 Nov): the r4 body and fins kept; the CAUDAL reshaped (long, tapering, two distinct
curves, a central notch) and a SANKE pattern (ivory, two hi patches, three small sumi).  Round 4 notes:  Game style (Oranda R3 benchmark: house palette, outline rule,
stepped curves, tones by distance from the fin root).  Every fin is ONE continuous membrane - edge, membrane and a few restrained
rays - never threads.  Body: a koi (L/D ~3.2), not a goldfish egg.  Sanke colours; silver-white fins with cool grey-blue shadows.
Experimental only - nothing goes into the game."""
import math, os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 64, 28
PAL = {
    # ivory body ramp
    '1': (246, 241, 230, 255), '2': (234, 227, 214, 255), '3': (224, 216, 203, 255), '4': (210, 201, 188, 255), 'L': (252, 250, 244, 255),
    'O': (126, 118, 110, 255), 'o': (156, 148, 138, 255),
    'w': (246, 241, 230, 255), 'W': (252, 250, 244, 255), 'v': (224, 216, 203, 255), 'V': (200, 192, 182, 255), 'Q': (126, 118, 110, 255),
    # hi (vermilion) and sumi (black)
    'R': (226, 62, 36, 255), 'J': (244, 100, 64, 255), 'G': (192, 44, 28, 255), 'S': (128, 28, 18, 255),
    'k': (30, 28, 34, 255), 'n': (58, 54, 62, 255),
    'K': (20, 18, 18, 255), 'E': (252, 252, 250, 255), 'm': (160, 120, 112, 255), 'r': (228, 210, 196, 255),
    # fins: cool grey-blue at the root -> clear silver at the edge; a bright highlight on the free edge; rays a step darker
    'F': (172, 186, 202, 240), 'f': (204, 214, 224, 216), 'h': (224, 231, 238, 190), 't': (238, 242, 246, 156),
    'x': (150, 166, 184, 236), 'y': (186, 198, 212, 204), 'e': (236, 241, 246, 242), 'u': (246, 248, 250, 210),
    'p': (238, 241, 245, 255), 'q': (204, 212, 222, 255), 'Z': (128, 140, 158, 255), 'Y': (178, 190, 206, 255),
}
# ---- the Sanke pattern (hand-drawn): HI1 the big patch over the upper-middle body, HI2 a second patch toward the rear / under the
# dorsal's tail, white kept between them; SUMI three small dark marks along the back - one on the white between the patches, one
# riding on the big red patch, one on the shoulder - each with clear white around it
HI1 = {8: (40, 49), 9: (39, 50), 10: (38, 50), 11: (38, 50), 12: (38, 49), 13: (39, 48), 14: (41, 47), 15: (43, 45)}
HI2 = {10: (28, 33), 11: (27, 33), 12: (27, 33), 13: (28, 32), 14: (29, 31)}
SUMI = {(35, 9), (36, 9), (35, 10), (36, 10), (44, 11), (45, 11), (44, 12), (51, 10), (52, 10), (51, 11)}
# ---- body: an elongated koi.  The back a long gentle arc (high over the dorsal's front, x37-47), the belly rounded and a little
# deeper behind the pectorals, a long even taper to a 4-row peduncle, a rounded head and a blunt snout (x59-60, rows 14-17)
TOP = dict(zip(range(26, 61), [12, 12, 11, 11, 10, 10, 10, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9, 10, 10, 11, 11, 12,
                               12, 13, 14, 14, 15]))
BOT = dict(zip(range(26, 61), [15, 16, 16, 17, 17, 18, 18, 18, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19,
                               19, 19, 19, 18, 18, 18, 18, 17, 17, 16]))

EYE = (56, 14)
GILL = [(53, 10), (52, 11), (52, 12), (52, 13), (52, 14), (52, 15), (52, 16), (53, 17), (53, 18)]
BARBELS = [(59, 18), (60, 19), (60, 20), (61, 21)]   # long barbels (kloubeckoi: much longer than on ordinary koi)
# ---- fins: masks drawn row by row {row: (x_left, x_right)}, each with its root and a few rays (root -> tip, sag)
def lobe(p0, p1, p2, r0, bump, tip=0.45, wave=0.06, n=90):
    """one lobe of membrane, set by hand through 3 points: a curved centreline from the peduncle (p0) to the tip (p2), bowed by p1.
    Its half-width starts broad at the attachment (r0), swells a little in the first third (bump) and then TAPERS steadily to a
    soft point (tip) - long and narrowing, never a paddle."""
    m = set()
    for i in range(n + 1):
        t = i / n; u = 1 - t
        cx = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]; cy = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]
        r = (tip + (r0 - tip) * u ** 1.1 + bump * math.sin(math.pi * t) * u) * (1 + wave * math.sin(4 * math.pi * t))
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r: m.add((x, y))
    return m
# CAUDAL - one full fan: two broad lobes with rounded-tapered ends (no ribbons) joined by a wide web so the central notch is
# shallow (apex ~x14); the upper lobe lifts and then levels out, the lower lobe is a little fuller and droops; its length
# (~19 px from the peduncle) matches the pectoral's (~17 px), as the judging guide asks
TAIL_MASK = (lobe((24, 12), (16, 5), (6, 5), 3.0, 2.4, tip=1.5) | lobe((24, 15), (15, 22), (5, 23), 3.2, 2.7, tip=1.7)
             | lobe((25, 13.5), (20, 13.5), (16, 14), 3.4, 0.3, tip=2.0))
TAIL_ROOT = (25, 13)
TAIL_RAYS = [((24, 12), (7, 5), -1.4), ((24, 13), (11, 9), -0.6), ((24, 15), (11, 19), 0.6), ((24, 15), (6, 23), 1.4)]
DORSAL = {4: (38, 42), 5: (35, 44), 6: (33, 45), 7: (31, 45), 8: (29, 36), 9: (27, 32), 10: (26, 29), 11: (25, 27)}
# DORSAL - long and LOW (4 px over the back at most): it starts just behind the pectoral shoulder (x45), its outer edge one
# convex curve that is highest in the front third and runs low over the back to a soft end (25,11) - no peak, no sail
DORSAL_ROOT = (38, 8)
DORSAL_RAYS = [((44, 7), (42, 4), 0), ((41, 7), (38, 4), 0), ((38, 7), (34, 5), 0.2), ((35, 8), (30, 7), 0.2), ((31, 9), (27, 10), 0)]
PECT = {19: (47, 51), 20: (45, 51), 21: (42, 51), 22: (39, 50), 23: (37, 49), 24: (35, 48), 25: (34, 46), 26: (34, 44), 27: (35, 41)}
# PECTORAL - the signature fin: a broad fan standing off a SHOULDER right behind the gill (x48-51, rows 19-20). It angles back
# and down away from the belly (water shows between the belly and its upper edge), its upper edge and its lower edge both
# convex, the end rounded-tapered at (34,25) - a leaf / fan, not a narrow triangle.  Rays radiate from the shoulder and bow
# with the fin.
PECT_ROOT = (50, 20)
PECT_RAYS = [((49, 20), (35, 25), 0.8), ((49, 21), (37, 27), 0.6), ((50, 21), (41, 27), 0.4), ((50, 21), (45, 26), 0.2),
             ((48, 20), (38, 22), 0.5)]
SHOULDER = {(48, 19): 'Z', (49, 19): 'q', (50, 19): 'q', (51, 19): 'q', (52, 19): 'Z', (47, 20): 'Z', (48, 20): 'Y', (49, 20): 'Y',
            (50, 20): 'Y', (51, 20): 'Y', (52, 20): 'Z', (48, 21): 'Z', (49, 21): 'Z', (50, 21): 'Z', (51, 21): 'Z'}
# the shoulder: a firm pale lump that juts out of the lower flank behind the gill and carries the fin
PELVIC = {20: (34, 39), 21: (32, 38), 22: (31, 36), 23: (31, 34)}
PELVIC_ROOT = (38, 19)
PELVIC_RAYS = [((37, 20), (31, 23), 0.2), ((38, 20), (34, 23), 0)]
ANAL = {17: (25, 28), 18: (24, 29), 19: (23, 28), 20: (23, 26), 21: (23, 24)}
ANAL_ROOT = (29, 17)
ANAL_RAYS = [((28, 18), (23, 21), 0.2), ((28, 18), (25, 20), 0)]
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


def flex(f, root, reach, ay, ax=0.0, power=1.5):
    """a membrane bends, it does not translate: the displacement grows with distance from the root (0 at the base)."""
    def src(x, y):
        d = min(1.0, math.hypot(x - root[0], y - root[1]) / reach); k = PH[f] * d ** power
        return (int(round(x + ax * k)), int(round(y + ay * k)))
    return src


def swing(f, root, deg, phase=1, bend=0.0):
    """a fin turning about its base (the shoulder / the root): every pixel rotates by the same angle, so the outer part travels
    furthest and the membrane stays one piece; 'bend' adds a little curl toward the tip so it flexes, not just pivots"""
    a = math.radians(deg * PH[f] * phase)
    def src(x, y):
        dx, dy = x - root[0], y - root[1]; r = math.hypot(dx, dy)
        aa = -a * (1 + bend * r / 10.0)
        return (int(round(root[0] + dx * math.cos(aa) - dy * math.sin(aa))), int(round(root[1] + dx * math.sin(aa) + dy * math.cos(aa))))
    return src


def paint(f=0):
    B = body_px(); img = {}
    HIS = spans(HI1) | spans(HI2)
    for x in TOP:
        t, b = TOP[x], BOT[x]; h = b - t; n = max(1, round(h * 0.42))
        for y in range(t, b + 1):
            dt, db = y - t, b - y
            c = '1'
            if dt == 1: c = '2'
            if 1 <= db <= n: c = '3' if not (db == n and (x // 2 + y) % 2) else '1'
            if db == 1: c = '4'
            hi = (x, y) in HIS
            if hi:
                c = 'R'
                if (x, y + 1) not in HIS and (x, y + 1) in B: c = 'G'              # the patch's lower edge turns into shade
            if (x, y) in SUMI: c = 'k' if (x, y - 1) in SUMI or dt <= 1 else 'n'
            img[(x, y)] = c
    for p in GILL: img[p] = 'V'
    ex, ey = EYE; img[(ex - 1, ey)] = 'V'; img[(ex, ey - 1)] = 'E'; img[(ex, ey)] = 'K'
    out = {}
    for (x, y), c in img.items():
        if c in 'KE': out[(x, y)] = c; continue
        if any(q not in B for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
            out[(x, y)] = 'S' if c in 'RJG' else 'k' if c in 'kn' else ('O' if y <= (TOP[x] + BOT[x]) / 2 else 'o')
        else: out[(x, y)] = c
    out[(60, 16)] = 'm'
    # the barbel is one unbroken strand from the mouth corner; only its tip swings (back on frame 1, forward on frame 3), the
    # strand re-drawn as a curve each frame so it bends instead of breaking
    tip = (61 - PH[f], 21)
    for q in curve((59, 18), tip, 0.4 * PH[f]):
        if q not in B: out[q] = 'r'

    def fin(mask, rays, root, near, mid, far, src, over_body=False):
        """inverse-sampled membrane: a destination pixel takes the fin pixel it bends from"""
        xs = [p[0] for p in mask]; ys = [p[1] for p in mask]
        for y in range(max(0, min(ys) - 4), min(H, max(ys) + 5)):
            for x in range(max(0, min(xs) - 4), min(W, max(xs) + 5)):
                sp = src(x, y)
                if sp not in mask: continue
                if (x, y) in B and not over_body: continue
                if (x, y) in out and (x, y) not in B: continue
                d = math.hypot(sp[0] - root[0], sp[1] - root[1])
                edge = any(q not in mask for q in ((sp[0] + 1, sp[1]), (sp[0] - 1, sp[1]), (sp[0], sp[1] + 1), (sp[0], sp[1] - 1)))
                if (x, y) in B:                                  # the pectoral lying over the flank: opaque, outlined
                    out[(x, y)] = 'Z' if edge else ('q' if sp in rays else 'p'); continue
                k = 'F' if d < near else 'f' if d < mid else 'h' if d < far else 't'
                if sp in rays: k = 'x' if d < mid else 'y'
                if edge: k = 'e' if d < mid else 'u'
                out[(x, y)] = k
    # nearest the viewer first: pectoral (over the body), then pelvic, anal, dorsal, tail
    fin(spans(PECT), rayset(PECT_RAYS), PECT_ROOT, 4, 9, 14, swing(f, PECT_ROOT, 9, phase=-1, bend=0.25), over_body=True)
    fin(spans(PELVIC), rayset(PELVIC_RAYS), PELVIC_ROOT, 3, 5, 7, swing(f, PELVIC_ROOT, 8, phase=1, bend=0.2))
    fin(spans(ANAL), rayset(ANAL_RAYS), ANAL_ROOT, 3, 5, 8, swing(f, ANAL_ROOT, 7, phase=1, bend=0.2))
    fin(spans(DORSAL), rayset(DORSAL_RAYS), DORSAL_ROOT, 3, 5, 8, flex(f, (40, 8), 15, ay=-0.6, ax=1.2))
    def tsrc(x, y):                                     # the tail's curvature changes: the ends swing most, the lobes open / close
        w = max(0.0, min(1.0, (25 - x) / 25.0)); k = PH[f]
        wave = 3.0 * w ** 2 - 0.9 * math.sin(math.pi * w)        # the middle lags, the ends lead
        return (x, int(round(y + k * wave + k * (1.2 * w ** 1.3 if y < TAIL_ROOT[1] else -1.0 * w ** 1.3))))
    fin(TAIL_MASK, rayset(TAIL_RAYS), TAIL_ROOT, 5, 10, 15, tsrc)
    for q, k in SHOULDER.items(): out[q] = k
    return out


def render(f=0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    for (x, y), k in paint(f).items():
        if 0 <= x < W and 0 <= y < H: px[x, y] = PAL[k]
    return im


if __name__ == '__main__':
    sh = Image.new('RGBA', (W * 4, H), (0, 0, 0, 0))
    for i in range(4): sh.paste(render(i), (i * W, 0))
    sh.save(os.path.join(OUT, 'butterfly_koi_r6_swim_64x28_4f.png')); print('ok')
