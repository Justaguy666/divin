"""Remake v2, batch 8 (marsh swamp): clown featherback (Chitala ornata) - replaces the tiger frog (hoplobatrachus rugulosus).
Design card from Commons photos + anatomy + refs.  ms water band: L33 C26 h129.  Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pfdraw import *
from sp_a import BEND, FL
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
from remake_b1 import line_fit, gill_arc
from remake_b3 import eye_at


# ---------------------------------------------------------------- clown featherback 60x26
# photos (Chitala ornata): knife-shaped, strongly compressed; small head with a CONCAVE forehead, the back rising steeply into a
# hump at ~0.6 of the length, deep belly; a tiny feather-like dorsal on top of the hump; ONE very long anal fin from behind the
# belly to the tail, joined to a small caudal; silver-grey body (olive-grey back), a row of 5-8 large black OCELLI ringed white /
# cream along the lower rear flank above the anal base, getting smaller toward the tail; big mouth reaching behind the eye.
# refs: bw black ghost knifefish (long anal fin running into the tail), bw silver arowana (big silver body, clean back).
# colour: silver-grey L70 C7 h105 (+37 over the swamp), back L54; ocelli near-black with an L86 cream ring (the focal point).
def clown_featherback(f):
    W, H = 60, 26
    cr = Creature(W, H)
    body(cr, W, H, L=52, depth=13, m=0.62, ped=0.08, snout=0.28, top_k=0.5, a_tail=1.0, a_head=0.6, bot_tail=1.5, bot_head=1.6,
         head_drop=0.8, x_head=W - 2, yc=10)
    R = {'body': ramp(70, 7, 105, hue_drift=-4), 'back': ramp(54, 10, 110, Ls=[54, 46, 38, 30, 22, 8]),
         'oc': ramp(18, 4, 90, Ls=[18, 15, 12, 10, 8, 6]), 'ring': ramp(86, 12, 92)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.2 and x > at(cr, 0.06))
    # ocelli: a row along the lower rear flank, the largest at the front of the row
    xs = [0.5, 0.41, 0.32, 0.24, 0.16]
    for k, u in enumerate(xs):
        x = at(cr, u); y = ypos(cr, x, 0.6)
        w, h = (3, 2) if k < 2 else (2, 2) if k < 4 else (2, 1)
        core = [(x + dx, y + dy) for dx in range(w) for dy in range(h)]
        ring = [(x - 1, y + dy) for dy in range(h)] + [(x + w, y + dy) for dy in range(h)] + [(x + dx, y - 1) for dx in range(w)] \
            + [(x + dx, y + h) for dx in range(w)]
        P.mark(ring, 0, name='ring'); P.mark(core, 0, name='oc')
    P.mark(gill_arc(cr, 0.88, 0.2, 0.8), 2)
    xm = at(cr, 0.95); P.mark([(xm + k, ypos(cr, xm + k, 0.62)) for k in range(0, 3)], 3)        # long mouth line
    P.top_rim(1); P.belly((2, 1), frac=0.14)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.95, 2, hx('c8c0a0'))
    mem, tip = lch(64, 6, 105), lch(72, 5, 105)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.0, 0.7, 5, 'low', up=False, lean=0.3, flut=-FL[f]),
            fp.edge(cr, 0.56, 0.62, 3, 'falcate', lean=0.7, flut=FL[f]),
            fp.blade(cr, 0.84, 4, width=2, angle=60, flut=FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(206, 182))
    fins[1]['fx'] = dict(col=lch(58, 7, 105), tip=lch(66, 6, 105), rays='lines', every=2, ray_dl=10, rim='none', alpha=(214, 192))
    fins[2]['fx'] = dict(col=lch(56, 8, 105), tip=lch(62, 7, 105), rays='none', rim='none', alpha=(214, 196))
    fins[3]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(200, 180))
    return cr.render(fins)


NEW_SPECIES = ('ms_clown_featherback_swim_60x26_4f.png',)        # replaces the frog: no installed sheet to compare with

SPECIES = {
    'ms_clown_featherback_swim_60x26_4f.png': (clown_featherback, 60, 26, 1),
}
