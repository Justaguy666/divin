"""trace.py - bodies TRACED from photos as polygons (Khoi 26 Nov, coral reef: 'the shapes are not right, they use a shared module'):
outline() + separate fp fins make every deep-bodied fish an oval with fins stuck on.  Here the photo is measured directly: the
FULL silhouette (body + soft dorsal + anal, as one mass - in angelfish and butterflyfish the soft fins carry the shape), the BODY
proper, the TAIL and colour REGIONS are polygons in photo pixels (read off a grid laid on the photo), mapped with one uniform
scale (and a mirror when the photo faces left) into the sprite box, rasterised with 8x supersampling.

    T = Trace(W, H, full, tail=..., body=..., flip=True, box=(1, 1, 1, 1))
    cr = T.creature()                 # Creature with prof / x0 / x1 from the full silhouette
    T.region(poly) -> set of sprite pixels;  T.pt(x, y) -> sprite point;  T.fin_zone = full - body
    T.tail_fin(f, bend) -> a fin dict (px) whose far edge swings A-B-A-C"""
import math
from PIL import Image, ImageDraw
from pfdraw import Creature

SS = 8


class Trace:
    def __init__(self, W, H, full, tail=(), body=None, flip=False, box=(1, 1, 1, 1), cover=0.42, axis=None):
        """axis = (snout point, tail-base point) in photo pixels: a fish photographed at an angle is turned so that its axis is
        level (the game is side-on)"""
        self.W, self.H, self.flip, self.cover = W, H, flip, cover
        self.rot = None
        if axis:
            (ax, ay), (bx, by) = axis
            ang = math.atan2(by - ay, bx - ax)
            if ang > math.pi / 2: ang -= math.pi
            if ang < -math.pi / 2: ang += math.pi
            self.rot = (-ang, (ax + bx) / 2.0, (ay + by) / 2.0)
            full, tail = [self._r(p) for p in full], [self._r(p) for p in tail]
            body = [self._r(p) for p in body] if body else body
        pts = list(full) + list(tail)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.px0, self.px1, self.py0, self.py1 = min(xs), max(xs), min(ys), max(ys)
        l, t, r, b = box
        aw, ah = W - l - r - 1, H - t - b - 1
        self.s = min(aw / (self.px1 - self.px0), ah / (self.py1 - self.py0))
        self.ox = l + (aw - self.s * (self.px1 - self.px0)) / 2.0
        self.oy = t + (ah - self.s * (self.py1 - self.py0)) / 2.0
        self.full = self.region(full, raw=True)
        self.tail = self.region(tail, raw=True) - self.full if tail else set()
        self.body = self.region(body, raw=True) & self.full if body else set(self.full)
        self.fin_zone = self.full - self.body

    def _r(self, p):
        if not self.rot: return p
        a, cx, cy = self.rot; x, y = p[0] - cx, p[1] - cy
        return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))

    def pt(self, x, y, raw=False):
        if not raw: x, y = self._r((x, y))
        u = (x - self.px0) * self.s
        if self.flip: u = (self.px1 - self.px0) * self.s - u
        return self.ox + u, self.oy + (y - self.py0) * self.s

    def ipt(self, x, y):
        a, b = self.pt(x, y); return int(round(a)), int(round(b))

    def region(self, poly, raw=False):
        if not poly: return set()
        im = Image.new('L', (self.W * SS, self.H * SS), 0)
        ImageDraw.Draw(im).polygon([(a * SS + SS / 2.0, b * SS + SS / 2.0) for a, b in (self.pt(*p, raw=raw) for p in poly)], fill=255)
        im = im.resize((self.W, self.H), Image.BOX); px = im.load()
        return {(x, y) for x in range(self.W) for y in range(self.H) if px[x, y] >= 255 * self.cover}

    def creature(self, body_only=False):
        """body_only: the Creature is the BODY proper; the soft dorsal / anal zone is left for zone_fins() (Khoi 26 Nov: the fins
        must read as fins - translucent membranes with a rim, like the pf / bw angelfish - not as body)"""
        cr = Creature(self.W, self.H); cols = {}
        for (x, y) in (self.body if body_only else self.full): cols.setdefault(x, []).append(y)
        cr.prof = {x: (min(v), max(v)) for x, v in cols.items()}
        xs = sorted(cr.prof); cr.x0, cr.x1 = xs[0], xs[-1]
        return cr

    def tail_fin(self, f, bend, base_x=None):
        """the tail pixels sheared vertically by bend x distance from the peduncle (A-B-A-C from the caller's bend)"""
        if not self.tail: return dict(px={}, col=(0, 0, 0), ray_axis='row')
        xs = [x for x, y in self.tail]
        near = max(xs) if not self.flip else min(xs)
        far = min(xs) if not self.flip else max(xs)
        # the tail sits at the body's rear: rear = the side away from the head (head = x1 side in the sprite)
        near, far = max(xs), min(xs)
        L = max(1, near - far)
        px = {}
        for (x, y) in self.tail:
            k = (near - x) / L
            px[(x, y + int(round(bend * k)))] = 1.0
        return dict(px=px, col=(0, 0, 0), ray_axis='row')


    def zone_fins(self, cr, f, amp=1.0):
        """the soft dorsal (above the body) and anal (below) as two fin dicts.  Motion without gaps: the fin's OUTER edge
        ripples - a crest travels along it (A-B-A-C phase), so edge pixels drop out in the troughs and one pixel is added
        beyond the edge at the crests; the base never moves"""
        RIP = [0.0, 0.6 * math.pi, 0.0, -0.6 * math.pi]
        up, dn = set(), set()
        for (x, y) in self.fin_zone:
            if x in cr.prof: above = y < cr.prof[x][0]
            else:
                ys = [yy for (xx, yy) in self.full if xx == x]; above = y < (min(ys) + max(ys)) / 2.0
            (up if above else dn).add((x, y))
        out = []
        for zone, sgn in ((up, -1), (dn, 1)):
            px = {p: 1.0 for p in zone}
            if zone and amp:
                outer = [p for p in zone if (p[0], p[1] + sgn) not in zone]
                for (x, y) in outer:
                    w = math.sin(x * 0.42 + RIP[f]) * amp
                    if w < -0.8 and (x, y - sgn) in zone: px.pop((x, y), None)
                    elif w > 0.92: px[(x, y + sgn)] = 1.0
            out.append(dict(px=px, col=(0, 0, 0)))
        return out


