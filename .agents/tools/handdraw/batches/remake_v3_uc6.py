"""Remake v3, underwater cave batch 6 (floor invertebrates, 'move' sheets: rows move + idle; the spider crab + wave): banded coral
shrimp, hawaiian red shrimp, caribbean spiny lobster, slipper lobster, mediterranean spider crab, giant isopod, trumpet triton,
common octopus.  Built with their own builds (rule A) on the approved code: bb7 prawn() for the two shrimps (banded / tiny red),
hand-built lobsters (no claws: the spiny one with long thick spiny antennae, the slipper one flat with shovel-plate antennae),
ms7 crab() front-on for the spider crab (Khoi's crab layout), a segmented armoured dome for the isopod, a tall spired shell for
the triton; the octopus keeps its earlier silhouette and colours, re-shaded the v3 way (restyle.restyle_mask - as the devilfish).
No mouths (rule G).  Sizes: coral shrimp 46x16 -> 40x14, red shrimp 26x10 -> 24x10, spiny lobster 60x18 -> 56x18, slipper
lobster 48x14 -> 44x14, spider crab 46x18 -> 44x18, isopod 46x12 -> 44x12, triton 32x18, octopus 38x26.
Photos: Wikimedia Commons / iNaturalist / Reef Life Survey (26 Nov 2026).
usage: python remake_v3_uc6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
import finpoly as fp
from remake_v3_fs2 import vbar
from remake_v3_cs8 import gait
from remake_v3_bb7 import prawn
from remake_v3_ms7 import crab, ring_claw
from restyle import restyle_mask

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)
HERE = os.path.dirname(os.path.abspath(__file__))


def bands(im, x0, x1, every, col, light_min=60):
    """paint vertical colour bands over the light body pixels of a rendered sprite (coral shrimp)"""
    px = im.load()
    for x in range(x0, x1):
        if (x // every) % 2: continue
        for y in range(im.size[1]):
            r, g, b, a = px[x, y]
            if a > 200 and (r + g + b) / 3 > light_min * 2.2: px[x, y] = A(col, a)


# ------------------------------------------------------------------------------------------------ banded coral shrimp 40x14
# photos (Stenopus hispidus): a slim shrimp BANDED RED and WHITE all over, very LONG WHITE ANTENNAE (swept back over the body and
# forward), the third legs into LONG BANDED CLAWS held forward; white legs.
def banded_coral_shrimp(f, md='move'):
    im = prawn(f, md, 40, 14, 5, 27, top=[(0, 7.4), (0.25, 5.4), (0.45, 4.8), (0.7, 5.2), (1, 6.6)],
               bot=[(0, 9.2), (0.4, 10.2), (0.9, 10), (1, 9.2)],
               body_c=(88, 4, 60), leg=C(88, 4, 60), ant=C(92, 2, 60), rostrum=[(1, 0), (2, 0)],
               chel=True, chel_c=(C(52, 52, 30), C(86, 4, 60), C(52, 52, 30)), ant_back=True, seg=(0.15, 0.3, 0.45))
    bands(im, 0, 29, 4, C(48, 54, 30))
    return im


# ------------------------------------------------------------------------------------------------ hawaiian red shrimp 24x10
# photos (Halocaridina rubra, opae ula; anchialine cave pools): a TINY plain BRIGHT RED shrimp, a short rostrum, small arched body,
# thin legs, tiny claws hidden; short antennae.
def hawaiian_red_shrimp(f, md='move'):
    return prawn(f, md, 24, 10, 4, 17, top=[(0, 5.6), (0.3, 4.4), (0.5, 4.2), (0.8, 4.6), (1, 5.4)],
                 bot=[(0, 6.6), (0.4, 7.2), (0.9, 7), (1, 6.4)],
                 body_c=(48, 58, 32), leg=C(46, 50, 32), ant=C(52, 44, 32), rostrum=[(1, 0)], seg=(0.2, 0.4))


# ------------------------------------------------------------------------------------------------ caribbean spiny lobster 56x18
# photos (Panulirus argus; cave ledges, antennae out): NO CLAWS; a cylindrical SPINY carapace with two big horns over the eyes, a
# segmented tail with big CREAM-YELLOW SPOTS, a tail fan; brown-olive and tan; very LONG THICK SPINY ANTENNAE curving forward and up;
# striped legs.
def caribbean_spiny_lobster(f, md='move'):
    W, H = 56, 18
    cr = Creature(W, H)
    outline(cr, 8, 38, top=[(0, 10), (0.14, 9), (0.44, 8.4), (0.54, 7.6), (0.6, 6.6), (0.86, 6.2), (0.96, 7), (1, 9)],
            bot=[(0, 13), (0.16, 13.8), (0.46, 14.4), (0.9, 14.4), (0.97, 13.6), (1, 12.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: (48, 22, 70) if u < 0.55 else (44, 24, 60))
    for u in (0.1, 0.2, 0.3, 0.4, 0.5): x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)
    for u in (0.15, 0.35): x = at(cr, u); V.mark([(x, ypos(cr, x, 0.35)), (x + 1, ypos(cr, x + 1, 0.35)), (x, ypos(cr, x, 0.35) + 1)], fixed=C(84, 40, 92))
    V.mark(dots(cr, 0.58, 0.96, 0.1, 0.7, 2, 2, seed=181), dk=-3)                                     # spiny carapace
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    dk = A(C(30, 20, 60)); spine = A(C(60, 20, 70))
    for x in range(at(cr, 0.58), cr.x1, 2): cr.extra.append((x, cr.prof[x][0] - 1, dk))             # carapace spines
    t, b = cr.prof[cr.x1]
    cr.extra += [(cr.x1, t - 1, dk), (cr.x1 + 1, t - 2, dk)]                                         # horns over the eye
    xe = at(cr, 0.94); cr.extra += [(xe, cr.prof[xe][0], A(EYE_K))]
    path = line((cr.x1, t), (W - 6, 3 - tw)) + line((W - 6, 3 - tw), (W - 2, 1))                    # long thick antennae
    for i, (x, y) in enumerate(path):
        if 0 <= x < W and 0 <= y < H: cr.extra += [(x, y, A(C(44, 26, 55))), (x, y + 1, A(C(34, 24, 55)) if i < len(path) * 0.7 else A(C(44, 26, 55), 0))]
        if i % 3 == 0 and 0 <= y - 1 < H: cr.extra.append((x, y - 1, spine))
    for p in line((cr.x1, t + 2), (W - 3, t - 1 + tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(C(50, 22, 60), 210)))
    for i, u in enumerate((0.6, 0.67, 0.74, 0.81, 0.88)):                                           # striped walking legs, swept back
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for j, (xx, yy) in enumerate(line((x, cr.prof[x][1] + 1), (x - 1, H - 3)) + line((x - 1, H - 3), (x - 2 + dx, H - 1))):
            cr.extra.append((xx, yy, A(C(70, 24, 80) if j % 2 else C(40, 22, 60))))
    fan = {}
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for i in range(6):
        for y in range(yc - 1 - i // 2, yc + 2 + i // 2): fan[(cr.x0 - i, y + (tw if i > 3 and md == 'move' else 0))] = 1.0
    fins = [dict(px=fan, col=(0, 0, 0), fx=dict(col=C(46, 22, 70), tip=C(52, 22, 70), rays='lines', every=2, ray_dl=6, rim='none', alpha=(230, 210)))]
    return cr.render(fins)


# ------------------------------------------------------------------------------------------------ slipper lobster 44x14
# photos (Scyllarides latus; Mediterranean caves): a FLAT, wide, armoured lobster lying low; NO CLAWS and no long antennae - the
# antennae are BROAD FLAT PLATES (shovels) in front of the head; brown with darker mottling and a few pale spots, a short tail fan,
# short legs.
def slipper_lobster(f, md='move'):
    """v3 (Khoi 26 Nov: v1/v2 read as a log or a fish): hand-placed and STOUT, as in the photos - a big high knobbly carapace,
    a tail of four rounded humped segments tapering back, a fanned tail, and the paler flat shovel plates (scalloped front)
    in front of the eye; four short legs."""
    W, H = 40, 14
    st, tw = gait(f, md)
    tops = {}
    for i, x0 in enumerate((7, 11, 15, 19)):                                                         # humped abdominal segments
        for dx in range(4):
            tops[x0 + dx] = (7 - i) - (1 if dx in (1, 2) else 0) + (1 if dx == 0 and i == 0 else 0)
    for x in range(23, 33):                                                                          # carapace
        tops[x] = 2 if 25 <= x <= 30 else 3
    bots = {x: (10 if x >= 11 else 9) for x in tops}
    bots[32] = 9
    pal = [C(60, 26, 60), C(48, 26, 57), C(40, 25, 55), C(31, 22, 52)]
    ol = C(20, 15, 48)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    body = {(x, y) for x in tops for y in range(tops[x], bots[x] + 1)}
    for (x, y) in body:
        t, b_ = tops[x], bots[x]; r = (y - t) / max(1, b_ - t)
        edge = any((x + a, y + bb) not in body for a, bb in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        c = ol if edge else pal[0] if y == t + 1 else pal[1] if r < 0.5 else pal[2] if r < 0.8 else pal[3]
        px[x, y] = A(c)
    for x0 in (11, 15, 19, 23):                                                                      # segment / neck grooves
        for y in range(tops[x0] + 1, bots[x0]): px[x0, y] = A(pal[3])
    for x in range(24, 32): px[x, 7] = A(pal[3])                                                     # carapace side ridge
    for (x, y) in ((25, 4), (28, 5), (30, 4), (26, 8), (29, 9)): px[x, y] = A(pal[3])                # knobs / pits
    for x in (25, 28, 30): px[x, 1] = A(ol)                                                          # spines on top
    lift = tw if md != 'move' else 0
    pl, pm, pd = C(66, 24, 64), C(54, 24, 62), C(42, 22, 58)
    plate = {}
    for dx, (t, b_) in enumerate(((4, 8), (4, 8), (4, 8), (5, 8), (5, 8), (5, 7))):
        for y in range(t, b_ + 1): plate[(33 + dx, y - (lift if dx > 1 else 0))] = 1
    plate[(39, 5 - lift)] = 1; plate[(39, 7 - lift)] = 1                                             # scalloped front edge
    for (x, y) in plate:
        edge = any((x + a, y + bb) not in plate and (x + a, y + bb) not in body for a, bb in ((1, 0), (0, 1), (0, -1)))
        px[x, y] = A(ol if edge else pl if y <= 5 - lift else pm if y <= 6 - lift else pd)
    px[32, 3] = A(EYE_K); px[32, 2] = A(ol); px[33, 3] = A(ol)                                        # eye on the front corner
    for i, x in enumerate((24, 27, 30, 33)):                                                         # short walking legs, swept back
        d = st if i % 2 == 0 else -st
        for (lx, ly) in ((x, 11), (x, 12), (x - 1 + d, 13)):
            if lx < W: px[lx, ly] = A(C(44, 22, 56) if ly < 13 else ol)
    for (x, y) in ((6, 6), (6, 7), (6, 8), (6, 9), (5, 5), (5, 6), (5, 7), (5, 8), (5, 9), (5, 10), (4, 5), (4, 6), (4, 7),
                   (4, 8), (4, 9), (4, 10), (3, 5), (3, 7), (3, 8), (3, 10)):                        # fanned tail
        yy = y + (1 if (md == 'move' and f == 1 and x < 5) else 0)
        px[x, yy] = A(pl if x == 5 and y in (6, 7) else pm if x > 3 else ol, 240)
    return im


# ------------------------------------------------------------------------------------------------ mediterranean spider crab 44x18
# photos (Maja squinado): a ROUND-TRIANGULAR carapace covered in SPINES and knobs, two horns in front, orange-red to brick; LONG
# thin legs; SMALL claws.  Front-on crab layout (ms7 crab(), Khoi's choice).
def mediterranean_spider_crab(f, md='move'):
    W, H = 44, 18

    def claw(side, lift, md, f, mir):
        x0 = 15 if side < 0 else mir(15) - 3; cy = 11 - lift
        cl, cm, tip = C(56, 40, 40), C(46, 40, 38), C(30, 20, 40)
        pts = [(x0 + dx, cy + dy, cl if dy == 0 else cm) for dx in range(4) for dy in range(2)]
        xi = x0 + 4 if side < 0 else x0 - 1
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, tip), (xi, cy + 1, tip)]
        return ring_claw(pts, C(26, 18, 40))
    im = crab(f, md, W, H, 14, 29,
              top=[(0, 10), (0.1, 7.4), (0.3, 5.6), (0.5, 5), (0.7, 5.6), (0.9, 7.4), (1, 10)],
              bot=[(0, 11), (0.15, 12), (0.5, 12.6), (0.85, 12), (1, 11)],
              fillc=(52, 40, 40), mottle=184, legc=(C(52, 36, 40), C(38, 30, 40), C(48, 34, 40), C(34, 28, 40)),
              knees=[(10, 6), (7, 7), (4, 9), (2, 11)], feet=[9, 6, 4, 1], root_y=8, legw=0.4, claw=claw, eyes=(20, 4),
              teeth=[(16, 6), (15, 7), (17, 5)])
    px = im.load(); sp = A(C(36, 30, 40))
    for x in range(16, 28, 2):                                                                       # spines on the carapace edge
        for y in range(H):
            if px[x, y][3] == 255:
                if y - 1 >= 0 and px[x, y - 1][3] == 0: px[x, y - 1] = sp
                break
    return im


# ------------------------------------------------------------------------------------------------ giant isopod 44x12
# photos (Bathynomus giganteus): a giant PILLBUG - a long low DOMED body of overlapping ARMOURED SEGMENTS, lilac-grey to pale
# brownish-violet; big dark compound eyes at the front, two pairs of antennae, a broad rounded tail shield (pleotelson) with short
# uropods; seven pairs of short legs walking under it.
def giant_isopod(f, md='move'):
    W, H = 44, 12
    cr = Creature(W, H)
    outline(cr, 4, 38, top=[(0, 7), (0.1, 5.2), (0.3, 3.6), (0.6, 3.2), (0.86, 3.8), (0.96, 5), (1, 7)],
            bot=[(0, 8.6), (0.2, 9), (0.5, 9.2), (0.85, 9), (1, 8.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: (70, 10, 300))
    for x in range(at(cr, 0.16), at(cr, 0.92), 3): V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1] + 1)], dk=-2)
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    xe = at(cr, 0.94); cr.extra += [(xe, cr.prof[xe][0] + 1, A(C(22, 8, 300))), (xe - 1, cr.prof[xe][0] + 1, A(C(22, 8, 300)))]
    t, b = cr.prof[cr.x1]
    for p in line((cr.x1, t + 1), (W - 1, t - 2 + tw)) + line((cr.x1, t + 2), (W - 2, t + 3 - tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(C(60, 10, 300), 220)))
    for i, u in enumerate([0.24 + 0.1 * k for k in range(7)]):                                       # seven pairs of short legs
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1 + dx, H - 1)): cr.extra.append((p[0], p[1], A(C(76, 8, 300))))
    cr.extra += [(cr.x0 - 1, cr.prof[cr.x0][1] - 1, A(C(60, 10, 300))), (cr.x0 - 2, cr.prof[cr.x0][1], A(C(60, 10, 300)))]   # uropods
    return cr.render([])


# ------------------------------------------------------------------------------------------------ trumpet triton 32x18
# photos (Charonia variegata): a TALL, SLENDER spired shell of many rounded whorls rising back, CREAM with BROWN CRESCENT marks in
# spiral rows, a big ORANGE aperture edged with white teeth; a mottled yellowish foot, short tentacles.
def trumpet_triton(f, md='move'):
    W, H = 32, 18
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 0, -1][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    fr = [C(76, 30, 80), C(66, 30, 75), C(56, 28, 70), C(40, 20, 65)]
    sole = {}
    for x in range(4, 25 + creep):
        for y in (15, 16, 17):
            if (x == 4 and y == 15) or (x == 24 + creep and y == 15): continue
            sole[(x, y)] = fr[0] if y == 15 else fr[1] if y == 16 else fr[2]
    for (x, y), c in sole.items():
        edge = any((x + a, y + b) not in sole for a, b in ((1, 0), (-1, 0), (0, -1)))
        px[x, y] = A(fr[3] if (edge and y < 17) else c)
    for p in line((25 + creep, 14), (27, 11 + tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(fr[2], 230)
    px[24 + creep, 14] = A(EYE_K)
    whorls = [(16.0, 11.0, 7.6, 4.0), (11.5, 7.4, 5.4, 3.0), (8.0, 4.8, 3.8, 2.2), (5.4, 2.8, 2.6, 1.6), (3.6, 1.4, 1.6, 1.1)]
    Ls = [84, 76, 68, 60, 52]; shell = {}
    for k, (cx, cy, rx, ry) in enumerate(whorls):
        for y in range(H - 3):
            for x in range(W):
                dx, dy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
                if dx * dx + dy * dy > 1.0 or (x, y) in shell: continue
                shell[(x, y)] = (int(min(4, max(0, (1 - (-dx * 0.6 - dy * 0.8)) * 2.0))), k)
    for (x, y), (k, w) in shell.items():
        edge = any((x + a, y + b) not in shell for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        below = shell.get((x, y + 1)); suture = below is not None and below[1] < w
        crescent = ((x * 2 + y * 3) % 7 == 0) and not edge
        L = Ls[k] - (20 if (edge or suture) else 0)
        px[x, y] = A(C(42, 34, 55) if crescent else C(max(16, L), 16 if not (edge or suture) else 22, 75))
    for (x, y) in [(21, 11), (22, 11), (22, 12), (21, 12), (22, 13), (21, 13), (20, 13)]: px[x, y] = A(C(64, 50, 60))   # orange aperture
    for (x, y) in [(23, 11), (23, 13)]: px[x, y] = A(C(90, 6, 80))                                   # white teeth on its lip
    return im


# ------------------------------------------------------------------------------------------------ common octopus 38x26
# Khoi 26 Nov: the octopus keeps its EARLIER silhouette, arms and colour scheme (it read well); only the style changes -
# restyle.restyle_mask re-shades the old frames per pixel run (base tone, the lower part of each run darker, a darker-shade outline),
# the eye and the pale suckers kept as markings.
def common_octopus(f, md='move'):
    return restyle_mask(os.path.join(HERE, 'src', 'uc_common_octopus_src.png'), 0 if md == 'move' else 1, f, 38, 26)


SPECIES = {
    'uc_banded_coral_shrimp_move_40x14_4f.png': (banded_coral_shrimp, 40, 14, 2),
    'uc_hawaiian_red_shrimp_move_24x10_4f.png': (hawaiian_red_shrimp, 24, 10, 2),
    'uc_caribbean_spiny_lobster_move_56x18_4f.png': (caribbean_spiny_lobster, 56, 18, 2),
    'uc_slipper_lobster_move_40x14_4f.png': (slipper_lobster, 40, 14, 2),
    'uc_mediterranean_spider_crab_move_44x18_4f.png': (mediterranean_spider_crab, 44, 18, 3),
    'uc_giant_isopod_move_44x12_4f.png': (giant_isopod, 44, 12, 2),
    'uc_trumpet_triton_move_32x18_4f.png': (trumpet_triton, 32, 18, 2),
    'uc_common_octopus_move_38x26_4f.png': (common_octopus, 38, 26, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]], w, h).save(os.path.join(out, name)); print('built', name)
