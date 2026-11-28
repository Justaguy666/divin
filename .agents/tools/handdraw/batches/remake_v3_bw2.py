"""Remake v3, blackwater batch 2: freshwater stingray (Potamotrygon motoro), Khoi 28 Nov 2026: the old sprite was drawn as an
oval seen from ABOVE (a 16 px tall blob, no pale underside, no eye, a stub tail) - the other rays in the game (bb whipray, cw
thornback, ce ribbontail, sp thorny skate) are side views: a flat disc on the floor with a domed back, a pale underside, the eyes
raised on top at the front, a long tail.  Photos (Wikimedia Commons / iNaturalist, P. motoro, side and oblique views): a nearly
ROUND disc that in profile is a thick, evenly domed lens (higher than the whipray's flat lens, the front edge blunt and rounded),
dark chocolate-brown with large ORANGE-YELLOW OCELLI ringed in black over the whole back, a cream underside, the eyes on small
bumps, a SHORT, THICK tail (about as long as the disc) with folds along it and a serrated sting part way, ending in a short point.
Motion as the house ray: the body never moves; the disc margin ripples (a wave in the underside rows, its own wavelength), the tail
tip sways; idle: half the ripple.  56x16 (move + idle), the frame of the old sheet, so the scene does not change.
usage: python remake_v3_bw2.py -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import C
from pfdraw import EYE_K, EYE_W

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)
W, H = 56, 16
X0, X1, XC = 19, 52, 37                      # disc: rear tip, front tip, highest point (a little ahead of the middle)
FLOOR = H - 1 - 2                            # the drawing sits 2 rows up: room for the ripple rows under it


def _top(x):
    r = (x - XC) / ((X1 - XC) if x >= XC else (XC - X0))
    return FLOOR - 0.8 - 8.0 * max(0.0, 1 - r * r) ** 0.62


def _bot(x):
    r = (x - XC) / ((X1 - XC) if x >= XC else (XC - X0))
    return FLOOR - 0.2 - 2.4 * (abs(r) ** 2.4)


PAL = dict(ol=C(20, 12, 50), lit=C(40, 22, 58), base=C(33, 22, 55), mid=C(29, 20, 52), deep=C(25, 16, 48),
           under=C(80, 14, 78), edge=C(56, 18, 64), oc=C(70, 58, 72), ocl=C(78, 52, 82), ring=C(16, 10, 40),
           tail=C(30, 20, 52), tlit=C(40, 22, 58), sting=C(72, 10, 75))
# ocelli: (x, rows under the top outline) - spread over the whole back, staggered, smaller toward the edges
OCELLI = [(24, 2), (28, 2), (32, 2), (36, 2), (40, 2), (44, 2), (26, 5), (30, 5), (34, 5), (38, 5), (42, 5), (47, 3),
          (22, 4), (36, 7), (31, 8), (41, 7)]


def drawing(sway, ripple):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()

    def put(x, y, c):
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    # tail: from under the rear of the disc, 4 px thick at the root, the top line straight, the sting a light spike on top
    tip_y = FLOOR - 3 - sway
    for x in range(X0 + 3, 2, -1):
        t = (X0 + 3 - x) / (X0)
        top = int(round((FLOOR - 3) + (tip_y - (FLOOR - 3)) * t))
        th = 4 if x > 15 else (3 if x > 10 else (2 if x > 6 else 1))
        for d in range(th):
            c = PAL['ol'] if d == 0 else (PAL['edge'] if d == th - 1 else (PAL['tlit'] if d == 1 else PAL['tail']))
            if th == 1: c = PAL['tail']
            put(x, top + d, c)
        if x in (12, 13): put(x, top - 1, PAL['sting'])                       # the serrated sting, flush on the tail
    # disc
    tops = {}
    for x in range(X0, X1 + 1):
        ty = int(round(_top(x))); by = max(ty, int(round(_bot(x)))); tops[x] = ty
        for y in range(ty, by + 1):
            if by - ty <= 1: c = PAL['ol'] if y == ty else PAL['edge']
            elif y == ty: c = PAL['ol']
            elif y == by: c = PAL['edge']
            elif y == by - 1: c = PAL['under']
            elif y == ty + 1: c = PAL['lit']
            else:
                k = (y - ty) / max(1, by - ty)
                c = PAL['base'] if k < 0.5 else (PAL['mid'] if k < 0.78 else PAL['deep'])
            put(x, y, c)
        n = ripple(x)
        if n > 0 and by - ty > 1:                                              # the margin ripple: rows under the disc
            for y in range(by, by + n): put(x, y, PAL['under'])
            put(x, by + n, PAL['edge'])
    for (x, dy) in OCELLI:                                                     # orange eye-spots ringed in black
        y = tops[x] + dy
        if y >= int(round(_bot(x))) - 1: continue
        big = 0 < dy < 7 and X0 + 4 < x < X1 - 6
        put(x, y, PAL['ocl'] if big else PAL['oc'])
        if big: put(x + 1, y, PAL['oc'])
        for q in ((x - 1, y), (x + (2 if big else 1), y), (x, y + 1)):
            if px[q][3] and q[1] > tops[q[0]]: put(q[0], q[1], PAL['ring'])
    xe = 46; te = tops[xe]                                                     # eye on a bump, spiracle behind it
    put(xe, te - 1, EYE_W); put(xe + 1, te - 1, PAL['ol']); put(xe, te, EYE_K)
    put(43, te, PAL['ol'])
    return im


def freshwater_stingray(f, md='move'):
    ph = ([0, 1, 0, -1] if md == 'move' else [0, 0.5, 0, -0.5])[f] * math.pi / 2
    sway = ([0, 1, 0, -1] if md == 'move' else [0, 0, 1, 0])[f]

    def ripple(x):
        env = min(1.0, (x - X0) / 4.0, (X1 - x) / 4.0)
        return int(round(max(0.0, env) * (1 + math.sin(2 * math.pi * (x - X0) / 11.0 + ph))))
    return drawing(sway, ripple)


SPECIES = {'bw_freshwater_stingray_move_56x16_4f.png': freshwater_stingray}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, fn in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], W, H).save(os.path.join(out, name)); print('built', name)