def level_axis(body, trim=0.1):
    """an axis (two photo points) along the body's MIDLINE - the least-squares line through the middle of each column of the body
    polygon, head and tail tenths left out: passing it as axis= levels a fish photographed nose-up or nose-down (Khoi 27 Nov: 'the
    species look tilted')"""
    xs = [p[0] for p in body]; ys = [p[1] for p in body]
    x0, y0 = int(min(xs)), int(min(ys))
    im = Image.new('L', (int(max(xs)) - x0 + 2, int(max(ys)) - y0 + 2), 0)
    ImageDraw.Draw(im).polygon([(a - x0, b - y0) for a, b in body], fill=255)
    px = im.load(); W, H = im.size
    cols = []
    for x in range(W):
        c = [y for y in range(H) if px[x, y]]
        if c: cols.append((x, (min(c) + max(c)) / 2.0))
    n = len(cols); cols = cols[int(n * trim):int(n * (1 - trim))]
    mx = sum(a for a, b in cols) / len(cols); my = sum(b for a, b in cols) / len(cols)
    k = sum((a - mx) * (b - my) for a, b in cols) / sum((a - mx) ** 2 for a, b in cols)
    return ((x0 + mx - 100, y0 + my - 100 * k), (x0 + mx + 100, y0 + my + 100 * k))
