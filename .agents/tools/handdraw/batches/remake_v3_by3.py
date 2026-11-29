"""Remake v3, bayou batch 3 (sunfishes and crappie): bantam sunfish, bluegill, redear sunfish, flier, warmouth, white crappie.
Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body is TRACED from photos with
shapes.outline() (no shared disc template, rule A: never start from an approved species' build) so the six differ in build: the
small chunky bantam, the round deep bluegill, the longer redear with long pointed pectorals, the round small-headed flier with
a dorsal and anal of equal size, the thick big-mouthed warmouth, the humped crappie with a dipped forehead and fins set far back.
Photos: Wikimedia Commons / iNaturalist / NANFA / FishBase (26 Nov 2026); render refs: approved ms pumpkinseed, fs longear,
cs redbreast (how a deep sunfish is shaded, not their shape).
usage: python remake_v3_by3.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge


def ear(V, cr, u, v, n, col, rim=None):
    """an ear flap (opercular tab) at body fraction (u, v): n px long pointing back, 2 rows; optional rim colour at its tip"""
    xe = at(cr, u); ye = ypos(cr, xe, v)
    V.mark([(xe - k, ye) for k in range(n)] + [(xe - k, ye + 1) for k in range(n - 1)], fixed=col)
    if rim: V.mark([(xe - n, ye), (xe - n + 1, ye + 1)], fixed=rim)


def sfins(cr, f, tail=(6, 6, 'emarginate'), spiny=(0.44, 0.72, 4), soft=(0.2, 0.44, 5), anal=(0.16, 0.36, 5), pelv=(0.62, 5),
          pect=None, anal_spiny=False):
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], tail[2], bend=b * 0.7),
            fp.spiny(cr, spiny[0], spiny[1], spiny[2], every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, soft[0], soft[1], soft[2], 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, pelv[0], pelv[1], width=3, angle=38, flut=FL[f])]
    if pect: fins.append(fp.blade(cr, pect[0], pect[1], width=2, angle=pect[2], flut=-FL[f]))
    return fins


# ------------------------------------------------------------------------------------------------ bantam sunfish 30x24
# photos (Lepomis symmetricus; swampy bayou ponds): a SMALL CHUNKY sunfish, L/D ~2.1, a short rounded head and a small mouth;
# olive-green to brown, scattered small DARK SPOTS, a black ear flap with a thin pale edge, a big dark SPOT at the rear base of the
# soft dorsal (pale-ringed); dusky olive fins, a rounded tail.
def bantam_sunfish(f):
    W, H = 30, 24
    cr = Creature(W, H)
    outline(cr, 6, 26, top=[(0, 9.8), (0.15, 8.2), (0.4, 6.2), (0.62, 5.8), (0.8, 6.6), (0.93, 8.6), (1, 10.8)],
            bot=[(0, 13.4), (0.15, 15), (0.42, 16.6), (0.64, 16.6), (0.82, 15.6), (0.94, 14), (1, 12.4)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -2, -1), frac=0.45)
    back, flank, belly = (46, 24, 115), (56, 24, 105), (68, 22, 90)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.22 else flank))
    V.mark(dots(cr, 0.08, 0.76, 0.18, 0.7, 3, 3, jit=1, seed=81), dk=-4)                              # dark spots
    ear(V, cr, 0.78, 0.4, 3, C(14, 4, 200), rim=C(74, 14, 100))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(52, 30, 60))
    fins = sfins(cr, f, tail=(5, 5, 'rounded'), spiny=(0.46, 0.72, 3), soft=(0.2, 0.46, 4), anal=(0.18, 0.38, 4), pelv=(0.62, 4))
    d = C(44, 20, 110)
    fx(fins, *[dict(col=d, tip=C(52, 18, 110))] * 3, dict(col=d, tip=C(52, 18, 110)), dict(col=d, tip=C(52, 18, 110), rays='none'))
    im = cr.render(paired(cr, fins, f)); px = im.load()
    x = at(cr, 0.24); y = cr.prof[x][0] - 2                                                           # the dorsal spot
    for (dx, dy, c) in ((0, 0, C(16, 6, 100)), (1, 0, C(16, 6, 100)), (0, 1, C(16, 6, 100)), (-1, 0, C(70, 30, 80)), (2, 0, C(70, 30, 80))):
        if px[x + dx, y + dy][3]: px[x + dx, y + dy] = tuple(int(v) for v in c[:3]) + (255,)
    return im


# ------------------------------------------------------------------------------------------------ bluegill 40x30
# photos (Lepomis macrochirus; everywhere): a ROUND, very deep, thin disc, L/D ~1.9, a SMALL mouth; olive-blue with 5-7 DUSKY
# VERTICAL BARS, a yellow-orange breast, a BLUE sheen on the lower cheek and chin, an all-BLACK ear flap (no pale rim), a dark BLOTCH
# at the rear base of the soft dorsal; olive fins, the soft dorsal and anal with a dusky edge.
def bluegill(f):
    W, H = 40, 30
    cr = Creature(W, H)
    outline(cr, 8, 35, top=[(0, 12.6), (0.12, 10.2), (0.36, 7.2), (0.56, 6.6), (0.76, 7.4), (0.9, 9.8), (1, 13.4)],
            bot=[(0, 16.4), (0.14, 19), (0.38, 21.8), (0.6, 21.6), (0.8, 19.8), (0.94, 17.2), (1, 15)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1), frac=0.45)
    back, flank, breast = (48, 22, 160), (58, 20, 150), (72, 46, 80)
    V.fill(lambda x, y, u, v: breast if mixed_edge(x, y, u, v, 0.72 + 0.32 * max(0.0, (0.62 - u) / 0.4)) else (back if v < 0.22 else flank))   # Khoi 28 Nov: the zone tapers out, no vertical cut
    for u in (0.16, 0.28, 0.4, 0.52, 0.64): V.mark(vbar(cr, u, 0.08, 0.7, w=2), dk=-3)                # dusky bars
    xc = at(cr, 0.92); V.mark([(xc, ypos(cr, xc, 0.7)), (xc - 1, ypos(cr, xc - 1, 0.74)), (xc + 1, ypos(cr, xc + 1, 0.66))],
                              fixed=C(54, 34, 250))                                                      # blue chin
    ear(V, cr, 0.8, 0.4, 4, C(12, 4, 250))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(46, 30, 60))
    fins = sfins(cr, f, tail=(6, 6, 'emarginate'), spiny=(0.44, 0.74, 4.5), soft=(0.18, 0.44, 6), anal=(0.14, 0.38, 5.5),
                 pelv=(0.64, 5))
    d = C(50, 20, 130)
    fx(fins, dict(col=d, tip=C(56, 18, 130)), dict(col=d, tip=C(56, 18, 130)), dict(col=d, tip=C(34, 12, 130), tip_from=0.7),
       dict(col=d, tip=C(34, 12, 130), tip_from=0.7), dict(col=C(56, 22, 130), tip=C(60, 20, 130), rays='none'))
    im = cr.render(paired(cr, fins, f)); px = im.load()
    x = at(cr, 0.22); y = cr.prof[x][0] - 2                                                           # soft-dorsal blotch
    for (dx, dy) in ((0, 0), (1, 0), (0, 1), (1, 1), (-1, 1)):
        if px[x + dx, y + dy][3]: px[x + dx, y + dy] = tuple(int(v) for v in C(18, 6, 130)[:3]) + (255,)
    return im


# ------------------------------------------------------------------------------------------------ redear sunfish 42x30
# photos (Lepomis microlophus, "shellcracker"): LONGER and less round than the bluegill, L/D ~2.4, a small mouth; plain olive-gold
# speckled darker, a yellow belly, a black ear flap with a bright RED-ORANGE RIM at its tip; very LONG POINTED PECTORALS; no dorsal
# blotch; plain olive fins.
def redear_sunfish(f):
    W, H = 42, 30
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 13), (0.14, 11), (0.4, 8.2), (0.6, 8), (0.8, 8.8), (0.92, 10.8), (1, 13.6)],
            bot=[(0, 16.6), (0.16, 18.8), (0.42, 20.8), (0.66, 20.4), (0.84, 18.8), (0.95, 17), (1, 15.4)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, belly = (54, 28, 95), (66, 30, 90), (78, 40, 88)
    V.fill(lambda x, y, u, v: belly if (u > 0.3 and mixed_edge(x, y, u, v, 0.74)) else (back if v < 0.24 else flank))
    V.mark(dots(cr, 0.08, 0.78, 0.12, 0.68, 2, 3, jit=1, seed=82), dk=-2)                             # fine speckles
    ear(V, cr, 0.8, 0.4, 4, C(14, 4, 250), rim=C(56, 60, 36))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(50, 26, 70))
    fins = sfins(cr, f, tail=(6, 6, 'emarginate'), spiny=(0.44, 0.74, 4), soft=(0.2, 0.44, 5), anal=(0.16, 0.36, 4.5), pelv=(0.64, 4),
                 pect=(0.72, 8, 28))
    d = C(56, 24, 95)
    fx(fins, *[dict(col=d, tip=C(62, 22, 95))] * 4, dict(col=C(64, 30, 90), tip=C(68, 26, 90), rays='none'),
       dict(col=C(70, 20, 95), tip=C(76, 16, 95), rays='lines', alpha=(200, 170)))
    return cr.render(paired(cr, fins, f, pect=False))


# ------------------------------------------------------------------------------------------------ flier 38x30
# photos (Centrarchus macropterus; tannin swamps): a ROUND deep body, L/D ~2, a SMALL HEAD and a small upturned mouth; grey-olive
# with ROWS OF DARK SPOTS along the scale rows (broken lines), a dark TEARDROP under the eye; the DORSAL and ANAL fins BIG and
# nearly mirror-equal (many spines in both), dark-mottled; young with a red-ringed eyespot on the soft dorsal.
def flier(f):
    W, H = 38, 30
    cr = Creature(W, H)
    outline(cr, 8, 33, top=[(0, 12.4), (0.14, 9.8), (0.38, 7), (0.58, 7), (0.76, 8.4), (0.9, 10.6), (1, 12.8)],
            bot=[(0, 16.6), (0.14, 19.2), (0.4, 21.6), (0.6, 21.2), (0.8, 19), (0.92, 16.6), (1, 14.4)])
    narrow_mouth(cr, 2, drop=-0.4)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, belly = (52, 12, 110), (64, 12, 100), (76, 10, 95)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.76) else (back if v < 0.22 else flank))
    for v in (0.2, 0.32, 0.44, 0.56, 0.68):                                                           # rows of spots
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.06), at(cr, 0.8)) if (x + int(v * 20)) % 3 == 0], fixed=C(28, 10, 90))
    xe = at(cr, 0.88); V.mark([(xe, ypos(cr, xe, v)) for v in (0.5, 0.62, 0.74)], fixed=C(22, 8, 90))   # teardrop
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(56, 30, 50))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.4, 0.72, 5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.16, 0.42, 6, 'rounded', lean=0.6, flut=FL[f]),
            fp.spiny(cr, 0.36, 0.52, 4, every=2, valley=0.6, lean=0.3, kind='low') if False else
            fp.edge(cr, 0.14, 0.5, 6, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 4, width=3, angle=38, flut=FL[f])]
    m = C(56, 12, 100); dk = C(30, 10, 90)
    fx(fins, dict(col=m, tip=C(62, 10, 100), spots=(dk, 2, 2, 1)), dict(col=m, tip=C(62, 10, 100), spots=(dk, 2, 2, 1)),
       dict(col=m, tip=C(62, 10, 100), spots=(dk, 2, 2, 1)), dict(col=m, tip=C(62, 10, 100), spots=(dk, 2, 2, 1)),
       dict(col=m, tip=C(62, 10, 100), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ warmouth 40x28
# photos (Lepomis gulosus; weedy bayous): a THICK bass-like sunfish, L/D ~2.5, a BIG HEAD with a BIG MOUTH reaching under the eye, a
# RED eye; brown-olive heavily MOTTLED with dark blotches, 3-4 dark LINES RADIATING BACK FROM THE EYE across the cheek, a short
# dark ear flap; brown fins with dark spots in rows.
def warmouth(f):
    W, H = 40, 28
    cr = Creature(W, H)
    outline(cr, 8, 36, top=[(0, 12), (0.14, 10.6), (0.4, 8.6), (0.62, 8.2), (0.82, 8.6), (0.94, 10.2), (1, 12.4)],
            bot=[(0, 15.4), (0.16, 17.4), (0.44, 19.6), (0.7, 19.8), (0.88, 19), (0.97, 17.4), (1, 15.4)])
    narrow_mouth(cr, 4, drop=-0.2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, belly = (40, 24, 70), (50, 26, 72), (68, 24, 80)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.76) else (back if v < 0.22 else flank))
    random.seed(83)
    blot = []
    for _ in range(10):
        u, v = random.uniform(0.06, 0.74), random.uniform(0.1, 0.66); x = at(cr, u); y = ypos(cr, x, v)
        blot += [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1), (x + 2, y)]
    V.mark(blot, fixed=C(28, 14, 70))                                                                 # dark mottling
    for k, dv in enumerate((0.42, 0.54, 0.66)):                                                       # lines from the eye
        x0 = at(cr, 0.88)
        V.mark([(x0 - j, ypos(cr, x0 - j, dv + 0.03 * j)) for j in range(4 + k)], fixed=C(26, 12, 60))
    ear(V, cr, 0.78, 0.4, 3, C(18, 8, 60))
    V.apply(); finish(cr)
    set_eye(cr, 0.91, 3, C(46, 56, 34))
    fins = sfins(cr, f, tail=(6, 6, 'rounded'), spiny=(0.44, 0.74, 4), soft=(0.2, 0.44, 5), anal=(0.16, 0.38, 4.5), pelv=(0.66, 4))
    m, dk = C(44, 22, 70), C(26, 12, 65)
    fx(fins, *[dict(col=m, tip=C(50, 20, 70), spots=(dk, 2, 2, 1))] * 4, dict(col=m, tip=C(50, 20, 70), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ white crappie 44x30
# photos (Pomoxis annularis; open bayou water): COMPRESSED and DEEP at the dorsal with a HUMPED back and a DIPPED (concave) forehead
# over a BIG UPTURNED MOUTH; silvery-white with a faint olive back and 6-9 faint dusky VERTICAL BARS; the DORSAL (short spiny part,
# starting far back) and the ANAL BIG and nearly equal, set far back opposite each other; the dorsal, anal and tail with rows of
# dusky spots.
def white_crappie(f):
    W, H = 44, 30
    cr = Creature(W, H)
    outline(cr, 8, 40, top=[(0, 13.4), (0.14, 11.4), (0.36, 8.6), (0.52, 7.8), (0.66, 8.2), (0.8, 9.8), (0.88, 11.2), (0.94, 11.6), (1, 13.4)],
            bot=[(0, 16.6), (0.16, 18.8), (0.42, 21.2), (0.62, 21), (0.8, 19.6), (0.94, 17.6), (1, 15.6)])
    narrow_mouth(cr, 4, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45)
    back, flank, belly = (66, 16, 120), (80, 6, 140), (88, 4, 110)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.78) else (back if v < 0.24 + hd(u) else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    for u in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7): V.mark(vbar(cr, u, 0.06, 0.62), dk=-3)              # faint bars
    V.mark(dots(cr, 0.08, 0.7, 0.1, 0.5, 3, 3, seed=84), dk=-2)
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 4, C(70, 10, 120))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.38, 0.5, 4, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.12, 0.38, 6.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.1, 0.42, 6.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 4, width=3, angle=38, flut=FL[f])]
    m, dk = C(76, 8, 130), C(46, 10, 120)
    fx(fins, *[dict(col=m, tip=C(82, 6, 130), spots=(dk, 2, 2, 1))] * 4, dict(col=m, tip=C(82, 6, 130), rays='none'))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'by_bantam_sunfish_swim_30x24_4f.png': (bantam_sunfish, 30, 24, 1),
    'by_bluegill_swim_40x30_4f.png': (bluegill, 40, 30, 1),
    'by_redear_sunfish_swim_42x30_4f.png': (redear_sunfish, 42, 30, 1),
    'by_flier_swim_38x30_4f.png': (flier, 38, 30, 1),
    'by_warmouth_swim_40x28_4f.png': (warmouth, 40, 28, 1),
    'by_white_crappie_swim_44x30_4f.png': (white_crappie, 44, 30, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
