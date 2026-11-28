"""Remake v3, cold water batch 7 (floor invertebrates, 'move' sheets: rows move + idle; the edible crab + wave): common hermit crab,
common whelk, edible crab, european lobster, northern shrimp, squat lobster, orange-footed sea cucumber.  Each its own build (rule A),
checked against the approved crustaceans and snails (bb7, by7, cs, fs, ms, uc6): the hermit crab a red crab half out of a pale
borrowed whelk shell with one BIG right claw; the whelk a BROAD squat shell with wavy ribs and a siphon tube (not the tall uc
triton); the edible crab on the shared front-on crab layout (Khoi's choice for crabs) with a pie-crust oval carapace and black-tipped
claws; the lobster a blue-black armoured tube with TWO UNEQUAL big claws held forward (crusher and cutter); the northern shrimp a
pink humped prawn with a LONG UPCURVED TOOTHED rostrum; the squat lobster SHORT with its tail tucked under, orange with blue stripes
and very LONG spiny arms; the sea cucumber a fat warty sausage on rows of orange tube feet with a bushy tentacle crown.  No mouths.
Sizes: hermit 30x18, whelk 28x18, edible crab 36x16, lobster 68x20 -> 56x18, shrimp 48x16 -> 42x14, squat lobster 38x14 -> 36x14,
sea cucumber 36x12.  Photos: Wikimedia Commons / iNaturalist / Seasearch / MarLIN (26 Nov 2026).
usage: python remake_v3_cw7.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_fs2 import fx
from remake_v3_cs8 import gait
from remake_v3_bb7 import prawn
from remake_v3_ms7 import crab, ring_claw

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def shade_blob(px, pts, pal, ol):
    """fill a set of pixels with a 3-step top-lit ramp by row inside each column, outlined with `ol`"""
    S = set(pts)
    for (x, y) in S:
        col = sorted(yy for (xx, yy) in S if xx == x); t, b = col[0], col[-1]; r = (y - t) / max(1, b - t)
        edge = any((x + a, y + bb) not in S for a, bb in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        px[x, y] = A(ol if edge else pal[0] if r < 0.34 else pal[1] if r < 0.7 else pal[2])


def ellipse(cx, cy, rx, ry):
    return [(x, y) for x in range(int(cx - rx - 1), int(cx + rx + 2)) for y in range(int(cy - ry - 1), int(cy + ry + 2))
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0]


# ------------------------------------------------------------------------------------------------ common hermit crab 30x18
# photos (Pagurus bernhardus): a RED-ORANGE crab with its soft abdomen in a borrowed PALE WHELK SHELL carried behind; the RIGHT CLAW
# much BIGGER than the left, both rough and granular; long stalked eyes, long antennae, walking legs out of the shell mouth.
def common_hermit_crab(f, md='move'):
    W, H = 30, 18
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    st, tw = gait(f, md)
    shell = ellipse(10.5, 10.5, 8.5, 6) + ellipse(5.5, 6.5, 4, 3.2) + ellipse(3, 4.2, 2.2, 1.8)
    shell = [(x, y) for (x, y) in shell if 0 <= x < W and 0 <= y < H - 1]
    shade_blob(px, shell, (C(88, 10, 80), C(76, 14, 75), C(62, 16, 70)), C(40, 14, 60))
    for (x, y) in shell:                                                                             # spiral sutures and ribs
        if (x - y) % 5 == 0 and px[x, y][:3] != A(C(40, 14, 60))[:3]: px[x, y] = A(C(56, 16, 65))
    body = [(x, y) for x in range(18, 23) for y in range(10, 15)] + [(x, y) for x in range(20, 23) for y in range(8, 10)]
    shade_blob(px, body, (C(56, 54, 40), C(46, 52, 36), C(36, 44, 34)), C(24, 30, 32))
    for i, x0 in enumerate((18, 20, 22)):                                                            # walking legs out of the shell
        d = st if i % 2 == 0 else -st
        for p in line((x0, 15), (x0 + 1 + d, H - 1)): px[p] = A(C(50, 50, 38))
    big = ellipse(25.5, 12.5, 3.6, 2.6)                                                              # the big right claw
    shade_blob(px, big, (C(66, 50, 45), C(56, 52, 40), C(44, 46, 36)), C(24, 30, 32))
    for (x, y) in big[::3]: px[x, y] = A(C(72, 40, 50)) if px[x, y][:3] != A(C(24, 30, 32))[:3] else px[x, y]
    px[28, 11] = A(C(84, 10, 80)); px[28, 13] = A(C(84, 10, 80))
    small = ellipse(24, 9.5 - (1 if (md == 'idle' and f == 2) else 0), 1.6, 1.2)
    shade_blob(px, small, (C(60, 50, 42), C(50, 50, 38), C(40, 44, 36)), C(24, 30, 32))
    for (x, y) in ((22, 7), (22, 6), (23, 7), (23, 6)): px[x, y] = A(C(46, 40, 40))                  # eye stalks
    px[22, 5] = A(EYE_K); px[23, 5 - (1 if md == 'idle' and f == 1 else 0)] = A(EYE_K)
    for p in line((24, 7), (W - 1, 2 + tw)): px[p] = A(C(52, 46, 40), 200)                           # antennae
    return im


# ------------------------------------------------------------------------------------------------ common whelk 28x18
# photos (Buccinum undatum): a BROAD, squat spiral shell of a few rounded whorls and a short spire, WAVY AXIAL RIBS crossed by fine
# spiral ridges, CREAMY BROWN; a wide aperture ending in a short SIPHONAL CANAL; a pale cream foot speckled dark, the SIPHON tube raised
# in front like a snorkel, short tentacles.
def common_whelk(f, md='move'):
    """v2 (Khoi 26 Nov: v1 read as a lump): a CONICAL shell - a big rounded body whorl and a short pointed spire of 3 whorls rising
    back, sutures between them, WAVY AXIAL RIBS on every whorl, a wide pale aperture at the front with a short siphonal notch below;
    the shell sits ON the broad speckled foot; a long siphon tube held up in front, a tentacle with the eye at its base."""
    W, H = 28, 18
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 0, -1][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    fo = (C(84, 12, 80), C(76, 14, 76), C(66, 14, 72)); fol = C(46, 14, 66)
    foot = [(x, y) for x in range(4, 24 + creep) for y in (14, 15, 16, 17)
            if not ((x == 4 and y < 16) or (x == 23 + creep and y < 16) or (x >= 22 + creep and y == 14))]
    shade_blob(px, foot, fo, fol)
    for x in range(6, 22, 3): px[x, 15 + (x // 3) % 2] = A(C(52, 14, 66))                               # speckles
    whorls = [(13.0, 10.0, 7.6, 4.4), (8.4, 5.6, 4.4, 2.8), (5.4, 3.0, 2.6, 1.7), (3.6, 1.4, 1.4, 1.0)]
    Ls = [(74, 66, 56), (70, 62, 52), (66, 58, 48), (62, 54, 46)]
    owner = {}
    for k, (cx, cy, rx, ry) in enumerate(whorls):
        for (x, y) in ellipse(cx, cy, rx, ry):
            if 0 <= x < W and 0 <= y < 15 and (x, y) not in owner: owner[(x, y)] = k
    ol = C(34, 18, 60)
    for (x, y), k in owner.items():
        cx, cy, rx, ry = whorls[k]
        edge = any((x + a_, y + b_) not in owner for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        below = owner.get((x, y + 1)); suture = below is not None and below < k
        r = ((y + 0.5 - cy) / ry + 1) / 2
        rib = (x + (y // 2) % 2) % 3 == 0
        if edge or suture: c = ol
        else:
            c = C(Ls[k][0 if r < 0.35 else 1 if r < 0.7 else 2], 22, 72)
            if rib: c = C(Ls[k][2] - 8, 22, 68)
        px[x, y] = A(c)
    for (x, y) in ((18, 10), (19, 10), (19, 11), (19, 12), (18, 12), (18, 11)): px[x, y] = A(C(88, 8, 80))   # pale aperture
    px[20, 11] = A(C(76, 14, 78)); px[20, 12] = A(ol); px[19, 13] = A(ol)                                    # flared lip, notch
    for p in line((20, 13), (25 + creep // 2, 6 - tw)):                                                      # the siphon, held up
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(C(78, 12, 80)); px[min(W - 1, p[0] + 1), p[1]] = A(C(62, 14, 74))
    for p in line((23 + creep, 14), (26, 11 + tw)):                                                          # tentacle
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(C(74, 12, 78), 230)
    px[min(W - 1, 22 + creep), 13] = A(EYE_K)
    return im


# ------------------------------------------------------------------------------------------------ edible crab 36x16
# photos (Cancer pagurus): a BROAD OVAL carapace with a CRIMPED PIE-CRUST front edge, REDDISH-BROWN; HEAVY claws with BLACK FINGER
# TIPS, hairy short legs.  Front-on crab layout (ms7 crab(), Khoi's crab choice).
def edible_crab(f, md='move'):
    W, H = 36, 16

    def claw(side, lift, md, f, mir):
        x0 = 6 if side < 0 else mir(6) - 5; cy = 9 - lift
        cl, cm, tip = C(56, 40, 45), C(46, 40, 42), C(12, 6, 40)
        pts = [(x0 + dx, cy + dy, cl if dy == 0 else cm) for dx in range(6) for dy in range(3) if not (dx in (0, 5) and dy == 2)]
        xi = x0 + 6 if side < 0 else x0 - 1
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, tip), (xi, cy + 2, tip), (xi, cy + 1, tip)]
        return ring_claw(pts, C(24, 20, 40))
    im = crab(f, md, W, H, 9, 26,
              top=[(0, 8.4), (0.1, 6.4), (0.3, 5), (0.5, 4.6), (0.7, 5), (0.9, 6.4), (1, 8.4)],
              bot=[(0, 9.4), (0.15, 10.4), (0.5, 11), (0.85, 10.4), (1, 9.4)],
              fillc=(46, 36, 50), mottle=271, legc=(C(50, 32, 50), C(38, 28, 48), C(46, 30, 48), C(34, 26, 46)),
              knees=[(7, 7), (5, 8), (3, 10), (2, 11)], feet=[6, 4, 3, 1], root_y=8, legw=0.5, claw=claw, eyes=(16, 4))
    px = im.load(); cr_ = A(C(34, 26, 48))
    for x in range(11, 25, 2):                                                                       # pie-crust edge
        for y in range(H):
            if px[x, y][3] == 255:
                if y - 1 >= 0 and px[x, y - 1][3] == 0: px[x, y - 1] = cr_
                break
    return im


# ------------------------------------------------------------------------------------------------ european lobster 56x18
# photos (Homarus gammarus): a BLUE-BLACK armoured lobster speckled with PALE YELLOW-WHITE flecks, a cylindrical carapace with a short
# toothed rostrum, a segmented tail and a TAIL FAN; TWO BIG UNEQUAL CLAWS held forward - a heavy round CRUSHER and a slimmer toothed
# CUTTER; long REDDISH antennae; blue legs.
def european_lobster(f, md='move'):
    W, H = 56, 18
    cr = Creature(W, H)
    outline(cr, 6, 34, top=[(0, 10.2), (0.14, 9.2), (0.45, 8.4), (0.55, 7.4), (0.62, 6.2), (0.88, 6), (0.97, 7), (1, 8.6)],
            bot=[(0, 12.6), (0.16, 13.4), (0.46, 14), (0.9, 14), (1, 12.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: (40, 24, 255) if v < 0.5 else (32, 22, 255))
    for u in (0.1, 0.2, 0.3, 0.4, 0.5): x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)
    V.mark(dots(cr, 0.04, 0.96, 0.1, 0.7, 3, 2, jit=1, seed=272), fixed=C(84, 30, 95))               # pale yellow flecks
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    t, b = cr.prof[cr.x1]
    cr.extra += [(cr.x1 + 1, t + 1, A(C(28, 20, 255))), (cr.x1 + 2, t + 1, A(C(28, 20, 255)))]      # short rostrum
    xe = at(cr, 0.94); cr.extra.append((xe, cr.prof[xe][0] - 1, A(EYE_K)))
    for p in line((cr.x1, t), (W - 6, 1 + tw)) + line((W - 6, 1 + tw), (W - 1, 2)):                 # long reddish antennae
        if 0 <= p[0] < W and 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(C(48, 40, 35), 220)))
    lift = 1 if (md == 'idle' and f == 2) else 0
    arm, cl, cm, cd, ol = C(36, 20, 255), C(40, 22, 255), C(32, 20, 255), C(24, 18, 255), C(14, 12, 255)
    for p in line((at(cr, 0.86), b), (cr.x1 + 3, b + 2)): cr.extra.append((p[0], p[1], A(arm)))     # the arms
    crusher = ellipse(cr.x1 + 8, b + 0.5 - lift, 5.4, 3)                                             # heavy round crusher (near side)
    cutter = ellipse(cr.x1 + 9, t + 0.5, 5.6, 1.8)                                                   # slimmer cutter (far side)
    for blob, pal in ((cutter, (cm, cd, cd)), (crusher, (cl, cm, cd))):
        S = set(p for p in blob if 0 <= p[0] < W and 0 <= p[1] < H)
        for (x, y) in S:
            col = sorted(yy for (xx, yy) in S if xx == x); r = (y - col[0]) / max(1, col[-1] - col[0])
            edge = any((x + a, y + bb) not in S for a, bb in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            cr.extra.append((x, y, A(ol if edge else pal[0] if r < 0.34 else pal[1] if r < 0.7 else pal[2])))
    random.seed(273)
    for _ in range(6):
        x, y = random.choice(crusher); cr.extra.append((x, y, A(C(80, 30, 95))))
    for i, u in enumerate((0.62, 0.7, 0.78, 0.86)):                                                  # walking legs, swept back
        x = at(cr, u); d = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1, H - 2)) + [(x - 2 + d, H - 1)]: cr.extra.append((p[0], p[1], A(C(46, 30, 250))))
    fan = {}
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for i in range(5):
        for y in range(yc - 1 - i // 2, yc + 2 + i // 2): fan[(cr.x0 - i, y + (tw if i > 2 and md == 'move' else 0))] = 1.0
    fins = [dict(px=fan, col=(0, 0, 0))]
    fx(fins, dict(col=C(34, 22, 255), tip=C(42, 22, 255), rays='lines', every=2, ray_dl=6, rim='none', alpha=(235, 215)))
    return cr.render(fins)


# ------------------------------------------------------------------------------------------------ northern shrimp 42x14
# photos (Pandalus borealis): a slender PINK-RED shrimp, semi-translucent, a HUMPED abdomen (the bend high at the third segment), a
# LONG UPCURVED ROSTRUM with a row of TEETH, long red antennae, thin legs, a tail fan.
def northern_shrimp(f, md='move'):
    return prawn(f, md, 42, 14, 6, 26, top=[(0, 7.6), (0.2, 6), (0.38, 4.8), (0.55, 5.6), (0.75, 5.8), (1, 6.8)],
                 bot=[(0, 9.4), (0.3, 10), (0.6, 10.2), (0.9, 10), (1, 9)],
                 body_c=(64, 40, 25), leg=C(62, 36, 25), ant=C(54, 44, 28),
                 rostrum=[(1, 0), (2, 0), (3, -1), (4, -1), (5, -2), (6, -3)], teeth=[(2, -1), (4, -2)],
                 alpha=235, seg=(0.15, 0.3, 0.45), legs_u=(0.66, 0.74, 0.82, 0.9))


# ------------------------------------------------------------------------------------------------ squat lobster 36x14
# photos (Galathea strigosa): SHORT and flattened, the TAIL TUCKED UNDER the body, a bright ORANGE-RED carapace crossed by ELECTRIC-BLUE
# transverse stripes; very LONG, SPINY ARMS held forward with slim claws; short antennae; legs splayed.
def squat_lobster(f, md='move'):
    """v2 (Khoi 26 Nov: v1 read as a sausage with a stick): hand-placed - a flattened carapace ridged across by ELECTRIC-BLUE lines on
    ORANGE-RED, a pointed spiny rostrum, the abdomen FOLDED UNDER as a rounded segmented rear, the very LONG chelipeds (longer than the
    body) held forward and up, spiny on top, with slim open claws; three walking legs bent at the knee; long antennae."""
    W, H = 36, 14
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    st, tw = gait(f, md)
    org, orm, ord_, blue, ol = C(58, 46, 38), C(50, 46, 36), C(40, 42, 34), C(56, 30, 240), C(24, 26, 32)   # 27 Nov audit: house chroma
    cara = [(x, y) for x in range(12, 23) for y in range(5, 11) if (x, y) not in {(12, 5), (13, 5), (12, 6), (22, 5), (22, 10), (21, 10), (12, 10)}]
    tail = [(x, y) for (x, y) in ellipse(10.5, 9, 4.2, 2.8) if (x, y) not in cara]                       # folded abdomen
    shade_blob(px, tail, (org, orm, ord_), ol)
    for x in (8, 10): px[x, 8] = A(ol); px[x, 9] = A(ol)                                                 # its segments
    shade_blob(px, cara, (org, orm, ord_), ol)
    for x in range(13, 22, 2):                                                                           # blue transverse ridges
        for y in range(6, 10): px[x, y] = A(blue if y < 9 else C(44, 28, 240))
    px[23, 6] = A(ord_); px[24, 6] = A(ol)                                                               # spiny rostrum
    px[21, 4] = A(ol); px[21, 5] = A(EYE_K)                                                              # eye
    for p in line((23, 5), (31, 1 + tw)):                                                                # antennae
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(C(56, 48, 38), 210)
    lift = 1 if (md == 'idle' and f == 2) else 0
    arm = line((22, 9), (28, 7 - lift)) + line((28, 7 - lift), (32, 7 - lift))                           # the long cheliped
    for i, (x, y) in enumerate(arm):
        px[x, y] = A(org); px[x, y + 1] = A(ord_)
        if i % 3 == 0: px[x, y + 1] = A(blue)
        if i % 2 == 1 and px[x, y - 1][3] == 0: px[x, y - 1] = A(ol)                                    # spines on top
    cy = 7 - lift
    for (x, y, c) in ((33, cy, org), (34, cy, org), (35, cy - 1, ord_), (33, cy + 1, ord_), (34, cy + 2, ord_), (35, cy + 2, ol)):
        if 0 <= y < H: px[x, y] = A(c)                                                                   # slim open claw
    for i, x in enumerate((14, 17, 20)):                                                                 # walking legs, knee up
        d = st if i % 2 == 0 else -st
        for (lx, ly) in ((x, 11), (x + 1, 11), (x + 2 + d, 12), (x + 2 + d, 13)):
            if 0 <= lx < W: px[lx, ly] = A(org if ly == 11 else ord_)
    return im


# ------------------------------------------------------------------------------------------------ orange-footed sea cucumber 36x12
# photos (Cucumaria frondosa): a FAT, WARTY sausage, DARK BROWN-PURPLE, with rows of ORANGE TUBE FEET underneath; at the front a crown
# of BUSHY, branched feeding TENTACLES (dark with orange); it creeps very slowly.
def orange_footed_sea_cucumber(f, md='move'):
    W, H = 36, 12
    cr = Creature(W, H)
    outline(cr, 3, 27, top=[(0, 7.4), (0.15, 5.6), (0.5, 4.4), (0.85, 4.6), (1, 6)],
            bot=[(0, 9), (0.2, 9.8), (0.5, 10), (0.9, 9.8), (1, 8.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: (32, 14, 340))
    V.mark(dots(cr, 0.04, 0.96, 0.05, 0.7, 3, 2, jit=1, seed=274), fixed=C(46, 16, 340))             # warts
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    for x in range(cr.x0 + 1, cr.x1, 2):                                                             # rows of orange tube feet
        k = 1 if ((x // 2) % 2 == 0) == (st > 0) else 0
        cr.extra += [(x, H - 1, A(C(66, 72, 55))), (x, H - 2, A(C(60, 66, 52)))] if k or st == 0 else [(x, H - 2, A(C(66, 72, 55))), (x + 1, H - 1, A(C(60, 66, 52)))]
    t, b = cr.prof[cr.x1]; xc = cr.x1 + 1
    random.seed(275)
    for k in range(6):                                                                               # the bushy branched tentacle crown
        for dy in range(-4 + k // 2, 3 - k // 2):
            x = xc + k; y = (t + b) // 2 + dy - 1 + (tw if k > 2 else 0)
            if 0 <= x < W and 0 <= y < H and (k < 2 or random.random() < 0.75):
                cr.extra.append((x, y, A(C(66, 70, 55) if (k + dy) % 2 else C(50, 60, 45))))
    return cr.render([])


SPECIES = {
    'cw_common_hermit_crab_move_30x18_4f.png': (common_hermit_crab, 30, 18, 2),
    'cw_common_whelk_move_28x18_4f.png': (common_whelk, 28, 18, 2),
    'cw_edible_crab_move_36x16_4f.png': (edible_crab, 36, 16, 3),
    'cw_european_lobster_move_56x18_4f.png': (european_lobster, 56, 18, 2),
    'cw_northern_shrimp_move_42x14_4f.png': (northern_shrimp, 42, 14, 2),
    'cw_squat_lobster_move_36x14_4f.png': (squat_lobster, 36, 14, 2),
    'cw_orange_footed_sea_cucumber_move_36x12_4f.png': (orange_footed_sea_cucumber, 36, 12, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]], w, h).save(os.path.join(out, name)); print('built', name)
