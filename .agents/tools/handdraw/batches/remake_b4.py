"""Remake v2, batch 4 (marsh swamp): northern pike, northern redbelly dace, northern snakehead, okefenokee pygmy sunfish,
paradise fish, rosy bitterling. Design card per species (Commons photos + anatomy + refs).  ms water: L33 C26 h129.  Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b2 import blotches
from remake_b3 import eye_at


# ---------------------------------------------------------------- northern pike 78x26
# photos: long torpedo (L/D ~6), flat duck-bill snout, olive-green body with rows of pale bean-shaped spots, cream belly, dorsal and
# anal far back opposite each other, forked tail; fins orange-olive with dark blotches.  refs: ac taimen (long body, spots in rows,
# coloured tail), bw dwarf pike cichlid (pike shape), ac lenok.  colour: olive-green L52 C26 h118 (+19), spots pale L76.
def northern_pike(f):
    W, H = 78, 26
    cr = Creature(W, H)
    body(cr, W, H, L=67, depth=10, m=0.38, ped=0.4, snout=0.28, top_k=0.5, a_tail=1.4, a_head=1.3, bot_tail=1.3, bot_head=1.5, yc=13)
    R = {'body': ramp(52, 26, 118, hue_drift=-8), 'pale': ramp(76, 20, 96), 'belly': ramp(74, 16, 92)}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: v > 0.7 or (v > 0.62 and (x + y) % 2 == 0))
    rnd = random.Random(401)
    for row, (v0, ph) in enumerate(((0.22, 0), (0.4, 2), (0.56, 1))):          # pale bean spots in staggered rows
        x = at(cr, 0.06) + ph
        while x < at(cr, 0.84):
            y = ypos(cr, x, v0 + rnd.uniform(-0.04, 0.04)); w = rnd.choice((2, 2, 3))
            P.mark([(x + k, y) for k in range(w)], 0, name='pale')
            x += w + rnd.choice((2, 3))
    P.mark(gill_arc(cr, 0.84), 1)
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 2, hx('d8b040'))
    org, dot = (lch(56, 34, 62), lch(62, 30, 66)), lch(34, 16, 70)
    fins = [fp.tail(cr, 8, 6.5, 'forked', bend=BEND[f] * 0.8, fork=0.45),
            fp.edge(cr, 0.1, 0.24, 5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.1, 0.24, 4.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.46, 4, width=2, angle=55, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=62, flut=-FL[f])]
    for i in range(3): fins[i]['fx'] = dict(col=org[0], tip=org[1], rays='sparse', every=2, ray_dl=10, rim='none', alpha=(210, 186), spots=(dot, 3, 2, 1))
    for i in (3, 4): fins[i]['fx'] = dict(col=org[0], tip=org[1], rays='none', rim='none', alpha=(212, 188))
    return cr.render(fins)


# ---------------------------------------------------------------- northern redbelly dace 36x24
# photos: slim minnow (L/D ~4.2), olive back, TWO dark lateral stripes (a thin upper one, a broader lower one from snout to tail),
# bright red belly below the lower stripe in breeding colour, yellow fins.  refs: pf neon tetra (stripes + red lower body),
# danio (fine stripes on a slim body).  colour: olive-gold L70 C24 h95, stripes a near-black ramp, belly red C52 (the focal point).
def northern_redbelly_dace(f):
    W, H = 36, 24
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=8, m=0.48, ped=0.4, snout=0.3, top_k=0.52, a_tail=1.3, a_head=1.6, bot_tail=1.3, bot_head=1.8, yc=12)
    R = {'body': ramp(64, 26, 92, hue_drift=-8), 'gold': ramp(78, 34, 88), 'dark': ramp(28, 8, 100, Ls=[28, 22, 16, 11, 8, 6]),
         'red': ramp(56, 56, 34, hue_drift=-4)}
    P = Paint(cr, R)
    up = line_fit(cr, at(cr, 0.1), at(cr, 0.84), 0.22)
    lo = line_fit(cr, at(cr, 0.02), at(cr, 0.92), 0.5)
    lo_y = {x: y for x, y in lo}
    up_y = {x: y for x, y in up}
    P.region('gold', lambda x, y, v: x in lo_y and x in up_y and up_y[x] < y < lo_y[x])
    P.mark([p for i, p in enumerate(up) if i % 7 != 3], 1, name='dark')          # thin upper stripe, broken into dashes
    P.mark(lo, 0, name='dark')
    P.region('red', lambda x, y, v: x in lo_y and y > lo_y[x] and at(cr, 0.12) <= x <= at(cr, 0.8))
    P.top_rim(1); P.belly((1,), frac=0.26, below={x: y for x, y in lo})
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 2, hx('c8a050'))
    yel = (lch(76, 40, 90), lch(82, 32, 92))
    fins = [fp.tail(cr, 6, 4.5, 'forked', bend=BEND[f] * 0.8, fork=0.45),
            fp.edge(cr, 0.4, 0.52, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.3, 3.5, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.44, 3, width=2, angle=55, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=yel[0], tip=yel[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(206, 182))
    return cr.render(fins)


# ---------------------------------------------------------------- northern snakehead 62x24
# photos: long cylindrical body (L/D ~6), flat snake-like head, very long low dorsal and anal fins along most of the body, rounded
# tail; tan to brown with large dark irregular blotches (python-like saddles above, a second row below), pale belly.
# refs: bw arowana (long dorsal / anal reaching the tail), ac burbot (blotches, long fins), bw knifefish (long body).
# colour: tan L64 C24 h82, blotches a dark brown ramp L32.  fins: tan with dark dots, rounded tail.
def northern_snakehead(f):
    W, H = 62, 24
    cr = Creature(W, H)
    body(cr, W, H, L=52, depth=9, m=0.45, ped=0.5, snout=0.45, top_k=0.5, a_tail=1.2, a_head=2.0, bot_tail=1.2, bot_head=1.8, yc=12)
    R = {'body': ramp(64, 24, 82, hue_drift=-10), 'blot': ramp(32, 16, 70, Ls=[32, 26, 20, 15, 10, 6])}
    P = Paint(cr, R)
    rnd = random.Random(403)
    pts = []
    x = at(cr, 0.06)
    while x < at(cr, 0.82):                                                    # saddles on the back + a broken lower row
        w = rnd.choice((3, 4, 5)); t, b = cr.prof[x]
        for dx in range(w):
            if x + dx not in cr.prof: continue
            tt, bb = cr.prof[x + dx]
            for y in range(tt + 1, tt + 1 + int((bb - tt) * rnd.uniform(0.38, 0.5))): pts.append((x + dx, y))
        xl = x + rnd.choice((1, 2))
        for dx in range(rnd.choice((2, 3))):
            if xl + dx in cr.prof: pts += [(xl + dx, ypos(cr, xl + dx, 0.62)), (xl + dx, ypos(cr, xl + dx, 0.7))]
        x += w + rnd.choice((2, 3))
    P.mark(pts, 0, name='blot')
    xe = at(cr, 0.92); P.mark([(xe - k, ypos(cr, xe - k, 0.5) + (k // 3)) for k in range(5)], 0, name='blot')   # dark streak behind the eye
    P.top_rim(1); P.belly((2, 1), frac=0.24)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.93, 2, hx('d8a040'))
    mem, tip, dot = lch(62, 22, 80), lch(68, 18, 82), lch(32, 16, 70)
    fins = [fp.tail(cr, 7, 5.5, 'rounded', bend=BEND[f] * 0.7),
            fp.edge(cr, 0.04, 0.74, 3.5, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.04, 0.5, 3, 'low', up=False, lean=0.3, flut=-FL[f]),
            fp.blade(cr, 0.76, 3, width=2, angle=55, flut=FL[f])]
    for fn in fins[:3]: fn['fx'] = dict(col=mem, tip=tip, rays='sparse', every=2, ray_dl=10, rim='dark', rim_dl=8, alpha=(210, 186), spots=(dot, 3, 2, 1))
    fins[3]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(210, 188))
    return cr.render(fins)


# ---------------------------------------------------------------- okefenokee pygmy sunfish 30x24
# photos: tiny chunky fish (L/D ~2.5), almost black navy body speckled with bright blue iridescent flecks, large rounded dorsal and
# anal fins and a rounded tail, dark with blue spots and a bright blue edge.  refs: pf ram (blue spots), pf scarlet badis (small
# chunky body, rounded fins with coloured edges), bw discus (cyan rim).  colour: navy L28 C14 h260 (dark species), blue L66 C34.
def okefenokee_pygmy_sunfish(f):
    W, H = 30, 24
    cr = Creature(W, H)
    body(cr, W, H, L=21, depth=9, m=0.48, ped=0.42, snout=0.36, top_k=0.55, a_tail=1.3, a_head=1.7, bot_tail=1.4, bot_head=1.8, yc=12)
    R = {'body': ramp(30, 14, 260, Ls=[30, 24, 19, 14, 10, 6]), 'blue': ramp(66, 34, 238)}
    P = Paint(cr, R)
    for x in range(at(cr, 0.08), at(cr, 0.86)):
        t, b = cr.prof[x]
        for y in range(t + 1, b - 1):
            if (x * 2 + y * 3) % 5 == 0: P.mark([(x, y)], 0, name='blue')
    P.top_rim(1); P.belly((1,), frac=0.2)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 3, hx('6aa0d8'))
    dk, blue = (lch(30, 14, 260), lch(36, 12, 260)), lch(66, 34, 238)
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=BEND[f] * 0.8),
            fp.edge(cr, 0.16, 0.52, 6, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.4, 5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.62, 4, width=2, angle=40, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=dk[0], tip=dk[1], rays='none', rim=blue, alpha=(222, 204), spots=(blue, 2, 2, 1))
    return cr.render(fins)


# ---------------------------------------------------------------- paradise fish 46x30
# photos: elongate (L/D ~3.3), body crossed by alternating red-orange and blue-turquoise bars, blue-grey head with a dark gill
# spot, long dorsal and anal fins red with blue edges, a deeply forked lyre tail with long red filaments, a thin white-blue pelvic
# filament.  refs: pf dwarf gourami (red / blue bars, pelvic filament), pf boesemani (two colours, coloured rims), pf congo
# (long rays).  colour: red L56 C50 h40 / blue L54 C26 h220 (pf-like ornamental, ~2x the water chroma).
def rear_fin(cr, u0, u1, h, up=True, reach=6, flut=0.0):
    """anabantoid dorsal / anal: low at the front, rising toward the rear into a pointed tip that reaches back over the tail."""
    a, b = at(cr, u1), at(cr, u0); d = -1 if up else 1
    yb = lambda x: cr.prof[x][0] + 1 if up else cr.prof[x][1] - 1
    base = [(x, yb(x)) for x in range(a, b - 1, -1)]
    free = [(x + 0.4 * (a - x) / max(1, a - b), yb(x) + d * (1 + (h - 1) * ((a - x) / max(1, a - b)) ** 1.3)) for x in range(a, b - 1, -1)]
    tip = (b - reach, yb(b) + d * (h + 1) + flut)
    poly = base + [(b - 1, yb(b) + d), tip] + free[::-1]
    px = fp._raster(cr.w, cr.h, poly)
    return dict(px={p: 1.0 for p in px if p not in cr.body}, col=(0, 0, 0))


def paradise_fish(f):
    W, H = 46, 30
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=10, m=0.5, ped=0.4, snout=0.3, top_k=0.5, a_tail=1.4, a_head=1.5, bot_tail=1.4, bot_head=1.6, yc=14)
    R = {'body': ramp(56, 50, 40, hue_drift=-4), 'blue': ramp(54, 26, 220), 'head': ramp(58, 14, 230)}
    P = Paint(cr, R)
    x = at(cr, 0.06); k = 0
    while x < at(cr, 0.76):                                                    # alternating blue bars (red is the ground)
        w = 2 if k % 2 == 0 else 1
        for dx in range(w): P.region('blue', lambda xx, y, v, xb=x + dx: xx == xb + (1 if v > 0.55 else 0))
        x += 3 + (k % 2); k += 1
    P.region('head', lambda xx, y, v: xx >= at(cr, 0.8))
    xg = at(cr, 0.82); P.mark([(xg, ypos(cr, xg, 0.45)), (xg, ypos(cr, xg, 0.55)), (xg - 1, ypos(cr, xg, 0.5))], 3)
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.9, 3, hx('d04030'))
    red, rtip, blue = lch(48, 46, 36), lch(54, 42, 40), lch(62, 30, 220)
    fins = [fp.tail(cr, 10, 7, 'lyre', bend=BEND[f] * 0.9),
            rear_fin(cr, 0.06, 0.52, 6, reach=7, flut=FL[f]),
            rear_fin(cr, 0.06, 0.64, 6, up=False, reach=8, flut=-FL[f]),
            fp.blade(cr, 0.7, 4, width=1, angle=30, flut=FL[f])]
    xt = cr.x0 - 10; t0, b0 = cr.prof[cr.x0]; yc0 = (t0 + b0) / 2
    fp.filament(fins[0], (xt + 1, yc0 - 7 + BEND[f] * 0.9), (xt - 2, yc0 - 9 + BEND[f]))
    fp.filament(fins[0], (xt + 1, yc0 + 7 + BEND[f] * 0.9), (xt - 2, yc0 + 9 + BEND[f]))
    xp = at(cr, 0.7); yp = cr.prof[xp][1]
    fp.filament(fins[3], (xp - 2, yp + 3), (xp - 6, yp + 7 + FL[f]))
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(214, 192), fil_col=red, fil_a=230)
    for i in (1, 2): fins[i]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=10, rim=blue, alpha=(214, 192), spots=(blue, 3, 3, 2))
    fins[3]['fx'] = dict(col=lch(80, 12, 220), tip=lch(84, 10, 220), rays='none', rim='none', alpha=(220, 200), fil_col=lch(82, 14, 220), fil_a=220)
    return cr.render(fins)


# ---------------------------------------------------------------- rosy bitterling 36x24
# photos: small compressed carp (L/D ~2.7), silver body with a rosy-pink iridescent sheen, a short blue-green stripe toward the
# tail, red upper eye, pink-red dorsal and anal fins with darker edges in breeding males.  refs: bw diamond tetra (iridescent
# pale body + bright pixels), pf congo (silver + one coloured accent).  colour: rose-silver L78 C16 h18, stripe teal.
def rosy_bitterling(f):
    W, H = 36, 24
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=10, m=0.46, ped=0.32, snout=0.28, top_k=0.55, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7, yc=12)
    R = {'body': ramp(78, 16, 18, hue_drift=6), 'teal': ramp(62, 22, 200), 'hi': ramp(88, 10, 20)}
    P = Paint(cr, R)
    P.mark(scale_pts(cr, at(cr, 0.12), at(cr, 0.72), 0.22, 0.58, dx=4, dy=3, shape=((0, 0),)), 0, name='hi')
    P.mark(scale_pts(cr, at(cr, 0.12), at(cr, 0.72), 0.22, 0.62, dx=4, dy=3, shape=((1, 1),)), 1)
    P.mark(line_fit(cr, at(cr, 0.03), at(cr, 0.42), 0.5), 0, name='teal')
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((3, 2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 3, hx('d84a40'))
    rose, clear = (lch(58, 40, 18), lch(64, 34, 22)), (lch(78, 10, 20), lch(84, 8, 20))
    fins = [fp.tail(cr, 6, 5, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.edge(cr, 0.34, 0.6, 5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.14, 0.36, 4, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=55, flut=FL[f])]
    fins[0]['fx'] = dict(col=clear[0], tip=clear[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(190, 164))
    for i in (1, 2): fins[i]['fx'] = dict(col=rose[0], tip=rose[1], rays='lines', every=2, ray_dl=10, rim=lch(30, 20, 20), alpha=(212, 190))
    fins[3]['fx'] = dict(col=rose[0], tip=rose[1], rays='none', rim='none', alpha=(206, 182))
    return cr.render(fins)


SPECIES = {
    'ms_northern_pike_swim_78x26_4f.png': (northern_pike, 78, 26, 1),
    'ms_northern_redbelly_dace_swim_36x24_4f.png': (northern_redbelly_dace, 36, 24, 1),
    'ms_northern_snakehead_swim_62x24_4f.png': (northern_snakehead, 62, 24, 1),
    'ms_okefenokee_pygmy_sunfish_swim_30x24_4f.png': (okefenokee_pygmy_sunfish, 30, 24, 1),
    'ms_paradise_fish_swim_46x30_4f.png': (paradise_fish, 46, 30, 1),
    'ms_rosy_bitterling_swim_36x24_4f.png': (rosy_bitterling, 36, 24, 1),
}
