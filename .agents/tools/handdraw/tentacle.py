"""tentacle.py - soft-bodied animals: octopus, dumbo octopus, squid / cuttlefish arms (Khoi 27 Nov 2026: the deep-sea octopus read
wrong because hand-placed lines gave stick arms and a ball mantle - there was no module for soft bodies).

Rendered like the approved uc common octopus: every material has a 4-step ramp lit from the top-left plus a darker OUTLINE in its
own hue; arms are smooth curves (Catmull-Rom through a few control points), 2-3 px thick at the root tapering to 1 px, with a
lighter TOP edge, a darker UNDERSIDE carrying pale SUCKER specks, and tips that CURL (a shrinking spiral); a membrane WEB can join
arm roots; parts drawn later sit in front and cast a 1 px shadow line on what they cover, so overlapping arms stay readable.
Animation keeps the A-B-A-C cycle (frame 2 = frame 0): arm control points sway perpendicular to the arm, more toward the tip
(`sway`), the mantle never moves (body rule).

    S = Soft(W, H, mats)                        mats: name -> (L, Ch, h) base colour
    S.blob('mantle', cx, cy, rx, ry, rot=-15, warts=5)
    S.web('web', [(13, 16), (27, 16), (29, 20), (12, 20)])
    S.arm('arm', [(15, 18), (11, 23), (5, 25)], w0=3, w1=1, curl=(1, 1.1))   curl = (side: +1 up / -1 down, turns)
    S.eye(23, 13)
    im = S.render()
"""
import math
from PIL import Image
from volume import C
from pfdraw import EYE_W, EYE_K

RAMP = (9, 3, -4, -11)                       # light .. shade, L offsets from the base
OUT_L, OUT_CH = -26, 4                        # the outline: much darker, a little more chroma, same hue


