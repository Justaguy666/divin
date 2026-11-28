"""Remake v3, clear spring batch 3 (small killifish, characin, livebearer, darter): spotted pyrrhulina, seminole killifish,
florida flagfish, sailfin molly, swamp darter.  Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern,
fins from photos (Wikimedia Commons / iNaturalist, 25 Nov 2026); pf / bw / ac refs only for how to render.  Sizes kept (moderate).
usage: python remake_v3_cs3.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_b1 import fin_px
from remake_cs2 import long_upper_lobe


def rows(cr, u0, u1, vs, step=2, gap=0, seed=1):
    """horizontal rows of marks (molly scale spots, flagfish lines): one pixel every `step` px along each row v, phase shifted
    per row; gap > 0 leaves a hole every `gap` px so a line reads as dots joined into a line, not a ruler"""
    pts = []
    for k, v in enumerate(vs):
        for i, x in enumerate(range(at(cr, u0) + (k % step), at(cr, u1) + 1, step)):
            if gap and (i + seed + k) % gap == 0: continue
            pts.append((x, ypos(cr, x, v)))
    return pts


def fin_mid(fin, k=0.5):
    """a pixel in the middle of a fin (row at the fin's mid height, k along that row)"""
    dp = fin['px']; ys = sorted({y for x, y in dp}); ym = ys[len(ys) // 2]
    row = sorted(x for x, y in dp if y == ym); return row[int(len(row) * k)], ym


# ------------------------------------------------------------------------------------------------ spotted pyrrhulina 38x26
# photos (Pyrrhulina australis, aquarium and wild): slim cylindrical surface fish, L/D ~4.8, pointed head; salmon-tan flank with a
# pink cast under an olive-tan back, a DARK STRIPE from the snout tip through the eye to the gill edge, two loose rows of rust-red
# dots along the flank, a pale belly.  fins: small dorsal behind mid-body with a BLACK SPOT and a pale tip, the UPPER tail lobe
# longer than the lower, tangerine anal and pelvics, clear pectorals.  render refs: pf neon tetra (slim body, one head stripe),
# bw dwarf pike cichlid (rows of dots on a long body).
def spotted_pyrrhulina(f):
    W, H = 38, 26
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=7, m=0.52, ped=0.32, snout=0.3, top_k=0.5, a_tail=1.4, a_head=1.5, bot_tail=1.4, bot_head=1.6, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42, tail_steps=0)
    back, flank, belly = (60, 22, 66), (72, 24, 54), (78, 16, 60)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.14, 0.74, 0.36, 0.66, 4, 4, seed=2), mat=(56, 44, 36))                         # rust dots, two loose rows
    xe = at(cr, 0.9); ye = cr.prof[xe][0] + 2; xg = at(cr, 0.8)                                    # snout - eye - gill stripe
    V.mark([(x, ye + (1 if x < xe - 2 else 0)) for x in range(xg, cr.x1 + 1)], fixed=C(34, 12, 50))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 2, C(70, 22, 70))
    b = BEND[f]; tang, ttip = C(66, 40, 48), C(72, 34, 52)
    tail = long_upper_lobe(fp.tail(cr, 6, 5, 'forked', bend=b * 0.7, fork=0.45), 2)
    fins = [tail,
            fp.edge(cr, 0.4, 0.52, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.34, 3.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.54, 3, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.8, 3, width=2, angle=62, flut=-FL[f])]
    fins[0]['fx'] = dict(col=C(74, 18, 58), tip=C(78, 14, 62), rays='lines', every=2, ray_dl=8, rim='none', alpha=(206, 180))
    fins[1]['fx'] = dict(col=C(74, 20, 60), tip=C(86, 8, 80), tip_from=0.7, rays='none', rim='none', alpha=(214, 192))
    for i in (2, 3): fins[i]['fx'] = dict(col=tang, tip=ttip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(218, 196))
    fins[4]['fx'] = dict(col=C(82, 8, 70), tip=C(86, 6, 70), rays='none', rim='none', alpha=(170, 154))
    im = cr.render(paired(cr, fins, f))
    xm, ym = fin_mid(fins[1])                                                                       # black spot on the dorsal
    fin_px(im, [(xm, ym), (xm - 1, ym), (xm, ym + 1)], C(18, 4, 50))
    return im


