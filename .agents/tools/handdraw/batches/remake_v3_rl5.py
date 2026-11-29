"""Remake v3, rift lake (rl) batch 5: the big fish - frontosa (Cyphotilapia frontosa), emperor cichlid (Boulengerochromis
microlepis, showpiece), Nile perch (Lates niloticus, showpiece), Tanganyika bush perch (Lates mariae).  Traced from side-view
photos (Khoi 28 Nov: measure, keep level).  Each its own BUILD: frontosa DEEP with a big NUCHAL HUMP and broad black bars; the
emperor the largest cichlid, LONG with a pointed head, yellow-olive with dark saddles; the Nile perch DEEP behind a CONCAVE
forehead, big-eyed, silver with a blue-grey back, two dorsals; the bush perch slimmer and mottled brown.  No mouths (rule G).
Photos: iNaturalist (CC, 28 Nov 2026), refs_rl5.
usage: python remake_v3_rl5.py  -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at, line_at
from remake_v3_fs2 import fx
from remake_v3_rl1 import slant, mbuna_fins

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# frontosa 52x30 - fro_01 traced on a grid: DEEP, L/D ~2.3, deepest toward the front (0.6-0.8); the FOREHEAD a big ROUNDED bulge that
# falls steeply to a low snout - it bulges over the mouth, not above the back (Khoi 28 Nov); blue-white with SIX broad BLACK bars (one
# through the eye); blue fins, long trailing pelvics.
def frontosa(f):
    W, H = 52, 30
    cr = Creature(W, H)
    outline(cr, 10, 47, top=[(0, 15.3), (0.1, 12.7), (0.2, 10.5), (0.4, 7.9), (0.55, 7.2), (0.7, 7.0), (0.8, 7.2), (0.87, 8.6),
                             (0.93, 11.3), (0.97, 14.1), (1, 16.6)],
            bot=[(0, 19.6), (0.1, 21.6), (0.2, 22.7), (0.4, 23.4), (0.55, 23.3), (0.7, 22.4), (0.8, 21.6), (0.87, 20.5), (0.93, 19.6),
                 (1, 18.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (80, 12, 250))
    for u in (0.08, 0.26, 0.44, 0.62, 0.8): V.mark(slant(cr, u, 1.6, 1.0), fixed=C(16, 8, 260))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 14, 250))
    b = BEND[f]; bl = C(62, 30, 250)
    fins = [fp.tail(cr, 7, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.3, 0.72, 4, every=2, valley=0.9, lean=0.3),
            fp.edge(cr, 0.04, 0.32, 6, 'triangle', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.04, 0.3, 5, 'triangle', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.66, 6, width=2, angle=34, flut=FL[f])]
    fx(fins, *[dict(col=bl, tip=C(70, 26, 250), alpha=(230, 214))] * 5)
    fins[-1]['fx']['rays'] = 'none'
    return cr.render(paired(cr, fins, f, pelvic=False))


# emperor cichlid 72x28 - bou_05 / _00 traced on a grid: the largest cichlid, L/D ~3.4, a WEDGE: the belly line STRAIGHT and level from
# chin to tail, the back rising slowly from a LONG, LOW, sloping head to its highest at 0.25-0.4 (Khoi 28 Nov: not the round-headed
# tube of the first try); a pointed snout; yellow-olive, blue-grey speckles on the head and shoulder, faint dark saddles and a row of
# dark spots along the flank; yellowish fins.
def emperor_cichlid(f):
    W, H = 72, 28
    cr = Creature(W, H)
    outline(cr, 11, 68, top=[(0, 11.6), (0.09, 9.0), (0.26, 7.6), (0.43, 8.0), (0.61, 9.4), (0.78, 11.6), (0.9, 13.8), (0.97, 16.0), (1, 17.2)],
            bot=[(0, 16.6), (0.09, 18.8), (0.26, 20.8), (0.43, 21.2), (0.61, 21.2), (0.78, 21.0), (0.9, 20.4), (0.97, 19.4), (1, 18.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 40, 100))
    for u in (0.1, 0.24, 0.38, 0.52): V.mark(slant(cr, u, 1.2, 0.8, 0.0, 0.45), dk=-3)                # faint saddles
    for u in (0.18, 0.34, 0.5): x = at(cr, u); V.mark([(x + dx, ypos(cr, x + dx, 0.5) + dy) for dx in range(2) for dy in range(2)], fixed=C(30, 12, 90))
    V.mark(dots(cr, 0.68, 0.96, 0.3, 0.9, 3, 2, jit=1, seed=55), fixed=C(64, 16, 240))               # blue-grey speckles on the head
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(64, 30, 95))
    fins = mbuna_fins(cr, f, spiny=(0.34, 0.78), soft=(0.04, 0.36), h=(4, 6), anal=(0.06, 0.3, 5), tail=(8, 6.5, 'truncate'), valley=0.9)
    yl = C(70, 44, 95)
    fx(fins, *[dict(col=yl, tip=C(74, 40, 95), alpha=(230, 214))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Nile perch 72x30 - lat_06 / _02 / _05: a huge perch, L/D ~3, DEEPEST behind the head (0.55) and the forehead CONCAVE down to a
# pointed snout; big eyes; silver with a blue-grey back; a spiny first dorsal joined low to a rounded soft dorsal, a ROUNDED tail.
def nile_perch(f):
    W, H = 72, 34
    cr = Creature(W, H)
    outline(cr, 11, 68, top=[(0, 14.9), (0.15, 11.8), (0.28, 9.6), (0.41, 8.1), (0.56, 7.0), (0.7, 7.5), (0.81, 9.6), (0.91, 12.3), (0.96, 14.4), (1, 16.5)],
            bot=[(0, 23.9), (0.19, 26.5), (0.37, 27.6), (0.56, 27.1), (0.74, 25.0), (0.85, 22.8), (0.94, 20.2), (1, 18.1)])   # lat_06 grid (Khoi audit)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 12, 240) if v < 0.32 else (76, 6, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 30, 90))
    b = BEND[f]; fin = C(44, 10, 240)
    fins = [fp.tail(cr, 9, 8.5, 'rounded', bend=b * 0.7),
            fp.spiny(cr, 0.48, 0.7, 6, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.06, 0.44, 6, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.3, 5.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=fin, tip=C(62, 10, 240), alpha=(226, 210))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# bush perch 52x20 - lma_05 / _00: a smaller, SLIMMER Lates, L/D ~3.6, the concave forehead and pointed snout of its genus; olive-
# BROWN MOTTLED with darker blotches and faint bars, a paler belly; two dorsals, a rounded tail.
def lates_mariae(f):
    W, H = 52, 22
    cr = Creature(W, H)
    outline(cr, 8, 49, top=[(0, 9.3), (0.17, 6.9), (0.33, 5.2), (0.5, 4.5), (0.67, 4.5), (0.78, 4.8), (0.88, 6.0), (0.95, 7.6), (1, 9.4)],
            bot=[(0, 13.7), (0.17, 15.0), (0.33, 16.1), (0.5, 16.4), (0.67, 15.7), (0.83, 14.0), (0.95, 12.6), (1, 11.0)])   # lma_05 grid (Khoi audit)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 20, 105) if v < 0.7 else (70, 14, 100))                           # olive-green, paler below (lma_05)
    rnd = random.Random(52); bl = []
    for k in range(10):
        x = at(cr, 0.05 + 0.085 * k); v0 = rnd.choice((0.1, 0.3, 0.5, 0.7))                                # mottled to the belly
        bl += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(rnd.choice((2, 3))) for dy in range(2)]
    V.mark(bl, fixed=C(32, 14, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.89, 0.36, C(60, 20, 80))
    b = BEND[f]; fin = C(48, 16, 80)
    fins = [fp.tail(cr, 7, 5, 'rounded', bend=b * 0.7),
            fp.spiny(cr, 0.48, 0.7, 4, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.06, 0.44, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.3, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=fin, tip=C(52, 16, 80), alpha=(226, 210))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


SPECIES = {
    'rl_frontosa_swim_52x30_4f.png': (frontosa, 52, 30, 1),
    'rl_emperor_cichlid_swim_72x28_4f.png': (emperor_cichlid, 72, 28, 1),
    'rl_nile_perch_swim_72x30_4f.png': (nile_perch, 72, 30, 1),
    'rl_lates_mariae_swim_52x22_4f.png': (lates_mariae, 52, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    # KEEP: Khoi kept the installed sheet (audit redraw rejected 2026-11-28); do not rebuild it from this code
    KEEP = {'rl_nile_perch_swim_72x30_4f.png'}
    for name, (fn, w, h, rows_) in SPECIES.items():
        if name in KEEP: continue
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