def _cr(pts, step=0.2):
    """Catmull-Rom centreline through the control points, ~step px apart"""
    if len(pts) < 2: return list(pts)
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(2, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(tuple(pts[-1])); return out


def sway(pts, f, amp, phase=1):
    """A-B-A-C: control point k moves perpendicular to the arm by amp * k/n, + in frame 1, - in frame 3 (phase -1 reverses)"""
    s = [0, 1, 0, -1][f] * phase * amp; n = len(pts) - 1; out = []
    for k, (x, y) in enumerate(pts):
        a, b = pts[max(0, k - 1)], pts[min(n, k + 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L
        out.append((x + nx * s * k / max(1, n), y + ny * s * k / max(1, n)))
    return out


# coiled arm tips (pattern x = forward along the arm, y = -up toward the side it rolls to), drawn as pixel art: the arm runs on,
# turns up, over and back, and rolls inward - a watch-spring curl that reads at 1 px
COILS = {'big': [(1, 0), (2, 0), (3, 0), (4, -1), (4, -2), (4, -3), (3, -4), (2, -4), (1, -4), (0, -3), (0, -2), (1, -1), (2, -1),
                 (2, -2)],
         'small': [(1, 0), (2, 0), (3, -1), (3, -2), (2, -3), (1, -3), (0, -2), (1, -1)]}


def house_body(W, H, pts, mat, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44, marks=None, eye=None):
    """a soft body (mantle + head + arm crown) traced as ONE closed curve, then rendered exactly like the game's creatures: a
    pfdraw Creature with the column profile of the shape, house row volume (volume.Vol: the base tone is the lightest broad
    region, the belly darkens step by step), the house outline (finish) and the house eye.  marks(cr, V) adds warts etc."""
    from pfdraw import Creature
    from volume import Vol, finish
    S = Soft(W, H, {'b': mat}); S.shape('b', pts)
    cols = {}
    for (x, y) in S.px: cols.setdefault(x, []).append(y)
    cr = Creature(W, H); cr.prof = {x: (min(v), max(v)) for x, v in sorted(cols.items())}
    cr.x0, cr.x1 = min(cols), max(cols)
    V = Vol(cr, top=top, belly=belly, frac=frac, tail_steps=0)
    V.fill(lambda x, y, u, v: mat)
    if marks: marks(cr, V)
    V.apply(); finish(cr)
    if eye: cr.eye = eye
    return cr


class Soft:
    def __init__(self, W, H, mats, ramp=None, out_l=None):
        self.W, self.H, self.mats = W, H, mats
        self.ramp = ramp or RAMP; self.out_l = OUT_L if out_l is None else out_l
        self.px = {}                          # (x, y) -> (mat, tone 0..3, part, flag)
        self.part = 0; self.extra = []

    def _put(self, x, y, mat, tone, flag=''):
        if 0 <= x < self.W and 0 <= y < self.H: self.px[(x, y)] = (mat, tone, self.part, flag)

    def blob(self, mat, cx, cy, rx, ry, rot=0.0, warts=0, lim=0.94):
        """a lit ellipse (mantle, head): tone from a top-left light; warts: a pale speck every `warts` px (0 = smooth)"""
        self.part += 1; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        for y in range(self.H):
            for x in range(self.W):
                X, Y = x + 0.5 - cx, y + 0.5 - cy; u, v = (X * c + Y * s) / rx, (-X * s + Y * c) / ry
                d = u * u + v * v
                if d > lim: continue
                lit = (-X / rx * 0.55 - Y / ry * 0.85) * 0.9 + (0.15 if d < 0.35 else 0)
                tone = 0 if lit > 0.42 else (1 if lit > 0.0 else (2 if lit > -0.45 else 3))
                wart = warts and (x + 2 * y) % warts == 0 and d < 0.8
                self._put(x, y, mat, max(0, tone - 1) if wart else tone, 'w' if wart else '')

    def shape(self, mat, pts, warts=0, wart_from=None):
        """ONE closed body (mantle running into the head, Khoi 27 Nov: two blobs read as two heads): a smooth closed curve through
        the points, filled and lit from the top-left over its own box; warts only on x < wart_from (the mantle, not the head)"""
        self.part += 1
        poly = _cr(list(pts) + list(pts[:3]), step=0.25)
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2; rx, ry = (max(xs) - min(xs)) / 2, (max(ys) - min(ys)) / 2
        for y in range(int(min(ys)), int(max(ys)) + 1):
            for x in range(int(min(xs)), int(max(xs)) + 1):
                if not _inside(x + 0.5, y + 0.5, poly): continue
                X, Y = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
                lit = (-X * 0.55 - Y * 0.85) * 0.9 + (0.15 if X * X + Y * Y < 0.35 else 0)
                tone = 0 if lit > 0.42 else (1 if lit > 0.0 else (2 if lit > -0.45 else 3))
                wart = warts and (wart_from is None or x < wart_from) and (x + 2 * y) % warts == 0 and X * X + Y * Y < 0.7
                self._put(x, y, mat, max(0, tone - 1) if wart else tone, 'w' if wart else '')

    def web(self, mat, poly, tone=2):
        """a membrane polygon (the web between arm roots)"""
        self.part += 1
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            for x in range(int(min(xs)), int(max(xs)) + 1):
                if _inside(x + 0.5, y + 0.5, poly): self._put(x, y, mat, tone if (x + y) % 5 else tone - 1)

    def arm(self, mat, pts, w0=3.0, w1=1.6, curl=None, suckers='sucker'):
        """an arm: a smooth tapering TUBE along a Catmull-Rom curve (w0 at the root .. w1 where the coil starts), shaded by side - a
        lit top edge, the base tone, a darker underside with sucker specks every 2 px - then the tip rolled into a tight COIL drawn as
        a clean 1 px pixel spiral (curl = (direction +1 / -1 on screen, start radius, turns)), the coiled tips of deep-sea octopods.
        Khoi 27 Nov: arms must read as soft tubes, not sticks or stamped lumps."""
        self.part += 1
        cl = _cr(pts, step=0.2); n = len(cl); best = {}; arc = 0.0
        for i, (x, y) in enumerate(cl):
            if i: arc += math.hypot(x - cl[i - 1][0], y - cl[i - 1][1])
            t = i / max(1, n - 1); w = w0 + (w1 - w0) * t ** 1.3
            a, b = cl[max(0, i - 2)], cl[min(n - 1, i + 2)]
            tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
            nx, ny = -ty / L, tx / L
            if ny > 0 or (abs(ny) < 0.2 and nx > 0): nx, ny = -nx, -ny               # the normal toward the light = the top side
            r = w / 2
            for yy in range(int(y - r - 1), int(y + r + 2)):
                for xx in range(int(x - r - 1), int(x + r + 2)):
                    dx, dy = xx + 0.5 - x, yy + 0.5 - y
                    if dx * dx + dy * dy > r * r + 0.15: continue
                    side = (dx * nx + dy * ny) / max(0.5, r)
                    if (xx, yy) not in best or abs(side) < abs(best[(xx, yy)][0]): best[(xx, yy)] = (side, arc, w)
        for (x, y), (side, arc, w) in best.items():
            tone = 0 if (side > 0.45 and w >= 2.4) else (1 if side > -0.3 else 2)
            flag = 's' if (suckers and tone == 2 and w >= 2.0 and int(arc) % 2 == 0) else ''
            self._put(x, y, mat, tone, flag)
        if curl:                                                                      # the coil, a hand-made pixel spiral
            size, U = curl
            (ax, ay), (bx, by) = cl[-5] if n > 5 else cl[0], cl[-1]
            fx_, fy_ = bx - ax, by - ay
            F = (1 if fx_ > 0 else -1, 0) if abs(fx_) >= abs(fy_) else (0, 1 if fy_ > 0 else -1)
            ex, ey = int(math.floor(bx)), int(math.floor(by))
            for k, (qx, qy) in enumerate(COILS[size]):
                wx = ex + qx * F[0] + (-qy) * U[0]; wy = ey + qx * F[1] + (-qy) * U[1]
                if (wx, wy) in best: continue
                outer = k < len(COILS[size]) * 0.55
                self._put(wx, wy, mat, 1 if (outer and qy <= -2) or not outer else 2)

    def eye(self, x, y, iris=(74, 30, 80), right=True, big=False, ring=None):
        """the house eye: a pale iris pixel and the pupil beside it; big=True: the deep-sea octopod eye - a 2x2 black pupil with a
        glint and a pale rim on the body (ring = (L, Ch, h))"""
        if not big:
            self.extra += [(x, y, C(*iris)), (x + (1 if right else -1), y, EYE_K)]; return
        if ring: self.extra += [(x - 1, y, C(*ring)), (x - 1, y + 1, C(*ring)), (x, y - 1, C(*ring)), (x + 1, y - 1, C(*ring))]
        self.extra += [(x, y, EYE_K), (x + 1, y, EYE_K), (x, y + 1, EYE_K), (x + 1, y + 1, EYE_K), (x + 1, y, EYE_W)]

    def warts(self, mat, n, seed=1, region=None, col=None):
        """scattered pale warts (seeded, irregular - a grid reads as a pattern): n specks inside the part painted with `mat`"""
        import random
        rnd = random.Random(seed)
        cand = [(x, y) for (x, y), v in self.px.items() if v[0] == mat and (region is None or region(x, y))
                and all((x + a, y + b) in self.px and self.px[(x + a, y + b)][0] == mat for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        rnd.shuffle(cand); used = set()
        for (x, y) in cand:
            if len(used) >= n: break
            if any((x + a, y + b) in used for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2)): continue
            used.add((x, y)); m, t, p, f = self.px[(x, y)]; self.px[(x, y)] = (m, t, p, 'W')

    def render(self, sucker=(80, 14, 60), attach=()):
        """attach: pixels of a body drawn separately (house_body) - an arm touching them is joined, no outline at the join"""
        im = Image.new('RGBA', (self.W, self.H), (0, 0, 0, 0)); P = im.load(); px = dict(self.px)
        for q in attach: px.setdefault(q, ('__body__', 1, 0, ''))
        for (x, y), (mat, tone, part, flag) in px.items():
            if mat == '__body__': continue
            L, Ch, h = self.mats[mat]
            if mat == 'sucker': L, Ch, h = self.mats[mat]
            below = px.get((x, y + 1)); right = px.get((x + 1, y)); above = px.get((x, y - 1)); left = px.get((x - 1, y))
            out_edge = below is None or right is None or left is None or above is None              # the house outline, all round
            shadow = any(q is not None and q[2] > part and q[0] not in ('web', '__body__') for q in (above, left, right))   # a part in front
            if out_edge: col = C(max(6, L + self.out_l), Ch + OUT_CH, h)
            elif shadow and mat != 'web': col = C(L + self.ramp[3] - 4, Ch, h)                    # a part in front: one shade, no outline
            elif flag == 's': col = C(*self.mats['sucker']) if 'sucker' in self.mats else C(*sucker)
            elif flag == 'W': col = C(min(94, L + self.ramp[0] + 8), max(0, Ch - 6), h)                # a pale wart
            else: col = C(L + self.ramp[max(0, min(3, tone))], Ch, h)
            P[x, y] = tuple(int(v) for v in col[:3]) + (255,)
        for (x, y, c) in self.extra:
            if 0 <= x < self.W and 0 <= y < self.H: P[x, y] = tuple(int(v) for v in c[:3]) + (255,)
        return im


def _inside(x, y, poly):
    c = False; n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-9) + x1: c = not c
    return c
