"""Remake v2, batch 2 (marsh swamp): amur sleeper, asian swamp eel, banded killifish, black bullhead, blackbanded sunfish,
bluespotted sunfish. Same method as remake_b1: design card per species, real proportions (shapes), palette paint (pal),
polygon fins (finpoly) decided fin by fin from many bw / pf / ac fish.  ms water band: L33 C26 h129.  Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import adipose, pectoral_over
from marks import barbels
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px


def blotches(cr, rnd, n, u0, u1, v0, v1, sizes=((2, 2), (3, 2), (2, 1), (3, 3))):
    """irregular dark mottling (ac burbot): n blobs of a few px, kept apart from each other"""
    pts, cent = [], []
    tries = 0
    while len(cent) < n and tries < 400:
        tries += 1
        x = rnd.randint(at(cr, u0), at(cr, u1)); t, b = cr.prof[x]
        y = int(round(t + (b - t) * rnd.uniform(v0, v1)))
        if any(abs(x - cx) < 3 and abs(y - cy) < 3 for cx, cy in cent): continue
        w, h = rnd.choice(sizes); cent.append((x, y))
        for dx in range(w):
            for dy in range(h):
                if not (dx in (0, w - 1) and dy in (0, h - 1) and w > 2 and h > 2 and rnd.random() < 0.6): pts.append((x + dx, y + dy))
    return pts


# ---------------------------------------------------------------- amur sleeper 40x26
# photo: goby-like sleeper, big broad head with a wide mouth, round body tapering to a thick peduncle, muddy olive-brown with
# darker irregular blotches and small pale-gold flecks; two rounded dorsals, big rounded tail and pectorals with rows of dark dots.
# refs: ac burbot (irregular blotches on a muddy body), ac sculpins (big fan pectoral), bw eartheater / pf ram (dotted fins).
# colour: muddy olive-brown L56 C20 (natural, under the water chroma), +23 L.  fins: olive-brown +25 L, dotted bands.
def amur_sleeper(f):
    W, H = 40, 26
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=8, m=0.62, ped=0.5, snout=0.5, top_k=0.5, a_tail=1.3, a_head=2.4, bot_tail=1.3, bot_head=2.2, yc=13)
    R = {'body': ramp(56, 20, 78, hue_drift=-10), 'gold': ramp(70, 28, 84)}
    P = Paint(cr, R)
    rnd = random.Random(201)
    P.mark(blotches(cr, rnd, 9, 0.08, 0.8, 0.12, 0.7), 2)
    for k in range(7):
        x = at(cr, 0.12 + k * 0.1); P.mark([(x, ypos(cr, x, rnd.choice((0.55, 0.65, 0.72))))], 0, name='gold')
    P.mark(gill_arc(cr, 0.76), 1)
    P.top_rim(1); P.belly((3, 2, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.88); cr.eye = (x, cr.prof[x][0] + 2, hx('d0a040'))
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=BEND[f] * 0.7),
            fp.edge(cr, 0.5, 0.62, 3.5, 'rounded', lean=0.4),
            fp.edge(cr, 0.16, 0.44, 4, 'low', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.16, 0.4, 3.5, 'low', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 3, width=2, angle=50, flut=FL[f])]
    mem, tip, dot = lch(58, 18, 80), lch(64, 16, 82), lch(36, 14, 70)
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='none', rim='dark', rim_dl=8, alpha=(208, 186), bands=(dot, 2))
    for i in (1, 2): fins[i]['fx'] = dict(col=mem, tip=tip, rays='none', rim='dark', rim_dl=8, alpha=(206, 182), spots=(dot, 2, 2, 1))
    for i in (3, 4): fins[i]['fx'] = dict(col=mem, tip=tip, rays='sparse', every=2, ray_dl=10, rim='none', alpha=(206, 182))
    px_ = at(cr, 0.72)
    pectoral_over(cr, px_, ypos(cr, px_, 0.55), 5, 3, lch(60, 18, 80), rim=lch(40, 14, 70), a=190, flap=FL[f])
    return cr.render(fins)


# ---------------------------------------------------------------- asian swamp eel 58x16
# photo: true eel shape, smooth skin, olive-brown back over a yellow-tan belly, fine dark speckles, small eye, no paired fins;
# only a low skin fold on the last third, tail tapering to a point.  refs: bw black ghost knifefish (long body, minimal fins,
# value bands), ac burbot (fins folding into the tail).  colour: brown L54 C26 / belly yellow-tan L70 C28 (crisp region, dithered seam).
def asian_swamp_eel(f):
    W, H = 58, 16
    cr = Creature(W, H)
    body(cr, W, H, L=53, depth=6, m=0.66, ped=0.1, snout=0.6, top_k=0.5, a_tail=0.9, a_head=2.6, bot_tail=0.9, bot_head=2.4, yc=8,
         arch=1.0, arch_waves=2.0)                                              # a gentle S at rest: an eel, not a stick
    R = {'body': ramp(54, 26, 70, hue_drift=-8), 'belly': ramp(70, 28, 82, hue_drift=-8)}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: v > 0.62 or (v > 0.5 and (x + y) % 2 == 0))
    rnd = random.Random(202)
    P.mark([(x, ypos(cr, x, rnd.choice((0.2, 0.32, 0.44)))) for x in range(at(cr, 0.08), at(cr, 0.86), 3) if rnd.random() < 0.75], 2)
    P.top_rim(1); P.belly((2, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.95); cr.eye = (x, cr.prof[x][0] + 2, hx('e8d090'))
    # swamp eel fins (FishBase: no pectoral / pelvic fins; dorsal, caudal and anal confluent and reduced to a rayless skin fold):
    # ONE even 1 px fold from about a third of the body from the tail, along the back, round a flattened pointed tail blade and
    # back along the belly - no ripples. Motion: only the tail blade swings with the beat.
    xf = at(cr, 0.34)
    px = {}
    for x in range(cr.x0, xf + 1):
        t, b = cr.prof[x]
        px[(x, t - 1)] = 1.0; px[(x, b + 1)] = 1.0
    t0, b0 = cr.prof[cr.x0]; yc0 = (t0 + b0) / 2.0
    half = (b0 - t0) / 2.0 + 1
    for k in range(1, 6):                                           # flattened blade, narrowing to a point
        hh = half * (1 - k / 6.0)
        yy = yc0 + BEND[f] * 0.45 * k / 5.0
        for y in range(int(round(yy - hh)), int(round(yy + hh)) + 1): px[(cr.x0 - k, y)] = 1.0
    fold = dict(px=px, col=(0, 0, 0))
    fold['fx'] = dict(col=lch(58, 22, 72), tip=lch(62, 20, 74), rays='none', rim='none', alpha=(206, 182))
    fins = [fold]
    return cr.render(fins)


# ---------------------------------------------------------------- banded killifish 36x24
# photo: slender, flat head and back, up-turned mouth, olive-tan back over silvery sides with 12-20 thin dark bars (irregular,
# some broken), dorsal and anal set far back opposite each other, rounded tail, clear pale fins.
# refs: bw festivum (thin vertical lines in the body), pf zebra danio (fine linear pattern on a slim body), ac spirlin (pale fins).
# colour: olive-silver L74 C16 (+41 L over the swamp: a light, quick fish).  fins: pale straw +43 L, broken rays, no rim.
def banded_killifish(f):
    W, H = 36, 24
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=7, m=0.45, ped=0.55, snout=0.36, top_k=0.44, a_tail=1.2, a_head=1.7, bot_tail=1.3, bot_head=1.8,
         head_drop=-0.6, yc=12)
    R = {'body': ramp(74, 16, 92, hue_drift=-8)}
    P = Paint(cr, R)
    rnd = random.Random(203)
    x = at(cr, 0.1)
    while x < at(cr, 0.8):                                                       # thin bars, uneven spacing and length
        t, b = cr.prof[x]; n = b - t
        y0 = t + 1 + rnd.choice((0, 1)); y1 = t + int(n * rnd.uniform(0.62, 0.86))
        pts = [(x, y) for y in range(y0, y1) if not (rnd.random() < 0.12)]
        P.mark(pts, 2)
        x += rnd.choice((2, 2, 3))
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.9); cr.eye = (x, cr.prof[x][0] + 2, hx('c8b878'))
    fins = [fp.tail(cr, 5, 4.5, 'rounded', bend=BEND[f] * 0.8),
            fp.edge(cr, 0.2, 0.36, 4, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.2, 0.38, 4, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=55, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=lch(76, 14, 90), tip=lch(82, 10, 90), rays='sparse', every=2, ray_dl=10, rim='none', alpha=(188, 160))
    return cr.render(fins)


# ---------------------------------------------------------------- black bullhead 50x24
# photo: catfish with a broad flat head, eight barbels (dark chin barbels), dark olive-brown back and flanks over a cream-yellow
# belly, dark fins, a pale bar at the tail base, adipose fin, stiff spines leading dorsal and pectorals.
# refs: ac burbot (flat head, barbel), bw leporinus / knifefish (a dark species stays dark), ac sturgeon (dark dense fins).
# colour: dark olive-brown L44 C16 (dark species, +11 over the water) with a crisp cream belly region L72 C26.
def black_bullhead(f):
    W, H = 50, 24
    cr = Creature(W, H)
    body(cr, W, H, L=39, depth=10, m=0.58, ped=0.5, snout=0.55, top_k=0.5, a_tail=1.3, a_head=2.4, bot_tail=1.2, bot_head=2.6,
         head_drop=0.6, yc=11, x_head=W - 5)
    R = {'body': ramp(46, 16, 86, hue_drift=-6), 'belly': ramp(72, 26, 88, hue_drift=-8)}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: (v > 0.66 or (v > 0.56 and (x + y) % 2 == 0)) and x > at(cr, 0.08))
    xb = at(cr, 0.03)
    P.top_rim(1); P.belly((2, 1), frac=0.24)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.9); cr.eye = (x, cr.prof[x][0] + 2, hx('d8d090'))
    xa = at(cr, 0.2)
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=BEND[f] * 0.7),
            fp.edge(cr, 0.56, 0.68, 5, 'rounded', lean=0.4),
            adipose(cr, xa, xa + 3, lch(46, 12, 86), h=1),
            fp.edge(cr, 0.12, 0.34, 3.5, 'low', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=62, flut=-FL[f])]
    dk = (lch(46, 10, 86), lch(52, 9, 86))
    fins[0]['fx'] = dict(col=dk[0], tip=dk[1], rays='lines', every=2, ray_dl=9, rim='none', alpha=(216, 198))
    fins[1]['fx'] = dict(col=dk[0], tip=dk[1], rays='sparse', every=2, ray_dl=9, rim='none', alpha=(214, 196), lead=lch(30, 8, 86))
    for i in (3, 4): fins[i]['fx'] = dict(col=dk[0], tip=dk[1], rays='sparse', every=2, ray_dl=8, rim='none', alpha=(214, 196))
    fins[5]['fx'] = dict(col=dk[0], tip=dk[1], rays='none', rim='none', alpha=(216, 198), lead=lch(30, 8, 86))
    im = cr.render(fins)
    t, b = cr.prof[cr.x0]
    fin_px(im, [(cr.x0 - 1, y) for y in range(t, b + 1)], lch(66, 14, 88))           # pale bar at the tail base
    xm = cr.x1; tb, bb = cr.prof[xm]
    # 8 barbels (photo): 2 long maxillary barbels from the mouth corners trailing back past the eye line, 4 chin barbels
    # hanging down, 2 short nasal barbels up-forward. Lighter than the water so they read (ref: arowana chin barbels).
    from marks import barbel_lines
    barbel_lines(im, [(xm, bb - 2, -9, 3, 2), (xm, bb - 2, -6, 4, 2)], f % 3, col=lch(56, 12, 86) + (255,))
    barbel_lines(im, [(xm - 1, bb, 1, 4, 0), (xm - 3, bb, 0, 4, 0), (xm - 5, bb + 1, -1, 3, 0), (xm - 2, bb, 2, 3, 0)], (f + 1) % 3,
                 col=lch(40, 8, 86) + (255,))
    barbel_lines(im, [(xm, tb + 2, 3, -2, 0), (xm - 1, tb + 1, 2, -2, 0)], (f + 2) % 3, col=lch(46, 10, 86) + (255,))
    return im


# ---------------------------------------------------------------- blackbanded sunfish 36x30
# photo: small disc, pale pearl-silver body crossed by 6 bold black bars (the first through the eye), black front of the spiny
# dorsal, an orange-red leading edge on the pelvics, clear fins.  refs: bw leporinus (bold bars as the whole pattern, each bar
# its own dark ramp), pf scarlet badis (bars on a small disc), bw discus (disc: shadow under the deep belly only, moderate).
# colour: pearl L80 C8; bars a near-black ramp L24.  fins: clear pale +39 L, black spiny-dorsal front, orange pelvic edge.
def blackbanded_sunfish(f):
    W, H = 36, 30
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=15, m=0.5, ped=0.3, snout=0.3, top_k=0.55, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.6, yc=15)
    R = {'body': ramp(80, 8, 92), 'bar': ramp(26, 6, 100, Ls=[26, 20, 15, 11, 8, 6])}
    P = Paint(cr, R)
    for u, w, ln in [(0.9, 2, 0.95), (0.74, 2, 0.95), (0.58, 3, 0.95), (0.42, 2, 0.9), (0.26, 2, 0.85), (0.1, 1, 0.7)]:
        x0 = at(cr, u)
        for dx in range(w):
            x = x0 - dx
            if x not in cr.prof: continue
            t, b = cr.prof[x]
            P.mark([(x, y) for y in range(t + 1, t + 1 + int((b - t) * ln))], 0, name='bar')
    P.top_rim(1); P.belly((3, 2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.88); cr.eye = (x, ypos(cr, x, 0.34), hx('c84030'))
    fins = [fp.tail(cr, 5, 6, 'rounded', bend=BEND[f] * 0.8),
            fp.spiny(cr, 0.46, 0.76, 6, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.2, 0.46, 7, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.4, 6, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.66, 4, width=3, angle=35, flut=FL[f])]
    pale = (lch(74, 8, 90), lch(80, 6, 90))
    fins[0]['fx'] = dict(col=pale[0], tip=pale[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(190, 162))
    fins[1]['fx'] = dict(col=lch(30, 6, 100), tip=lch(40, 6, 100), rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 200))
    fins[2]['fx'] = dict(col=pale[0], tip=pale[1], rays='sparse', every=2, ray_dl=10, rim='none', alpha=(190, 162))
    fins[3]['fx'] = dict(col=pale[0], tip=pale[1], rays='sparse', every=2, ray_dl=10, rim='none', alpha=(190, 162), lead=lch(30, 6, 100))
    fins[4]['fx'] = dict(col=lch(30, 6, 100), tip=lch(40, 6, 100), rays='none', rim='none', alpha=(216, 196), lead=lch(56, 48, 42))
    return cr.render(fins)


# ---------------------------------------------------------------- bluespotted sunfish 36x30
# photo: small disc, dark olive-charcoal body sprinkled with bright blue-silver spots, a dark ear spot, dark fins also spotted
# blue, rounded tail.  refs: pf ram / bw eartheater (blue spots as single bright pixels / pairs), bw discus (dark disc body).
# colour: dark olive L42 C12 (dark species, +9) with spots L72 C26 h230 (the focal point).  fins: dark dense, blue dots.
def bluespotted_sunfish(f):
    W, H = 36, 30
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=15, m=0.5, ped=0.32, snout=0.3, top_k=0.55, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.6, yc=15)
    R = {'body': ramp(42, 12, 112, Ls=[42, 34, 27, 21, 14, 7]), 'blue': ramp(72, 26, 230)}
    P = Paint(cr, R)
    rnd = random.Random(206)
    for x in range(at(cr, 0.08), at(cr, 0.84)):
        t, b = cr.prof[x]
        for y in range(t + 2, b - 1):
            if (x * 3 + y * 5) % 7 == 0 and rnd.random() < 0.8: P.mark([(x, y)], 0, name='blue')
    xe = at(cr, 0.76); P.mark([(xe, ypos(cr, xe, 0.38)), (xe, ypos(cr, xe, 0.38) + 1)], 3)
    P.top_rim(1); P.belly((2, 1), frac=0.22)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.88); cr.eye = (x, ypos(cr, x, 0.34), hx('c84030'))
    fins = [fp.tail(cr, 6, 6.5, 'rounded', bend=BEND[f] * 0.8),
            fp.spiny(cr, 0.46, 0.76, 5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.2, 0.46, 7, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.4, 6, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=3, angle=35, flut=FL[f])]
    dk, blue = (lch(46, 12, 112), lch(52, 10, 112)), lch(70, 26, 230)
    for i in range(5):
        fins[i]['fx'] = dict(col=dk[0], tip=dk[1], rays='none', rim='none', alpha=(216, 196), spots=(blue, 2, 2, 1))
    return cr.render(fins)


SPECIES = {
    'ms_amur_sleeper_swim_40x26_4f.png': (amur_sleeper, 40, 26, 1),
    'ms_asian_swamp_eel_swim_58x16_4f.png': (asian_swamp_eel, 58, 16, 1),
    'ms_banded_killifish_swim_36x24_4f.png': (banded_killifish, 36, 24, 1),
    'ms_black_bullhead_swim_50x24_4f.png': (black_bullhead, 50, 24, 1),
    'ms_blackbanded_sunfish_swim_36x30_4f.png': (blackbanded_sunfish, 36, 30, 1),
    'ms_bluespotted_sunfish_swim_36x30_4f.png': (bluespotted_sunfish, 36, 30, 1),
}
