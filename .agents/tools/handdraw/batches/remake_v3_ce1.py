"""Remake v3, coral reef batch 1 (small reef fish): ocellaris clownfish, mandarin dragonet, royal gramma, bluestreak cleaner wrasse,
bird wrasse, blue-green chromis, lyretail anthias, harlequin sweetlips (juvenile).  Rendering: volume.py, checked against
creature_style_standard.md; fins by paired.py.  Every body TRACED from photos with shapes.outline() (rule A), each its own build:
the clownfish a stout oval with three white bands edged black; the mandarin a big-headed, blunt, low fish with a tall spiky first
dorsal and a psychedelic orange-and-blue maze; the gramma a small basslet split MAGENTA / YELLOW with a dark dorsal spot; the
cleaner wrasse a slim cigar with a black stripe widening back; the bird wrasse long with a BEAK snout and a lyre tail; the chromis
a deep pale blue-green body with a deeply forked tail; the anthias orange with a lyre tail and a long third dorsal spine; the
sweetlips juvenile chocolate brown with big white blotches and wide fins.  No mouths (rule G).
Photos: Wikimedia Commons (26 Nov 2026); refs in Claude outputs/pipeline_study/refs_ce1.
usage: python remake_v3_ce1.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge
from remake_v3_sp1 import paint

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def band(cr, u, half, curve=0.0):
    """pixels of a vertical band centred at u (half-width px), its middle bulging forward by `curve` px"""
    pts = []
    for x in range(at(cr, u) - 3, at(cr, u) + 4):
        t, b = cr.prof.get(x, (0, -1))
        for y in range(t, b + 1):
            v = (y - t) / max(1, b - t); c = at(cr, u) + curve * math.sin(math.pi * v)
            if abs(x - c) <= half: pts.append((x, y))
    return pts


def edge_of(pts):
    S = set(pts)
    return [(x, y) for (x, y) in S if any((x + a, y) not in S for a in (-1, 1))]


# ------------------------------------------------------------------------------------------------ ocellaris clownfish 30x18
# photos: a STOUT oval (L/D ~2.3), bright ORANGE, THREE WHITE BANDS - behind the eye, mid-body bulging forward, and at the tail base -
# each with a thin BLACK edge; the fins orange with black rims; a notched dorsal, a ROUNDED tail.
def ocellaris_clownfish(f):
    W, H = 30, 18
    cr = Creature(W, H)
    outline(cr, 6, 25, top=[(0, 7.4), (0.2, 6.2), (0.45, 4.7), (0.6, 4.5), (0.78, 5.0), (0.92, 6.4), (1, 8.2)],
            bot=[(0, 10.6), (0.2, 11.7), (0.45, 12.8), (0.62, 12.8), (0.8, 12.2), (0.93, 11.2), (1, 9.6)])   # oval, deepest mid-body (28 Nov)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 70, 58))
    W_, K_ = C(94, 4, 250), C(16, 6, 40)
    for (u, hw, cv) in ((0.8, 0.9, 0.0), (0.42, 1.1, 1.0), (0.1, 0.9, 0.0)):
        P = band(cr, u, hw, cv); V.mark(P, fixed=W_)
        S = set(P)
        V.mark([(x + d, y) for (x, y) in P for d in (-1, 1) if (x + d, y) not in S], fixed=K_)
    V.apply(); finish(cr)
    b = BEND[f]; mem, tip = C(64, 70, 58), C(18, 8, 40)
    fins = [fp.tail(cr, 5, 4.5, 'rounded', bend=b),
            fp.spiny(cr, 0.58, 0.78, 3, every=2, valley=0.6),
            fp.edge(cr, 0.3, 0.58, 4, 'rounded', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.24, 0.42, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=mem, tip=tip, tip_from=0.7, alpha=(235, 220))] * 4)
    eye_at(cr, 0.9, 0.36, C(56, 60, 55))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ mandarin dragonet 30x16
# photos: a LOW, blunt, big-headed fish, the body tapering behind; a psychedelic MAZE of ORANGE wavy lines on BLUE-GREEN; a TALL
# spiky first dorsal (male), a long second dorsal and anal, big fan-like pelvics, a rounded BLUE tail; big eyes.  It hovers near
# the coral, the fins sculling.
def mandarin_dragonet(f):
    W, H = 30, 16
    cr = Creature(W, H)
    outline(cr, 5, 25, top=[(0, 8.6), (0.3, 8), (0.6, 6.8), (0.8, 6), (0.93, 6.2), (1, 8)],
            bot=[(0, 9.6), (0.3, 10.6), (0.6, 11.6), (0.85, 11.8), (1, 10)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (60, 62, 52))
    maze = [(x, y) for (x, y) in V.mat if ((x + 2 * int(1.4 * math.sin(y * 1.3 + x * 0.5))) % 3 == 0)]
    V.mark(maze, fixed=C(42, 50, 250))
    V.mark([(x, y) for (x, y) in V.mat if (x + y) % 5 == 0 and (x, y) not in maze], fixed=C(58, 50, 175))   # green flecks
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 4, 4, 'rounded', bend=b),
            fp.spiny(cr, 0.62, 0.74, 5, every=1, valley=0.3),
            fp.edge(cr, 0.12, 0.56, 2.5, 'low', lean=0.4, flut=FL[f] * 0.6),
            fp.edge(cr, 0.12, 0.5, 2, 'low', up=False, lean=0.4, flut=-FL[f] * 0.6)]
    fx(fins, dict(col=C(40, 50, 260), tip=C(52, 40, 230), alpha=(230, 210)), dict(col=C(56, 60, 55), tip=C(40, 50, 260), alpha=(230, 210)),
       *[dict(col=C(52, 50, 60), tip=C(40, 50, 260), tip_from=0.6, alpha=(225, 205))] * 2)
    xp = at(cr, 0.72); pectoral_over(cr, xp, ypos(cr, xp, 0.62), 5, 3, C(58, 40, 220), rim=C(44, 46, 240), a=225, flap=FL[f])
    eye_at(cr, 0.9, 0.3, C(60, 50, 60))
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ royal gramma 26x14
# photos (Gramma loreto, the fairy basslet): a small, slim basslet, the FRONT HALF bright MAGENTA-violet, the REAR HALF YELLOW with
# a soft boundary; a black line through the eye; a BLACK SPOT on the front of the long dorsal; the fins following the body colours.
def royal_gramma(f):
    W, H = 26, 14
    cr = Creature(W, H)
    outline(cr, 5, 22, top=[(0, 7), (0.25, 6), (0.55, 4.8), (0.8, 4.6), (0.94, 5.4), (1, 7)],
            bot=[(0, 8.2), (0.3, 9.2), (0.6, 10), (0.85, 9.8), (1, 8.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    mag, yel = (50, 66, 325), (82, 74, 92)
    V.fill(lambda x, y, u, v: mag if (u > 0.52 or (u > 0.44 and (x + y) % 2)) else yel)
    xe = at(cr, 0.9); V.mark([(xe + 1, ypos(cr, xe + 1, 0.3)), (xe + 2, ypos(cr, xe + 2, 0.36))], fixed=C(20, 10, 300))
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 4, 3.5, 'emarginate', bend=b),
            fp.edge(cr, 0.16, 0.78, 3, 'low', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.16, 0.42, 2.5, 'low', up=False, lean=0.5, flut=-FL[f] * 0.6)]
    fx(fins, dict(col=C(80, 70, 90), tip=C(86, 60, 92), alpha=(230, 210)), dict(col=C(48, 60, 325), tip=C(80, 66, 92), alpha=(225, 205)),
       dict(col=C(78, 70, 90), tip=C(84, 60, 92), alpha=(225, 205)))
    eye_at(cr, 0.88, 0.34, C(40, 40, 320))
    im = cr.render(paired(cr, fins, f, pelvic_u=0.72))
    xd = at(cr, 0.7); paint(im, [(xd, cr.prof[xd][0] - 1), (xd + 1, cr.prof[xd + 1][0] - 1), (xd, cr.prof[xd][0] - 2)], C(14, 8, 300))   # dorsal spot
    return im


# ------------------------------------------------------------------------------------------------ bluestreak cleaner wrasse 30x10
# photos (Labroides dimidiatus): a SLIM cigar (L/D ~6) with a pointed snout; a BLACK stripe from the snout through the eye that
# WIDENS toward the tail, PALE BLUE-WHITE above, white below, the rear and the tail turning ELECTRIC BLUE; small clear fins.
def cleaner_wrasse(f):
    W, H = 30, 10
    cr = Creature(W, H)
    outline(cr, 4, 26, top=[(0, 4.6), (0.3, 3.4), (0.55, 2.9), (0.75, 3.1), (0.9, 3.8), (1, 4.8)],   # real proportions:
            bot=[(0, 5.6), (0.3, 6.6), (0.55, 7), (0.75, 6.8), (0.9, 6.0), (1, 5.2)])                 # a pointed snout
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)                                         # Khoi 27 Nov: house belly steps
    V.fill(lambda x, y, u, v: (64, 30, 270) if u < 0.3 and v < 0.5 else (86, 10, 240))
    stripe = [(x, y) for (x, y) in V.mat
              if abs((y - cr.prof[x][0]) / max(1, cr.prof[x][1] - cr.prof[x][0]) - 0.5) <= 0.06 + 0.16 * (1 - (x - cr.x0) / (cr.x1 - cr.x0))]
    V.mark(stripe, fixed=C(16, 8, 270))
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 4, 2.5, 'truncate', bend=b),
            fp.edge(cr, 0.14, 0.7, 1.6, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.14, 0.44, 1.4, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, dict(col=C(52, 50, 270), tip=C(60, 44, 270), alpha=(230, 210)), *[dict(col=C(84, 10, 240), tip=C(70, 20, 260), alpha=(210, 190))] * 2)
    eye_at(cr, 0.9, 0.4, C(56, 30, 260))
    return cr.render(paired(cr, fins, f, pelvic=False))


# ------------------------------------------------------------------------------------------------ bird wrasse 40x14 (male)
# photos (Gomphosus varius): a LONG wrasse whose snout is drawn out into a slender BEAK; the male bright GREEN-BLUE with darker scale
# edges, a paler green flush behind the head; a LYRE tail with long upper and lower tips; a long low dorsal and anal.
def bird_wrasse(f):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 6, 32, top=[(0, 6.4), (0.3, 5.2), (0.6, 4.4), (0.82, 4.6), (0.92, 5.6), (1, 6.4)],
            bot=[(0, 7.8), (0.3, 9), (0.6, 9.4), (0.84, 8.6), (0.94, 7.2), (1, 6.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 44, 165) if 0.66 < u < 0.82 else (52, 44, 185))
    V.mark(dots(cr, 0.06, 0.64, 0.1, 0.8, 2, 2, jit=0, seed=401), dk=-2)                               # scale edges
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'lyre', bend=b),
            fp.edge(cr, 0.1, 0.76, 2, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.5, 1.8, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(48, 44, 190), tip=C(60, 40, 170), alpha=(230, 210))] * 3)
    eye_at(cr, 0.88, 0.3, C(60, 40, 60))
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    yb = (cr.prof[cr.x1][0] + cr.prof[cr.x1][1]) // 2                                                # the long beak snout
    paint(im, [(cr.x1 + k, yb) for k in range(1, 6)], C(56, 44, 180)); paint(im, [(cr.x1 + k, yb + 1) for k in range(1, 4)], C(44, 44, 185))
    return im


# ------------------------------------------------------------------------------------------------ blue-green chromis 26x18
# photos (Chromis viridis): a small DEEP oval damselfish, PALE BLUE-GREEN, iridescent, a little paler below; a DEEPLY FORKED tail
# with long lobes; a long dorsal, a mid anal; clear-ish fins of the body colour.  It schools over the coral.
def blue_green_chromis(f):
    W, H = 26, 18
    cr = Creature(W, H)
    outline(cr, 7, 22, top=[(0, 8.2), (0.2, 7), (0.5, 4.8), (0.75, 4.6), (0.92, 5.6), (1, 7.8)],
            bot=[(0, 9.6), (0.2, 10.8), (0.5, 12.6), (0.78, 12.4), (0.94, 11), (1, 9.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (84, 18, 190) if mixed_edge(x, y, u, v, 0.7) else (68, 40, 170))
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.28, 0.8, 4.5, 'triangle', lean=0.6, flut=FL[f] * 0.6),
            fp.edge(cr, 0.24, 0.44, 3, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.6),
            fp.blade(cr, 0.66, 4, width=2, angle=42, flut=FL[f])]                                     # its own pelvic (Khoi: pale, not yellow)
    fx(fins, dict(col=C(56, 44, 180), tip=C(48, 44, 220), alpha=(240, 225)),
       dict(col=C(40, 52, 262), tip=C(30, 50, 268), tip_from=0.5, alpha=(235, 220)),                  # the blue dorsal (photos)
       dict(col=C(84, 44, 98), tip=C(88, 34, 95), alpha=(235, 215)),                                  # the pale yellow anal (photos)
       dict(col=C(84, 16, 215), tip=C(90, 10, 210), rays='none', alpha=(225, 205)))                   # the pelvic pale blue-white
    eye_at(cr, 0.88, 0.36, C(50, 36, 200))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ lyretail anthias 32x18 (male)
# photos (Pseudanthias squamipinnis): a slim-oval ORANGE-GOLD basslet, the male magenta-tinged with a VIOLET-edged stripe from the eye
# to the pectoral; a LYRE tail with long filament lobes; the THIRD DORSAL SPINE drawn out long; a red spot on the pectoral.
def lyretail_anthias(f):
    W, H = 32, 18
    cr = Creature(W, H)
    outline(cr, 7, 26, top=[(0, 8.6), (0.25, 7.2), (0.48, 5.8), (0.62, 5.8), (0.8, 6.4), (0.93, 7.4), (1, 8.6)],   # real proportions:
            bot=[(0, 10), (0.25, 11.2), (0.5, 12.4), (0.66, 12.2), (0.84, 11.2), (0.95, 10.2), (1, 9.6)])   # deepest mid, pointed snout
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 60, 58) if v < 0.7 else (72, 50, 50))
    xe = at(cr, 0.88); V.mark([(xe - k, ypos(cr, xe - k, 0.5 + 0.06 * k)) for k in range(1, 4)], fixed=C(58, 50, 320))   # violet stripe
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 7, 5.5, 'lyre', bend=b),
            fp.edge(cr, 0.2, 0.76, 3, 'low', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.22, 0.44, 3, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=C(64, 60, 50), tip=C(56, 64, 330), tip_from=0.75, alpha=(230, 210))] * 3)
    eye_at(cr, 0.9, 0.34, C(60, 40, 320))
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    xs = at(cr, 0.72); ys = cr.prof[xs][0] - 1                                                       # the long third dorsal spine
    paint(im, [(xs, ys - k) for k in range(5) if ys - k >= 0] + [(xs - 1, ys - 5)], C(64, 58, 50))
    xp = at(cr, 0.74); paint(im, [(xp, ypos(cr, xp, 0.62))], C(46, 60, 25))                             # pectoral spot
    return im


# ------------------------------------------------------------------------------------------------ harlequin sweetlips 32x18 (juvenile)
# photos (Plectorhinchus chaetodonoides, the juvenile sold in the trade): a rounded fish, CHOCOLATE BROWN with a few BIG WHITE
# BLOTCHES edged darker, the big rounded fins brown with white spots; it 'swims' with exaggerated wiggles (here: the fins flap,
# the body stays still).
def harlequin_sweetlips(f):
    W, H = 32, 18
    cr = Creature(W, H)
    outline(cr, 7, 25, top=[(0, 8), (0.2, 6.8), (0.5, 4.8), (0.75, 4.6), (0.92, 5.8), (1, 8)],
            bot=[(0, 9.8), (0.2, 11), (0.5, 12.8), (0.78, 12.6), (0.95, 11), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (34, 22, 55))
    for (u, v, r) in ((0.8, 0.4, 1.8), (0.52, 0.32, 2.2), (0.46, 0.78, 1.6), (0.2, 0.5, 1.6)):     # the big white blotches
        x0 = at(cr, u); t, b_ = cr.prof[x0]; y0 = t + (b_ - t) * v
        V.mark([(x, y) for (x, y) in V.mat if (x - x0) ** 2 + ((y - y0) * 1.2) ** 2 <= r * r], fixed=C(92, 4, 80))
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b),
            fp.edge(cr, 0.26, 0.74, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.22, 0.46, 4, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(32, 20, 55), tip=C(40, 18, 55), alpha=(235, 215))] * 3)
    eye_at(cr, 0.88, 0.36, C(50, 20, 60))
    im = cr.render(paired(cr, fins, f, pelvic_u=0.66))
    px = im.load()
    for (x, y) in ((cr.x0 - 3, cr.prof[cr.x0][0] - 1), (cr.x0 - 2, cr.prof[cr.x0][1] + 1), (at(cr, 0.5), cr.prof[at(cr, 0.5)][0] - 2),
                   (at(cr, 0.34), cr.prof[at(cr, 0.34)][1] + 2)):                                       # white fin spots
        if 0 <= x < W and 0 <= y < H and px[x, y][3]: px[x, y] = A(C(90, 4, 80))
    return im


SPECIES = {
    'ce_ocellaris_clownfish_swim_30x18_4f.png': (ocellaris_clownfish, 30, 18, 1),
    'ce_mandarin_dragonet_swim_30x16_4f.png': (mandarin_dragonet, 30, 16, 1),
    'ce_royal_gramma_swim_26x14_4f.png': (royal_gramma, 26, 14, 1),
    'ce_cleaner_wrasse_swim_30x10_4f.png': (cleaner_wrasse, 30, 10, 1),
    'ce_bird_wrasse_swim_40x14_4f.png': (bird_wrasse, 40, 14, 1),
    'ce_blue_green_chromis_swim_26x18_4f.png': (blue_green_chromis, 26, 18, 1),
    'ce_lyretail_anthias_swim_32x18_4f.png': (lyretail_anthias, 32, 18, 1),
    'ce_harlequin_sweetlips_swim_32x18_4f.png': (harlequin_sweetlips, 32, 18, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
