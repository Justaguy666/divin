"""Remake v2, batch 7 (marsh swamp, non-fish walkers): axolotl, chinese fire-bellied newt, great crested newt (the tiger frog was
replaced by the clown featherback, remake_b8).  Torso = benthic.flat_body (belly 2 px above the floor, legs reach it).  Torso from shapes.body(); limbs, gills, webbing from crit.py (shaded
pixel sets painted after the outline).  Design cards per species (Commons photos + anatomy + refs).  ms water: L33 C26 h129."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
import crit
from benthic import flat_body
from remake_b1 import line_fit, gill_arc
from remake_b2 import blotches

S4 = (0.0, 0.5, 1.0, 0.5)           # swim-kick phase per frame


def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def ribbon_fin(cr, u_top, u_bot, h, cap, bend=0.0):
    """newt / axolotl tail fin as ONE fold: above the body from u_top back to the tail, a rounded cap `cap` px past the tail tip,
    and below the body from the tail forward to u_bot; height tapers in at both front ends."""
    px = set(); span = max(1, cr.x1 - cr.x0)
    for x in range(cr.x0, cr.x1 + 1):
        u = (x - cr.x0) / span; t, b = cr.prof[x]
        if u <= u_top:
            ht = h * min(1.0, (u_top - u) / 0.14)
            for y in range(int(round(t - ht)), t): px.add((x, y))
        if u <= u_bot:
            hb = (h - 0.6) * min(1.0, (u_bot - u) / 0.14)
            for y in range(b + 1, int(round(b + hb)) + 1): px.add((x, y))
    t0, b0 = cr.prof[cr.x0]; yc = (t0 + b0) / 2.0; ry = (b0 - t0) / 2.0 + h - 0.3
    for x in range(cr.x0 - cap, cr.x0):
        k = (cr.x0 - x) / cap
        hh = ry * math.sqrt(max(0.0, 1 - k * k)); yo = bend * k
        for y in range(int(round(yc - hh + yo)), int(round(yc + hh + yo)) + 1): px.add((x, y))
    return dict(px={p: 1.0 for p in px if p not in cr.body and 0 <= p[0] < cr.w and 0 <= p[1] < cr.h}, col=(0, 0, 0))


def walk_legs(cr, R, x, by, f, sign=1, w=2, reach=1, toe_col=None, md='move'):
    """one near-side leg standing on the floor row: shoulder at (x, by-1), elbow back, hand forward with 3 toes on the floor"""
    sh = ((f + (0 if sign > 0 else 2)) % 4) / 4.0
    step = round(math.sin(sh * 2 * math.pi) * reach) if md == 'move' else 0          # idle: feet stay planted
    j = [(x, by - 1), (x - 1 + step, by + 1), (x + 1 + step, by + 2)]
    crit.over(cr, crit.chain(j, [w, w]), R['body'], top=1, mid=2, under=4)
    crit.dots(cr, {(x + 1 + step + k, by + 2) for k in (0, 1, 2)}, toe_col or R['body'][3])


# ---------------------------------------------------------------- axolotl 38x16 (move)
# photos (Ambystoma mexicanum): wide flat head with a broad rounded snout, tiny eyes set on top, THREE pairs of feathery external
# gills fanning back from behind the head (red-pink, each a stem with short filaments), a low continuous fin from the neck over the
# back and round the tail tip, four short limbs with long thin splayed toes, smooth pale pink-white skin (leucistic).
# refs: ac fat sculpin (wide head), bw festivum (soft pale body).  colour: pale pink L84 C12 h30; gills red-pink L60 C52 h14.
def axolotl(f, md='move'):
    W, H = 38, 16
    cr = Creature(W, H)
    flat_body(cr, W, H, L=33, depth=7, m=0.72, ped=0.3, snout=0.7, a_tail=1.8, a_head=2.6, chin=0.12, tail_lift=0.3,
              floor=H - 3, x_head=W - 3)
    R = {'body': ramp(84, 12, 30, hue_drift=-4), 'dark': ramp(56, 14, 24, Ls=[56, 48, 40, 32, 22, 12])}
    P = Paint(cr, R)
    rnd = random.Random(701)
    P.mark(blotches(cr, rnd, 5, 0.25, 0.75, 0.2, 0.6, sizes=((1, 1), (1, 1), (2, 1))), 1, name='dark')
    P.top_rim(1); P.belly((1,), frac=0.2)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.92); cr.eye = (x, cr.prof[x][0] + 1, None)
    # ONE continuous fin: from the neck over the back, round the tail tip and forward under the tail (photos: a single fold)
    fin = ribbon_fin(cr, 0.64, 0.46, 2.6, 4, bend=BEND[f] * 0.5)
    fin['fx'] = dict(col=lch(80, 14, 30), tip=lch(87, 10, 30), rays='none', rim='none', alpha=(186, 160))
    fins = [fin]
    # external gills, seen from the side: three feathery rami fanning from one root behind the eye - up-back, back, down-back -
    # the near-side set lies OVER the head / flank (drawn last), the far-side set peeks out behind it, darker
    g = ramp(62, 52, 14, Ls=[74, 66, 58, 50, 40, 28])
    xr = at(cr, 0.82); t, bt = cr.prof[xr]; yr = int(round((t + bt) / 2.0)) - 1
    sway = (0, 1, 0, -1)[f]
    # three feathery rami fanning back from behind the eye; each = a 1 px stem + a fringed feather line on its tail side
    rami = [(-2 + sway * 0.4, -6), (-6, -2 + sway * 0.4), (-4, 3)]
    far = [(-1 + sway * 0.4, -6), (-4, -4)]                                   # far-side gills peeking above the head, darker
    for dx, dy in far:
        for p in crit.seg((xr + 1, yr - 1), (xr + 1 + dx, yr - 1 + dy), 1):
            if p not in cr.body: crit.dots(cr, [p], g[3])
    for k, (dx, dy) in enumerate(rami):
        stem = sorted(crit.seg((xr, yr), (xr + dx, yr + dy), 1), key=lambda p: abs(p[0] - xr) + abs(p[1] - yr))
        crit.dots(cr, stem, g[2])
        for i, (x, y) in enumerate(stem[1:], 1):
            q = (x - 1, y) if abs(dy) > abs(dx) else (x, y - 1 if dy <= 0 else y + 1)       # feather on the tail / outer side
            if q not in stem: crit.dots(cr, [q], g[0] if (i + f) % 2 == 0 else g[1])
    crit.dots(cr, [(xr, yr), (xr + 1, yr), (xr, yr + 1)], g[3])                  # gill base
    for xx, sg in ((at(cr, 0.72), 1), (at(cr, 0.3), -1)):
        walk_legs(cr, R, xx, H - 3, f, sg, w=2, reach=1, md=md)
    return cr.render(fins)


# ---------------------------------------------------------------- chinese fire-bellied newt 32x12 (move)
# photos (Cynops orientalis): slim, tail as long as the body and flattened (a thin paddle), warty dark olive-brown back, the
# belly / throat / underside of tail and legs BRIGHT ORANGE-RED with black blotches, a rounded head.
# refs: bw sterbai cory (dark body, bright small accent), ac ohrid loach (spotted underside).
# colour: back olive-brown L38 C14 h80; underside orange-red L60 C56 h42 with black spots.
def chinese_fire_bellied_newt(f, md='move'):
    W, H = 32, 12
    cr = Creature(W, H)
    flat_body(cr, W, H, L=29, depth=6, m=0.7, ped=0.3, snout=0.6, a_tail=1.8, a_head=2.2, chin=0.14, tail_lift=0.3,
              floor=H - 3, x_head=W - 2)
    R = {'body': ramp(40, 14, 80, hue_drift=-6, Ls=[42, 35, 28, 21, 14, 7]), 'belly': ramp(60, 56, 42), 'spot': ramp(18, 8, 60, Ls=[18, 15, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: v > 0.5 and x > at(cr, 0.02))
    rnd = random.Random(702)
    P.mark(blotches(cr, rnd, 8, 0.1, 0.95, 0.56, 0.95, sizes=((1, 1), (2, 1))), 2, name='spot')
    P.top_rim(1); P.belly((1,), frac=0.14)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.92); cr.eye = (x, cr.prof[x][0] + 1, hx('d8b060'))
    for xx, sg in ((at(cr, 0.8), 1), (at(cr, 0.46), -1)):
        walk_legs(cr, R, xx, H - 3, f, sg, w=2, reach=1, toe_col=R['belly'][2], md=md)
    fin = ribbon_fin(cr, 0.42, 0.34, 1.4, 2, bend=BEND[f] * 0.6)                  # thin membranous edge of the tail paddle
    fin['fx'] = dict(col=lch(44, 12, 80), tip=lch(52, 10, 80), rays='none', rim='none', alpha=(200, 176))
    return cr.render([fin])


# ---------------------------------------------------------------- great crested newt 36x14 (move)
# photos (Triturus cristatus): dark brown-black warty back with fine pale speckles, a lateral row of white dots, the belly BRIGHT
# ORANGE-YELLOW with large black blotches, long tail.  refs: ac burbot (blotches on a dark body), bw sterbai cory (pale dots on dark).
# colour: back L28 C10 h70, belly L80 C60 h84.
def great_crested_newt(f, md='move'):
    W, H = 36, 14
    cr = Creature(W, H)
    flat_body(cr, W, H, L=33, depth=7, m=0.7, ped=0.3, snout=0.6, a_tail=1.8, a_head=2.2, chin=0.14, tail_lift=0.3,
              floor=H - 3, x_head=W - 2)
    R = {'body': ramp(30, 10, 70, Ls=[30, 25, 20, 15, 10, 6]), 'belly': ramp(82, 60, 84, hue_drift=-4),
         'spot': ramp(16, 6, 60, Ls=[16, 13, 10, 8, 6, 4]), 'dot': ramp(72, 6, 90)}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: v > 0.56 and x > at(cr, 0.02))
    rnd = random.Random(703)
    P.mark(blotches(cr, rnd, 9, 0.1, 0.95, 0.6, 0.98, sizes=((2, 1), (2, 2), (1, 1))), 2, name='spot')
    for x in range(at(cr, 0.08), at(cr, 0.9), 3):                            # a row of pale lateral dots
        P.mark([(x, ypos(cr, x, 0.44))], 0, name='dot')
    P.top_rim(1); P.belly((1,), frac=0.14)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.92); cr.eye = (x, cr.prof[x][0] + 1, hx('d8c050'))
    for xx, sg in ((at(cr, 0.8), 1), (at(cr, 0.48), -1)):
        walk_legs(cr, R, xx, H - 3, f, sg, w=2, reach=1, toe_col=R['belly'][2], md=md)
    fin = ribbon_fin(cr, 0.46, 0.36, 1.6, 2, bend=BEND[f] * 0.6)                  # tail fin fold (a pale line runs along it)
    fin['fx'] = dict(col=lch(36, 10, 70), tip=lch(46, 8, 70), rays='none', rim='none', alpha=(204, 180))
    return cr.render([fin])


SPECIES = {
    'ms_axolotl_move_38x16_4f.png': (axolotl, 38, 16, 2),
    'ms_chinese_fire_bellied_newt_move_32x12_4f.png': (chinese_fire_bellied_newt, 32, 12, 2),
    'ms_great_crested_newt_move_36x14_4f.png': (great_crested_newt, 36, 14, 2),
}
