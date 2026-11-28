"""reefkit.py - coral reef fish, made the way the pf / bw deep-bodied references are made (Khoi 27 Nov: 'the silhouettes look good
but the fins, body ... are not expressed well enough; colourful, varied shapes may need more modules').  Read off pf_angelfish,
bw_altum_angelfish and bw_festivum pixel by pixel (Claude outputs/pipeline_study/batches/ref_zoom.png):

  * the BODY never moves between frames (only the eye may blink); all motion is in the fins;
  * fins are big separate MEMBRANES behind the body: a mottled 2-3 tone fill (not ray lines), a coloured RIM on the outer edge,
    often a dark LEADING EDGE, and they SWING as a whole about their base (rotation), the tail fan swinging about the peduncle -
    so most fin pixels change from frame to frame (the diff map is red over whole fins);
  * the pelvics are long thin filaments that trail down and back and sway;
  * bands and stripes follow the body contour (body coordinates u along, v across each column).

    from reefkit import FinSet, Fin, body_uv, stripes
    fs = FinSet(cr)                                    # after the body is rendered
    fs.add(Fin(pixels, pivot, style, swing=(0, 4, 0, -4)))
    im = fs.compose(body_im, f)                       # fins behind, pectorals over"""
import math
from PIL import Image
from volume import C

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)
SWING = [0, 1, 0, -1]                                 # A-B-A-C


def h2(x, y, s=0):
    """stable per-pixel hash in 0..1 (mottle that does not flicker except where the fin moves)"""
    v = (x * 73856093) ^ (y * 19349663) ^ (s * 83492791)
    return ((v * 2654435761) & 0xffffffff) / 4294967296.0


def rotate_set(S, pivot, deg):
    """the pixel set S turned about pivot by deg (positive = clockwise in screen space, i.e. the far end goes DOWN when it lies
    to the left of the pivot); nearest-pixel inverse mapping, no holes"""
    if not deg or not S: return set(S)
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    px, py = pivot
    xs = [x for x, y in S]; ys = [y for x, y in S]
    R = int(max(abs(x - px) + abs(y - py) for x, y in S)) + 2
    out = set()
    for x in range(int(px - R), int(px + R) + 1):
        for y in range(int(py - R), int(py + R) + 1):
            dx, dy = x - px, y - py
            sx = px + dx * ca + dy * sa; sy = py - dx * sa + dy * ca           # inverse rotation
            if (int(round(sx)), int(round(sy))) in S: out.add((x, y))
    return out


def body_uv(cr, x, y):
    t, b = cr.prof[x]
    return (x - cr.x0) / max(1, cr.x1 - cr.x0), (y - t) / max(1, b - t)


def stripes(cr, pts, period, width, slope=0.0, curve=0.0, phase=0.0, across=True):
    """pixels of contour-following stripes: lines of constant (v + slope * u + curve * u^2) when across=True (stripes running
    along the body, like the emperor's), or of constant (u + slope * v + curve * (v - 0.5)^2) (bands across the body)"""
    out = set()
    for (x, y) in pts:
        if x not in cr.prof: continue
        u, v = body_uv(cr, x, y)
        if across: s = v + slope * u + curve * u * u
        else: s = u + slope * v + curve * (v - 0.5) ** 2
        t = cr.prof[x][1] - cr.prof[x][0] if across else (cr.x1 - cr.x0)
        k = (s * t / period + phase) % 1.0
        if k < width / period: out.add((x, y))
    return out


class Fin:
    """a fin membrane: pixels (sprite space, at rest), the pivot it swings about, per-frame swing in degrees (A-B-A-C), and a
    style: mem (membrane), mot (mottle tone) + mot_k (share), rim (outer edge), lead (dark leading edge: 'front' = the
    head side, 'top' / 'bottom' = the edge away from the body), sub (a band just inside the rim), alpha (base, edge), over
    (painted over the body: pectorals), bands ((colour, test(x, y)) painted on the membrane), spot ((x, y, colour) eyespots)"""
    def __init__(self, pixels, pivot, style, swing=(0, 0, 0, 0)):
        self.px, self.pivot, self.st, self.swing = set(pixels), pivot, style, swing

    def at(self, f):
        return rotate_set(self.px, self.pivot, self.swing[f])


