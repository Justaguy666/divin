"""serpent.py - hand-placed LONG, THIN deep-sea bodies (Khoi 26 Nov: the pelican eel and the blackdragon read wrong from outline();
"if a module is missing, make one").  A body is given as columns: a centre line y(x) (a static resting curve - eels never wave
their body, rule) and a depth d(x) in px; it is shaded the v3 way per column (outline = a darker shade of the colour inside, a lit
row under the top, the base, the lower rows a step darker), then fin FOLDS (low rippling membranes with rays every 2 px, A-B-A-C),
PHOTOPHORE rows, a BARBEL with a glowing bulb, a TAIL ORGAN and any hand-placed head grid are added.  Everything is pixel-exact;
nothing is re-rasterised between frames, so only the parts meant to move change.

    s = Serpent(W, H, base=(24, 6, 280))
    s.body(range(6, 49), centre=lambda x: 7, depth=lambda x: 4)
    s.fold(10, 30, up=True, h=lambda t: 1.6, f=f)         # dorsal
    s.photophores(12, 46, v=0.85, every=2, col=C(56, 18, 230))
    s.barbel((50, 10), [(49, 12), (45, 13)], sway=..., bulb=[...])
    im = s.render()"""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
import math
from PIL import Image
from volume import C
from pfdraw import darken_lab
from sp_c import line

RIP = [0.0, 0.6 * math.pi, 0.0, -0.6 * math.pi]      # fold ripple phase, A-B-A-C (frame 2 = frame 0)
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


class Serpent:
    def __init__(self, W, H, base, lit_dl=10, deep_dl=6, ol_dl=14):
        self.W, self.H = W, H
        self.base = C(*base); self.lit = C(base[0] + lit_dl, base[1], base[2]); self.deep = C(max(8, base[0] - deep_dl), base[1], base[2])
        self.ol = darken_lab(self.base, ol_dl, 1)
        self.cols = {}                 # x -> (top, bottom)
        self.px = {}                   # (x, y) -> rgba, drawn in order: body, then fins under body edge, then marks
        self.under = {}                # fins / membranes: drawn only where there is no body

    # ---------------------------------------------------------------- body
    def body(self, xs, centre, depth):
        for x in xs:
            d = max(1.0, depth(x)); c = centre(x)
            t = int(round(c - d / 2.0)); b = t + max(1, int(round(d))) - 1
            self.cols[x] = (t, b)

    def set_col(self, x, t, b):
        self.cols[x] = (t, b)

    def shade(self):
        for x, (t, b) in self.cols.items():
            n = b - t + 1
            for y in range(t, b + 1):
                if n <= 2: c = self.base if y == t else self.ol
                elif y == t or y == b: c = self.ol
                elif y == t + 1: c = self.lit
                elif n >= 5 and y >= b - (n - 2) // 2: c = self.deep
                else: c = self.base
                self.px[(x, y)] = A(c)
        # outline the ends of the body (first / last column) and steps between columns
        for x, (t, b) in self.cols.items():
            for nx in (x - 1, x + 1):
                if nx not in self.cols: continue
                nt, nb = self.cols[nx]
                for y in range(t, b + 1):
                    if y < nt or y > nb: self.px[(x, y)] = A(self.ol)

    def is_body(self, x, y):
        return x in self.cols and self.cols[x][0] <= y <= self.cols[x][1]

    # ---------------------------------------------------------------- fins
    def fold(self, x0, x1, up, h, f, waves=2.0, col=None, ray=None, amp=0.7, alpha=(205, 170), lag=0.0, every=2):
        """a low fin fold along the back (up) or belly, x0 < x1; h(t) its resting height at t in 0..1 (t = 0 at x0); the height
        ripples by `amp` px along the fold; rays every `every` px, a translucent membrane between"""
        col = col or C(*self._lab_up(6)); ray = ray or C(*self._lab_up(14))
        for x in range(x0, x1 + 1):
            if x not in self.cols: continue
            t = (x - x0) / max(1, x1 - x0)
            hh = h(t) + amp * math.sin(2 * math.pi * waves * t + RIP[f] + lag)
            n = max(0, int(round(hh)))
            top, bot = self.cols[x]
            for k in range(1, n + 1):
                y = top - k if up else bot + k
                if not (0 <= y < self.H): continue
                isray = (x % every == 0)
                self.under[(x, y)] = A(ray, alpha[0]) if isray else A(col, alpha[1] - 15 * (k - 1))

    def _lab_up(self, dl):
        from pfdraw import to_lab
        L, a, b = to_lab(self.base)
        hh = math.degrees(math.atan2(b, a)); ch = math.hypot(a, b)
        return (L + dl, ch, hh)

    def fin(self, pts, col, alpha=225):
        for (x, y) in pts: self.under[(x, y)] = A(col, alpha)

    # ---------------------------------------------------------------- marks on the body
    def mark(self, pts, col, a=255, only_body=True):
        for (x, y) in pts:
            if not only_body or self.is_body(x, y): self.px[(x, y)] = A(col, a)

    def photophores(self, x0, x1, v, every, col, offset=0):
        for x in range(x0 + offset, x1 + 1, every):
            if x not in self.cols: continue
            t, b = self.cols[x]; y = int(round(t + (b - t) * v))
            if t < y < b or (b - t <= 2): self.px[(x, y)] = A(col)

    def line_along(self, x0, x1, v, col, a=255):
        for x in range(x0, x1 + 1):
            if x not in self.cols: continue
            t, b = self.cols[x]; y = int(round(t + (b - t) * v))
            if t < y < b: self.px[(x, y)] = A(col, a)

    # ---------------------------------------------------------------- free parts
    def barbel(self, path, col, bulb=(), a=235):
        for (x, y) in path: self.under[(x, y)] = A(col, a)
        for (x, y, c) in bulb: self.over_put(x, y, c)

    def over_put(self, x, y, c, a=255):
        self.px[(x, y)] = A(c, a)

    def grid(self, x0, y0, rows, pal):
        """a hand-placed grid on top of everything: pal maps a char to a colour (rgba or LCh-rgb); ' ' clears, '.' keeps"""
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch == '.': continue
                p = (x0 + i, y0 + j)
                if ch == ' ':
                    self.px.pop(p, None); self.under.pop(p, None); self.px[p] = (0, 0, 0, 0)
                else:
                    c = pal[ch]; self.px[p] = c if len(c) == 4 else A(c)

    # ---------------------------------------------------------------- out
    def render(self):
        im = Image.new('RGBA', (self.W, self.H), (0, 0, 0, 0)); px = im.load()
        for (x, y), c in self.under.items():
            if 0 <= x < self.W and 0 <= y < self.H and not self.is_body(x, y): px[x, y] = c
        for (x, y), c in self.px.items():
            if 0 <= x < self.W and 0 <= y < self.H: px[x, y] = c
        return im
