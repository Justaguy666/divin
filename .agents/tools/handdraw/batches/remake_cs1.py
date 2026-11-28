"""Remake v2, clear spring batch 1: banded knifefish, buenos aires tetra, chanchito, coastal shiner, common snook, curimbata.
Design card per species (Commons photos + anatomy + refs).  cs water band: L49 C21 h-176 (aquamarine).  Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import adipose
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span, narrow_mouth
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b2 import blotches
from remake_b3 import eye_at
from remake_b4 import rear_fin


def soft_ol(R, name='body'):
    """cs: ONE soft outline colour all round (top / bottom / mouth tip alike) - the mean of the warm top dark and the ramp's 5th tone -
    so the mouth no longer shows two different halves and the belly edge is not near-black"""
    o = outlines(R, name); r = R[name]
    c = tuple(int(round((o['top'][i] + r[4][i]) / 2)) for i in range(3))
    return {'top': c, 'seam': c, 'side': c, 'bottom': c}


# ---------------------------------------------------------------- banded knifefish 50x20
# photos (Gymnotus carapo): eel-like knifefish (L/D ~8), no dorsal, no caudal (the body tapers to a point), ONE long anal fin from
# behind the head to near the tail tip (it undulates to swim), small eye, tan-brown with OBLIQUE pale and dark bands slanting
# down-back along the flank.  refs: bw black ghost knifefish (long anal ribbon, pointed tail), bw banded leporinus (band rhythm).
# colour: tan L60 C22 h70 (+11 over the water), bands dark L32, pale L76; anal fin brownish translucent with fine rays.
def banded_knifefish(f):
    W, H = 50, 20
    cr = Creature(W, H)
    body(cr, W, H, L=46, depth=7, m=0.6, ped=0.06, snout=0.4, top_k=0.5, a_tail=1.7, a_head=1.6, bot_tail=1.7, bot_head=1.7,
         x_head=W - 2, yc=8)
    R = {'body': ramp(60, 22, 70, hue_drift=-6), 'dark': ramp(32, 14, 60, Ls=[32, 26, 21, 16, 11, 7]), 'pale': ramp(76, 18, 78)}
    P = Paint(cr, R)
    for x in range(at(cr, 0.03), at(cr, 0.88), 4):                             # oblique dark bands along the whole body, 2 px wide
        for j in range(0, 9):
            xx = x - j // 2
            if xx in cr.prof:
                t, b = cr.prof[xx]; y = t + 1 + j
                if t < y < b: P.mark([(xx, y), (xx + 1, y)], 0, name='dark')
    P.top_rim(1); P.belly((1,), frac=0.2)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.95, 2, None)
    fins = [fp.edge(cr, 0.04, 0.82, 4, 'low', up=False, lean=0.25, flut=-FL[f])]
    fins[0]['fx'] = dict(col=lch(70, 18, 72), tip=lch(78, 14, 74), rays='lines', every=2, ray_dl=12, rim='none', alpha=(214, 190))
    fins.append(fp.blade(cr, 0.86, 3, width=2, angle=55, flut=FL[f]))
    fins[1]['fx'] = dict(col=lch(66, 16, 70), tip=lch(72, 14, 72), rays='none', rim='none', alpha=(200, 180))
    return cr.render(fins)


# ---------------------------------------------------------------- buenos aires tetra 40x28
# photos (Hyphessobrycon anisitsi): classic tetra (L/D ~2.9), bright silver body with a blue-silver sheen above the midline, a
# BLACK wedge on the caudal peduncle running into the middle rays of the tail (a dark cross with the red), red-orange caudal, anal
# and pelvic fins, dorsal red at the base, red upper half of the eye, adipose fin.  refs: bw diamond tetra (silver with bright
# pixels), pf congo tetra (silver + coloured fins).  colour: silver L84 C6 h220; fins red L56 C48 h32 (focal), wedge near-black.
def buenos_aires_tetra(f):
    W, H = 40, 28
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=11, m=0.5, ped=0.34, snout=0.3, top_k=0.54, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7, yc=13)
    R = {'body': ramp(84, 6, 220), 'sheen': ramp(76, 12, 230), 'dark': ramp(20, 4, 220, Ls=[20, 16, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('sheen', lambda x, y, v: 0.18 < v < 0.42 and x > at(cr, 0.12))
    P.mark(scale_pts(cr, at(cr, 0.14), at(cr, 0.76), 0.2, 0.62, dx=4, dy=3, shape=((1, 1),)), 1)
    for x in range(cr.x0, at(cr, 0.12) + 1):                                   # black peduncle wedge, thinning toward the body
        t, b = cr.prof[x]; m = (t + b) // 2; w = 1 if x > at(cr, 0.07) else 2
        P.mark([(x, y) for y in range(m - w + 1, m + w)], 0, name='dark')
    P.mark(gill_arc(cr, 0.82), 1)
    P.top_rim(1); P.belly((2, 1), frac=0.24)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(52, 46, 30))
    red, rtip = lch(56, 48, 32), lch(62, 42, 36)
    fins = [fp.tail(cr, 7, 6, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.edge(cr, 0.46, 0.58, 5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.14, 0.42, 4, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.56, 4, width=2, angle=52, flut=FL[f]),
            adipose(cr, at(cr, 0.16), at(cr, 0.2), lch(76, 8, 220), h=1)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(224, 200))
    fins[1]['fx'] = dict(col=lch(76, 8, 220), tip=lch(82, 6, 220), rays='lines', every=2, ray_dl=9, rim='none', alpha=(196, 170), lead=red)
    for i in (2, 3): fins[i]['fx'] = dict(col=red, tip=rtip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(222, 198))
    im = cr.render(fins)
    t, b = cr.prof[cr.x0]; m = (t + b) // 2                                       # the wedge runs into the middle tail rays
    fin_px(im, [(cr.x0 - k, m) for k in range(1, 5)] + [(cr.x0 - 1, m - 1), (cr.x0 - 1, m + 1)], R['dark'][0])
    return im


# ---------------------------------------------------------------- chanchito 42x32
# photos (Australoheros facetus): compact cichlid (L/D ~2.4), olive-yellow to bronze with 6-7 dark VERTICAL BARS, a black blotch
# mid-flank on the third bar, red eye, long spiny dorsal with a pointed soft rear, pointed anal, fins yellow-olive with dark spots,
# rounded tail.  refs: pf german blue ram (cichlid with bars + spiny dorsal points), bw severum (deep body, bars).
# colour: olive-gold L64 C32 h96; bars L40 (same hue), blotch L22.
def chanchito(f):
    W, H = 42, 32
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=14, m=0.52, ped=0.36, snout=0.36, top_k=0.55, a_tail=1.5, a_head=1.7, bot_tail=1.4, bot_head=1.7, yc=15)
    narrow_mouth(cr, 3)                                                       # mouth <= 3 px tall
    R = {'body': ramp(72, 40, 92, hue_drift=-8), 'bar': ramp(48, 28, 90, Ls=[48, 42, 36, 29, 20, 9]), 'blot': ramp(22, 8, 80, Ls=[22, 18, 14, 11, 8, 5])}
    P = Paint(cr, R)
    for k, u in enumerate((0.12, 0.27, 0.42, 0.57, 0.72)):                      # vertical bars, wider on the back, fading at the belly
        x0 = at(cr, u)
        P.region('bar', lambda x, y, v, x0=x0: (x0 <= x <= x0 + 1 and 0.08 < v < 0.72) or (x == x0 + 2 and 0.08 < v < 0.4))
    xb = at(cr, 0.38); yb = ypos(cr, xb, 0.48)
    P.mark([(xb + dx, yb + dy) for dx in range(-1, 3) for dy in range(0, 2)], 0, name='blot')
    P.mark(gill_arc(cr, 0.82), 1)
    P.top_rim(1); P.belly((2, 1), frac=0.24)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(46, 50, 30))
    mem, tip, dk = lch(72, 36, 90), lch(78, 30, 92), lch(38, 18, 80)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=BEND[f] * 0.7),
            fp.spiny(cr, 0.34, 0.76, 5, every=2, valley=0.66, lean=0.3),
            rear_fin(cr, 0.12, 0.36, 6, reach=4, flut=FL[f]),
            rear_fin(cr, 0.12, 0.34, 5, up=False, reach=3, flut=-FL[f]),
            fp.blade(cr, 0.6, 5, width=2, angle=46, flut=FL[f])]
    for i in (0, 1, 2, 3): fins[i]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(220, 196), spots=(dk, 3, 2, 1))
    fins[4]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(214, 192))
    return cr.render(fins)


# ---------------------------------------------------------------- coastal shiner 38x26
# photos (Notropis petersoni): slim minnow (L/D ~4.6), olive back with dark-edged scales, silver flanks, ONE black lateral stripe from
# the snout through the eye to a small spot at the tail base, pale belly, clear fins.  refs: ac ohrid spirlin (slim silver body,
# clean fins), pf zebra danio (single stripe).  colour: silver L82 C6 h100; back olive L60 C14 h100; stripe L22.
def coastal_shiner(f):
    W, H = 38, 26
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=7, m=0.48, ped=0.38, snout=0.32, top_k=0.52, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7, yc=12)
    R = {'body': ramp(82, 6, 100), 'back': ramp(60, 14, 100, Ls=[60, 52, 44, 36, 26, 10]), 'dark': ramp(22, 6, 100, Ls=[22, 18, 14, 11, 8, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.04))
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.84), 0.0, 0.28, dx=3, dy=2, shape=((0, 0),)), 2)
    P.mark(line_fit(cr, at(cr, 0.02), at(cr, 0.8), 0.5), 0, name='dark')
    xs = cr.x0 + 1; P.mark([(xs, ypos(cr, xs, 0.5) - 1), (xs + 1, ypos(cr, xs, 0.5) - 1)], 0, name='dark')       # caudal spot
    P.top_rim(1); P.belly((1,), frac=0.2)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 2, lch(92, 6, 100))
    clr = (lch(74, 8, 110), lch(82, 6, 110))
    fins = [fp.tail(cr, 7, 5, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.edge(cr, 0.42, 0.54, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.22, 0.34, 3, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=52, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=clr[0], tip=clr[1], rays='lines', every=2, ray_dl=9, rim='none', alpha=(192, 166))
    return cr.render(fins)


# ---------------------------------------------------------------- common snook 64x30
# photos (Centropomus undecimalis): long and streamlined (L/D ~4.3), a CONCAVE forehead with a projecting lower jaw, TWO separate
# dorsals (spiny, then soft), a jet-black LATERAL LINE running from the gill to the end of the forked tail, olive-yellow back over
# silver flanks, yellowish pelvic / anal fins.  refs: ac taimen (long streamlined body), bw silver arowana (big silver body).
# colour: silver L76 C7 h100, back olive L60 C16 h98; lateral line L16 (the signature); fins pale yellow-olive.
def common_snook(f):
    W, H = 64, 30
    cr = Creature(W, H)
    body(cr, W, H, L=54, depth=12, m=0.5, ped=0.3, snout=0.24, top_k=0.52, a_tail=1.4, a_head=0.8, bot_tail=1.4, bot_head=1.6,
         head_drop=-0.6, yc=14)
    R = {'body': ramp(76, 7, 100), 'back': ramp(60, 16, 98, Ls=[60, 52, 44, 36, 26, 10]), 'dark': ramp(16, 4, 90, Ls=[16, 13, 10, 8, 6, 4])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.04))
    P.mark([(x, ypos(cr, x, 0.42)) for x in range(cr.x0, at(cr, 0.8))], 0, name='dark')      # lateral line follows the back's curve
    P.mark(gill_arc(cr, 0.86), 1)
    P.top_rim(1); P.belly((2, 1), frac=0.2)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.82, 3, lch(94, 6, 100))
    yel, ytip, grey = lch(74, 30, 96), lch(80, 26, 98), (lch(66, 10, 100), lch(74, 8, 100))
    fins = [fp.tail(cr, 9, 7, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.spiny(cr, 0.52, 0.66, 6, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.3, 0.44, 5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.2, 0.32, 5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 5, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.82, 5, width=2, angle=62, flut=-FL[f])]
    fins[0]['fx'] = dict(col=grey[0], tip=yel, rays='lines', every=2, ray_dl=10, rim='none', alpha=(214, 192))
    for i in (1, 2): fins[i]['fx'] = dict(col=grey[0], tip=grey[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(210, 186))
    for i in (3, 4): fins[i]['fx'] = dict(col=yel, tip=ytip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(220, 198))
    fins[5]['fx'] = dict(col=grey[0], tip=grey[1], rays='none', rim='none', alpha=(206, 184))
    im = cr.render(fins)
    t, b = cr.prof[cr.x0]; m = ypos(cr, cr.x0, 0.42)                              # the lateral line runs out to the tail fork
    fin_px(im, [(cr.x0 - k, m) for k in range(1, 6)], R['dark'][0])
    return im


# ---------------------------------------------------------------- curimbata 58x34
# photos (Prochilodus lineatus): deep, high-backed detritivore (L/D ~2.9), silver with large clear scales and faint dark lengthwise
# lines along the scale rows, a small sucker mouth, adipose fin; the forked tail and the anal fin carry DARK zigzag bands across a
# grey-yellowish membrane.  refs: bw silver dollar (deep silver body), ac omul (silver coregonid scale rows).
# colour: silver L78 C6 h95, back L64 C10; lines L60; fins grey L64 with dark bands L30.
def curimbata(f):
    W, H = 58, 34
    cr = Creature(W, H)
    body(cr, W, H, L=46, depth=16, m=0.56, ped=0.3, snout=0.3, top_k=0.56, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7, yc=16)
    narrow_mouth(cr, 3)                                                       # mouth <= 3 px tall
    R = {'body': ramp(78, 6, 95), 'back': ramp(64, 10, 100, Ls=[64, 56, 48, 39, 28, 10]), 'hi': ramp(88, 4, 95)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.22 and x > at(cr, 0.06))
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.8), 0.22, 0.7, dx=4, dy=3, shape=((0, 0),)), 0, name='hi')
    for v in (0.34, 0.5, 0.66):                                                   # faint lengthwise lines along the scale rows
        P.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.08), at(cr, 0.8)) if x % 4 != 3], 1)
    P.mark(gill_arc(cr, 0.82), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.22)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 3, None)
    mem, tip, dk = lch(66, 10, 95), lch(72, 12, 90), lch(30, 8, 90)
    fins = [fp.tail(cr, 10, 9, 'forked', bend=BEND[f] * 0.8, fork=0.55),
            fp.edge(cr, 0.46, 0.62, 7, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.3, 5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.5, 5, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.78, 5, width=2, angle=60, flut=-FL[f]),
            adipose(cr, at(cr, 0.14), at(cr, 0.18), lch(70, 8, 95), h=1)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(216, 194), bands=(dk, 3))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(212, 190))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(214, 192), bands=(dk, 3))
    for i in (3, 4): fins[i]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(206, 184))
    return cr.render(fins)


SPECIES = {
    'cs_banded_knifefish_swim_50x20_4f.png': (banded_knifefish, 50, 20, 1),
    'cs_buenos_aires_tetra_swim_40x28_4f.png': (buenos_aires_tetra, 40, 28, 1),
    'cs_chanchito_swim_42x32_4f.png': (chanchito, 42, 32, 1),
    'cs_coastal_shiner_swim_38x26_4f.png': (coastal_shiner, 38, 26, 1),
    'cs_common_snook_swim_64x30_4f.png': (common_snook, 64, 30, 1),
    'cs_curimbata_swim_58x34_4f.png': (curimbata, 58, 34, 1),
}
