"""Salamander builder (Khoi 25 Nov 2026: the first salamanders, built with the fish silhouette tools, read as logs on the river bed -
no suppleness).  A salamander is drawn along a curved SPINE, not as a fish profile:
- the spine is a smooth curve from the tail tip to the snout (monotone cubic through control points), so the back can arch, the
  head lift and the tail sweep up and down again in an S - the curve, not a straight bar, is what reads as a supple animal;
- the body is swept along the spine with its own half-thickness above / below (a neck narrower than the head, the trunk swelling
  between the legs, a tail tapering to a fine point), so every band, spot, fold and groove follows the curve (s = 0 tail tip ..
  1 snout, v = 0 top edge .. 1 bottom edge);
- shading as volume.py (the base tone is the lightest broad region, one darker row under the back line, the belly darkening in a
  few steps, the first one mixed in 2 px clusters), outline = darker shade of the body next to it;
- legs are jointed limbs (upper limb, elbow / knee, lower limb, a flat foot, splayed 1 px toes with pale tips); the FAR pair is
  drawn darker behind the body, the near pair over the lower flank, so the animal stands in depth;
- motion: the legs step in diagonal pairs and the tail sways with the step (the spine control points move), idle breathes.
Species code: remake_v3_fs6b.py."""
import math
from shapes import _pchip
from volume import C
from pfdraw import darken_lab, to_lab, from_lab, mix


class Spine:
    def __init__(self, pts, widths):
        self.pts = pts
        d = [0.0]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]): d.append(d[-1] + math.hypot(x1 - x0, y1 - y0))
        self.u = [v / d[-1] for v in d]; self.length = d[-1]
        self.ws, self.wt, self.wb = zip(*widths)

    def at(self, s):
        x = _pchip(self.u, [p[0] for p in self.pts], s); y = _pchip(self.u, [p[1] for p in self.pts], s)
        e = 0.002; x2 = _pchip(self.u, [p[0] for p in self.pts], min(1, s + e)); y2 = _pchip(self.u, [p[1] for p in self.pts], min(1, s + e))
        x1 = _pchip(self.u, [p[0] for p in self.pts], max(0, s - e)); y1 = _pchip(self.u, [p[1] for p in self.pts], max(0, s - e))
        tx, ty = x2 - x1, y2 - y1; n = math.hypot(tx, ty) or 1
        return x, y, ty / n, -tx / n                                           # centre, normal pointing UP (for a rightward spine)

    def half(self, s):
        return _pchip(self.ws, self.wt, s), _pchip(self.ws, self.wb, s)

    def point(self, s, v):
        """pixel position at (s, v): v 0 top edge .. 0.5 spine .. 1 bottom edge"""
        x, y, nx, ny = self.at(s); top, bot = self.half(s)
        d = (0.5 - v) * 2 * top if v <= 0.5 else -(v - 0.5) * 2 * bot
        return int(round(x + nx * d)), int(round(y + ny * d))


def sweep(sp, W, H):
    """mask {pixel: (s, v)} of the body swept along the spine, cleaned to a pixel-art staircase (no 1 px spurs or notches)"""
    m = {}
    N = int(sp.length * 6) + 40
    for i in range(N + 1):
        s = i / N; x, y, nx, ny = sp.at(s); top, bot = sp.half(s)
        d = -bot
        while d <= top:
            px, py = int(round(x + nx * d)), int(round(y + ny * d))
            if 0 <= px < W and 0 <= py < H:
                v = 0.5 - 0.5 * d / top if d >= 0 else 0.5 + 0.5 * (-d) / bot
                if (px, py) not in m or abs(m[(px, py)][1] - 0.5) > abs(v - 0.5): m[(px, py)] = (s, v)
            d += 0.2
    nb = lambda p: [(p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)]
    for _ in range(2):
        for p in [p for p in m if sum(q in m for q in nb(p)) <= 1]: del m[p]
        add = {}
        for x in range(W):
            for y in range(H):
                p = (x, y)
                if p in m: continue
                ins = [m[q] for q in nb(p) if q in m]
                if len(ins) >= 3: add[p] = (sum(a for a, b in ins) / len(ins), sum(b for a, b in ins) / len(ins))
        m.update(add)
    return m


