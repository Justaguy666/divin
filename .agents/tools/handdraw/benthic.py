"""Bottom-dweller (benthic) building blocks, from a pixel study of the bw / pf / ac move sheets (Nov 2026):

fish on the floor (cory, pleco, banjo, raphael, sculpins, loaches, farlowella):
  - the belly is a FLAT line on the floor row for 75-100 % of the body columns; only the chin and the peduncle lift off it;
  - the back carries the shape: an arch with its peak 0.3-0.8 from the tail (sculpins: right behind the big head);
  - length / depth (with fins) 2.2-3 for cory / pleco / sculpin, 3.6-4.1 for loaches, 6 for farlowella;
  - the head end keeps 0.55-0.7 of the depth (catfish, plecos) or 0.8-0.9 (sculpins: broad flat head);
  - pectorals lie back along the floor (sculpin fan, pleco spine), pelvics are low stubs.
crustaceans: crabs are drawn FRONT-ON and symmetric (bw amazon crab): a wide dome carapace with mottled ramp texture, two dark
  eye stalks on top, claws as horizontal arms with pale tips, 3-4 legs a side as 1 px very dark lines (L6-16) arching out and
  down to the floor; shrimp / crayfish are drawn side-on: segmented abdomen with a light band on the back and a dark ventral row,
  thin 1 px legs and long 1 px antennae in a muted, partly transparent tone, a tail fan.
snails: a shaded shell (lit top-left, dark bottom-right, bands / spiral / stripes in ramp tones), a pale flat foot 2-3 px thick on
  the floor reaching forward into the head with 2 tentacles (1 px, angled, wiggling per frame) and back into a short tail.
Every function draws real per-species numbers; nothing is a default to apply blindly."""
import math
from shapes import _ease
from finpoly import _raster
import crit


def flat_body(cr, W, H, L, depth, m=0.5, ped=0.35, snout=0.6, a_tail=1.4, a_head=2.0, chin=0.25, chin_rise=None,
              tail_lift=0.35, floor=None, x_head=None, hump=0.0):
    """benthic torso sitting on the floor.  depth: max height; m: peak of the back (0 tail .. 1 head); ped / snout: height at the
    ends (fraction of depth); chin: share of the length at the head end where the belly curves up to the snout; chin_rise: px the
    snout tip sits above the floor (default: half the snout height); tail_lift: share of the length at the tail where the belly
    rises to the peduncle; hump: extra arch (px) on the back at m (sculpin nape, pleco hump).  Sets cr.prof / x0 / x1."""
    x1 = x_head if x_head is not None else W - 2
    x0 = x1 - L + 1
    fl = H - 1 if floor is None else floor
    ch = depth * snout * 0.5 if chin_rise is None else chin_rise
    prof = {}
    for x in range(x0, x1 + 1):
        u = (x - x0) / max(1, L - 1)
        if u <= m:
            s = u / m; ft = ped + (1 - ped) * _ease(s, a_tail)
        else:
            s = (1 - u) / (1 - m); ft = snout + (1 - snout) * _ease(s, a_head)
        h = depth * ft + hump * math.exp(-((u - m) / 0.18) ** 2)
        lift = 0.0
        if u < tail_lift:                                    # belly rises toward the peduncle
            t = 1 - u / tail_lift; lift = max(lift, (depth * (1 - ped) * 0.5) * t ** 1.6)
        if u > 1 - chin:                                     # chin curves up to the snout tip
            t = (u - (1 - chin)) / chin; lift = max(lift, ch * t ** 2)
        bot = fl - lift
        prof[x] = [bot - h + 1, bot]
    xs = sorted(prof)
    T = [int(math.floor(prof[x][0] + 0.5)) for x in xs]; B = [int(math.floor(prof[x][1] + 0.5)) for x in xs]
    pk = min(range(len(T)), key=lambda i: T[i])            # clean staircase: back rises to its peak and falls after it
    for i in range(1, pk + 1): T[i] = min(T[i], T[i - 1])
    for i in range(len(T) - 2, pk - 1, -1): T[i] = min(T[i], T[i + 1])
    flat = [i for i, b in enumerate(B) if b == max(B)]      # belly: falls to the floor and stays there (no bumps)
    if flat:
        a, b = flat[0], flat[-1]
        for i in range(1, a + 1): B[i] = max(B[i], B[i - 1])
        for i in range(len(B) - 2, b - 1, -1): B[i] = max(B[i], B[i + 1])
        for i in range(a, b + 1): B[i] = max(B)
    cr.prof = {x: (t, max(t + 1, bb)) for x, t, bb in zip(xs, T, B)}
    cr.x0, cr.x1 = xs[0], xs[-1]
    return dict(x0=xs[0], x1=xs[-1], floor=fl)


