"""Remake v3, underwater cave batch 3 (mid-size cave fish, all <= 46 px per the uc size plan): atlantic spadefish, yellowtail
snapper, brown meagre, forkbeard, black cave brotula, cuban cave cusk eel.  Rendering: volume.py; fins by paired.py.  Every body
TRACED from photos with shapes.outline() (rule A) and compared with the approved fish of the same kind: the round DISC spadefish
with black bars and tall swept-back fin lobes, the torpedo snapper with a yellow stripe and forked yellow tail, the humped bronze
meagre, the cod-like forkbeard with two thread pelvic rays, the deep-fronted velvet-black brotula with an eye, the blind pale
flat-headed cusk eel.  Sizes: spadefish 50x50 -> 42x40, snapper 60x28 -> 46x22, meagre 58x30 -> 46x24, forkbeard 54x24 -> 46x20,
black brotula 52x22 -> 46x18, cusk eel 48x20 -> 46x16.  Photos: Wikimedia Commons / iNaturalist / FishBase (26 Nov 2026).
usage: python remake_v3_uc3.py  -> sheets in hd_paths.OUT"""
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


def paint(im, pts, col, a=255, only_empty=True):
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and (not only_empty or px[x, y][3] == 0): px[x, y] = P(col, a)


# ------------------------------------------------------------------------------------------------ atlantic spadefish 42x40
# photos (Chaetodipterus faber; wrecks and cave mouths): a ROUND compressed DISC, as deep as long, a blunt head with a small mouth;
# silver-grey with 4-6 BLACK VERTICAL BARS (the first through the eye); the soft dorsal and anal with TALL pointed front LOBES swept
# back, a short spiny dorsal in front, an emarginate tail; dusky fins.
def atlantic_spadefish(f):
    W, H = 42, 40
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 17), (0.12, 14), (0.36, 9.4), (0.58, 8), (0.78, 9), (0.92, 12.4), (1, 17)],
            bot=[(0, 22), (0.12, 25), (0.36, 30.2), (0.6, 31.6), (0.8, 30.6), (0.94, 27), (1, 22)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (78, 4, 220) if v > 0.8 else (70, 4, 220))
    for u in (0.2, 0.42, 0.64, 0.88): V.mark(vbar(cr, u, 0.0, 1.0, w=2), fixed=C(18, 4, 220))         # black bars
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(60, 4, 220))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 7, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.56, 0.72, 4, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.1, 0.54, 7, 'falcate', lean=0.7, flut=FL[f]),
            fp.edge(cr, 0.1, 0.5, 6.5, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=2, angle=40, flut=FL[f])]
    fx(fins, *[dict(col=C(40, 4, 220), tip=C(30, 4, 220), alpha=(220, 204))] * 5)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ yellowtail snapper 46x22
# photos (Ocyurus chrysurus): a slim TORPEDO snapper, L/D ~3.6, a pointed snout; blue-grey back with YELLOW SPOTS, a silvery-pink
# flank, a bright YELLOW STRIPE from the snout to the tail, the deeply FORKED tail all YELLOW; pinkish fins.
def yellowtail_snapper(f):
    W, H = 46, 22
    cr = Creature(W, H)
    outline(cr, 9, 42, top=[(0, 10), (0.14, 9.2), (0.4, 7.4), (0.64, 7), (0.84, 7.6), (0.96, 9), (1, 10.2)],
            bot=[(0, 12.2), (0.14, 13.2), (0.4, 15), (0.64, 15.2), (0.84, 14.4), (0.96, 12.8), (1, 11.4)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 16, 250) if v < 0.36 else ((84, 10, 20) if v > 0.62 else (76, 12, 10)))
    V.mark(line_at(cr, 0.0, 1.0, 0.48, thick=2), fixed=C(80, 70, 92))                                 # yellow stripe
    V.mark(dots(cr, 0.2, 0.7, 0.04, 0.26, 3, 3, seed=151), fixed=C(76, 50, 92))                       # yellow spots on the back
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(66, 30, 40))
    b = BEND[f]
    fins = [fp.tail(cr, 8, 8, 'forked', bend=b, fork=0.75),
            fp.spiny(cr, 0.42, 0.66, 3.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.2, 0.42, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.34, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=C(78, 70, 92), tip=C(82, 62, 92)), *[dict(col=C(80, 20, 20), tip=C(84, 16, 20))] * 3)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ brown meagre 46x24
