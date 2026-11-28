"""Fin kit: ray-built fins with real shapes and patterns (measured on pf / bw / ac, Nov 2026).

Refs vs the first hand-drawn cs / fs fins: refs have edges only ~+4 L lighter than the inside (a third are darker),
alpha 130-240 (avg 165-205) with ~30 alpha levels, and visible rays / spots / bands inside; cs had a uniform
+38 L pale rim, alpha ~223 and plain triangles / V tails. A fin here = rays from base points to tip points; the
membrane between rays is filled, lighter and more translucent; patterns are painted per pixel.
"""
import math
from PIL import Image, ImageDraw
from pfdraw import mix, darken_lab, to_lab, from_lab


def _line(p0, p1):
    (x0, y0), (x1, y1) = (int(round(p0[0])), int(round(p0[1]))), (int(round(p1[0])), int(round(p1[1])))
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n)), i / n) for i in range(n + 1)]


def _lighten(c, dl):
    L, a, b = to_lab(c)
    return from_lab(min(100, L + dl), a, b)


def ray_fin(base, tips, col, tip_col=None, ray_every=2, ray_dl=10, mem_dl=7, a_base=238, a_tip=196, ray_a=240,
            rim=None, rim_v=0.55, band=None, spots=None, tip=None, spiny=False, bars=None, body=None, ray_col=None, ray_k=0.7, lead=None):
    """base / tips: lists of (x, y), same length; ray i runs base[i] -> tips[i].
    col / tip_col: colour at the base / at the tip. rim: colour of the outer edge (None = no rim at all).
    band: (v0, v1, colour, k) a sub-marginal band. spots: (colour, step_x, step_y). tip: (v0, colour) tips coloured.
    bars: (colour, period) bands crossing the rays (darter / killifish tails). spiny: membrane cut back between spines."""
    tip_col = tip_col or col
    mask = Image.new('L', (256, 256), 0)
    poly = [(x + 64, y + 64) for x, y in list(base) + list(reversed(tips))]
    ImageDraw.Draw(mask).polygon(poly, fill=255, outline=255)
    m = mask.load()
    rays = []
    for i, (b, t) in enumerate(zip(base, tips)):
        rays.append((i, _line(b, t)))
    raypix = {}
    for i, pts in rays:
        for x, y, v in pts:
            if i % ray_every == 0 or i == len(base) - 1:
                raypix[(x, y)] = max(raypix.get((x, y), 0), 0.001) if (x, y) in raypix else v
    allpix = {}
    for X in range(256):
        for Y in range(256):
            if m[X, Y]:
                allpix[(X - 64, Y - 64)] = None
    for i, pts in rays:
        for x, y, v in pts: allpix[(x, y)] = None
    # v (0 base -> 1 tip) and u (ray index) of each pixel = nearest ray sample
    samples = [(x, y, v, i) for i, pts in rays for x, y, v in pts]
    info = {}
    for (x, y) in allpix:
        best = min(samples, key=lambda s: (s[0] - x) ** 2 + (s[1] - y) ** 2)
        info[(x, y)] = (best[2], best[3], (best[0] - x) ** 2 + (best[1] - y) ** 2)
    pxc = {}
    for (x, y), (v, u, d2) in info.items():
        isray = (x, y) in raypix
        if spiny and not isray and v > 0.6: continue                      # spines stick out of the membrane
        c = mix(col, tip_col, v)
        if band and band[0] <= v <= band[1]: c = mix(c, band[2], band[3])
        if tip and v >= tip[0]: c = tip[1]
        if bars and int(v * 100) // bars[1] % 2 == 1 and v > 0.15: c = mix(c, bars[0], 0.75)
        if spots and not isray and v > 0.2 and (x // spots[1] + y // spots[2]) % 2 == 0 and x % spots[1] == 0 and y % spots[2] == 0:
            c = spots[0]
        if lead:
            tgt = len(base) - 1 if lead[2] == 'last' else 0
            if u == tgt: c = lead[0]
            elif abs(u - tgt) == 1 and v > 0.1: c = lead[1]
        if isray:
            c = mix(c, ray_col, ray_k) if ray_col else darken_lab(c, ray_dl, 1.0); a = ray_a - int(16 * v)
        else:
            c = _lighten(c, mem_dl); a = int(a_base + (a_tip - a_base) * v)
        pxc[(x, y)] = (c, a)
    if body is not None:
        pxc = {p: q for p, q in pxc.items() if p not in body}
    if rim is not None:
        keys = set(pxc)
        for (x, y) in list(pxc):
            v = info[(x, y)][0]
            if v < rim_v: continue
            if any(q not in keys and (body is None or q not in body) for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))):
                pxc[(x, y)] = (rim, max(pxc[(x, y)][1], 214))
    return dict(px={p: 1.0 for p in pxc}, pxc=pxc, norim=True)


