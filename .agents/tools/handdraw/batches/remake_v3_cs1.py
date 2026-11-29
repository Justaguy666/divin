"""Remake v3, clear spring batch 1 (pilot approved 25 Nov 2026): redbreast sunfish 40x30, pike cichlid 48x22, pintado 64x22.
Rendering: volume.py.  Shape, pattern, fins and barbels from photos of each species; pf / bw / ac refs only for HOW to render.
Sizes moderate (Khoi): redbreast 44x32 -> 40x30, pintado 86x28 -> 64x22 (new sizes = new file names and scenes at install).
usage: python remake_v3_cs1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from remake_v3_fs4 import mixed_edge
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL


# ------------------------------------------------------------------------------------------------ redbreast sunfish 40x30
# photos (Lepomis auritus; Raver plate, Denton plate, Robertson / Baker field photos): deep oval sunfish, body L/D ~2.0,
# olive-bronze back and upper flank (greenish gold in the water), rows of small rust-orange spots, a bright orange-red breast
# and belly, the LONG narrow black ear flap (no pale rim), two short turquoise streaks on the cheek, red-orange iris.
# fins: spiny dorsal (10 short spines) joined to a taller ROUNDED soft dorsal (olive-amber), slightly forked caudal (olive /
# orange with darker rays), rounded orange anal, orange-red pelvics.  render refs (how, not shape): pf German blue ram and
# bw eartheater - lit upper flank, belly 4-5 rows darkening, orange belly darker than the flank; fins lighter than the water.
def redbreast_sunfish(f):
    W, H = 40, 30
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=15, m=0.5, ped=0.3, snout=0.28, top_k=0.56, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.9, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    flank, back, orange = (62, 28, 92), (61, 26, 100), (65, 58, 52)
    V.fill(lambda x, y, u, v: orange if mixed_edge(x, y, u, v, 0.6 - 0.12 * max(0.0, u - 0.4) + 0.42 * max(0.0, (0.46 - u) / 0.32)) else (back if v < 0.22 else flank))   # Khoi 28 Nov: the zone tapers out, no vertical cut
    V.mark(dots(cr, 0.12, 0.74, 0.2, 0.6, 3, 3, jit=0, seed=3), mat=(58, 46, 56))                  # rust spots in rows
    xe = at(cr, 0.79); ye = ypos(cr, xe, 0.4)                                                       # long black ear flap
    flap = [(xe - k, ye) for k in range(6)] + [(xe - k, ye + 1) for k in range(4)]
    V.mark(flap, fixed=C(14, 4, 250))
    xc = at(cr, 0.9); yc = ypos(cr, xc, 0.55)                                                      # turquoise cheek streaks
    V.mark([(xc, yc), (xc + 1, yc + 1), (xc + 2, yc + 2)], fixed=C(66, 26, 205))
    V.mark([(xc - 2, yc + 2), (xc - 1, yc + 3)], fixed=C(60, 24, 208))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(48, 52, 42))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 6.5, 'emarginate', bend=b * 0.8),
            fp.spiny(cr, 0.47, 0.74, 4.5, every=2, valley=0.62, lean=0.3, kind='low'),
            fp.edge(cr, 0.2, 0.48, 6, 'rounded', lean=0.75, flut=FL[f]),
            fp.edge(cr, 0.18, 0.4, 5, 'rounded', up=False, lean=0.75, flut=-FL[f]),
            fp.blade(cr, 0.62, 5, width=3, angle=34, flut=FL[f])]
    fins[0]['fx'] = dict(col=C(64, 30, 74), tip=C(68, 34, 62), rays='lines', every=2, ray_dl=10, rim='dark', rim_dl=8, alpha=(212, 184))
    fins[1]['fx'] = dict(col=C(62, 26, 90), tip=C(66, 26, 86), rays='lines', every=2, ray_dl=16, rim='none', alpha=(218, 196))
    fins[2]['fx'] = dict(col=C(64, 34, 72), tip=C(68, 38, 62), rays='sparse', every=2, ray_dl=10, rim='dark', rim_dl=8, alpha=(212, 186))
    fins[3]['fx'] = dict(col=C(60, 46, 54), tip=C(66, 42, 56), rays='sparse', every=2, ray_dl=10, rim='none', alpha=(216, 192))
    fins[4]['fx'] = dict(col=C(56, 52, 46), tip=C(64, 46, 50), rays='none', rim='none', alpha=(228, 206))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ pike cichlid 48x22
# photos (Crenicichla lepidota; CHUCAO, Hmsmariano, Davesne): long pike-shaped cichlid, L/D ~4, long pointed head with the lower
# jaw projecting, olive-grey back over a pale grey flank sprinkled with rows of light pearl dots, a dark stripe from the snout
# through the eye to a black OCELLUS ringed gold above the pectoral, a faint dark midline band to the tail, a black spot at
# the upper tail base, a yellow patch on the chest, red iris.  fins: long low dorsal with dark edge, dusky with light spots
# (male), rounded dusky tail with light spots, short anal, small yellowish pelvics.  render refs: bw dwarf pike cichlid
# (light upper flank, rows below the midline darkening to the belly), pf zebra danio (marks that keep their value contrast).
def pike_cichlid(f):
    W, H = 48, 22
    cr = Creature(W, H)
    body(cr, W, H, L=39, depth=9, m=0.55, ped=0.42, snout=0.34, top_k=0.5, a_tail=1.3, a_head=1.1, bot_tail=1.4, bot_head=1.3, yc=11, x_head=W - 3)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45, tail_steps=0)
    grey, pale, yel = (64, 14, 100), (70, 10, 96), (76, 52, 88)
    V.fill(lambda x, y, u, v: yel if (0.58 < v < 0.8 and 0.66 < u < 0.75) else (pale if v > 0.55 else grey))
    V.mark(dots(cr, 0.1, 0.6, 0.25, 0.5, 3, 2, seed=5), dk=2, mat=(66, 6, 120))                   # pearl dots
    xs0 = at(cr, 0.74)                                                                              # snout-eye-ocellus stripe
    stripe = []
    for x in range(xs0, cr.x1 + 1):
        t, b = cr.prof[x]; yv = int(round(t + (b - t) * (0.42 + 0.06 * (x - xs0) / max(1, cr.x1 - xs0))))
        stripe += [(x, yv), (x, yv + 1)] if x < cr.x1 - 1 else [(x, yv)]
    V.mark(stripe, fixed=C(26, 8, 100))
    for x in range(at(cr, 0.06), at(cr, 0.66), 4):                                                 # faint midline band
        y = ypos(cr, x, 0.5); V.mark([(x, y), (x + 1, y), (x + 2, y)], dk=-4)
    xo = at(cr, 0.68); yo = ypos(cr, xo, 0.3)                                                      # gold-ringed ocellus
    V.mark([(xo - 1, yo), (xo + 1, yo), (xo, yo - 1), (xo, yo + 1)], fixed=C(72, 50, 80))
    V.mark([(xo, yo)], fixed=C(16, 4, 90))
    xs = cr.x0 + 1; ys = ypos(cr, xs, 0.25)                                                         # tail-base spot
    V.mark([(xs, ys), (xs + 1, ys)], fixed=C(22, 4, 90))
    V.apply(); finish(cr)
    set_eye(cr, 0.92, 3, C(44, 50, 32))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: t, b = cr.prof[cr.x1]; cr.extra.append((cr.x1 + 1, b - 1, C(40, 8, 96) + (255,)))              # projecting lower jaw
    b_ = BEND[f]; dusk, dtip, spot = C(58, 12, 100), C(63, 12, 100), (C(80, 10, 95), 3, 3, 1)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b_ * 0.6),
            fp.edge(cr, 0.1, 0.72, 3.5, 'low', lean=0.35, flut=FL[f]),
            fp.edge(cr, 0.1, 0.3, 3.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.66, 4, width=2, angle=46, flut=FL[f])]
    fins[0]['fx'] = dict(col=dusk, tip=dtip, rays='none', spots=spot, rim='dark', rim_dl=8, alpha=(212, 186))
    fins[1]['fx'] = dict(col=dusk, tip=dtip, rays='none', spots=spot, rim='dark', rim_dl=10, alpha=(214, 190))
    fins[2]['fx'] = dict(col=dusk, tip=dtip, rays='none', rim='dark', rim_dl=8, alpha=(208, 186))
    fins[3]['fx'] = dict(col=C(70, 26, 86), tip=C(74, 22, 86), rays='none', rim='none', alpha=(206, 186))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ pintado 64x22
# photos (Pseudoplatystoma corruscans; Scarabotti et al. side view, Acosta Albarracin, Pose): long shovelnose catfish, body
# L/D ~6.5, a LONG FLAT spatulate head (~0.3 of the body), olive-grey-brown back with scattered round black spots and a few
# thin pale vertical lines, a sharp wavy border at mid-height to a cream-white belly.  barbels: one pair of LONG maxillary
# barbels trailing back past the pectoral, two pairs of short thin chin barbels.  fins: tall pointed dorsal with a spine at
# mid-body, long low adipose before the tail, deeply forked tail with spotted lobes, small pinkish pelvics and anal, pectoral
# with a spine under the head.  render refs: ac Biwa giant catfish (countershaded: darker back, pale belly that darkens only
# in the last rows; 1 px pale barbels, alpha ~206, swaying a pixel), ac lenok (round spots that keep the volume).
# size: 86x28 -> 64x22 (moderate, like the largest pf / bw / ac showpieces).
def pintado(f):
    W, H = 64, 22
    cr = Creature(W, H)
    body(cr, W, H, L=54, depth=8.5, m=0.58, ped=0.36, snout=0.34, top_k=0.56, a_tail=1.8, a_head=1.6, bot_tail=1.8, bot_head=2.0,
         head_drop=0.6, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.2)
    back, belly = (52, 16, 78), (82, 6, 88)
    def border(u): return 0.46 + 0.06 * math.sin(u * 19.0) + (0.06 if u > 0.72 else 0.0)
    V.fill(lambda x, y, u, v: back if v < border(u) else belly)
    spots = []                                                                                      # round spots, staggered rows
    for row, (v, dx, off) in enumerate(((0.22, 5, 0), (0.42, 5, 2), (0.6, 7, 4))):
        for x in range(at(cr, 0.06) + off, at(cr, 0.86 if row < 2 else 0.6), dx):
            y = ypos(cr, x, v); spots += [(x, y), (x + 1, y)] + ([(x, y + 1), (x + 1, y + 1)] if row == 0 and (x // dx) % 2 == 0 else [])
    for x in range(at(cr, 0.88), cr.x1 - 2, 3):                                                     # small dots on the head
        spots.append((x, ypos(cr, x, 0.3)))
    V.mark(spots, dk=-4)
    V.apply(); finish(cr)
    set_eye(cr, 0.93, 2, None)
    sw = FL[f]; bc = C(80, 6, 90)
    t, b = cr.prof[cr.x1]
    barbel(cr, (cr.x1 - 1, b - 1), [(-5, 2), (-12, 4), (-17, 5)], bc, sway=sw)                    # long maxillary barbel
    barbel(cr, (cr.x1 - 3, b + 1), [(-3, 2), (-6, 3)], bc, alpha=190, sway=-sw)                     # chin barbels
    barbel(cr, (cr.x1 - 5, b + 1), [(-2, 2), (-4, 3)], bc, alpha=190, sway=sw)
    b_ = BEND[f]; grey, gtip, dspot = C(66, 8, 92), C(72, 6, 92), (C(34, 6, 80), 2, 2, 1)
    fins = [fp.tail(cr, 9, 6, 'forked', bend=b_ * 0.8),
            fp.edge(cr, 0.55, 0.67, 6, 'falcate', lean=0.45, flut=FL[f]),
            fp.edge(cr, 0.1, 0.3, 2, 'low', lean=0.2, flut=FL[f]),
            fp.edge(cr, 0.13, 0.24, 3, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.42, 4, width=3, angle=40, flut=FL[f]),
            fp.blade(cr, 0.74, 4, width=2, angle=58, flut=-FL[f])]
    fins[0]['fx'] = dict(col=grey, tip=gtip, rays='none', spots=dspot, rim='none', alpha=(212, 188))
    fins[1]['fx'] = dict(col=grey, tip=gtip, rays='lines', every=2, ray_dl=8, spots=dspot, lead=C(46, 8, 90), rim='none', alpha=(214, 190))
    fins[2]['fx'] = dict(col=grey, tip=gtip, rays='none', spots=dspot, rim='none', alpha=(208, 188))
    for i in (3, 4): fins[i]['fx'] = dict(col=C(72, 14, 40), tip=C(76, 12, 45), rays='sparse', every=2, ray_dl=6, rim='none', alpha=(208, 186))
    fins[5]['fx'] = dict(col=C(70, 8, 90), tip=C(74, 6, 90), rays='none', lead=C(50, 8, 90), rim='none', alpha=(210, 188))
    return cr.render(paired(cr, fins, f))


NEW_SPECIES = ('cs_redbreast_sunfish_swim_40x30_4f.png', 'cs_pintado_swim_64x22_4f.png')   # new sizes
SPECIES = {
    'cs_redbreast_sunfish_swim_40x30_4f.png': (redbreast_sunfish, 40, 30, 1),
    'cs_pike_cichlid_swim_48x22_4f.png': (pike_cichlid, 48, 22, 1),
    'cs_pintado_swim_64x22_4f.png': (pintado, 64, 22, 1),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
