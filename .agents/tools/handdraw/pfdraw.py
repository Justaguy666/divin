"""Hand-drawing helpers in the pf/bw/ac way.

A creature = body (column profile, zone colours, light from above) + hand-placed marks with a soft halo
+ per-pixel body-tinted outline (lit top edge, soft seam at fins) + translucent fins drawn outside the body
+ 2-px eye (highlight above pupil). Body is identical in every frame; only fins / barbels move.
"""
from PIL import Image
import math

def hx(s):
    s = s.lstrip('#'); return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))

def mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

def mul(c, k):
    return tuple(max(0, min(255, int(round(v * k)))) for v in c)

def lum(c):
    return (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]) / 255

SHADOW = hx('123a44')     # deep spring aquamarine (cs shadow tint)
HILITE = hx('fff4d4')     # warm sun catchlight
EYE_W = hx('f2f0e6'); EYE_K = hx('100c0a')


def _lin(v):
    v = v / 255.0
    return ((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92


def _gam(v):
    v = 1.055 * v ** (1 / 2.4) - 0.055 if v > 0.0031308 else 12.92 * v
    return max(0, min(255, int(round(v * 255))))


def to_lab(c):
    r, g, b = (_lin(v) for v in c)
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.9505
    Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.089
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(X), f(Y), f(Z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def from_lab(L, a, b):
    fy = (L + 16) / 116; fx = fy + a / 500; fz = fy - b / 200
    g = lambda t: t ** 3 if t ** 3 > 0.008856 else (t - 16 / 116) / 7.787
    X, Y, Z = g(fx) * 0.9505, g(fy), g(fz) * 1.089
    r = 3.2406 * X - 1.5372 * Y - 0.4986 * Z
    gg = -0.9689 * X + 1.8758 * Y + 0.0415 * Z
    bb = 0.0557 * X - 0.2040 * Y + 1.0570 * Z
    return tuple(_gam(max(0.0, min(1.0, v))) for v in (r, gg, bb))


def darken_lab(c, dl, ck):
    L, a, b = to_lab(c)
    L2 = max(7.0, L - dl)
    k = ck * (0.75 + 0.25 * min(1.0, L2 / 25))   # very dark outlines lose a little chroma, never turn black
    return from_lab(L2, a * k, b * k)


def interp(points):
    """[(x, top, bot), ...] -> {x: (top, bot)} with linear interpolation."""
    out = {}
    for (x0, t0, b0), (x1, t1, b1) in zip(points, points[1:]):
        for x in range(x0, x1 + 1):
            k = 0 if x1 == x0 else (x - x0) / (x1 - x0)
            out[x] = (int(round(t0 + (t1 - t0) * k)), int(round(b0 + (b1 - b0) * k)))
    return out


import os as _os
SMOOTH_STEPS = int(_os.environ.get('PFD_STEPS', '9'))
SNOUT = int(_os.environ.get('PFD_SNOUT', '0'))
MONO = int(_os.environ.get('PFD_MONO', '0'))
SMOOTH_ALL = _os.environ.get('PFD_SMOOTH') == '1'
# retro-fit profile (cs / fs): the back keeps its colour longer and the light curve is a bit stronger than the ms default
SMOOTH_HOLD = (0.28, 0.12)
SMOOTH_LIGHT = [(0, 0.86), (0.1, 0.98), (0.32, 1.08), (0.56, 0.97), (0.8, 0.85), (0.94, 0.74)]


class Creature:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.body = {}          # (x,y) -> rgb
        self.prof = {}
        self.marks = {}         # (x,y) -> rgb (painted over shading)
        self.nohalo = set()
        self.eye = None
        self.extra = []         # (x,y,rgba) solid details drawn after outline (barbels etc.)
        self.ol_top, self.ol_bottom, self.ol_side, self.ol_seam = 30, 33, 32, 24

    # ---------- body ----------
    def shape(self, points):
        self.prof = interp(points)
        xs = sorted(self.prof); self.x0, self.x1 = xs[0], xs[-1]
        if SNOUT: self._taper_snout()

    def _taper_snout(self):
        """the head must not end in a vertical wall: the last columns narrow to a small tip (lower-jaw side a little lower) so the mouth reads"""
        L = self.x1 - self.x0
        K = max(5, min(9, int(round(0.2 * L))))
        xs0 = self.x1 - K
        hmax = max(b - t for x, (t, b) in self.prof.items() if xs0 - 4 <= x <= xs0)
        for x in range(xs0 + 1, self.x1 + 1):
            if x not in self.prof: continue
            t, b = self.prof[x]; h = b - t
            u = (x - xs0) / K
            tgt = max(3, int(round(hmax * (1 - 0.82 * u ** 1.3))))
            if h > tgt:
                c = (t + b) / 2 + 1.2 * u ** 2
                nt = int(round(c - tgt / 2)); nb = nt + tgt
                self.prof[x] = (max(t, nt), min(b, nb))

    def inside(self, x, y):
        p = self.prof.get(x)
        return p is not None and p[0] <= y <= p[1]

    def shade(self, zones, light=None, ends=0.9, belly_rim=0.84):
        if MONO: return self.shade_mono(zones, steps=SMOOTH_STEPS, ends=ends, belly_rim=belly_rim)
        if SMOOTH_ALL: return self.shade_smooth(zones, light=SMOOTH_LIGHT, hold=SMOOTH_HOLD)
        """zones: list of (v_start, rgb) top->bottom; light: list of (v_start, k)."""
        light = light or [(0, 0.9), (0.1, 1.04), (0.22, 1.1), (0.5, 1.0), (0.64, 0.9), (0.78, 0.8), (0.9, 0.7)]
        span = self.x1 - self.x0
        for x, (t, b) in self.prof.items():
            u = (x - self.x0) / max(1, span)
            def zi(yy):
                vv = (yy - t) / max(1, b - t); z = 0
                for i, (vs, _) in enumerate(zones):
                    if vv >= vs: z = i
                return z
            for y in range(t, b + 1):
                v = (y - t) / max(1, b - t)
                z = zi(y); c = zones[z][1]
                if y > t and zi(y - 1) != z and b - t >= 4:   # one intermediate tone at each zone join
                    c = mix(zones[zi(y - 1)][1], c, 0.5)
                k = 1.0
                for vs, kk in light:
                    if v >= vs: k = kk
                if y == b - 1 and b - t > 3: k *= belly_rim / 1.0
                if u < 0.07 or u > 0.94: k *= ends
                c = mul(c, k); g = sum(c) / 3
                self.body[(x, y)] = tuple(max(0, min(255, int(round(g + (v - g) * 1.12)))) for v in c)


    def shade_mono(self, zones, steps=9, ends=0.92, belly_rim=0.9, base_v=0.36, belly_tint=None):
        """bw / ac / pf way (measured): ONE body colour (the flank colour); light only changes the value: bright top, mid, then darker
        down to the belly, same hue. A strongly coloured belly zone (orange, red, pink) is kept as a tint on the lower third only."""
        zs = list(zones)
        def zc(v):
            c = zs[0][1]
            for vs, cc in zs:
                if v >= vs: c = cc
            return c
        if len(zs) == 1: bc = zs[0][1]
        elif len(zs) == 2: bc = mix(zs[0][1], zs[1][1], 0.5)
        else:
            bc = zc(0.42)
            if bc == zs[0][1]: bc = zs[1][1]
        base = to_lab(bc); base = (min(95, base[0] + 2),) + tuple(base[1:])
        last = to_lab(zs[-1][1]); ch_last = math.hypot(last[1], last[2]); ch_base = math.hypot(base[1], base[2])
        dh = abs((math.degrees(math.atan2(last[2], last[1])) - math.degrees(math.atan2(base[2], base[1])) + 180) % 360 - 180)
        tint = belly_tint if belly_tint is not None else (last if (ch_last > 38 and (ch_last > ch_base + 14 or dh > 40)) else None)
        ramp = [(0, 0.78), (0.07, 1.05), (0.16, 1.07), (0.58, 1.0), (0.7, 0.86), (0.82, 0.7), (0.94, 0.54)]
        def k_at(v):
            if v <= ramp[0][0]: return ramp[0][1]
            for (v0, k0), (v1, k1) in zip(ramp, ramp[1:]):
                if v <= v1: return k0 + (k1 - k0) * (v - v0) / (v1 - v0)
            return ramp[-1][1]
        span = self.x1 - self.x0
        for x, (t, b) in self.prof.items():
            u = (x - self.x0) / max(1, span)
            for y in range(t, b + 1):
                v = (y - t) / max(1, b - t)
                if steps: v = round(v * steps) / steps
                L, a2, b2 = base
                if tint is not None and v > 0.5:
                    w = min(0.85, (v - 0.5) / 0.3); L, a2, b2 = [base[i] + (tint[i] - base[i]) * w for i in range(3)]
                k = k_at(v)
                if y == b - 1 and b - t > 3: k *= belly_rim
                if u < 0.07 or u > 0.94: k *= ends
                c = from_lab(max(0, min(97, L * k)), a2, b2)
                self.body[(x, y)] = tuple(int(max(0, min(255, round(q)))) for q in c)

    def shade_smooth(self, zones, light=None, ends=0.92, belly_rim=0.9, steps=None, hold=(0.18, 0.25)):
        if steps is None: steps = SMOOTH_STEPS
        if MONO: return self.shade_mono(zones, steps=steps, ends=ends, belly_rim=belly_rim)
        """Continuous version of shade(): zones are colour keyframes (v, rgb) blended smoothly in Lab between them (no flat colour bands),
        light is a keyframe list (v, k) blended linearly. steps > 0 quantises v into that many rows of tone so big bodies keep a pixel-art ramp."""
        light = light or [(0, 0.88), (0.1, 1.0), (0.3, 1.1), (0.55, 1.0), (0.78, 0.88), (0.93, 0.78)]
        zones = list(zones)
        if 1 < len(zones) <= 4 and zones[0][0] == 0: zones.insert(1, (hold[0], mix(zones[0][1], zones[1][1], hold[1])))      # the back keeps its colour for a while
        labs = [(vs, to_lab(c)) for vs, c in zones]
        span = self.x1 - self.x0

        def at(keys, v, lerp):
            if v <= keys[0][0]: return keys[0][1]
            for (v0, c0), (v1, c1) in zip(keys, keys[1:]):
                if v <= v1:
                    k = (v - v0) / max(1e-6, v1 - v0); k = k * k * (3 - 2 * k)
                    return lerp(c0, c1, k)
            return keys[-1][1]
        for x, (t, b) in self.prof.items():
            u = (x - self.x0) / max(1, span)
            for y in range(t, b + 1):
                v = (y - t) / max(1, b - t)
                if steps: v = round(v * steps) / steps
                L, a2, b2 = at(labs, v, lambda p, q, k: tuple(p[i] + (q[i] - p[i]) * k for i in range(3)))
                k = at([(vs, kk) for vs, kk in light], v, lambda p, q, k: p + (q - p) * k)
                if y == b - 1 and b - t > 3: k *= belly_rim
                if u < 0.07 or u > 0.94: k *= ends
                c = from_lab(L, a2, b2); c = mul(c, k); g = sum(c) / 3
                self.body[(x, y)] = tuple(max(0, min(255, int(round(g + (v - g) * 1.12)))) for v in c)

    # ---------- marks ----------
    def mark(self, pts, col, keep_shade=True, halo=True):
        for (x, y) in pts:
            if (x, y) in self.body:
                c = col
                if keep_shade:
                    base = self.body[(x, y)]
                    # follow body lightness a little so marks sit in the volume
                    c = mul(col, 0.85 + 0.3 * lum(base))
                self.marks[(x, y)] = c
                if not halo: self.nohalo.add((x, y))

    def mark_rel(self, pts, dl, ck=1.0, hue_to=None, hue_w=0.0):
        """mark as a darker shade of the body colour under it (pf/bw: thin lines stay in the body hue, never black)."""
        for (x, y) in pts:
            if (x, y) in self.body:
                base = self.body[(x, y)]
                if hue_to is not None: base = mix(base, hue_to, hue_w)
                self.marks[(x, y)] = darken_lab(base, dl, ck)

    def rect_mark(self, x0, y0, x1, y1, col, **kw):
        self.mark([(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)], col, **kw)

    # ---------- fins ----------
    # fin = dict (x,y)->alpha-strength 0..1 (1 at base), colour, rim colour
    def render(self, fins, outline_k=0.4, top_k=0.48, seam_k=0.48, tint=0.14, halo=0.0, bottom_k=0.32):
        W, H = self.w, self.h
        if getattr(self, 'soft_fins', None) is not None: fins = soften_fins(self, fins, **self.soft_fins)
        if any('fx' in f for f in fins):
            from pal import fins_v2
            fins = fins_v2(self, fins)
        if getattr(self, 'step_fins', None) is not None:
            from pal import stepped_fins
            fins = stepped_fins(self, fins, **self.step_fins)
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        px = im.load()
        finpix = {}
        for f in fins:
            for (x, y), s in f['px'].items():
                if 0 <= x < W and 0 <= y < H and (x, y) not in self.body:
                    finpix[(x, y)] = (f, s)
        # fins first
        for (x, y), (f, s) in finpix.items():
            if 'pxc' in f:                                         # finkit fin: colour + alpha per pixel
                c, a = f['pxc'][(x, y)]
                px[x, y] = c + (a,)
                continue
            col = f['col']
            if f.get('rim') and s <= f.get('rim_s', 0.25): col = f['rim']
            if f.get('rays') and ((y if f.get('ray_axis') == 'row' else x) % f['rays'] == 0) and s > 0.2: col = mul(col, 0.9)
            col = mix(col, f.get('edge', col), 1 - s)
            a = int(f.get('a0', 238) * s + f.get('a1', 196) * (1 - s))
            px[x, y] = col + (a,)
        # light rim on the outer fin edge (pf: pale margin around every fin)
        for (x, y), (f, s_) in finpix.items():
            nb = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            if any(q not in finpix and q not in self.body for q in nb) and not f.get('rim') and not f.get('norim'):
                c = px[x, y]
                rc = mix(c[:3], (246, 248, 240), f.get('rimw', 0.5))
                px[x, y] = rc + (min(255, c[3] + 10),)
        # body + marks with halo
        col = dict(self.body)
        for p, c in self.marks.items(): col[p] = c
        if halo:
            for (x, y), c in list(self.marks.items()):
                if (x, y) in self.nohalo: continue
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    q = (x + dx, y + dy)
                    if q in self.body and q not in self.marks:
                        col[q] = mix(col[q], c, halo)
        # outline: the adjacent body colour, same hue, darker (pf/bw: dL -32; chroma kept on top, x0.6-0.9 below)
        out = {}
        for (x, y), c in col.items():
            nb = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            outside = [q for q in nb if q not in self.body]
            if not outside: continue
            # adjacent body colour = pixel 1-2 px inward, opposite to the open side
            dx = sum(x - q[0] for q in outside); dy = sum(y - q[1] for q in outside)
            dx = (dx > 0) - (dx < 0); dy = (dy > 0) - (dy < 0)
            src = col.get((x + 2 * dx, y + 2 * dy)) or col.get((x + dx, y + dy)) or c
            above_out = (x, y - 1) not in self.body
            below_out = (x, y + 1) not in self.body
            fin_touch = all(q in finpix for q in outside)
            if fin_touch: dl, ck = self.ol_seam, 0.95
            elif above_out and not below_out: dl, ck = self.ol_top, 1.0
            elif below_out: dl, ck = self.ol_bottom, 0.72
            else: dl, ck = self.ol_side, 0.9
            out[(x, y)] = darken_lab(src, dl, ck)
            olc = getattr(self, 'ol_cols', None)
            if olc:                                   # palette outline (bw: warm dark on the lit top / head edge, darkest ramp tone below)
                if below_out and not above_out: out[(x, y)] = olc['bottom']
                elif above_out and not below_out: out[(x, y)] = olc['top']
                elif fin_touch: out[(x, y)] = olc.get('seam', olc['top'])
                else: out[(x, y)] = olc['side'](x) if callable(olc['side']) else olc['side']
        col.update(out)
        for (x, y), c in col.items():
            px[x, y] = c + (255,)
        for (x, y, c) in self.extra:
            if 0 <= x < W and 0 <= y < H:
                px[x, y] = c if len(c) == 4 else c + (255,)
        if self.eye:
            ex, ey, ring = self.eye
            px[ex, ey] = EYE_K + (255,)
            px[ex, ey - 1] = EYE_W + (255,)
            if ring:
                for q in ((ex - 1, ey), (ex, ey + 1), (ex - 1, ey + 1)):
                    if q in self.body and q not in out: px[q] = ring + (255,)
        return im


def soften_fins(cr, fins, a_base=192, a_tip=170, light=6, keep=None, detail=0.12, patch=5, base_dark=7, rim=None):
    """bw fins (measured on eartheater / festivum / arowana): translucent, alpha falling smoothly from the body (~210) to the tip
    (~150), colour flat with a slight lift toward the tip, no ray checker. Each fin keeps its own colour: base colour = median of
    its pixels next to the body, tip colour = median of its farthest pixels (so red perch fins stay red, orange tips stay)."""
    out = []
    body = cr.body
    for fi, f in enumerate(fins):
        if keep and f in keep: out.append(f); continue
        pts = list(f['px'].keys())
        pts = [p for p in pts if p not in body]
        if not pts: out.append(f); continue
        def colour(p):
            if 'pxc' in f: return f['pxc'][p][0]
            s_ = f['px'][p]; return mix(f['col'], f.get('edge', f['col']), 1 - s_)
        # distance from the body through the fin
        ps = set(pts); dist = {}; frontier = []
        for (x, y) in pts:
            if any((x + dx, y + dy) in body for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): dist[(x, y)] = 0; frontier.append((x, y))
        if not frontier:
            for p in pts: dist[p] = 0
        while frontier:
            nxt = []
            for (x, y) in frontier:
                for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if q in ps and q not in dist: dist[q] = dist[(x, y)] + 1; nxt.append(q)
            frontier = nxt
        for p in pts:
            if p not in dist: dist[p] = 0
        dmax = max(dist.values()) or 1
        def med(sel):
            cs = sorted(colour(p) for p in sel) or [colour(pts[0])]
            return tuple(sorted(c[i] for c in cs)[len(cs) // 2] for i in range(3))
        cb = med([p for p in pts if dist[p] <= max(1, dmax * 0.3)])
        ct = med([p for p in pts if dist[p] >= dmax * 0.7])
        pxc = {}
        for p in pts:
            t = dist[p] / dmax
            c = mix(cb, ct, t * t * (3 - 2 * t))
            L, a, b = to_lab(c); c = from_lab(min(96, L + light * t), a, b)
            c = mix(c, colour(p), detail)                     # a trace of the original rays / spines, not a checker
            if patch:                                          # bw: soft 2-3 px patches (+-5 L), not rays, not a checker
                hsh = ((p[0] // 2) * 73856093 ^ (p[1] // 3) * 19349663 ^ fi * 83492791) % 3
                L2, a2, b2 = to_lab(c); c = from_lab(L2 + (hsh - 1) * patch, a2, b2)
            if base_dark and dist[p] == 0:                     # the fin root is a little darker / denser
                L2, a2, b2 = to_lab(c); c = from_lab(L2 - base_dark, a2, b2)
            al = a_base + (a_tip - a_base) * t
            edge = any(q not in ps and q not in body for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)))
            if rim is not None and edge and dist[p] >= 2: c = rim; al = max(al, 205)
            pxc[p] = (tuple(int(max(0, min(255, v))) for v in c), int(round(al)))
        g = dict(f); g['px'] = {p: f['px'][p] for p in pts}; g['pxc'] = pxc; g['norim'] = True
        out.append(g)
    return out


# ---------- fin builders ----------
def span_fin(cols, base_side, col, edge=None, rim=None, a0=238, a1=200, rays=0, rim_s=0.3):
    """cols: {x: (y_base, y_tip)}; strength 1 at base -> 0 at tip."""
    px = {}
    for x, (yb, yt) in cols.items():
        n = abs(yt - yb)
        step = 1 if yt >= yb else -1
        for i, y in enumerate(range(yb, yt + step, step)):
            px[(x, y)] = 1 - i / max(1, n) * 0.95
    return dict(px=px, col=col, edge=edge or col, rim=rim, a0=a0, a1=a1, rays=rays, rim_s=rim_s)


def tail_fin(xb, yc, length, h0, h1, col, edge=None, rim=None, fork=0, bend=0, a0=238, a1=200, rays=2, rim_s=0.22,
             lobe_lo=0, lobe_hi=0):
    """Caudal fin extending left from x=xb (peduncle) - span grows h0->h1; bend shifts the trailing half up/down."""
    px = {}
    for i in range(length):
        x = xb - i
        k = i / max(1, length - 1)
        half = h0 + (h1 - h0) * k
        dy = bend * (k ** 1.5)
        top = yc - half - lobe_hi * k + dy
        bot = yc + half + lobe_lo * k + dy
        for y in range(int(math.floor(top + 0.5)), int(math.floor(bot + 0.5)) + 1):
            if fork and k > 0.55:
                mid = yc + dy
                if abs(y - mid) < fork * (k - 0.55) / 0.45: continue
            px[(x, y)] = 1 - k * 0.92
    return dict(px=px, col=col, edge=edge or col, rim=rim, a0=a0, a1=a1, rays=rays, rim_s=rim_s, ray_axis='row')


def sheet(frames_rows, w, h):
    rows = len(frames_rows)
    im = Image.new('RGBA', (w * 4, h * rows), (0, 0, 0, 0))
    for r, fr in enumerate(frames_rows):
        for c, f in enumerate(fr):
            im.alpha_composite(f, (c * w, r * h))
    return im


def texture(cr, region=(0.2, 0.85), dens=7, dark=0.86, light=1.08, x_from=None, x_to=None, seed=1):
    """ac-like fine texture: small 1-2 px value variations inside the flank, fixed (same every frame)."""
    xs = sorted(cr.prof)
    x_from = x_from if x_from is not None else xs[0] + 2
    x_to = x_to if x_to is not None else xs[-1] - 3
    for (x, y), c in list(cr.body.items()):
        if not (x_from <= x <= x_to): continue
        t, b = cr.prof[x]
        if y <= t or y >= b: continue
        v = (y - t) / max(1, b - t)
        if not (region[0] <= v <= region[1]): continue
        hsh = (x * 73856093 ^ y * 19349663 ^ seed * 83492791) & 0xffff
        if hsh % dens == 0:
            cr.body[(x, y)] = mul(c, dark)
            if (x + 1, y) in cr.body and hsh % 3 == 0: cr.body[(x + 1, y)] = mul(cr.body[(x + 1, y)], dark)
        elif hsh % dens == 3:
            cr.body[(x, y)] = mul(c, light)
