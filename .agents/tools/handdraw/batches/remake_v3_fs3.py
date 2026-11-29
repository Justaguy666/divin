"""Remake v3, forest stream batch 3 (chubs and suckers): bluehead chub, creek chub, fallfish, central stoneroller, northern hog
sucker, white sucker, river redhorse.  Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern, fins
from photos (Wikimedia Commons / iNaturalist / NANFA, 25 Nov 2026); render refs: ac siberian dace, ac ohrid spirlin (silver and
brassy cyprinids with dark-edged scales).  Sizes trimmed (moderate, rule B): bluehead 46x28 -> 44x26, creek chub 48x28 -> 46x24,
fallfish 56x30 -> 50x26, stoneroller 44x28 -> 40x24, hog sucker 48x26 -> 46x24, white sucker 54x26 -> 50x24, redhorse 62x32 -> 54x28.
Suckers: the mouth UNDER the snout (sucker lips one pixel below the head front).
usage: python remake_v3_fs3.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at


def scales(cr, u0, u1, v0, v1, dk=-2, seed=1):
    """dark-edged scales: a staggered net of 2 px arcs (cyprinid crosshatch)"""
    return dots(cr, u0, u1, v0, v1, 3, 2, shape=((0, 0), (1, 0)), seed=seed)


def fins_std(cr, f, tail=(8, 6, 'forked'), dors=(0.42, 0.56, 6, 'triangle'), anal=(0.16, 0.28, 4.5), pelv=(0.46, 4), pect=(0.8, 4)):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], tail[2], bend=b),
            fp.edge(cr, dors[0], dors[1], dors[2], dors[3], lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, anal[0], anal[1], anal[2], 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, pelv[0], pelv[1], width=2, angle=45, flut=FL[f]),
            fp.blade(cr, pect[0], pect[1], width=2, angle=60, flut=-FL[f])]


def fx(fins, base, *over):
    for i, fn in enumerate(fins):
        d = dict(rays='lines' if i < 3 else 'none', every=2, ray_dl=8, rim='none', alpha=(214, 194)); d.update(base)
        if i < len(over) and over[i]: d.update(over[i])
        fn['fx'] = d


def sucker_lips(cr, col):
    return                                                                  # disabled: Khoi 26 Nov, no mouths drawn on any creature


# ------------------------------------------------------------------------------------------------ bluehead chub 44x26
# photos (Nocomis leptocephalus; breeding males, Piedmont creeks): stout chub, L/D ~4, a rounded snout, big dark-edged scales;
# olive-brown back, a brassy flank, a pale belly, a faint dark stripe and a small dark tail spot; the breeding male's HEAD BLUE-grey
# with a swollen crest, the lower side flushed pink; fins olive-amber, the lower fins pinkish.
def bluehead_chub(f):
    W, H = 44, 26
    cr = Creature(W, H)
    body(cr, W, H, L=34, depth=10, m=0.5, ped=0.36, snout=0.38, top_k=0.55, a_tail=1.5, a_head=1.8, bot_tail=1.5, bot_head=1.7, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, brass, belly, head = (56, 26, 105), (66, 28, 95), (70, 22, 50), (60, 14, 230)               # 28 Nov recheck: no pale line along the flank

    def mat(x, y, u, v):
        if u > 0.76 + 0.03 * ((x // 2 + y) % 2) and v < 0.66: return head                          # blue-grey head
        return back if v < 0.38 else (belly if v > 0.72 else brass)                                 # 28 Nov: the first brass row read as a pale line
    V.fill(mat)
    V.mark(scales(cr, 0.08, 0.74, 0.0, 0.7, seed=2), dk=-1)
    V.mark(line_at(cr, 0.04, 0.74, 0.46), dk=-2)
    x = cr.x0 + 1; V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5))], fixed=C(28, 8, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(60, 16, 90))
    fins = fins_std(cr, f, tail=(8, 6, 'forked'), dors=(0.42, 0.56, 6, 'rounded'))
    fx(fins, dict(col=C(70, 24, 80), tip=C(76, 20, 80)), None, None, None,
       dict(col=C(70, 30, 30), tip=C(74, 26, 34)), dict(col=C(70, 30, 30), tip=C(74, 26, 34)))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ creek chub 46x24
# photos (Semotilus atromaculatus; creeks): elongate chub, L/D ~4.6, a BIG head and wide mouth; olive back with dark-edged scales,
# a dark midlateral STRIPE ending in a tail spot, a silver-lilac flank, a pale belly; a BLACK SPOT at the front base of the dorsal
# fin (the tell); fins olive-clear, the breeding male's lower fins orange-pink.
def creek_chub(f):
    W, H = 46, 24
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=9, m=0.5, ped=0.36, snout=0.4, top_k=0.55, a_tail=1.5, a_head=1.9, bot_tail=1.5, bot_head=1.7, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (56, 24, 108), (76, 10, 320), (84, 6, 95)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.74 else flank))
    V.mark(scales(cr, 0.08, 0.8, 0.0, 0.36, seed=3), dk=-2)
    V.mark(line_at(cr, 0.02, 0.88, 0.48, thick=1), fixed=C(32, 10, 100))
    x = cr.x0 + 1; V.mark([(x, ypos(cr, x, 0.44)), (x, ypos(cr, x, 0.56))], fixed=C(22, 6, 90))
    xd = at(cr, 0.56); t = cr.prof[xd][0]; V.mark([(xd, t + 1), (xd + 1, t + 1)], fixed=C(18, 4, 80))   # dorsal-base spot
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.3, C(66, 14, 100))
    fins = fins_std(cr, f, tail=(8, 6, 'forked'), dors=(0.44, 0.58, 6, 'rounded'))
    t = cr.prof[at(cr, 0.56)][0]
    fx(fins, dict(col=C(70, 18, 96), tip=C(76, 14, 96)), None, dict(spots=None), None,
       dict(col=C(70, 32, 48), tip=C(74, 28, 50)), dict(col=C(70, 32, 48), tip=C(74, 28, 50)))
    im = cr.render(paired(cr, fins, f)); px = im.load()
    for y in range(t - 2, t + 1):                                                                    # spot on the dorsal's front base
        for x in (at(cr, 0.56), at(cr, 0.56) + 1):
            if 0 <= y < H and px[x, y][3] and px[x, y][3] < 250: px[x, y] = C(20, 4, 80) + (236,)
    return im


# ------------------------------------------------------------------------------------------------ fallfish 50x26
# photos (Semotilus corporalis; big creek minnow): the largest native minnow, L/D ~4.4; bright SILVER with a brassy-olive back of
# large dark-edged scales (a clear crosshatch), a white belly, no stripe in adults; clear olive-grey fins, a forked tail.
def fallfish(f):
    W, H = 50, 26
    cr = Creature(W, H)
    body(cr, W, H, L=39, depth=10.5, m=0.5, ped=0.34, snout=0.36, top_k=0.55, a_tail=1.5, a_head=1.8, bot_tail=1.5, bot_head=1.7, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, silver, belly = (60, 24, 105), (82, 6, 210), (86, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.76 else silver))
    V.mark(scales(cr, 0.08, 0.82, 0.0, 0.66, seed=4), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(74, 10, 100))
    fins = fins_std(cr, f, tail=(9, 7, 'forked'), dors=(0.42, 0.56, 6.5, 'triangle'), anal=(0.16, 0.28, 5))
    fx(fins, dict(col=C(70, 10, 120), tip=C(76, 8, 120)))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ central stoneroller 40x24
# photos (Campostoma anomalum; breeding males, riffles): cylindrical, L/D ~4.8, a BLUNT snout overhanging the mouth (a scraping
# lower jaw); brown-olive with scattered DARK scales (mottled), a brassy side, a pale belly; breeding males with ORANGE fins and
# a BLACK band across the middle of the dorsal and the anal.
def central_stoneroller(f):
    W, H = 40, 24
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=8.5, m=0.48, ped=0.38, snout=0.48, top_k=0.54, a_tail=1.4, a_head=2.2, bot_tail=1.4, bot_head=1.5, yc=11)
    narrow_mouth(cr, 3, drop=0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (56, 24, 100), (70, 28, 96), (82, 14, 92)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.08, 0.8, 0.0, 0.66, 3, 3, jit=1, seed=9), dk=-4)                               # scattered dark scales
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.32, C(64, 20, 80))
    fins = fins_std(cr, f, tail=(7, 6, 'forked'), dors=(0.42, 0.56, 5.5, 'rounded'), anal=(0.16, 0.28, 4.5))
    og, bk = C(66, 46, 62), C(26, 8, 70)
    fx(fins, dict(col=og, tip=C(72, 40, 66)), None, dict(bands=(bk, 3)), dict(bands=(bk, 3)))
    fins[1]['fx'].update(tip=bk, tip_from=0.45, col=og); fins[1]['fx']['bands'] = None
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ northern hog sucker 46x24
# photos (Hypentelium nigricans; riffle bottoms): a WEDGE - a big broad head with a CONCAVE top between the eyes, the body
# tapering back to a thin tail; a sucker mouth under the snout; brown-olive mottled, 3-4 dark OBLIQUE SADDLES across the back,
# a pale belly; big pectorals; fins olive-amber with dark specks.
def northern_hog_sucker(f):
    W, H = 46, 24
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=9, m=0.68, ped=0.32, snout=0.4, top_k=0.58, a_tail=1.2, a_head=1.6, bot_tail=1.4, bot_head=2.0,
         head_drop=0.8, yc=11)
    narrow_mouth(cr, 3, drop=0.8)
    xs = [x for x in cr.prof if 0.74 < (x - cr.x0) / (cr.x1 - cr.x0) < 0.9]                         # concave top between the eyes
    for x in xs[len(xs) // 3: 2 * len(xs) // 3]: t, b_ = cr.prof[x]; cr.prof[x] = (t + 1, b_)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (56, 26, 98), (68, 26, 94), (82, 12, 90)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.08, 0.8, 0.2, 0.7, 3, 3, jit=1, seed=11), dk=-2)
    for u in (0.2, 0.36, 0.52, 0.66):                                                                 # oblique saddles
        x0 = at(cr, u)
        V.mark([(x0 - k // 2 + dx, cr.prof[x0 - k // 2 + dx][0] + 1 + k) for k in range(4) for dx in (0, 1)
                if x0 - k // 2 + dx in cr.prof], fixed=C(30, 10, 80))
    V.apply(); finish(cr)
    sucker_lips(cr, C(70, 22, 50))
    eye_at(cr, 0.84, 0.18, C(62, 18, 80))
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 7, 4, C(70, 22, 78), rim=None, a=204, flap=FL[f])
    fins = fins_std(cr, f, tail=(7, 6, 'forked'), dors=(0.44, 0.6, 5, 'triangle'), anal=(0.14, 0.24, 4), pelv=(0.4, 4), pect=(0.86, 2))
    fins = fins[:4]
    fx(fins, dict(col=C(68, 26, 74), tip=C(74, 22, 76), spots=(C(36, 10, 70), 2, 2, 1)))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ white sucker 50x24
# photos (Catostomus commersonii): a long ROUND sucker, L/D ~5.2, a rounded snout over a thick-lipped sucker mouth; olive-brown back,
# brassy-silver side, a white belly; small crowded scales near the head; young / spawners with a dark midside stripe or 3 blotches;
# fins dusky olive, the lower fins pale.
def white_sucker(f):
    W, H = 50, 24
    cr = Creature(W, H)
    body(cr, W, H, L=40, depth=8.5, m=0.48, ped=0.36, snout=0.4, top_k=0.54, a_tail=1.4, a_head=1.8, bot_tail=1.4, bot_head=1.9,
         head_drop=0.5, yc=11)
    narrow_mouth(cr, 3, drop=0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (56, 22, 102), (74, 16, 96), (86, 6, 95)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.74 else flank))
    V.mark(scales(cr, 0.08, 0.78, 0.0, 0.6, seed=5), dk=-1)
    for u in (0.26, 0.46, 0.66):
        x = at(cr, u); y = ypos(cr, x, 0.5); V.mark([(x, y), (x + 1, y), (x + 2, y), (x + 1, y + 1)], dk=-4)
    V.apply(); finish(cr)
    sucker_lips(cr, C(72, 20, 50))
    eye_at(cr, 0.86, 0.3, C(66, 12, 90))
    fins = fins_std(cr, f, tail=(8, 6, 'forked'), dors=(0.42, 0.58, 5.5, 'triangle'), anal=(0.12, 0.22, 4.5), pelv=(0.4, 4))
    fx(fins, dict(col=C(64, 14, 90), tip=C(70, 12, 90)), None, dict(col=C(76, 10, 80)), dict(col=C(76, 10, 80)), dict(col=C(76, 10, 80)))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ river redhorse 54x28
# photos (Moxostoma carinatum; big rivers): a heavy redhorse, L/D ~4, a big blunt head over a large sucker mouth; bronze-olive with
# a DARK SPOT at the base of each scale forming dotted lines along the side, a pale belly; the TAIL and the dorsal RED, the lower
# fins orange-red.
def river_redhorse(f):
    W, H = 54, 28
    cr = Creature(W, H)
    body(cr, W, H, L=42, depth=12, m=0.5, ped=0.32, snout=0.4, top_k=0.55, a_tail=1.5, a_head=1.9, bot_tail=1.5, bot_head=1.9,
         head_drop=0.6, x_head=W - 3, yc=13)
    narrow_mouth(cr, 3, drop=0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (54, 26, 96), (70, 38, 78), (82, 16, 82)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    from remake_v3_cs3 import rows
    V.mark(rows(cr, 0.08, 0.8, (0.3, 0.44, 0.58), step=3, seed=2), dk=-3)                      # spotted scale lines
    V.apply(); finish(cr)
    sucker_lips(cr, C(70, 24, 50))
    eye_at(cr, 0.86, 0.3, C(64, 18, 80))
    fins = fins_std(cr, f, tail=(9, 7, 'forked'), dors=(0.42, 0.6, 7, 'falcate'), anal=(0.12, 0.24, 5.5), pelv=(0.4, 5), pect=(0.8, 5))
    red = C(52, 50, 34)
    fx(fins, dict(col=red, tip=C(58, 46, 36)), None, dict(col=C(62, 44, 46), tip=C(66, 40, 48)),
       dict(col=C(62, 44, 46), tip=C(66, 40, 48)), dict(col=C(62, 44, 46), tip=C(66, 40, 48)))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'fs_bluehead_chub_swim_44x26_4f.png': (bluehead_chub, 44, 26, 1),
    'fs_creek_chub_swim_46x24_4f.png': (creek_chub, 46, 24, 1),
    'fs_fallfish_swim_50x26_4f.png': (fallfish, 50, 26, 1),
    'fs_central_stoneroller_swim_40x24_4f.png': (central_stoneroller, 40, 24, 1),
    'fs_northern_hog_sucker_swim_46x24_4f.png': (northern_hog_sucker, 46, 24, 1),
    'fs_white_sucker_swim_50x24_4f.png': (white_sucker, 50, 24, 1),
    'fs_river_redhorse_swim_54x28_4f.png': (river_redhorse, 54, 28, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
