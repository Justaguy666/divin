"""hillstream (hs) remake v3, batch 7: crustaceans hs33-hs35 (move sheets: move + idle; the crab adds a wave row).
Built on the approved non-fish bones: bb7 prawn() for the two shrimps (each its own build), a front-on crab like the other
freshwater crabs but with its own carapace, unequal claws and colours.  Photos: Wikimedia Commons / iNaturalist (27 Nov 2026)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math, random
from PIL import Image
from volume import *
from volume import dots
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_bb7 import prawn
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ bamboo shrimp 40x16
# atyo_01 / _20 / _22: a stout filter-feeding shrimp, a short rostrum, the body high and arched; red-brown to blue-grey with a PALE
# CREAM STRIPE along the back; no claws - two pairs of white FEATHER FANS held forward and opened / closed to catch food; thick legs.
def bamboo_shrimp(f, md='move'):
    def fans(cr, st, tw):
        op = [2, 3, 2, 1][f] if md == 'move' else [2, 3, 3, 2][f]                                     # the fans open and close
        arm, bri = C(42, 26, 40), C(70, 14, 50)
        for k, (ur, dy) in enumerate(((0.9, 1), (0.82, 3))):                                          # Khoi: each fan hangs from
            xr = at(cr, ur); yr = cr.prof[xr][1]                                                       # the body - an arm from under
            hx, hy = cr.x1 + 2 - k, yr + dy                                                            # the head out to the fan
            for q in line((xr, yr), (hx, hy)):
                if q not in cr.body: cr.extra.append((q[0], q[1], A(arm)))
            for j in range(op):                                                                        # bristles splay from the hand
                for i in range(1, 3):
                    q = (hx + i, hy - j * i // 2 + (1 if j == 0 and i == 2 else 0))
                    if q not in cr.body and 0 <= q[1] < cr.h - 1: cr.extra.append((q[0], q[1], A(bri, 160)))
    def stripe(cr):
        pass
    im = prawn(f, md, 40, 16, 7, 30,
               top=[(0, 9.4), (0.15, 7.6), (0.32, 5.6), (0.46, 4.8), (0.62, 5.2), (0.85, 5.6), (1, 7.6)],
               bot=[(0, 11.2), (0.2, 11.8), (0.45, 12), (0.8, 11.6), (1, 10)],
               body_c=(46, 30, 36), leg=C(40, 26, 36), ant=C(50, 20, 40), rostrum=[(1, 0), (2, 0)],
               seg=(0.12, 0.24, 0.36, 0.48), legs_u=(0.6, 0.7, 0.8), fan_n=5, extra=fans)
    return im


def _back_stripe(im, W, H, col=(214, 196, 160)):
    """the pale cream stripe along the back: the topmost body pixel of every column but the head end"""
    px = im.load(); xs = [x for x in range(W) if any(px[x, y][3] == 255 for y in range(H))]
    for x in xs[3:-6]:
        for y in range(H):
            if px[x, y][3] == 255:
                if y + 1 < H and px[x, y + 1][3] == 255: px[x, y + 1] = col + (255,)
                break
    return im


def bamboo(f, md='move'):
    return _back_stripe(bamboo_shrimp(f, md), 40, 16)


# ------------------------------------------------------------------------------------------------ oriental river prawn 50x16
# macro_01 / _21 / _22 / _23: a slim see-through prawn, grey-olive with darker blotches and a fine dark line along the side, a long
# straight toothed ROSTRUM, long whip antennae; the second claws LONG and THIN, olive-blue, held forward along the floor.
def river_prawn(f, md='move'):
    return prawn(f, md, 50, 16, 7, 32,
                 top=[(0, 9.2), (0.15, 8.0), (0.3, 6.6), (0.45, 6.0), (0.6, 6.4), (0.85, 6.6), (0.95, 7.2), (1, 8.4)],
                 bot=[(0, 10.6), (0.2, 11.2), (0.45, 11.4), (0.8, 11.0), (1, 10.0)],
                 body_c=(64, 10, 110), leg=C(50, 12, 105), ant=C(52, 10, 100),
                 rostrum=[(1, 0), (2, 0), (3, 0), (4, -1), (5, -1)], teeth=[(1, -1), (3, -1)],
                 chel=True, chel_c=(C(52, 16, 200), C(40, 14, 210), C(60, 30, 60)), joints=(5,),
                 stripe=C(46, 14, 100), alpha=225, seg=(0.14, 0.28, 0.42))


# ------------------------------------------------------------------------------------------------ chinese freshwater crab 36x20 (3 rows)
# sino_20 / _22 / _23 (Sinopotamon and other potamid crabs): seen FRONT-ON, walking sideways; a broad smooth domed carapace wider
# than long with a raised front rim, DARK purple-brown to black; the claws UNEQUAL (the right one bigger), ORANGE-RED with darker
# fingers; long walking legs, dark with orange-red tips.
def sinopotamon(f, md='move'):
    """own build (spritesig 27 Nov: the first version reused the pantanal crab's frame): a SQUARE-ish flat-topped carapace with
    sharp front corners, sitting LOW; short THICK legs (2 px) with the knees close in; the two big claws folded IN FRONT of the
    face and meeting in the middle (the right one bigger), not held out at the sides."""
    W, H = 36, 20
    cr = Creature(W, H); floor = H - 1; mir = lambda x: W - 1 - x
    outline(cr, 7, 28, top=[(0, 9.0), (0.06, 6.6), (0.14, 5.8), (0.5, 5.6), (0.86, 5.8), (0.94, 6.6), (1, 9.0)],
            bot=[(0, 12.6), (0.08, 14.2), (0.5, 14.8), (0.92, 14.2), (1, 12.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -2, -1), frac=0.5, tail_steps=0)
    V.fill(lambda x, y, u, v: (30, 16, 330))
    V.mark([(x, 6) for x in range(10, 26)], dk=3)                                                     # the straight front rim
    V.mark([(13, 9), (14, 10), (21, 10), (22, 9)], dk=-2)                                            # the two branchial grooves
    for x in (cr.x0, cr.x1): V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], dk=-1)
    V.apply(); finish(cr)
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    lc, dc, tipc = C(30, 16, 330), C(20, 10, 330), C(58, 50, 45)
    legs = []
    for i in range(4):                                                                                # legs bent UNDER: a short thigh
        dx = st if i % 2 == 0 else -st                                                                # out, the knee low, the shin
        kx, ky = 6 - i, 11 + i // 2                                                                   # down to a foot 2 px apart
        for (x, y) in line((8, 9 + i), (kx, ky)): legs.append((x, y, A(lc if i % 2 else dc)))
        dn = line((kx, ky + 1), (7 - 2 * i + dx, floor))
        for j_, (x, y) in enumerate(dn): legs.append((x, y, A(tipc if j_ >= len(dn) - 1 else (lc if i % 2 else dc))))
    for (x, y, c) in legs: cr.extra += [(x, y, c), (mir(x), y, c)]
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    cl, cm, cd, fing = C(62, 52, 44), C(54, 56, 40), C(42, 48, 36), C(20, 10, 330)
    o = 1 if (md == 'idle' and f == 2) else 0
    for side, big in ((-1, False), (1, True)):                                                       # claws folded in front
        w_, h_ = (8, 5) if big else (6, 4)
        x0 = 11 if side < 0 else mir(11) - w_ + 1; y0 = 12 - (1 if big else 0)
        lf = lift if big else (lift // 2 if md == 'wave' else 0)
        pts = []
        for dx in range(w_):
            for dy in range(h_):
                if (dx, dy) in ((0, 0), (w_ - 1, 0), (0, h_ - 1), (w_ - 1, h_ - 1)): continue
                pts.append((x0 + dx, y0 + dy - lf, cl if dy == 0 else (cm if dy < h_ - 1 else cd)))
        fx_ = x0 + w_ if side < 0 else x0 - 1                                                        # fingers point to the middle
        pts += [(fx_, y0 - lf - o, fing), (fx_, y0 + h_ - 2 - lf, fing)]
        gap = range(x0 + w_ - 4, x0 + w_) if side < 0 else range(x0, x0 + 4)                          # the pincer gap: fixed finger
        pts += [(x, y0 + h_ - 3 - lf + (o if side < 0 else 0), C(30, 30, 30)) for x in gap]           # below, the moving one above
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (14, mir(14)):
        cr.extra += [(ex, 5, A(C(42, 20, 330))), (ex, 4 - up, A(EYE_K)), (ex, 3 - up, A(EYE_W))]
    return cr.render([])


SPECIES = {
    'hs_atyopsis_moluccensis_move_40x16_4f.png': (bamboo, 40, 16, 2),
    'hs_macrobrachium_nipponense_move_50x16_4f.png': (river_prawn, 50, 16, 2),
    'hs_sinopotamon_yangtsekiense_move_36x20_4f.png': (sinopotamon, 36, 20, 3),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]], w, h).save(os.path.join(out, name)); print('built', name)
