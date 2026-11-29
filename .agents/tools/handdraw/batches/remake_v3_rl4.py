"""Remake v3, rift lake (rl) batch 4: Tanganyika sand and shell dwellers and open-water cichlids - Neolamprologus multifasciatus,
Lamprologus ocellatus, Enantiopus melanogenys, Xenotilapia flavipinnis, Cyprichromis leptosoma, Paracyprichromis nigripinnis.
Traced from side-view photos (Khoi 28 Nov: measure, keep level).  Each its own BUILD: multifasciatus TINY with a big eye and many
thin bars; ocellatus a little GOLDEN shell dweller, round-headed with a dark gill spot; Enantiopus LONG with a long sloping snout,
silver with blue spangles; Xenotilapia small, slim, pale sand-coloured with a big eye and a yellow-edged dorsal; Cyprichromis a
SLIM open-water planktivore with a small head and a yellow tail; Paracyprichromis slim, violet-brown with neon-blue lines and
blue-edged fins.  No mouths (rule G).  Photos: iNaturalist / Wikimedia Commons (CC, 28 Nov 2026), refs_rl4 (Enantiopus from
underwater shots only: the shape from FishBase-like proportions).
usage: python remake_v3_rl4.py  -> sheets in hd_paths.OUT"""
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


# multifasciatus 26x12 - mul_01 / _02: the smallest shell dweller, L/D ~3.2, a BIG eye in a short head; pale grey-beige with MANY
# thin dark vertical bars; a blue-edged dorsal, a yellow tail edge.
def multifasciatus(f):
    W, H = 26, 14
    cr = Creature(W, H)
    outline(cr, 5, 23, top=[(0, 6.4), (0.15, 5.6), (0.4, 4.8), (0.6, 4.8), (0.8, 5.2), (0.94, 6.0), (1, 6.8)],
            bot=[(0, 7.8), (0.15, 8.6), (0.4, 9.4), (0.6, 9.4), (0.82, 9.0), (0.95, 8.2), (1, 7.6)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (72, 10, 80))
    for u in (0.06, 0.16, 0.26, 0.36, 0.46, 0.56, 0.66, 0.76): x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)   # faint (mul_01)
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, ypos(cr, xe, 0.35), C(64, 10, 80))
    b = BEND[f]; fin = C(70, 10, 80)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.7, 2, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.06, 0.3, 2, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=C(80, 50, 95), tip_from=0.8, alpha=(222, 206)), dict(col=fin, tip=C(70, 30, 240), tip_from=0.6, alpha=(226, 210)),
       dict(col=fin, tip=fin, alpha=(222, 206)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ocellatus 28x14 - oce (Commons) / oce_04: a small chunky shell dweller, L/D ~2.8, a ROUND head with a big eye; GOLDEN-orange with
# a DARK GILL SPOT edged pale; a white-edged dorsal, a rounded tail.
def ocellatus(f):
    W, H = 28, 16
    cr = Creature(W, H)
    outline(cr, 6, 25, top=[(0, 7.2), (0.15, 6.2), (0.4, 5.0), (0.6, 4.8), (0.78, 5.2), (0.92, 6.2), (1, 7.4)],
            bot=[(0, 8.8), (0.15, 9.8), (0.4, 11.0), (0.6, 11.2), (0.8, 10.8), (0.94, 9.6), (1, 8.6)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 52, 70))
    x = at(cr, 0.78); V.mark([(x, ypos(cr, x, 0.45)), (x + 1, ypos(cr, x + 1, 0.45))], fixed=C(20, 10, 260))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(66, 46, 70))
    b = BEND[f]; fin = C(66, 46, 72)
    fins = [fp.tail(cr, 4, 3.5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.7, 2.5, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.06, 0.3, 2.5, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=fin, alpha=(228, 212)), dict(col=fin, tip=C(92, 6, 90), tip_from=0.75, alpha=(230, 214)),
       dict(col=fin, tip=C(92, 6, 90), tip_from=0.75, alpha=(230, 214)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Enantiopus 46x16: a LONG sand sifter, L/D ~4.4, a long gently sloping head and a pointed snout at mid-height; silvery sand-white
# with rows of iridescent BLUE spangles, a dark throat patch (males); clear fins with blue spots, a forked tail.
def enantiopus(f):
    W, H = 46, 16
    cr = Creature(W, H)
    outline(cr, 8, 43, top=[(0, 7.0), (0.12, 6.2), (0.3, 5.0), (0.5, 4.4), (0.66, 4.6), (0.8, 5.2), (0.92, 6.2), (1, 7.4)],
            bot=[(0, 8.6), (0.12, 9.4), (0.3, 10.4), (0.5, 10.8), (0.7, 10.6), (0.86, 9.8), (0.95, 8.8), (1, 8.0)])
    V = Vol(cr, top=(-1,), belly=(-1, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (80, 8, 90))
    V.mark(dots(cr, 0.06, 0.8, 0.2, 0.7, 3, 3, jit=1, seed=44), fixed=C(64, 30, 240))
    x = at(cr, 0.86); V.mark([(x, ypos(cr, x, 0.8)), (x + 1, ypos(cr, x + 1, 0.8))], fixed=C(26, 8, 260))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(76, 8, 90))
    fins = mbuna_fins(cr, f, spiny=(0.3, 0.72), h=(2.5, 3.5), anal=(0.08, 0.28, 3), tail=(6, 4, 'forked'), valley=0.85)
    cl = C(76, 10, 220)
    fx(fins, *[dict(col=cl, tip=C(70, 26, 240), tip_from=0.8, alpha=(214, 196))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Xenotilapia flavipinnis 32x14 - xen_07 / _05: small and SLIM, L/D ~3.6, a BIG eye, the snout short; pale SAND-beige, a faint row of
# darker spots; the dorsal edged YELLOW, clear fins.
def xenotilapia(f):
    W, H = 32, 14
    cr = Creature(W, H)
    outline(cr, 6, 29, top=[(0, 6.2), (0.15, 5.4), (0.4, 4.4), (0.6, 4.2), (0.8, 4.6), (0.93, 5.4), (1, 6.4)],
            bot=[(0, 7.6), (0.15, 8.4), (0.4, 9.2), (0.6, 9.4), (0.82, 9.0), (0.95, 8.2), (1, 7.6)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (78, 14, 85))
    V.mark([(at(cr, u), ypos(cr, at(cr, u), 0.5)) for u in (0.12, 0.26, 0.4, 0.54, 0.68)], dk=-4)
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, ypos(cr, xe, 0.34), C(74, 12, 85))
    fins = mbuna_fins(cr, f, spiny=(0.3, 0.72), h=(2.5, 3.5), anal=(0.08, 0.28, 2.5), tail=(5, 3.5, 'emarginate'), valley=0.85)
    cl, yl = C(76, 12, 85), C(82, 60, 95)
    fx(fins, dict(col=cl, tip=cl, alpha=(214, 196)), dict(col=cl, tip=yl, tip_from=0.7, alpha=(226, 210)),
       dict(col=cl, tip=yl, tip_from=0.7, alpha=(226, 210)), dict(col=cl, tip=cl, alpha=(214, 196)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Cyprichromis leptosoma 40x14 - cyp_03 / _02: a SLIM open-water planktivore, L/D ~4.6, a SMALL head with a short upturned snout;
# blue-grey to silver, a bluish back; a bright YELLOW tail, the dorsal edged blue.
def cyprichromis(f):
    W, H = 40, 16
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 7.2), (0.15, 6.4), (0.4, 5.6), (0.6, 5.4), (0.8, 5.8), (0.93, 6.6), (1, 7.4)],
            bot=[(0, 8.6), (0.15, 9.4), (0.4, 10.2), (0.6, 10.4), (0.82, 10.0), (0.95, 9.0), (1, 8.4)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 18, 245) if v < 0.36 else (78, 8, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(70, 12, 240))
    b = BEND[f]; cl = C(74, 10, 240)
    fins = [fp.tail(cr, 6, 4, 'forked', bend=b, fork=0.5),
            fp.edge(cr, 0.2, 0.7, 2.5, 'low', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.06, 0.4, 2.5, 'low', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=C(80, 60, 95), tip=C(82, 56, 95), alpha=(232, 216)), dict(col=cl, tip=C(64, 40, 250), tip_from=0.6, alpha=(220, 204)),
       dict(col=cl, tip=cl, alpha=(214, 196)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Paracyprichromis nigripinnis 38x16 - par_00 / _03: slim, L/D ~4, a small head; VIOLET-brown body with thin NEON-BLUE lengthwise
# lines; dark fins with bright BLUE edges, a forked tail.
def paracyprichromis(f):
    W, H = 38, 16
    cr = Creature(W, H)
    outline(cr, 8, 35, top=[(0, 7.0), (0.15, 6.0), (0.4, 5.0), (0.6, 4.8), (0.8, 5.2), (0.93, 6.2), (1, 7.2)],
            bot=[(0, 8.6), (0.15, 9.6), (0.4, 10.6), (0.6, 10.8), (0.82, 10.2), (0.95, 9.0), (1, 8.2)])
    V = Vol(cr, top=(-1,), belly=(-1, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (50, 34, 55) if v > 0.25 else (42, 24, 40))                              # orange-brown (par_00)
    V.mark([(x, ypos(cr, x, 0.24)) for x in range(at(cr, 0.06), at(cr, 0.88)) if x % 2], fixed=C(66, 34, 240))   # one fine neon line (par_00)
    V.apply(); finish(cr)
    eye_at(cr, 0.89, 0.38, C(52, 30, 50))
    b = BEND[f]; dk, bl = C(40, 24, 50), C(72, 44, 240)
    fins = [fp.tail(cr, 6, 4.5, 'forked', bend=b, fork=0.5),
            fp.edge(cr, 0.06, 0.66, 3, 'low', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.06, 0.36, 3, 'low', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, *[dict(col=dk, tip=bl, tip_from=0.7, alpha=(232, 216))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


SPECIES = {
    'rl_multifasciatus_swim_26x14_4f.png': (multifasciatus, 26, 14, 1),
    'rl_ocellatus_swim_28x16_4f.png': (ocellatus, 28, 16, 1),
    'rl_enantiopus_swim_46x16_4f.png': (enantiopus, 46, 16, 1),
    'rl_xenotilapia_swim_32x14_4f.png': (xenotilapia, 32, 14, 1),
    'rl_cyprichromis_swim_40x16_4f.png': (cyprichromis, 40, 16, 1),
    'rl_paracyprichromis_swim_38x16_4f.png': (paracyprichromis, 38, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    # KEEP: Khoi kept the installed sheet (audit redraw rejected 2026-11-28); do not rebuild it from this code
    KEEP = {'rl_paracyprichromis_swim_38x16_4f.png'}
    for name, (fn, w, h, rows_) in SPECIES.items():
        if name in KEEP: continue
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
