"""Remake v3, rift lake (rl) batch 8: the floor - Neothauma snail (the shells the shell dwellers live in), Tiphobia (the spiny
Tanganyika snail), Platythelphusa armata (Tanganyika crab), Potamonautes river crab, Limnocaridina shrimp, Pelusios (African mud
turtle).  Floor sheets on the approved bones (hs8 snail(), ap7 crab_legs front-on crab with move / idle / wave rows, bb7 prawn(),
cs8 crawl_turtle).  Each its own build: Neothauma a big glossy olive CONE with spiral ridges; Tiphobia a pale shell with LONG
SPINES on every whorl; Platythelphusa a small rounded crab with a spiny rim and pink-orange claws; Potamonautes a big dark crab
on RED-ORANGE legs; Limnocaridina a tiny clear shrimp with brown flecks; Pelusios a LOW, smooth, dark oval shell and a mottled
head (not the tall ap box turtle).  Photos: iNaturalist (CC, 28 Nov 2026), refs_rl8 (Potamonautes sidneyi and Pelusios
castaneus stand in for their genera; Limnocaridina had no photos).
usage: python remake_v3_rl8.py -> sheets in hd_paths.OUT"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_bb7 import prawn
from remake_v3_hs8 import snail
from remake_v3_ap7 import crab_legs
from remake_v3_cs8 import turtle_shell, crawl_turtle, down
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# Neothauma 26x20 - neo_03 / _05 / _06: a big glossy CONE of 5 whorls with a wide last whorl, OLIVE-brown with fine SPIRAL RIDGES;
# a grey foot.
def neothauma(f, md='move'):
    W, H = 26, 20
    wh = [(12.6, 13.6, 6.4, 4.6), (9.4, 9.6, 4.4, 3.0), (7.2, 6.8, 3.2, 2.1), (5.6, 4.8, 2.2, 1.5), (4.6, 3.4, 1.4, 1.0)]
    ridge = lambda x, y, w: 10 if y % 2 == 0 else 0
    return snail(f, md, W, H, [(50, 6, 80), (44, 6, 80), (36, 6, 78), (26, 6, 76)], wh, [50, 44, 38, 32, 26], 22, 95,
                 stripes=ridge, aperture=[(18, 15), (19, 15), (19, 16)], sole_x=(4, 23))


# Tiphobia 26x20 - tip_01 / _03: a pale cream-orange shell, the whorls ringed with LONG curved SPINES pointing out and up.
def tiphobia(f, md='move'):
    W, H = 26, 20
    wh = [(12.4, 14.4, 5.6, 3.6), (9.6, 10.6, 3.8, 2.4), (7.6, 7.8, 2.6, 1.7), (6.2, 5.8, 1.6, 1.1)]
    sp = [((8, 11), (4, 8)), ((12, 11), (12, 6)), ((16, 11), (20, 8)), ((7, 8), (4, 5)), ((11, 8), (12, 4)), ((6, 6), (3, 3))]
    return snail(f, md, W, H, [(62, 8, 75), (54, 8, 75), (46, 8, 72), (34, 8, 70)], wh, [86, 80, 74, 68, 62], 18, 70,
                 spines=sp, spine_c=C(74, 18, 65), aperture=[(17, 15), (18, 15), (18, 16)], sole_x=(4, 23))


# Platythelphusa armata 30x16 (3 rows) - pla_00 / _01: a SMALL crab, front-on; a rounded carapace with a SPINY rim, brown-olive;
# claws held up, PINK-orange tipped; slim legs.
def platythelphusa(f, md='move'):
    W, H = 30, 16; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 9, 20, top=[(0, 9.0), (0.1, 7.0), (0.5, 6.2), (0.9, 7.0), (1, 9.0)], bot=[(0, 10.6), (0.2, 11.6), (0.5, 12.0), (0.8, 11.6), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (44, 18, 95))
    V.mark([(x, 7) for x in range(11, 19)], dk=2)
    V.apply(); finish(cr)
    for x in (9, 10, mir(9), mir(10)): cr.extra.append((x, 7 if x in (10, mir(10)) else 8, A(C(30, 14, 95))))    # rim spines
    crab_legs(cr, W, floor, md, f, roots=[(9, 9), (9, 9), (9, 10), (9, 10)], knees=[(6, 7), (5, 8), (3, 9), (2, 10)],
              light=C(46, 16, 95), dark=C(30, 14, 95))
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, tip = C(56, 30, 40), C(48, 28, 40), C(70, 40, 20)
    for side in (-1, 1):
        x0 = 9 if side < 0 else mir(9) - 2
        pts = [(x0 + dx, 11 + dy - lift, cl if dy == 0 else cm) for dx in range(3) for dy in range(2)]
        fx_ = x0 + 3 if side < 0 else x0 - 1
        pts += [(fx_, 11 - lift - o, tip), (fx_, 12 - lift, tip)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (13, mir(13)):
        cr.extra += [(ex, 6, A(C(36, 16, 95))), (ex, 5 - up, A(EYE_K)), (ex, 4 - up, A(EYE_W))]
    return cr.render([])


# Potamonautes 38x18 (3 rows) - pot_03 / _06 / _00: a BIG river crab, front-on; a broad smooth DARK brown carapace; strong RED-ORANGE
# legs; big claws, the right larger, orange with dark fingers.
def potamonautes(f, md='move'):
    W, H = 38, 18; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 11, 26, top=[(0, 10.0), (0.1, 7.4), (0.3, 6.4), (0.5, 6.2), (0.7, 6.4), (0.9, 7.4), (1, 10.0)],
            bot=[(0, 11.8), (0.15, 13.0), (0.5, 13.6), (0.85, 13.0), (1, 11.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (30, 14, 50))
    V.mark([(x, 7) for x in range(14, 24)], dk=2)
    V.mark([(16, 10), (21, 10)], dk=-3)
    V.apply(); finish(cr)
    crab_legs(cr, W, floor, md, f, roots=[(11, 10), (11, 10), (11, 11), (11, 11)], knees=[(8, 7), (6, 8), (4, 9), (2, 10)],
              light=C(54, 48, 40), dark=C(42, 44, 38))
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, cd, fing = C(58, 50, 45), C(50, 48, 42), C(42, 44, 40), C(20, 10, 50)
    for side, big in ((-1, False), (1, True)):
        w_, h_ = (5, 4) if big else (4, 3)
        x0 = 10 if side < 0 else mir(10) - (w_ - 1)
        pts = [(x0 + dx, 13 + dy - lift - (1 if big else 0), cl if dy == 0 else (cm if dy < h_ - 1 else cd)) for dx in range(w_) for dy in range(h_)]
        fx_ = x0 + w_ if side < 0 else x0 - 1
        pts += [(fx_, 13 - lift - o - (1 if big else 0), fing), (fx_, 13 + h_ - 1 - lift - (1 if big else 0), fing)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts if 0 <= y < H]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (17, mir(17)):
        cr.extra += [(ex, 6, A(C(30, 14, 50))), (ex, 5 - up, A(EYE_K)), (ex, 4 - up, A(EYE_W))]
    return cr.render([])


# Limnocaridina 26x10: a TINY clear shrimp, a short rostrum, faint BROWN flecks along the side.
def limnocaridina(f, md='move'):
    im = prawn(f, md, 26, 10, 5, 18,
               top=[(0, 5.6), (0.25, 4.4), (0.45, 3.8), (0.65, 4.0), (0.9, 4.2), (1, 5.0)],
               bot=[(0, 6.6), (0.3, 7.0), (0.6, 7.2), (0.9, 7.0), (1, 6.4)],
               body_c=(76, 10, 70), leg=C(66, 10, 70), ant=C(66, 10, 70), rostrum=[(1, 0), (2, 0)],
               alpha=222, seg=(0.15, 0.3, 0.45), legs_u=(0.62, 0.74, 0.86), fan_n=4)
    px = im.load()
    for x in range(7, 18, 3):
        if px[x, 5][3]: px[x, 5] = A(C(46, 26, 50), px[x, 5][3])
    return im


# Pelusios 38x16 - pel_03 / _00 / _06: an African mud turtle, a LOW, smooth, dark brown-black OVAL shell; a broad head MOTTLED with
# fine yellow vermiculations; grey legs, a short tail.
PEL = {'K': C(18, 6, 80), 'D': C(28, 8, 80), 'M': C(38, 10, 80), 'L': C(50, 12, 80), 'Y': C(70, 40, 90), 'J': C(62, 26, 85),
       'E': EYE_W, 'B': EYE_K, 'C': C(16, 6, 80), 'S': C(30, 8, 80)}
PEL_HEAD = ["......KKK...",
            "....KKMYMK..",
            "KKKKMYMMEMK.",
            "MMMMMMYMBMMK",
            "DDDDDJJJJK.."]


def pelusios(f, md='move'):
    W, H = 38, 16

    def shell():
        return turtle_shell(W, H, (5, 29, down([(0, 10.2), (0.1, 8.0), (0.25, 6.0), (0.45, 5.0), (0.6, 4.9), (0.75, 5.4), (0.88, 6.8),
                                               (0.96, 8.6), (1, 9.8)], 2),
                                   down([(0, 10), (0.12, 10.5), (0.3, 11.0), (0.5, 11.3), (0.7, 11.2), (0.88, 10.8), (1, 10)], 2)),
                            ((22, 8, 80), (40, 14, 85)), seams=((0.3, -1), (0.52, 0), (0.74, 1)))
    tail = [(4, 12, 'M'), (3, 13, 'D')]
    return crawl_turtle(f, md, W, H, PEL, PEL_HEAD, (26, 8), (21, 13), (7, 13), tail, shell)


SPECIES = {
    'rl_neothauma_move_26x20_4f.png': (neothauma, 26, 20, 2),
    'rl_tiphobia_move_26x20_4f.png': (tiphobia, 26, 20, 2),
    'rl_platythelphusa_move_30x16_4f.png': (platythelphusa, 30, 16, 3),
    'rl_potamonautes_move_38x18_4f.png': (potamonautes, 38, 18, 3),
    'rl_limnocaridina_move_26x10_4f.png': (limnocaridina, 26, 10, 2),
    'rl_pelusios_move_38x16_4f.png': (pelusios, 38, 16, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