class FinSet:
    def __init__(self, cr):
        self.cr = cr; self.fins = []

    def add(self, fin): self.fins.append(fin); return fin

    def _paint(self, layer, S, st, body):
        """membrane fill (+ mottle, + bands); the coloured RIM and the SUB band only on the trailing part of the outer edge
        (rim_span of the fin's length from its rear end - fish face right, so the rear is low x); elsewhere the outer edge
        is a darker shade of the membrane, so a thin fin reads as a fin and not as an outline frame around the body"""
        px = layer.load(); W, H = layer.size
        S = {p for p in S if 0 <= p[0] < W and 0 <= p[1] < H and (st.get('over') or p not in body)}
        if not S: return
        def out(p): return p not in S and (st.get('over') or p not in body)
        N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
        edge = {p for p in S if any(out((p[0] + a, p[1] + b)) for a, b in N4)}
        xs = [x for x, y in S]; fx0, fx1 = min(xs), max(xs)
        xr = fx0 + st.get('rim_span', 0.45) * (fx1 - fx0)
        rim = {p for p in edge if p[0] <= xr} if st.get('rim') is not None else set()
        sub = {p for p in S - edge if p[0] <= xr and any((p[0] + a, p[1] + b) in rim for a, b in N4)} if st.get('sub') is not None else set()
        a0, a1 = st.get('alpha', (235, 205))
        dk = st.get('edge_k', 0.74)
        for (x, y) in S:
            c = st['mem']; a = a0
            if st.get('mot') is not None and h2(x, y, st.get('seed', 1)) < st.get('mot_k', 0.3): c = st['mot']
            for col, test in st.get('bands', ()):
                if test(x, y): c = col
            if (x, y) in sub: c = st['sub']
            if (x, y) in rim: c = st['rim']; a = max(a0, 230)
            elif (x, y) in edge: c = tuple(int(v * dk) for v in c[:3]); a = a1
            px[x, y] = A(c, a)
        for (x, y, col) in st.get('spots', ()):
            if (x, y) in S: px[x, y] = A(col, 250)

    def unseam(self, body_im, body):
        fins = set()
        for fin in self.fins:
            if not fin.st.get('over'): fins |= fin.px
        return _unseam(body_im, body, fins - body)

    def compose(self, body_im, f):
        """fins behind the body, the body, then the fins marked over (pectorals)"""
        W, H = body_im.size
        body = {(x, y) for x in range(W) for y in range(H) if body_im.getpixel((x, y))[3] > 0}
        body_im = self.unseam(body_im, body)
        under = Image.new('RGBA', (W, H), (0, 0, 0, 0)); over = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for fin in self.fins:
            self._paint(over if fin.st.get('over') else under, fin.at(f), fin.st, body)
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        out.alpha_composite(under); out.alpha_composite(body_im); out.alpha_composite(over)
        return out


def _unseam(body_im, body, fins):
    """the body's outline where the body meets a membrane is taken out (the pf / bw references run the body straight into
    the fin with no dark line between them): such a pixel takes the colour of the body pixel two steps further in"""
    im = body_im.copy(); px = im.load(); src = body_im.load()
    for (x, y) in body:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) in fins:
                for k in (3, 2, 4, 1):
                    q = (x - dx * k, y - dy * k)
                    if q in body: px[x, y] = src[q]; break
                break
    return im


def p_in(S, x, y): return (x, y) in S


def filament(p0, p1, bend=0.0, n=None):
    """a pelvic filament: a 1 px line from p0 to p1 bowed sideways by bend px"""
    (x0, y0), (x1, y1) = p0, p1
    n = n or int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    pts = []
    for i in range(n):
        t = i / max(1, n - 1)
        x = x0 + (x1 - x0) * t + bend * math.sin(math.pi * t); y = y0 + (y1 - y0) * t
        pts.append((int(round(x)), int(round(y))))
    return pts
