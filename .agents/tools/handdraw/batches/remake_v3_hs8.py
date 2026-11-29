"""hillstream (hs) remake v3, batch 8: snails hs36-hs38 (move sheets: move + idle, the foot on the floor row).
Built like the approved river snails (bb7 notopala: a pale creeping foot, whorls as lit ellipses with dark sutures, apex up and
back), each with its own BUILD (Khoi 25 Nov): sulcospira a tall slim dark TURRET; clithon a small GLOBE with black HORNS on the
shoulder; brotia a PAGODA - stepped shouldered whorls each with a ring of spines.  Photos: Wikimedia Commons / iNaturalist."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math
from PIL import Image
from volume import *
from pfdraw import EYE_K
from sp_c import line
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def snail(f, md, W, H, foot, whorls, Ls, ch, hue, lines=(), spines=(), spine_c=None, aperture=(), stripes=None, sole_x=(3, 20), wL=None):
    """Ls: the five light steps (lit .. shade); wL: a lift per whorl (a worn pale tip)"""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    fr = [C(*foot[0]), C(*foot[1]), C(*foot[2]), C(*foot[3])]
    x0, x1 = sole_x; sole = {}
    for x in range(x0, x1 + creep):                                                                   # the creeping foot
        for y in (H - 3, H - 2, H - 1):
            if (x == x0 and y == H - 3) or (x == x1 - 1 + creep and y == H - 3): continue
            sole[(x, y)] = fr[0] if y == H - 3 else fr[1] if y == H - 2 else fr[2]
    for (dx, dy) in [(0, -1), (1, -1), (2, -1), (2, -2), (3, -2), (3, -1)]:                           # the head
        sole[(x1 - 4 + dx + creep, H - 3 + dy)] = fr[0] if dy == -2 else fr[1]
    for (x, y), c in sole.items():
        edge = any((x + a, y + b) not in sole for a, b in ((1, 0), (-1, 0), (0, -1)))
        px[x, y] = A(fr[3] if (edge and y < H - 1) else c)
    px[x1 - 1 + creep, H - 5] = A(EYE_K)
    for p in line((x1 + creep, H - 5), (min(W - 1, x1 + 3 + creep), H - 8 + tw)):                     # tentacle
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(fr[2], 230)
    shell = {}
    for k, (cx, cy, rx, ry) in enumerate(whorls):
        for y in range(H - 2):
            for x in range(W):
                dx, dy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
                if dx * dx + dy * dy > 1.0 or (x, y) in shell: continue
                lit = -dx * 0.6 - dy * 0.8
                shell[(x, y)] = (int(min(4, max(0, (1 - lit) * 2.0))), k)
    for (x, y), (k, w) in shell.items():
        edge = any((x + a, y + b) not in shell for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        below = shell.get((x, y + 1)); suture = below is not None and below[1] < w
        ln = (w, y) in lines and not edge
        st = stripes(x, y, w) if stripes else 0
        L = Ls[k] + (wL[w] if wL and w < len(wL) else 0) - (14 if (edge or suture) else 0) - (12 if ln else 0) - st
        px[x, y] = A(C(max(14, L), ch, hue))
    for (x, y) in aperture: px[x, y] = A(C(20, 8, hue))
    for (a, b) in spines:                                                                             # horns / pagoda spines
        for p in line(a, b):
            if 0 <= p[0] < W and 0 <= p[1] < H and p not in shell: px[p] = A(spine_c)
    return im


# ------------------------------------------------------------------------------------------------ hainan stream snail 22x20
# sulco_01 / _02 / _20 / _21: a TALL SLIM turret of 7-8 flat-sided whorls, glossy DARK BROWN to almost black, fine spiral grooves,
# the tip often worn pale; an oval aperture; a dark grey foot.
def sulcospira(f, md='move'):
    W, H = 22, 20
    wh = [(11.0, 14.2, 4.8, 3.2), (8.4, 11.6, 3.8, 2.5), (6.4, 9.4, 3.0, 2.1), (4.8, 7.5, 2.4, 1.7), (3.6, 5.9, 1.9, 1.4),
          (2.7, 4.6, 1.4, 1.1), (2.0, 3.6, 1.0, 0.9)]                                                  # leaning back as it crawls
    lines = {(0, 14), (1, 11), (2, 9), (3, 7)}
    return snail(f, md, W, H, [(44, 6, 80), (38, 6, 80), (32, 6, 78), (24, 6, 76)], wh, [34, 28, 23, 19, 16], 8, 60, wL=[0, 0, 0, 0, 4, 16, 30],
                 lines=lines, aperture=[(13, 14), (14, 14), (14, 15), (13, 16)], sole_x=(4, 19))


# ------------------------------------------------------------------------------------------------ horned nerite 20x14
# clithon_01 / _02 / _20: a small GLOBE-shaped nerite with a tiny low spire, olive-brown to black covered in fine dark ZIG-ZAG lines,
# a row of long curved BLACK HORNS on the shoulder of the last whorl.
def clithon(f, md='move'):
    W, H = 20, 14
    wh = [(9.6, 7.2, 5.6, 4.4), (6.4, 4.0, 2.4, 1.8), (5.2, 3.0, 1.2, 1.0)]
    zz = lambda x, y, w: 10 if w == 0 and (x + (y // 2) % 2 * 1) % 3 == 0 else 0                    # the fine axial zig-zags
    sp = [((7, 3), (5, 0)), ((10, 3), (10, 0)), ((13, 3), (15, 0)), ((5, 5), (2, 3))]
    return snail(f, md, W, H, [(64, 6, 80), (56, 6, 80), (48, 6, 78), (36, 6, 76)], wh, [46, 40, 34, 28, 22], 30, 50,
                 stripes=zz, spines=sp, spine_c=C(14, 6, 60), aperture=[(14, 9), (15, 9), (15, 10)], sole_x=(3, 17))


# ------------------------------------------------------------------------------------------------ pagoda snail 24x22
# brotia_01 / _02 / _20: a PAGODA: a turreted shell of stepped whorls, each with a sharp SHOULDER ringed by short spines pointing out
# and up; olive-brown with darker spiral bands; a big flared aperture; a grey-brown foot.
def brotia(f, md='move'):
    W, H = 24, 22
    wh = [(11.6, 16.2, 5.4, 3.6), (9.4, 12.0, 4.2, 2.6), (7.6, 8.8, 3.3, 2.0), (6.2, 6.2, 2.5, 1.6), (5.2, 4.2, 1.8, 1.2),
          (4.4, 2.6, 1.2, 0.9)]                                                                         # 28 Nov: 1 px lower, resting on the foot
    band = lambda x, y, w: 9 if (w, y) in {(0, 17), (1, 13), (2, 10)} else 0
    sp = [((7, 13), (4, 12)), ((11, 13), (12, 10)), ((15, 13), (18, 12)), ((5, 10), (2, 9)), ((10, 10), (11, 7)),
          ((4, 7), (1, 6)), ((8, 7), (9, 4)), ((3, 5), (1, 4))]
    return snail(f, md, W, H, [(58, 8, 70), (50, 8, 70), (42, 8, 68), (30, 8, 66)], wh, [44, 38, 32, 27, 22], 20, 80, wL=[0, 0, 0, 0, 8, 18],
                 stripes=band, spines=sp, spine_c=C(24, 12, 70), aperture=[(15, 17), (16, 17), (16, 18)], sole_x=(4, 21))


SPECIES = {
    'hs_sulcospira_hainanensis_move_22x20_4f.png': (sulcospira, 22, 20, 2),
    'hs_clithon_corona_move_20x14_4f.png': (clithon, 20, 14, 2),
    'hs_brotia_pagodula_move_24x22_4f.png': (brotia, 24, 22, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
