"""Koi pond (kp) shared helpers: ragged colour blobs (koi / goldfish patches that end in a round, broken edge, never a straight
cut), the goldfish hood (wen), long veil tails."""
import os, sys, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from shapes import at, ypos
import finpoly as fp
from sp_a import BEND, FL


def blob(cr, uc, vc, ru, rv, seed, rough=0.22):
    """an irregular patch: an ellipse in (u, v) with a noisy rim (ru along the body, rv across it)"""
    rnd = random.Random(seed); pts = []
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    for x in range(cr.x0, cr.x1 + 1):
        t, b = cr.prof[x]; u = (x - cr.x0) / (cr.x1 - cr.x0)
        for y in range(t, b + 1):
            v = (y - t) / max(1, b - t)
            a = math.atan2((v - vc) / rv, (u - uc) / ru)
            r = 1.0 + rough * (math.sin(3 * a + ph[0]) * 0.6 + math.sin(5 * a + ph[1]) * 0.4)
            d = math.sqrt(((u - uc) / ru) ** 2 + ((v - vc) / rv) ** 2) / r
            if d <= 0.86 or (d <= 1.06 and (x + y) % 2 == 0): pts.append((x, y))       # a dithered rim: no straight cut
    return pts


def wen(cr, u0, col, dark, h=2):
    """the bumpy hood of oranda / ranchu: raised over the top of the head from u0 to the snout, a cauliflower texture"""
    for x in range(at(cr, u0), cr.x1 + 1):
        t = cr.prof[x][0]; u = (x - cr.x0) / (cr.x1 - cr.x0)
        hh = h if u < 0.97 else h - 1
        for k in range(1, hh + 1):
            if k == hh and x % 3: continue                                               # bumps, not spikes
            cr.extra.append((x, t - k, tuple(int(v) for v in (dark if (x + k) % 3 == 0 else col)[:3]) + (255,)))


def veil(cr, f, length, spread, col, tip, kind='forked', fork=0.3):
    t = fp.tail(cr, length, spread, kind, bend=BEND[f] * 1.2, fork=fork)
    t['fx'] = dict(col=col, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(206, 176)); return t


