"""Fin silhouettes as clean polygons (Nov 2026), from the bw / ac fins: compact, crisp outlines (straight runs and even stair
steps), a clear leading edge, tails ~0.5-0.65 of the body depth long and ~0.8-1.1 deep for ordinary fish, small fins small.
The polygons only give the silhouette; colour / rays / rim / alpha come from pal.fins_v2 (per-fin 'fx').
Every fin is placed by fractions of the body (shapes.at) so it follows the species' own body."""
import math
from PIL import Image, ImageDraw
from shapes import at


def _raster(W, H, poly):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon([(round(x), round(y)) for x, y in poly], fill=255, outline=255)
    px = m.load()
    return {(x, y): 1.0 for y in range(H) for x in range(W) if px[x, y]}


def _profile(kind, t):
    return {'rounded': math.sin(math.pi * min(1.0, 0.08 + 0.84 * t)),        # t: 0 rear .. 1 front
            'falcate': max(0.12, t ** 1.3),                                    # tallest at the front, swept back
            'triangle': math.sin(math.pi * min(1.0, 0.1 + 0.8 * t)) ** 0.6 * (0.55 + 0.45 * t),
            'sail': math.sin(math.pi * t) ** 0.6,
            'low': 0.6 + 0.4 * math.sin(math.pi * t),
            'square': 1.0}[kind]


def edge(cr, u0, u1, h, kind='rounded', up=True, lean=0.8, flut=0.0, notch=0, n=24):
    """dorsal (up) / anal / pelvic (down) fin on the body edge between u0 and u1 (fractions, 0 tail .. 1 head).
    h: tallest point in px; lean: how far the tips sweep back (px per px of height); flut: frame flutter (+-1);
    notch: >0 cuts a small notch every `notch` px into the free edge (spiny fins)."""
    a, b = at(cr, u0), at(cr, u1)
    base, tips = [], []
    for i in range(n + 1):
        t = i / n
        x = a + (b - a) * t
        xi = int(round(x)); xi = min(max(xi, cr.x0), cr.x1)
        yb = cr.prof[xi][0] + 1 if up else cr.prof[xi][1] - 1
        hh = h * _profile(kind, t) + (flut * 0.5 * (1 - t) if flut else 0)
        if notch and i % max(1, int(n * notch / max(1, b - a))) == 1: hh *= 0.7
        d = -1 if up else 1
        base.append((x, yb)); tips.append((x - lean * hh, yb + d * hh))
    poly = base + tips[::-1]
    px = _raster(cr.w, cr.h, poly)
    return dict(px={p: 1.0 for p in px if p not in cr.body}, col=(0, 0, 0))


def tail(cr, length, spread, kind='forked', bend=0.0, fork=None, inset=1):
    """caudal fin left of the body. spread: half height at the tips. kind: forked (notch ~0.5 of length), emarginate (~0.2),
    truncate, rounded (convex), lyre (long thin lobes), pointed. bend: frame swing of the far edge (px)."""
    x0 = cr.x0 + inset; t, b = cr.prof[cr.x0]; yc = (t + b) / 2.0; hp = max(1.0, (b - t) / 2.0 - 0.5)
    xe = x0 - length
    if kind == 'rounded':
        pts = [(x0, yc - hp)]
        for k in range(15):
            ang = math.pi / 2 - math.pi * k / 14
            pts.append((x0 - length * (0.55 + 0.45 * math.cos(ang)), yc - spread * math.sin(ang) + bend * math.cos(ang)))
        pts.append((x0, yc + hp))
    else:
        nd = {'forked': 0.5, 'emarginate': 0.18, 'truncate': 0.0, 'lyre': 0.62, 'pointed': -0.25}[kind] if fork is None else fork
        pts = [(x0, yc - hp), (xe, yc - spread + bend), (xe + length * nd, yc + bend * 0.6), (xe, yc + spread + bend), (x0, yc + hp)]
        if kind == 'truncate':
            pts = [(x0, yc - hp), (xe + 1, yc - spread + bend), (xe, yc + bend * 0.5), (xe + 1, yc + spread + bend), (x0, yc + hp)]
    px = _raster(cr.w, cr.h, pts)
    return dict(px={p: 1.0 for p in px if p not in cr.body}, col=(0, 0, 0), ray_axis='row', shear=(x0, length, bend))


def spiny(cr, u0, u1, h, every=2, valley=0.62, lean=0.35, kind='rounded'):
    """spiny dorsal (perch, sunfish, pf ram): one membrane whose free edge is a row of spine tips - each spine a point,
    the membrane dips to `valley` x height between them."""
    a, b = at(cr, u0), at(cr, u1)
    base, tips = [], []
    xs = list(range(a, b + 1))
    for i, x in enumerate(xs):
        t = i / max(1, len(xs) - 1)
        yb = cr.prof[x][0] + 1
        hh = h * _profile(kind, t) * (1.0 if (b - x) % every == 0 else valley)
        base.append((x, yb)); tips.append((x - lean * hh, yb - hh))
    px = _raster(cr.w, cr.h, base + tips[::-1])
    return dict(px={p: 1.0 for p in px if p not in cr.body}, col=(0, 0, 0))


def blade(cr, u, length, width=2, angle=55, up=False, flut=0.0):
    """narrow pointed fin (pelvic / pectoral of slim fish, bw diamond tetra / congo): base `width` px on the body edge,
    tip `length` px away, swept back by `angle` degrees from the vertical."""
    x = at(cr, u); yb = cr.prof[x][0] + 1 if up else cr.prof[x][1] - 1
    d = -1 if up else 1
    a = math.radians(angle + flut * 6)
    tip = (x - math.sin(a) * length, yb + d * math.cos(a) * length)
    poly = [(x + width * 0.5, yb), (x - width * 0.5 - 0.5, yb), tip]
    px = _raster(cr.w, cr.h, poly)
    return dict(px={p: 1.0 for p in px if p not in cr.body}, col=(0, 0, 0))


def filament(fin, start, end):
    """a 1 px trailing ray (bw eartheater / festivum pelvic, pf gourami, congo tail centre) added to a fin: pixels get 'fil'"""
    (x0, y0), (x1, y1) = start, end
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    fin.setdefault('fil', set())
    for i in range(n):
        p = (int(round(x0 + (x1 - x0) * i / max(1, n - 1))), int(round(y0 + (y1 - y0) * i / max(1, n - 1))))
        fin['px'][p] = 1.0; fin['fil'].add(p)
    return fin
