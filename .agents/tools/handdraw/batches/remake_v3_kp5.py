"""Remake v3, koi pond (kp) batch 5: the floor - Japanese pond turtle (Mauremys japonica), Japanese freshwater crab (sawagani,
Geothelphusa dehaani), Japanese lake prawn (Palaemon paucidens), Japanese mystery snail (Heterogen japonica), Semisulcospira
libertina, Japanese pond mussel (Sinanodonta lauta).  Floor sheets on the approved bones (cs8 crawl_turtle, rr5 front-on crab, bb7
prawn(), hs8 snail(), fs7-style mussel).  Own builds: the pond turtle a low keeled tan-brown shell with a SERRATED rear edge; the
sawagani a small smooth blue-grey crab on pale legs; the lake prawn clear with brown bands and a long rostrum; Heterogen a big olive
cone; Semisulcospira a dark slim spindle with an ERODED tip; the mussel an ELONGATE greenish-yellow oval with dark rays.
Colours from the photos (iNaturalist, CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_kp5.
usage: python remake_v3_kp5.py -> sheets in hd_paths.OUT"""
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
from remake_v3_ap7 import crab_legs
from remake_v3_cs8 import turtle_shell, crawl_turtle, down
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)

MJ = {'K': C(20, 8, 75), 'D': C(30, 12, 75), 'M': C(42, 16, 78), 'L': C(54, 18, 80), 'Y': C(74, 30, 85), 'J': C(50, 16, 80),
      'E': EYE_W, 'B': EYE_K, 'C': C(18, 6, 70), 'S': C(34, 12, 75), 'R': C(60, 20, 80)}
MJ_HEAD = ["....KKKK..",                     # Japanese pond turtle - mau_00 / _07 / _08: a smooth olive-brown head, a pointed snout,
           "..KKMLLMK.",                     # a fine pale line behind the eye
           "KKMMMMEMLK",
           "MMYYMMBMMK",
           "DDDDJJJJK."]


# Japanese pond turtle 40x16 - mau_00 / _07 / _09: a LONG LOW oval tan-brown shell (L/H ~2.6) with a low middle keel - flat-topped -
# and a SERRATED rear edge.
def pond_turtle(f, md='move'):
    W, H = 40, 16

    def shell():
        sh = turtle_shell(W, H, (4, 30, down([(0, 10.2), (0.06, 7.6), (0.18, 4.8), (0.34, 3.4), (0.6, 3.2), (0.8, 4.2), (0.93, 6.6), (1, 9.8)], 2),
                                    down([(0, 10), (0.12, 10.5), (0.3, 11.0), (0.5, 11.3), (0.7, 11.2), (0.88, 10.8), (1, 10)], 2)),
                          ((44, 24, 70), (64, 30, 80)), seams=((0.3, -1), (0.52, 0), (0.74, 1)))
        for k, x in enumerate(range(sh.x0, sh.x0 + 6)):                                              # the serrated rear rim
            if k % 2 == 0: sh.extra.append((x, sh.prof[x][1] + 1, A(C(36, 20, 70))))
        return sh
    return crawl_turtle(f, md, W, H, MJ, MJ_HEAD, (28, 8), (24, 13), (6, 13), [(3, 12, 'M'), (2, 13, 'D')], shell)


