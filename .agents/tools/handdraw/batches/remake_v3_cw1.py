"""Remake v3, cold water batch 1 (small shore fish): two-spotted goby, poor cod, goldsinny wrasse, rock cook wrasse, corkwing
wrasse, cunner.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body TRACED from photos
with shapes.outline() (rule A), each with its own build: the slim HOVERING goby with a blunt head and two dorsals, the small
round-bellied poor cod with three dorsals, two anals and a chin barbel, the SLENDER goldsinny, the STOCKY short rock cook, the DEEP
corkwing, the long-headed POINTED-snout cunner.  No mouths (rule G).  Photos: Wikimedia Commons / iNaturalist / FishBase /
Seasearch (26 Nov 2026).
usage: python remake_v3_cw1.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge


# ------------------------------------------------------------------------------------------------ two-spotted goby 30x18
# photos (Gobiusculus flavescens; hovers in shoals over kelp): SLIM, L/D ~5, a BLUNT rounded head with the eyes set high; red-brown
# back with 4-5 PALE SADDLES, a pale silvery belly, a round DARK SPOT at the tail base ringed pale, a second dark spot under the
# first dorsal (males, with blue flecks); two separate dorsals, a rounded tail, a small pelvic disc.
def two_spotted_goby(f):
    W, H = 30, 18
    cr = Creature(W, H)
    outline(cr, 5, 26, top=[(0, 8.2), (0.2, 7.6), (0.5, 6.6), (0.75, 6.2), (0.9, 6.4), (1, 7.8)],
            bot=[(0, 9.8), (0.2, 10.4), (0.5, 11.2), (0.78, 11.4), (0.93, 10.8), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (50, 30, 50), (62, 24, 55), (84, 8, 80)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.7) else (back if v < 0.4 else flank))
    for u in (0.2, 0.38, 0.56, 0.74): V.mark(vbar(cr, u, 0.0, 0.3), fixed=C(76, 14, 70))              # pale saddles
    x = at(cr, 0.05); V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5)), (x, ypos(cr, x, 0.5) - 1)], fixed=C(20, 12, 40))
    x = at(cr, 0.62); V.mark([(x, ypos(cr, x, 0.55)), (x + 1, ypos(cr, x + 1, 0.55))], fixed=C(26, 14, 40))
    V.mark([(at(cr, 0.5), ypos(cr, at(cr, 0.5), 0.4)), (at(cr, 0.3), ypos(cr, at(cr, 0.3), 0.45))], fixed=C(70, 30, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.24, C(60, 24, 55))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 3.5, 'rounded', bend=b),
            fp.edge(cr, 0.54, 0.68, 4, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.22, 0.46, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.42, 3, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(66, 20, 55), tip=C(74, 14, 55), alpha=(200, 180))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.72))


# ------------------------------------------------------------------------------------------------ poor cod 34x20
# photos (Trisopterus minutus): a SMALL cod, L/D ~3.6, a ROUND full belly and a small head with a big eye; COPPERY-BRONZE back fading
# to silvery-pink sides and a white belly, a small DARK SPOT at the pectoral base; THREE rounded dorsals, TWO anals (the first long),
# a short CHIN BARBEL, a square tail.
def poor_cod(f):
    W, H = 34, 20
    cr = Creature(W, H)
    outline(cr, 5, 29, top=[(0, 9), (0.2, 8.2), (0.5, 6.6), (0.75, 6.2), (0.9, 6.8), (1, 8.6)],
            bot=[(0, 10.6), (0.2, 11.6), (0.5, 13.4), (0.72, 13.6), (0.9, 12.6), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (52, 30, 62), (70, 16, 50), (88, 6, 70)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.66) else (back if v < 0.36 else flank))
    x = at(cr, 0.7); V.mark([(x, ypos(cr, x, 0.6)), (x + 1, ypos(cr, x + 1, 0.6))], fixed=C(24, 12, 50))   # pectoral-base spot
    V.mark([(xx, ypos(cr, xx, 0.34)) for xx in range(at(cr, 0.1), at(cr, 0.78))], dk=1)                    # pale lateral line
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(66, 20, 55))
    t, bb = cr.prof[at(cr, 0.92)]
    barbel(cr, (at(cr, 0.92), bb), [(0, 1), (-1, 2)], C(60, 14, 55), sway=FL[f] * 0.5)
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4.5, 'truncate', bend=b),
            fp.edge(cr, 0.6, 0.72, 4, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.38, 0.54, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.12, 0.3, 3, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.34, 0.58, 3, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.edge(cr, 0.1, 0.28, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(62, 16, 55), tip=C(70, 12, 55), alpha=(210, 190))] * 6)
    return cr.render(paired(cr, fins, f, pelvic_u=0.8))


# ------------------------------------------------------------------------------------------------ goldsinny wrasse 34x18
# photos (Ctenolabrus rupestris): SLENDER, L/D ~4, a small pointed head; GOLDEN-BROWN to orange-red, paler below, a BLACK SPOT on the
# TOP of the tail base and another at the FRONT of the dorsal fin; a long continuous dorsal (spiny then soft), a long anal, a
# rounded tail.
def goldsinny_wrasse(f):
    W, H = 34, 18
    cr = Creature(W, H)
    outline(cr, 5, 29, top=[(0, 8.2), (0.2, 7.6), (0.45, 6.8), (0.6, 6.7), (0.8, 7.1), (0.93, 7.8), (1, 8.5)],   # real proportions: a slim
            bot=[(0, 9.6), (0.2, 10.4), (0.45, 11.2), (0.6, 11.2), (0.8, 10.7), (0.93, 10), (1, 9.2)])   # little wrasse, pointed snout
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (56, 40, 60), (66, 36, 68), (80, 20, 80)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.72) else (back if v < 0.34 else flank))
    x = at(cr, 0.04); V.mark([(x, cr.prof[x][0] + 1), (x + 1, cr.prof[x + 1][0] + 1), (x, cr.prof[x][0] + 2)], fixed=C(18, 10, 40))
    V.mark(dots(cr, 0.1, 0.8, 0.4, 0.6, 3, 2, seed=211), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(62, 34, 60))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b),
            fp.edge(cr, 0.12, 0.76, 3, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.46, 2.5, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(58, 38, 55), tip=C(66, 34, 60), alpha=(214, 196))] * 3)
    fins[1]['fx'].update(col=C(22, 12, 40), tip=C(58, 38, 55), tip_from=0.0)
    out = paired(cr, fins, f, pelvic_u=0.74)
    im = cr.render(out); px = im.load()
    xd = at(cr, 0.74); yd = cr.prof[xd][0] - 1                                                         # black spot on the dorsal front
    for (dx, dy) in ((0, 0), (1, 0), (0, -1)):
        if px[xd + dx, yd + dy][3]: px[xd + dx, yd + dy] = (*C(18, 10, 40)[:3], 255)
    return im


# ------------------------------------------------------------------------------------------------ rock cook wrasse 30x20
# photos (Centrolabrus exoletus): SMALL and STOCKY, L/D ~3, a short head with a short snout; GREENISH-BROWN with a bluish sheen,
# rows of small reddish dots, a pale belly, and a BROAD DARK BAND across the middle of the TAIL fin (pale edges); a long dorsal,
# an anal with spines, a rounded-square tail.
def rock_cook_wrasse(f):
    W, H = 30, 20
    cr = Creature(W, H)
    outline(cr, 6, 26, top=[(0, 8.6), (0.2, 7.6), (0.45, 5.8), (0.58, 5.6), (0.76, 6.2), (0.9, 7.4), (1, 8.8)],   # real proportions:
            bot=[(0, 10.6), (0.2, 11.8), (0.45, 13.4), (0.6, 13.3), (0.8, 12.4), (0.93, 11.2), (1, 10)])   # wrasse snout
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (46, 22, 140), (56, 18, 120), (76, 12, 90)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.72) else (back if v < 0.36 else flank))
    V.mark(dots(cr, 0.12, 0.82, 0.3, 0.7, 3, 2, jit=1, seed=212), fixed=C(50, 40, 35))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(56, 30, 60))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'truncate', bend=b),
            fp.edge(cr, 0.14, 0.74, 3, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.42, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(48, 18, 120), tip=C(56, 16, 120), alpha=(214, 196))] * 3)
    fins[0]['fx'].update(col=C(70, 10, 100), tip=C(70, 10, 100))
    out = paired(cr, fins, f, pelvic_u=0.72)
    im = cr.render(out); px = im.load()
    xb = cr.x0 - 3                                                                                    # dark band across the tail fin
    for xx in (xb, xb - 1):
        for y in range(H):
            if 0 <= xx < W and px[xx, y][3]: px[xx, y] = (*C(20, 10, 60)[:3], px[xx, y][3])
    return im


# ------------------------------------------------------------------------------------------------ corkwing wrasse 34x22
# photos (Symphodus melops): DEEP and compressed, L/D ~2.6, a high rounded back and a short snout; MOTTLED green-brown with darker
# irregular BARS, a dark SPOT in the middle of the tail base, a dark COMMA mark behind the eye; blue lines on the cheek (males);
# long dorsal, rounded tail.
def corkwing_wrasse(f):
    W, H = 34, 22
    cr = Creature(W, H)
    outline(cr, 6, 30, top=[(0, 9.6), (0.18, 8.4), (0.42, 5.8), (0.55, 5.3), (0.72, 5.9), (0.88, 7.4), (1, 9.4)],   # real proportions:
            bot=[(0, 12), (0.18, 13.6), (0.42, 15.4), (0.56, 15.6), (0.76, 14.6), (0.92, 12.8), (1, 11.4)])   # wrasse snout
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (46, 26, 105), (54, 24, 95), (70, 20, 85)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.34 else flank))
    for u in (0.22, 0.4, 0.58): V.mark(vbar(cr, u, 0.05, 0.75, w=2), dk=-2)                          # irregular dark bars
    V.mark(dots(cr, 0.1, 0.8, 0.15, 0.7, 4, 3, jit=1, seed=213), dk=1)
    x = at(cr, 0.04); V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5)), (x, ypos(cr, x, 0.5) + 1)], fixed=C(18, 10, 60))
    xe = at(cr, 0.78); V.mark([(xe, ypos(cr, xe, 0.36)), (xe, ypos(cr, xe, 0.36) + 1), (xe - 1, ypos(cr, xe, 0.36) + 2)], fixed=C(20, 10, 60))
    V.mark([(at(cr, 0.9), ypos(cr, at(cr, 0.9), 0.6)), (at(cr, 0.88), ypos(cr, at(cr, 0.88), 0.66))], fixed=C(66, 30, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(56, 26, 90))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4.5, 'rounded', bend=b),
            fp.edge(cr, 0.12, 0.74, 3.5, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.42, 3.5, 'rounded', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(44, 22, 100), tip=C(54, 20, 100), alpha=(214, 196))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ cunner 38x20
# photos (Tautogolabrus adspersus): STOUT but LONG-HEADED, L/D ~3.2, a straight sloping forehead to a POINTED snout, thick lips (no
# mouth drawn); OLIVE-BROWN to reddish mottled with darker blotches, a paler belly; a long spiny-then-soft dorsal, a rounded tail.
def cunner(f):
    W, H = 38, 20
    cr = Creature(W, H)
    outline(cr, 6, 33, top=[(0, 8.8), (0.18, 8), (0.42, 6), (0.6, 5.6), (0.78, 6.4), (0.94, 8.2), (1, 9.4)],
            bot=[(0, 10.8), (0.2, 12), (0.45, 13.8), (0.7, 13.6), (0.88, 12.4), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (42, 20, 70), (50, 22, 60), (66, 20, 60)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.36 else flank))
    V.mark(dots(cr, 0.06, 0.86, 0.1, 0.75, 4, 3, shape=((0, 0), (1, 0), (0, 1)), jit=1, seed=214), dk=-2)   # dark blotches
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(50, 22, 60))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4.5, 'rounded', bend=b),
            fp.spiny(cr, 0.4, 0.74, 3.5, every=2, valley=0.6),
            fp.edge(cr, 0.12, 0.4, 3.5, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.4, 3, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(44, 20, 65), tip=C(52, 20, 65), alpha=(214, 196))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.72))


SPECIES = {
    'cw_two_spotted_goby_swim_30x18_4f.png': (two_spotted_goby, 30, 18, 1),
    'cw_poor_cod_swim_34x20_4f.png': (poor_cod, 34, 20, 1),
    'cw_goldsinny_wrasse_swim_34x18_4f.png': (goldsinny_wrasse, 34, 18, 1),
    'cw_rock_cook_wrasse_swim_30x20_4f.png': (rock_cook_wrasse, 30, 20, 1),
    'cw_corkwing_wrasse_swim_34x22_4f.png': (corkwing_wrasse, 34, 22, 1),
    'cw_cunner_swim_38x20_4f.png': (cunner, 38, 20, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
