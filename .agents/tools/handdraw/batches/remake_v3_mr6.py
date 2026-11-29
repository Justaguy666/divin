"""Remake v3, muddy river (mr) batch 6: the floor - giant river prawn (Macrobrachium rosenbergii), Chinese pond mussel
(Sinanodonta woodiana), Chinese mystery snail (Cipangopaludina / Margarya chinensis), matamata (Chelus fimbriata), snail-eating
turtle (Malayemys subtrijuga).  Floor sheets on the approved bones (bb7 prawn(), fs7-style mussel, hs8 snail(), cs8 turtle_shell /
crawl_turtle).  Own builds: the prawn with very LONG BLUE claws and a banded blue-grey body; the pond mussel a ROUND swollen shell,
olive-brown with growth rings; the mystery snail a big OLIVE globe with a tall spire; the matamata a FLAT, knobbly ridged shell and a
long neck with a flat triangular head and skin fringes; Malayemys a domed keeled shell and a big dark head with CREAM stripes.
Colours from the photos (iNaturalist, CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_mr6.
usage: python remake_v3_mr6.py -> sheets in hd_paths.OUT"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math, re
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
from remake_v3_bb7 import prawn
from remake_v3_hs8 import snail
from remake_v3_cs8 import turtle_shell, crawl_turtle, down
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# giant river prawn 56x18 - mac_08 (studio) / _10: a big prawn with a long toothed rostrum, blue-grey and brown BANDED body, and very
# LONG BLUE claws held forward with orange joints.
def giant_river_prawn(f, md='move'):
    return prawn(f, md, 56, 18, 8, 32,
                 top=[(0, 10.0), (0.15, 8.6), (0.3, 7.2), (0.45, 6.6), (0.6, 7.0), (0.85, 7.0), (0.95, 7.6), (1, 8.8)],
                 bot=[(0, 11.6), (0.2, 12.4), (0.45, 12.8), (0.8, 12.4), (1, 11.0)],
                 body_c=(54, 14, 70), leg=C(48, 14, 70), ant=C(56, 14, 60),
                 rostrum=[(1, 0), (2, 0), (3, -1), (4, -1), (5, -2)], teeth=[(1, -1), (3, -2)],
                 chel=True, chel_c=(C(46, 34, 260), C(34, 30, 260), C(62, 50, 55)), joints=(5,),
                 stripe=C(40, 16, 60), alpha=235, seg=(0.12, 0.24, 0.36, 0.48))


# Chinese pond mussel 26x14 - sin_09 / _00: a ROUND swollen shell (L/H ~1.5), olive-brown with dark GROWTH RINGS, paler at the beak;
# half buried, a pale foot at the front.
def chinese_pond_mussel(f, md='move'):
    W, H = 26, 14
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    push = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    for (x, y) in [(20, 12), (21, 12), (21, 13), (22, 13), (20, 13)]:
        px[x + push, y] = A(C(74, 16, 60) if y < 13 else C(62, 16, 60))
    for (x, y, c) in [(2, 6 - (tw > 0), C(30, 8, 80)), (3, 6, C(56, 10, 80)), (2, 8, C(30, 8, 80)), (3, 8, C(56, 10, 80))]:
        px[x, y] = A(c)
    cx, cy, a, b = 12.5, 7.4, 10.2, 6.0
    shell = {(x, y) for y in range(H - 1) for x in range(W) if ((x + 0.5 - cx) / a) ** 2 + ((y + 0.5 - cy) / b) ** 2 <= 1.0}
    for (x, y) in shell:
        edge = any((x + a_, y + b_) not in shell for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        k = 0 if y < 5 else (1 if y < 8 else (2 if y < 10 else 3))
        ring = math.hypot((x + 0.5 - 9.0) / 1.5, (y + 0.5 - 2.6) / 1.0)
        dark = int(ring) % 3 == 2 and not edge
        L = [50, 44, 38, 32][k] - (12 if edge else 0) - (10 if dark else 0)
        px[x, y] = A(C(L, 28, 62))
    px[8, 2] = A(C(66, 14, 85)); px[9, 2] = A(C(62, 14, 85))
    return im


# Chinese mystery snail 22x20 - cip_04 / _01: a big GLOBE of 5-6 rounded whorls with a TALL spire and deep sutures, OLIVE-green to
# olive-brown; a grey foot.
def chinese_mystery_snail(f, md='move'):
    W, H = 22, 20
    wh = [(11.0, 13.4, 6.6, 4.8), (9.0, 9.2, 4.2, 2.8), (7.8, 6.6, 2.8, 1.9), (7.0, 4.8, 1.8, 1.3)]           # globose, a short spire
    return snail(f, md, W, H, [(52, 6, 80), (46, 6, 80), (38, 6, 78), (28, 6, 76)], wh, [52, 46, 40, 34, 28], 22, 110,
                 aperture=[(15, 15), (16, 15), (16, 16)], sole_x=(4, 19))


TURT = {'K': C(18, 6, 70), 'D': C(28, 10, 70), 'M': C(38, 12, 70), 'L': C(50, 14, 70), 'Y': C(84, 26, 90), 'J': C(46, 16, 60),
        'E': EYE_W, 'B': EYE_K, 'C': C(16, 6, 70), 'S': C(30, 10, 70), 'R': C(56, 18, 60)}

# matamata 44x16 - mat_02 / _03 / _06: a LOW shell with a ROUGH sawtooth profile - three keels of conical knobs - and a flared,
# scalloped rim; brown-orange (mat_02 / _06; dark grey when muddy); a long THICK neck with skin FRINGES along its side and a FLAT
# TRIANGULAR head, wide at the back, ending in a small snorkel snout; tiny eyes.
MATP = {'K': C(20, 10, 60), 'D': C(30, 16, 60), 'M': C(40, 22, 62), 'L': C(52, 26, 65), 'Y': C(84, 26, 90), 'J': C(46, 20, 60),
        'E': EYE_W, 'B': EYE_K, 'C': C(18, 8, 60), 'S': C(34, 16, 60), 'R': C(58, 30, 60)}
MAT_HEAD = ["...........KKK.....",           # Khoi 28 Nov: a cleaner head - a thinner neck (3 rows) widening into a FLAT
            "..........KMLMKK...",           # TRIANGULAR head (5 rows) highest behind the eye, sloping to a thin
            "KKKKKKKKKKMMMMBMKK.",           # snorkel tip; a few irregular skin tufts under the neck (not a comb)
            "MLMMMLMMMMMMMMMMMLK",
            "DDJDDDDJDDDDDDDDK..",
            "..R....R..........."]


def matamata(f, md='move'):
    W, H = 44, 16

    def shell():
        sh = turtle_shell(W, H, (3, 26, down([(0, 10.2), (0.1, 8.6), (0.3, 7.6), (0.5, 7.2), (0.7, 7.4), (0.88, 8.4), (1, 10.0)], 1),
                                    down([(0, 10.2), (0.12, 10.8), (0.3, 11.2), (0.5, 11.4), (0.7, 11.2), (0.88, 10.8), (1, 10.2)], 1)),
                          ((40, 26, 55), (50, 26, 60)), seams=((0.3, -1), (0.52, 0), (0.74, 1)))
        kc, kl = C(28, 18, 55), C(52, 30, 60)
        for x in range(sh.x0 + 2, sh.x1 - 1, 4):                                                     # the knobby keels: a sawtooth top
            t = sh.prof[x][0]
            sh.extra += [(x, t - 1, A(kl)), (x, t - 2, A(kc)), (x + 1, t - 1, A(kc))]
        for x in range(sh.x0, sh.x1 + 1, 3):                                                          # the scalloped rim
            sh.extra.append((x, sh.prof[x][1] + 1, A(C(30, 18, 55))))
        return sh
    tail = [(2, 12, 'M'), (1, 13, 'D')]
    return crawl_turtle(f, md, W, H, MATP, MAT_HEAD, (26, 7), (22, 13), (5, 13), tail, shell)


# snail-eating turtle 34x16 - mal_05 / _06: a DOMED brown shell with a low keel and a pale rim; a BIG dark head with CREAM stripes
# (one along the nose and over the eye, one below the eye).
MAL_HEAD = ["....KKKK..",
            "..KKYKKKKK",
            "KKKYKKKBYK",
            "MMKKYYYYKK",
            "DDDDJJJJK."]


def snail_eating_turtle(f, md='move'):
    W, H = 34, 16

    def shell():
        return turtle_shell(W, H, (4, 25, down([(0, 10.2), (0.1, 7.6), (0.25, 5.2), (0.45, 4.0), (0.6, 3.9), (0.75, 4.6), (0.88, 6.6),
                                               (0.96, 8.6), (1, 9.8)], 2),
                                   down([(0, 10), (0.12, 10.5), (0.3, 11.0), (0.5, 11.3), (0.7, 11.2), (0.88, 10.8), (1, 10)], 2)),
                            ((32, 16, 60), (70, 24, 85)), seams=((0.3, -1), (0.52, 0), (0.74, 1)))
    tail = [(3, 12, 'M'), (2, 13, 'D')]
    return crawl_turtle(f, md, W, H, TURT, MAL_HEAD, (24, 7), (20, 13), (6, 13), tail, shell)


SPECIES = {
    'mr_giant_river_prawn_move_56x18_4f.png': (giant_river_prawn, 2),
    'mr_chinese_pond_mussel_move_26x14_4f.png': (chinese_pond_mussel, 2),
    'mr_chinese_mystery_snail_move_22x20_4f.png': (chinese_mystery_snail, 2),
    'mr_matamata_move_44x16_4f.png': (matamata, 2),
    'mr_snail_eating_turtle_move_34x16_4f.png': (snail_eating_turtle, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
