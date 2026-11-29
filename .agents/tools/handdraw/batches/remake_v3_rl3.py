"""Remake v3, rift lake (rl) batch 3: Tanganyika rock cichlids - Tropheus duboisi, Tropheus moorii, Neolamprologus brichardi,
Julidochromis regani, lemon cichlid (Neolamprologus leleupi), Altolamprologus calvus.  Traced from side-view photos (Khoi 28 Nov:
measure, keep level).  Each its own BUILD: duboisi DEEP with a steep rounded forehead and a low blunt snout; moorii LONGER and
lower-backed; brichardi slim with a LYRE tail and long white-tipped fin streamers; Julidochromis a TORPEDO with four black
stripes; the lemon cichlid slim and pointed, orange-yellow (not the yellow lab: longer head, slimmer, a rounded tail); calvus
VERY deep and compressed with a CONCAVE forehead to a pointed snout.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026),
refs_rl3.
usage: python remake_v3_rl3.py  -> sheets in hd_paths.OUT"""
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


# duboisi 36x22 - tdu_00 / _04 (adult): DEEP, L/D ~2.6, a STEEP rounded forehead and a low blunt snout; blue-black head, a BLACK body
# crossed by one broad YELLOW-WHITE BAND behind the pectoral; black fins.
def duboisi(f):
    W, H = 36, 22
    cr = Creature(W, H)
    outline(cr, 8, 33, top=[(0, 9.8), (0.12, 8.2), (0.3, 6.2), (0.5, 5.4), (0.66, 5.6), (0.78, 6.4), (0.88, 8.0), (0.95, 9.8), (1, 11.0)],
            bot=[(0, 12.2), (0.12, 13.6), (0.3, 15.4), (0.5, 16.0), (0.68, 15.8), (0.84, 14.8), (0.95, 13.4), (1, 12.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (24, 14, 260) if u > 0.74 else (22, 8, 90))
    V.mark(slant(cr, 0.55, 1.6, 2.0), fixed=C(84, 40, 95))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.42, C(40, 20, 255))
    fins = mbuna_fins(cr, f, h=(3, 4.5), tail=(5, 5, 'truncate'), valley=0.9)
    bk = C(20, 8, 90)
    fx(fins, *[dict(col=bk, tip=C(26, 10, 90), alpha=(236, 222))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# moorii 42x20 - tmo_07 / _01: LONGER and lower-backed than duboisi, L/D ~3, a rounded head and a low blunt snout; dark BROWN-black with
# a broad RED-ORANGE BLAZE across the middle of the body; dark fins, the dorsal edged red.
def moorii(f):
    W, H = 42, 20
    cr = Creature(W, H)
    outline(cr, 8, 38, top=[(0, 9.0), (0.12, 8.0), (0.3, 6.8), (0.5, 6.2), (0.66, 6.2), (0.8, 6.8), (0.9, 8.0), (0.96, 9.6), (1, 10.8)],
            bot=[(0, 11.0), (0.12, 12.0), (0.3, 13.2), (0.5, 13.8), (0.7, 13.8), (0.86, 13.2), (0.95, 12.4), (1, 11.8)])   # long, low back, blunt low snout
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (24, 10, 60))
    band = slant(cr, 0.5, 3.0, 2.5); V.mark(band, fixed=C(56, 60, 38))
    rows = {}
    for x, y in band: rows.setdefault(y, []).append(x)
    soft = [(min(xs) - 1, y) for y, xs in rows.items() if y % 2] + [(max(xs) + 1, y) for y, xs in rows.items() if not y % 2] + \
           [(min(xs) - 2, y) for y, xs in rows.items() if y % 4 == 1] + [(max(xs) + 2, y) for y, xs in rows.items() if y % 4 == 2]
    V.mark(soft, fixed=C(50, 54, 38))                                                                # the red dithers out into the black                                                                # ragged, softer band edges (Khoi 28 Nov)
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.42, C(40, 20, 50))
    fins = mbuna_fins(cr, f, h=(2.5, 4), tail=(6, 4.5, 'emarginate'), valley=0.9)
    bk, red = C(22, 10, 60), C(52, 56, 35)
    fx(fins, dict(col=bk, tip=bk, alpha=(232, 216)), dict(col=bk, tip=red, tip_from=0.75, alpha=(236, 222)),
       dict(col=bk, tip=red, tip_from=0.75, alpha=(236, 222)), dict(col=bk, tip=bk, alpha=(232, 216)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# brichardi 40x20 - bri_04 / _05: SLIM, L/D ~3.4, a smooth head, the snout at mid-height; pale beige-tan, a dark bar and a yellow
# spot on the gill cover; a LYRE tail with long lobes, the dorsal, anal and tail tips trailing WHITE-tipped streamers.
def brichardi(f):
    W, H = 40, 20
    cr = Creature(W, H)
    outline(cr, 9, 36, top=[(0, 8.8), (0.12, 7.8), (0.3, 6.6), (0.5, 6.0), (0.66, 6.2), (0.8, 7.0), (0.92, 8.2), (1, 9.6)],
            bot=[(0, 10.8), (0.12, 11.8), (0.3, 13.0), (0.5, 13.4), (0.68, 13.2), (0.84, 12.4), (0.95, 11.2), (1, 10.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (72, 18, 80))
    x = at(cr, 0.82); V.mark([(x, y) for y in range(ypos(cr, x, 0.3), ypos(cr, x, 0.55) + 1)], fixed=C(26, 10, 80))
    V.mark([(x + 1, ypos(cr, x + 1, 0.3))], fixed=C(82, 60, 95))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.4, C(70, 16, 80))
    b = BEND[f]; fin, wh = C(70, 16, 80), C(92, 6, 90)
    fins = [fp.tail(cr, 8, 6, 'lyre', bend=b),
            fp.spiny(cr, 0.3, 0.74, 3, every=2, valley=0.9, lean=0.3),
            fp.edge(cr, 0.04, 0.32, 5, 'triangle', lean=0.9, flut=FL[f]),
            fp.edge(cr, 0.04, 0.28, 4.5, 'triangle', up=False, lean=0.9, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=wh, tip_from=0.8, alpha=(226, 210)), dict(col=fin, tip=C(80, 40, 95), tip_from=0.85, alpha=(226, 210)),
       dict(col=fin, tip=wh, tip_from=0.75, alpha=(226, 210)), dict(col=fin, tip=wh, tip_from=0.75, alpha=(226, 210)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Julidochromis regani 42x16 - jul_01 / _02: a TORPEDO, L/D ~4.5, the head pointed at mid-height; YELLOW-beige with FOUR BLACK
# lengthwise STRIPES; a long dorsal edged blue-white, a rounded tail.
def julidochromis(f):
    W, H = 42, 16
    cr = Creature(W, H)
    outline(cr, 7, 39, top=[(0, 6.8), (0.12, 6.0), (0.3, 5.2), (0.5, 4.8), (0.7, 4.8), (0.84, 5.2), (0.94, 6.2), (1, 7.2)],
            bot=[(0, 8.4), (0.12, 9.2), (0.3, 10.0), (0.5, 10.4), (0.7, 10.2), (0.86, 9.6), (0.95, 8.6), (1, 8.0)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44)
    V.fill(lambda x, y, u, v: (76, 40, 90))
    blk = C(16, 6, 80)
    for v in (0.0, 0.3, 0.6): V.mark(line_at(cr, 0.02, 0.9, v), fixed=blk)
    V.mark(line_at(cr, 0.06, 0.6, 0.88), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.4, C(72, 36, 90))
    b = BEND[f]; fin = C(70, 36, 88)
    fins = [fp.tail(cr, 5, 3.5, 'rounded', bend=b * 0.7),
            fp.edge(cr, 0.06, 0.8, 2.5, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.06, 0.3, 2.5, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=fin, alpha=(228, 212)), dict(col=C(22, 8, 80), tip=C(84, 20, 240), tip_from=0.6, alpha=(234, 220)),
       dict(col=C(22, 8, 80), tip=C(84, 20, 240), tip_from=0.6, alpha=(234, 220)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# lemon cichlid 38x18 - leu_05 / _03: SLIM, L/D ~3.6, a LONGER pointed head than the yellow lab, the snout at mid-height; bright
# ORANGE-YELLOW all over, the fins the same colour; a rounded tail.
def lemon_cichlid(f):
    W, H = 38, 20
    cr = Creature(W, H)
    outline(cr, 7, 35, top=[(0, 8.6), (0.09, 7.3), (0.28, 6.1), (0.46, 5.3), (0.59, 5.0), (0.72, 5.5), (0.83, 6.8), (0.93, 8.1), (0.98, 9.4), (1, 10.5)],
            bot=[(0, 12.3), (0.19, 14.4), (0.37, 15.1), (0.56, 14.6), (0.74, 13.8), (0.87, 13.1), (0.96, 12.0), (1, 11.2)])   # leu_05 grid (Khoi audit): deeper, big head
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (74, 60, 78))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(70, 50, 78))
    b = BEND[f]; org = C(72, 56, 78)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.7),
            fp.spiny(cr, 0.3, 0.72, 2.5, every=2, valley=0.9, lean=0.3),
            fp.edge(cr, 0.06, 0.32, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.28, 3, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=org, tip=C(76, 56, 80), alpha=(230, 214))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Altolamprologus calvus 40x26 - cal_05 / _06: VERY deep and compressed, L/D ~2.3, the back highest at 0.45, a CONCAVE forehead
# falling straight to a POINTED snout at mid-height; BLACK with rows of small WHITE spots and faint bars; dark fins dotted white.
def calvus(f):
    W, H = 40, 26
    cr = Creature(W, H)
    outline(cr, 8, 36, top=[(0, 11.0), (0.12, 9.0), (0.3, 6.4), (0.45, 5.6), (0.58, 6.2), (0.7, 7.8), (0.8, 9.4), (0.9, 11.0), (1, 12.6)],
            bot=[(0, 14.0), (0.12, 16.0), (0.3, 18.6), (0.45, 19.4), (0.6, 19.0), (0.76, 17.6), (0.9, 15.6), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (26, 10, 270))
    for u in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68): V.mark(slant(cr, u, 0.9, 1.5), fixed=C(62, 10, 260))   # cal_05: pale bars on dark
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.42, C(36, 10, 270))
    fins = mbuna_fins(cr, f, spiny=(0.3, 0.7), h=(3.5, 5), anal=(0.08, 0.3, 5), tail=(5, 5, 'truncate'), valley=0.9)
    bk = C(22, 8, 270)
    fx(fins, *[dict(col=bk, tip=C(30, 8, 270), alpha=(236, 222))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


SPECIES = {
    'rl_tropheus_duboisi_swim_36x22_4f.png': (duboisi, 36, 22, 1),
    'rl_tropheus_moorii_swim_42x20_4f.png': (moorii, 42, 20, 1),
    'rl_brichardi_swim_40x20_4f.png': (brichardi, 40, 20, 1),
    'rl_julidochromis_swim_42x16_4f.png': (julidochromis, 42, 16, 1),
    'rl_lemon_cichlid_swim_38x20_4f.png': (lemon_cichlid, 38, 20, 1),
    'rl_calvus_swim_40x26_4f.png': (calvus, 40, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
