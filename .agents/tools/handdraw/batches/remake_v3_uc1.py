"""Remake v3, underwater cave batch 1 (small cave fish): golden sweeper, glassy sweeper, red cardinalfish, sawcheek
cardinalfish, dwarf lionfish.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body
TRACED from photos with shapes.outline() (rule A): the small golden sweeper (slim, tapering), the HATCHET glassy sweeper (straight
back, deep keeled belly, long anal), the robust big-headed red cardinalfish with two tall dorsals, the small pale sawcheek with a
tail spot, the lionfish with huge banded fan pectorals and free dorsal spines.  The cave water is near-black: bodies keep their
value contrast against it.  Photos: Wikimedia Commons / iNaturalist / FishBase / Reef Life Survey (26 Nov 2026).
usage: python remake_v3_uc1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge

P = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ golden sweeper 32x22
# photos (Parapriacanthus ransonneti; cave mouths in dense schools): small and SLIM, L/D ~3.6, the body tapering evenly to a thin
# peduncle, a BIG eye; the head and front half GOLDEN-YELLOW, the rear translucent PINKISH; one short high dorsal mid-back, a long
# low anal, a forked tail; clear fins.
def golden_sweeper(f):
    W, H = 32, 22
    cr = Creature(W, H)
    outline(cr, 6, 28, top=[(0, 10.4), (0.2, 9.2), (0.5, 7.4), (0.72, 7), (0.88, 7.6), (1, 9.6)],
            bot=[(0, 12), (0.2, 13.2), (0.5, 14.6), (0.72, 14.6), (0.9, 13.6), (1, 11.6)])
    narrow_mouth(cr, 3, drop=-0.3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    gold, pink, belly = (76, 52, 88), (74, 22, 30), (84, 14, 60)
    V.fill(lambda x, y, u, v: belly if v > 0.76 else (gold if u > 0.5 + 0.06 * ((x + y) % 2) else pink))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 30, 85))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.5),
            fp.edge(cr, 0.5, 0.62, 4.5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.48, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.6, 3, width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=C(80, 20, 50), tip=C(84, 16, 50), alpha=(200, 180))] * 4)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ glassy sweeper 38x26
# photos (Pempheris schomburgkii; Caribbean cave ceilings): a HATCHET - a nearly STRAIGHT back and a DEEP, KEELED, curved belly
# that tapers back along a LONG ANAL fin, L/D ~2.6, a huge eye; coppery-bronze to rosy, glassy, a DARK STRIPE along the anal fin
# base; a small high dorsal set FORWARD, a forked tail.
def glassy_sweeper(f):
    W, H = 38, 26
    cr = Creature(W, H)
    outline(cr, 7, 34, top=[(0, 11), (0.2, 10.2), (0.5, 9.2), (0.75, 8.6), (0.9, 8.8), (1, 10.4)],
            bot=[(0, 12.6), (0.2, 14.4), (0.45, 17), (0.65, 19.2), (0.8, 19), (0.92, 16.4), (1, 12.8)])
    narrow_mouth(cr, 3, drop=-0.4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -2, -1), frac=0.44)
    back, flank, belly = (54, 30, 50), (66, 28, 45), (78, 18, 40)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.28 else flank))
    V.mark([(x, cr.prof[x][1] - 1) for x in range(at(cr, 0.06), at(cr, 0.62))], fixed=C(26, 14, 40))   # dark anal-base stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(72, 22, 50))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.5),
            fp.edge(cr, 0.62, 0.74, 5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.04, 0.6, 3, 'falcate', up=False, lean=0.3, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.72, 3, width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=C(62, 24, 45), tip=C(68, 20, 45), alpha=(200, 180))] * 4)
    fins[2]['fx'].update(col=C(30, 14, 40), tip=C(62, 24, 45), tip_from=0.3)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ red cardinalfish 34x22
# photos (Apogon imberbis, Mediterranean cave cardinalfish): ROBUST, L/D ~2.8, a BIG HEAD with a big mouth and a huge eye with two
# pale lines through it; ORANGE-RED all over, a dark spot or two at the tail base; TWO separate TALL dorsals, a short anal, an
# emarginate tail; red fins.
def red_cardinalfish(f):
    W, H = 34, 22
    cr = Creature(W, H)
    outline(cr, 6, 30, top=[(0, 9.8), (0.16, 8.8), (0.42, 7.2), (0.66, 6.8), (0.84, 7.2), (0.95, 8.6), (1, 10)],
            bot=[(0, 12.4), (0.16, 13.6), (0.42, 15), (0.7, 15.2), (0.88, 14.6), (0.97, 13.2), (1, 11.6)])
    narrow_mouth(cr, 4, drop=-0.2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (50, 52, 34), (58, 50, 38), (68, 34, 45)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.78) else (back if v < 0.3 else flank))
    x = at(cr, 0.04); V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5))], fixed=C(24, 16, 30))   # tail-base spot
    xe = at(cr, 0.86); V.mark([(xe - 2, ypos(cr, xe - 2, 0.3)), (xe + 2, ypos(cr, xe + 2, 0.46))], fixed=C(80, 20, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(66, 30, 40))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'emarginate', bend=b * 0.8),
            fp.edge(cr, 0.56, 0.68, 5, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.3, 0.44, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.24, 0.38, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.64, 3, width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=C(52, 50, 34), tip=C(58, 46, 34), alpha=(214, 196))] * 5)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ sawcheek cardinalfish 28x20
# photos (Apogon quadrisquamatus; Caribbean crevices): SMALL and slimmer than the red cardinal, L/D ~3.3, a big eye; PALE PINK-SILVER
# and translucent with fine dark specks, a DUSKY SADDLE / SPOT at the tail base, a faint dark line from the eye; two dorsals, a
# forked tail; clear fins.
def sawcheek_cardinalfish(f):
    W, H = 28, 20
    cr = Creature(W, H)
    outline(cr, 5, 25, top=[(0, 9.2), (0.2, 8.4), (0.5, 7), (0.72, 6.8), (0.9, 7.4), (1, 8.8)],
            bot=[(0, 11), (0.2, 12), (0.5, 13.2), (0.75, 13), (0.92, 12.2), (1, 10.8)])
    narrow_mouth(cr, 3, drop=-0.2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (70, 16, 20), (80, 12, 20), (86, 8, 30)
    V.fill(lambda x, y, u, v: belly if v > 0.76 else (back if v < 0.3 else flank))
    V.mark(dots(cr, 0.08, 0.8, 0.05, 0.6, 2, 2, seed=131), dk=-1)
    V.mark(vbar(cr, 0.04, 0.05, 0.75, w=2), fixed=C(34, 10, 20))                                      # tail-base saddle
    V.mark([(at(cr, 0.92) - k, ypos(cr, at(cr, 0.92) - k, 0.42)) for k in range(3)], dk=-3)            # line back from the eye
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(74, 16, 30))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4.5, 'forked', bend=b, fork=0.45),
            fp.edge(cr, 0.58, 0.68, 4, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.34, 0.46, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.26, 0.4, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(82, 10, 20), tip=C(86, 8, 20), alpha=(190, 170))] * 4)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ dwarf lionfish 36x24
# photos (Dendrochirus zebra; cave ledges): a stocky scorpionfish, a big head with small fleshy TENTACLES over the eye; RED-BROWN with
# pale cream VERTICAL BANDS; HUGE FAN-like PECTORALS spread like wings, banded with dark rays and a pale web; a tall dorsal of FREE
# SPINES (banded) in front, a rounded soft dorsal, anal and tail with dark spots.
def dwarf_lionfish(f):
    W, H = 36, 26
    cr = Creature(W, H)
    outline(cr, 7, 31, top=[(0, 10.6), (0.16, 10), (0.42, 8.6), (0.66, 8), (0.84, 8.2), (0.95, 9.2), (1, 10.6)],
            bot=[(0, 12.8), (0.16, 14), (0.42, 15.4), (0.7, 15.6), (0.88, 15), (0.97, 13.8), (1, 12.4)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    body_c, band = (40, 34, 35), (78, 16, 70)
    V.fill(lambda x, y, u, v: (70, 18, 60) if v > 0.82 else body_c)
    for u in (0.12, 0.28, 0.44, 0.6, 0.76): V.mark(vbar(cr, u, 0.0, 0.85), fixed=C(*band))            # pale bands
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(60, 30, 40))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.46, 0.8, 6, every=2, valley=0.25, lean=0.3),
            fp.edge(cr, 0.16, 0.44, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.34, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    dk = C(30, 30, 35)
    fx(fins, dict(col=C(70, 16, 60), tip=C(74, 14, 60), spots=(dk, 2, 2, 1)),
       dict(col=C(72, 14, 60), tip=C(48, 30, 35), bands=(C(40, 32, 35), 2), alpha=(220, 200)),
       dict(col=C(70, 16, 60), tip=C(74, 14, 60), spots=(dk, 2, 2, 1)), dict(col=C(70, 16, 60), tip=C(74, 14, 60), spots=(dk, 2, 2, 1)))
    im = cr.render(paired(cr, fins, f, pect=False))
    # the huge fan pectoral, painted OVER the flank: rays fanning from behind the head back and down past the belly, each ray
    # banded dark red-brown / pale cream, a pale web between rays; it opens and closes 1 step with the frame
    px = im.load()
    xp, yp = at(cr, 0.72), ypos(cr, at(cr, 0.72), 0.7)
    web, ray, ray2 = P(C(74, 14, 60), 215), P(C(36, 30, 35)), P(C(54, 30, 35))
    paint = {}
    for k in range(13):                                                                              # fill the web first
        ang = math.radians(192 + k * 7 + FL[f] * 5)
        for r in range(1, 12 - abs(k - 6) // 2):
            paint[(int(round(xp + r * math.cos(ang))), int(round(yp - r * 0.85 * math.sin(ang))))] = web
    for k in range(0, 13, 3):                                                                        # banded rays on top
        ang = math.radians(192 + k * 7 + FL[f] * 5)
        for r in range(1, 12 - abs(k - 6) // 2):
            paint[(int(round(xp + r * math.cos(ang))), int(round(yp - r * 0.85 * math.sin(ang))))] = ray if (r // 2) % 2 == 0 else ray2
    for (x, y), c in paint.items():
        if 0 <= x < W and 0 <= y < H: px[x, y] = c
    xe = at(cr, 0.88); te = cr.prof[xe][0]
    for (x, y) in ((xe, te - 1), (xe + 1, te - 2)):                                                   # tentacle over the eye
        if 0 <= y < H and px[x, y][3] == 0: px[x, y] = P(C(70, 18, 60))
    return im


SPECIES = {
    'uc_golden_sweeper_swim_32x22_4f.png': (golden_sweeper, 32, 22, 1),
    'uc_glassy_sweeper_swim_38x26_4f.png': (glassy_sweeper, 38, 26, 1),
    'uc_red_cardinalfish_swim_34x22_4f.png': (red_cardinalfish, 34, 22, 1),
    'uc_sawcheek_cardinalfish_swim_28x20_4f.png': (sawcheek_cardinalfish, 28, 20, 1),
    'uc_dwarf_lionfish_swim_36x26_4f.png': (dwarf_lionfish, 36, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
