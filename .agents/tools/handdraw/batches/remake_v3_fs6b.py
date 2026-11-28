"""Remake v3, forest stream batch 6b - the two salamanders, drawn on their own with salamander.py (Khoi 25 Nov 2026: no earlier
species is a trustworthy reference for them; the first pass, built with the fish silhouette tools, read as logs - no suppleness).
Anatomy from field guides and photos (Missouri Dept. of Conservation, Illinois Natural History Survey, AmphibiaWeb, Animal
Diversity Web, 25 Nov 2026):
- hellbender: body and head flattened top-to-bottom (a low side profile), a broad flat head widest at the jowls, tiny lidless eyes
  on top, a single gill slit, a loose wrinkled skin FOLD along each flank and flaps on the rear edge of the legs, a TAIL compressed
  side-to-side into a keeled paddle, short stout legs, 4 toes in front, 5 behind, webbed; grey- to red-brown with darker blotches.
- mudpuppy: stout, a flattened head widest behind the eyes, a BLUNT squarish snout, a dark stripe from the snout through the eye
  to the gills, three BUSHY maroon external GILLS behind the head, rusty brown with scattered blue-black spots, faint costal
  grooves, a pale grey belly, a short paddle tail finned above and below (the fins stop at the body), 4 toes on every foot.
Side view, 'move' sheets (rows move + idle): the belly on the floor row, sprawled stub legs, a slow wave down the tail.
usage: python remake_v3_fs6b.py  -> sheets in hd_paths.OUT

SUPERSEDED for install (Khoi, 25 Nov 2026): the approved hellbender (48x14) and mudpuppy (40x16) were hand-placed cluster by cluster
in Aseprite (anatomy layers, v3 ramps, tags move / idle at 0.12 s) - sources in Claude outputs/salamander_aseprite/
(fs_hellbender.aseprite, fs_mudpuppy.aseprite, build_salamanders.lua).  Install those sheets and .aseprite files; this module and
salamander.py stay as the spine study that led to them."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import C
from pfdraw import EYE_W, EYE_K, darken_lab
from salamander import Spine, sweep, paint, limb, compose

# Khoi 25 Nov (2nd pass): the first spine pass stood them on raised legs with a whip tail and a pale flank stripe - a LAND
# lizard's posture.  These are fully aquatic bottom salamanders: a flattened body low over the bed, short sprawled legs, a tall
# side-compressed PADDLE tail with a rounded end, a slow wave down the tail.
# Khoi 25 Nov (3rd pass, the turtle rules): only the two NEAR legs, the feet 1-2 px BELOW the belly line with the belly raised
# between them (a clear gap under the body), the front leg angled forward, the hind leg back; the tail a smooth paddle that
# continues the back line (no stepped fin, no hooked tip); the back line dips 1 px at the neck to part the head from the body.
# hellbender: no white eye pixel standing out of the flat head, a wavy wrinkled flank fold; mudpuppy: the gills low (2-3 px over
# the back), swept back at ~40 deg, sparse and feathery; the spots irregular in height and size.


def place(rows, x0, y0, pal, shift_row=None, shift=0):
    out = {}
    for r, line_ in enumerate(rows):
        dx = shift if shift_row is not None and r >= shift_row else 0
        for c, ch in enumerate(line_):
            if ch != '.': out[(x0 + c + dx, y0 + r)] = pal[ch]
    return out


def blob(sp, s, v, r, val, out):
    cx, cy = sp.point(s, v)
    for x in range(cx - 2, cx + 3):
        for y in range(cy - 2, cy + 3):
            if math.hypot(x - cx, y - cy) <= r: out[(x, y)] = val


def wave(f, md):
    """slow travelling wave down the paddle (A-B-A-C): small offsets, the tip never hooks"""
    k = 1.0 if md == 'move' else 0.5
    ph = [0, 1, 0, -1][f] * k
    return 0.15 * ph, -0.45 * ph, 0.6 * ph


def ripple(sp, s0, s1, v, seed):
    """a wrinkled line along the flank: a random walk of +-1 px, smoothed so it never jumps 2"""
    rnd = random.Random(seed); pts = []; off = 0; last = None
    n = int((s1 - s0) * sp.length)
    for i in range(n + 1):
        x, y = sp.point(s0 + (s1 - s0) * i / n, v)
        if last is None or x != last:
            off = max(-1, min(1, off + rnd.choice((-1, 0, 0, 1))))
            pts.append((x, y + off)); last = x
    return pts


# ------------------------------------------------------------------------------------------------ hellbender 48x12
HB = {'K': C(26, 10, 56), 'D': C(36, 14, 58), 'M': C(44, 16, 58), 'L': C(50, 18, 58), 'T': C(60, 12, 62)}
HB_FRONT = [".MLLM.",              # joins the lower flank
            "..KLMK",              # forearm angled forward
            "..TDTDT"]             # toes spread forward on the bed (the foot paddles +-1 px)
HB_HIND = [".MLLM.",
           "KMLK..",               # shank angled back
           "TDTDT."]               # toes spread back


def hellbender(f, md='move'):
    W, H = 48, 12; fl = H - 1
    p = [0, 1, 0, -1][f] if md == 'move' else 0
    a, b, c = wave(f, md)
    sp = Spine([(1, 6.4 + c), (6, 6.2 + b), (12, 6.4 + a), (18, 6.9), (26, 7.0), (33, 7.0), (37, 7.0), (40, 7.1), (43, 6.9), (46.5, 7.2)],
               [(0, 0.8, 0.8), (0.06, 1.5, 1.3), (0.14, 2.1, 1.7), (0.24, 2.2, 1.8), (0.32, 2.0, 2.0), (0.42, 1.9, 2.1),
                (0.55, 1.9, 1.7), (0.66, 1.9, 2.1), (0.74, 1.8, 2.0), (0.8, 1.2, 1.9), (0.87, 1.8, 2.1), (0.95, 1.4, 1.6), (1.0, 0.8, 0.9)])
    m = sweep(sp, W, H)
    marks = {}
    rnd = random.Random(41)
    for s in [0.12 + 0.1 * k for k in range(8)]:                                             # soft dark mottling
        blob(sp, s + rnd.uniform(-0.02, 0.02), rnd.uniform(0.22, 0.45), rnd.choice((1.2, 1.5, 1.8)), -1, marks)
    for (x, y) in ripple(sp, 0.36, 0.77, 0.58, 7):                                           # wrinkled skin fold (wavy, body colour)
        marks[(x, y)] = 1; marks[(x, y + 1)] = -1
    body = paint(m, lambda s, v, x, y: (50, 18, 58), marks)
    ex, ey = sp.point(0.93, 0.4); body[(ex, ey)] = EYE_K                                       # tiny eye, inside the flat head
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: for s in [0.9 + 0.01 * k for k in range(10)]: body[sp.point(s, 0.78)] = C(26, 10, 56)          # wide mouth
    body[sp.point(0.84, 0.55)] = C(28, 10, 56)                                                     # gill slit
    sx, _ = sp.point(0.74, 1.0); hx, _ = sp.point(0.4, 1.0)
    legs = place(HB_FRONT, sx - 2, 9, HB, 2, p); legs.update(place(HB_HIND, hx - 3, 9, HB, 2, -p))
    return compose(W, H, [body, legs])


# ------------------------------------------------------------------------------------------------ mudpuppy 40x14
GILL, GILL_L, GILL_D = C(40, 50, 30), C(52, 48, 36), C(28, 36, 26)
MP = {'K': C(30, 14, 50), 'D': C(40, 22, 54), 'M': C(48, 24, 54), 'L': C(54, 26, 54), 'T': C(64, 14, 60)}
MP_FRONT = [".MLLM.", "..KLMK", "..TDTDT"]
MP_HIND = [".MLLM.", "KMLK..", "TDTDT."]


def gill(x0, y0, sway):
    """one gill swept back at ~40 deg from the side of the neck, 2-3 px over the back: a thin maroon rachis with sparse light /
    dark filaments - soft and feathery, not a solid horn"""
    out = {}
    pts = [(0, 0), (-1, -1), (-2, -1), (-3, -2), (-4, -3)]
    for i, (dx, dy) in enumerate(pts):
        x, y = x0 + dx + (sway if i >= 3 else 0), y0 + dy
        out[(x, y)] = GILL_D if i == 0 else GILL
        if i in (1, 3): out[(x, y - 1)] = GILL_L
        if i == 2: out[(x, y + 1)] = GILL_D
    return out


def mudpuppy(f, md='move'):
    W, H = 40, 14; fl = H - 1
    p = [0, 1, 0, -1][f] if md == 'move' else 0
    a, b, c = wave(f, md)
    w = [0, 1, 0, -1][f]
    sp = Spine([(1, 8.6 + c), (4.5, 8.3 + b), (9, 8.5 + a), (13, 8.9), (19, 9.0), (26, 9.0), (31, 8.9), (35, 8.8), (39, 9.0)],
               [(0, 0.9, 0.9), (0.08, 1.8, 1.5), (0.18, 2.5, 2.0), (0.28, 2.4, 2.1), (0.36, 2.3, 2.3), (0.55, 2.4, 2.0),
                (0.7, 2.3, 2.3), (0.79, 1.6, 2.1), (0.87, 2.2, 2.3), (0.95, 2.0, 2.0), (1.0, 1.6, 1.5)])
    m = sweep(sp, W, H)
    marks, fixed = {}, {}
    rnd = random.Random(43)
    s = 0.2
    while s < 0.8:                                                                              # blue-black spots, irregular
        x, y = sp.point(s, rnd.uniform(0.24, 0.64)); fixed[(x, y)] = C(26, 14, 262)
        if rnd.random() < 0.35: fixed[(x, y + 1)] = C(26, 14, 262)                                      # some spots 2 px
        s += rnd.uniform(0.035, 0.08)
    for s_ in [0.46 + 0.08 * k for k in range(3)]:                                             # a few faint costal grooves
        for v in [0.5 + 0.05 * j for j in range(4)]: marks[sp.point(s_, v)] = -1
    for s_ in [0.8 + 0.01 * k for k in range(20)]: fixed[sp.point(s_, 0.42)] = C(28, 14, 50)     # snout - eye - gill stripe
    for s_ in [0.03 + 0.01 * k for k in range(22)]: marks[sp.point(s_, 0.04)] = 1              # thin pale fin rim on the paddle
    body = paint(m, lambda s, v, x, y: (54, 26, 54) if v < 0.74 else (62, 8, 70), marks, fixed)
    ex, ey = sp.point(0.93, 0.42); body[(ex, ey)] = EYE_K; body[(ex, ey - 1)] = C(72, 14, 60)
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: for s_ in [0.92 + 0.01 * k for k in range(8)]: body[sp.point(s_, 0.82)] = C(28, 12, 50)        # mouth
    g = {}
    for k, s_ in enumerate((0.84, 0.81, 0.78)):
        x0, y0 = sp.point(s_, 0.3); g.update(gill(x0, y0, (w > 0) if k % 2 else -(w > 0)))
    sx, _ = sp.point(0.74, 1.0); hx, _ = sp.point(0.38, 1.0)
    legs = place(MP_FRONT, sx - 2, 11, MP, 2, p); legs.update(place(MP_HIND, hx - 3, 11, MP, 2, -p))
    return compose(W, H, [body, legs, g])


SPECIES = {
    'fs_hellbender_move_48x12_4f.png': (hellbender, 48, 12, 2),
    'fs_mudpuppy_move_40x14_4f.png': (mudpuppy, 40, 14, 2),
}
NEW_SPECIES = ('fs_mudpuppy_move_40x14_4f.png',)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
