"""Remake v3, cold seep batch 3 (big fish): giant grenadier (the showpiece, 72), patagonian toothfish, sablefish, pointy-nosed blue
chimaera.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body TRACED from photos with
shapes.outline() (rule A), each its own build and different from the approved cod-likes (cw cod / ling / pollock, uc forkbeard, sp
cusk-eel): the grenadier a RATTAIL - a big head with huge eyes, a short tall first dorsal, long pectorals and a body tapering to a
POINTED tail with no caudal fin, the second dorsal and anal running to the tip; the toothfish a ROBUST grey-brown predator with a
short spiny first dorsal and long second dorsal and anal; the sablefish SLIM, near-black above, with two dorsals FAR APART and a
forked tail; the chimaera a big-headed, big-eyed ratfish with a POINTED snout, WING-like pectorals, a tall spined first dorsal and
a whip tail, the lateral-line canals showing as pale lines.  Whip / rat tails keep the body still and ripple their folds.  No mouths
(rule G).  Photos: Wikimedia Commons / NOAA Fisheries / MBARI / FishBase / Fishes of Australia (26 Nov 2026).
usage: python remake_v3_sp3.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from sp_c import line
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge
from remake_v3_ms5 import ripple
from remake_v3_sp1 import paint

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def big_eye(im, cr, u, v, ring, r=1):
    """a big deep-sea eye (Khoi 26 Nov): a 2x2 SQUARE pupil with the light pixel at its top-left, the iris colour under it and at
    its left"""
    px = im.load(); x = at(cr, u); t, b = cr.prof[x]; y = int(round(t + (b - t) * v))
    for (dx, dy) in ((0, 0), (1, 0), (0, 1), (1, 1)): px[x + dx, y + dy] = A(EYE_K)
    px[x, y] = A(C(94, 4, 90))
    for (dx, dy) in ((0, 2), (1, 2), (-1, 1)): px[x + dx, y + dy] = A(ring)
    return x, y


# ------------------------------------------------------------------------------------------------ giant grenadier 72x26 (showpiece)
# photos (Albatrossia pectoralis): a big RATTAIL - a large, soft head with HUGE EYES, the body deepest just behind the head then
# tapering steadily to a POINTED tail tip (no caudal fin); a SHORT, TALL first dorsal, the second dorsal and the anal LOW and
# running all the way to the tip; LONG PECTORALS (its name); soft, flabby, MEDIUM BROWN to grey-brown, the fins darker; a small chin
# barbel.  Static body, the folds ripple.
def giant_grenadier(f):
    W, H = 72, 26
    cr = Creature(W, H)
    outline(cr, 4, 66, top=[(0, 13.4), (0.2, 12.8), (0.45, 11), (0.62, 8.4), (0.76, 6.6), (0.88, 6.8), (0.96, 8.4), (1, 11.6)],
            bot=[(0, 13.8), (0.2, 14.6), (0.45, 16.4), (0.65, 18.4), (0.8, 19.2), (0.92, 18.4), (0.98, 16.4), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (56, 16, 70) if mixed_edge(x, y, u, v, 0.72) else (46, 18, 65))
    V.mark(dots(cr, 0.3, 0.9, 0.2, 0.7, 4, 3, jit=1, seed=331), dk=-1)                               # soft scale texture
    xg = at(cr, 0.84); V.mark([(xg, y) for y in range(cr.prof[xg][0] + 3, cr.prof[xg][1] - 1)], dk=-2)   # gill cover edge
    V.apply(); finish(cr)
    mem, dk = C(40, 14, 65), C(48, 14, 65)
    fins = [fp.edge(cr, 0.68, 0.76, 7, 'triangle', lean=0.45, flut=FL[f] * 0.5),                    # short, tall first dorsal
            ripple(cr, f, 0.02, 0.62, 1.3, 0.6, waves=2.6),                                          # low second dorsal to the tip
            ripple(cr, f, 0.02, 0.66, 1.5, 0.6, waves=2.6, up=False, lag=0.8),                       # anal to the tip
            ]
    fx(fins, dict(col=mem, tip=dk, alpha=(225, 205)), *[dict(col=mem, tip=dk, rays='lines', alpha=(215, 195))] * 2)
    from finkit import pectoral_over
    xp = at(cr, 0.8); pectoral_over(cr, xp, ypos(cr, xp, 0.62), 12, 2, C(38, 14, 65), rim=C(30, 12, 65), a=230, flap=FL[f])   # the long pectoral
    im = cr.render(paired(cr, fins, f, pelvic_u=0.8))
    big_eye(im, cr, 0.92, 0.34, C(40, 30, 200), r=1)                                                 # the big eye (Khoi: one step smaller)
    xb = at(cr, 0.96); paint(im, [(xb, cr.prof[xb][1] + 1)], C(52, 14, 65), only_empty=True)          # small chin barbel
    paint(im, [(cr.x0 - 1, (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2)], C(40, 14, 65), only_empty=True)   # the pointed tip
    return im


# ------------------------------------------------------------------------------------------------ patagonian toothfish 60x22
# photos (Dissostichus eleginoides): a ROBUST, elongate predator, L/D ~4.6, a broad head with the lower jaw slightly projecting (not
# drawn), big eyes; GREY-BROWN with darker mottling, paler below; a SHORT SPINY first dorsal, a LONG second dorsal and a long anal, a
# square to slightly emarginate tail; two lateral lines.
def patagonian_toothfish(f):
    W, H = 60, 22
    cr = Creature(W, H)
    outline(cr, 7, 54, top=[(0, 9.8), (0.16, 9), (0.42, 7.2), (0.64, 6.2), (0.82, 6.4), (0.94, 7.6), (1, 9.6)],
            bot=[(0, 11.6), (0.16, 12.6), (0.42, 14.6), (0.66, 15.2), (0.86, 14.8), (0.97, 13.2), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 6, 80) if mixed_edge(x, y, u, v, 0.7) else (44, 8, 70))
    V.mark(dots(cr, 0.06, 0.9, 0.06, 0.6, 4, 3, shape=((0, 0), (1, 0)), jit=1, seed=332), dk=-2)   # darker mottling
    V.mark([(x, ypos(cr, x, 0.24)) for x in range(at(cr, 0.3), at(cr, 0.84))], dk=1)                 # upper lateral line
    V.mark([(x, ypos(cr, x, 0.52)) for x in range(at(cr, 0.06), at(cr, 0.5))], dk=1)                 # mid lateral line
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5.5, 'emarginate', bend=b),
            fp.spiny(cr, 0.64, 0.76, 4.5, every=2, valley=0.5),
            fp.edge(cr, 0.14, 0.6, 3.5, 'low', lean=0.4, flut=FL[f] * 0.6),
            fp.edge(cr, 0.14, 0.56, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=C(42, 8, 70), tip=C(50, 8, 70), alpha=(225, 205))] * 4)
    eye_at(cr, 0.9, 0.34, C(56, 30, 90))
    return cr.render(paired(cr, fins, f, pelvic_u=0.82))


# ------------------------------------------------------------------------------------------------ sablefish 56x20
# photos (Anoplopoma fimbria, black cod): SLIM and streamlined, L/D ~5, a pointed head; NEAR-BLACK to greenish-black above, slate
# grey sides, a paler belly; TWO DORSALS set well APART (a low spiny first, a second of the same size as the anal), a FORKED tail.
def sablefish(f):
    W, H = 56, 20
    cr = Creature(W, H)
    outline(cr, 7, 51, top=[(0, 9.4), (0.18, 8.6), (0.42, 6.9), (0.58, 6.4), (0.74, 6.7), (0.88, 7.6), (1, 9.2)],
            bot=[(0, 10.8), (0.18, 11.8), (0.42, 13.3), (0.58, 13.6), (0.76, 13.2), (0.9, 12.2), (1, 10.4)])   # deepest mid-body, conical head (28 Nov)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (54, 4, 235) if mixed_edge(x, y, u, v, 0.76) else ((30, 8, 170) if v < 0.42 else (42, 6, 215)))   # softer belly, no pale band (28 Nov)
    V.mark([(x, ypos(cr, x, 0.42)) for x in range(at(cr, 0.06), at(cr, 0.84))], fixed=C(30, 6, 200))   # dark line, not a pale streak                # lateral line
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.5),
            fp.spiny(cr, 0.58, 0.74, 3.5, every=2, valley=0.55),
            fp.edge(cr, 0.2, 0.34, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.34, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(30, 8, 170), tip=C(38, 8, 170), alpha=(225, 205))] * 4)
    eye_at(cr, 0.92, 0.36, C(50, 10, 200))
    return cr.render(paired(cr, fins, f, pelvic_u=0.78))


# ------------------------------------------------------------------------------------------------ pointy-nosed blue chimaera 60x24
# photos (Hydrolagus trolli): a ratfish - a BIG HEAD with HUGE EYES and a short POINTED snout, the body tapering to a long WHIP tail;
# PALE BLUE-GREY to violet-grey and smooth, the LATERAL-LINE canals as PALE wavy lines on the head and flank; LARGE WING-like
# PECTORALS; a tall triangular first dorsal with a SPINE at its front, a long LOW second dorsal running back along the tail, a low
# anal.  Static body, the folds ripple, the pectoral wings beat.
def blue_chimaera(f):
    W, H = 60, 24
    cr = Creature(W, H)
    outline(cr, 4, 55, top=[(0, 12), (0.25, 11.2), (0.5, 9.2), (0.7, 7.6), (0.84, 7), (0.94, 7.8), (1, 10)],
            bot=[(0, 12.8), (0.25, 13.6), (0.5, 15.4), (0.72, 16.6), (0.88, 16.2), (0.97, 14), (1, 11.2)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (78, 6, 260) if mixed_edge(x, y, u, v, 0.72) else (60, 10, 255))
    V.mark([(x, ypos(cr, x, 0.46 + 0.06 * math.sin(x * 0.9))) for x in range(at(cr, 0.3), at(cr, 0.86))], fixed=C(82, 6, 250))   # lateral-line canal
    xh = at(cr, 0.9); V.mark([(xh, ypos(cr, xh, 0.6)), (xh + 1, ypos(cr, xh + 1, 0.66)), (xh + 2, ypos(cr, xh + 2, 0.7))], fixed=C(82, 6, 250))
    V.apply(); finish(cr)
    mem = C(56, 10, 255)
    fins = [fp.edge(cr, 0.66, 0.76, 7, 'triangle', lean=0.5, flut=FL[f] * 0.4),                    # tall first dorsal
            ripple(cr, f, 0.04, 0.6, 1.8, 0.7, waves=2.4),                                           # low second dorsal along the tail
            ripple(cr, f, 0.04, 0.3, 1.4, 0.6, waves=2.4, up=False, lag=0.8),                        # low anal
            fp.edge(cr, 0.56, 0.78, 7, 'triangle', up=False, lean=1.1, flut=-FL[f] * 1.2)]           # the big wing pectoral, beating
    fx(fins, dict(col=mem, tip=C(64, 10, 255), alpha=(225, 205)), *[dict(col=mem, tip=C(64, 10, 255), rays='lines', alpha=(205, 185))] * 2,
       dict(col=C(62, 10, 255), tip=C(72, 8, 255), alpha=(220, 190)))
    im = cr.render(paired(cr, fins, f, pelvic_u=0.5))
    xs = at(cr, 0.76); ys = cr.prof[xs][0] - 1                                                       # the dorsal spine
    paint(im, [(xs, ys - k) for k in range(5) if ys - k >= 0], C(70, 6, 255))
    big_eye(im, cr, 0.9, 0.36, C(70, 30, 160), r=1)                                                  # the big eye (Khoi: one step smaller)
    for k in range(1, 5):                                                                            # the whip tail tip
        paint(im, [(cr.x0 - k, (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2)], C(58, 10, 255), only_empty=True)
    return im


SPECIES = {
    'sp_giant_grenadier_swim_72x26_4f.png': (giant_grenadier, 72, 26, 1),
    'sp_patagonian_toothfish_swim_60x22_4f.png': (patagonian_toothfish, 60, 22, 1),
    'sp_sablefish_swim_56x20_4f.png': (sablefish, 56, 20, 1),
    'sp_blue_chimaera_swim_60x24_4f.png': (blue_chimaera, 60, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
