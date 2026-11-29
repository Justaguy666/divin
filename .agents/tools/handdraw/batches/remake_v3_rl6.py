"""Remake v3, rift lake (rl) batch 6: Lake Victoria cichlids and the open-water shoals - Pundamilia nyererei, Astatotilapia
latifasciata (zebra obliquidens), Tanganyika killifish (Lamprichthys tanganicanus), usipa (Engraulicypris sardella), Tanganyika
sardine (Limnothrissa miodon).  Traced from side-view photos (Khoi 28 Nov: measure, keep level).  Each its own BUILD: Pundamilia a
compact green-yellow haplochromine with faint bars; latifasciata with two BROAD black bars and a black oblique band on
gold; the killifish slim and BLUE-spangled with the dorsal and anal set far back; the usipa a thin ANCHOVY-like stick with a silver
stripe; the sardine deeper, a silver clupeid with a forked tail.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), refs_rl6.
usage: python remake_v3_rl6.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at, line_at
from remake_v3_fs2 import fx
from remake_v3_rl1 import slant, mbuna_fins

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# Pundamilia nyererei 36x20 - pun_00 (the only clear photo, a female): compact, L/D ~2.8, a smooth head; GREEN-YELLOW with faint
# darker bars, yellowish fins (Khoi 28 Nov: no red - the photo shows none).
def pundamilia(f):
    W, H = 36, 20
    cr = Creature(W, H)
    outline(cr, 7, 33, top=[(0, 8.8), (0.12, 7.6), (0.3, 6.0), (0.5, 5.4), (0.66, 5.6), (0.8, 6.4), (0.92, 7.8), (1, 9.4)],
            bot=[(0, 10.8), (0.12, 11.8), (0.3, 13.2), (0.5, 13.8), (0.68, 13.6), (0.84, 12.6), (0.95, 11.4), (1, 10.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 40, 112))                                                          # green-yellow (pun_00; Khoi: no red)
    for u in (0.14, 0.28, 0.42, 0.56, 0.7): V.mark(slant(cr, u, 0.7, 1.0, 0.2, 0.8), dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.4, C(70, 40, 90))
    fins = mbuna_fins(cr, f, h=(3, 4.5), anal=(0.08, 0.3, 4), tail=(6, 5, 'truncate'), valley=0.9)
    fin = C(70, 36, 105)
    fx(fins, *[dict(col=fin, tip=C(74, 34, 105), alpha=(226, 210))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# zebra obliquidens 36x20 - ast_03 / _02: L/D ~2.9, a slightly pointed head; GOLDEN-yellow with TWO BROAD BLACK BARS across the
# middle and a black OBLIQUE band through the eye; black pelvics (no red mark: Khoi 28 Nov).
def zebra_obliquidens(f):
    W, H = 36, 20
    cr = Creature(W, H)
    outline(cr, 8, 33, top=[(0, 9.2), (0.12, 7.6), (0.3, 5.4), (0.5, 4.4), (0.62, 4.4), (0.74, 5.0), (0.84, 6.4), (0.93, 8.2), (1, 9.8)],
            bot=[(0, 11.2), (0.12, 12.6), (0.3, 14.4), (0.5, 15.2), (0.68, 15.0), (0.84, 13.8), (0.95, 12.0), (1, 11.0)])   # deeper, steep forehead (vs Pundamilia)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (76, 50, 90))
    blk = C(16, 6, 80)
    for u in (0.36, 0.56): V.mark(slant(cr, u, 1.7, 1.5), fixed=blk)
    V.mark(slant(cr, 0.86, 0.7, -3.0, 0.1, 0.8), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(70, 40, 90))
    fins = mbuna_fins(cr, f, h=(3, 4.5), anal=(0.08, 0.3, 4), tail=(6, 5, 'truncate'), valley=0.9)
    yl = C(74, 44, 90)
    fx(fins, dict(col=yl, tip=yl, alpha=(228, 212)), dict(col=yl, tip=blk, tip_from=0.8, alpha=(232, 216)),
       dict(col=yl, tip=blk, tip_from=0.8, alpha=(232, 216)), dict(col=yl, tip=yl, alpha=(232, 216)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# Tanganyika killifish 40x14 - lam_00 / _01 / _03: SLIM, L/D ~5, a flat-topped head; iridescent BLUE-green with rows of bright
# blue SPANGLES, a paler belly; the dorsal and anal set FAR BACK, opposite each other; a yellow-edged forked tail.
def tanganyika_killifish(f):
    W, H = 40, 16
    cr = Creature(W, H)
    outline(cr, 7, 37, top=[(0, 7.0), (0.15, 6.2), (0.4, 5.4), (0.6, 5.2), (0.8, 5.2), (0.93, 5.6), (1, 6.6)],
            bot=[(0, 8.6), (0.15, 9.4), (0.4, 10.2), (0.6, 10.4), (0.8, 10.0), (0.94, 9.0), (1, 8.2)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 26, 200))
    V.mark(dots(cr, 0.06, 0.84, 0.15, 0.7, 3, 2, seed=61), fixed=C(76, 36, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(66, 20, 210))
    b = BEND[f]; fin = C(60, 20, 210)
    fins = [fp.tail(cr, 6, 4, 'forked', bend=b, fork=0.45),
            fp.edge(cr, 0.12, 0.34, 3, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.1, 0.34, 3, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=C(84, 56, 95), tip_from=0.75, alpha=(226, 210)), dict(col=fin, tip=fin, alpha=(222, 206)),
       dict(col=fin, tip=fin, alpha=(222, 206)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# usipa 34x10 - usi_03 / _06: a thin ANCHOVY-like cyprinid, L/D ~6, translucent grey-green above a bright SILVER STRIPE that runs
# to the tail, a silver belly; a small dorsal set back, a forked tail.
def usipa(f):
    W, H = 34, 12
    cr = Creature(W, H)
    outline(cr, 6, 31, top=[(0, 4.9), (0.2, 4.3), (0.5, 3.9), (0.8, 3.9), (0.94, 4.3), (1, 4.9)],
            bot=[(0, 6.1), (0.2, 6.7), (0.5, 7.1), (0.8, 6.9), (0.94, 6.3), (1, 5.7)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (60, 12, 160) if v < 0.4 else (80, 4, 220))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.4, C(78, 6, 220))
    b = BEND[f]; cl = C(76, 6, 200)
    fins = [fp.tail(cr, 4, 2.5, 'forked', bend=b, fork=0.5),
            fp.edge(cr, 0.3, 0.42, 2, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.3, 1.5, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=cl, tip=cl, alpha=(208, 190))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# Tanganyika sardine 36x12 - lim_06 / _07 / _03: a small CLUPEID, deeper than the usipa, L/D ~4.6, the belly keeled; blue-grey back,
# SILVER flank and belly; the dorsal at mid-body, a deeply forked tail.
def tanganyika_sardine(f):
    W, H = 36, 14
    cr = Creature(W, H)
    outline(cr, 7, 32, top=[(0, 6.2), (0.15, 5.4), (0.45, 4.4), (0.62, 4.2), (0.8, 4.6), (0.93, 5.4), (1, 6.4)],
            bot=[(0, 7.6), (0.15, 8.4), (0.45, 9.4), (0.62, 9.4), (0.82, 8.8), (0.95, 7.8), (1, 7.2)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 14, 240) if v < 0.3 else (80, 4, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(78, 6, 230))
    b = BEND[f]; cl = C(76, 6, 230)
    fins = [fp.tail(cr, 5, 3.5, 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.44, 0.58, 2.5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.26, 1.5, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=cl, tip=cl, alpha=(208, 190))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {
    'rl_pundamilia_swim_36x20_4f.png': (pundamilia, 36, 20, 1),
    'rl_zebra_obliquidens_swim_36x20_4f.png': (zebra_obliquidens, 36, 20, 1),
    'rl_tanganyika_killifish_swim_40x16_4f.png': (tanganyika_killifish, 40, 16, 1),
    'rl_usipa_swim_34x12_4f.png': (usipa, 34, 12, 1),
    'rl_tanganyika_sardine_swim_36x14_4f.png': (tanganyika_sardine, 36, 14, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
