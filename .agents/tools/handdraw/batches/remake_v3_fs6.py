"""Remake v3, forest stream batch 6 (bottom fish and salamanders, 'move' sheets: rows move + idle, the lowest pixel on the floor
row): mottled sculpin, northern madtom, stonecat, hellbender, mudpuppy.  Rendering: volume.py; bodies traced off side photos with
shapes.outline; fins by paired.py (every fin the species has must show); salamander legs, toes and gills are hand-placed pixel
clusters (as the cs turtles).  Shape, pattern, fins, barbels, gills from photos (Wikimedia Commons / iNaturalist / USFWS,
25 Nov 2026).  render refs: ac stone sculpin, ac Biwa catfish (barbels), cs cambeva / fat sleeper (approved v3 bottom fish).
Sizes: sculpin 38x16, madtom 38x12 -> 38x14, stonecat 46x16, hellbender 48x12 -> 48x16, mudpuppy 40x16 (legs need rows).
usage: python remake_v3_fs6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import adipose, pectoral_over
from benthic import floor_pectoral
from sp_a import BEND, FL
from remake_v3_cs7 import amp
from remake_v3_cs8 import pixmap

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ mottled sculpin 38x16
# photos (Cottus bairdii; riffle stones): a big FLAT HEAD as wide as the body is long-ish, the body tapering to a slim tail; huge
# fan PECTORALS spread on the stones; two dorsals (a small spiny one with a dark spot and an orange rim in males, a long soft
# one); brown-olive heavily MOTTLED with 2-3 dark saddles, a pale belly; fins barred brown.
def mottled_sculpin(f, md='move'):
    W, H = 38, 16
    cr = Creature(W, H)
    outline(cr, 7, 35, top=[(0, 11.4), (0.2, 10.6), (0.45, 9.2), (0.65, 7.8), (0.8, 7.2), (0.92, 8), (1, 10.6)],
            bot=[(0, 13.6), (0.2, 14.4), (0.4, 15), (0.85, 15), (0.95, 14.6), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (50, 22, 80), (60, 22, 80), (76, 12, 84)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.06, 0.9, 0.0, 0.7, 3, 2, jit=1, seed=21), dk=-3)                              # mottling
    for u in (0.2, 0.42, 0.62): x = at(cr, u); V.mark([(x + k, y) for k in range(2) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.55))], dk=-4)
    V.apply(); finish(cr)
    xe = at(cr, 0.84); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 26, 70))
    b, fl = amp(f, md)
    xp = at(cr, 0.7); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 7, 4, C(70, 20, 80), rim=None, a=214, flap=fl)
    dk = C(34, 12, 70); mem, tip = C(64, 20, 80), C(70, 18, 80)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.6, 0.74, 3.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.16, 0.58, 3, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.1, 0.36, 3, 'rounded', up=False, lean=0.4, flut=-fl)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 198), bands=(dk, 2))
    fins[1]['fx'] = dict(col=C(30, 10, 70), tip=C(62, 46, 56), tip_from=0.5, rays='none', rim='none', alpha=(226, 210))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 198), spots=(dk, 2, 2, 1))
    fins[3]['fx'] = dict(col=C(74, 12, 84), tip=C(78, 10, 84), rays='none', rim='none', alpha=(206, 190))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.66))


def madtom_body(cr, W, H, x0, x1, top, bot):
    outline(cr, x0, x1, top=top, bot=bot)


# ------------------------------------------------------------------------------------------------ northern madtom 38x14
# photos (Noturus stigmosus; riffle gravel): a small stout catfish, a broad flat head with four pairs of BARBELS (2-3 show from the
# side), tiny eyes; tan-yellow with FOUR dark brown SADDLES across the back (the first under the dorsal), a dark bar at the tail
# base and a dark band across the tail; the ADIPOSE a long low keel joined to the tail; a short spined dorsal; pectoral spines.
def northern_madtom(f, md='move'):
    W, H = 38, 14
    cr = Creature(W, H)
    outline(cr, 6, 35, top=[(0, 9.6), (0.25, 8.6), (0.5, 7), (0.7, 6.2), (0.85, 6.6), (1, 8.8)],
            bot=[(0, 11.4), (0.2, 12.6), (0.4, 13), (0.88, 13), (1, 11.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    tan, belly = (72, 30, 82), (82, 14, 86)
    V.fill(lambda x, y, u, v: belly if v > 0.78 else tan)
    for u0, u1 in ((0.04, 0.1), (0.24, 0.34), (0.48, 0.58), (0.66, 0.74)):                             # four saddles
        V.mark([(x, y) for x in range(at(cr, u0), at(cr, u1) + 1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.62))], fixed=C(36, 16, 70))
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 16, 80))
    b, fl = amp(f, md); bc = C(70, 20, 70)
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1, t + 1), [(2, -1), (4, -1)], bc, sway=fl)                                        # nasal
    barbel(cr, (cr.x1 - 1, bb - 1), [(2, 1), (4, 2)], bc, sway=-fl)                                     # maxillary
    barbel(cr, (cr.x1 - 3, bb), [(1, 1)], bc)                                                         # chin
    dk = C(30, 12, 70)
    fins = [fp.tail(cr, 5, 4, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.6, 0.7, 4, 'falcate', lean=0.5, flut=fl),
            adipose(cr, at(cr, 0.04), at(cr, 0.36), C(64, 24, 82), h=1),
            fp.edge(cr, 0.06, 0.24, 2, 'rounded', up=False, lean=0.4, flut=-fl)]
    fins[0]['fx'] = dict(col=C(74, 26, 82), tip=C(78, 22, 82), rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 200), bands=(dk, 3))
    fins[1]['fx'] = dict(col=C(70, 26, 82), tip=C(76, 22, 82), rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 200), lead=dk)
    fins[3]['fx'] = dict(col=C(78, 18, 84), tip=C(82, 16, 84), rays='none', rim='none', alpha=(210, 194))
    xp = at(cr, 0.76); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 5, 3, C(78, 20, 84), rim=None, a=210, flap=fl)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.46))


# ------------------------------------------------------------------------------------------------ stonecat 46x16
# photos (Noturus flavus; river riffles): the biggest madtom, long and round, a flat head with a projecting upper jaw and four pairs
# of barbels; plain yellowish olive-brown, a pale yellow belly and a pale patch behind the dorsal; the ADIPOSE a long low keel run
# into the square tail, which has a pale yellow edge; small eyes.
def stonecat(f, md='move'):
    W, H = 46, 16
    cr = Creature(W, H)
    outline(cr, 6, 43, top=[(0, 10.6), (0.25, 9.6), (0.5, 8), (0.7, 7.2), (0.86, 7.6), (1, 10)],
            bot=[(0, 12.8), (0.2, 14.2), (0.4, 15), (0.9, 15), (1, 13.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, flank, belly = (52, 24, 85), (64, 28, 86), (82, 22, 90)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.78 else flank))
    x = at(cr, 0.5); V.mark([(x + k, cr.prof[x + k][0] + 1) for k in range(3)], fixed=C(74, 26, 90))   # pale patch behind the dorsal
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 18, 85))
    b, fl = amp(f, md); bc = C(72, 20, 80)
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1, t + 1), [(2, -1), (4, -1)], bc, sway=fl)
    barbel(cr, (cr.x1 - 1, bb - 1), [(2, 1), (5, 2)], bc, sway=-fl)
    barbel(cr, (cr.x1 - 4, bb), [(1, 1)], bc)
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.58, 0.68, 3.5, 'falcate', lean=0.5, flut=fl),
            adipose(cr, at(cr, 0.03), at(cr, 0.4), C(58, 26, 86), h=1),
            fp.edge(cr, 0.06, 0.22, 2.5, 'rounded', up=False, lean=0.4, flut=-fl)]
    fins[0]['fx'] = dict(col=C(58, 24, 86), tip=C(82, 34, 92), tip_from=0.7, rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 204))
    fins[1]['fx'] = dict(col=C(60, 24, 86), tip=C(66, 22, 86), rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 200), lead=C(40, 14, 80))
    fins[3]['fx'] = dict(col=C(76, 22, 90), tip=C(80, 20, 90), rays='none', rim='none', alpha=(212, 196))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.46))


# ------------------------------------------------------------------------------------------------ salamanders
def salamander(f, md, W, H, xy, top, bot, mats, pal, front, hind, fxy, hxy, marks=None, keel=None, gills=None, eye=None):
    """body (outline + volume) composited OVER hand-placed legs; legs step +-1 px in pairs (move), still in idle; gills sway"""
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    parts = pixmap(front, fxy[0], fxy[1], pal, shift=lambda r: st if r >= 2 else 0)
    parts += pixmap(hind, hxy[0], hxy[1], pal, shift=lambda r: -st if r >= 2 else 0)
    for x, y, c in parts:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    cr = Creature(W, H); outline(cr, *xy, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.36, tail_steps=0)
    back, flank, belly = mats
    V.fill(lambda x, y, u, v: back if v < 0.36 else (belly if v > 0.76 else flank))
    if marks: marks(cr, V)
    V.apply(); finish(cr)
    if eye: cr.eye = eye(cr)
    b, fl = amp(f, md)
    fins = []
    if keel:
        k = fp.edge(cr, 0.0, keel, 1.6, 'low', lean=0.2, flut=fl * 0.5); k['fx'] = dict(col=pal['M'], tip=pal['L'], rays='none', rim='none', alpha=(214, 200))
        fins.append(k)
    body = cr.render(paired(cr, fins, f, pelvic=False, pect=False, floor=True))
    if gills:
        for x, y, c in gills(cr, fl): body.load()[x, y] = A(c)
    im.alpha_composite(body)
    return im


# hellbender 48x16 (Cryptobranchus alleganiensis; Appalachian streams): a huge FLAT salamander, a broad flat head with tiny eyes, a
# wrinkled FOLD of skin along each side, a paddle tail with a keel on top; brown-olive with darker blotches; four short stout legs,
# the toes spread flat (four in front, five behind), pale toe tips.
HB = {'K': C(30, 12, 80), 'D': C(40, 14, 80), 'M': C(48, 16, 80), 'L': C(56, 16, 80), 'T': C(66, 14, 80)}
HB_FRONT = ["..MLLM.", "..KMLMK", "...KMLK", "..KDMMMK", "..TDTDTDT"]
HB_HIND = [".MLLLM..", "KMLLMK.", "KDMLK..", "KDMMMK..", "TDTDTDT.."]


def hb_marks(cr, V):
    V.mark(dots(cr, 0.04, 0.92, 0.0, 0.6, 4, 3, shape=((0, 0), (1, 0), (0, 1)), jit=1, seed=31), dk=-3)   # dark blotches
    V.mark([(x, ypos(cr, x, 0.7) + (x % 3 == 0)) for x in range(at(cr, 0.3), at(cr, 0.82))], dk=2)        # wrinkled side fold


def hellbender(f, md='move'):
    return salamander(f, md, 48, 16, (2, 46), top=[(0, 10.4), (0.2, 8.8), (0.45, 8), (0.7, 8), (0.85, 8.4), (0.95, 9.2), (1, 11)],
                      bot=[(0, 11.4), (0.2, 12), (0.45, 12.2), (0.75, 12.2), (0.9, 12), (1, 11.6)],
                      mats=((46, 18, 80), (54, 18, 80), (62, 16, 80)), pal=HB, front=HB_FRONT, hind=HB_HIND,
                      fxy=(33, 11), hxy=(14, 11), marks=hb_marks, keel=0.3,
                      eye=lambda cr: (at(cr, 0.92), cr.prof[at(cr, 0.92)][0] + 1, C(50, 16, 80)))


# mudpuppy 40x16 (Necturus maculosus; river bottoms): a stout aquatic salamander with BUSHY dark-red EXTERNAL GILLS (three tufts)
# behind the head, a dark stripe through the eye, rusty-brown with scattered blue-black spots, a paler belly; four short legs with
# FOUR toes on every foot; a flattened tail with a fin keel above and below.
MP = {'K': C(32, 14, 60), 'D': C(42, 18, 60), 'M': C(50, 22, 60), 'L': C(58, 22, 62), 'T': C(68, 18, 66)}
MP_FRONT = ["..MLLM", "..KMLMK", "...KMLK", "..KDMMK", "..TDTDT"]
MP_HIND = [".MLLM.", "KMLMK.", "KDMLK.", "KDMMK..", "TDTDT.."]


def mp_marks(cr, V):
    V.mark(dots(cr, 0.06, 0.82, 0.08, 0.7, 4, 3, jit=1, seed=33), fixed=C(26, 10, 260))                 # blue-black spots
    xe = at(cr, 0.92); V.mark([(x, ypos(cr, x, 0.36)) for x in range(at(cr, 0.84), cr.x1 + 1)], dk=-4)   # eye stripe


def mp_gills(cr, fl):
    """three bushy gill tufts from the side of the neck behind the head, each a feathery plume rising up and back past the back
    line (drawn over the flank where they cross it), dark-red with lighter fringes, swaying alternately"""
    out = []; red, lt, dk = C(46, 52, 32), C(58, 46, 40), C(32, 38, 28)
    xh = at(cr, 0.84)
    for k in range(3):
        x = xh - 3 * k; t = cr.prof[x][0]; sx = int(round(((fl if k % 2 else -fl)) * 0.5))
        out += [(x, t + 2, dk), (x, t + 1, red), (x - 1, t, red), (x - 1 + sx, t - 1, red), (x - 2 + sx, t - 2, red),
                (x + sx, t - 1, lt), (x - 2 + sx, t - 1, lt), (x - 3 + sx, t - 2, lt)]
    return [(x, y, c) for x, y, c in out if 0 <= y < cr.h and 0 <= x < cr.w]

def mudpuppy(f, md='move'):
    return salamander(f, md, 40, 16, (2, 38), top=[(0, 10.4), (0.2, 9), (0.45, 8.2), (0.7, 8), (0.82, 8.2), (0.92, 8.6), (1, 10.4)],
                      bot=[(0, 11.2), (0.2, 11.8), (0.45, 12.2), (0.78, 12.2), (0.92, 11.8), (1, 11.2)],
                      mats=((48, 26, 60), (56, 28, 62), (68, 20, 70)), pal=MP, front=MP_FRONT, hind=MP_HIND,
                      fxy=(26, 11), hxy=(10, 11), marks=mp_marks, keel=0.34, gills=mp_gills,
                      eye=lambda cr: (at(cr, 0.92), cr.prof[at(cr, 0.92)][0] + 2, C(60, 20, 70)))


SPECIES = {
    'fs_mottled_sculpin_move_38x16_4f.png': (mottled_sculpin, 38, 16, 2),
    'fs_northern_madtom_move_38x14_4f.png': (northern_madtom, 38, 14, 2),
    'fs_stonecat_move_46x16_4f.png': (stonecat, 46, 16, 2),
}
NEW_SPECIES = ('fs_northern_madtom_move_38x14_4f.png',)
# hellbender and mudpuppy moved to remake_v3_fs6b.py (Khoi 25 Nov: no earlier species is a trustworthy reference for them)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
