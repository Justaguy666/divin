"""Remake v2, clear spring batch 3: swamp darter, florida flagfish, sailfin molly, pearl cichlid, pike cichlid, lake chubsucker.
Design card per species (Commons photos + anatomy + refs).  cs water band: L49 C21 h-176 (aquamarine).  Head = high x.
Outline: remake_cs1.soft_ol (one soft colour all round)."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import pectoral_over
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b3 import eye_at
from remake_b4 import rear_fin
from remake_cs1 import soft_ol


def dashed(cr, x0, x1, v, step=2, phase=0):
    return [(x, ypos(cr, x, v)) for x in range(x0, x1 + 1) if (x + phase) % step == 0]


def blob(x, y, w, h):
    return [(x + dx, y + dy) for dx in range(w) for dy in range(h)]


# ---------------------------------------------------------------- swamp darter 32x20
# photos (Etheostoma fusiforme): tiny slender darter (L/D ~6), tan-olive speckled body, a row of 8-10 small dark square BLOTCHES
# along the side, dark TEARDROP under the eye, dark bar at the tail base, two dorsals (low spiny + soft), rounded tail, big fan
# pectorals it perches on.  refs: ac stone sculpin (fan pectoral, speckles), bw banjo / pf panda cory (small blotched bottom fish).
# colour: tan L70 C20 h80, blotches L32, speckled fins.
def swamp_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=6, m=0.56, ped=0.36, snout=0.36, top_k=0.48, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.5, yc=10)
    R = {'body': ramp(70, 20, 80), 'back': ramp(56, 18, 80, Ls=[56, 48, 41, 33, 24, 11]), 'dark': ramp(32, 12, 70, Ls=[32, 26, 20, 15, 11, 7])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.04))
    for u in (0.12, 0.24, 0.36, 0.48, 0.6, 0.72):                                # square blotches along the midline
        x = at(cr, u); P.mark(blob(x, ypos(cr, x, 0.46), 2, 2), 0, name='dark')
    rnd = random.Random(831)
    for _ in range(10):                                                        # fine speckles on the back
        x = rnd.randint(at(cr, 0.08), at(cr, 0.8)); P.mark([(x, ypos(cr, x, rnd.uniform(0.12, 0.3)))], 1, name='dark')
    xs = cr.x0 + 1; P.mark([(xs, ypos(cr, xs, v)) for v in (0.3, 0.5, 0.7)], 0, name='dark')                # tail-base bar
    xe = at(cr, 0.9); P.mark([(xe, ypos(cr, xe, 0.62)), (xe, ypos(cr, xe, 0.62) + 1)], 0, name='dark')        # teardrop
    P.top_rim(1); P.belly((1,), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 2, lch(84, 14, 80))
    mem, tip, dk = lch(76, 16, 80), lch(82, 12, 82), lch(34, 10, 70)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=BEND[f] * 0.6),
            fp.spiny(cr, 0.5, 0.68, 3, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.24, 0.46, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.22, 0.36, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 6, 4, lch(78, 16, 82), rim=None, a=210, flap=FL[f])
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(208, 184), spots=(dk, 2, 2, 1))
    return cr.render(fins)


# ---------------------------------------------------------------- florida flagfish 36x28
# photos (Jordanella floridae): deep SQUARE killifish (L/D ~2.3, deep peduncle), olive-green with a gold sheen, rows of red-orange
# dots that join into continuous FLAG LINES across the lower flank, one black BLOTCH mid-side, a long rounded dorsal carrying a black
# spot (and red dots), tangerine anal with red dots, rounded tail.  refs: pf boesemani rainbow (lines on a deep body), bw festivum.
# colour: olive-green L64 C26 h118, gold back L56, red lines L54 C46 h32, blotch L18.
def florida_flagfish(f):
    W, H = 36, 28
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=16, m=0.5, ped=0.42, snout=0.26, top_k=0.52, a_tail=1.7, a_head=1.7, bot_tail=1.7, bot_head=1.8, yc=14)
    R = {'body': ramp(66, 26, 118), 'back': ramp(56, 24, 100, Ls=[56, 48, 41, 33, 24, 11]), 'red': ramp(54, 46, 32),
         'gold': ramp(78, 34, 92), 'dark': ramp(18, 6, 100, Ls=[18, 15, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 and x > at(cr, 0.04))
    for v, ph in ((0.32, 1), (0.44, 0)):                                       # gold-spangled upper rows
        P.mark(dashed(cr, at(cr, 0.06), at(cr, 0.78), v, 2, ph), 0, name='gold')
    for v in (0.58, 0.74):                                                     # red flag lines across the lower flank
        P.mark(line_fit(cr, at(cr, 0.04), at(cr, 0.76), v), 0, name='red')
    P.mark(dashed(cr, at(cr, 0.08), at(cr, 0.7), 0.88, 2), 0, name='red')
    x = at(cr, 0.5); P.mark(blob(x - 1, ypos(cr, x, 0.4), 3, 2), 0, name='dark')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.14)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(70, 40, 60))
    red, olive = lch(54, 46, 32), lch(66, 22, 110)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.18, 0.62, 6, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.42, 5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.54, 3, width=2, angle=48, flut=FL[f])]
    fins[0]['fx'] = dict(col=olive, tip=lch(72, 20, 100), rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), spots=(red, 2, 2, 1))
    fins[1]['fx'] = dict(col=olive, tip=lch(72, 20, 100), rays='none', rim='none', alpha=(218, 196), spots=(red, 2, 2, 1))
    fins[2]['fx'] = dict(col=lch(68, 40, 58), tip=lch(74, 34, 62), rays='none', rim='none', alpha=(222, 198), spots=(red, 2, 2, 1))
    fins[3]['fx'] = dict(col=lch(68, 36, 58), tip=lch(74, 30, 62), rays='none', rim='none', alpha=(210, 188))
    im = cr.render(fins)
    dp = fins[1]['px']; ys = sorted({y for x, y in dp}); ym = ys[len(ys) // 2]              # black spot on the rear dorsal
    row = sorted(x for x, y in dp if y == ym); xm = row[len(row) // 3]
    fin_px(im, [(xm, ym), (xm + 1, ym), (xm, ym + 1), (xm + 1, ym + 1)], lch(16, 6, 100))
    return im


# ---------------------------------------------------------------- sailfin molly 40x32
# photos (Poecilia latipinna, wild male): olive-silver livebearer with a small upturned head, rows of dark dots between pearly
# scale rows, a HUGE SAIL dorsal starting at the nape - grey-blue, rows of dark spots, an amber-orange rim - and a rounded tail with an
# amber edge.  refs: pf dwarf gourami (rows of spangles on a compact body), bw festivum (big fin carrying the pattern).
# colour: olive-silver L72 C10 h105, dots L32, turquoise spangle L76 C24 h205 (relates to the water), sail grey-blue, rim amber L74 C50 h75.
def sailfin_molly(f):
    W, H = 40, 32
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=10, m=0.46, ped=0.46, snout=0.28, top_k=0.5, a_tail=1.3, a_head=1.3, bot_tail=1.3, bot_head=1.6, yc=19)
    R = {'body': ramp(74, 10, 105), 'back': ramp(58, 12, 110, Ls=[58, 50, 43, 35, 25, 11]), 'spang': ramp(78, 24, 205),
         'dark': ramp(32, 8, 100, Ls=[32, 26, 21, 16, 11, 7])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.26 and x > at(cr, 0.04))
    for k, v in enumerate((0.34, 0.5, 0.66)):
        P.mark(dashed(cr, at(cr, 0.06), at(cr, 0.8), v, 3, k), 0, name='dark')
        P.mark(dashed(cr, at(cr, 0.1), at(cr, 0.76), v + 0.08, 4, k + 1), 0, name='spang')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((1,), frac=0.16)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(80, 20, 90))
    amber, sail, dk = lch(74, 50, 75), lch(66, 12, 220), lch(30, 8, 220)
    fins = [fp.tail(cr, 7, 7, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.2, 0.8, 13, 'rounded', lean=0.25, flut=FL[f]),
            fp.edge(cr, 0.3, 0.44, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=48, flut=FL[f])]
    fins[0]['fx'] = dict(col=lch(70, 12, 110), tip=lch(76, 10, 110), rays='lines', every=2, ray_dl=9, rim=amber, alpha=(214, 190))
    fins[1]['fx'] = dict(col=sail, tip=lch(72, 10, 220), rays='lines', every=2, ray_dl=8, rim=amber, alpha=(220, 200), spots=(dk, 3, 2, 2))
    for i in (2, 3): fins[i]['fx'] = dict(col=lch(72, 12, 105), tip=lch(78, 10, 105), rays='none', rim='none', alpha=(204, 182))
    return cr.render(fins)


# ---------------------------------------------------------------- pearl cichlid 40x28
# photos (Geophagus brasiliensis): deep compressed oval with a steep forehead, golden olive-brown, rows of pearl-blue SPANGLES over
# the flank and cheek, one bold dark BLOTCH mid-side, a dark bar through the eye, spiny dorsal + pointed soft rear, crimson-washed
# dorsal and tail with blue spangle rows, pelvics with a pale lead edge.  refs: pf german blue ram (spangles + blotch on a cichlid),
# bw eartheater (same genus group, deep body).  colour: olive-gold L62 C30 h82, spangles L76 C28 h215, blotch L18, fins crimson L50 C38 h28.
def pearl_cichlid(f):
    W, H = 40, 28
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=16, m=0.54, ped=0.34, snout=0.34, top_k=0.58, a_tail=1.6, a_head=1.5, bot_tail=1.6, bot_head=1.8, yc=14)
    R = {'body': ramp(62, 30, 82), 'back': ramp(50, 26, 78, Ls=[50, 43, 36, 29, 21, 10]), 'spang': ramp(78, 28, 215),
         'dark': ramp(20, 6, 70, Ls=[20, 16, 13, 10, 7, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 and x > at(cr, 0.06))
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.86), 0.24, 0.76, dx=3, dy=2, shape=((0, 0),)), 0, name='spang')
    x = at(cr, 0.5); P.mark(blob(x - 1, ypos(cr, x, 0.42), 3, 3), 0, name='dark')
    xe = at(cr, 0.88); P.mark([(xe, ypos(cr, xe, v)) for v in (0.12, 0.22, 0.56, 0.66)], 0, name='dark')     # bar through the eye
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(70, 36, 70))
    crim, ctip, sp = lch(50, 38, 28), lch(58, 32, 32), lch(78, 26, 215)
    fins = [fp.tail(cr, 7, 6, 'truncate', bend=BEND[f] * 0.6),
            fp.spiny(cr, 0.4, 0.74, 4, every=2, valley=0.6, lean=0.3),
            rear_fin(cr, 0.12, 0.42, 6, up=True, reach=6, flut=FL[f]),
            rear_fin(cr, 0.12, 0.34, 5, up=False, reach=5, flut=-FL[f]),
            fp.blade(cr, 0.58, 5, width=2, angle=52, flut=FL[f])]
    fins[0]['fx'] = dict(col=crim, tip=ctip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(220, 196), spots=(sp, 2, 2, 1))
    for i in (1, 2): fins[i]['fx'] = dict(col=crim, tip=ctip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(222, 198), spots=(sp, 2, 2, 1))
    fins[3]['fx'] = dict(col=lch(54, 30, 60), tip=lch(60, 26, 64), rays='none', rim='none', alpha=(216, 194), spots=(sp, 2, 2, 1))
    fins[4]['fx'] = dict(col=lch(54, 28, 50), tip=lch(60, 24, 54), rays='none', rim='none', alpha=(216, 196), lead=lch(84, 10, 215))
    return cr.render(fins)


# ---------------------------------------------------------------- pike cichlid 48x22
# photos (Crenicichla lepidota): long pike-shaped cichlid (L/D ~4.8), long head with a PROJECTING lower jaw, olive-grey back over a
# pearl flank, a dark STRIPE from the snout through the eye along the body, an amber-ringed black OCELLUS high behind the pectoral,
# a black spot on the upper tail base, a long LOW dorsal along the whole back, rounded tail.  refs: bw dwarf pike cichlid (same
# genus), ac burbot (long low fins).  colour: pearl-grey L72 C10 h100, stripe L28, ocellus ring amber L72 C48 h75.
def pike_cichlid(f):
    W, H = 48, 22
    cr = Creature(W, H)
    body(cr, W, H, L=40, depth=8, m=0.56, ped=0.38, snout=0.42, top_k=0.48, a_tail=1.4, a_head=1.0, bot_tail=1.4, bot_head=1.4, yc=11)
    R = {'body': ramp(74, 10, 100), 'back': ramp(58, 14, 105, Ls=[58, 50, 43, 35, 25, 11]), 'dark': ramp(28, 8, 100, Ls=[28, 23, 18, 14, 10, 6]),
         'ring': ramp(72, 48, 75)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.04))
    P.mark(line_fit(cr, at(cr, 0.08), cr.x1, 0.5), 0, name='dark')
    xo = at(cr, 0.72); yo = ypos(cr, xo, 0.3)
    P.mark([(xo - 1, yo), (xo + 1, yo), (xo, yo - 1), (xo, yo + 1)], 0, name='ring'); P.mark([(xo, yo)], 0, name='dark')
    xs = cr.x0 + 1; P.mark(blob(xs, ypos(cr, xs, 0.28), 2, 2), 0, name='dark')
    P.top_rim(1); P.belly((1,), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 3, lch(70, 40, 40))
    jx, jt = cr.x1, cr.prof[cr.x1]; cr.extra.append((jx + 1, jt[1] - 1, tuple(R['body'][3])))               # projecting lower jaw
    mem, tip = lch(68, 12, 100), lch(74, 10, 100)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.12, 0.76, 3.5, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.12, 0.32, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.76, 3, width=2, angle=60, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(210, 186), spots=(lch(40, 10, 100), 2, 2, 1))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(212, 188))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=lch(72, 18, 80), tip=lch(78, 14, 82), rays='none', rim='none', alpha=(204, 184))
    return cr.render(fins)


# ---------------------------------------------------------------- lake chubsucker 44x30
# photos (Erimyzon sucetta): stout oval sucker (L/D ~3), small mouth under the snout, olive-bronze back with dark-edged scales over a
# pale flank, a broad dusky LATERAL BAND (young fish) from the snout to the tail, a HIGH rounded dorsal, tangerine-tinted lower
# fins, slightly forked tail.  refs: ac omul (scaled back), pf zebra danio (one bold band).  colour: bronze L70 C22 h85, back L54,
# band L28, lower fins L70 C30 h60.
def lake_chubsucker(f):
    W, H = 44, 30
    cr = Creature(W, H)
    body(cr, W, H, L=33, depth=12, m=0.48, ped=0.32, snout=0.32, top_k=0.54, a_tail=1.6, a_head=1.6, bot_tail=1.6, bot_head=1.8, yc=15)
    R = {'body': ramp(72, 22, 85), 'back': ramp(54, 20, 95, Ls=[54, 46, 39, 31, 22, 10]), 'band': ramp(28, 8, 85, Ls=[28, 23, 18, 14, 10, 6])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.32 and x > at(cr, 0.04))
    P.mark(scale_pts(cr, at(cr, 0.08), at(cr, 0.8), 0.04, 0.3, dx=3, dy=2, shape=((0, 0),)), 2, name='back')
    for v in (0.46, 0.56): P.mark(line_fit(cr, cr.x0, at(cr, 0.94), v), 0, name='band')
    P.top_rim(1); P.belly((2, 1), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(84, 18, 85))
    clr, ctip, tang = lch(72, 16, 90), lch(78, 12, 92), lch(70, 30, 60)
    fins = [fp.tail(cr, 7, 6, 'forked', bend=BEND[f] * 0.7, fork=0.3),
            fp.edge(cr, 0.44, 0.62, 8, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.3, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.44, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.78, 4, width=2, angle=58, flut=-FL[f])]
    for i in (0, 1): fins[i]['fx'] = dict(col=clr, tip=ctip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(208, 184))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=tang, tip=lch(76, 26, 64), rays='sparse', every=2, ray_dl=8, rim='none', alpha=(216, 194))
    return cr.render(fins)


SPECIES = {
    'cs_swamp_darter_swim_32x20_4f.png': (swamp_darter, 32, 20, 1),
    'cs_florida_flagfish_swim_36x28_4f.png': (florida_flagfish, 36, 28, 1),
    'cs_sailfin_molly_swim_40x32_4f.png': (sailfin_molly, 40, 32, 1),
    'cs_pearl_cichlid_swim_40x28_4f.png': (pearl_cichlid, 40, 28, 1),
    'cs_pike_cichlid_swim_48x22_4f.png': (pike_cichlid, 48, 22, 1),
    'cs_lake_chubsucker_swim_44x30_4f.png': (lake_chubsucker, 44, 30, 1),
}
