"""Remake v2, batch 6 (marsh swamp bottom fish, 'move' sheets): european bullhead, european weatherfish, stone loach.
Design card per species (Commons photos + anatomy + refs).  ms water band: L33 C26 h129.  Head = high x; belly sits on the substrate."""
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
from benthic import flat_body, floor_pectoral
from finkit import pectoral_over


# ---------------------------------------------------------------- european bullhead 38x16
# photos (Cottus gobio): huge broad flat head about 1/3 of the length, body tapering to a thin peduncle, FLAT belly on the bed,
# two dorsal fins (a low spiny first, a longer soft second), big fan-shaped pectorals spread on the stones, small pelvics, rounded
# tail; mottled brown with 3-4 dark saddles over a paler marbling, pale belly, eyes on top of the head.
# refs: ac stone / deepwater sculpin (head-heavy flat body, fan pectoral), bw banjo catfish (mottled flat body).
# colour: brown L46 C18 h66 (+13), saddles near-black, pectoral fan lighter with dark rays.
def european_bullhead(f, md='move'):
    if md != 'move': f = (0, 1, 0, 3)[f]            # idle: resting on the floor, fins / barbels only breathe (A-B-A-C)
    W, H = 38, 16
    cr = Creature(W, H)
    flat_body(cr, W, H, L=31, depth=9, m=0.74, ped=0.3, snout=0.74, a_tail=1.3, a_head=3.0, chin=0.1, tail_lift=0.34, hump=0.6,
              x_head=W - 3)
    R = {'body': ramp(48, 18, 66, hue_drift=-6, Ls=[50, 42, 34, 26, 17, 8]), 'dark': ramp(24, 10, 60, Ls=[24, 19, 15, 11, 8, 6]), 'pale': ramp(66, 18, 70)}
    P = Paint(cr, R)
    P.region('pale', lambda x, y, v: v > 0.78 and x > at(cr, 0.12))
    for u, w in ((0.3, 3), (0.5, 3), (0.68, 3)):                                  # dark saddles over the back, fading down the flank
        for dx in range(w):
            xx = at(cr, u) + dx
            for y in range(cr.prof[xx][0] + 1, cr.prof[xx][0] + 4): P.mark([(xx, y)], 0, name='dark')
    rnd = random.Random(601)
    P.mark(blotches(cr, rnd, 7, 0.1, 0.92, 0.3, 0.7, sizes=((1, 1), (2, 1), (2, 2))), 1, name='dark')
    P.top_rim(1); P.belly((2, 1), frac=0.2)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.9); cr.eye = (x, cr.prof[x][0] + 1, hx('c8a850'))
    mem, tip, dk = lch(64, 20, 70), lch(70, 18, 72), lch(28, 10, 60)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=BEND[f] * 0.6),
            fp.spiny(cr, 0.52, 0.7, 4, every=2, valley=0.55, lean=0.3),
            fp.edge(cr, 0.14, 0.48, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.4, 2, 'low', up=False, lean=0.4)]
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 10, 7, lch(70, 20, 72), rim=lch(36, 12, 62), a=235, flap=FL[f])     # big fan lying over the flank (sculpin ref)
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), bands=(dk, 3))
    for i in (1, 2): fins[i]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=12, rim='none', alpha=(224, 204), spots=(dk, 3, 2, 1))
    fins[3]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(200, 180))
    return cr.render(fins)


