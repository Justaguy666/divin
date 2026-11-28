"""Remake v2, batch 3 (marsh swamp): european bitterling, european eel, grass pickerel, mandarin fish, medaka, ninespine
stickleback. Design card per species (photos + anatomy + refs).  ms water band: L33 C26 h129.  Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import pectoral_over
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b2 import blotches


def eye_at(cr, u, dy, ring):
    x = at(cr, u); cr.eye = (x, cr.prof[x][0] + dy, ring)


# ---------------------------------------------------------------- european bitterling 36x24
# photo: small deep-ish carp, bright silver with a blue-green iridescent stripe from mid-body to the tail; breeding males with
# reddish-pink dorsal / anal fins and throat.  refs: bw diamond tetra (silver body + a few bright pixels), pf congo / neon (one
# clean coloured stripe on a silver body).  colour: silver L80 C8, stripe teal L62 C24 h200 (the focal point), +47 over the swamp.
# fins: dorsal and anal rose-red (vivid, dense), others clear with regular rays; small forked tail.
def european_bitterling(f):
    W, H = 36, 24
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=10, m=0.46, ped=0.34, snout=0.28, top_k=0.55, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7, yc=12)
    R = {'body': ramp(80, 8, 85), 'teal': ramp(62, 24, 200), 'rose': ramp(74, 18, 20)}
    P = Paint(cr, R)
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.72), 0.2, 0.6, dx=4, dy=3, shape=((1, 0), (0, 1))), 1)
    stripe = line_fit(cr, at(cr, 0.03), at(cr, 0.58), 0.48)
    P.mark(stripe, 0, name='teal'); P.mark([(x, y + 1) for x, y in stripe[:len(stripe) // 2]], 0, name='teal')
    P.region('rose', lambda x, y, v: v > 0.62 and x >= at(cr, 0.72))         # breeding throat
    P.mark(gill_arc(cr, 0.8), 1)
    P.top_rim(1); P.belly((3, 2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 3, hx('d84a40'))
    fins = [fp.tail(cr, 6, 5, 'forked', bend=BEND[f] * 0.8, fork=0.5),
            fp.edge(cr, 0.34, 0.58, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 4, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=55, flut=FL[f])]
    clear, rose = (lch(76, 8, 90), lch(82, 6, 90)), (lch(58, 40, 22), lch(64, 34, 26))
    fins[0]['fx'] = dict(col=clear[0], tip=clear[1], rays='lines', every=2, ray_dl=10, rim='none', alpha=(188, 162))
    fins[1]['fx'] = dict(col=rose[0], tip=rose[1], rays='lines', every=2, ray_dl=10, rim='dark', rim_dl=14, alpha=(212, 190))
    fins[2]['fx'] = dict(col=rose[0], tip=rose[1], rays='lines', every=2, ray_dl=10, rim='dark', rim_dl=14, alpha=(212, 190))
    fins[3]['fx'] = dict(col=clear[0], tip=clear[1], rays='none', rim='none', alpha=(196, 170))
    return cr.render(fins)


# ---------------------------------------------------------------- european eel 66x18
# photo / anatomy: long round body, lower jaw a little longer, small eye; small rounded pectoral fins behind the head, NO pelvic
# fins; the dorsal starts far back (about a third of the length behind the head) and runs round the tail into the anal fin -
# one continuous fin with fine rays.  Yellow-eel colours: dark olive-brown back, yellowish belly.  refs: ac burbot (long fins
# merging into the tail), bw knifefish (long body, ribbon fin).  colour: olive-brown L50 C20 h88 / belly L72 C30 h90 (crisp region).
def european_eel(f):
    W, H = 66, 18
    cr = Creature(W, H)
    body(cr, W, H, L=60, depth=6, m=0.7, ped=0.3, snout=0.55, top_k=0.5, a_tail=1.0, a_head=2.4, bot_tail=1.0, bot_head=2.2, yc=9,
         arch=1.0, arch_waves=2.0, head_drop=0.3)
    R = {'body': ramp(50, 20, 88, hue_drift=-6), 'belly': ramp(72, 30, 90, hue_drift=-8)}
    P = Paint(cr, R)
    P.region('belly', lambda x, y, v: v > 0.64 or (v > 0.52 and (x + y) % 2 == 0))
    P.top_rim(1); P.belly((2, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.95, 2, hx('d8c870'))
    mem, tip = lch(62, 18, 88), lch(68, 16, 90)
    fins = [fp.tail(cr, 4, 3.5, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.0, 0.62, 2.5, 'square', lean=0.2, flut=FL[f]),
            fp.edge(cr, 0.0, 0.54, 2.5, 'square', up=False, lean=0.2, flut=-FL[f]),
            fp.blade(cr, 0.88, 3, width=2, angle=60, flut=FL[f])]
    for fn in fins[:3]: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='dark', rim_dl=8, alpha=(206, 184))
    fins[3]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(210, 188))
    return cr.render(fins)


# ---------------------------------------------------------------- grass pickerel 52x22
# photo: slim pike (L/D ~6), duck-bill snout, olive-gold body with dark wavy vertical bars (vermiculation), a dark tear-drop bar
# under the eye, dorsal and anal set far back opposite each other, forked tail, amber fins.  refs: ac taimen / lenok (long slim
# body), ac burbot (dark irregular pattern), bw dwarf pike cichlid (pike shape, long body).  colour: olive-gold L64 C30 h95.
def grass_pickerel(f):
    W, H = 52, 22
    cr = Creature(W, H)
    body(cr, W, H, L=44, depth=7, m=0.38, ped=0.42, snout=0.3, top_k=0.48, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.4, yc=11)
    R = {'body': ramp(64, 30, 95, hue_drift=-8)}
    P = Paint(cr, R)
    rnd = random.Random(303)
    x = at(cr, 0.06)
    while x < at(cr, 0.82):                                                     # wavy dark bars
        t, b = cr.prof[x]
        pts = []
        for y in range(t + 1, b - 1):
            pts.append((x + (1 if (y + x) % 4 in (0, 1) else 0), y))
        P.mark([p for p in pts if rnd.random() > 0.1], 3)
        x += rnd.choice((3, 3, 4))
    xe = at(cr, 0.9); t, b = cr.prof[xe]
    P.mark([(xe, y) for y in range(t + 3, b)], 4)                              # tear-drop bar under the eye
    P.top_rim(1); P.belly((2, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.9, 2, hx('d8b040'))
    amber = (lch(56, 34, 64), lch(62, 30, 68))
    fins = [fp.tail(cr, 6, 5, 'forked', bend=BEND[f] * 0.8, fork=0.45),
            fp.edge(cr, 0.12, 0.26, 4.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.12, 0.26, 4, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=55, flut=FL[f]),
            fp.blade(cr, 0.8, 3, width=2, angle=60, flut=-FL[f])]
    for fn in fins: fn['fx'] = dict(col=amber[0], tip=amber[1], rays='lines', every=2, ray_dl=11, rim='none', alpha=(208, 184))
    return cr.render(fins)


# ---------------------------------------------------------------- mandarin fish 54x34
# photos (Commons: aquarium fish, mounted specimen, fish resting on the floor): longer than a perch (L/D ~2.9), pointed head with a
# very big mouth and a jutting lower jaw; pale ivory-grey body with a yellow-green tint, many dark brown spots of different sizes
# and a big dark blotch under the dorsal; a bold dark stripe from the snout through the eye up to the dorsal base; tail, soft
# dorsal and anal densely dotted (almost barred), pectorals pale and clear; tall spiny dorsal.
# refs: ac burbot / lenok (dark spots on a pale body), pf ram (spiny dorsal), bw eartheater (dotted fins), pike cichlid (eye stripe).
# colour: ivory-olive L72 C16 h100 (+39 over the swamp), spots a dark brown ramp L32.
def mandarin_fish(f):
    W, H = 54, 34
    cr = Creature(W, H)
    body(cr, W, H, L=44, depth=15, m=0.5, ped=0.32, snout=0.3, top_k=0.6, a_tail=1.4, a_head=1.25, bot_tail=1.5, bot_head=2.2,
         head_drop=0.8, yc=17)
    R = {'body': ramp(72, 22, 96, hue_drift=-12), 'spot': ramp(34, 16, 70, Ls=[34, 28, 22, 16, 11, 7])}
    P = Paint(cr, R)
    rnd = random.Random(304)
    spots = []
    for (cx, cy, w, h) in [(0.12, 0.42, 2, 2), (0.2, 0.3, 3, 2), (0.22, 0.62, 2, 2), (0.3, 0.45, 3, 3), (0.36, 0.22, 2, 2),
                           (0.38, 0.68, 3, 2), (0.46, 0.5, 2, 2), (0.66, 0.6, 3, 2), (0.7, 0.3, 2, 2), (0.76, 0.66, 2, 2),
                           (0.28, 0.8, 2, 1), (0.5, 0.78, 2, 1), (0.16, 0.18, 2, 1)]:
        x0 = at(cr, cx); y0 = ypos(cr, x0, cy)
        spots += [(x0 + dx, y0 + dy) for dx in range(w) for dy in range(h) if not (w > 2 and h > 2 and dx in (0, w - 1) and dy in (0, h - 1))]
    xb = at(cr, 0.52)                                                            # big blotch under the dorsal
    for dx in range(-2, 4):
        t, b = cr.prof[xb + dx]
        for y in range(t + 2, t + 2 + (6 if -1 <= dx <= 2 else 4)): spots.append((xb + dx, y))
    P.mark(spots, 0, name='spot')
    xs = at(cr, 0.99); xd = at(cr, 0.72)                                        # snout -> eye -> dorsal stripe, 2 px
    stripe = []
    for k in range(0, xs - xd + 1):
        x = xs - k; y = ypos(cr, x, 0.46) - int(round(k * 0.42))
        stripe += [(x, y), (x, y + 1)]
    P.mark([p for p in stripe if p in P.m and cr.prof[p[0]][0] < p[1]], 0, name='spot')
    P.mark(gill_arc(cr, 0.82), 1)
    P.top_rim(1); P.belly((3, 2, 1, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.9, 4, hx('d8c050'))
    fins = [fp.tail(cr, 8, 7, 'rounded', bend=BEND[f] * 0.7),
            fp.spiny(cr, 0.44, 0.82, 6.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.2, 0.44, 7, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.38, 6, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.68, 5, width=3, angle=40, flut=FL[f])]
    mem, tip, dot = lch(70, 18, 96), lch(76, 14, 96), lch(34, 16, 70)
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=16, rim='dark', rim_dl=10, alpha=(210, 186), spots=(dot, 4, 3, 2))
    for i in (0, 2, 3): fins[i]['fx'] = dict(col=mem, tip=tip, rays='none', rim='dark', rim_dl=8, alpha=(208, 186), spots=(dot, 2, 2, 1))
    fins[4]['fx'] = dict(col=lch(78, 10, 96), tip=lch(82, 8, 96), rays='none', rim='none', alpha=(196, 172))
    px_ = at(cr, 0.76)
    pectoral_over(cr, px_, ypos(cr, px_, 0.6), 5, 2, lch(80, 10, 96), rim=lch(70, 12, 96), a=150, flap=FL[f])
    return cr.render(fins)


# ---------------------------------------------------------------- medaka 32x22
# photo: tiny slim rice fish (L/D ~4.5), flat back, up-turned mouth, BIG eye, pale straw-silver translucent body with a thin dark
# midline, dorsal fin small and far back, anal fin long-based and large, truncate tail.  refs: pf neon / danio (slim body, one
# fine line), bw diamond tetra (pale body).  colour: pale straw L80 C14 h90 (+47).  fins: pale, nearly clear.
def medaka(f):
    W, H = 32, 22
    cr = Creature(W, H)
    body(cr, W, H, L=24, depth=6, m=0.5, ped=0.45, snout=0.38, top_k=0.4, a_tail=1.2, a_head=1.6, bot_tail=1.4, bot_head=2.0,
         head_drop=-0.6, yc=11)
    R = {'body': ramp(80, 14, 90, hue_drift=-8)}
    P = Paint(cr, R)
    P.mark(line_fit(cr, at(cr, 0.04), at(cr, 0.78), 0.5), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.26)
    P.apply(); cr.ol_cols = outlines(R)
    x = at(cr, 0.86); cr.eye = (x, cr.prof[x][0] + 2, hx('c8b878'))
    pale = (lch(80, 10, 90), lch(86, 8, 90))
    fins = [fp.tail(cr, 5, 4.5, 'truncate', bend=BEND[f] * 0.8),
            fp.edge(cr, 0.14, 0.26, 3, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.1, 0.48, 3.5, 'low', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.58, 3, width=2, angle=55, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=pale[0], tip=pale[1], rays='sparse', every=2, ray_dl=10, rim='none', alpha=(180, 154))
    im = cr.render(fins)
    ex, ey, _ = cr.eye                                                          # medaka's big eye: 2 px dark core
    px = im.load(); px[ex - 1, ey] = EYE_K + (255,)
    return im


# ---------------------------------------------------------------- ninespine stickleback 34x20
# photo / anatomy: slim (L/D ~5), very thin peduncle, 7-12 short free dorsal spines each with a tiny membrane, soft dorsal and anal
# opposite each other, a pelvic spine, olive-brown back with dark irregular bars / blotches, silvery belly, rounded-truncate tail.
# refs: ac spirlin (small slim fish, clean fins), ac burbot (irregular dark marks), pf ram (spine points).  colour: olive L66 C24 h100.
def ninespine_stickleback(f):
    W, H = 34, 20
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=6, m=0.55, ped=0.2, snout=0.32, top_k=0.5, a_tail=1.6, a_head=1.6, bot_tail=1.6, bot_head=1.8, yc=10)
    R = {'body': ramp(66, 24, 100, hue_drift=-8)}
    P = Paint(cr, R)
    rnd = random.Random(306)
    P.mark(blotches(cr, rnd, 6, 0.12, 0.78, 0.1, 0.5, sizes=((1, 2), (2, 2), (1, 3))), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.3)
    P.apply(); cr.ol_cols = outlines(R)
    eye_at(cr, 0.88, 2, hx('d0b050'))
    spine, mem = lch(46, 14, 100), lch(70, 10, 100)
    fins = [fp.tail(cr, 5, 4, 'truncate', bend=BEND[f] * 0.8)]
    xs0 = at(cr, 0.8)
    for k in range(9):                                                          # nine FREE spines, 2 px apart, each 1 px wide
        x = xs0 - 2 * k; t = cr.prof[x][0]
        h = 3 if 1 <= k <= 6 else 2
        sp = {(x - (1 if j >= 2 else 0), t - 1 - j): 1.0 for j in range(h)}
        fins.append(dict(px=sp, col=(0, 0, 0), spine=set(sp)))
    fins += [fp.edge(cr, 0.12, 0.24, 3, 'rounded', lean=0.5, flut=FL[f]),
             fp.edge(cr, 0.14, 0.3, 3, 'rounded', up=False, lean=0.5, flut=-FL[f]),
             fp.blade(cr, 0.56, 3, width=1, angle=40)]
    fins[0]['fx'] = dict(col=mem, tip=lch(76, 8, 100), rays='lines', every=2, ray_dl=12, rim='none', alpha=(196, 170))
    for fn in fins[1:10]: fn['fx'] = dict(col=lch(62, 12, 100), tip=lch(62, 12, 100), rays='none', rim='none', alpha=(150, 150))
    for fn in fins[10:12]: fn['fx'] = dict(col=mem, tip=lch(76, 8, 100), rays='sparse', every=2, ray_dl=12, rim='none', alpha=(192, 168))
    fins[12]['fx'] = dict(col=spine, tip=spine, rays='none', rim='none', alpha=(224, 210))
    im = cr.render(fins)
    for fn in fins[1:10]: fin_px(im, sorted(fn['spine']), spine)                 # the spines themselves solid and dark
    px = im.load()
    for fn in fins[1:10]:
        for q in fn['spine']:
            if px[q][3]: px[q] = spine + (240,)
    return im


SPECIES = {
    'ms_european_bitterling_swim_36x24_4f.png': (european_bitterling, 36, 24, 1),
    'ms_european_eel_swim_66x18_4f.png': (european_eel, 66, 18, 1),
    'ms_grass_pickerel_swim_52x22_4f.png': (grass_pickerel, 52, 22, 1),
    'ms_mandarin_fish_swim_54x34_4f.png': (mandarin_fish, 54, 34, 1),
    'ms_medaka_swim_32x22_4f.png': (medaka, 32, 22, 1),
    'ms_ninespine_stickleback_swim_34x20_4f.png': (ninespine_stickleback, 34, 20, 1),
}
