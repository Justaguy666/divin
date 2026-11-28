"""Remake v2, batch 1 (installed 7 Nov 2026): real body proportions (shapes.py), palette-first paint (pal.py), polygon fins
(finpoly.py) decided fin by fin from many bw / pf / ac fish. Same colour / pattern / fin cards as ms_v2, but every body is
rebuilt from the species' real length / depth, depth position, peduncle, head type; fins and marks are placed relative to it.
Proportions (from the photos): crucian L/D ~2.1 deep arched back; golden shiner ~3.3 keeled belly, small up-turned mouth;
tench ~3 thick peduncle, round head; perch ~3.2 humped back, big head; pumpkinseed ~1.9 disc, small mouth; creek chub ~4.2
cylindrical, big blunt head; pacu ~1.65 deep disc, blunt head."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from sp_e import blob
from fs_c import U, D
from finkit import caudal, profile, pectoral_over, adipose
from marks import barbels
import numpy as np
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp


def scale_pts(cr, x0, x1, vmin, vmax, dx=4, dy=3, shape=((1, 0), (0, 1), (1, 2))):
    pts = []
    for x, (t, b) in cr.prof.items():
        if not (x0 <= x <= x1): continue
        for y in range(t + 1, b):
            r = (y - t) // dy; off = (dx // 2) * (r % 2)
            if (y - t) % dy or (x + off) % dx: continue
            if vmin <= (y - t) / max(1, b - t) <= vmax: pts += [(x + ox, y + oy) for ox, oy in shape]
    return pts


def line_fit(cr, x0, x1, v):
    xs = list(range(x0, x1 + 1)); ys = [cr.prof[x][0] + (cr.prof[x][1] - cr.prof[x][0]) * v for x in xs]
    k, c = np.polyfit(xs, ys, 1)
    return [(x, int(round(k * x + c))) for x in xs]


def gill_arc(cr, u, v0=0.15, v1=0.85):
    x = at(cr, u); t, b = cr.prof[x]
    pts = []
    for y in range(t + 1, b):
        v = (y - t) / max(1, b - t)
        if v0 <= v <= v1: pts.append((x - (1 if 0.3 < v < 0.7 else 0), y))
    return pts


def fin_px(im, pts, col):
    px = im.load()
    for (x, y) in pts:
        if 0 <= x < im.width and 0 <= y < im.height and px[x, y][3]: px[x, y] = col + (px[x, y][3],)


def tail(cr, length, spread, kind, f, k=0.8):
    t, b = cr.prof[cr.x0]
    return caudal(cr.x0, (t + b) / 2.0, length, max(1.5, (b - t) / 2.0), spread, kind, bend=BEND[f] * k, col=(0, 0, 0))


def dorsal(cr, u0, u1, kind, h, f=None, **kw):
    a, b = span(cr, u0, u1)
    return U(cr, a, b, profile(kind, b - a + 1, h), col=(0, 0, 0), flut=(FL[f] if f is not None else 0), **kw)


def ventral(cr, u0, u1, kind, h, f=None, sign=1, **kw):
    a, b = span(cr, u0, u1)
    return D(cr, a, b, profile(kind, b - a + 1, h), col=(0, 0, 0), flut=(sign * FL[f] if f is not None else 0), **kw)


def eye(cr, u, v, ring):
    x = at(cr, u); cr.eye = (x, ypos(cr, x, v), ring)


# ---------------------------------------------------------------- crucian carp (ms) 46x30
def crucian_carp(f):
    W, H = 46, 30
    cr = Creature(W, H)
    body(cr, W, H, L=34, depth=16, m=0.46, ped=0.36, snout=0.2, top_k=0.6, a_tail=1.7, a_head=1.6, bot_tail=1.5, bot_head=1.4, yc=15.5)
    R = {'body': ramp(70, 42, 84, hue_drift=-14)}
    P = Paint(cr, R)
    P.mark(scale_pts(cr, at(cr, 0.12), at(cr, 0.72), 0.1, 0.78), 1)
    P.mark(gill_arc(cr, 0.78), 1)
    x = at(cr, 0.06); P.mark([(x, ypos(cr, x, 0.45)), (x, ypos(cr, x, 0.6)), (x + 1, ypos(cr, x, 0.55))], 3)
    P.top_rim(1); P.belly((3, 2, 1, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.88, 0.33, hx('c8a050'))
    # fin design (photo: long convex dorsal and short anal, each led by a stiff serrated ray; narrow pelvics; broad
    # emarginate tail) - refs: bw dwarf pike cichlid long dorsal, diamond tetra narrow pelvic, eartheater fan tail
    fins = [fp.tail(cr, 8, 7, 'emarginate', bend=BEND[f] * 0.8),
            fp.edge(cr, 0.3, 0.74, 5, 'low', lean=0.5, flut=FL[f]),
            fp.blade(cr, 0.56, 5, width=2, angle=50, flut=-FL[f]),
            fp.edge(cr, 0.18, 0.28, 4, 'falcate', up=False, lean=0.7, flut=FL[f])]
    brown, red = (lch(52, 26, 68), lch(58, 22, 70)), (lch(50, 34, 46), lch(56, 30, 50))
    fins[0]['fx'] = dict(col=brown[0], tip=brown[1], rays='sparse', every=2, ray_dl=12, rim='dark', rim_dl=10, alpha=(206, 176))
    fins[1]['fx'] = dict(col=brown[0], tip=brown[1], rays='sparse', every=2, ray_dl=12, rim='dark', rim_dl=10, alpha=(204, 174), lead=lch(38, 22, 60))
    fins[2]['fx'] = dict(col=red[0], tip=red[1], rays='none', rim='none', alpha=(210, 184))
    fins[3]['fx'] = dict(col=red[0], tip=red[1], rays='sparse', every=2, ray_dl=11, rim='none', alpha=(206, 178), lead=lch(38, 26, 46))
    return cr.render(fins)


# ---------------------------------------------------------------- golden shiner (ms) 46x28
def golden_shiner(f):
    W, H = 46, 28
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=11, m=0.45, ped=0.3, snout=0.2, top_k=0.46, a_tail=1.5, a_head=1.6, bot_tail=1.4, bot_head=2.0,
         head_drop=-1.2, yc=14)
    R = {'body': ramp(78, 28, 96, hue_drift=-12), 'olive': ramp(58, 24, 108), 'hi': ramp(90, 18, 96)}
    P = Paint(cr, R)
    P.region('olive', lambda x, y, v: y <= cr.prof[x][0] + 1 and at(cr, 0.15) <= x <= at(cr, 0.9))
    P.mark(scale_pts(cr, at(cr, 0.12), at(cr, 0.75), 0.25, 0.62, dx=4, dy=3, shape=((0, 0), (1, 0))), 0, name='hi')
    P.mark(scale_pts(cr, at(cr, 0.12), at(cr, 0.75), 0.25, 0.68, dx=4, dy=3, shape=((2, 1),)), 1)
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((3, 2, 1), frac=0.28)
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.88, 0.38, hx('e8d890'))
    # fin design (photo: pointed falcate dorsal, long falcate anal, deeply forked tail with slim lobes, small pelvics,
    # all washed yellow-orange) - refs: bw diamond tetra (tall narrow dorsal, small forked tail), pf congo (long anal)
    fins = [fp.tail(cr, 7, 6.5, 'forked', bend=BEND[f] * 0.8, fork=0.58),
            fp.edge(cr, 0.44, 0.55, 6, 'falcate', lean=0.7, flut=FL[f]),
            fp.edge(cr, 0.12, 0.38, 4, 'falcate', up=False, lean=0.8, flut=-FL[f]),
            fp.blade(cr, 0.52, 4, width=2, angle=55, flut=FL[f])]
    yel, org = (lch(70, 28, 82), lch(76, 22, 84)), (lch(64, 36, 64), lch(70, 30, 70))
    fins[0]['fx'] = dict(col=org[0], tip=org[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(198, 168))
    fins[1]['fx'] = dict(col=yel[0], tip=yel[1], rays='lines', every=2, ray_dl=9, rim='none', alpha=(198, 168))
    fins[2]['fx'] = dict(col=org[0], tip=org[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(198, 168))
    fins[3]['fx'] = dict(col=org[0], tip=org[1], rays='none', rim='none', alpha=(204, 176))
    return cr.render(fins)


# ---------------------------------------------------------------- tench (ms) 50x28
def tench(f):
    W, H = 50, 28
    cr = Creature(W, H)
    body(cr, W, H, L=38, depth=13, m=0.5, ped=0.48, snout=0.24, top_k=0.54, a_tail=1.6, a_head=1.6, bot_tail=1.4, bot_head=1.4, yc=13.5)
    R = {'body': ramp(62, 42, 100, hue_drift=-10), 'back': ramp(48, 34, 110)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 or (v < 0.3 and (x + y) % 2 == 0))
    P.top_rim(1); P.belly((3, 2, 1, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.88, 0.34, hx('d84a28'))
    fins = [fp.tail(cr, 7, 6.5, 'truncate', bend=BEND[f] * 0.7),
            fp.edge(cr, 0.42, 0.6, 5, 'rounded', lean=0.3),
            fp.edge(cr, 0.14, 0.3, 4, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.edge(cr, 0.46, 0.6, 5, 'rounded', up=False, lean=0.6, flut=FL[f])]
    dk = (lch(50, 20, 104), lch(56, 18, 104))                                   # +17..+23 L over the water (ref: taimen +14, burbot +9)
    for i in range(4): fins[i]['fx'] = dict(col=dk[0], tip=dk[1], rays='sparse', every=2, ray_dl=8, rim='dark', rim_dl=8, alpha=(214, 196))
    px_ = at(cr, 0.78)
    pectoral_over(cr, px_, ypos(cr, px_, 0.62), 4, 2, lch(40, 16, 104), rim=lch(46, 14, 104), a=210, flap=FL[f])
    im = cr.render(fins)
    xm = cr.x1; barbels(im, (xm, ypos(cr, xm, 0.7)), 2, 2, f % 3, col=lch(46, 20, 90) + (255,), spread=1.0)
    return im


# ---------------------------------------------------------------- european perch (ms) 48x28
def european_perch(f):
    W, H = 48, 28
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=12, m=0.55, ped=0.28, snout=0.24, top_k=0.6, a_tail=1.4, a_head=1.5, bot_tail=1.5, bot_head=1.8, yc=14)
    R = {'body': ramp(68, 32, 106, hue_drift=-6)}
    P = Paint(cr, R)
    for u, w, ln, d in [(0.2, 1, 0.58, 2), (0.29, 2, 0.72, 3), (0.39, 2, 0.66, 3), (0.49, 2, 0.76, 3), (0.59, 1, 0.6, 2), (0.67, 2, 0.7, 3), (0.75, 1, 0.48, 2)]:
        x0 = at(cr, u); t, b = cr.prof[x0]; n = b - t
        for y in range(t + 1, t + int(n * ln)):
            lean = 1 if (y - t) > n * 0.5 else 0
            ww = w if (y - t) < n * 0.45 else 1
            P.mark([(x0 + dx - lean, y) for dx in range(ww)], d)
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((3, 2, 1, 1), frac=0.3, tail_bias=0.05)
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.9, 0.34, hx('e8a830'))
    # fin design (photo: tall spiny first dorsal, every spine a point, black blotch at its rear; rounded soft dorsal;
    # red-orange pelvics / anal / lower tail) - refs: pf ram (spiny dorsal), diamond tetra (narrow pelvic), taimen (red fins)
    fins = [fp.tail(cr, 7, 6, 'emarginate', bend=BEND[f] * 0.8),
            fp.spiny(cr, 0.5, 0.8, 7, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.24, 0.44, 5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.17, 0.3, 4, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.64, 5, width=3, angle=40, flut=FL[f])]
    fins[1]['fx'] = dict(col=lch(58, 14, 112), tip=lch(64, 12, 112), rays='lines', every=2, ray_dl=14, rim='dark', rim_dl=10, alpha=(206, 180))
    fins[2]['fx'] = dict(col=lch(58, 20, 104), tip=lch(64, 18, 104), rays='sparse', every=2, ray_dl=12, rim='dark', rim_dl=8, alpha=(204, 176))
    for i in (0, 3, 4): fins[i]['fx'] = dict(col=lch(52, 46, 40), tip=lch(58, 42, 45), rays='lines', every=2, ray_dl=12, rim='none', alpha=(210, 182))
    im = cr.render(fins)
    xb = at(cr, 0.52); yb = cr.prof[xb][0]
    fin_px(im, [(xb, yb - 2), (xb + 1, yb - 2), (xb, yb - 3), (xb + 1, yb - 1), (xb + 2, yb - 2)], lch(22, 10, 110))
    return im


# ---------------------------------------------------------------- pumpkinseed (ms) 42x30
def pumpkinseed(f):
    W, H = 42, 30
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=16, m=0.5, ped=0.26, snout=0.26, top_k=0.56, a_tail=1.5, a_head=1.7, bot_tail=1.5, bot_head=1.7, yc=15)
    R = {'body': ramp(60, 22, 150, hue_drift=-20), 'org': ramp(68, 44, 64, hue_drift=-10),
         'blue': ramp(66, 28, 200), 'red': ramp(52, 50, 35)}
    P = Paint(cr, R)
    P.region('org', lambda x, y, v: v > 0.62 + 0.04 * ((x // 3) % 2))
    rnd = random.Random(11)
    for x in range(at(cr, 0.12), at(cr, 0.78), 3):
        t, b = cr.prof[x]
        for vy in (0.16, 0.3, 0.44, 0.57):
            if rnd.random() < 0.9:
                y = int(round(t + (b - t) * vy)) + (1 if (x // 3) % 2 else 0)
                P.mark([(x, y), (x + 1, y)], 0, name='org')
    xc = at(cr, 0.86)
    P.mark([(xc, ypos(cr, xc, 0.45)), (xc + 1, ypos(cr, xc, 0.45)), (xc + 2, ypos(cr, xc + 2, 0.5)),
            (xc, ypos(cr, xc, 0.62)), (xc + 1, ypos(cr, xc, 0.62)), (xc + 2, ypos(cr, xc + 2, 0.68))], 0, name='blue')
    xe = at(cr, 0.8); ye = ypos(cr, xe, 0.4)
    P.mark([(xe, ye), (xe, ye + 1), (xe, ye + 2), (xe + 1, ye + 1)], 4)
    P.mark([(xe + 1, ye + 2)], 0, name='red')
    P.top_rim(1); P.belly((3, 2, 1, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.9, 0.36, hx('c8402a'))
    # fin design (photo: spiny dorsal joined to a rounded soft dorsal, short emarginate tail, pelvics with a pale
    # leading ray) - refs: pf ram (spiny dorsal, fan tail), ac char (pale fin fronts)
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=BEND[f] * 0.8),
            fp.spiny(cr, 0.44, 0.76, 4.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.2, 0.45, 5.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=3, angle=35, flut=FL[f])]
    fins[1]['fx'] = dict(col=lch(50, 20, 104), tip=lch(56, 18, 104), rays='lines', every=2, ray_dl=16, rim='dark', rim_dl=10, alpha=(208, 178))
    fins[2]['fx'] = dict(col=lch(56, 22, 100), tip=lch(62, 20, 100), rays='sparse', every=2, ray_dl=11, rim='dark', rim_dl=8, alpha=(204, 176))
    fins[0]['fx'] = dict(col=lch(62, 28, 80), tip=lch(68, 24, 80), rays='lines', every=2, ray_dl=11, rim='none', alpha=(204, 176))
    fins[3]['fx'] = dict(col=lch(58, 40, 58), tip=lch(64, 36, 60), rays='lines', every=2, ray_dl=11, rim='none', alpha=(206, 178))
    fins[4]['fx'] = dict(col=lch(58, 40, 58), tip=lch(64, 36, 60), rays='none', rim='none', alpha=(210, 182), lead=lch(80, 10, 90))
    px_ = at(cr, 0.74)
    pectoral_over(cr, px_, ypos(cr, px_, 0.6), 5, 2, lch(66, 30, 72), rim=lch(74, 24, 76), a=160, flap=FL[f])
    return cr.render(fins)


# ---------------------------------------------------------------- creek chub (fs) 48x28
def creek_chub(f):
    W, H = 48, 28
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=9, m=0.5, ped=0.46, snout=0.3, top_k=0.52, a_tail=1.3, a_head=1.8, bot_tail=1.3, bot_head=1.6, yc=14)
    R = {'body': ramp(76, 10, 100)}
    P = Paint(cr, R)
    stripe = line_fit(cr, at(cr, 0.06), at(cr, 0.84), 0.48)
    P.mark(stripe, 3)
    x = at(cr, 0.03); P.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x, 0.5)), (x, ypos(cr, x, 0.35))], 4)
    P.top_rim(1); P.belly((3, 2, 1), frac=0.3, below={x: y for x, y in stripe})
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.9, 0.36, hx('c8a050'))
    # fin design (photo: small rounded-triangular dorsal with a black spot at its front base, forked tail, small
    # pelvic / anal) - refs: ac omul / spirlin (small pale fins, clean forked tail)
    fins = [fp.tail(cr, 7, 5.5, 'forked', bend=BEND[f] * 0.8),
            fp.edge(cr, 0.44, 0.56, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.29, 3, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.46, 3, width=2, angle=55, flut=FL[f])]
    for i, r in ((0, 'lines'), (1, 'lines'), (2, 'none'), (3, 'none')):
        fins[i]['fx'] = dict(col=lch(72, 8, 100), tip=lch(78, 6, 100), rays=r, every=2, ray_dl=12, rim='dark', rim_dl=10, alpha=(196, 172))
    im = cr.render(fins)
    xb = at(cr, 0.56); fin_px(im, [(xb, cr.prof[xb][0] - 1), (xb, cr.prof[xb][0] - 2), (xb - 1, cr.prof[xb][0] - 1)], lch(24, 8, 100))
    return im


# ---------------------------------------------------------------- pacu (cs) 58x42
def pacu(f):
    W, H = 58, 42
    cr = Creature(W, H)
    body(cr, W, H, L=42, depth=25, m=0.44, ped=0.2, snout=0.18, top_k=0.55, a_tail=1.6, a_head=1.5, bot_tail=1.5, bot_head=1.4, yc=21)
    R = {'body': ramp(70, 5, 95), 'back': ramp(52, 5, 220), 'warm': ramp(70, 22, 76, hue_drift=-8)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 or (v < 0.3 and (x + y) % 2 == 0))
    xw = at(cr, 0.85)
    P.region('warm', lambda x, y, v: v > 0.58 and (x - xw) ** 2 / 70 + (v - 0.95) ** 2 / 0.13 < 1)
    P.mark(scale_pts(cr, at(cr, 0.16), at(cr, 0.72), 0.3, 0.62), 1)
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((4, 3, 2, 1, 1), frac=0.24)
    P.apply(); cr.ol_cols = outlines(R)
    eye(cr, 0.87, 0.36, hx('c8a050'))
    xa = at(cr, 0.1)
    # fin design (photo: tall pointed dorsal, adipose, long anal led by a darker ray, forked dark tail with a darker
    # margin, small warm pelvics) - refs: bw diamond tetra (pointed dorsal), arowana / congo (long anal), ac sturgeon (dark fins)
    xa = at(cr, 0.1)
    fins = [fp.tail(cr, 9, 10, 'forked', bend=BEND[f] * 0.7, fork=0.32),
            fp.edge(cr, 0.44, 0.58, 7, 'falcate', lean=0.7, flut=FL[f]),
            adipose(cr, xa, xa + 2, lch(40, 6, 230), h=1),
            fp.edge(cr, 0.08, 0.36, 4, 'falcate', up=False, lean=0.5, flut=FL[f]),
            fp.blade(cr, 0.6, 4, width=2, angle=50, flut=-FL[f])]
    for i in (0, 1, 3): fins[i]['fx'] = dict(col=lch(50, 6, 230), tip=lch(60, 5, 230), rays='lines', every=2, ray_dl=10, rim='dark', rim_dl=10, alpha=(216, 196))
    fins[3]['fx']['lead'] = lch(36, 6, 230)
    fins[4]['fx'] = dict(col=lch(52, 18, 58), tip=lch(60, 16, 60), rays='none', rim='none', alpha=(212, 186))
    return cr.render(fins)


SPECIES = {
    'ms_crucian_carp_swim_46x30_4f.png': (crucian_carp, 46, 30, 1),
    'ms_golden_shiner_swim_46x28_4f.png': (golden_shiner, 46, 28, 1),
    'ms_tench_swim_50x28_4f.png': (tench, 50, 28, 1),
    'ms_european_perch_swim_48x28_4f.png': (european_perch, 48, 28, 1),
    'ms_pumpkinseed_swim_42x30_4f.png': (pumpkinseed, 42, 30, 1),
    'fs_creek_chub_swim_48x28_4f.png': (creek_chub, 48, 28, 1),
    'cs_pacu_swim_58x42_4f.png': (pacu, 58, 42, 1),
}
