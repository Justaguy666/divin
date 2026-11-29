"""Remake v3, asian peat swamp (ap) batch 7: the floor invertebrates - vampire crab (Geosesarma), Sundaland swamp crab
(Parathelphusa maculata), assassin snail (Anentome helena), Asian apple snail (Pila ampullacea), red-nose shrimp (Caridina
gracilirostris).  Crabs FRONT-ON on the approved crab bones (bw amazon crab: move / idle / wave rows), snails on the hs8 snail()
builder, the shrimp on the bb7 prawn().  Each its own build: the tiny SQUARE dark-purple vampire crab with yellow eyes set wide at
the corners and small orange claws; the rounder olive-brown swamp crab, speckled, with big UNEQUAL spotted claws and thicker
legs; the tall cone of the assassin snail banded yellow and dark brown; the big GLOBE of the Pila apple snail, dark olive-green
with a short pointed spire (not the bw / pf Pomacea); the long see-through red-nose shrimp with its long upturned RED rostrum.
Photos: iNaturalist (CC, 28 Nov 2026), refs in Claude outputs/pipeline_study/refs_ap7.
usage: python remake_v3_ap7.py -> sheets in hd_paths.OUT"""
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
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def crab_legs(cr, W, floor, md, f, roots, knees, light, dark, thick=1):
    """four legs per side (front-on): thigh from the carapace side up-out to the knee, shin down-out to the floor; mirrored"""
    mir = lambda x: W - 1 - x
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    pts = []
    for i, ((sx, sy), (kx, ky)) in enumerate(zip(roots, knees)):
        dx = st if i % 2 == 0 else -st; c_ = light if i % 2 else dark
        for (x, y) in line((sx, sy), (kx, ky)): pts += [(x, y, A(c_)), (x, y + 1, A(dark))]
        for (x, y) in line((kx, ky + 2), (max(0, kx - 1 + dx), floor)):
            pts.append((x, y, A(c_)))
            if thick > 1: pts.append((x + 1, y, A(dark)))
    for (x, y, c) in pts: cr.extra += [(x, y, c), (mir(x), y, c)]