def floor_pectoral(cr, u, length, h=2, lean=0.85, flut=0.0):
    """pectoral fan lying back along the floor (sculpin / pleco / loach): base at the lower flank at u, spreading back `length` px
    over the floor, `h` px tall at the base."""
    x = int(round(cr.x0 + u * (cr.x1 - cr.x0))); t, b = cr.prof[x]
    yb = b - 1
    pts = [(x + 1, yb - h), (x + 1, yb + 0.5), (x - length, yb + 0.5 + flut * 0.5), (x - length * lean, yb - h * 0.6 + flut)]
    px = _raster(cr.w, cr.h, pts)
    return dict(px={p: 1.0 for p in px if p not in cr.body}, col=(0, 0, 0))


# ---------------------------------------------------------------- crustaceans
def crab_leg(root, side, out, up, phase, floor, splay=1):
    """one crab walking leg seen front-on (bw amazon crab): from the carapace side `root` straight out by `out` px rising `up` px to
    the knee, then down to the floor (foot `splay` px further out); `phase` (-1..1) moves the knee a pixel (gait).  1 px line."""
    rx, ry = root
    kx = rx + side * (out + phase); ky = ry - up
    return crit.seg((rx, ry), (kx, ky), 1) | crit.seg((kx, ky), (kx + side * splay, floor), 1)


def antenna(root, length, ang, curve=0.0, step=1.0):
    """1 px antenna from root, angle in degrees from +x (up = negative y), bending by `curve` deg per px"""
    pts = []; x, y = root; a = math.radians(ang)
    for k in range(int(length / step)):
        x += math.cos(a) * step; y -= math.sin(a) * step; a += math.radians(curve)
        pts.append((int(round(x)), int(round(y))))
    return pts


# ---------------------------------------------------------------- snails
def shell_disc(cx, cy, rx, ry):
    """pixel set of an ellipse (snail shell / carapace dome)"""
    pts = set()
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0: pts.add((x, y))
    return pts


def shade_ball(pts, ramp, cx, cy, rx, ry, light=(-0.55, -0.65), outline=True):
    """colour a dome / shell set like the refs: lit top-left, darkest lower-right, outline = the darkest tone"""
    out = {}
    lx, ly = light; n = math.hypot(lx, ly); lx, ly = lx / n, ly / n
    for (x, y) in pts:
        dx, dy = (x - cx) / rx, (y - cy) / ry
        d = (dx * lx + dy * ly)                      # -1 lit .. +1 dark
        k = int(round((d + 1) / 2 * 3.6))
        out[(x, y)] = ramp[max(0, min(4, k))]
    if outline:
        for (x, y) in pts:
            if any(q not in pts for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))): out[(x, y)] = ramp[5]
    return out


def snail_foot(x0, x1, floor, thick=2, head_up=1):
    """flat creeping foot on the floor from x0 (tail) to x1 (head end, a little raised)"""
    pts = set()
    for x in range(x0, x1 + 1):
        t = (x - x0) / max(1, x1 - x0)
        th = thick if 0.08 < t < 0.9 else max(1, thick - 1)
        lift = head_up if t > 0.9 else 0
        for k in range(th): pts.add((x, floor - k - lift))
    return pts