# ------------------------------------------------------------------------------------------------ seminole killifish 40x26
# photos (Fundulus seminolis; FMIB plate, JG live, roadside fish): the biggest killifish, long (L/D ~4.5), a broad FLAT head with
# an upturned mouth; olive-gold back with dark-edged scales, silvery-gold flank with rows of fine dark DOTS (dense on the rear
# half, sparse forward), a blue-green sheen on the gill cover, pale yellow belly.  fins: dorsal and anal set far back, opposite
# each other, rounded; a broad square-rounded tail with a dusky edge; pale yellow fins with fine rays.  render refs: ac omul /
# lenok (long silvery body, dark dots that keep the volume), pf boesemani rainbow (fins set back).
def seminole_killifish(f):
    W, H = 40, 26
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=9, m=0.58, ped=0.34, snout=0.36, top_k=0.46, a_tail=1.6, a_head=1.0, bot_tail=1.6, bot_head=1.7,
         head_drop=-0.3, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42, tail_steps=0)
    back, flank, belly = (62, 24, 96), (74, 24, 92), (80, 18, 94)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.72 else flank))
    V.mark(dots(cr, 0.12, 0.84, 0.0, 0.26, 3, 2), dk=-1)                                             # dark-edged back scales
    V.mark(rows(cr, 0.06, 0.46, (0.38, 0.56), step=3, seed=1), dk=-4)                                # rear dots, denser
    V.mark(rows(cr, 0.46, 0.7, (0.47,), step=5, seed=2), dk=-3)                                      # forward, sparse
    xc = at(cr, 0.8); V.mark([(xc, ypos(cr, xc, 0.52)), (xc, ypos(cr, xc, 0.64))], mat=(72, 12, 190))   # blue-green gill sheen
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 2, C(70, 28, 90))
    b = BEND[f]; mem, tip = C(80, 22, 92), C(84, 18, 94)
    fins = [fp.tail(cr, 6, 4.5, 'truncate', bend=b * 0.7),
            fp.edge(cr, 0.2, 0.34, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.34, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.48, 3, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.76, 3, width=2, angle=60, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='dark', rim_dl=10, alpha=(212, 188))
    for i in (1, 2): fins[i]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(212, 190))
    for i in (3, 4): fins[i]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(196, 178))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ florida flagfish 36x28
# photos (Jordanella floridae, male): deep, compressed, square-ish killifish (L/D ~2.2) with a deep peduncle and a small upturned
# mouth; olive back mottled darker, an olive-gold flank crossed by alternating rows of RED-ORANGE dots and pearly turquoise
# spangles that join into lines (the "flag"), one dark BLOTCH at mid-side under the dorsal front, a yellowish throat.  fins: a
# long rounded dorsal and a rounded anal, both olive with rows of red dots (no dorsal spot: that is the female), a rounded tail
# with red dots.  render refs: bw eartheater (deep body, belly rows darkening), pf boesemani rainbow (lines across a deep body).
def florida_flagfish(f):
    W, H = 36, 28
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=13, m=0.5, ped=0.44, snout=0.26, top_k=0.52, a_tail=1.7, a_head=1.7, bot_tail=1.7, bot_head=1.8,
         head_drop=-0.3, yc=14)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, throat = (58, 22, 108), (68, 24, 100), (72, 30, 86)
    V.fill(lambda x, y, u, v: throat if (u > 0.78 and v > 0.6) else (back if v < 0.26 else flank))
    for u in (0.22, 0.42, 0.62):                                                                    # darker mottling on the back
        x = at(cr, u); V.mark([(x, ypos(cr, x, 0.08)), (x + 1, ypos(cr, x + 1, 0.12)), (x, ypos(cr, x, 0.18))], dk=-2)
    V.mark(rows(cr, 0.08, 0.74, (0.4, 0.62), step=2, seed=3), mat=(74, 14, 176))                     # pearl spangles
    V.mark(rows(cr, 0.09, 0.76, (0.51, 0.73), step=1, gap=5, seed=1), mat=(58, 44, 36))             # red flag lines
    x = at(cr, 0.56); y = ypos(cr, x, 0.32)                                                         # mid-side blotch
    V.mark([(x, y), (x + 1, y), (x - 1, y), (x, y + 1), (x + 1, y + 1)], fixed=C(22, 8, 100))
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(62, 40, 60))
    b = BEND[f]; olive, otip, red = C(68, 22, 100), C(74, 20, 96), C(54, 46, 34)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.16, 0.6, 5.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.4, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.54, 3, width=2, angle=48, flut=FL[f])]
    fins[0]['fx'] = dict(col=olive, tip=otip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 190), spots=(red, 2, 2, 1))
    fins[1]['fx'] = dict(col=olive, tip=otip, rays='none', rim='none', alpha=(218, 196), spots=(red, 2, 2, 1))
    fins[2]['fx'] = dict(col=C(66, 32, 70), tip=C(72, 28, 74), rays='none', rim='none', alpha=(220, 198), spots=(red, 2, 2, 1))
    fins[3]['fx'] = dict(col=C(68, 30, 70), tip=C(74, 26, 74), rays='none', rim='none', alpha=(210, 188))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ sailfin molly 40x32
