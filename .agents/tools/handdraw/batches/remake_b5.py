"""Remake v2, batch 5 (marsh swamp): rudd, ruffe, sunbleak, three-spined stickleback, topmouth gudgeon, wels catfish.
Design card per species (Commons photos + anatomy + refs).  ms water band: L33 C26 h129.  Head = high x."""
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


# ---------------------------------------------------------------- rudd 46x28
# photos: deep compressed carp (L/D ~3), golden-olive back, brassy-silver flanks, steeply upturned mouth, red-orange eye ring,
# BRIGHT RED pelvic / anal / pectoral fins, dorsal and tail red-brown.  refs: bw banded leporinus (one strong accent), ac ohrid
# spirlin (scale rows), pf congo (silver + gold).  colour: brass L72 C22 h90; fins red C48 (focal point, vivid so near water L).
def rudd(f):
    W, H = 46, 28
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=14, m=0.5, ped=0.3, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.7, bot_tail=1.4, bot_head=1.8,
         head_drop=-0.6, yc=13)
    R = {'body': ramp(66, 34, 88, hue_drift=-8), 'hi': ramp(82, 24, 92)}
    P = Paint(cr, R)
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.8), 0.22, 0.66, dx=4, dy=3, shape=((0, 0),)), 0, name='hi')
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.8), 0.22, 0.7, dx=4, dy=3, shape=((1, 1),)), 2)
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.28)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 3, hx('d8502a'))
    red, rtip, brn = lch(54, 58, 38), lch(60, 54, 42), (lch(44, 32, 50), lch(50, 28, 54))
    fins = [fp.tail(cr, 8, 7, 'forked', bend=BEND[f] * 0.8, fork=0.45),
            fp.edge(cr, 0.34, 0.58, 7, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.4, 6.5, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.58, 7, width=3, angle=50, flut=FL[f]),
            fp.blade(cr, 0.74, 6, width=2, angle=58, flut=-FL[f])]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(222, 198))
    fins[1]['fx'] = dict(col=brn[0], tip=red, rays='lines', every=2, ray_dl=9, rim='none', alpha=(220, 196))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=red, tip=rtip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(232, 210))
    return cr.render(fins)


# ---------------------------------------------------------------- ruffe 38x24
# photos: stocky perch-like (L/D ~3.6), big blunt head, big eye, olive-brown with dark spots scattered over back and flanks,
# pale yellowish belly, ONE long spiny dorsal with rows of dark spots on the membrane, rounded spotted tail.
# refs: ac yellowfin sculpin (big head, spiny dorsal), ac burbot (dark irregular marks), bw eartheater.  colour: olive L56 C22 h92.
def ruffe(f):
    W, H = 38, 24
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=11, m=0.56, ped=0.34, snout=0.4, top_k=0.55, a_tail=1.4, a_head=1.9, bot_tail=1.3, bot_head=2.0, yc=12)
    R = {'body': ramp(60, 30, 90, hue_drift=-8), 'spot': ramp(30, 14, 70, Ls=[30, 24, 18, 13, 9, 6]), 'pale': ramp(74, 20, 96)}
    P = Paint(cr, R)
    P.region('pale', lambda x, y, v: v > 0.74 and x > at(cr, 0.1))
    rnd = random.Random(502)
    P.mark(blotches(cr, rnd, 20, 0.1, 0.8, 0.08, 0.7, sizes=((1, 1), (2, 1), (2, 2), (1, 2))), 1, name='spot')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 3, hx('a8b848'))
    mem, tip, dk = lch(62, 30, 88), lch(68, 28, 90), lch(26, 12, 80)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=BEND[f] * 0.7),
            fp.spiny(cr, 0.14, 0.82, 6, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.16, 0.3, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.58, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.74, 4, width=2, angle=60, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), spots=(dk, 3, 2, 1))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(216, 194), spots=(dk, 3, 2, 1), lead=lch(36, 14, 82))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(210, 188))
    for i in (3, 4): fins[i]['fx'] = dict(col=lch(72, 24, 92), tip=lch(78, 20, 94), rays='none', rim='none', alpha=(214, 190))
    return cr.render(fins)