def paint(m, mat, marks=None, fixed=None, step=6.5):
    """volume shading on the swept mask, then the per-pixel outline.  mat(s, v, x, y) -> LCh; marks {p: dk steps};
    fixed {p: rgb}"""
    marks = marks or {}; fixed = fixed or {}
    col = {}
    for (x, y), (s, v) in m.items():
        if (x, y) in fixed: col[(x, y)] = fixed[(x, y)]; continue
        L, Ch, h = mat(s, v, x, y)
        k = 0
        if (x, y - 1) in m and (x, y - 2) not in m: k = -1                    # the row under the back line
        if v > 0.6: k = min(k, -1)                                              # clean bands along the spine: smooth skin,
        if v > 0.76: k = -2                                                     # no checker mixing (it read as noise on a
        if v > 0.9: k = -3                                                      # curved body)
        k += marks.get((x, y), 0)
        Lf = L + k * step
        if k < 0: h = h - 2 * -k; Ch *= max(0.7, 1 - 0.04 * -k)
        col[(x, y)] = C(max(8, min(94, Lf)), Ch, h)
    out = {}
    for (x, y), c in col.items():
        nb = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        outside = [q for q in nb if q not in m]
        if not outside: continue
        dx = sum(x - q[0] for q in outside); dy = sum(y - q[1] for q in outside)
        dx = (dx > 0) - (dx < 0); dy = (dy > 0) - (dy < 0)
        src = col.get((x + dx, y + dy)) or c
        if (x, y - 1) not in m and (x, y + 1) in m: dl, ck = 30, 1.0
        elif (x, y + 1) not in m: dl, ck = 16, 0.8
        else: dl, ck = 24, 0.9
        out[(x, y)] = darken_lab(src, dl, ck)
    col.update(out)
    return col


def _line(p0, p1):
    (x0, y0), (x1, y1) = p0, p1
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    return [(int(round(x0 + (x1 - x0) * i / n)), int(round(y0 + (y1 - y0) * i / n))) for i in range(n + 1)]


def limb(joints, toes, light, dark, line_c, toe_c):
    """jointed leg: joints = [shoulder, elbow, wrist] (pixel coords), 2 px thick (the front / lit edge `light`, the rear edge
    `dark`), a dark crease pixel at the elbow; the foot = `toes` floor pixels in order from the wrist outward: pale toe tips
    separated by dark webs ('T' / 'D' read from the string), so the foot is a short splayed hand, not a bar"""
    px = {}
    for a, b in zip(joints, joints[1:]):
        steep = abs(b[1] - a[1]) >= abs(b[0] - a[0])
        for (x, y) in _line(a, b):
            if steep: px[(x, y)] = light; px.setdefault((x - 1, y), dark)
            else: px[(x, y - 1)] = light; px.setdefault((x, y), dark)
    ex, ey = joints[1]; px[(ex - 1, ey)] = line_c
    for (x, y, kind) in toes: px[(x, y)] = toe_c if kind == 'T' else dark
    return px

def compose(W, H, layers):
    """layers: list of {pixel: rgb or rgba}, drawn in order"""
    from PIL import Image
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); p = im.load()
    for lay in layers:
        for (x, y), c in lay.items():
            if 0 <= x < W and 0 <= y < H:
                c = tuple(int(v) for v in c)
                if len(c) == 4 and c[3] < 255 and p[x, y][3]:
                    a = c[3] / 255; b = p[x, y]
                    p[x, y] = tuple(int(b[i] * (1 - a) + c[i] * a) for i in range(3)) + (255,)
                else: p[x, y] = c[:3] + ((c[3],) if len(c) == 4 else (255,))
    return im