# ---------------------------------------------------------------- european weatherfish 52x12
# photos (Misgurnus fossilis): eel-like but a real fish (L/D ~9), cylindrical, 10 barbels round the small mouth (6 upper, 4 lower),
# tiny eyes, one small dorsal in the middle of the back, small pelvics, a rounded tail; flanks with 2-3 dark brown longitudinal
# stripes between pale yellow-ochre bands, orange-yellow belly, back olive-brown.
# refs: bw farlowella (long thin body, clean stripe), ac ohrid spined loach (stripes + pale belly).  colour: ochre L58 C26 h80,
# stripes dark brown, belly orange L66 C32 h68.
def european_weatherfish(f, md='move'):
    if md != 'move': f = (0, 1, 0, 3)[f]            # idle: resting on the floor, fins / barbels only breathe (A-B-A-C)
    W, H = 52, 12
    cr = Creature(W, H)
    flat_body(cr, W, H, L=43, depth=6, m=0.6, ped=0.5, snout=0.55, a_tail=1.3, a_head=1.8, chin=0.12, tail_lift=0.3,
              x_head=W - 5)
    R = {'body': ramp(60, 28, 84, hue_drift=-6), 'dark': ramp(30, 14, 62, Ls=[30, 24, 18, 13, 9, 6]), 'belly': ramp(70, 38, 70, hue_drift=-4),
         'back': ramp(44, 20, 80, hue_drift=-6, Ls=[44, 36, 29, 22, 15, 8])}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: v > 0.7 and x > at(cr, 0.04))
    P.region('back', lambda x, y, v: v < 0.2 and x > at(cr, 0.02))
    up = line_fit(cr, at(cr, 0.04), at(cr, 0.9), 0.3)
    lo = line_fit(cr, at(cr, 0.04), at(cr, 0.9), 0.58)
    P.mark(up, 0, name='dark'); P.mark(lo, 0, name='dark')
    P.mark(gill_arc(cr, 0.84, 0.1, 0.9), 1, name='dark')
    P.top_rim(1); P.belly((1,), frac=0.2)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.94, 2, hx('e0d090'))
    mem, tip, dk = lch(64, 34, 76), lch(72, 30, 80), lch(34, 14, 60)
    fins = [fp.tail(cr, 6, 4, 'rounded', bend=BEND[f] * 0.5),
            fp.edge(cr, 0.4, 0.54, 4.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.2, 0.32, 2, 'low', up=False, lean=0.5),
            fp.blade(cr, 0.58, 3, width=2, angle=48),
            fp.blade(cr, 0.8, 4, width=2, angle=58, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=14, rim='none', alpha=(224, 200), spots=(dk, 3, 2, 1))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=14, rim='none', alpha=(224, 200), spots=(dk, 3, 2, 1))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(210, 188))
    for i in (3, 4): fins[i]['fx'] = dict(col=lch(70, 38, 70), tip=lch(76, 32, 72), rays='none', rim='none', alpha=(230, 210))
    im = cr.render(fins)
    from marks import barbel_lines
    xm = cr.x1; tb, bb = cr.prof[xm]
    bc = lch(74, 20, 80) + (255,)
    barbel_lines(im, [(xm, tb + 1, 4, -2, 0), (xm, tb + 2, 4, -1, 0), (xm, tb + 3, 4, 1, 0)], f % 3, col=bc)
    barbel_lines(im, [(xm - 1, bb, 1, 3, 0), (xm - 3, bb, 0, 3, 0)], (f + 1) % 3, col=bc)
    return im


# ---------------------------------------------------------------- stone loach 40x14
# photos (Barbatula barbatula): elongate (L/D ~6), rounded back, FLATTENED head with an under-slung mouth and 6 barbels (4 upper,
# 2 corners), tiny eyes on top, a high dorsal in the mid-back, big rounded pectorals, round-edged tail; olive-brown marbled with
# dark vermiculate blotches (saddles) over a paler ground, pale belly, dorsal and tail with dark dotted rows.
# refs: ac ohrid spined loach (blotch row + pale belly), bw farlowella (long thin bottom fish), bw banjo catfish (spots).
# colour: olive-tan L52 C20 h86, blotches dark brown ramp, belly pale cream.
def stone_loach(f, md='move'):
    if md != 'move': f = (0, 1, 0, 3)[f]            # idle: resting on the floor, fins / barbels only breathe (A-B-A-C)
    W, H = 40, 14
    cr = Creature(W, H)
    flat_body(cr, W, H, L=32, depth=7, m=0.58, ped=0.42, snout=0.55, a_tail=1.3, a_head=2.2, chin=0.14, tail_lift=0.3,
              x_head=W - 4)
    R = {'body': ramp(52, 20, 86, hue_drift=-6), 'dark': ramp(26, 10, 70, Ls=[26, 20, 16, 12, 9, 6]), 'pale': ramp(72, 16, 90)}
    P = Paint(cr, R)
    P.region('pale', lambda x, y, v: v > 0.72 and x > at(cr, 0.08))
    rnd = random.Random(603)
    P.mark(blotches(cr, rnd, 11, 0.06, 0.84, 0.08, 0.62, sizes=((2, 2), (3, 2), (2, 1), (3, 1))), 0, name='dark')
    P.top_rim(1); P.belly((2, 1), frac=0.2)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.88); cr.eye = (x, cr.prof[x][0] + 1, hx('c0a050'))
    mem, tip, dk = lch(56, 18, 86), lch(62, 16, 88), lch(26, 10, 70)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.4, 0.54, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.3, 2, 'low', up=False, lean=0.4)]
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 6, 4, lch(62, 18, 86), rim=None, a=200, flap=FL[f])
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), spots=(dk, 3, 2, 1))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), spots=(dk, 3, 2, 1))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(204, 184))
    im = cr.render(fins)
    from marks import barbel_lines
    xm = cr.x1; tb, bb = cr.prof[xm]
    bc = lch(60, 18, 86) + (255,)
    barbel_lines(im, [(xm, tb + 2, 3, 1, 0), (xm, tb + 3, 3, 2, 0)], f % 3, col=bc)
    barbel_lines(im, [(xm - 1, bb, 0, 2, 0), (xm - 3, bb, -1, 2, 0)], (f + 1) % 3, col=bc)
    return im


SPECIES = {
    'ms_european_bullhead_move_38x16_4f.png': (european_bullhead, 38, 16, 2),
    'ms_european_weatherfish_move_52x12_4f.png': (european_weatherfish, 52, 12, 2),
    'ms_stone_loach_move_40x14_4f.png': (stone_loach, 40, 14, 2),
}
