"""Remake v3 volume painter (25 Nov 2026, approved by Khoi on the cs pilot: redbreast sunfish, pike cichlid, pintado).
From a pixel study of pf / bw / ac (value maps, Claude outputs/pipeline_study): the body's base tone IS its lightest broad
region (no highlight streak - the first pilot added one and read glossy); one row a step darker under the top outline; the
belly darkens one step per row over ~0.45 of the column height, its first step mixed in 2 px clusters; the tail end a step
darker; colour regions differ in VALUE as well as hue; shadows keep their chroma and lean a little redder on warm hues,
toward teal on cool ones.  Outline = darker shade of the body next to it (strong on top, soft under the dark belly).
Species modules: remake_v3_*.py.  Head = high x."""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pfdraw import Creature, to_lab, from_lab, mix
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from sp_a import BEND, FL


def C(L, Ch, h):
    """CIE LCh -> rgb"""
    return from_lab(L, Ch * math.cos(math.radians(h)), Ch * math.sin(math.radians(h)))


def _ip(pts, v):
    for (v0, d0), (v1, d1) in zip(pts, pts[1:]):
        if v0 <= v <= v1: return d0 + (d1 - d0) * (v - v0) / max(1e-6, v1 - v0)
    return pts[-1][1] if v > pts[-1][0] else pts[0][1]


def _toward(h, tgt, amt):
    d = (tgt - h + 180) % 360 - 180
    return h + max(-abs(amt), min(abs(amt), d))


class Vol:
    """Row-based volume like the pf / bw / ac sprites (read pixel by pixel, Nov 2026): rows counted from the top edge get the
    `top` step offsets (the lit upper flank), rows counted up from the belly edge get the `belly` offsets (darkest first) over
    a thickness of `frac` x the smoothed column height, so the bands follow the contour without vertical seams; the tail end
    one step darker.  Materials are LCh at their mid value; steps are `step` CIE L apart; marks add steps (dk) or set fixed
    colours.  Shadows keep their chroma (refs: dark/mid chroma ~0.9) and lean a little redder on warm hues, toward the water's
    teal on cool ones; lights lean a little warmer."""
    def __init__(self, cr, top=(0, 1, 1, 1), belly=(-3, -3, -2, -2, -1, -1), frac=0.42, step=7.0, tail_steps=-1, min_top_h=6):
        self.cr, self.top, self.belly, self.frac, self.step = cr, top, belly, frac, step
        self.tail_steps, self.min_top_h = tail_steps, min_top_h
        self.mat, self.dk, self.fixed = {}, {}, {}

    def uv(self, x, y):
        t, b = self.cr.prof[x]; return (x - self.cr.x0) / max(1, self.cr.x1 - self.cr.x0), (y - t) / max(1, b - t)

    def fill(self, fn):
        for x, (t, b) in self.cr.prof.items():
            for y in range(t, b + 1):
                u, v = self.uv(x, y); r = fn(x, y, u, v)
                if r is not None: self.mat[(x, y)] = r

    def mark(self, pts, dk=0, mat=None, fixed=None):
        for p in pts:
            if p not in self.mat: continue
            if fixed is not None: self.fixed[p] = fixed; continue
            if mat is not None: self.mat[p] = mat
            if dk: self.dk[p] = self.dk.get(p, 0) + dk

    def steps(self, x, y):
        pr = self.cr.prof; t, b = pr[x]
        hs = [pr[xx][1] - pr[xx][0] for xx in range(x - 3, x + 4) if xx in pr]; hsm = sum(hs) / len(hs)
        n = max(1, int(hsm * self.frac + 0.5)); dt, db = y - t, b - y; k = 0
        if 1 <= dt <= len(self.top) and hsm >= self.min_top_h: k = self.top[dt - 1]
        if 1 <= db <= n:
            kb = self.belly[min(db - 1, len(self.belly) - 1)]
            if db == n and kb == -1 and ((x // 2) + y) % 2: kb = 0          # first belly step mixed in 2 px clusters (pf ram)
            k = min(k, kb)
        u = (x - self.cr.x0) / max(1, self.cr.x1 - self.cr.x0)
        if u < 0.1: k += self.tail_steps
        return k

    def apply(self):
        # no highlight above the base: the base tone IS the lightest broad region (pf ram, bw eartheater / severum);
        # bright pixels only come from markings (their own material or dk > 0), without a warm / chroma boost
        for p, (L, Ch, h) in self.mat.items():
            if p in self.fixed: self.cr.body[p] = self.fixed[p]; continue
            k = self.steps(*p) + self.dk.get(p, 0)
            Lf = L + k * self.step
            if k < 0:
                warm = (h % 360) < 120 or (h % 360) > 330
                h = h - 2.0 * -k if warm else _toward(h, 210.0, 3.0 * -k)
                Ch *= max(0.7, 1 - 0.04 * -k)
            self.cr.body[p] = C(max(8.0, min(94.0, Lf)), Ch, h)


def dots(cr, u0, u1, v0, v1, dx, dy, shape=((0, 0),), jit=0, seed=1):
    """hand-placed rows of marks: staggered grid, optional small jitter fixed by seed (same in every frame)"""
    rnd = random.Random(seed); pts = []
    for i, x in enumerate(range(at(cr, u0), at(cr, u1) + 1, dx)):
        t, b = cr.prof[x]
        y = t + 1 + int((b - t) * v0) + (i % 2) * (dy // 2)
        while y <= t + (b - t) * v1:
            jx = rnd.randint(-jit, jit) if jit else 0; jy = rnd.randint(-jit, jit) if jit else 0
            for sx, sy in shape: pts.append((x + sx + jx, y + sy + jy))
            y += dy
    return pts


def set_eye(cr, u, dy, ring):
    x = at(cr, u); cr.eye = (x, cr.prof[x][0] + dy, ring)


def finish(cr, R=None):
    # per-pixel outline = darker shade of the body colour next to it: strong on the lit top, soft under the dark belly
    cr.ol_top, cr.ol_side, cr.ol_bottom, cr.ol_seam = 34, 28, 14, 24


def barbel(cr, root, pts, col, alpha=206, sway=0):
    """1 px barbel from root through control offsets (dx, dy); the tip sways by `sway` px (frame phase).  Drawn only outside
    the body, like the ac Biwa catfish barbels (pale, alpha 206)."""
    x, y = root; path = [root]
    n = len(pts)
    for i, (dx, dy) in enumerate(pts):
        k = (i + 1) / n
        tx, ty = root[0] + dx, root[1] + dy + sway * k * k
        steps = int(max(abs(tx - x), abs(ty - y)))
        for s in range(1, steps + 1):
            path.append((int(round(x + (tx - x) * s / steps)), int(round(y + (ty - y) * s / steps))))
        x, y = tx, ty
    seen = set()
    for p in path:
        if p in seen or p in cr.body: continue
        seen.add(p); cr.extra.append((p[0], p[1], col + (alpha,)))