# ---------------------------------------------------------------- sunbleak 36x24
# photos (Leucaspius delineatus): tiny slim bleak (L/D ~4.6), silver with a green-blue back, one thin dark lateral stripe (the
# lateral line, incomplete), upturned mouth, big eye, clear fins, short anal, forked tail.  refs: ac ohrid spirlin (slim, silver,
# clean fins), pf zebra danio (one stripe).  colour: silver L82 C6 h120 with a blue-grey back band; clear fins with regular rays.
def sunbleak(f):
    W, H = 36, 24
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=8, m=0.46, ped=0.34, snout=0.3, top_k=0.55, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7,
         head_drop=-0.4, yc=12)
    R = {'body': ramp(80, 8, 125), 'back': ramp(52, 14, 190, Ls=[52, 44, 36, 28, 20, 8]), 'dark': ramp(34, 8, 160, Ls=[34, 28, 22, 16, 11, 7])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 and x > at(cr, 0.06))
    P.mark(line_fit(cr, at(cr, 0.04), at(cr, 0.7), 0.42)[::1], 1, name='dark')
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((2, 1), frac=0.24)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 2, hx('d8d0a0'))
    clr = (lch(74, 8, 140), lch(82, 6, 140))
    fins = [fp.tail(cr, 7, 5.5, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.edge(cr, 0.4, 0.54, 4, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.24, 0.4, 3, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.6, 3, width=2, angle=50, flut=FL[f])]
    fins[0]['fx'] = dict(col=clr[0], tip=clr[1], rays='lines', every=2, ray_dl=9, rim='none', alpha=(190, 160))
    for i in (1, 2): fins[i]['fx'] = dict(col=clr[0], tip=clr[1], rays='lines', every=2, ray_dl=9, rim='none', alpha=(190, 162))
    fins[3]['fx'] = dict(col=clr[0], tip=clr[1], rays='none', rim='none', alpha=(186, 160))
    return cr.render(fins)


# ---------------------------------------------------------------- three-spined stickleback 34x22
# photos: small (L/D ~4), thick keeled peduncle, THREE free dorsal spines (2nd longest), a strong pelvic spine, olive back with
# darker mottling, silver flanks, breeding male = red throat / belly + electric blue eye.  refs: pf scarlet badis (tiny + red
# focal point), ac yellowfin sculpin (spines), ninespine (b3, free 1 px spines).  colour: olive L62 C22 h108, red C52, eye blue.
def three_spined_stickleback(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=8, m=0.5, ped=0.3, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=11)
    R = {'body': ramp(62, 22, 108, hue_drift=-8), 'red': ramp(54, 56, 34, hue_drift=-4), 'pale': ramp(80, 8, 110)}
    P = Paint(cr, R)
    rnd = random.Random(504)
    P.region('pale', lambda x, y, v: v > 0.62 and x < at(cr, 0.74))
    P.mark(blotches(cr, rnd, 5, 0.1, 0.74, 0.1, 0.5, sizes=((1, 2), (2, 2), (1, 3))), 2)
    P.region('red', lambda x, y, v: v > 0.55 and x >= at(cr, 0.76))
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 2, hx('3a8ad8'))
    spine, mem, tip = lch(40, 14, 100), lch(68, 10, 108), lch(76, 8, 108)
    fins = [fp.tail(cr, 5, 4.5, 'truncate', bend=BEND[f] * 0.8)]
    for k, (u, h) in enumerate(((0.7, 3), (0.54, 4), (0.4, 2))):               # three FREE dorsal spines, the 2nd longest
        x = at(cr, u); t = cr.prof[x][0]
        sp = {(x - (1 if j >= 2 else 0), t - 1 - j): 1.0 for j in range(h)}
        fins.append(dict(px=sp, col=(0, 0, 0), spine=set(sp)))
    fins += [fp.edge(cr, 0.16, 0.3, 3, 'rounded', lean=0.5, flut=FL[f]),
             fp.edge(cr, 0.16, 0.32, 3, 'rounded', up=False, lean=0.5, flut=-FL[f]),
             fp.blade(cr, 0.7, 4, width=1, angle=38)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=12, rim='none', alpha=(196, 170))
    for fn in fins[1:4]: fn['fx'] = dict(col=lch(62, 12, 108), tip=lch(62, 12, 108), rays='none', rim='none', alpha=(150, 150))
    for fn in fins[4:6]: fn['fx'] = dict(col=mem, tip=tip, rays='sparse', every=2, ray_dl=12, rim='none', alpha=(192, 168))
    fins[6]['fx'] = dict(col=spine, tip=spine, rays='none', rim='none', alpha=(224, 210))
    im = cr.render(fins)
    px = im.load()
    for fn in fins[1:4]:
        for q in fn['spine']:
            if px[q][3]: px[q] = spine + (240,)
    return im