# sawagani 28x14 - saw_01 / _05 (blue form): a SMALL smooth rounded crab, the carapace blue-grey, pale cream claws and legs.
def sawagani(f, md='move'):
    W, H = 28, 14; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 8, 19, top=[(0, 8.0), (0.12, 6.0), (0.3, 5.2), (0.5, 5.0), (0.7, 5.2), (0.88, 6.0), (1, 8.0)],
            bot=[(0, 9.4), (0.15, 10.2), (0.5, 10.6), (0.85, 10.2), (1, 9.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (56, 16, 250))
    V.apply(); finish(cr)
    crab_legs(cr, W, floor, md, f, roots=[(8, 8), (8, 8), (8, 9), (8, 9)], knees=[(6, 5), (4, 6), (2, 7), (1, 8)],
              light=C(80, 14, 80), dark=C(68, 16, 75))
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, cd, fing = C(84, 12, 80), C(76, 14, 78), C(66, 16, 75), C(60, 30, 50)
    for side in (-1, 1):
        w_, h_ = 3, 3
        x0 = 7 if side < 0 else mir(7) - (w_ - 1)
        pts = [(x0 + dx, 10 + dy - lift, cl if dy == 0 else (cm if dy < h_ - 1 else cd)) for dx in range(w_) for dy in range(h_)]
        fx_ = x0 + w_ if side < 0 else x0 - 1
        pts += [(fx_, 10 - lift - o, fing), (fx_, 10 + h_ - 1 - lift, fing)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts if 0 <= y < H]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (11, mir(11)):
        cr.extra += [(ex, 4, A(C(56, 16, 250))), (ex, 3 - up, A(EYE_K)), (ex, 2 - up, A(EYE_W))]
    return cr.render([])


# Japanese lake prawn 40x14 - pal_02 / _03 / _06: a slim CLEAR prawn with brown-red BANDS and lines, a long toothed rostrum, thin claws.
def lake_prawn(f, md='move'):
    im = prawn(f, md, 40, 14, 6, 26,
               top=[(0, 8.0), (0.15, 6.8), (0.3, 5.6), (0.45, 5.0), (0.6, 5.4), (0.85, 5.4), (0.95, 6.0), (1, 7.0)],
               bot=[(0, 9.2), (0.2, 9.8), (0.45, 10.2), (0.8, 9.8), (1, 8.6)],
               body_c=(80, 12, 70), leg=C(70, 14, 60), ant=C(66, 14, 60), rostrum=[(1, 0), (2, 0), (3, -1), (4, -1)], teeth=[(1, -1)],
               stripe=C(46, 30, 45), alpha=210, seg=(0.12, 0.24, 0.36, 0.48))
    px = im.load()
    for x in range(8, 26, 3):
        for y in range(4, 11):
            if px[x, y][3] and px[x, y][3] < 250: px[x, y] = A(C(48, 30, 45), px[x, y][3])
    return im


# Japanese mystery snail 24x22 - het_01 / _05 / _09: a big CONE of rounded whorls with deep sutures and a tall spire, olive-brown with
# darker spiral bands; a grey foot.
def mystery_snail(f, md='move'):
    W, H = 24, 22
    wh = [(12.0, 15.0, 6.6, 4.6), (11.0, 10.8, 4.6, 3.2), (10.4, 7.6, 3.4, 2.4), (10.0, 5.2, 2.4, 1.7), (9.8, 3.4, 1.6, 1.1)]   # an upright cone
    band = lambda x, y, w: 9 if (w, y) in {(0, 16), (0, 13), (1, 10)} else 0
    return snail(f, md, W, H, [(50, 6, 80), (44, 6, 80), (36, 6, 78), (26, 6, 76)], wh, [50, 44, 38, 32, 26], 26, 85,
                 stripes=band, aperture=[(16, 16), (17, 16), (17, 17)], sole_x=(4, 21))


# Semisulcospira 18x20 - sem_03 / _10: a SLIM dark spindle of 5 whorls, near-black brown, the TIP ERODED pale and blunt; a dark foot.
def semisulcospira(f, md='move'):
    W, H = 18, 20
    wh = [(8.8, 13.6, 4.2, 3.4), (8.2, 10.4, 3.2, 2.4), (7.8, 8.0, 2.5, 1.9), (7.4, 6.0, 1.9, 1.5), (7.2, 4.6, 1.3, 1.1)]
    return snail(f, md, W, H, [(40, 6, 70), (34, 6, 70), (28, 6, 68), (20, 6, 66)], wh, [30, 26, 22, 18, 15], 10, 60,
                 wL=[0, 0, 0, 10, 34], aperture=[(11, 15), (12, 15), (12, 16)], sole_x=(3, 16))


# Japanese pond mussel 28x12 - ani_03 / _08: an ELONGATE oval (L/H ~1.9), glossy greenish-yellow to brown with darker growth rings
# and faint green rays from the beak; half buried, a pale foot.
def pond_mussel(f, md='move'):
    W, H = 28, 12
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    push = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    for (x, y) in [(22, 10), (23, 10), (23, 11), (24, 11), (22, 11)]:
        px[x + push, y] = A(C(76, 14, 70) if y < 11 else C(64, 14, 70))
    for (x, y, c) in [(1, 5 - (tw > 0), C(30, 8, 80)), (2, 5, C(56, 10, 80)), (1, 7, C(30, 8, 80)), (2, 7, C(56, 10, 80))]:
        px[x, y] = A(c)
    cx, cy, a, b = 13.5, 6.0, 11.8, 5.2
    shell = {(x, y) for y in range(H - 1) for x in range(W) if ((x + 0.5 - cx) / a) ** 2 + ((y + 0.5 - cy) / b) ** 2 <= 1.0}
    for (x, y) in shell:
        edge = any((x + a_, y + b_) not in shell for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        k = 0 if y < 4 else (1 if y < 6 else (2 if y < 8 else 3))
        ring = math.hypot((x + 0.5 - 9.0) / 1.7, (y + 0.5 - 2.2) / 1.0)
        dark = int(ring) % 3 == 2 and not edge
        ray = False
        L = [60, 54, 46, 38][k] - (14 if edge else 0) - (10 if dark else 0)
        px[x, y] = A(C(L - 6, 34, 62))                                                    # glossy brown-olive (ani_03 / _08)
    px[9, 1] = A(C(70, 16, 85))
    return im


SPECIES = {
    'kp_japanese_pond_turtle_move_40x16_4f.png': (pond_turtle, 2),
    'kp_sawagani_move_28x14_4f.png': (sawagani, 3),
    'kp_lake_prawn_move_40x14_4f.png': (lake_prawn, 2),
    'kp_mystery_snail_move_24x22_4f.png': (mystery_snail, 2),
    'kp_semisulcospira_move_18x20_4f.png': (semisulcospira, 2),
    'kp_pond_mussel_move_28x12_4f.png': (pond_mussel, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
