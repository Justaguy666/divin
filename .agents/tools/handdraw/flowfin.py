"""Flowing fins (Khoi 28 Nov 2026: butterfly koi and fancy goldfish - the straight finpoly triangles cannot make them).
Long fins are RIBBONS: a curved spine from the root with a width along it, so they sweep back, droop under their own weight and
end in rounded / frilled tips; the free part waves (a travelling bend that grows toward the tip, A-B-A-C so frame 2 = frame 0).
Colour, rays, rim and alpha still come from pal.fins_v2 through each fin's 'fx' (a contrasting rim = the reference look of the
pf betta / bw altum fins).  All functions return finpoly-style dicts {'px': {(x, y): 1.0}, 'col': ...}.
  veil_tail(cr, f, length, spread, ...)   side-view fancy tail: one or two broad lobes hanging from the peduncle
  sail(cr, f, u0, u1, h, trail, ...)      tall dorsal / anal whose free edge sweeps back past its base into a trailing pennant
  paddle(cr, f, u, v, length, width, ...) long pectoral / pelvic hanging and trailing from a point on the flank"""
import math
from PIL import Image, ImageDraw
from shapes import at
from sp_a import BEND, FL


def _px(cr, polys):
    m = Image.new('L', (cr.w, cr.h), 0); d = ImageDraw.Draw(m)
    for poly in polys:
        if len(poly) >= 3: d.polygon([(round(x), round(y)) for x, y in poly], fill=255, outline=255)
    p = m.load()
    return {(x, y): 1.0 for y in range(cr.h) for x in range(cr.w) if p[x, y] and (x, y) not in cr.body}


def _ribbon(spine, widths, frill=0.0, phase=0.0):
    """polygon around a spine (list of (x, y)) with half-widths; frill > 0 scallops the edge"""
    L, R = [], []
    n = len(spine)
    for i, (x, y) in enumerate(spine):
        a = spine[min(n - 1, i + 1)]; b = spine[max(0, i - 1)]
        dx, dy = a[0] - b[0], a[1] - b[1]; dn = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / dn, dx / dn
        t = i / max(1, n - 1)
        w = widths[i] * (1.0 + frill * t * math.sin(9 * t + phase))
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    return L + R[::-1]


def _curve(p0, p1, c, n=18):
    """quadratic bezier p0 -> p1 through control c"""
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1])
            for t in (k / (n - 1) for k in range(n))]


def veil_tail(cr, f, length, spread, lobes=2, droop=2.0, width=None, frill=0.0, beat=1.0, tip='round'):
    """fancy tail from the peduncle: lobes=1 one broad fan; 2 = an upper and a lower lobe (twin tail seen from the side), the lower
    longer and hanging lower; spread: how far the lobe tips open from the axis; droop: px the tips sag; width: lobe half-width"""
    x0 = cr.x0 + 1; t, b = cr.prof[cr.x0]; yc = (t + b) / 2.0; hp = max(1.0, (b - t) / 2.0 - 0.5)
    w = width or max(2.0, spread * 0.55)
    sw = BEND[f] * beat
    polys = []
    specs = [(-1, 0.92, 0.0), (1, 1.0, 0.6)] if lobes == 2 else [(0, 1.0, 0.0)]
    for side, lk, extra in specs:
        L = length * lk
        tip = (x0 - L, yc + side * spread + droop * (1 + extra) + sw)
        ctrl = (x0 - L * 0.45, yc + side * spread * 0.55 + sw * 0.3)
        sp = _curve((x0, yc + side * hp * 0.4), tip, ctrl)
        n = len(sp)
        ws = []
        for i in range(n):
            tt = i / (n - 1)
            if tip == 'point':                                                         # trailing streamer: widest early, a long point
                wv = w * math.sin(math.pi * min(1.0, 0.1 + 0.9 * tt) ** 0.7) ** 1.3
            else:
                wv = w * math.sin(math.pi * min(1.0, 0.1 + 0.9 * tt)) ** 0.45        # broad, closing to a ROUNDED tip
            k = min(1.0, tt / 0.4); k = k * k * (3 - 2 * k)                            # the root is the peduncle: narrow, then fans out
            ws.append(hp * 0.45 + (wv - hp * 0.45) * k)
        polys.append(_ribbon(sp, ws, frill, FL[f] * 0.8))
    if lobes == 2:                                                       # fill the fork near the root (the lobes share a base)
        polys.append([(x0, yc - hp * 0.8), (x0 - length * 0.3, yc - spread * 0.3 + sw * 0.2), (x0 - length * 0.3, yc + spread * 0.3 + sw * 0.2), (x0, yc + hp * 0.8)])
    return dict(px=_px(cr, polys), col=(0, 0, 0))


def sail(cr, f, u0, u1, h, trail=0, up=True, peak=0.25, droop=0.0, frill=0.0):
    """dorsal (up) / anal (down) on the body edge from u0 (rear) to u1 (front): the free edge rises to h near the front
    (peak: where along the edge, 0 front .. 1 rear) and runs back past u0 into a pennant `trail` px long that sags by droop"""
    a, b = at(cr, u0), at(cr, u1)
    d = -1 if up else 1
    yb = lambda x: (cr.prof[min(max(x, cr.x0), cr.x1)][0] + 1) if up else (cr.prof[min(max(x, cr.x0), cr.x1)][1] - 1)
    wave = FL[f]
    edge = []
    n = 24
    for i in range(n + 1):
        t = i / n                                                        # 0 = front, 1 = pennant tip
        x = b - (b - a + trail) * t
        hh = h * (math.sin(math.pi * min(1.0, t / (2 * peak))) if t < peak else 1.0 - (1.0 - 0.45) * ((t - peak) / (1 - peak)) ** 1.2)
        yy = yb(int(round(min(max(x, a), b)))) + d * hh - d * droop * max(0.0, t - 0.6) / 0.4 + wave * 0.9 * t * t
        hh2 = hh * (1.0 + frill * t * math.sin(10 * t + wave))
        edge.append((x, yb(int(round(min(max(x, a), b)))) + d * hh2 - d * droop * max(0.0, t - 0.6) / 0.4 + wave * 0.9 * t * t))
    base = [(x, yb(x)) for x in range(a - 1, b + 1)]
    poly = base + edge[::-1] if False else [(b, yb(b))] + edge + [(a, yb(a))] + base[::-1]
    return dict(px=_px(cr, [poly]), col=(0, 0, 0))


def paddle(cr, f, u, v, length, width, angle=35, droop=0.35, frill=0.0):
    """long pectoral / pelvic: from the point at (u, v) on the flank, back and down at `angle` deg below the horizontal, bending
    further down toward the tip (droop); widest at 0.6 of its length, a rounded tip"""
    x = at(cr, u); tb = cr.prof[x]; y = tb[0] + (tb[1] - tb[0]) * v
    a = math.radians(angle); wave = FL[f]
    tip = (x - math.cos(a) * length, y + math.sin(a) * length + droop * length * 0.4 + wave)
    ctrl = (x - math.cos(a) * length * 0.55, y + math.sin(a) * length * 0.45)
    sp = _curve((x, y), tip, ctrl, 14)
    ws = [max(0.6, width * math.sin(math.pi * min(1.0, 0.1 + 0.9 * i / 13 * 0.85)) ** 0.8) for i in range(14)]
    return dict(px=_px(cr, [_ribbon(sp, ws, frill, wave)]), col=(0, 0, 0))
