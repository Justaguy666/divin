"""Remake v2, clear spring batch 4: redbreast sunfish, spotted sunfish, suwannee bass, three spot piau, striped mullet, piraputanga.
Design card per species (Commons photos + anatomy + refs).  cs water band: L49 C21 h-176 (aquamarine).  Head = high x.
Outline: remake_cs1.soft_ol (one soft colour all round)."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import adipose, pectoral_over
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span, narrow_mouth
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b3 import eye_at
from remake_cs1 import soft_ol
from remake_cs2 import tail_streak
from remake_cs3 import dashed, blob


def ear_flap(P, cr, u, v, length, name='dark', rim=None):
    """sunfish opercular flap: a dark tab running back from the gill cover (optionally a pale rim below it)"""
    x = at(cr, u); y = ypos(cr, x, v)
    P.mark([(x - k, y) for k in range(length)] + [(x - k, y + 1) for k in range(length - 1)], 0, name=name)
    if rim: P.mark([(x - k, y + 2) for k in range(length - 1)], 0, name=rim)


# ---------------------------------------------------------------- redbreast sunfish 44x32
# photos (Lepomis auritus): deep round sunfish, olive-bronze back and upper flank with rows of rust-orange spots, a bright
# coral-orange BREAST and belly, the LONG narrow black EAR FLAP running far back off the gill cover, two turquoise streaks on the
# cheek, spiny + soft dorsal joined, coral pelvics and anal.  refs: pf german blue ram (deep body, cheek colour), bw festivum.
# colour: olive-bronze L56 C26 h92, breast coral L64 C50 h52, spots L58 C40 h55, cheek streak L70 C28 h205.
def redbreast_sunfish(f):
    W, H = 44, 32
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=17, m=0.5, ped=0.28, snout=0.3, top_k=0.56, a_tail=1.6, a_head=1.7, bot_tail=1.6, bot_head=1.8, yc=16)
    narrow_mouth(cr, 3)                                                       # mouth <= 3 px tall
    R = {'body': ramp(58, 26, 92), 'back': ramp(46, 22, 100, Ls=[46, 40, 34, 27, 19, 9]), 'org': ramp(66, 50, 52),
         'spot': ramp(66, 50, 50), 'blue': ramp(70, 28, 205), 'dark': ramp(18, 6, 90, Ls=[18, 15, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.22 and x > at(cr, 0.06))
    P.region('org', lambda x, y, v: v > 0.6 + 0.04 * ((x // 3) % 2) and x > at(cr, 0.12))
    for k, v in enumerate((0.24, 0.36, 0.48)):
        P.mark(dashed(cr, at(cr, 0.1), at(cr, 0.74), v, 3, k), 0, name='spot')
    xc = at(cr, 0.88)
    P.mark([(xc, ypos(cr, xc, 0.54)), (xc + 1, ypos(cr, xc + 1, 0.56)), (xc - 1, ypos(cr, xc, 0.68)), (xc, ypos(cr, xc, 0.7)),
            (xc + 1, ypos(cr, xc + 1, 0.72))], 0, name='blue')
    ear_flap(P, cr, 0.82, 0.4, 5)
    P.top_rim(1); P.belly((2, 1), frac=0.16)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 4, lch(56, 34, 60))
    olive, coral = lch(54, 22, 92), lch(62, 46, 52)
    fins = [fp.tail(cr, 7, 7, 'emarginate', bend=BEND[f] * 0.7),
            fp.spiny(cr, 0.44, 0.74, 4.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.2, 0.46, 6, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 5, width=3, angle=38, flut=FL[f])]
    fins[0]['fx'] = dict(col=lch(58, 26, 80), tip=lch(64, 22, 82), rays='lines', every=2, ray_dl=10, rim='none', alpha=(210, 186))
    fins[1]['fx'] = dict(col=olive, tip=lch(60, 18, 92), rays='lines', every=2, ray_dl=12, rim='none', alpha=(212, 188))
    fins[2]['fx'] = dict(col=olive, tip=lch(60, 18, 92), rays='sparse', every=2, ray_dl=10, rim='none', alpha=(210, 186))
    for i in (3, 4): fins[i]['fx'] = dict(col=coral, tip=lch(68, 40, 56), rays='none', rim='none', alpha=(218, 196))
    xp = at(cr, 0.72); pectoral_over(cr, xp, ypos(cr, xp, 0.58), 5, 2, lch(68, 30, 70), rim=None, a=170, flap=FL[f])
    return cr.render(fins)


# ---------------------------------------------------------------- spotted sunfish 40x30
# photos (Lepomis punctatus): the DARK sunfish - deep olive-charcoal body peppered with black SPECKS (one per scale), a faint rust
# breast, a RED eye, a short black ear flap with a PALE rim, dusky rounded fins.  refs: bw sterbai cory (dark body with dots), ac
# burbot (speckled dark body).  colour: olive-charcoal L44 C12 h105, specks L16, breast rust L50 C30 h45, flap rim L78.
def spotted_sunfish(f):
    W, H = 40, 30
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=16, m=0.5, ped=0.28, snout=0.3, top_k=0.56, a_tail=1.6, a_head=1.7, bot_tail=1.6, bot_head=1.8, yc=15)
    narrow_mouth(cr, 3)                                                       # mouth <= 3 px tall
    R = {'body': ramp(48, 12, 105), 'back': ramp(38, 12, 110, Ls=[38, 33, 28, 22, 15, 8]), 'rust': ramp(52, 30, 45),
         'dark': ramp(16, 4, 100, Ls=[16, 13, 10, 8, 6, 4]), 'pale': ramp(80, 10, 95)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 and x > at(cr, 0.06))
    P.region('rust', lambda x, y, v: v > 0.66 and at(cr, 0.4) < x < at(cr, 0.86))
    P.mark(scale_pts(cr, at(cr, 0.08), at(cr, 0.82), 0.16, 0.8, dx=2, dy=2, shape=((0, 0),)), 0, name='dark')
    ear_flap(P, cr, 0.82, 0.4, 3, rim='pale')
    P.top_rim(1); P.belly((2, 1), frac=0.14)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 4, lch(48, 52, 30))
    dusk, dtip = lch(44, 12, 100), lch(52, 10, 100)
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=BEND[f] * 0.7),
            fp.spiny(cr, 0.44, 0.74, 4.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.2, 0.46, 5.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 5, width=3, angle=38, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=dusk, tip=dtip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 190))
    return cr.render(fins)


# ---------------------------------------------------------------- suwannee bass 48x28
# photos (Micropterus notius): chunky bass (L/D ~3.4) with a big jaw reaching under the eye, bronze-olive, a row of dark lateral
# BLOTCHES joined into a broken band, dark saddles over the back, RED eye, bright TURQUOISE cheek, chin and breast on males, spiny +
# soft dorsal with a notch, emarginate tail.  refs: bw dwarf pike cichlid (blotch row), ac lenok (bronze predator).
# colour: bronze-olive L60 C26 h88, blotches L28, turquoise L66 C30 h200, eye red.
def suwannee_bass(f):
    W, H = 48, 28
    cr = Creature(W, H)
    body(cr, W, H, L=38, depth=13, m=0.52, ped=0.3, snout=0.36, top_k=0.54, a_tail=1.6, a_head=1.4, bot_tail=1.6, bot_head=1.7, yc=14)
    narrow_mouth(cr, 3)                                                       # mouth <= 3 px tall
    R = {'body': ramp(62, 26, 88), 'back': ramp(48, 22, 95, Ls=[48, 41, 35, 28, 20, 9]), 'dark': ramp(28, 10, 80, Ls=[28, 23, 18, 14, 10, 6]),
         'turq': ramp(66, 30, 200)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.26 and x > at(cr, 0.04))
    P.region('turq', lambda x, y, v: v > 0.62 and x > at(cr, 0.74))
    for u in (0.1, 0.22, 0.34, 0.46, 0.58, 0.7):                                 # lateral blotch row, separate blotches
        x = at(cr, u); P.mark(blob(x, ypos(cr, x, 0.4), 2, 3), 0, name='dark')
    for u in (0.3, 0.48, 0.64): x = at(cr, u); P.mark(blob(x, ypos(cr, x, 0.08), 2, 2), 1, name='dark')
    xm = at(cr, 0.92); P.mark([(xm + k, ypos(cr, xm + k, 0.62)) for k in range(-1, 2)], 2, name='dark')     # big jaw
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.16)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 3, lch(48, 50, 30))
    mem, tip = lch(58, 22, 88), lch(64, 18, 90)
    fins = [fp.tail(cr, 7, 6, 'emarginate', bend=BEND[f] * 0.7),
            fp.spiny(cr, 0.46, 0.7, 4.5, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.2, 0.44, 5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.32, 4.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.62, 4, width=2, angle=46, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(212, 188))
    fins[4]['fx'] = dict(col=lch(62, 26, 80), tip=lch(68, 22, 84), rays='none', rim='none', alpha=(206, 186))
    return cr.render(fins)


# ---------------------------------------------------------------- three spot piau 50x24
# photos (Leporinus friderici): cylindrical headstander (L/D ~4), small mouth at the snout tip, olive-gold back over a silvery-gold
# flank with fine scale rows, THREE round BLACK SPOTS along the midline (the last at the tail base), faint dark saddles over the back,
# tangerine-amber fins and tail.  refs: bw banded leporinus (same genus, clean pattern), ac omul (silvery cylinder).
# colour: silvery gold L74 C20 h88, back L58, spots L16, fins amber L68 C40 h65.
def three_spot_piau(f):
    W, H = 50, 24
    cr = Creature(W, H)
    body(cr, W, H, L=39, depth=10, m=0.5, ped=0.34, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.6, yc=12)
    R = {'body': ramp(76, 20, 88), 'back': ramp(58, 20, 95, Ls=[58, 50, 43, 35, 25, 11]), 'dark': ramp(16, 4, 80, Ls=[16, 13, 10, 8, 6, 4])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.28 and x > at(cr, 0.04))
    for u in (0.1, 0.38, 0.62):
        x = at(cr, u); y = ypos(cr, x, 0.46); P.mark(blob(x - 1, y - 1, 3, 3), 0, name='dark')
    for u in (0.28, 0.5, 0.72): x = at(cr, u); P.mark(blob(x, ypos(cr, x, 0.06), 2, 2), 2, name='back')
    P.top_rim(1); P.belly((1,), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.92, 3, lch(80, 20, 80))
    amb, atip = lch(68, 40, 65), lch(74, 34, 68)
    fins = [fp.tail(cr, 8, 6, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.edge(cr, 0.46, 0.6, 6, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.14, 0.26, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.48, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=58, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.16), amb, h=1)]
    for fn in fins[:5]: fn['fx'] = dict(col=amb, tip=atip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(216, 192))
    return cr.render(fins)


# ---------------------------------------------------------------- striped mullet 50x24
# photos (Mugil cephalus): torpedo (L/D ~4.5) with a broad BLUNT flat head and a small mouth, blue-grey back over a bright silver
# flank with 5-7 thin dark lengthwise STRIPES (scale rows), TWO widely spaced small dorsals (the first spiny), a dark spot at the
# pectoral base set high, forked tail.  refs: ac omul / ohrid spirlin (silver torpedo, clean fins).
# colour: silver L80 C5 h220, back blue-grey L56 C12 h230, stripes L44, fins grey.
def striped_mullet(f):
    W, H = 50, 24
    cr = Creature(W, H)
    body(cr, W, H, L=40, depth=10, m=0.56, ped=0.32, snout=0.5, top_k=0.5, a_tail=1.5, a_head=1.9, bot_tail=1.5, bot_head=1.8, yc=12)
    narrow_mouth(cr, 3)                                                       # mouth <= 3 px tall
    R = {'body': ramp(80, 5, 220), 'back': ramp(56, 12, 230, Ls=[56, 49, 42, 34, 24, 11]), 'stripe': ramp(58, 8, 230)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.28 and x > at(cr, 0.03))
    for v in (0.36, 0.52, 0.68): P.mark(line_fit(cr, at(cr, 0.06), at(cr, 0.8), v), 0, name='stripe')
    xp = at(cr, 0.74); P.mark(blob(xp, ypos(cr, xp, 0.3), 2, 2), 3, name='back')
    P.top_rim(1); P.belly((1,), frac=0.2)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.93, 3, lch(86, 6, 90))
    mem, tip = lch(68, 8, 225), lch(74, 6, 225)
    fins = [fp.tail(cr, 9, 7, 'forked', bend=BEND[f] * 0.8, fork=0.55),
            fp.spiny(cr, 0.5, 0.58, 4, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.24, 0.32, 4, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.2, 0.3, 4, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.74, 4, width=2, angle=30, flut=-FL[f])]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(206, 182))
    return cr.render(fins)


# ---------------------------------------------------------------- piraputanga 56x28
# photos (Brycon hilarii, clear rivers of Bonito): sleek silver Brycon (L/D ~3.8) with a golden sheen, slate-olive back, a BRIGHT
# RED-ORANGE tail with a black streak through its middle that runs onto the peduncle, red adipose, a small dark humeral spot,
# amber-edged anal fin.  refs: ac taimen (sleek predator with a red tail), pf congo tetra (silver + orange fins).
# colour: silver-gold L78 C14 h88, back L58 C14 h110, tail red-orange L58 C54 h40 (focal), streak L18.
def piraputanga(f):
    W, H = 56, 28
    cr = Creature(W, H)
    body(cr, W, H, L=44, depth=12, m=0.5, ped=0.3, snout=0.3, top_k=0.54, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7, yc=14)
    R = {'body': ramp(80, 10, 200), 'back': ramp(54, 14, 210, Ls=[54, 47, 40, 32, 23, 10]), 'gold': ramp(76, 30, 82),
         'shine': ramp(92, 4, 200), 'dark': ramp(18, 4, 80, Ls=[18, 15, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.26 and x > at(cr, 0.04))
    P.region('gold', lambda x, y, v: v > 0.56 and x > at(cr, 0.06))          # golden lower flank (photos), silver-blue above
    P.mark(line_fit(cr, at(cr, 0.12), at(cr, 0.8), 0.4), 0, name='shine')
    for x in range(cr.x0, at(cr, 0.12) + 1):                                    # streak onto the peduncle
        P.mark([(x, ypos(cr, x, 0.5))], 0, name='dark')
    xh = at(cr, 0.76); P.mark(blob(xh, ypos(cr, xh, 0.32), 2, 2), 0, name='dark')
    P.mark(gill_arc(cr, 0.82), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 3, lch(82, 14, 85))
    red, rtip = lch(58, 54, 40), lch(64, 48, 44)
    fins = [fp.tail(cr, 10, 8, 'forked', bend=BEND[f] * 0.8, fork=0.55),
            fp.edge(cr, 0.46, 0.58, 6, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.12, 0.38, 5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.52, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.78, 5, width=2, angle=58, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.16), red, h=1)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(226, 204))
    fins[1]['fx'] = dict(col=lch(66, 14, 100), tip=lch(72, 12, 100), rays='lines', every=2, ray_dl=9, rim='none', alpha=(206, 182))
    fins[2]['fx'] = dict(col=lch(70, 16, 90), tip=lch(74, 40, 70), rays='lines', every=2, ray_dl=9, rim='none', alpha=(210, 188))
    for i in (3, 4): fins[i]['fx'] = dict(col=lch(72, 24, 70), tip=lch(78, 20, 72), rays='none', rim='none', alpha=(206, 186))
    im = cr.render(fins)
    tail_streak(im, cr, lch(18, 4, 80), 7, f)
    return im


SPECIES = {
    'cs_redbreast_sunfish_swim_44x32_4f.png': (redbreast_sunfish, 44, 32, 1),
    'cs_spotted_sunfish_swim_40x30_4f.png': (spotted_sunfish, 40, 30, 1),
    'cs_suwannee_bass_swim_48x28_4f.png': (suwannee_bass, 48, 28, 1),
    'cs_three_spot_piau_swim_50x24_4f.png': (three_spot_piau, 50, 24, 1),
    'cs_striped_mullet_swim_50x24_4f.png': (striped_mullet, 50, 24, 1),
    'cs_piraputanga_swim_56x28_4f.png': (piraputanga, 56, 28, 1),
}
