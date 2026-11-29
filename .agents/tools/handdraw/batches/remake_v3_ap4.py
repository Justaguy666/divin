"""Remake v3, asian peat swamp (ap) batch 4: Indonesian leaf fish (Pristolepis grootii), nebulous leaf fish (Nandus nebulosus),
glass catfish (Kryptopterus vitreolus), Indonesian butter catfish (Ompok eugeneiatus), Bornean halfbeak (Hemirhamphodon
pogonognathus).  House swimmer way; every body TRACED from a side-view photo on a grid (Khoi 28 Nov: measure, don't guess; keep
the fish level - the snout near the caudal-peduncle axis).  Each its own build, apart from the approved bw leaf fish (pointed
head with a chin barbel) and the bb sailfin glassfish (deep see-through perchlet): the round blunt-headed olive Pristolepis with a
scale net and faint bars; the big-headed mottled brown Nandus with a deep short peduncle; the clear knife-shaped glass catfish,
deepest behind the head, the spine and gut showing, two long barbels; the golden striped butter catfish with its little dorsal and
long anal; the needle halfbeak with its long lower beak and the dorsal far back.  No mouths (rule G; the halfbeak's beak is drawn
closed as a rod).  Photos: iNaturalist (CC, 28 Nov 2026), refs and grids in Claude outputs/pipeline_study/refs_ap4.
usage: python remake_v3_ap4.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at, line_at, clear_fins
from remake_v3_fs2 import fx, vbar
from remake_v3_fs3 import scales

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ Indonesian leaf fish 38x28
# pris_00 / _10 (Pristolepis grootii): a DEEP oval, L/D ~2.1, deepest at mid-body; a ROUNDED blunt head with a big eye close to the
# snout, which sits at mid-height; olive-brown above, a yellowish olive flank under a fine dark SCALE NET, faint dark bars; a long
# spiny dorsal joined to a TALL rounded soft dorsal, a tall rounded anal, a rounded tail, yellow-orange pelvics.
def indonesian_leaf_fish(f):
    W, H = 38, 28
    cr = Creature(W, H)
    outline(cr, 9, 35, top=[(0, 11.4), (0.08, 10.0), (0.2, 7.6), (0.4, 6.4), (0.55, 6.3), (0.7, 7.0), (0.82, 8.4), (0.92, 10.4), (1, 12.6)],
            bot=[(0, 14.6), (0.08, 16.2), (0.2, 18.4), (0.4, 19.4), (0.55, 19.4), (0.7, 18.8), (0.82, 17.6), (0.92, 15.8), (1, 13.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (50, 26, 98) if v < 0.26 else (62, 30, 92))
    V.mark(scales(cr, 0.06, 0.8, 0.0, 0.86, seed=11), dk=-1)                                       # scale net
    for u in (0.18, 0.34, 0.5, 0.66): V.mark(vbar(cr, u, 0.08, 0.7), dk=-2)                          # faint bars
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.42, C(56, 30, 80))
    b = BEND[f]; fin = C(56, 22, 90)
    fins = [fp.tail(cr, 6, 5.5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.42, 0.78, 3.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.06, 0.42, 6, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.34, 5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=fin, tip=C(64, 18, 90), alpha=(222, 204))] * 4)
    fins.append(fp.blade(cr, 0.64, 4, width=2, angle=34, flut=FL[f]))
    fins[-1]['fx'] = dict(col=C(74, 50, 75), tip=C(78, 46, 78), rays='none', alpha=(232, 214))
    return cr.render(paired(cr, fins, f, pelvic=False))


# ------------------------------------------------------------------------------------------------ nebulous leaf fish 40x26
# nand_01 traced on a grid (Nandus nebulosus): deep and compressed, L/D ~2.6, deepest at 0.4; a BIG head (a third of the body),
# pointed but the snout lifted to the axis (Khoi: level fish); a deep SHORT caudal peduncle; dark RED-BROWN, mottled darker with
# tiny pale specks; a long spiny dorsal with spine tips, clear rounded soft dorsal and anal set back, a rounded clear tail.
def nebulous_leaf_fish(f):
    W, H = 40, 26
    cr = Creature(W, H)
    outline(cr, 9, 38, top=[(0, 11.5), (0.1, 9.5), (0.2, 7.7), (0.4, 6.5), (0.6, 7.1), (0.72, 8.3), (0.84, 9.8), (0.94, 12.0), (1, 13.4)],
            bot=[(0, 14.5), (0.1, 17.1), (0.2, 18.3), (0.4, 19.2), (0.6, 18.6), (0.72, 17.8), (0.84, 16.4), (0.94, 15.2), (1, 14.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (34, 22, 50) if v < 0.3 else (40, 24, 55))
    import random
    rnd = random.Random(4); mot = []
    for u in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78):                                                      # darker mottling
        x = at(cr, u + rnd.uniform(-0.03, 0.03)); v0 = rnd.uniform(0.2, 0.55)
        mot += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(3) for dy in range(rnd.choice((2, 3))) if (dx + dy) % 3]
    V.mark(mot, fixed=C(24, 16, 50))
    V.mark(dots(cr, 0.06, 0.84, 0.1, 0.9, 4, 3, jit=1, seed=21), fixed=C(56, 20, 70))                   # pale specks
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.44, C(50, 30, 60))
    b = BEND[f]; clear, tip = C(46, 18, 60), C(30, 14, 55)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.3, 0.74, 3.5, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.04, 0.3, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.04, 0.3, 4, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=clear, tip=tip, tip_from=0.85, alpha=(206, 188)), dict(col=C(32, 18, 52), tip=C(44, 20, 60), alpha=(232, 216)),
       dict(col=clear, tip=clear, alpha=(204, 186)), dict(col=clear, tip=clear, alpha=(204, 186)))
    fins.append(fp.blade(cr, 0.58, 4, width=2, angle=34, flut=FL[f]))
    fins[-1]['fx'] = dict(col=C(30, 16, 52), tip=C(36, 16, 55), rays='none', alpha=(232, 214))
    return cr.render(paired(cr, fins, f, pelvic=False))


# ------------------------------------------------------------------------------------------------ glass catfish 40x14
# kry_04 / _02 (Kryptopterus vitreolus): a CLEAR knife-shaped catfish, L/D ~5.5, DEEPEST just behind the head and tapering to the
# tail; the top nearly straight; see-through pale blue-grey, the dark SPINE and fine slanting RIBS showing, a silver GUT SAC
# behind the head; no visible dorsal, a long low ANAL fold along the whole belly, a small forked tail; TWO long barbels forward.
def glass_catfish(f):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 6, 34, top=[(0, 6.2), (0.2, 5.6), (0.5, 5.0), (0.75, 4.6), (0.88, 4.6), (0.96, 5.0), (1, 6.0)],
            bot=[(0, 8.4), (0.2, 9.0), (0.5, 9.8), (0.75, 10.2), (0.88, 10.0), (0.96, 9.0), (1, 7.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    glass, gut = (58, 8, 185), (84, 3, 220)                                                          # see-through: close to the water, not white
    V.fill(lambda x, y, u, v: gut if (0.76 < u < 0.88 and v > 0.42) else glass)
    V.mark(line_at(cr, 0.02, 0.8, 0.34), fixed=C(38, 10, 220))                                          # the spine
    V.mark([(x, ypos(cr, x, 0.5) + (x % 2)) for x in range(at(cr, 0.06), at(cr, 0.74)) if x % 3 == 0], fixed=C(50, 8, 200))   # faint slanting ribs
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.38, C(80, 6, 210))
    xc = cr.x1; yc = ypos(cr, xc, 0.4)
    barbel(cr, (xc + 1, yc), [(3, -2)], C(74, 6, 200), alpha=215, sway=FL[f] * 0.5)
    barbel(cr, (xc, yc + 1), [(3, 0)], C(74, 6, 200), alpha=215, sway=-FL[f] * 0.5)
    b = BEND[f]
    fins = [fp.tail(cr, 5, 3.5, 'forked', bend=b * 0.8, fork=0.5),
            fp.edge(cr, 0.02, 0.74, 2.5, 'low', up=False, lean=0.3, flut=-FL[f])]
    clear_fins(fins, C(64, 6, 195), C(68, 5, 195), alpha=(190, 172))
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.84, pect_v=0.7))


# ------------------------------------------------------------------------------------------------ butter catfish 44x18
# omp_00 traced on a grid (Ompok eugeneiatus): a slim translucent catfish, L/D ~3.8, deepest at mid-body; a small pointed head;
# translucent GOLDEN-grey with a DARK lateral STRIPE and a thinner one along the back, the red gills showing; a TINY dorsal
# behind the head, a LONG anal fin, a forked tail; long maxillary barbels reaching forward and down.
def butter_catfish(f):
    W, H = 44, 18
    cr = Creature(W, H)
    outline(cr, 7, 37, top=[(0, 8.6), (0.18, 7.0), (0.48, 5.5), (0.67, 4.6), (0.87, 6.0), (0.97, 7.8), (1, 8.8)],
            bot=[(0, 10.8), (0.28, 12.6), (0.57, 12.9), (0.77, 12.2), (0.91, 11.2), (1, 9.8)])
    V = Vol(cr, top=(-1,), belly=(-1, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (50, 30, 28) if (0.86 < u < 0.91 and 0.4 < v < 0.75) else ((60, 12, 100) if v < 0.5 else (64, 10, 100)))   # one translucent grey-gold
    V.mark(line_at(cr, 0.02, 0.86, 0.52), fixed=C(36, 10, 90))                                         # the dark lateral stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.36, C(70, 14, 88))
    xc = cr.x1; yc = ypos(cr, xc, 0.5)
    barbel(cr, (xc + 1, yc), [(2, 1), (2, 3)], C(62, 10, 95), alpha=215, sway=FL[f] * 0.5)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 4, 'forked', bend=b * 0.8, fork=0.55),
            fp.edge(cr, 0.76, 0.82, 2, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.62, 3, 'low', up=False, lean=0.3, flut=-FL[f])]
    clear_fins(fins, C(70, 14, 88), C(60, 14, 85), alpha=(204, 186))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ Bornean halfbeak 44x14
# hemi_05 / _11 / _00 (Hemirhamphodon pogonognathus): a NEEDLE body, L/D ~8, the depth even along the middle; a LONG thin LOWER
# BEAK about a third of the body length; green-olive back, silvery-blue flank with a fine dark line; the dorsal set FAR BACK over
# the anal, both reddish with a dark edge, a small rounded tail.
def bornean_halfbeak(f):
    W, H = 44, 14
    cr = Creature(W, H)
    outline(cr, 7, 32, top=[(0, 6.0), (0.2, 5.4), (0.5, 5.0), (0.8, 5.0), (0.92, 5.4), (1, 6.2)],
            bot=[(0, 7.6), (0.2, 8.4), (0.5, 8.8), (0.8, 8.6), (0.92, 8.0), (1, 7.2)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 22, 120) if v < 0.34 else (74, 10, 200))
    V.mark(line_at(cr, 0.04, 0.86, 0.6), fixed=C(44, 12, 220))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.36, C(70, 10, 200))
    yb = cr.prof[cr.x1][1]
    for x in range(cr.x1 + 1, cr.x1 + 9):                                                           # the closed lower beak
        cr.extra.append((x, yb, A(C(40, 12, 120) if x < cr.x1 + 7 else C(52, 40, 30))))
    b = BEND[f]; red, edge = C(50, 40, 30), C(30, 14, 40)
    fins = [fp.tail(cr, 5, 2.5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.08, 0.3, 3, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.28, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=C(62, 14, 120), tip=C(66, 12, 120), alpha=(212, 194)), dict(col=red, tip=edge, tip_from=0.7, alpha=(228, 210)),
       dict(col=red, tip=edge, tip_from=0.7, alpha=(228, 210)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {
    'ap_indonesian_leaf_fish_swim_38x28_4f.png': (indonesian_leaf_fish, 38, 28, 1),
    'ap_nebulous_leaf_fish_swim_40x26_4f.png': (nebulous_leaf_fish, 40, 26, 1),
    'ap_glass_catfish_swim_40x14_4f.png': (glass_catfish, 40, 14, 1),
    'ap_butter_catfish_swim_44x18_4f.png': (butter_catfish, 44, 18, 1),
    'ap_bornean_halfbeak_swim_44x14_4f.png': (bornean_halfbeak, 44, 14, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