# ---------------------------------------------------------------- caudal shapes
def caudal(xb, yc, length, h0, h1, kind='forked', bend=0.0, **kw):
    """Tail to the left of x = xb. kind: forked, emarginate, truncate, rounded, fan, lyre, pointed, sword."""
    n = int(round(h0 * 2)) + 1
    base, tips = [], []
    for j in range(n):
        s = -1 + 2 * j / max(1, n - 1)                                   # -1 top .. +1 bottom
        a = abs(s)
        L = {'lunate': 0.38 + 0.62 * a ** 0.9, 'diamond': 1 - 0.55 * a ** 1.6, 'double': 1 - 0.35 * a ** 2,
             'forked': 0.5 + 0.5 * a ** 1.3, 'emarginate': 0.82 + 0.18 * a, 'truncate': 1.0,
             'rounded': 1 - 0.3 * s * s, 'fan': 1 - 0.22 * s * s, 'lyre': 0.45 + 0.55 * a ** 1.1,
             'pointed': 1 - 0.75 * a, 'sword': 1.0 if s < 0.6 else 1.0}[kind] * length
        if kind == 'lyre' and a > 0.9: L += 3
        if kind == 'sword' and s > 0.75: L += 6
        y0 = yc + s * h0
        y1 = yc + s * h1 + bend * (L / max(1, length)) ** 1.5
        if kind == 'sword' and s > 0.75: y1 = yc + h1 + 1 + bend
        base.append((xb, y0)); tips.append((xb - L, y1))
    return ray_fin(base, tips, **kw)


# ---------------------------------------------------------------- dorsal / anal / pelvic shapes
def edge_fin(cr, xs, heights, up=True, slant=1.0, flut=0, **kw):
    """Fin standing on the body edge: xs = attachment columns, heights = tip height per column (same length);
    slant = how far the rays lean backward (toward the tail, -x) at full height. Rear third flutters by flut."""
    base, tips = [], []
    n = len(xs)
    for i, (x, h) in enumerate(zip(xs, heights)):
        t, b = cr.prof[x]
        y0 = t if up else b
        hh = h + (flut if i < n // 3 else 0)
        base.append((x, y0)); tips.append((x - slant * hh / 3, y0 - hh if up else y0 + hh))
    return ray_fin(base, tips, body=cr.body, **kw)


def adipose(cr, x0, x1, col, h=1):
    px = {}
    for x in range(x0, x1 + 1):
        t, b = cr.prof[x]
        for k in range(1, h + 1 + (1 if x0 < x < x1 else 0)):
            px[(x, t - k)] = (col, 226)
    return dict(px={p: 1.0 for p in px}, pxc=px, norim=True)


def pectoral_over(cr, x, y, length, spread, col, rim=None, a=190, flap=0):
    """Pectoral fan lying over the flank (sculpins, gobies, darters): written to cr.extra after the outline."""
    pts = []
    for j in range(spread + 1):
        s = -1 + 2 * j / max(1, spread)
        L = length * (1 - 0.25 * s * s)
        for xx, yy, v in _line((x, y), (x - L, y + s * spread / 2 + flap * 0.5 + L * 0.25)):
            pts.append((xx, yy, v, j))
    seen = {}
    for xx, yy, v, j in pts:
        if (xx, yy) not in seen or seen[(xx, yy)][0] > v: seen[(xx, yy)] = (v, j)
    for (xx, yy), (v, j) in seen.items():
        if (xx, yy) not in cr.body: continue
        bc = cr.body[(xx, yy)]
        c = darken_lab(col, 10, 1.0) if j % 2 == 0 else col
        if rim and v > 0.8: c = rim
        k = a / 255 * (0.8 + 0.2 * (1 - v))
        cr.extra.append((xx, yy, mix(bc, c, k)))
    cr.has_pect = True                                   # paired.py: this fish already shows a pectoral


def profile(kind, n, hmax):
    """Height list for edge_fin: rounded, sail (tall middle), falcate (tallest at the front = high x), triangle (tallest at the
    rear), square, long_low (ribbon), scallop (rounded fin with a notch)."""
    out = []
    for i in range(n):
        t = i / max(1, n - 1)                       # 0 = rear (low x) .. 1 = front (high x)
        h = {'rounded': math.sin(math.pi * (0.1 + 0.8 * t)), 'sail': math.sin(math.pi * t) ** 0.7,
             'falcate': t ** 1.4, 'triangle': (1 - t) ** 1.2, 'square': 1.0, 'long_low': 0.55 + 0.25 * math.sin(math.pi * t),
             'scallop': math.sin(math.pi * (0.1 + 0.8 * t)) * (0.7 if i == n // 2 else 1.0)}[kind]
        out.append(max(1, int(round(h * hmax))))
    return out