# photos (Poecilia latipinna, wild males; Florida, Texas): a pale gold-silver livebearer with an olive back, a small head with an
# upturned mouth and a yellow-orange throat; every scale carries a dark dot, so the flank shows 4-5 straight ROWS of dots.  fins:
# the male's huge SAIL dorsal from just behind the head to the peduncle, grey-blue with rows of dark spots and an amber margin;
# a big rounded tail, cobalt blue with dark dots and an amber wash at its upper base; a short pointed gonopodium, small pelvics.
# render refs: pf dwarf gourami (rows of marks on a compact body), bw festivum (a big fin carrying the pattern).
def sailfin_molly(f):
    W, H = 40, 32
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=10, m=0.46, ped=0.5, snout=0.28, top_k=0.5, a_tail=1.3, a_head=1.3, bot_tail=1.3, bot_head=1.6,
         head_drop=-0.3, yc=20)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, throat, belly = (62, 18, 94), (76, 16, 88), (74, 36, 76), (80, 12, 90)
    V.fill(lambda x, y, u, v: throat if (u > 0.8 and v > 0.5) else (back if v < 0.24 else (belly if v > 0.76 else flank)))
    V.mark(rows(cr, 0.06, 0.8, (0.34, 0.52, 0.7), step=3, seed=1), dk=-3)                            # rows of scale dots
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(74, 30, 80))
    b = BEND[f]; amber = C(74, 46, 72)
    fins = [fp.tail(cr, 7, 7, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.2, 0.68, 11, 'rounded', lean=0.25, flut=FL[f]),
            fp.edge(cr, 0.36, 0.44, 3, 'triangle', up=False, lean=0.6, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.58, 3, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.78, 3, width=2, angle=62, flut=-FL[f])]
    fins[0]['fx'] = dict(col=C(62, 26, 252), tip=C(68, 26, 246), rays='lines', every=2, ray_dl=6, rim='none', alpha=(218, 198),
                         spots=(C(32, 12, 250), 2, 2, 1))
    fins[1]['fx'] = dict(col=C(64, 10, 228), tip=C(70, 10, 222), rays='none', rim=amber, alpha=(218, 198),
                         spots=(C(32, 8, 232), 2, 2, 1))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=C(78, 12, 92), tip=C(82, 10, 92), rays='none', rim='none', alpha=(196, 178))
    im = cr.render(paired(cr, fins, f))
    t, _ = cr.prof[cr.x0]                                                                           # amber wash at the upper tail base
    fin_px(im, [(cr.x0 - 1, t - 1), (cr.x0 - 2, t - 1), (cr.x0 - 1, t - 2)], C(70, 44, 74))
    return im


# ------------------------------------------------------------------------------------------------ swamp darter 32x20
# photos (Etheostoma fusiforme; Manokin River, NJ museum plate): tiny slender darter, L/D ~5.8; straw-olive body finely speckled
# and vermiculated brown on the back, a row of 8-9 small dark BLOTCHES along the side, a dark bar from the snout to the eye and a
# TEARDROP under it, three small dark spots in a row at the tail base, a pale belly.  fins: a low spiny dorsal and a taller soft
# dorsal, both with rows of dark dots; a rounded tail with dark BANDS across the rays; big fan pectorals it perches on, speckled;
# pale anal and pelvics.  render refs: ac stone sculpin (fan pectoral over the flank, speckles), pf panda cory (small blotched fish).
def swamp_darter(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=6, m=0.56, ped=0.38, snout=0.36, top_k=0.48, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.5, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (62, 20, 78), (72, 20, 80), (80, 10, 86)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.7 else flank))
    V.mark(dots(cr, 0.08, 0.82, 0.0, 0.3, 3, 2, seed=4), dk=-3)                                      # speckled back
    for u in (0.12, 0.2, 0.28, 0.36, 0.44, 0.52, 0.6, 0.68):                                         # side blotches
        x = at(cr, u); y = ypos(cr, x, 0.46); V.mark([(x, y), (x + 1, y)], dk=-5)
    xe = at(cr, 0.9); ye = cr.prof[xe][0] + 2
    V.mark([(x, ye) for x in range(xe + 1, cr.x1 + 1)], dk=-5)                                       # snout bar
    V.mark([(xe, ye + 2), (xe, ye + 3)], dk=-5)                                                      # teardrop
    xs = cr.x0 + 1; V.mark([(xs, ypos(cr, xs, v)) for v in (0.2, 0.5, 0.8)], dk=-5)                  # tail-base spots
    V.apply(); finish(cr)
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 6, 4, C(78, 16, 82), rim=None, a=200, flap=FL[f])
    set_eye(cr, 0.9, 2, C(70, 18, 70))
    b = BEND[f]; mem, tip, dk = C(78, 14, 80), C(82, 12, 82), C(38, 12, 70)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.5, 0.68, 3, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.24, 0.46, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.22, 0.36, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=6, rim='none', alpha=(210, 188), bands=(dk, 2))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(206, 186), spots=(dk, 2, 2, 1))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=6, rim='none', alpha=(208, 188), spots=(dk, 2, 2, 1))
    fins[3]['fx'] = dict(col=C(82, 8, 86), tip=C(86, 6, 86), rays='none', rim='none', alpha=(190, 172))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


NEW_SPECIES = ()
SPECIES = {
    'cs_spotted_pyrrhulina_swim_38x26_4f.png': (spotted_pyrrhulina, 38, 26, 1),
    'cs_seminole_killifish_swim_40x26_4f.png': (seminole_killifish, 40, 26, 1),
    'cs_florida_flagfish_swim_36x28_4f.png': (florida_flagfish, 36, 28, 1),
    'cs_sailfin_molly_swim_40x32_4f.png': (sailfin_molly, 40, 32, 1),
    'cs_swamp_darter_swim_32x20_4f.png': (swamp_darter, 32, 20, 1),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
