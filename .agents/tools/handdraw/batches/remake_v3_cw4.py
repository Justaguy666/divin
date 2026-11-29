"""Remake v3, cold water batch 4 (the cod family): atlantic cod (the showpiece, 72), haddock, pollock, ling.  Rendering: volume.py,
checked against creature_style_standard.md; fins by paired.py.  Every body TRACED from photos with shapes.outline() (rule A), each
its own build and different from the cw1 poor cod and the uc forkbeard / brotulas: the HEAVY deep-bellied cod with leopard spots and a chin barbel; the haddock with a TALL POINTED first dorsal, a BLACK lateral line and the dark
thumbprint; the slim POINTED pollock with the lower jaw jutting, no barbel and a curved dark lateral line; the LONG low ling with a
short first dorsal and long white-edged second dorsal and anal.  Three dorsals and two anals on the cod, haddock and pollock.  No
mouths (rule G).  Photos: Wikimedia Commons / iNaturalist / FishBase / Seasearch (26 Nov 2026).
usage: python remake_v3_cw4.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def gadoid_fins(cr, f, d1, d2, d3, a1, a2, tail, h=(5, 4, 4, 3.5, 3.5), d1kind='rounded'):
    """three dorsals and two anals (cod / haddock / pollock), each fin its own span"""
    b = BEND[f]
    return [fp.tail(cr, *tail, bend=b),
            fp.edge(cr, *d1, h[0], d1kind, lean=0.45, flut=FL[f] * 0.5),
            fp.edge(cr, *d2, h[1], 'rounded', lean=0.5, flut=FL[f] * 0.7),
            fp.edge(cr, *d3, h[2], 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, *a1, h[3], 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.7),
            fp.edge(cr, *a2, h[4], 'rounded', up=False, lean=0.5, flut=-FL[f])]


def lateral(cr, u0, u1, v0, v1, arch=0.0):
    """lateral line points: from v0 at the head to v1 at the tail, bowed upward over the pectoral by `arch`"""
    pts = []
    for x in range(at(cr, u0), at(cr, u1)):
        t = (x - at(cr, u0)) / max(1, at(cr, u1) - at(cr, u0))
        bow = arch * max(0, 1 - abs(t - 0.75) / 0.25)
        pts.append((x, ypos(cr, x, v0 + (v1 - v0) * t - bow)))
    return pts


# ------------------------------------------------------------------------------------------------ atlantic cod 72x30 (showpiece)
# photos (Gadus morhua): HEAVY, L/D ~3.6, a big head, a deep rounded belly, the back arched; OLIVE-BROWN to greenish, densely
# LEOPARD-SPOTTED with small dark spots, a WHITE belly (the pale lateral line is left out: Khoi 26 Nov); three rounded
# dorsals, two anals, a CHIN BARBEL, a square tail.
def atlantic_cod(f):
    W, H = 72, 30
    cr = Creature(W, H)
    outline(cr, 9, 64, top=[(0, 13.4), (0.12, 12.4), (0.38, 9.4), (0.6, 7.6), (0.78, 7.6), (0.92, 9), (1, 12.4)],
            bot=[(0, 15.6), (0.14, 17), (0.38, 20.6), (0.62, 22), (0.82, 21), (0.94, 18.6), (1, 15.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (50, 26, 100), (60, 24, 95), (86, 6, 90)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.66) else (back if v < 0.34 else flank))
    V.mark(dots(cr, 0.04, 0.9, 0.06, 0.62, 3, 2, jit=1, seed=241), dk=-3)                            # leopard spots
    # no pale lateral line: that streak was the old cw style (Khoi 26 Nov)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(58, 22, 95))
    xb = at(cr, 0.94); barbel(cr, (xb, cr.prof[xb][1]), [(0, 1), (-1, 3)], C(62, 16, 90), sway=FL[f] * 0.5)
    fins = gadoid_fins(cr, f, (0.62, 0.76), (0.4, 0.58), (0.16, 0.36), (0.38, 0.58), (0.14, 0.34), (7, 6.5, 'truncate'),
                       h=(6, 5, 4.5, 4.5, 4))
    fx(fins, *[dict(col=C(52, 24, 100), tip=C(60, 22, 100), alpha=(222, 202))] * 6)
    return cr.render(paired(cr, fins, f, pelvic_u=0.84))


# ------------------------------------------------------------------------------------------------ haddock 60x26
# photos (Melanogrammus aeglefinus): a cod build but SLIMMER, L/D ~4, a smaller head; DARK PURPLE-GREY back, SILVER-grey sides, white
# belly, a BLACK LATERAL LINE, a big dark BLOTCH above the pectoral (the devil's thumbprint); the FIRST DORSAL TALL and POINTED; a
# small chin barbel; a slightly concave tail.
def haddock(f):
    W, H = 60, 26
    cr = Creature(W, H)
    outline(cr, 8, 53, top=[(0, 11.6), (0.14, 10.8), (0.38, 8.4), (0.55, 7.6), (0.72, 8.0), (0.86, 9.2), (0.95, 10.6), (1, 11.8)],
            bot=[(0, 13.4), (0.14, 14.6), (0.38, 16.8), (0.55, 17.4), (0.74, 16.8), (0.88, 15.4), (1, 13.2)])   # deepest under d1, tapered head (28 Nov)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (40, 12, 300), (70, 5, 280), (90, 3, 260)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.68) else (back if v < 0.36 else flank))
    V.mark(lateral(cr, 0.04, 0.84, 0.5, 0.36), fixed=C(16, 6, 290))                                  # black lateral line
    xt = at(cr, 0.74); yt = ypos(cr, xt, 0.48)
    V.mark([(xt + dx, yt + dy) for dx in range(-1, 2) for dy in range(0, 2)] + [(xt, yt + 2)], fixed=C(16, 6, 290))   # thumbprint
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(70, 6, 280))
    xb = at(cr, 0.95); barbel(cr, (xb, cr.prof[xb][1]), [(0, 1)], C(70, 5, 280))
    fins = gadoid_fins(cr, f, (0.62, 0.74), (0.4, 0.56), (0.18, 0.36), (0.38, 0.58), (0.16, 0.34), (6, 5.5, 'emarginate'),
                       h=(7.5, 4.5, 4, 4, 3.5), d1kind='triangle')
    fx(fins, *[dict(col=C(38, 10, 300), tip=C(46, 10, 300), alpha=(222, 202))] * 6)
    return cr.render(paired(cr, fins, f, pelvic_u=0.84))


# ------------------------------------------------------------------------------------------------ pollock 60x24
# photos (Pollachius pollachius, pollack): STREAMLINED, L/D ~4.4, a POINTED head with the LOWER JAW JUTTING past the upper, NO barbel;
# GOLDEN-OLIVE to bronze back, silvery-gold sides, a DARK LATERAL LINE CURVED UP over the pectoral; three dorsals, two anals, a
# slightly forked tail.
def pollock(f):
    W, H = 60, 24
    cr = Creature(W, H)
    outline(cr, 8, 54, top=[(0, 10.8), (0.14, 10.2), (0.4, 8.4), (0.55, 7.6), (0.72, 8.0), (0.86, 9.0), (0.95, 10.2), (1, 11.0)],
            bot=[(0, 12.4), (0.14, 13.4), (0.4, 15.2), (0.55, 15.6), (0.74, 15.0), (0.88, 14.0), (1, 12.2)])   # deepest mid-body, pointed head (28 Nov)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (52, 30, 95), (74, 16, 85), (88, 6, 85)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.7) else (back if v < 0.38 else flank))
    V.mark(lateral(cr, 0.04, 0.84, 0.46, 0.3, arch=0.16), fixed=C(28, 16, 90))                       # dark curved lateral line
    V.apply(); finish(cr)
    pass  # jutting lower jaw removed (rule G: no projecting lower jaw) - was: cr.extra += [(cr.x1 + 1, b, A(C(46, 20, 90))), (cr.x1 + 1, b - 1, A(C(62, 18, 90)))]   # jutting lower jaw
    eye_at(cr, 0.9, 0.34, C(72, 18, 90))
    fins = gadoid_fins(cr, f, (0.62, 0.74), (0.4, 0.58), (0.18, 0.36), (0.38, 0.6), (0.16, 0.34), (6, 5.5, 'forked'),
                       h=(5, 4.5, 4, 4, 3.5))
    fins[0] = fp.tail(cr, 6, 5.5, 'forked', bend=BEND[f], fork=0.3)
    fx(fins, *[dict(col=C(50, 26, 95), tip=C(58, 24, 95), alpha=(222, 202))] * 6)
    return cr.render(paired(cr, fins, f, pelvic_u=0.84))


# ------------------------------------------------------------------------------------------------ ling 64x18
# photos (Molva molva): LONG and low, L/D ~7, a broad head with a CHIN BARBEL; MOTTLED BROWN and olive with a marbled look, a paler
# belly; a SHORT first dorsal with a DARK SPOT at its rear, a LONG second dorsal and a long anal, both EDGED WHITE, a small rounded
# tail with a white edge.
def ling(f):
    W, H = 64, 18
    cr = Creature(W, H)
    outline(cr, 5, 58, top=[(0, 8.4), (0.2, 7.6), (0.5, 6), (0.78, 5.4), (0.92, 5.8), (1, 7.4)],
            bot=[(0, 9.6), (0.2, 10.6), (0.5, 12), (0.8, 12.2), (0.94, 11.4), (1, 9.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (42, 22, 85), (48, 20, 82), (58, 14, 80)                                     # 28 Nov recheck: no pale band
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.76) else (back if v < 0.4 else flank))
    V.mark(dots(cr, 0.04, 0.9, 0.08, 0.66, 4, 2, shape=((0, 0), (1, 0)), jit=1, seed=244), dk=-2)    # marbling
    V.mark(dots(cr, 0.1, 0.86, 0.15, 0.6, 5, 3, jit=1, seed=245), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.3, C(56, 20, 85))
    xb = at(cr, 0.96); barbel(cr, (xb, cr.prof[xb][1]), [(0, 1), (-1, 2)], C(62, 14, 80), sway=FL[f] * 0.5)
    b = BEND[f]
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.7),
            fp.edge(cr, 0.72, 0.82, 3.5, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.06, 0.68, 3.5, 'low', lean=0.4, flut=FL[f] * 0.6),
            fp.edge(cr, 0.06, 0.6, 3.5, 'low', up=False, lean=0.4, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=C(44, 20, 85), tip=C(70, 8, 85), tip_from=0.72, alpha=(222, 204))] * 4)    # 27 Nov audit: the white fin edge read as a halo
    fins[1]['fx'].update(tip=C(50, 20, 85), tip_from=1.0)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.88))
    px = im.load(); xs = at(cr, 0.72); y = cr.prof[xs][0] - 1                                         # dark spot at the rear of D1
    for (dx, dy) in ((0, 0), (1, 0), (0, -1)):
        if px[xs + dx, y + dy][3]: px[xs + dx, y + dy] = A(C(16, 8, 60))
    return im


SPECIES = {
    'cw_atlantic_cod_swim_72x30_4f.png': (atlantic_cod, 72, 30, 1),
    'cw_haddock_swim_60x26_4f.png': (haddock, 60, 26, 1),
    'cw_pollock_swim_60x24_4f.png': (pollock, 60, 24, 1),
    'cw_ling_swim_64x18_4f.png': (ling, 64, 18, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