# ---------------------------------------------------------------- topmouth gudgeon 36x26
# photos (Pseudorasbora parva): slim minnow (L/D ~4.2), small upturned mouth, silvery olive with every scale dark-edged
# (net pattern), a dark lateral stripe of blotches, dorsal and tail fins with rows of dark spots, pale belly.
# refs: ac ohrid spirlin (clean scale rows), pf zebra danio (stripe).  colour: silver-olive L72 C12 h105, scale edges dark.
def topmouth_gudgeon(f):
    W, H = 36, 26
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=9, m=0.48, ped=0.36, snout=0.3, top_k=0.54, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7,
         head_drop=-0.4, yc=13)
    R = {'body': ramp(72, 12, 105, hue_drift=-4), 'edge': ramp(46, 10, 100, Ls=[46, 38, 30, 22, 14, 7])}
    P = Paint(cr, R)
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.8), 0.16, 0.74, dx=3, dy=3, shape=((0, 0), (1, 0))), 2)
    st = line_fit(cr, at(cr, 0.04), at(cr, 0.8), 0.45)
    P.mark([p for i, p in enumerate(st) if i % 4 != 3], 1, name='edge')            # lateral stripe broken into blotches
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 2, hx('c8b060'))
    mem, tip, dk = lch(66, 10, 105), lch(74, 8, 105), lch(36, 8, 100)
    fins = [fp.tail(cr, 7, 5.5, 'forked', bend=BEND[f] * 0.8, fork=0.45),
            fp.edge(cr, 0.4, 0.56, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.22, 0.38, 3, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.58, 3, width=2, angle=50, flut=FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(204, 178), spots=(dk, 3, 2, 1))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(204, 178), spots=(dk, 3, 2, 1))
    for i in (2, 3): fins[i]['fx'] = dict(col=mem, tip=tip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(196, 170))
    return cr.render(fins)


# ---------------------------------------------------------------- wels catfish 94x28
# photos: enormous long body (L/D ~6), broad flat head with a wide mouth, tiny eye, 2 long maxillary barbels + 4 short chin
# barbels, very long undulating anal fin running from behind the belly to the small rounded tail, tiny dorsal far forward,
# mottled olive-black above, pale yellow-cream belly.  refs: ac burbot (mottling, long fins), ac baikal sturgeon (big),
# bw black ghost knifefish (long anal fin).  colour: olive-black L40 C14 h100, blotches near-black, belly L76 C24 h92.
def wels_catfish(f):
    W, H = 94, 28
    cr = Creature(W, H)
    body(cr, W, H, L=78, depth=16, m=0.76, ped=0.42, snout=0.6, top_k=0.5, a_tail=1.3, a_head=3.0, bot_tail=1.3, bot_head=3.2,
         head_drop=0.4, yc=13, x_head=W - 8)
    R = {'body': ramp(40, 14, 100, hue_drift=-6), 'blot': ramp(22, 8, 100, Ls=[22, 18, 14, 11, 8, 6]), 'belly': ramp(74, 24, 92, hue_drift=-8)}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: (v > 0.68 or (v > 0.58 and (x + y) % 2 == 0)) and x > at(cr, 0.06))
    rnd = random.Random(506)
    P.mark(blotches(cr, rnd, 24, 0.1, 0.84, 0.08, 0.6, sizes=((2, 2), (3, 2), (2, 1), (4, 2), (3, 1))), 0, name='blot')
    P.top_rim(1); P.belly((2, 1), frac=0.22)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.93); cr.eye = (x, cr.prof[x][0] + 2, hx('d0c070'))
    dk = (lch(40, 10, 100), lch(48, 9, 100))
    fins = [fp.tail(cr, 8, 7, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.12, 0.74, 4, 'low', up=False, lean=0.4, flut=-FL[f]),
            fp.edge(cr, 0.78, 0.84, 3, 'rounded', lean=0.4, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.55, 3, width=2, angle=55, flut=-FL[f])]
    fins[0]['fx'] = dict(col=dk[0], tip=dk[1], rays='lines', every=2, ray_dl=8, rim='none', alpha=(216, 196))
    fins[1]['fx'] = dict(col=dk[0], tip=dk[1], rays='lines', every=2, ray_dl=8, rim='none', alpha=(210, 190))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=dk[0], tip=dk[1], rays='sparse', every=2, ray_dl=8, rim='none', alpha=(212, 194))
    im = cr.render(fins)
    from marks import barbel_lines
    xm = cr.x1; tb, bb = cr.prof[xm]
    barbel_lines(im, [(xm, bb - 3, 7, 4, 2), (xm, bb - 4, 6, 7, 1)], f % 3, col=lch(66, 16, 96) + (255,))
    barbel_lines(im, [(xm - 1, bb, 0, 4, 0), (xm - 3, bb, -1, 4, 0), (xm - 6, bb + 1, -1, 3, 0), (xm - 8, bb + 1, -2, 3, 0)], (f + 1) % 3,
                 col=lch(60, 14, 96) + (255,))
    return im


SPECIES = {
    'ms_rudd_swim_46x28_4f.png': (rudd, 46, 28, 1),
    'ms_ruffe_swim_38x24_4f.png': (ruffe, 38, 24, 1),
    'ms_sunbleak_swim_36x24_4f.png': (sunbleak, 36, 24, 1),
    'ms_three_spined_stickleback_swim_34x22_4f.png': (three_spined_stickleback, 34, 22, 1),
    'ms_topmouth_gudgeon_swim_36x26_4f.png': (topmouth_gudgeon, 36, 26, 1),
    'ms_wels_catfish_swim_94x28_4f.png': (wels_catfish, 94, 28, 1),
}