# ------------------------------------------------------------------------------------------------ vampire crab 26x16 (3 rows)
# vam_02 / _05 / _06 (Geosesarma): a TINY land-loving crab seen front-on; a SQUARE, flat-fronted carapace, dark PURPLE-black, the
# front edge straight with the EYES set wide at the corners - bright YELLOW; small equal claws, ORANGE with cream fingers, held in
# front; slim dark legs with paler joints.
def vampire_crab(f, md='move'):
    W, H = 26, 16; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 8, 17, top=[(0, 8.2), (0.08, 6.6), (0.5, 6.4), (0.92, 6.6), (1, 8.2)],
            bot=[(0, 10.4), (0.2, 11.4), (0.5, 11.8), (0.8, 11.4), (1, 10.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (26, 20, 320))
    V.mark([(x, 7) for x in range(10, 16)], dk=3)                                  # the lit straight front edge
    V.mark([(11, 9), (14, 9)], dk=-2)
    V.apply(); finish(cr)
    crab_legs(cr, W, floor, md, f, roots=[(8, 9), (8, 9), (8, 10), (8, 10)], knees=[(5, 7), (4, 8), (3, 9), (2, 10)],
              light=C(40, 14, 320), dark=C(22, 14, 320))
    lift = [0, 1, 2, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, fing = C(62, 60, 50), C(52, 58, 45), C(84, 12, 80)
    for side in (-1, 1):                                                          # small equal claws in front
        x0 = 9 if side < 0 else mir(9) - 2
        pts = [(x0 + dx, 12 + dy - lift, cl if dy == 0 else cm) for dx in range(3) for dy in range(2)]
        fx_ = x0 + 3 if side < 0 else x0 - 1
        pts += [(fx_, 12 - lift - o, fing), (fx_, 13 - lift, fing)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (8, mir(8)):                                                        # yellow eyes wide at the corners
        cr.extra += [(ex, 6, A(C(30, 18, 320))), (ex, 5 - up, A(C(84, 70, 95))), (ex, 4 - up, A(EYE_W))]
    return cr.render([])


# ------------------------------------------------------------------------------------------------ swamp crab 34x18 (3 rows)
# par_04 / _05 / _07 (Parathelphusa maculata): front-on, a ROUNDED-square, smooth carapace wider than long, OLIVE-BROWN speckled
# darker; the eyes on short stalks close together at the middle of the front; big UNEQUAL claws (the right larger), ORANGE-brown
# SPOTTED dark with dark fingers; thicker olive legs.
def swamp_crab(f, md='move'):
    W, H = 34, 18; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 10, 23, top=[(0, 10.2), (0.1, 7.6), (0.3, 6.6), (0.5, 6.4), (0.7, 6.6), (0.9, 7.6), (1, 10.2)],
            bot=[(0, 12.0), (0.15, 13.2), (0.5, 13.8), (0.85, 13.2), (1, 12.0)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (44, 22, 85))
    V.mark([(x, 7) for x in range(13, 21)], dk=2)
    V.mark([(x, y) for x in range(11, 23) for y in range(8, 13) if (x * 5 + y * 3) % 7 == 0], dk=-3)   # dark speckles
    V.mark([(15, 10), (18, 10)], dk=-3)
    V.apply(); finish(cr)
    crab_legs(cr, W, floor, md, f, roots=[(10, 10), (10, 10), (10, 11), (10, 11)], knees=[(7, 8), (6, 9), (4, 10), (3, 11)],
              light=C(46, 20, 85), dark=C(32, 18, 85), thick=1)
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, cd, fing, sp = C(60, 44, 60), C(52, 44, 55), C(42, 40, 50), C(22, 10, 60), C(30, 20, 55)
    for side, big in ((-1, False), (1, True)):                                    # unequal claws, the right bigger
        w_, h_ = (5, 4) if big else (4, 3)
        x0 = 9 if side < 0 else mir(9) - (w_ - 1)
        pts = []
        for dx in range(w_):
            for dy in range(h_):
                c = cl if dy == 0 else (cm if dy < h_ - 1 else cd)
                if (dx + 2 * dy) % 4 == 1 and 0 < dy: c = sp                       # spotted palm
                pts.append((x0 + dx, 13 + dy - lift - (1 if big else 0), c))
        fx_ = x0 + w_ if side < 0 else x0 - 1
        pts += [(fx_, 13 - lift - o - (1 if big else 0), fing), (fx_, 13 + h_ - 1 - lift - (1 if big else 0), fing)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts if 0 <= y < H]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (15, mir(15)):
        cr.extra += [(ex, 6, A(C(40, 20, 85))), (ex, 5 - up, A(EYE_K)), (ex, 4 - up, A(EYE_W))]
    return cr.render([])


# ------------------------------------------------------------------------------------------------ assassin snail 24x14
# ane_04 / _07 / _01 (Anentome helena): a tall CONE of 5-6 whorls, the spire pointing back and up, every whorl banded YELLOW and DARK
# BROWN (a yellow band on the shoulder, a dark band below); the tip often worn; a grey foot with a long siphon forward.
def assassin_snail(f, md='move'):
    W, H = 24, 14
    wh = [(12.0, 8.2, 4.4, 3.0), (8.8, 6.9, 3.5, 2.5), (6.2, 5.8, 2.8, 2.0), (4.2, 5.0, 2.1, 1.5), (2.7, 4.4, 1.5, 1.1)]
    def band(x, y, w):                                                                               # bands across the cone axis
        t = -(x + 0.5) * 0.9 - (y + 0.5) * 0.45
        return 40 if int(math.floor(t / 1.6)) % 2 == 0 else 0
    return snail(f, md, W, H, [(56, 6, 80), (50, 6, 80), (42, 6, 78), (30, 6, 76)], wh, [70, 64, 58, 52, 46], 36, 82,
                 stripes=band, aperture=[(15, 9), (15, 10)], sole_x=(4, 20))


# ------------------------------------------------------------------------------------------------ Asian apple snail 30x22
# pil_09 / _00 / _02 (Pila ampullacea): a BIG GLOBE, the body whorl very large and inflated, a SHORT POINTED spire; glossy DARK
# OLIVE-GREEN to brown with faint darker spiral bands; a dark grey foot and two long tentacles.
def apple_snail(f, md='move'):
    W, H = 30, 22
    wh = [(14.0, 13.0, 8.6, 7.6), (9.0, 7.6, 2.8, 2.2), (7.2, 6.0, 1.6, 1.4), (6.2, 5.0, 1.0, 0.9)]   # resting ON the foot (Khoi: it floated)
    spiral = lambda x, y, w: 8 if w == 0 and y % 3 == 0 else 0                                          # faint spiral bands
    return snail(f, md, W, H, [(46, 6, 80), (40, 6, 80), (34, 6, 78), (24, 6, 76)], wh, [44, 38, 32, 27, 22], 20, 95,
                 stripes=spiral, aperture=[(21, 16), (22, 16), (22, 17)], sole_x=(4, 26), wL=[0, 0, 6, 12])


# ------------------------------------------------------------------------------------------------ red-nose shrimp 40x12
# crg_03 / _07 / _10 (Caridina gracilirostris): a LONG, slim, see-through shrimp, the abdomen straight; a very LONG thin ROSTRUM
# swept up and forward, RED with a red line running back from it; the body clear with a pale line and tiny white flecks.
def red_nose_shrimp(f, md='move'):
    im = prawn(f, md, 40, 12, 6, 26,
               top=[(0, 6.6), (0.2, 5.6), (0.45, 5.0), (0.7, 5.2), (0.9, 5.4), (1, 6.2)],
               bot=[(0, 7.8), (0.2, 8.4), (0.5, 8.6), (0.85, 8.4), (1, 7.6)],
               body_c=(74, 6, 200), leg=C(64, 6, 200), ant=C(64, 8, 200),
               rostrum=[(1, 0), (2, 0), (3, -1), (4, -1), (5, -1), (6, -2), (7, -2), (8, -3), (9, -3)],
               alpha=224, seg=(0.14, 0.28, 0.42), legs_u=(0.62, 0.72, 0.82), fan_n=4)
    px = im.load(); red = A(C(50, 50, 30))
    x1 = 26; t = 5
    for (dx, dy) in [(2, 0), (3, -1), (4, -1), (5, -1), (6, -2), (7, -2), (8, -3), (9, -3)]:            # the red nose
        x, y = x1 + dx, t + dy
        if 0 <= x < 40 and 0 <= y < 12 and px[x, y][3]: px[x, y] = red
    return im


SPECIES = {
    'ap_vampire_crab_move_26x16_4f.png': (vampire_crab, 26, 16, 3),
    'ap_swamp_crab_move_34x18_4f.png': (swamp_crab, 34, 18, 3),
    'ap_assassin_snail_move_24x14_4f.png': (assassin_snail, 24, 14, 2),
    'ap_asian_apple_snail_move_30x22_4f.png': (apple_snail, 30, 22, 2),
    'ap_red_nose_shrimp_move_40x12_4f.png': (red_nose_shrimp, 40, 12, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    import re
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
