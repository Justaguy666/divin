"""Remake v3, bayou batch 5 (big swimmers): channel catfish, flathead catfish, spotted gar, longnose gar, alligator gar (the bayou
showpiece, 72 px), paddlefish.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body
TRACED from photos with shapes.outline() (rule A: never start from an approved species' build - the bb salmon-tailed catfish and
longtom are NOT used): a slim spotted channel catfish with long barbels and a forked tail, a flat-headed flathead with a jutting
jaw and a square tail, three gars that differ in the beak (short / very long thin / broad alligator snout) and the bulk, a smooth
shark-like paddlefish with a spatula rostrum and a long gill flap.  Gar fins: the dorsal and anal far back opposite each other, a
rounded tail; diamond scales as a fine grid.
Sizes (plan, Khoi 26 Nov): alligator gar 112x36 -> 72x22 (showpiece); paddlefish 110x34 -> 64x22, longnose 88x28 -> 62x14,
spotted 74x28 -> 58x16, channel 74x30 -> 60x22, flathead 76x30 -> 60x22.  Photos: Wikimedia Commons / iNaturalist / FishBase.
usage: python remake_v3_by5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge
from finkit import adipose

P = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def paint(im, pts, col, a=255, only_empty=False):
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and (not only_empty or px[x, y][3] == 0): px[x, y] = P(col, a)


# ------------------------------------------------------------------------------------------------ channel catfish 60x22
# photos (Ictalurus punctatus; bayous and rivers): a SLIM catfish, L/D ~5, a small rounded head, a DEEPLY FORKED tail, a LONG curved
# anal (unlike the bb salmon-tailed catfish: no head shield, slimmer, spotted, slate-olive not blue); slate-olive to with SCATTERED SMALL BLACK SPOTS, a white belly; 8 barbels (long dark maxillary, nasal, pale chin pairs); a dorsal
# with a spine, an ADIPOSE fin, a long curved anal.
def channel_catfish(f):
    W, H = 60, 22
    cr = Creature(W, H)
    outline(cr, 10, 54, top=[(0, 10), (0.12, 9.2), (0.4, 7.6), (0.62, 6.8), (0.8, 7.2), (0.92, 8.4), (1, 10.2)],
            bot=[(0, 12.6), (0.14, 13.6), (0.4, 15), (0.66, 15.2), (0.86, 14.6), (0.96, 13.4), (1, 12)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (50, 14, 150), (66, 10, 140), (88, 3, 100)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.3 + hd(u) else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    random.seed(101); sp = []
    for _ in range(16):                                                                               # scattered black spots
        x = at(cr, random.uniform(0.06, 0.8)); y = ypos(cr, x, random.uniform(0.18, 0.62)); sp += [(x, y), (x + 1, y)]
    V.mark(sp, fixed=C(18, 6, 200))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(66, 8, 230))
    t, bb = cr.prof[cr.x1]; dkb, ltb = C(36, 8, 230), C(84, 6, 100)
    barbel(cr, (cr.x1, bb - 2), [(1, 1), (0, 4), (-4, 6)], dkb, sway=FL[f])                         # long maxillary
    barbel(cr, (cr.x1, t + 1), [(1, -1), (2, -2)], dkb)                                               # nasal
    barbel(cr, (cr.x1 - 1, bb), [(1, 2)], ltb); barbel(cr, (cr.x1 - 3, bb), [(0, 2)], ltb)             # chin pair
    b = BEND[f]; xa = at(cr, 0.18)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b * 0.8, fork=0.62),
            fp.edge(cr, 0.58, 0.68, 5, 'triangle', lean=0.5, flut=FL[f]),
            adipose(cr, xa, xa + 3, C(56, 10, 150), h=2),
            fp.edge(cr, 0.08, 0.42, 4, 'rounded', up=False, lean=0.35, flut=-FL[f])]
    m = C(58, 10, 150)
    fx(fins, dict(col=m, tip=C(64, 8, 150)), dict(col=m, tip=C(64, 8, 150)), {}, dict(col=C(66, 10, 150), tip=C(72, 8, 150)))
    fins[2].pop('fx', None)
    return cr.render(paired(cr, fins, f, pelvic_u=0.46))


# ------------------------------------------------------------------------------------------------ flathead catfish 60x22
# photos (Pylodictis olivaris; log jams in bayous): a VERY FLAT, BROAD HEAD with the LOWER JAW JUTTING past the upper, TINY eyes high
# on the head, L/D ~4.5; yellow-brown to olive MOTTLED with dark brown, a cream belly; SHORT barbels; a SQUARE (barely notched) tail
# with a PALE tip on the upper lobe, a big adipose, a short rounded anal.
def flathead_catfish(f):
    W, H = 60, 22
    cr = Creature(W, H)
    outline(cr, 9, 55, top=[(0, 10.4), (0.14, 9.6), (0.42, 8), (0.64, 7.6), (0.8, 8.4), (0.9, 9.8), (0.97, 10.8), (1, 11.6)],
            bot=[(0, 13), (0.14, 14), (0.42, 15.4), (0.7, 15.4), (0.88, 14.8), (0.98, 14), (1, 13)])
    narrow_mouth(cr, 2, drop=0.3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (46, 30, 80), (58, 32, 82), (82, 18, 88)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.76) else (back if v < 0.3 else flank))
    random.seed(102); mot = []
    for _ in range(18):
        x = at(cr, random.uniform(0.04, 0.86)); y = ypos(cr, x, random.uniform(0.06, 0.66))
        mot += [(x, y), (x + 1, y), (x + 2, y), (x + 1, y + 1)]
    V.mark(mot, fixed=C(30, 20, 70))                                                                  # dark mottling
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.22, C(50, 20, 80))
    t, bb = cr.prof[cr.x1]; dkb = C(40, 18, 75)
    paint_jaw = [(cr.x1 + 1, bb - 1), (cr.x1 + 1, bb), (cr.x1 + 2, bb)]                              # jutting lower jaw
    barbel(cr, (cr.x1 - 1, bb - 2), [(1, 1), (0, 3)], dkb, sway=FL[f])
    barbel(cr, (cr.x1 - 2, bb), [(0, 2)], C(80, 16, 85))
    b = BEND[f]; xa = at(cr, 0.16)
    fins = [fp.tail(cr, 7, 6, 'truncate', bend=b * 0.7),
            fp.edge(cr, 0.56, 0.66, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            adipose(cr, xa, xa + 6, C(50, 28, 80), h=2),
            fp.edge(cr, 0.14, 0.3, 4, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    m = C(48, 28, 80)
    fx(fins, dict(col=m, tip=C(54, 26, 80)), dict(col=m, tip=C(54, 26, 80)), {}, dict(col=m, tip=C(54, 26, 80)))
    fins[2].pop('fx', None)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.46))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: paint(im, paint_jaw, C(70, 20, 85), 255, True)
    tx = cr.x0 - 6; paint(im, [(tx, cr.prof[cr.x0][0] - 3), (tx + 1, cr.prof[cr.x0][0] - 3)], C(86, 14, 90), 230)   # pale upper lobe tip
    return im


def gar(f, W, H, x0, x1, top, bot, base, beak, spots, eye_u, dors=(0.08, 0.2, 4), anal=(0.08, 0.22, 4), seed=1, grid=-1,
        cone=None):
    """a gar: a long round body full to the head, the jaws drawn out into a beak (part of the traced outline), the dorsal and anal
    set FAR BACK opposite each other, a ROUNDED tail, diamond scales as a fine grid"""
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    if cone:                                       # Khoi 26 Nov: a ROCKET-NOSE beak - explicit column heights from the head to the
        c, hs = cone                               # tip, centred on the body axis, so it tapers evenly to a point (no stick, no blunt end)
        for i, h in enumerate(hs):
            x = x1 - len(hs) + 1 + i; t = int(math.floor(c - h / 2 + 0.5)); cr.prof[x] = (t, t + h)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = base
    xb = at(cr, beak)
    V.fill(lambda x, y, u, v: (belly if (cr.prof[x][1] - cr.prof[x][0] >= 6 and mixed_edge(x, y, u, v, 0.74)) else (back if v < 0.5 else flank)) if x >= xb else
           (belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.3 else flank)))     # the beak keeps the head's tones
    V.mark([(x, y) for x in range(at(cr, 0.02), at(cr, beak)) for y in range(ypos(cr, x, 0.08), ypos(cr, x, 0.8))
            if (x + y) % 3 == 0 or (x - y) % 3 == 0], dk=grid)                                       # diamond scale grid
    if spots: spots(cr, V)
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: xm = at(cr, beak); V.mark([(x, ypos(cr, x, 0.5)) for x in range(xm, cr.x1 - 1) if cr.prof[x][1] - cr.prof[x][0] >= 3], dk=-4)   # jaw line
    V.apply(); finish(cr)
    eye_at(cr, eye_u, 0.36, C(60, 30, 70))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, dors[0], dors[1], dors[2], 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.42, 3, width=2, angle=45, flut=FL[f])]
    return cr, fins


# ------------------------------------------------------------------------------------------------ spotted gar 58x16
# photos (Lepisosteus oculatus; clear weedy bayous): a mid gar, a SHORT-MEDIUM beak (about the head length), olive back, paler
# flank, DARK ROUND SPOTS ALL OVER - body, head, beak and every fin; the dorsal and anal far back, a rounded tail.
def spotted_gar(f):
    def sp(cr, V): V.mark(dots(cr, 0.02, 0.96, 0.08, 0.78, 3, 2, jit=1, seed=103), fixed=C(24, 14, 80))
    cr, fins = gar(f, 58, 16, 8, 56, top=[(0, 7), (0.1, 6.2), (0.4, 5.2), (0.66, 5), (0.74, 5.2), (0.8, 5.8), (0.88, 6.6), (0.95, 7.2), (1, 7.7)],
                   bot=[(0, 9.6), (0.14, 10.4), (0.42, 11), (0.7, 10.8), (0.76, 10.4), (0.82, 9.6), (0.9, 8.8), (0.96, 8.3), (1, 7.9)],
                   base=((50, 30, 105), (62, 26, 100), (82, 12, 95)), beak=0.8, spots=sp, eye_u=0.76, cone=(8.0, [6, 6, 5, 5, 5, 4, 4, 4, 3, 3, 3, 2, 2, 1]))
    m, dk = C(54, 26, 100), C(24, 14, 80)
    fx(fins, *[dict(col=m, tip=C(60, 22, 100), spots=(dk, 2, 2, 1))] * 3, dict(col=m, tip=C(60, 22, 100), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ longnose gar 62x14
# photos (Lepisosteus osseus): the SLIMMEST gar, the beak VERY LONG and THIN (about twice the head length); olive-brown back, a
# silvery flank, a few dark spots only on the REAR body and the fins; the dorsal and anal far back, a rounded tail.
def longnose_gar(f):
    def sp(cr, V): V.mark(dots(cr, 0.0, 0.34, 0.1, 0.76, 3, 2, jit=1, seed=104), fixed=C(26, 14, 80))
    cr, fins = gar(f, 62, 14, 7, 61, top=[(0, 6.2), (0.1, 5.6), (0.36, 4.8), (0.56, 4.8), (0.62, 5.0), (0.68, 5.6), (0.8, 6.2), (0.92, 6.6), (1, 6.9)],
                   bot=[(0, 8.4), (0.14, 9.2), (0.4, 9.6), (0.58, 9.4), (0.64, 9.0), (0.7, 8.2), (0.8, 7.6), (0.92, 7.3), (1, 7.1)],
                   base=((52, 24, 95), (70, 14, 110), (86, 6, 100)), beak=0.66, spots=sp, eye_u=0.6, cone=(7.0, [5, 5, 4, 4, 4, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 1, 1, 1]))
    m, dk = C(58, 20, 95), C(26, 14, 80)
    fx(fins, *[dict(col=m, tip=C(64, 16, 95), spots=(dk, 2, 2, 1))] * 3, dict(col=m, tip=C(64, 16, 95), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ alligator gar 72x22
# photos (Atractosteus spatula; the bayou giant, the showpiece): HEAVY and THICK (the deepest gar), a SHORT, BROAD alligator-like
# snout, big teeth along the jaw line; olive-brown back, a paler grey-olive flank, a cream belly; spots only on the rear body and
# the dorsal, anal and tail; a heavy rounded tail.
def alligator_gar(f):
    def sp(cr, V): V.mark(dots(cr, 0.0, 0.3, 0.1, 0.76, 3, 3, jit=1, seed=105), fixed=C(26, 16, 70))
    cr, fins = gar(f, 72, 22, 9, 70, top=[(0, 9.2), (0.1, 8.2), (0.38, 6.6), (0.66, 6.4), (0.78, 6.8), (0.86, 7.6), (0.93, 8.6), (1, 9.8)],
                   bot=[(0, 12.8), (0.14, 14.2), (0.42, 15.2), (0.72, 15), (0.82, 14.4), (0.9, 13.4), (0.96, 12.4), (1, 11.4)],
                   base=((42, 26, 85), (56, 18, 95), (80, 12, 90)), beak=0.84, spots=sp, eye_u=0.82,
                   dors=(0.08, 0.2, 5), anal=(0.08, 0.22, 5), grid=-2, cone=(11.0, [9, 8, 8, 8, 7, 7, 6, 6, 5, 5, 4, 3, 2]))
    m, dk = C(46, 22, 85), C(26, 16, 70)
    fx(fins, *[dict(col=m, tip=C(52, 20, 85), spots=(dk, 2, 2, 1))] * 3, dict(col=m, tip=C(52, 20, 85), rays='none'))
    im = cr.render(paired(cr, fins, f))
    xm = at(cr, 0.84)
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: paint(im, [(x, ypos(cr, x, 0.5) + 1) for x in range(xm, cr.x1 - 1, 2) if cr.prof[x][1] - cr.prof[x][0] >= 4], C(88, 6, 90), 255)          # teeth along the jaw
    return im


# ------------------------------------------------------------------------------------------------ paddlefish 64x22
# photos (Polyodon spathula; big rivers into the bayous): a SMOOTH SCALELESS shark-like body, a LONG FLAT PADDLE (spatula) rostrum
# about a third of the length, a huge mouth, a tiny eye, a LONG pointed GILL-COVER FLAP reaching back past the pectoral; blue-grey
# back fading to a white belly; one dorsal set back, an anal under it, a FORKED tail with a LONGER UPPER lobe (heterocercal).
def paddlefish(f):
    """Khoi 26 Nov: the paddle was painted on after the body, so the body outline closed across it (a vertical line between head and
    paddle) and the mouth line cut through it - the paddle is now PART OF THE TRACED OUTLINE (one silhouette, one outline round
    head and paddle), and the mouth line is gone."""
    W, H = 64, 22
    cr = Creature(W, H)
    outline(cr, 9, 61, top=[(0, 10.2), (0.08, 9.2), (0.26, 7.4), (0.44, 7), (0.56, 7.4), (0.62, 8.4), (0.67, 9.4), (0.72, 9.4),
                            (0.86, 9.2), (0.95, 8.8), (1, 9.4)],
            bot=[(0, 12.4), (0.09, 13.6), (0.28, 15.4), (0.46, 15.6), (0.57, 15), (0.63, 13.8), (0.67, 12.8), (0.72, 12.6),
                 (0.86, 12.8), (0.95, 13.2), (1, 12.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly, paddle = (52, 10, 245), (66, 8, 240), (88, 3, 220), (60, 9, 245)
    V.fill(lambda x, y, u, v: paddle if u > 0.68 else (belly if mixed_edge(x, y, u, v, 0.72) else (back if v < 0.32 else flank)))
    xg = at(cr, 0.58); V.mark([(xg - k, ypos(cr, xg - k, 0.4 + 0.035 * k)) for k in range(10)], dk=-4)   # long gill flap edge
    V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.74), at(cr, 0.96), 3)], dk=-2)               # pores on the paddle
    V.apply(); finish(cr)
    eye_at(cr, 0.63, 0.36, C(60, 8, 240))
    b = BEND[f]
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b * 0.8, fork=0.6),
            fp.edge(cr, 0.11, 0.2, 5, 'falcate', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.1, 0.19, 4, 'falcate', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.34, 4, width=2, angle=42, flut=FL[f]),
            fp.blade(cr, 0.54, 5, width=2, angle=34, flut=-FL[f])]
    m = C(58, 10, 245)
    fx(fins, *[dict(col=m, tip=C(64, 8, 245))] * 3, dict(col=C(70, 8, 240), tip=C(76, 6, 240), rays='none'),
       dict(col=C(70, 8, 240), tip=C(76, 6, 240), rays='none'))
    im = cr.render(paired(cr, fins, f, pect=False))
    tx = cr.x0 - 8; ty = cr.prof[cr.x0][0] - 4 - (1 if f == 1 else 0)
    paint(im, [(tx, ty), (tx - 1, ty - 1), (tx + 1, ty)], C(56, 10, 245), 230, True)                  # longer upper lobe
    return im


SPECIES = {
    'by_channel_catfish_swim_60x22_4f.png': (channel_catfish, 60, 22, 1),
    'by_flathead_catfish_swim_60x22_4f.png': (flathead_catfish, 60, 22, 1),
    'by_spotted_gar_swim_58x16_4f.png': (spotted_gar, 58, 16, 1),
    'by_longnose_gar_swim_62x14_4f.png': (longnose_gar, 62, 14, 1),
    'by_alligator_gar_swim_72x22_4f.png': (alligator_gar, 72, 22, 1),
    'by_paddlefish_swim_64x22_4f.png': (paddlefish, 64, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
