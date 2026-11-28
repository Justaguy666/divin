"""Remake v3, clear spring batch 7 (non-fish, 'move' sheets): florida cave crayfish, pantanal crab (move / idle / wave), loggerhead
musk turtle, toad headed turtle, rasp elimia.  Rendering: volume.py on silhouettes traced with shapes.outline (shells, carapaces);
render refs: bw amazon crab (front-on crab: lit dome, legs darker, claws ringed), pf amano / ghost shrimp (side-on crustacean),
pf / bw / ac snails (lit top-left shell, pale foot).  Anatomy from photos (Wikimedia Commons / iNaturalist, 25 Nov 2026).
Turtles: SHORT bent legs under a low shell (the old stilt legs were wrong).  Sizes kept.
usage: python remake_v3_cs8.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
import finpoly as fp
from sp_a import BEND, FL
from sp_c import line

A = lambda c, a=255: tuple(c[:3]) + (a,)


def gait(f, md):
    """(step, twitch): legs step +-1 in alternating pairs in 'move'; idle twitches antennae / heads only"""
    return ([0, 1, 0, -1][f] if md == 'move' else 0), ([0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f])


def limb(cr, p0, p1, light, dark, thick=2):
    """a short 2 px limb: a light upper row and a darker lower row (refs: legs darker than the body, read as one stroke)"""
    for (x, y) in line(p0, p1):
        cr.extra.append((x, y, A(light)))
        if thick > 1: cr.extra.append((x + 1, y, A(dark)))


# ------------------------------------------------------------------------------------------------ florida cave crayfish 52x18
# photos (Procambarus / Troglocambarus cave crayfish of Florida springs): ghost-white, faintly pink, translucent-looking; a smooth
# carapace with a cervical groove and a pointed rostrum, a segmented abdomen ending in a tail FAN, eyes reduced to pale nubs, two
# LONG antennae, slender claws held forward, four pairs of thin walking legs.  render refs: pf amano / ghost shrimp (side-on body:
# base tone broad, belly darkening, legs and antennae thin and muted).
def florida_cave_crayfish(f, md='move'):
    W, H = 52, 18
    cr = Creature(W, H)
    outline(cr, 11, 43, top=[(0, 11), (0.12, 10), (0.4, 9.4), (0.55, 8.4), (0.62, 7.4), (0.8, 7.2), (0.92, 8.2), (1, 10)],
            bot=[(0, 13), (0.12, 13.6), (0.4, 14), (0.85, 14.2), (0.95, 13.4), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: (86, 8, 28))
    for u in (0.12, 0.22, 0.32, 0.42, 0.52):                                                        # abdomen segments
        x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-1)
    xg = at(cr, 0.62); V.mark([(xg, y) for y in range(cr.prof[xg][0], cr.prof[xg][1] - 1)], dk=-2)   # cervical groove
    V.apply(); finish(cr); cr.ol_top = cr.ol_side = 26
    st, tw = gait(f, md)
    leg, ant, claw, clawd = C(72, 10, 30), C(76, 8, 30), C(82, 10, 28), C(66, 12, 28)
    t, b = cr.prof[cr.x1]
    cr.extra.append((cr.x1 + 1, t + 1, A(C(80, 8, 28))))                                             # rostrum tip
    xe = at(cr, 0.94); cr.extra.append((xe, cr.prof[xe][0] - 1, A(C(90, 6, 30))))                    # pale eye nub
    for p in line((cr.x1, t), (W - 2, 3 + tw)) + [(W - 2, 2 + tw), (W - 3, 1 + tw)]:                 # antennae
        if 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(ant, 214)))
    for p in line((cr.x1, t + 1), (W - 3, 7 - tw)):
        if 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(ant, 200)))
    for p in line((at(cr, 0.86), b), (cr.x1 + 3, b - 1)): cr.extra.append((p[0], p[1], A(leg)))      # claw arm
    cx = cr.x1 + 4; cy = b - 2                                                                       # slender chela
    for p in [(cx, cy), (cx + 1, cy), (cx + 2, cy), (cx + 3, cy)]: cr.extra.append((p[0], p[1], A(claw)))
    for p in [(cx, cy + 1), (cx + 1, cy + 1), (cx + 2, cy + 1 + (tw if md != 'move' else 0))]: cr.extra.append((p[0], p[1], A(clawd)))
    for i, u in enumerate((0.58, 0.66, 0.74, 0.82)):                                                 # walking legs
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1, H - 3)) + line((x - 1, H - 3), (x - 1 + dx, H - 1)):
            cr.extra.append((p[0], p[1], A(leg)))
    fan = {}                                                                                         # tail fan (telson + uropods)
    for i in range(6):
        x = cr.x0 - i
        for y in range(11 - i // 2 - (1 if i > 2 else 0), 14 + i // 2 + (1 if i > 2 else 0)):
            fan[(x, y + (tw if i > 3 and md == 'move' else 0))] = 1.0
    fins = [dict(px=fan, col=(0, 0, 0))]
    fins[0]['fx'] = dict(col=C(84, 8, 28), tip=C(88, 6, 30), rays='lines', every=2, ray_dl=6, rim='none', alpha=(220, 196))
    return cr.render(fins)


# ------------------------------------------------------------------------------------------------ pantanal crab 38x20 (3 rows)
# photos (Dilocarcinus pagei; Bolivia, Pantanal): a freshwater crab seen FRONT-ON, walking sideways: a broad smooth carapace, bright
# RED to red-brown, the H-shaped grooves in the middle, eyes on short stalks on the front rim, big orange-red claws with dark finger
# tips held in front, four jointed walking legs a side, darker red.  render refs: bw amazon crab (dome lit on top, the rim and
# underside a few steps darker, legs darker than the carapace and alternating, claws ringed).
def pantanal_crab(f, md='move'):
    W, H = 38, 20
    cr = Creature(W, H); floor = H - 1; mir = lambda x: W - 1 - x
    outline(cr, 9, 28, top=[(0, 10.4), (0.1, 8.2), (0.25, 6.4), (0.5, 5.4), (0.75, 6.4), (0.9, 8.2), (1, 10.4)],
            bot=[(0, 12.4), (0.12, 13.6), (0.5, 14.2), (0.88, 13.6), (1, 12.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -2, -1), frac=0.5, tail_steps=0)
    V.fill(lambda x, y, u, v: (52, 60, 36))
    V.mark([(x, y) for (x, y) in dots(cr, 0.12, 0.88, 0.1, 0.6, 3, 2, seed=21)], dk=-1)               # fine mottle
    V.mark([(17, 8), (18, 9), (19, 9), (20, 8)], dk=-2)                                              # H-groove
    for x in (cr.x0, cr.x0 + 1): V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], dk=-1)   # rounded sides
    for x in (cr.x1, cr.x1 - 1): V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], dk=-1)
    V.apply(); finish(cr)
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    l1, d1, l2, d2 = C(44, 48, 34), C(34, 40, 32), C(40, 46, 33), C(30, 36, 30)
    knees = [(8, 7), (6, 9), (4, 11), (3, 13)]; feet = [8, 5, 2, 0]
    legs = []
    for i in range(4):
        dx = st if i % 2 == 0 else -st
        lc, dc = (l1, d1) if i % 2 else (l2, d2)
        for (x, y) in line((10, 9 + i), knees[i]): legs += [(x, y, A(lc)), (x, y + 1, A(dc))]
        dn = line(knees[i], (feet[i] + dx, floor))
        for j, (x, y) in enumerate(dn):
            legs.append((x, y, A(lc)))
            if j < len(dn) * 0.6: legs.append((x - 1, y, A(dc)))
    for (x, y, c) in legs: cr.extra += [(x, y, c), (mir(x), y, c)]
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    cl, cm, cd, tip, ring = C(66, 54, 48), C(58, 60, 42), C(46, 52, 36), C(20, 8, 40), C(30, 32, 32)
    for side in (-1, 1):
        x0 = 9 if side < 0 else mir(9) - 4; cy = 14
        pts = []
        for dx in range(5):
            for dy in range(3):
                if dx in (0, 4) and dy != 1: continue
                pts.append((x0 + dx, cy + dy, cl if dy == 0 else cm if dy == 1 else cd))
        xi = x0 + 5 if side < 0 else x0 - 1; xt = xi + (1 if side < 0 else -1)
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, cm), (xi, cy + 2, cd), (xt, cy - o, tip), (xt, cy + 2, tip)]
        pts = [(x, y - lift, c) for (x, y, c) in pts]; P_ = {(x, y) for (x, y, _) in pts}
        rg = {(x + a, y + b) for (x, y) in P_ for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))} - P_
        cr.extra += [(x, y, A(ring)) for (x, y) in rg if 0 <= y < floor] + [(x, y, A(c)) for (x, y, c) in pts]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (16, mir(16)):
        cr.extra += [(ex, 4, A(d1)), (ex, 3 - up, A(EYE_K)), (ex, 2 - up, A(EYE_W))]
    return cr.render([])


def turtle(f, md, W, H, shell_xy, head_xy, mats, legcols, head_split=0.42, spots_head=False, barb_col=None, eye_ring=None,
           seams=(), streaks=(), neck_c=None, front=((-1, 3), (0, 4), (2, 4), (2, 6)), hind=((-1, 4), (1, 5), (2, 4), (1, 5)),
           toes=False, legs_at=(0.72, 0.2)):
    """side-on turtle from TWO silhouettes composited (creature_handdraw.md: shell and head are separate creatures): the head + neck
    first, out from under the front of the shell, then the shell laid over it so the neck notch stays.  Khoi 25 Nov: a continuous
    dome (no box), a broad head with a short / blunt snout, THICK legs with a foot and claws (no 1-2 px stick legs), clear pixel
    clusters; each species keeps its own head / shell / leg proportions (silhouette tells them apart).
    head_split: share of the head silhouette (from the shell side) that is neck; the rest is head (jaw colour only there)."""
    st, tw = gait(f, md)
    if md != 'move': st = [0, 0, 1, 0][f]                        # idle: the front foot paddles, the barbels twitch
    shell_c, plast_c, skin_c, jaw_c = mats
    hd = Creature(W, H); outline(hd, *head_xy)
    VH = Vol(hd, top=(-1,), belly=(-2, -1), frac=0.4, tail_steps=0)

    def hmat(x, y, u, v):
        if jaw_c and u > head_split and v > 0.62: return jaw_c                                     # jaw + throat, head only
        if neck_c and u <= head_split: return neck_c                                               # the neck a shade apart
        return skin_c
    VH.fill(hmat)
    if jaw_c:                                                                                       # a dark line parts the jaw
        VH.mark([(x, ypos(hd, x, 0.56)) for x in range(at(hd, head_split + 0.06), hd.x1)], dk=-2)
        xn = at(hd, head_split); VH.mark([(xn, y) for y in range(hd.prof[xn][0] + 1, hd.prof[xn][1])], dk=-1)   # neck fold
    if spots_head: VH.mark(dots(hd, head_split, 0.95, 0.05, 0.55, 3, 2, shape=((0, 0), (1, 0)), seed=31), dk=-3)
    VH.apply(); finish(hd)
    xe = at(hd, 0.78); hd.eye = (xe, hd.prof[xe][0] + 2, eye_ring)
    if barb_col:                                                                                    # two chin barbels, 2 px each
        yb = hd.prof[hd.x1 - 2][1]; bt = 1 if (md != 'move' and f == 1) else 0
        for xb in (hd.x1 - 1, hd.x1 - 4):                         # two tiny chin barbels slanting back (vertical ones read as teeth)
            hd.extra += [(xb, yb + 1, A(barb_col, 240)), (xb - 1 + bt, yb + 2, A(barb_col, 220))]
    im = hd.render([])
    sh = Creature(W, H); outline(sh, *shell_xy)
    V = Vol(sh, top=(-1,), belly=(-2, -1), frac=0.36, tail_steps=0)
    V.fill(lambda x, y, u, v: plast_c if v > 0.86 else shell_c)
    V.mark([(x, ypos(sh, x, 0.74)) for x in range(at(sh, 0.06), at(sh, 0.95))], dk=-2)              # marginal seam, follows the dome
    for u in seams:
        x = at(sh, u); V.mark([(x, y) for y in range(sh.prof[x][0] + 1, ypos(sh, x, 0.74))], dk=-2)
    for u, v in streaks:
        x = at(sh, u); y = ypos(sh, x, v); V.mark([(x, y), (x + 1, y), (x + 1, y + 1)], dk=-3)
    V.apply(); finish(sh)
    lg, lm, ld, cl = legcols
    by = max(b for t, b in sh.prof.values())
    assert by >= H - 5, 'shell rim must sit right above the limb rows'
    rows = list(range(by + 1, H))

    # limb clusters (Khoi 25 Nov: thigh, bent joint, shank, foot with toes and claws, attached under the shell): offsets (dx, row)
    # for a limb pointing forward (+1); the hind limb is mirrored and heavier.  0 = core (light), 1 = side (mid), 2 = dark
    # (joint / sole), 3 = claw.  rows: 0 under the shell rim .. 3 the floor
    FRONT = {(-2, 0): 1, (-1, 0): 0, (0, 0): 0, (1, 0): 0, (2, 0): 1,                 # upper arm, flaring into the body
             (0, 1): 1, (1, 1): 0, (2, 1): 0, (3, 1): 2,                              # elbow bent forward
             (1, 2): 1, (2, 2): 0, (3, 2): 2,                                         # forearm
             (0, 3): 2, (1, 3): 2, (2, 3): 2, (3, 3): 2, (4, 3): 2, (5, 3): 2,        # foot reaching forward
             (6, 3): 3, (5, 2): 3}                                                    # claws: toe tips spread
    HIND = {(-2, 0): 1, (-1, 0): 0, (0, 0): 0, (1, 0): 0, (2, 0): 0, (3, 0): 1,      # thigh, heavier
            (0, 1): 1, (1, 1): 0, (2, 1): 0, (3, 1): 0, (4, 1): 2,                   # knee bent back
            (2, 2): 1, (3, 2): 0, (4, 2): 2,                                         # shank
            (1, 3): 2, (2, 3): 2, (3, 3): 2, (4, 3): 2, (5, 3): 2, (6, 3): 2,        # foot reaching back
            (7, 3): 3, (6, 2): 3}

    def leg(x, d, s_, pattern, wide=0):
        y0 = H - 4
        for (dx, r), k in pattern.items():
            if wide and r == 3 and k == 2: pass
            sx = s_ if r == 3 else (s_ // 2 if r == 2 else 0)
            xx = x + d * dx + sx; y = y0 + r
            sh.extra.append((xx, y, A((lg, lm, ld, cl)[k])))
        if wide:                                                                      # broad webbed foot: one more toe
            sh.extra += [(x + d * 7 + s_, y0 + 3, A(ld)), (x + d * 8 + s_, y0 + 3, A(cl)), (x + d * 4 + s_, y0 + 2, A(cl))]
    hs = st if md == 'move' else 0
    leg(at(sh, legs_at[0]), 1, st, FRONT, toes); leg(at(sh, legs_at[1]), -1, -hs, HIND, toes)                                            # front leg forward, hind back
    sh.extra += [(sh.x0 - 1, by - 1, A(lm)), (sh.x0 - 2, by, A(ld))]                                # short tail
    im.alpha_composite(sh.render([]))
    return im


def pixmap(rows, x0, y0, pal, shift=None):
    """hand-placed pixel clusters: rows of characters, '.' = empty; shift(row_index) -> dx for animated rows"""
    out = []
    for r, line_ in enumerate(rows):
        dx = shift(r) if shift else 0
        for c, ch in enumerate(line_):
            if ch != '.': out.append((x0 + c + dx, y0 + r, pal[ch]))
    return out


def turtle_shell(W, H, xy, mats, seams=(), streaks=(), plastron_band=False):
    """carapace: a traced dome (shapes.outline) shaded by volume.py; seams follow the curve (tilted toward the nearer end)"""
    shell_c, plast_c = mats
    sh = Creature(W, H); outline(sh, *xy)
    V = Vol(sh, top=(-1,), belly=(-2, -1), frac=0.36, tail_steps=0)
    V.fill(lambda x, y, u, v: plast_c if (v > 0.86 and 0.1 < u < 0.9) else shell_c)                  # plastron only under the bridge
    V.mark([(x, ypos(sh, x, 0.74)) for x in range(at(sh, 0.06), at(sh, 0.95))], dk=-2)               # marginal seam
    for u, tilt in seams:
        x0 = at(sh, u); t = sh.prof[x0][0]; yb = ypos(sh, x0, 0.74)
        V.mark([(x0 + int(round(tilt * (y - t) / max(1, yb - t))), y) for y in range(t + 1, yb)], dk=-2)
    for u, v in streaks:
        x = at(sh, u); y = ypos(sh, x, v); V.mark([(x, y), (x + 1, y), (x + 1, y + 1)], dk=-3)
    if plastron_band:                                                                                # yellow bridge: thicker mid-way
        V.mark([(x, sh.prof[x][1] - 1) for x in range(at(sh, 0.3), at(sh, 0.7))], fixed=C(58, 28, 84))   # bridge between the legs (duller than the jaw)
    V.apply(); finish(sh)
    return sh


# ------------------------------------------------------------------------------------------------ loggerhead musk turtle 36x16
# photos (Sternotherus minor; Florida springs, in hand, underwater): a small turtle with a HIGH domed, keeled carapace, brown-orange
# with dark streaks radiating on the scutes, a small yellowish plastron; an OVERSIZED head (loggerhead) on a short neck,
# pinkish-grey with dark spots, two tiny flesh-coloured chin barbels; webbed feet with toes and claws, a short tail.
# Khoi 25 Nov (5 passes): the shell is an outline() dome; the head, neck and the four limbs are HAND-PLACED pixel clusters
# (skull rising from the short neck, jaw, barbels right under it; limbs = upper limb / bent joint / lower limb / webbed foot,
# front reaching forward, hind back), drawn under the shell so they come out from beneath it.
MUSK = {'K': C(40, 10, 40), 'D': C(50, 10, 40), 'M': C(58, 10, 40), 'L': C(66, 10, 40), 'S': C(44, 12, 40),
        'J': C(70, 12, 40), 'E': EYE_W, 'B': EYE_K, 'R': C(76, 24, 40), 'C': C(26, 8, 40)}
# head x27-35 y6-13 (size unchanged): a broad skull with a flattened top sloping to a short, blunt, slightly tapered snout (2 px
# tip), a dark mouth line, a pale lower jaw angled back into the throat, the short neck under the shell rim, two barbels
MUSK_HEAD = ["....KKK..",
             "...KMLLK.",
             "..KMSELLK",
             ".KMLLBLLK",
             "KMMSLLDDK",
             "MMDJJJJK.",
             "DDDMMMK..",
             "....R.R.."]
# Khoi 25 Nov: the head looked loose - a 3 px neck now runs from under the shell into the back of the skull (no outline between)
MUSK_HEAD_N = ["..." + MUSK_HEAD[0], "..." + MUSK_HEAD[1], "..." + MUSK_HEAD[2], "KKKKKMLLBLLK", "MMMMMMSLLDDK", "MMMMMDJJJJK.",
               "DDDDDDMMMK..", "..." + MUSK_HEAD[7]]
# head size kept; the back of the skull steps down one pixel per column into the neck (x27 y10 .. x31 y6), so the neck joins it
# without a corner (review 25 Nov).  limbs: a visible bend - the front ELBOW steps one pixel back, the forearm comes forward
# again and the foot points forward; the hind KNEE steps forward, the shank goes back and the foot points back; toes = skin
# pixels between dark claws
# limbs (review 25 Nov: joints in the contour, feet with a direction, no square gaps): the near-side legs only (far legs hidden
# behind them, as a side view allows).  FRONT: upper arm straight down from the plastron, the elbow (dark crease) where the line
# turns, the forearm angled FORWARD, the foot forward with splayed toes.  HIND: a heavier thigh, the knee where the line turns,
# the shank angled BACK, the foot back with splayed toes.  Dark skin fillets join the thigh / arm to the belly, so the space
# under the shell is an arch, not a box.
MUSK_FRONT = ["..MLM", ".DMLMK", "..DMLK", "..KDMK", "..KDMCMC"]        # Khoi 25 Nov: near-upright (2 px slant) and slimmer
MUSK_HIND = ["....MLLM", "...KMLLMD", "...KMLMDK", "...KMMDK", "..CMCDK"]


# Khoi 25 Nov (turtles, 2nd pass): the head looked like a ball on a thin stick and the legs too big.  Now the shell sits LOWER
# (2 px) so only the shank and foot of each leg show under it (short, slim, darker skin), and the head is a wedge on a NECK AS DEEP
# AS THE HEAD'S LOWER PART that comes straight out from under the front of the shell at mid-height.
FRONT_S = [".MLLM.", "..DMLMK", "..KDMCMC"]                       # thigh under the shell rim, shank, foot forward with claws
HIND_S = ["MLLLM.", "KMLMD.", "CMCDK."]                           # heavier, foot back
LOGGER_HEAD = [".......KKK..",           # Khoi 26 Nov: the head scaled down (5 rows, 7 wide) to match the shell
               ".....KKMLLK.",
               "KKKKKMSLELLK",
               "MMMMMMLLBLLK",
               "DDDDDDJJJJK.",
               "......R.R..."]
TOAD_HEAD_S = [".......KKK...",
               "KKKKKKMLEKKK.",
               "NNNNNMMLBLLLK",
               "NNNNDKYYYYYyK",
               "DDDDDDDyyyK.."]


def down(pts, d):
    return [(u, y + d) for u, y in pts]


def crawl_turtle(f, md, W, H, pal, head, head_xy, front_xy, hind_xy, tail, shell):
    """the cs turtles, 2nd pass: head + neck, two short near legs and the tail as hand-placed clusters under a lower shell"""
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    fs = st if md == 'move' else [0, 0, 1, 0][f]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    parts = pixmap(head, head_xy[0], head_xy[1], pal)
    parts += pixmap(FRONT_S, front_xy[0], front_xy[1], pal, shift=lambda r: fs if r >= 2 else 0)
    parts += pixmap(HIND_S, hind_xy[0], hind_xy[1], pal, shift=lambda r: -st if r >= 2 else 0)
    parts += [(x, y, pal[c]) for x, y, c in tail]
    for x, y, c in parts:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    im.alpha_composite(shell().render([]))
    return im


def loggerhead_musk_turtle(f, md='move'):
    W, H = 36, 16
    return crawl_turtle(f, md, W, H, MUSK, LOGGER_HEAD, (23, 8), (19, 13), (5, 13), [(4, 12, 'M'), (3, 13, 'D')],
                        lambda: turtle_shell(W, H, (5, 27, down([(0, 10.2), (0.1, 7.4), (0.25, 4.6), (0.45, 2.4), (0.6, 2.2),
                                                                (0.74, 3.2), (0.86, 5), (0.95, 7.4), (1, 9.4)], 2),
                                                     down([(0, 10), (0.12, 10.5), (0.28, 11), (0.45, 11.5), (0.6, 11.5), (0.76, 11),
                                                           (0.9, 10.5), (1, 10)], 2)),
                                             ((58, 34, 62), (70, 34, 82)), seams=((0.36, 0), (0.6, 0)),
                                             streaks=((0.22, 0.42), (0.36, 0.24), (0.54, 0.3), (0.72, 0.4), (0.46, 0.55))))


# ------------------------------------------------------------------------------------------------ toad headed turtle 42x14
# photos (Mesoclemmys spp., side-necked; Bonito, field): a LOW flat oval carapace, dark olive-brown, the scute seams curving with
# the shell; a BROAD, FLAT toad-like head with a blunt snout and the eyes on top, grey-olive; a yellow lower jaw curving under the
# head, apart from the neck; a yellow plastron bridge under the shell; thick legs with wide webbed feet, toes and claws.
# Head, neck and limbs hand-placed as for the musk turtle.
TOAD = {'K': C(34, 12, 110), 'D': C(44, 12, 110), 'M': C(52, 12, 110), 'L': C(60, 12, 110), 'N': C(48, 12, 110),
        'Y': C(76, 36, 92), 'y': C(66, 36, 88), 'E': EYE_W, 'B': EYE_K, 'R': C(74, 30, 90), 'C': C(24, 8, 100)}
# head x27-40 y5-11 (size unchanged): a broad flat head whose top rises gently from the neck, runs nearly flat over the eyes and
# drops to a blunt 3 px snout; a dark mouth line from under the eye; the yellow lower jaw thick at the chin, tapering back to the
# jaw angle with a curved underside; a throat notch where the neck meets it; two small chin barbels
TOAD_HEAD = ["......KKK.....",
             "....KKMLEKK...",
             "KKKKMLLLBLLKK.",
             "NNNNMMMMDDDDMK",
             "NNNDKYYYYYYYyK",
             "DDD..yYYYyK...",
             ".....yyK......"]
# head size kept: the top is a stepped curve - 2 px steps up from the neck, only 3 px flat over the eye, 2 px steps down to a
# blunt snout (eye moved 1 px back under the crown); the yellow lower jaw is ONE wedge, three rows deep at the jaw angle, two in
# the middle, one toward the snout; a throat notch between neck and jaw; no loose yellow pixels
TOAD_FRONT = ["..MLM", ".DMLLMK", "..DMLMK", "..KDMLK", "..KDMCMC"]
TOAD_HIND = ["....MLLM", "...KMLLMDD", "...KMLMDK", "...KMMDK", "..CMCDK"]
TOAD_HEAD_N = [".." + TOAD_HEAD[0], ".." + TOAD_HEAD[1], "KK" + TOAD_HEAD[2], "NN" + TOAD_HEAD[3], "NN" + TOAD_HEAD[4],
               "DDDDDDDyYYYyK...", "....DDDyyK......"]          # the neck as deep as the jaw, no gap under it


def toad_headed_turtle(f, md='move'):
    W, H = 42, 14
    head = TOAD_HEAD_S
    return crawl_turtle(f, md, W, H, TOAD, head, (27, 7), (19, 11), (5, 11), [(3, 10, 'M'), (2, 11, 'D')],
                        lambda: turtle_shell(W, H, (4, 28, down([(0, 8.2), (0.12, 6.4), (0.3, 4.6), (0.5, 3.6), (0.66, 3.4), (0.8, 4),
                                                                (0.92, 5.4), (1, 7.4)], 2),
                                                     down([(0, 8.6), (0.2, 9.2), (0.5, 9.4), (0.85, 9.2), (1, 8.4)], 2)),
                                             ((46, 16, 95), (46, 16, 95)), seams=((0.27, -1.5), (0.5, 0), (0.77, 1.5)),
                                             plastron_band=True))


# ------------------------------------------------------------------------------------------------ rasp elimia 30x16
# photos (Elimia floridensis; Florida spring runs): a tall turreted shell, apex up and back, sculptured with AXIAL RIBS ("rasp") and
# a fine spiral cord, olive-brown; a dark aperture, a tear-drop operculum on the rear foot, a pale grey foot, slender tentacles with
# basal eyes.  render refs: pf / bw / ac snails (shell lit top-left, darkest lower-right, outline a darker shade of the shell, the
# foot pale with a darker sole).
def rasp_elimia(f, md='move'):
    W, H = 30, 16
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    fr = [C(82, 6, 80), C(76, 6, 78), C(68, 6, 76), C(56, 6, 72)]                     # foot ramp: top .. sole .. edge
    sole = {}
    for x in range(6, 25 + creep):
        for y in (13, 14, 15):
            if (x == 6 and y == 13) or (x == 24 + creep and y == 13): continue
            sole[(x, y)] = fr[0] if y == 13 else fr[1] if y == 14 else fr[2]
    for (x, y) in [(18, 12), (19, 12), (20, 12), (21, 12), (22, 12), (23, 12), (20, 11), (21, 11), (22, 11), (23, 11), (24, 11), (24, 12)]:
        sole[(x + creep, y)] = fr[0] if y == 11 else fr[1]
    for (x, y), c in sole.items():
        edge = any((x + a, y + b) not in sole for a, b in ((1, 0), (-1, 0), (0, -1)))
        px[x, y] = A(fr[3] if (edge and y < 15) else c)
    px[24 + creep, 11] = A(EYE_K)
    for p in line((25 + creep, 11), (29, 7 + tw)) + line((24 + creep, 10), (26, 6 - tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(fr[2], 230)
    # shell: a cone from the apex (up-left) to the base on the foot; value from the light (top-left) side to the dark side in
    # even steps (refs), whorl sutures and axial ribs as one and two steps darker, the outline a darker shade of the shell
    ax, ay, bx, by = 2.5, 1.5, 15.0, 9.5
    L = math.hypot(bx - ax, by - ay); ux, uy = (bx - ax) / L, (by - ay) / L
    Ls = [70, 63, 56, 49, 42]
    shellp = {}
    for y in range(H):
        for x in range(W):
            t = ((x + 0.5 - ax) * ux + (y + 0.5 - ay) * uy) / L
            d = (x + 0.5 - ax) * (-uy) + (y + 0.5 - ay) * ux
            if not (0 <= t <= 1.12) or y > 13: continue
            r = 0.7 + 4.3 * min(t, 1.0) - (2.2 * (t - 1.0) / 0.12 if t > 1.0 else 0)
            if abs(d) <= r:
                k = int(min(4, max(0, (d / max(r, 0.5) + 1) / 2 * 4.6)))
                if (t * L) % 3.0 < 0.8: k = min(4, k + 2)                                   # sutures
                elif int(t * L * 2 + d) % 3 == 0: k = min(4, k + 1)                         # axial ribs
                shellp[(x, y)] = k
    for (x, y), k in shellp.items():
        edge = any((x + a, y + b) not in shellp for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        Lk = Ls[k] - (14 if edge else 0)
        px[x, y] = A(C(max(20, Lk), 24 - 2 * k, 82 - 3 * k))
    for (x, y) in [(16, 12), (17, 12), (17, 11)]: px[x, y] = A(C(20, 8, 70))                # aperture lip
    for (x, y) in [(8, 13), (9, 13), (9, 12)]: px[x, y] = A(C(40, 26, 62))                   # operculum
    return im


NEW_SPECIES = ()
SPECIES = {
    'cs_florida_cave_crayfish_move_52x18_4f.png': (florida_cave_crayfish, 52, 18, 2),
    'cs_pantanal_crab_move_38x20_4f.png': (pantanal_crab, 38, 20, 3),
    'cs_loggerhead_musk_turtle_move_36x16_4f.png': (loggerhead_musk_turtle, 36, 16, 2),
    'cs_toad_headed_turtle_move_42x14_4f.png': (toad_headed_turtle, 42, 14, 2),
    'cs_rasp_elimia_move_30x16_4f.png': (rasp_elimia, 30, 16, 2),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
