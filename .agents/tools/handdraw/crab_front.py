"""crab_front.py - true crabs seen FRONT-ON, the way the installed cs pantanal crab (sp_d.pantanal_crab) is built, as a reusable module.

Recipe (read off sp_d.pantanal_crab, the crab Khoi likes):
  * carapace = a wide low oval via cr.shape() (x, top, bottom), shaded top -> bottom with cr.shade() (dark back, lit band, dark
    underside), a fine fixed texture() and 2 short groove marks; it is the only part that gets the outline pass.
  * eyes = two short stalks on the front rim: stalk / dark pupil / pale tip, lifting by 1 px in some idle frames (alert).
  * legs = 4 per side, mirrored: a THICK upper segment (2 px: colour + its dark under-row) going up-out from the carapace side to a
    knee, then a segment straight down to the FLOOR row, thick for its upper 60 % and a 1 px tip.  Legs alternate a lighter and a
    darker tone (front / back pair) so the four read separately; in 'move' the feet step +-1 px in alternating pairs.
  * claws = two big PALMS (5 x 3: light top row, mid, dark bottom, corners cut) held in front of the carapace's lower edge,
    fingers pointing to the middle with a dark (or pale) tip, each palm ringed by a dark outline; 'wave' lifts both palms 0-1-3-1 px,
    idle frame 2 opens the fingers.
Everything is placed in absolute pixels and mirrored about the canvas centre (x -> W-1-x), as in the original."""
import sys as _sys, os as _os; _sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'batches'))
import math
from pfdraw import *
from sp_c import line


def front_crab(f, mode, S):
    """S: spec dict - W, H, shape (list of (x, top, bot) for the full carapace), car (back, mid, low) rgb, tex (dens, seed),
    grooves [(x, y)], eyes (x_left, y_stalk), legs: start (x, y0), knees [(x, y)] x4, feet [x] x4, leg (light rgb, dark rgb) for the
    two alternating pairs ((l1, d1), (l2, d2)); claw: x0 (left palm), y (top row), cols (light, mid, dark), tip rgb, ring rgb,
    hair (optional rgb: mitten fuzz under the palm)."""
    W, H = S['W'], S['H']; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    cr.shape(S['shape'])
    back, mid, low = S['car']
    cr.shade([(0, back), (0.3, mid), (0.8, low)], light=[(0, 0.95), (0.12, 1.1), (0.4, 1.0), (0.75, 0.9)])
    dens, seed = S.get('tex', (7, 39))
    texture(cr, region=(0.1, 0.7), dens=dens, dark=0.86, seed=seed)
    cr.mark_rel(S.get('grooves', []), 18, 1.0)
    cr.eye = None
    a = lambda c: tuple(c[:3]) + (255,)
    ph = [0, 1, 0, -1][f] if mode == 'move' else 0

    # legs
    legs = []
    (l1, d1), (l2, d2) = S['leg']
    sx, sy = S['legs']['start']
    for i in range(4):
        dx = ph if i % 2 == 0 else -ph
        lc, dc = (a(l1), a(d1)) if i % 2 else (a(l2), a(d2))
        k = S['legs']['knees'][i]
        for (x, y) in line((sx, sy + i), k):
            legs += [(x, y, lc), (x, y + 1, dc)]
        dn = line(k, (S['legs']['feet'][i] + dx, floor))
        for j, (x, y) in enumerate(dn):
            legs.append((x, y, lc))
            if j < len(dn) * 0.6: legs.append((x - 1, y, dc))
        for (x, y) in S['legs'].get('hair', {}).get(i, []):              # optional setae (mitten crab legs)
            legs.append((x, y, a(S['legs']['hair_col'])))
    for (x, y, c) in legs:
        cr.extra.append((x, y, c)); cr.extra.append((mir(x), y, c))

    # claws
    lift = [0, 1, 3, 1][f] if mode == 'wave' else 0
    cl, cm, cd = S['claw']['cols']; tip = S['claw']['tip']; cy = S['claw']['y']
    def palm(side):
        x0 = S['claw']['x0'] if side < 0 else mir(S['claw']['x0']) - 4
        pts = []
        for dx in range(5):
            for dy in range(3):
                if dx in (0, 4) and dy != 1: continue
                pts.append((x0 + dx, cy + dy, cl if dy == 0 else cm if dy == 1 else cd))
        xi = x0 + 5 if side < 0 else x0 - 1
        xt = xi + (1 if side < 0 else -1)
        o = 1 if (mode == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, cm), (xi, cy + 2, cd), (xt, cy - o, tip), (xt, cy + 2, tip)]
        hair = []
        if S['claw'].get('hair'):                                          # mitten: a fringe of fuzz under and around the palm
            for dx in range(-1, 6):
                if (dx + f) % 2 == 0: hair.append((x0 + dx, cy + 3, S['claw']['hair']))
            hair += [(x0 - 1, cy + 1, S['claw']['hair']) if side < 0 else (x0 + 5 + 1, cy + 1, S['claw']['hair'])]
        return [(x, y - lift, c) for (x, y, c) in pts], [(x, y - lift, c) for (x, y, c) in hair]
    for side in (-1, 1):
        pts, hair = palm(side); P_ = {(x, y) for (x, y, _) in pts}
        ring = {(x + dx, y + dy) for (x, y) in P_ for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} - P_
        for (x, y) in ring:
            if 0 <= y < floor: cr.extra.append((x, y, a(S['claw']['ring'])))
        for (x, y, c) in hair:
            if 0 <= y < floor: cr.extra.append((x, y, a(c)))
        for (x, y, c) in pts: cr.extra.append((x, y, a(c)))

    # eyes on short stalks (idle: lift and drop)
    up = 1 if (mode == 'idle' and f in (1, 2)) else 0
    ex0, ey = S['eyes']; stalk = a(S.get('stalk', d1))
    for ex in (ex0, mir(ex0)):
        cr.extra += [(ex, ey, stalk), (ex, ey - 1 - up, stalk), (ex, ey - 1 - up, (24, 16, 12, 255)), (ex, ey - 2 - up, (238, 226, 210, 255))]
    return cr.render([])
