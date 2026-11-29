"""Remake v3, rocky river (rr) batch 5: the floor - white-clawed crayfish (Austropotamobius pallipes), stone crayfish
(A. torrentium), river crab (Potamon fluviatile), freshwater pearl mussel (Margaritifera margaritifera), river nerite (Theodoxus
fluviatilis), river limpet (Ancylus fluviatilis), Gammarus pulex.  Floor sheets on the approved bones (fs7 crayfish(), rl8 /
ap7 front-on crab with move / idle / wave rows, fs7 mussel, hs8 snail(), crus1 amphipod()).  Each its own build: the white-
clawed crayfish olive-brown with PALE claw undersides; the stone crayfish SMALL and compact, orange-brown, a short rostrum; the
river crab a broad olive carapace on ORANGE legs; the pearl mussel a long KIDNEY shell, dark brown with amber growth bands; the
nerite a small dark dome with white ZIG-ZAG flecks; the limpet a low cap with its apex hooked back; the gammarus a grey-brown
curved comma.  Colours from the photos (iNaturalist, CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_rr5.
usage: python remake_v3_rr5.py -> sheets in hd_paths.OUT"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math, re
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_fs7 import crayfish
from remake_v3_hs8 import snail
from remake_v3_ap7 import crab_legs
from remake_v3_crus1 import amphipod
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# white-clawed crayfish 40x16 - wcc_00 / _05 / _07: a mid-sized crayfish, olive-brown, the carapace finely granular, a short
# pointed rostrum; broad claws whose UNDERSIDES and tips are PALE (the 'white claws').
def white_clawed_crayfish(f, md='move'):
    def marks(cr, V):
        V.mark(dots(cr, 0.56, 0.94, 0.12, 0.6, 2, 2, seed=501), dk=-1)
    return crayfish(f, md, 40, 16, 6, 27,
                    top=[(0, 8.4), (0.14, 7.8), (0.44, 7.4), (0.52, 6.4), (0.6, 5.6), (0.84, 5.4), (0.95, 6.0), (1, 7.6)],
                    bot=[(0, 11.0), (0.16, 11.6), (0.46, 12.0), (0.9, 12.0), (0.97, 11.4), (1, 10.2)],
                    body_c=(46, 18, 85), leg=C(40, 16, 80), ant=C(52, 14, 80), claw=C(48, 20, 80), claw_d=C(80, 6, 90),
                    tip=C(84, 6, 90), tub=C(80, 6, 90), chela='broad', rostrum=[(1, 1), (2, 1)], marks=marks, seg_dk=-2)


# stone crayfish 34x14 - stc_07 / _05 / _01: the SMALLEST, compact, smooth, ORANGE-BROWN; a short blunt rostrum, small broad claws.
def stone_crayfish(f, md='move'):
    return crayfish(f, md, 34, 14, 5, 22,
                    top=[(0, 6.6), (0.14, 6.0), (0.44, 5.6), (0.54, 4.8), (0.6, 4.2), (0.84, 4.0), (0.95, 4.6), (1, 6.0)],
                    bot=[(0, 9.2), (0.16, 9.8), (0.46, 10.2), (0.9, 10.2), (0.97, 9.6), (1, 8.6)],
                    body_c=(50, 30, 62), leg=C(46, 28, 60), ant=C(56, 24, 62), claw=C(52, 32, 60), claw_d=C(38, 28, 58),
                    tip=C(66, 30, 65), chela='broad', rostrum=[(1, 1)], seg_dk=-2)


# river crab 34x16 - pot_06 / _01 / _05 (front-on): a BROAD squarish OLIVE-BROWN carapace with a wrinkled front, ORANGE legs,
# two near-equal reddish-brown claws with pale fingertips.
def river_crab(f, md='move'):
    W, H = 34, 16; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 10, 23, top=[(0, 9.0), (0.12, 6.6), (0.3, 5.8), (0.5, 5.6), (0.7, 5.8), (0.88, 6.6), (1, 9.0)],
            bot=[(0, 10.6), (0.15, 11.6), (0.5, 12.0), (0.85, 11.6), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (40, 20, 85))
    V.mark([(x, 7) for x in range(13, 21) if x % 2], dk=-2)                                         # the wrinkled front
    V.apply(); finish(cr)
    crab_legs(cr, W, floor, md, f, roots=[(10, 9), (10, 9), (10, 10), (10, 10)], knees=[(7, 6), (5, 7), (3, 8), (1, 9)],
              light=C(60, 40, 60), dark=C(48, 36, 55))
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, cd, fing = C(50, 36, 45), C(44, 34, 42), C(36, 30, 40), C(76, 14, 70)
    for side in (-1, 1):
        w_, h_ = 4, 3
        x0 = 9 if side < 0 else mir(9) - (w_ - 1)
        pts = [(x0 + dx, 12 + dy - lift, cl if dy == 0 else (cm if dy < h_ - 1 else cd)) for dx in range(w_) for dy in range(h_)]
        fx_ = x0 + w_ if side < 0 else x0 - 1
        pts += [(fx_, 12 - lift - o, fing), (fx_, 12 + h_ - 1 - lift, fing)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts if 0 <= y < H]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (14, mir(14)):
        cr.extra += [(ex, 5, A(C(40, 20, 85))), (ex, 4 - up, A(EYE_K)), (ex, 3 - up, A(EYE_W))]
    return cr.render([])


# freshwater pearl mussel 28x12 - mar_03 / _08: a LONG KIDNEY-shaped shell (L/H ~2), the lower edge slightly CONCAVE; glossy dark
# brown with AMBER growth bands; half buried, a grey foot and siphons at the rear.
def pearl_mussel(f, md='move'):
    W, H = 28, 12
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    push = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    foot = C(70, 10, 70); foot_d = C(58, 10, 70)
    for (x, y) in [(22, 10), (23, 10), (23, 11), (24, 11), (22, 11)]:
        px[x + push, y] = A(foot if y < 11 else foot_d)
    for (x, y, c) in [(1, 4 - (tw > 0), C(30, 8, 60)), (2, 4, C(60, 12, 60)), (1, 6, C(30, 8, 60)), (2, 6, C(60, 12, 60))]:
        px[x, y] = A(c)
    shell = {}
    cx, cy, a, b = 13.5, 6.2, 11.4, 4.8
    for y in range(H - 1):
        for x in range(W):
            dx = (x + 0.5 - cx) / a; dy = (y + 0.5 - cy) / b
            if dx * dx + dy * dy > 1.0: continue
            if y >= 10 and abs(dx) < 0.32: continue                                                   # concave lower edge
            shell[(x, y)] = 1
    for (x, y) in shell:
        edge = any((x + a_, y + b_) not in shell for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        k = 0 if y < 4 else (1 if y < 6 else (2 if y < 8 else 3))
        ring = math.hypot((x + 0.5 - 8.0) / 1.8, (y + 0.5 - 2.6) / 1.0)
        amber = int(ring) % 3 == 1 and not edge
        L = [44, 38, 32, 26][k] - (12 if edge else 0)
        px[x, y] = A(C(L + (12 if amber else 0), 38 if amber else 26, 70 if amber else 62))
    px[8, 2] = A(C(50, 10, 60)); px[9, 2] = A(C(46, 10, 60))
    return im


# river nerite 16x12 - the_00 / _05: a small half-DOME shell with a tiny low spire, near-black covered in fine WHITE ZIG-ZAG flecks;
# a grey foot.
def river_nerite(f, md='move'):
    W, H = 16, 12
    wh = [(7.4, 6.0, 4.8, 3.8), (4.6, 3.6, 1.6, 1.2)]
    zz = lambda x, y, w: -30 if w == 0 and (x + 2 * y) % 5 == 0 else 0
    return snail(f, md, W, H, [(60, 4, 80), (52, 4, 80), (44, 4, 78), (34, 4, 76)], wh, [30, 26, 22, 18, 16], 8, 120,
                 stripes=zz, aperture=[(11, 8)], sole_x=(2, 13))


# river limpet 14x8 - anc_08 / _00 / _03: a LOW CAP, the apex set back toward the rear and HOOKED backward; olive-brown, paler at
# the rim; a grey foot showing under the rim.
def river_limpet(f, md='move'):
    W, H = 14, 8
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 1, 0][f] if md == 'move' else 0
    for x in range(2, 12 + creep): px[x, H - 1] = A(C(56, 6, 80) if 2 < x < 11 + creep else C(46, 6, 80))
    prof = {2: 6, 3: 4, 4: 3, 5: 2, 6: 2, 7: 3, 8: 3, 9: 4, 10: 5, 11: 6}                          # apex back (x 5-6), slope forward
    for x, top in prof.items():
        for y in range(top, H - 1):
            edge = y == top or x in (2, 11)
            L = (36 if y < 4 else 44 if y < 6 else 52) - (10 if edge else 0)
            px[x + creep, y] = A(C(L, 20, 85))
    px[4 + creep, 2] = A(C(30, 16, 80))                                                               # the hooked apex tip
    px[12 + creep, H - 2] = A(EYE_K)
    return im


# Gammarus pulex 22x12 - gam_08 / _01 (alive) and gam_06: a small gammarid curved like a comma, GREY-BROWN and translucent, dark
# segment rings; two pairs of antennae, thin legs.
def gammarus(f, md='move'):
    lc = C(58, 12, 75)
    return amphipod(f, md, 22, 12, 4, 17,
                    top=[(0, 7.4), (0.2, 5.6), (0.45, 4.6), (0.7, 4.6), (0.9, 5.2), (1, 6.6)],
                    bot=[(0, 8.8), (0.3, 9.4), (0.6, 9.6), (0.9, 9.0), (1, 8.0)],
                    mat=(52, 14, 75), seg_u=(0.14, 0.28, 0.42, 0.56, 0.7, 0.84),
                    legs_front=[(0.86, 2), (0.72, 1)], legs_back=[(0.46, 1), (0.3, 2)],
                    ant=[(4, -4, lc), (4, 1, lc)], leg_c=lc, uro=[(-1, -1), (-2, 0), (-3, 0)])


SPECIES = {
    'rr_white_clawed_crayfish_move_40x16_4f.png': (white_clawed_crayfish, 2),
    'rr_stone_crayfish_move_34x14_4f.png': (stone_crayfish, 2),
    'rr_river_crab_move_34x16_4f.png': (river_crab, 3),
    'rr_pearl_mussel_move_28x12_4f.png': (pearl_mussel, 2),
    'rr_river_nerite_move_16x12_4f.png': (river_nerite, 2),
    'rr_river_limpet_move_14x8_4f.png': (river_limpet, 2),
    'rr_gammarus_move_22x12_4f.png': (gammarus, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