def _cells(cr, u0, u1, v0, v1, cw, rh_px):
    """scale lattice that follows the body: rows across the depth (each ~rh_px tall at that column), cells cw wide, every other
    row offset by half a cell.  yields (x, y, cx, ry, rh) - cx 0..cw-1 along the cell (0 = rear/tail side), ry 0..rh-1 down it"""
    for x in range(at(cr, u0), at(cr, u1) + 1):
        t, b = cr.prof[x]; d = b - t
        nr = max(2, int(round(d / rh_px))); rh = d / nr
        for y in range(t + 1, b):
            v = (y - t) / max(1, d)
            if not (v0 <= v <= v1): continue
            k = int((y - t) / rh); ry = int((y - t) - k * rh)
            cx = (x - cr.x0 + (cw // 2) * (k % 2)) % cw
            yield x, y, cx, ry, int(round(rh))


def carp_scales(cr, u0, u1, v0, v1, cw=4, rh=3):
    """big carp / goldfish scales: each scale's exposed REAR rim a small '(' arc (the scales overlap from the head, so the edge you
    see faces the tail), a lit pixel in its middle.  Returns (rims, lights) - mark them with dk so the body shading stays."""
    rims, lights = [], []
    for x, y, cx, ry, h in _cells(cr, u0, u1, v0, v1, cw, rh):
        if (cx == 0 and 1 <= ry <= h - 2) or (cx == 1 and ry in (0, h - 1)): rims.append((x, y))
        elif cx == 2 and ry == h // 2 - (1 if h % 2 == 0 else 0): lights.append((x, y))
    return rims, lights


def pearls(cr, u0, u1, v0, v1, cw=3, rh=3):
    """pearlscale: a raised bead in every scale - a bright centre with a shadow pixel under it (returns beads, shadows)"""
    beads, shade = [], []
    for x, y, cx, ry, h in _cells(cr, u0, u1, v0, v1, cw, rh):
        if cx == 1 and ry == 1: beads.append((x, y))
        elif cx == 1 and ry == 2: shade.append((x, y))
    return beads, shade


def hood_texture(cr, u0, v1, seed=3):
    """the bumpy wen inside the head: small round lumps - a lit pixel, a dark pixel diagonally under it (returns lit, dark)"""
    rnd = random.Random(seed); lit, dark = [], []
    for x in range(at(cr, u0), cr.x1):
        t, b = cr.prof[x]
        if x > cr.x1 - 2: continue
        for y in range(t + 2, b - 1):                                         # inset: the lumps never sit on the outline
            if (y - t) / max(1, b - t) > v1: continue
            if (x + 2 * (y % 2)) % 3 == 0 and y % 2 == 0 and rnd.random() < 0.85:
                lit.append((x, y)); dark.append((x + 1, y + 1))
    return lit, dark


def raise_top(cr, u0, u1, lift, bumps=0, seed=5, front=0):
    """swell the top outline between u0 and u1 by up to `lift` px - one smooth DOME (the hood of oranda / ranchu as part of the body,
    so it gets the body outline and shading).  The new top edge is made unimodal (rising to one crown, then falling to the snout),
    moves at most 1 px per column inside the dome and has a flat crown >= 3 px, so the silhouette never gets 1 px spikes; the lumps
    of the wen are drawn INSIDE with hood_texture, never on the edge."""
    a, b = at(cr, u0), at(cr, u1)
    xs = list(range(a, b + 1)); n = len(xs)
    org = [cr.prof[x][0] for x in xs]
    H = [-(org[k] - lift * math.sin(math.pi * min(1.0, k / max(1, n - 1) * 0.88 + 0.06)) ** 0.6) for k in range(n)]
    H = [int(round(h)) for h in H]
    for _ in range(8):
        pk = max(range(n), key=lambda k: (H[k], -abs(k - 0.55 * n)))
        for k in range(pk - 1, -1, -1): H[k] = min(H[k], H[k + 1])               # unimodal
        for k in range(pk + 1, n): H[k] = min(H[k], H[k - 1])
        for k in range(pk - 1, -1, -1): H[k] = max(H[k], H[k + 1] - 1)           # 1 px steps: widen the low side
        for k in range(pk + 1, n): H[k] = max(H[k], H[k - 1] - 1)
        prev = -cr.prof[a - 1][0] if a - 1 in cr.prof else H[0]
        for k in range(n):                                                       # rises from the back at most 1 px per column
            H[k] = min(H[k], prev + 1); prev = H[k]
        H = [max(h, -o) for h, o in zip(H, org)]                                 # never cut into the body
        top = max(H)
        if sum(1 for h in H if h == top) < 3 and any(h < top - 1 + 1 and h != top for h in H):
            H = [max(min(h, top - 1), -o) for h, o in zip(H, org)]               # no 1-2 px peak: a flat crown >= 3 px
    for k, x in enumerate(xs):
        cr.prof[x] = (max(0, -H[k]), cr.prof[x][1])


def ragged(pts):
    """break the rim of a patch into a checker (calico / koi patches): an edge pixel (a 4-neighbour outside the patch) stays only on
    every other diagonal, so the patch edge never runs as a straight vertical line (zonecheck CUT)"""
    S = set(pts)
    return [p for p in pts if all(q in S for q in ((p[0] - 1, p[1]), (p[0] + 1, p[1]), (p[0], p[1] - 1), (p[0], p[1] + 1)))
            or (p[0] + p[1]) % 2 == 0]


def fin_fx(fins, col, tip, rim=None, alpha=(214, 160), rays='lines', tip_from=0.6, spots=None):
    for fn in fins:
        d = dict(col=col, tip=tip, rays=rays, every=2, ray_dl=8, rim=rim if rim is not None else 'none', alpha=alpha, tip_from=tip_from)
        if spots: d['spots'] = spots
        fn['fx'] = d


def body_v(cr, x0, x1, yc, sp, H):
    """research switch (Khoi 28 Nov 2026): POSE=1 lays the body from the hero photo's own swimming pose (data/body_shapes.json
    '<sp>_pose'), centred in the frame; otherwise the fitted quad superellipse"""
    import os
    from roundbody import round_body, shapes
    if os.environ.get('POSE') and sp + '_pose' in shapes():
        S = shapes()[sp + '_pose']; L = x1 - x0
        yc = H / 2.0 + 0.5 - (min(S['top']) + max(S['bot'])) / 2.0 * L
        return round_body(cr, x0, x1, yc, S)
    return round_body(cr, x0, x1, yc, sp)


def smooth():
    import os
    return bool(os.environ.get('SMOOTH'))