# photos (Sciaena umbra; Mediterranean caves): a DEEP, HUMP-BACKED drum, L/D ~3, a blunt snout; dark BRONZE-BROWN with a golden
# sheen; two dorsals (a high spiny one); the pelvics and anal BLACK with a bright WHITE LEADING EDGE, the tail dark-edged.
def brown_meagre(f):
    W, H = 46, 24
    cr = Creature(W, H)
    outline(cr, 8, 42, top=[(0, 11.6), (0.12, 10.4), (0.36, 8), (0.58, 6.6), (0.74, 6.8), (0.88, 8.4), (0.97, 10.6), (1, 12)],
            bot=[(0, 13.8), (0.14, 15.2), (0.4, 17.6), (0.66, 17.8), (0.86, 17), (0.96, 15.4), (1, 13.6)])
    narrow_mouth(cr, 3, drop=0.3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (50, 22, 75) if v > 0.76 else (42, 22, 70))
    V.mark(line_at(cr, 0.06, 0.8, 0.3), mat=(48, 26, 78))                                         # a faint golden band high on the flank
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(50, 30, 75))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'truncate', bend=b * 0.7),
            fp.spiny(cr, 0.52, 0.72, 5, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.1, 0.5, 4, 'low', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.3, 4.5, 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=2, angle=40, flut=FL[f])]
    wt = C(90, 4, 60)
    fx(fins, dict(col=C(36, 20, 70), tip=C(18, 8, 70), tip_from=0.8), dict(col=C(38, 20, 70), tip=C(44, 18, 70)),
       dict(col=C(38, 20, 70), tip=C(44, 18, 70)), dict(col=C(16, 6, 70), tip=wt, tip_from=0.85),
       dict(col=C(16, 6, 70), tip=wt, tip_from=0.7, rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ forkbeard 46x20
# photos (Phycis phycis; Mediterranean caves): a long COD-like body, L/D ~4.6, a small CHIN BARBEL; red-brown to grey-brown, a dark
# spot at the pectoral base; a short first dorsal, a LONG second dorsal and LONG anal, a rounded tail; the pelvics reduced to TWO
# LONG THREAD RAYS (the "fork beard") trailing under the belly.
def forkbeard(f):
    W, H = 46, 20
    cr = Creature(W, H)
    outline(cr, 7, 42, top=[(0, 9.6), (0.14, 8.8), (0.4, 7.2), (0.68, 6.6), (0.86, 7), (0.96, 8.4), (1, 9.6)],
            bot=[(0, 11.6), (0.14, 12.4), (0.4, 13.8), (0.68, 14), (0.88, 13.4), (0.97, 12.2), (1, 11)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 18, 40) if v > 0.76 else (44, 20, 40))
    xs = at(cr, 0.76); V.mark([(xs, ypos(cr, xs, 0.56)), (xs + 1, ypos(cr, xs + 1, 0.56))], fixed=C(18, 8, 40))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.34, C(54, 20, 40))
    t, bb = cr.prof[cr.x1]; barbel(cr, (cr.x1 - 2, bb), [(0, 2)], C(60, 16, 40))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.7, 0.8, 4, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.04, 0.66, 3, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.04, 0.58, 3, 'low', up=False, lean=0.3, flut=-FL[f])]
    fx(fins, *[dict(col=C(40, 18, 40), tip=C(30, 12, 40), tip_from=0.7)] * 4)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    xp = at(cr, 0.82); yp = cr.prof[xp][1]; s = FL[f]                                                # the two thread pelvic rays
    paint(im, [(xp - k, yp + 1 + k // 3 + (1 if k > 5 and s > 0 else 0)) for k in range(9)], C(62, 16, 40), 220)
    paint(im, [(xp - 1 - k, yp + 2 + k // 3) for k in range(7)], C(54, 16, 40), 200)
    return im


# ------------------------------------------------------------------------------------------------ black cave brotula 46x18
# photos (Stygnobrotula latebricola; dark crevices): an eel-ish brotula with a DEEP rounded FRONT and head, tapering back; VELVET
# BLACK-BROWN with no markings, a small but working EYE; ONE continuous dorsal-tail-anal fin fold round the pointed tail; thread
# pelvics under the chin.
def black_cave_brotula(f):
    W, H = 46, 18
    cr = Creature(W, H)
    outline(cr, 4, 43, top=[(0, 8.6), (0.2, 7.6), (0.5, 6), (0.74, 5), (0.9, 5.2), (1, 7)],
            bot=[(0, 9.6), (0.2, 10.6), (0.5, 12), (0.76, 12.6), (0.92, 12), (1, 10.4)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)                                         # 27 Nov audit: house volume
    V.fill(lambda x, y, u, v: (26, 8, 40) if v < 0.35 else ((30, 7, 40) if v > 0.76 else (28, 8, 40)))
    V.mark([(x, y) for (x, y) in V.mat if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)      # 27 Nov audit: fine texture
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.34, C(40, 10, 40))
    fins = [fp.edge(cr, 0.0, 0.62, 2.5, 'low', lean=0.2, flut=FL[f] * 0.6),
            fp.edge(cr, 0.0, 0.5, 2.5, 'low', up=False, lean=0.2, flut=-FL[f] * 0.6),
            fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.4)]
    fx(fins, *[dict(col=C(20, 8, 40), tip=C(28, 8, 40), rays='lines', alpha=(220, 200))] * 3)
    im = cr.render(fins)
    t, bb = cr.prof[cr.x1 - 3]; paint(im, [(cr.x1 - 3 - k, bb + 1 + k // 2) for k in range(4)], C(40, 10, 40), 210)   # chin threads
    return im


# ------------------------------------------------------------------------------------------------ cuban cave cusk eel 46x16
# photos (Lucifuga dentata; Cuban flooded caves): a BLIND cave fish - NO EYE, a BROAD FLAT head; PALE pinkish-lilac, translucent-
# looking, the body tapering to a pointed tail with ONE continuous low fin fold; thread pelvics; slender (unlike the black brotula).
def cuban_cave_cusk_eel(f):
    W, H = 46, 16
    cr = Creature(W, H)
    outline(cr, 4, 43, top=[(0, 7.8), (0.2, 7), (0.5, 6.2), (0.8, 5.8), (0.94, 6), (1, 6.8)],
            bot=[(0, 8.6), (0.2, 9.4), (0.5, 10.2), (0.8, 10.4), (0.95, 10.2), (1, 9.4)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)                                         # 27 Nov audit: house volume
    V.fill(lambda x, y, u, v: (74, 14, 330) if v > 0.7 else ((62, 16, 330) if v < 0.35 else (66, 16, 330)))
    V.mark([(x, y) for (x, y) in V.mat if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)      # 27 Nov audit: fine texture
    V.apply(); finish(cr)
    fins = [fp.edge(cr, 0.0, 0.66, 2, 'low', lean=0.2, flut=FL[f] * 0.6),
            fp.edge(cr, 0.0, 0.54, 2, 'low', up=False, lean=0.2, flut=-FL[f] * 0.6),
            fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.4)]
    fx(fins, *[dict(col=C(70, 12, 330), tip=C(76, 10, 330), rays='lines', alpha=(196, 176))] * 3)
    im = cr.render(fins)
    t, bb = cr.prof[cr.x1 - 4]; paint(im, [(cr.x1 - 4 - k, bb + 1 + k // 2) for k in range(4)], C(74, 12, 330), 210)   # threads
    return im


SPECIES = {
    'uc_atlantic_spadefish_swim_42x40_4f.png': (atlantic_spadefish, 42, 40, 1),
    'uc_yellowtail_snapper_swim_46x22_4f.png': (yellowtail_snapper, 46, 22, 1),
    'uc_brown_meagre_swim_46x24_4f.png': (brown_meagre, 46, 24, 1),
    'uc_forkbeard_swim_46x20_4f.png': (forkbeard, 46, 20, 1),
    'uc_black_cave_brotula_swim_46x18_4f.png': (black_cave_brotula, 46, 18, 1),
    'uc_cuban_cave_cusk_eel_swim_46x16_4f.png': (cuban_cave_cusk_eel, 46, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
