"""Remake v3, coral reef batch 7 (crustaceans + molluscs, crawl gait - move sheets: row 0 move, row 1 idle; the crab + row 2 wave):
skunk cleaner shrimp, harlequin shrimp, peacock mantis shrimp, boxer crab, Anna's chromodoris, flamboyant cuttlefish.
On the house floor-invertebrate builds: bb7 prawn() (outline() body on Vol, segment lines, walking legs on gait(), beating
swimmerets, the tail fan) for the three shrimps, each with its own parts and colours; ms7 crab() front-on (Khoi's crab layout,
claws lift in the wave row) for the boxer crab and its anemone pom-poms; outline() + Vol bodies for the sea slug and the cuttlefish.
The coral reef rules: the body never moves - only legs, claws, antennae, gills, fins and arm tips; frame 2 = frame 0 for every
part added here.  Photos: Wikimedia Commons (27 Nov 2026), refs in Claude outputs/pipeline_study/refs_ce7.  No mouths (rule G).
usage: python remake_v3_ce7.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw
from volume import *
from volume import dots
from pfdraw import Creature, EYE_K, EYE_W, darken_lab, mix
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_cs8 import gait
from remake_v3_bb7 import prawn
from remake_v3_ms7 import crab, ring_claw
from remake_v3_cw6 import _floor
from remake_v3_ms5 import ripple
from remake_v3_fs2 import fx
from remake_v3_ce4 import clear_eye

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)
SW = [0, 1, 0, -1]                                                                                   # A-B-A-C sway for added parts


def _ellipse(cx, cy, rx, ry):
    return {(x, y) for x in range(int(cx - rx) - 1, int(cx + rx) + 2) for y in range(int(cy - ry) - 1, int(cy + ry) + 2)
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1.0}


# ------------------------------------------------------------------------------------------------ skunk cleaner shrimp 38x16
# skunk_03 / _04 / _07: a slim translucent CREAM-YELLOW shrimp, a broad RED band along the whole back from the rostrum to the tail
# fan, a WHITE stripe running down the middle of the red; the tail fan red with white spots; very LONG WHITE ANTENNAE - one pair
# swept up and back, one forward; thin pale legs.
def skunk_cleaner_shrimp(f, md='move'):
    W, H, x0, x1 = 38, 16, 6, 27
    im = prawn(f, md, W, H, x0, x1, top=[(0, 9.6), (0.2, 7.4), (0.45, 6), (0.7, 5.8), (0.9, 6.2), (1, 7.4)],
               bot=[(0, 11.4), (0.25, 12.2), (0.6, 11.8), (0.9, 11.2), (1, 10.2)],
               body_c=(86, 26, 92), leg=C(86, 22, 92), ant=C(95, 2, 90), rostrum=[(1, 0), (2, 0), (3, -1)],
               ant_back=True, seg=(0.14, 0.28, 0.42))
    red, red_d, wh = C(48, 62, 32), C(32, 46, 30), C(95, 3, 80)
    px = im.load()
    for x in range(0, x1 + 4):                                                                       # the red band, white down the middle
        col = [y for y in range(4, H) if px[x, y][3] >= 204]
        if not col: continue
        t, b = min(col), max(col)
        if x < x0:                                                                                   # the tail fan: red, white spots
            for y in col: px[x, y] = A(wh if (y == (t + b) // 2 and x % 2) else red, px[x, y][3])
            continue
        px[x, t] = A(red_d)
        for k, c in ((1, red), (2, wh), (3, red)):
            if t + k < b - 1 or (x > x1 and t + k <= b): px[x, t + k] = A(c)
    xe = x1 - 1; te = min(y for y in range(4, H) if px[xe, y][3] >= 204)                            # Khoi: the eye must read
    clear_eye(im, xe, te + 2, C(94, 3, 80))
    return im


# ------------------------------------------------------------------------------------------------ harlequin shrimp 34x18
# harlequin_04 / _06 / _07: a stocky little shrimp, CREAM-WHITE with big round MAGENTA-PURPLE SPOTS edged with blue; HUGE FLAT
# PETAL-LIKE CLAWS held up in front of the head, spotted the same; flat LEAF-SHAPED antennae (brown-spotted petals) standing up from
# the head; thin legs BANDED blue and white.  Claws and petals sway; the body never moves.
def harlequin_shrimp(f, md='move'):
    W, H, x0, x1 = 34, 18, 5, 21
    sw = SW[f] if md != 'move' else 0
    cream, spot, spot_e, ol = C(92, 8, 70), C(56, 52, 340), C(40, 42, 290), C(58, 20, 340)
    def extra(cr, st, tw):
        for (u, v) in ((0.18, 0.45), (0.42, 0.35), (0.66, 0.4), (0.3, 0.78), (0.56, 0.78), (0.86, 0.55)):   # the spots
            x = at(cr, u); y = ypos(cr, x, v)
            for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
                if (x + dx, y + dy) in cr.body: cr.extra.append((x + dx, y + dy, A(spot)))
            if (x - 1, y + 1) in cr.body: cr.extra.append((x - 1, y + 1, A(spot_e)))
        t, b = cr.prof[cr.x1]
        for k, dx in enumerate((-1, 1)):                                                             # the petal antennae
            xa = cr.x1 - 2 + dx * 1 + k
            leaf = [(xa, t - 1), (xa, t - 2), (xa - 1, t - 3), (xa, t - 3), (xa - 1, t - 4), (xa, t - 4), (xa - 1 + sw * k, t - 5)]
            for i, (x, y) in enumerate(leaf): cr.extra.append((x, y, A(C(62, 34, 50) if i in (3, 5) else C(84, 16, 70))))
        cx, cy = cr.x1 + 4.5, t - 3.5 + (sw if md == 'idle' else 0)                                 # the big flat claw: a petal held
        for p in line((at(cr, 0.88), b - 1), (int(cx) - 2, int(cy) + 2)):                            # up and forward on its arm
            cr.extra += [(p[0], p[1], A(cream)), (p[0], p[1] + 1, A(C(80, 10, 60)))]
        ca, sa = math.cos(math.radians(-50)), math.sin(math.radians(-50))
        cl = {(x, y) for x in range(W) for y in range(H)
              if (((x - cx) * ca + (y - cy) * sa) / 3.8) ** 2 + ((-(x - cx) * sa + (y - cy) * ca) / 2.1) ** 2 <= 1.0}
        ring = {(x + i, y + j) for (x, y) in cl for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))} - cl
        cr.extra += [(x, y, A(ol)) for (x, y) in ring if 0 <= y < H and 0 <= x < W]
        spots = {(int(cx) - 1, int(cy) + 1), (int(cx), int(cy) + 1), (int(cx) + 1, int(cy) - 2), (int(cx) + 2, int(cy) - 2)}
        for (x, y) in cl:
            cr.extra.append((x, y, A(spot if (x, y) in spots else (spot_e if (x - 1, y) in spots and (x, y + 1) in cl and False else cream))))
    im = prawn(f, md, W, H, x0, x1, top=[(0, 10.6), (0.2, 8.4), (0.45, 6.8), (0.7, 7.2), (1, 9)],
               bot=[(0, 12.6), (0.4, 13.6), (0.9, 13.2), (1, 12.2)],
               body_c=(92, 8, 70), leg=C(90, 4, 250), ant=C(92, 8, 70), rostrum=[(1, 0)], seg=(0.15, 0.3, 0.45),
               legs_u=(0.5, 0.64, 0.78), fan_n=4, extra=extra)
    px = im.load()
    for x in range(W):
        for y in range(H):
            r, g, b_, a = px[x, y]
            if a in (180, 200) and x > x1 and y < 10: px[x, y] = (0, 0, 0, 0)                     # no whip antennae
            elif a == 230: px[x, y] = A(C(36, 40, 285) if y % 2 else C(94, 3, 250))                   # banded legs
    K = tuple(int(v) for v in EYE_K[:3])                                                             # Khoi: the eye must read - the
    pts = sorted((x, y) for x in range(x1 - 4, x1 + 3) for y in range(H) if px[x, y][:3] == K and px[x, y][3])  # prawn eye, as a
    if pts:                                                                                          # clear house eye
        (xk, yk) = pts[0]
        for q in pts[1:]: px[q] = A(cream)
        clear_eye(im, xk, yk, C(40, 42, 290))
    return im


# ------------------------------------------------------------------------------------------------ peacock mantis shrimp 42x18
# mantis_01 / _03 / _10: a long SEGMENTED body lying low behind, the front half RAISED (head up, a sphinx pose); the abdomen OLIVE-
# GREEN in bands with dark joints, a BLUE / RED edge under every segment (the paddle legs); the head plates dark with WHITE LEOPARD
# SPOTS; the two big EYES on teal stalks on top (round, with a dark band across); the folded RED-ORANGE CLUB under the head; orange
# antennal scales; short red legs; the tail fan blue, red and orange.  The club, eyes and antennae twitch; the body never moves.
def peacock_mantis_shrimp(f, md='move'):
    W, H = 42, 18
    cr = Creature(W, H)
    outline(cr, 6, 33, top=[(0, 11.4), (0.2, 10.2), (0.45, 9.4), (0.62, 8.8), (0.76, 7.4), (0.88, 5.8), (1, 5.2)],
            bot=[(0, 13.6), (0.2, 14.4), (0.5, 14.6), (0.7, 14.4), (0.84, 13.4), (0.95, 11.8), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)                           # Khoi 27 Nov: house volume
    xh = at(cr, 0.7)
    def mat(x, y, u, v):
        if x >= xh: return (40, 26, 120)                                                             # the dark head plates
        k = (x - cr.x0) // 3
        if v > 0.68: return (50, 38, 262) if k % 2 else (46, 46, 28)                                 # blue / red under each segment
        return (64, 44, 136) if k % 2 else (52, 38, 148)                                             # olive-green bands
    V.fill(mat)
    V.mark([(x, y) for x in range(cr.x0 + 3, xh, 3) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)  # segment joints
    V.mark([p for p in dots(cr, 0.72, 0.98, 0.15, 0.85, 2, 2, jit=1, seed=377)], fixed=C(86, 6, 90))  # leopard spots
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    sw = SW[f] if md == 'idle' else 0
    put = lambda x, y, c, a=255: cr.extra.append((x, y, A(c, a))) if 0 <= x < W and 0 <= y < H else None
    xe = at(cr, 0.95); te = cr.prof[xe][0]                                                          # eyes on stalks, the far one behind
    stalk, eye, eye_far, band = C(58, 34, 205), C(80, 20, 345), C(64, 22, 345), C(34, 18, 320)
    for dx, col in ((-3, eye_far), (0, eye)):
        x = xe + dx; up = 1 if (sw < 0 and dx == 0) else 0
        put(x, te - 1, stalk); put(x + 1, te - 1, stalk)
        for ex in (0, 1):                                                                            # round eye, a dark band across
            put(x + ex, te - 2 - up, col); put(x + ex, te - 3 - up, band); put(x + ex, te - 4 - up, col)
    t1, b1 = cr.prof[cr.x1]
    org = C(66, 64, 52)
    put(cr.x1 + 1, t1 + 1, org); put(cr.x1 + 2, t1, org); put(cr.x1 + 2, t1 + 1, C(56, 60, 46))          # antennal scales
    for p in line((cr.x1 + 1, t1), (W - 2, 1 + abs(sw))): put(p[0], p[1], C(64, 50, 50), 190)          # antennae
    for p in line((cr.x1, t1 + 1), (W - 1, t1 - 1 - sw)): put(p[0], p[1], C(64, 50, 50), 170)
    xc = cr.x1 - 3; yc = cr.prof[xc][1]                                                             # the folded raptorial club
    red, red_d, clubc = C(48, 62, 30), C(36, 52, 28), C(64, 66, 45)
    arm = [(xc, yc + 1), (xc + 1, yc + 1), (xc + 2, yc + 1), (xc + 3, yc)]
    for (x, y) in arm: put(x, y, red); put(x, y + 1, red_d)
    k = 1 if sw > 0 else 0
    for (x, y, c) in ((xc + 4, yc - k, clubc), (xc + 5, yc - k, clubc), (xc + 4, yc + 1 - k, red), (xc + 5, yc + 1 - k, C(92, 4, 80))):
        put(x, y, c)
    for i, u in enumerate((0.6, 0.66, 0.72)):                                                       # short red walking legs
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1 + dx, H - 1)): put(p[0], p[1], red, 235)
    for i, u in enumerate((0.15, 0.3, 0.45)):                                                       # paddle legs beating
        x = at(cr, u); kk = (SW[f] + i) % 2 if md == 'move' else 0
        put(x - kk, cr.prof[x][1] + 1, C(48, 44, 262), 220)
    t0, b0 = cr.prof[cr.x0]; ym = (t0 + b0) // 2                                                   # the tail fan: blue / orange / red
    fc = dict(b=C(48, 46, 262), o=C(66, 62, 55), r=C(44, 58, 28))
    fl = 1 if (md == 'move' and f == 1) else (-1 if (md == 'move' and f == 3) else 0)
    for i in range(1, 5):
        h = 1 + i // 2
        for dy in range(-h, h + 1):
            c = 'b' if dy < 0 else ('o' if dy == 0 else 'r')
            put(cr.x0 - i, ym + dy + (fl if i > 2 else 0), fc[c], 240 if i < 4 else 215)
    return cr.render([])


# ------------------------------------------------------------------------------------------------ boxer crab 34x14 (front-on)
# boxer_02 / _07 / _10: a small crab, the carapace a MOSAIC of ORANGE-PINK cells outlined in dark brown and cream; long legs BANDED
# pink-cream and dark purple; in each small claw it holds a WHITE SEA ANEMONE like a pom-pom.  Front-on (Khoi's crab layout): move -
# legs step in pairs; idle - eyes blink up; wave - the pom-poms lift and shake (the boxing / cheerleading display).
def boxer_crab(f, md='move'):
    W, H = 34, 14
    pom, pom_c, tent = C(95, 4, 250), C(86, 18, 350), C(92, 6, 300)
    def claw(side, lift, md, f, mir):
        x0 = 9 if side < 0 else mir(9) - 1; cy = 9 - lift
        pts = [(x0 + dx, cy + dy, C(74, 26, 40) if dy == 0 else C(62, 30, 38)) for dx in range(2) for dy in range(2)]
        out = ring_claw(pts, C(34, 30, 35))
        px_ = x0 - 2 if side < 0 else x0 + 3; py = cy + 2                                          # the anemone pom-pom: a white
        for dx in range(-1, 2):                                                                      # disc, a pink mouth-disc centre,
            for dy in range(-1, 2):                                                                  # tentacles fringing it
                out.append((px_ + dx, py + dy, A(pom_c if (dx, dy) == (0, 0) else pom)))
        ring8 = ((-2, -1), (-2, 1), (-1, -2), (1, -2), (2, -1), (2, 1), (-1, 2), (1, 2), (0, -2), (-2, 0), (2, 0), (0, 2))
        ph = (f % 2) if md == 'wave' else 0
        for k, (dx, dy) in enumerate(ring8):
            if (k + ph) % 2 == 0 or k >= 8: out.append((px_ + dx, py + dy, A(tent, 230)))
        return out
    legc = (C(78, 18, 30), C(58, 22, 20), C(76, 18, 30), C(56, 22, 20))
    top = [(0, 8), (0.1, 6), (0.3, 4.8), (0.5, 4.4), (0.7, 4.8), (0.9, 6), (1, 8)]
    bot = [(0, 9.4), (0.15, 10.2), (0.5, 10.6), (0.85, 10.2), (1, 9.4)]
    im = crab(f, md, W, H, 11, 22, top=top, bot=bot, fillc=(64, 50, 48), mottle=0, legc=legc,
              knees=[(8, 4), (6, 6), (4, 8), (3, 10)], feet=[7, 5, 3, 2], root_y=6, legw=0.5, claw=claw, eyes=(15, 3))
    px = im.load()
    band = C(36, 30, 330)
    for x in range(W):                                                                               # banded legs
        for y in range(H):
            c = px[x, y]
            if c[3] == 255 and c[:3] in [tuple(int(v) for v in l) for l in legc] and (x + y) % 3 == 0: px[x, y] = A(band)
    ref = Creature(W, H); outline(ref, 11, 22, top=top, bot=bot)                                     # the mosaic: a diamond net of
    cx = (11 + 22) / 2.0                                                                             # dark lines, cream between
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    for x in range(12, 22):
        t, b = ref.prof[x]
        for y in range(t + 1, b):
            if not px[x, y][3] or (md == 'wave' and y >= 9 - lift - 1 and abs(x - cx) > 3): continue
            d = abs(x - cx) + 0.5
            if (int(d) + y) % 3 == 0 or (int(d) - y) % 3 == 0: px[x, y] = A(C(34, 34, 35))
            elif (int(d) + y) % 3 == 1 and x % 2: px[x, y] = A(C(84, 18, 70))
    return im


# ------------------------------------------------------------------------------------------------ Anna's chromodoris 34x12
# chromodoris_02 / _07 / _10: a smooth SEA SLUG, side on: the mantle BLUE-VIOLET, edged all round by a WHITE then GOLDEN-YELLOW
# margin, a BLACK line running inside the margin; ORANGE RHINOPHORES (two club-tipped horns) at the front, an ORANGE GILL PLUME (a
# little tuft) at the rear; it glides.  Its eyes are tiny and hidden under the skin (no eye drawn - see the review note).  The body
# never moves: the rhinophores and the gill plume sway.
def chromodoris(f, md='move'):
    W, H = 36, 14
    cr = Creature(W, H)
    outline(cr, 6, 33, top=[(0, 10.6), (0.05, 8.2), (0.18, 6.2), (0.42, 4.8), (0.6, 4.4), (0.8, 5), (0.93, 6.4), (1, 9.2)],
            bot=[(0, 11.6), (0.08, 12.6), (0.5, 12.8), (0.92, 12.6), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)                            # Khoi 27 Nov: house volume
    def mat(x, y, u, v):                                                                             # bands that follow the mantle edge
        t, b = cr.prof[x]; d, e = y - t, b - y
        if d == 0 or e == 0: return (80, 54, 86)                                                     # golden margin
        if d == 1 or e == 1: return (94, 4, 260)                                                     # white
        if d == 2: return (22, 14, 290)                                                              # the black line
        return (52, 44, 294) if d == 4 else (46, 46, 298)                                            # blue-violet
    V.fill(mat)
    for x in (cr.x0, cr.x1):                                                                         # the margin round the ends
        V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], fixed=C(82, 64, 88))
    for x in (cr.x0 + 1, cr.x1 - 1):
        t, b = cr.prof[x]; V.mark([(x, y) for y in range(t + 2, b - 1)], fixed=C(94, 4, 260))
    V.apply(); finish(cr); cr.ol_top, cr.ol_side, cr.ol_bottom = 18, 20, 14                          # a soft golden rim, not a hard line
    foot = C(86, 8, 260)
    for k, (dx, ys) in enumerate(((-1, (9, 10)), (-2, (10,)), (-3, (10,)), (-4, (10,)))):             # the foot's tail behind the mantle
        for y in ys: cr.extra.append((cr.x0 + dx, cr.prof[cr.x0][1] - (10 - y), A(foot, 255 if k < 3 else 200)))
    sw = SW[f] * (1 if md == 'move' else 0.5)
    org, org_d = C(68, 72, 66), C(56, 66, 58)
    lean = 1 if sw > 0 else 0
    for u in (0.82, 0.92):                                                                           # the two rhinophores, leaning back
        x = at(cr, u); t = cr.prof[x][0]
        cr.extra += [(x, t - 1, A(org)), (x, t - 2, A(org)), (x - lean, t - 3, A(org_d)), (x - 1 - lean, t - 4, A(org_d))]
    x = at(cr, 0.16); t = cr.prof[x][0]                                                               # the gill plume, a spreading tuft
    k = int(round(sw)) if md == 'move' else 0
    tuft = [(0, -1), (-1, -2), (1, -2), (-2, -3), (0, -3), (2, -3), (-2, -4), (2, -4), (0, -4)]
    for dx, dy in tuft:
        cr.extra.append((x + dx + (k if dy <= -3 else 0), t + dy, A(org if dy > -4 else org_d)))
    im = cr.render([])
    px = im.load(); rim = A(C(66, 56, 80))
    for x in range(cr.x0 - 1, cr.x1 + 2):                                                            # the rim gold, not grey
        ys = [y for y in range(H) if px[x, y][3] == 255 and (x not in cr.prof or y >= cr.prof[x][0] - 1)]
        for y in ys[:1]:
            r, g, b_, a = px[x, y]
            if max(r, g, b_) - min(r, g, b_) < 40: px[x, y] = rim
        if ys and x in cr.prof: px[x, ys[-1]] = rim                                                  # the gold skirt edge below
    return _floor(im)


# ------------------------------------------------------------------------------------------------ flamboyant cuttlefish 38x20
# cuttle_02 / _08 / _09: a small stout cuttlefish that WALKS on the floor.  The oval MANTLE deep MAROON with big WHITE blotches low
# on the flank, a GOLDEN-YELLOW fin edge (skirt) along its lower rim, short blunt FLAPS on the back; the big HEAD with a large eye
# (gold ring, dark W pupil) and a tall flap above it; the ARMS broad and flattened: the upper pair curled up and forward, the lowest
# pair long paddles walking on the floor, all their ends BRIGHT MAGENTA-PINK rimmed YELLOW.  The body never moves: the walking arms
# step, the arm tips curl, the fin edge ripples.
def _poly_px(W, H, poly):
    m = Image.new('L', (W * 4, H * 4)); ImageDraw.Draw(m).polygon([(x * 4 + 2, y * 4 + 2) for x, y in poly], fill=255)
    m = m.resize((W, H), Image.BOX); mp = m.load()
    return {(x, y) for x in range(W) for y in range(H) if mp[x, y] > 110}


def flamboyant_cuttlefish(f, md='move'):
    W, H = 38, 20
    cr = Creature(W, H)
    outline(cr, 3, 22, top=[(0, 13), (0.1, 10.4), (0.35, 8.4), (0.65, 7.8), (0.9, 8.6), (1, 9.6)],
            bot=[(0, 15.4), (0.12, 16.8), (0.45, 17.2), (0.8, 16.6), (1, 15.4)])
    t1, b1 = cr.prof[cr.x1]
    for dx, (dt, db) in enumerate(((0, 0), (-1, 0), (-1, 0), (-1, -1), (0, -1), (0, -2), (1, -3)), 1):  # the big head
        cr.prof[cr.x1 + dx] = (t1 + dt, b1 + db)
    cr.x1 += 7
    xh = 23
    BLOT = ((8, 14.4, 2.2, 1.3), (13.5, 13.6, 1.6, 1.6), (17.5, 14.6, 1.8, 1.1))
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46, tail_steps=0)                        # Khoi 27 Nov: house volume
    def mat(x, y, u, v):
        if x < xh and v > 0.82: return (76, 60, 82)                                                  # the golden fin edge
        if any(((x - bx) / rx) ** 2 + ((y - by) / ry) ** 2 <= 1 for bx, by, rx, ry in BLOT): return (82, 8, 40)  # white blotches
        return (36, 42, 18) if v < 0.45 else (42, 44, 22)                                            # deep maroon
    V.fill(mat)
    V.mark(dots(cr, 0.05, 0.7, 0.1, 0.45, 3, 3, jit=1, seed=721), dk=-1)                             # fine mottling
    V.mark([(xh, y) for y in range(cr.prof[xh][0] + 1, cr.prof[xh][1] - 1)], dk=-2)                  # where the head meets the mantle
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    sw = SW[f]
    put = lambda x, y, c, a=255: cr.extra.append((x, y, A(c, a))) if 0 <= x < W and 0 <= y < H else None
    mar, mar_l, yel, pink, pink_d = C(38, 40, 18), C(50, 40, 30), C(78, 52, 85), C(58, 50, 352), C(44, 46, 352)
    for u, h in ((0.25, 2), (0.5, 2), (0.75, 2)):                                                    # blunt flaps on the back
        x = at(cr, u); t = cr.prof[x][0]
        for i in range(1, h + 1): put(x, t - i, mar_l if i == h else mar); put(x + 1, t - i, mar)
    xe = 25; ye = cr.prof[xe][0] + 3                                                                 # the eye: gold ring, dark W pupil
    EYE = (xe + 1, ye)                                                                              # drawn last: a clear house eye
    x = 25; t = cr.prof[x][0]                                                                        # the tall flap above the head
    for i in range(1, 4): put(x + (1 if i == 3 else 0), t - i, mar if i < 3 else pink_d)
    def arm(poly, tip_from):
        P = _poly_px(W, H, poly)
        xs = [p[0] for p in P]; xmin, xmax = min(xs), max(xs)
        for (x, y) in P:
            edge = any((x + i, y + j) not in P for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            k = (x - xmin) / max(1, xmax - xmin)
            if k >= tip_from: c = (yel if (x + 1, y) not in P or (x, y + 1) not in P else pink_d) if edge else pink
            else: c = C(30, 36, 16) if edge and (x, y + 1) not in P else mar
            put(x, y, c)
    hx = cr.x1; hy = cr.prof[hx][0]
    curl = sw if md != 'move' else 0
    arm([(hx, hy), (hx + 2, hy - 2), (hx + 5, hy - 5 - curl), (hx + 7, hy - 4 - curl), (hx + 5, hy), (hx + 2, hy + 3), (hx, hy + 4)],
        0.5)                                                                                         # the upper arms, curled up
    for i, x0 in enumerate((hx - 1, hx - 4)):                                                       # the walking arms: broad paddles
        yb = cr.prof[x0][1] - 1
        dx = st if i == 0 else -st
        fx_ = x0 + 6 + dx
        arm([(x0 - 1, yb - 1), (x0 + 3, yb - 2), (fx_ + 3, H - 3), (fx_ + 3, H - 1), (fx_ - 2, H - 1), (x0 - 1, yb + 2)], 0.55)
    fins = [ripple(cr, f, 0.04, 0.9, 1.0, 0.6, waves=2.0, up=False)]                                # the fin edge ripples below
    fx(fins, dict(col=C(70, 62, 78), tip=C(82, 66, 88), tip_from=0.4, rays='none', alpha=(255, 235)))
    im = cr.render(fins)
    clear_eye(im, EYE[0], EYE[1], yel, big=True)
    return im


SPECIES = {
    'ce_skunk_cleaner_shrimp_move_38x16_4f.png': (skunk_cleaner_shrimp, 38, 16, 2),
    'ce_harlequin_shrimp_move_34x18_4f.png': (harlequin_shrimp, 34, 18, 2),
    'ce_peacock_mantis_shrimp_move_42x18_4f.png': (peacock_mantis_shrimp, 42, 18, 2),
    'ce_boxer_crab_move_34x14_4f.png': (boxer_crab, 34, 14, 3),
    'ce_chromodoris_annae_move_36x14_4f.png': (chromodoris, 36, 14, 2),
    'ce_flamboyant_cuttlefish_move_38x20_4f.png': (flamboyant_cuttlefish, 38, 20, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]], w, h).save(os.path.join(out, name)); print('built', name)
