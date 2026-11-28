"""Remake v3, marsh swamp batch 7 (non-fish): noble crayfish, european pond turtle, chinese softshell turtle, chinese mitten crab
(Eriocheir sinensis), chinese rice-field crab (Somanniathelphusa sinensis), apple snail (Pila conica).  Built on the approved cs /
fs non-fish: fs7 crayfish(), cs8 turtle_shell + hand-placed head / limb clusters, cs8 front-on crab (pantanal), cs8 snail foot.
Related species differ in BUILD, not only colour (Khoi 25 Nov, after the fs crayfish): the two crabs (square hairy-clawed
long-legged mitten crab vs a high round smooth short-legged rice-field crab), the two turtles (a dark domed pond turtle walking vs
a flat leathery pancake softshell swimming with a snorkel snout), the noble crayfish vs the fs ones (long, dark, red-undersided
broad claws).  Anatomy from photos (Wikimedia Commons / iNaturalist, 25 Nov 2026).
Sizes (rule B budget: ms already has 6 frames of 48-64 px): noble crayfish 52x18 -> 46x18, softshell 50x22 -> 46x20, pond turtle
36x14 -> 36x16 (limb rows), mitten crab 42x16, rice-field crab 36x14, pila 26x16.
usage: python remake_v3_ms7.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_cs8 import gait, pixmap, MUSK_FRONT, MUSK_HIND, FRONT_S, HIND_S, down
import remake_v3_fs7 as fs7

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ noble crayfish 46x18
# photos (Astacus astacus; European lakes and slow rivers): a big DARK crayfish, olive- to red-brown, a long carapace with a
# pointed rostrum, LARGE BROAD claws, granular above with a RED UNDERSIDE and red joints, pale tips; the walking legs dark with
# reddish joints.  Differs from the fs ones: long and dark (not compact / not grey-green), red under the broad claws.
fs7.CHELA['noble'] = ["..LLLLL...",
                      ".LPWPWPPFT",
                      "LPPPPPPD..",
                      "PPPPPPPMMT",
                      "BBPPPPD...",
                      ".BBBBB...."]


def noble_crayfish(f, md='move'):
    def marks(cr, V):
        V.mark(dots(cr, 0.56, 0.94, 0.1, 0.55, 2, 2, seed=71), dk=-1)                                 # granular carapace
        for u in (0.58, 0.66, 0.74, 0.82):                                                             # red leg joints
            x = at(cr, u); V.mark([(x, cr.prof[x][1] - 1)], fixed=C(44, 40, 36))
    return fs7.crayfish(f, md, 46, 18, 7, 33,
                        top=[(0, 10.4), (0.14, 9.6), (0.44, 9), (0.54, 7.8), (0.6, 7), (0.84, 6.8), (0.95, 7.4), (1, 9.2)],
                        bot=[(0, 13), (0.16, 13.6), (0.46, 14), (0.9, 14), (0.97, 13.4), (1, 12)],
                        body_c=(44, 16, 60), leg=C(30, 14, 52), ant=C(50, 14, 55), claw=C(44, 18, 58), claw_d=C(32, 16, 55),
                        tip=C(70, 24, 70), band=C(48, 52, 34), tub=C(58, 14, 70), chela='noble',
                        rostrum=[(1, 1), (2, 1), (3, 1)], marks=marks, legw=2, seg_dk=-2)


# ------------------------------------------------------------------------------------------------ european pond turtle 36x16
# photos (Emys orbicularis; marshes, ponds): a smooth, moderately domed OVAL carapace (no keel), near-black with fine YELLOW dots and
# short streaks radiating on every scute; a dark head and neck sprinkled with yellow spots, a pointed snout, no barbels; dark legs
# with yellow flecks and claws, a fairly LONG tail.  Built as the cs musk turtles (hand-placed head and limbs under a traced dome).
EMY = {'K': C(18, 6, 90), 'D': C(26, 8, 90), 'M': C(34, 10, 90), 'L': C(42, 10, 90), 'S': C(30, 8, 90), 'Y': C(80, 52, 92),
       'J': C(48, 14, 90), 'E': EYE_W, 'B': EYE_K, 'C': C(70, 12, 85)}
EMY_HEAD = ["....KKK..",
            "...KMLMK.",
            "..KMMEMLK",
            ".KMYMBMMK",
            "KMMMMLMYK",
            "MMDJJJKK.",
            "DDDMMK..."]
EMY_FRONT = ["..MLM", ".DMYMK", "..DMLK", "..KDMK", "..KDMCMC"]
EMY_HIND = ["....MLLM", "...KMLYMD", "...KMLMDK", "...KMMDK", "..CMCDK"]
EMY_HEAD_N = ["..." + EMY_HEAD[0], "..." + EMY_HEAD[1], "..." + EMY_HEAD[2], "KKKKKMYMBMMK", "MMMMMMMMLMYK", "MMMMMDJJJKK.",
              "DDDDDDMMK..."]


def emys_shell(W, H, xy, mats, seams, spots, spot_c):
    shell_c, plast_c = mats
    sh = Creature(W, H); outline(sh, *xy)
    V = Vol(sh, top=(-1,), belly=(-2, -1), frac=0.36, tail_steps=0)
    V.fill(lambda x, y, u, v: plast_c if (v > 0.86 and 0.1 < u < 0.9) else shell_c)
    V.mark([(x, ypos(sh, x, 0.74)) for x in range(at(sh, 0.06), at(sh, 0.95))], dk=-2)
    for u, tilt in seams:
        x0 = at(sh, u); t = sh.prof[x0][0]; yb = ypos(sh, x0, 0.74)
        V.mark([(x0 + int(round(tilt * (y - t) / max(1, yb - t))), y) for y in range(t + 1, yb)], dk=-2)
    for u, v, n in spots:                                                                              # yellow dots / short rays
        x = at(sh, u); y = ypos(sh, x, v); V.mark([(x + k, y + (k // 2)) for k in range(n)], fixed=spot_c)
    V.apply(); finish(sh)
    return sh


EMY_HEAD2 = [".......KKK..",             # Khoi 26 Nov: head scaled down to match the shell
             ".....KKMLMK.",
             "KKKKKMMMELMK",
             "MMMMYMMMBMMK",
             "DDDDDDJJJK.."]


def european_pond_turtle(f, md='move'):
    W, H = 36, 16
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    fs = st if md == 'move' else [0, 0, 1, 0][f]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    parts = pixmap(EMY_HEAD2, 23, 8, EMY)
    parts += pixmap(FRONT_S, 19, 13, EMY, shift=lambda r: fs if r >= 2 else 0)
    parts += pixmap(HIND_S, 5, 13, EMY, shift=lambda r: -st if r >= 2 else 0)
    tw = [0, 1, 0, -1][f] if md == 'move' else 0
    parts += [(4, 12, EMY['M']), (3, 13, EMY['D']), (2, 13 + (tw > 0), EMY['D']), (1, 14, EMY['K'])]     # long tail
    for x, y, c in parts:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    sh = emys_shell(W, H, (5, 27, down([(0, 10.2), (0.1, 7.8), (0.25, 5.6), (0.45, 4.2), (0.6, 4.0), (0.75, 4.8), (0.88, 6.4),
                                        (0.96, 8.4), (1, 9.8)], 2),
                           down([(0, 10), (0.12, 10.5), (0.28, 11), (0.45, 11.4), (0.6, 11.4), (0.76, 11), (0.9, 10.5), (1, 10)], 2)),
                    ((26, 10, 95), (60, 34, 85)), seams=((0.3, -1), (0.52, 0), (0.74, 1)),
                    spots=[(0.14, 0.42, 1), (0.22, 0.3, 2), (0.36, 0.22, 2), (0.42, 0.46, 1), (0.6, 0.2, 2), (0.66, 0.44, 1),
                           (0.82, 0.32, 2), (0.9, 0.5, 1), (0.28, 0.56, 1), (0.5, 0.36, 1), (0.74, 0.58, 1)],
                    spot_c=C(74, 46, 92))
    im.alpha_composite(sh.render([]))
    return im


# ------------------------------------------------------------------------------------------------ chinese softshell turtle 46x20
# photos (Pelodiscus sinensis; rivers, ponds, farms): a FLAT round leathery carapace with NO scutes, soft pale flexible edges,
# olive-grey with tiny dark spots; a LONG neck and a pointed head ending in a tubular SNORKEL snout, dark streaks from the eye; big
# webbed PADDLE feet (3 claws) that row the flat body through the water.  Swim sheet: front paddle strokes down-back (B) and
# forward (C), hind paddle opposite, the head steady.
SS = {'K': C(30, 10, 110), 'D': C(40, 12, 110), 'M': C(50, 14, 108), 'L': C(60, 14, 104), 'P': C(68, 16, 96), 'N': C(66, 20, 60),
      'E': EYE_W, 'B': EYE_K, 'S': C(34, 10, 100), 'C': C(78, 10, 90), 'W': C(74, 18, 95)}
#            neck from under the shell (x33) to a pointed head with the snorkel
SS_HEAD = ["..........KKK...",
           "........KKMLLKK.",
           "KKKKKKKKMLLELLKK",
           "MMMMMMMMLLSBLLLNN",
           "DDDDDMMMWWWWWKK..",
           "....DDDD........"]
SS_FRONT = {'A': ["MLLLLM..", ".DMLLLLM", "..DMLLLLC", "...DDMMLC", ".....DDC."],
            'B': ["MLLLLM..", ".DMLLLM.", ".DMLLLM..", "DMLLLC...", "DDMC.....", ".DC......"],
            'C': ["MLLLLM....", ".DMLLLLLMC", "..DDMMLLLC", "....DDDC.."]}
SS_HIND = {'A': ["..MLLM", ".MLLLD", "CLLMD.", ".CMD.."],
           'C': ["..MLLM", ".MLLLD", "..LLMD", "..CLMD", "...CD."],
           'B': ["..MLLM", "CMLLLD", "CLLMD."]}


def chinese_softshell(f):
    W, H = 46, 20
    key = 'ABAC'[f]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    parts = pixmap(SS_HEAD, 28, 7, SS)
    parts += pixmap(SS_FRONT[key], 24, 12, SS)
    parts += pixmap(SS_HIND[key], 5, 12, SS)
    parts += [(4, 10, SS['M']), (3, 11, SS['D'])]
    for x, y, c in parts:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    sh = Creature(W, H)
    outline(sh, 5, 32, top=[(0, 11), (0.08, 9), (0.25, 7.6), (0.5, 7.2), (0.75, 7.4), (0.92, 8.6), (1, 10.4)],
            bot=[(0, 12), (0.15, 13), (0.5, 13.2), (0.85, 13), (1, 12)])
    V = Vol(sh, top=(-1,), belly=(-1,), frac=0.36, tail_steps=0)
    V.fill(lambda x, y, u, v: (54, 22, 112))
    V.mark(dots(sh, 0.12, 0.9, 0.1, 0.6, 3, 2, jit=1, seed=81), dk=-3)                                  # tiny dark spots
    for x in range(sh.x0, sh.x1 + 1):                                                                    # soft pale rim (flap)
        V.mark([(x, sh.prof[x][1] - 1)], fixed=C(68, 20, 100))
    V.apply(); finish(sh)
    im.alpha_composite(sh.render([]))
    return im


# ------------------------------------------------------------------------------------------------ front-on crabs
def crab(f, md, W, H, x0, x1, top, bot, fillc, mottle, legc, knees, feet, root_y, legw, claw, eyes, teeth=()):
    """the approved cs pantanal crab generalised: carapace from outline() shaded by volume.py, four mirrored walking legs (thigh up
    and out to a knee, then down to the floor), a pair of claws in front, stalked eyes; move: legs step in alternating pairs;
    idle: eyes blink up; wave: the claws lift"""
    cr = Creature(W, H); floor = H - 1; mir = lambda x: W - 1 - x
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -2, -1), frac=0.5, tail_steps=0)
    V.fill(lambda x, y, u, v: fillc)
    if mottle: V.mark(dots(cr, 0.12, 0.88, 0.1, 0.6, 3, 2, seed=mottle), dk=-1)
    cxm = (x0 + x1) // 2
    V.mark([(cxm - 1, top[2][1] + 3), (cxm, top[2][1] + 4), (cxm + 1, top[2][1] + 4), (cxm + 2, top[2][1] + 3)], dk=-2)   # H-groove
    for x in (cr.x0, cr.x0 + 1, cr.x1, cr.x1 - 1): V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], dk=-1)
    V.apply(); finish(cr)
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    l1, d1, l2, d2 = legc
    legs = []
    for i in range(4):
        dx = st if i % 2 == 0 else -st
        lc, dc = (l1, d1) if i % 2 else (l2, d2)
        for (x, y) in line((x0 + 1, root_y + i), knees[i]):
            legs += [(x, y, A(lc)), (x, y + 1, A(dc))]
        dn = line(knees[i], (feet[i] + dx, floor))
        for j, (x, y) in enumerate(dn):
            legs.append((x, y, A(lc)))
            if j < len(dn) * legw: legs.append((x - 1, y, A(dc)))
    for (x, y) in teeth: legs += [(x, y, A(l1))]
    for (x, y, c) in legs: cr.extra += [(x, y, c), (mir(x), y, c)]
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    for side in (-1, 1): cr.extra += claw(side, lift, md, f, mir)
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    ex, ey = eyes
    for e in (ex, mir(ex)):
        cr.extra += [(e, ey + 1, A(d1)), (e, ey - up, A(EYE_K)), (e, ey - 1 - up, A(EYE_W))]
    return cr.render([])


def ring_claw(pts, ring):
    P_ = {(x, y) for (x, y, _) in pts}
    rg = {(x + a, y + b) for (x, y) in P_ for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))} - P_
    return [(x, y, A(ring)) for (x, y) in rg] + [(x, y, A(c)) for (x, y, c) in pts]


# chinese mitten crab 42x16 (Eriocheir sinensis; rivers, estuaries, rice paddies): a SQUARE-ish olive-brown carapace with FOUR teeth
# on each front-lateral edge, LONG THIN walking legs spread wide, and the signature claws: pale-tipped pincers with a dense dark
# brown HAIRY "MITTEN" over the palm.
def mitten_crab(f, md='move'):
    W, H = 42, 16

    def claw(side, lift, md, f, mir):
        x0 = 11 if side < 0 else mir(11) - 5; cy = 10 - lift
        cl, cm, cd, tip = C(70, 24, 85), C(60, 26, 82), C(48, 24, 80), C(84, 10, 85)
        hair, hair2 = C(30, 20, 60), C(40, 24, 62)
        pts = []
        for dx in range(6):
            for dy in range(3):
                if dx in (0, 5) and dy != 1: continue
                pts.append((x0 + dx, cy + dy, cl if dy == 0 else cm if dy == 1 else cd))
        for dx in range(5):                                                                            # the hairy mitten
            for dy in (2, 3, 4):
                if (dx + dy) % 2 == 0 or dy == 2: pts.append((x0 + dx + (1 if side > 0 else 0), cy + dy, hair if dy < 4 else hair2))
        xi = x0 + 6 if side < 0 else x0 - 1; xt = xi + (1 if side < 0 else -1)
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, cm), (xi, cy + 2, cd), (xt, cy - o, tip), (xt, cy + 2, tip)]
        return ring_claw(pts, C(30, 20, 70))
    return crab(f, md, W, H, 13, 28,
                top=[(0, 9), (0.08, 7), (0.2, 5.8), (0.5, 5.4), (0.8, 5.8), (0.92, 7), (1, 9)],
                bot=[(0, 10.6), (0.12, 11.4), (0.5, 11.8), (0.88, 11.4), (1, 10.6)],
                fillc=(54, 30, 88), mottle=91, legc=(C(50, 26, 85), C(38, 22, 82), C(46, 24, 84), C(34, 20, 80)),
                knees=[(10, 6), (8, 8), (6, 10), (5, 12)], feet=[8, 6, 4, 3], root_y=7, legw=0.5, claw=claw, eyes=(18, 3),
                teeth=[(12, 6), (11, 7), (12, 8)])


# chinese rice-field crab 36x14 (Somanniathelphusa sinensis; paddies, ditches): a HIGH, ROUND, smooth DOMED carapace, dark
# purplish-brown, SHORT THICK legs held close, heavy smooth claws (the right one bigger) with dark tips.
def rice_field_crab(f, md='move'):
    W, H = 36, 14

    def claw(side, lift, md, f, mir):
        big = side > 0
        n = 6 if big else 5
        x0 = 9 if side < 0 else mir(9) - n + 1; cy = 9 - lift - (1 if big else 0)
        cl, cm, cd, tip = C(48, 30, 30), C(40, 30, 28), C(32, 26, 26), C(18, 8, 30)
        pts = []
        for dx in range(n):
            for dy in range(3 + big):
                if dx in (0, n - 1) and dy not in (1, 2): continue
                pts.append((x0 + dx, cy + dy, cl if dy == 0 else cm if dy <= 1 + big else cd))
        xi = x0 + n if side < 0 else x0 - 1; xt = xi + (1 if side < 0 else -1)
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, cm), (xi, cy + 2 + big, cd), (xt, cy - o, tip), (xt, cy + 2 + big, tip)]
        return ring_claw(pts, C(22, 14, 30))
    return crab(f, md, W, H, 11, 24,
                top=[(0, 8.4), (0.1, 6.4), (0.25, 4.8), (0.5, 4.0), (0.75, 4.8), (0.9, 6.4), (1, 8.4)],
                bot=[(0, 9.8), (0.12, 10.6), (0.5, 11), (0.88, 10.6), (1, 9.8)],
                fillc=(38, 26, 30), mottle=0, legc=(C(36, 22, 32), C(26, 18, 30), C(34, 20, 32), C(24, 16, 30)),
                knees=[(8, 6), (6, 8), (5, 9), (4, 10)], feet=[8, 6, 5, 3], root_y=7, legw=1.0, claw=claw, eyes=(15, 3))


# ------------------------------------------------------------------------------------------------ pila conica 26x16
# photos (Pila conica / P. polita apple snails; rice fields, ponds): a big GLOBULAR shell with a LOW short spire, olive-green to
# brown with dark SPIRAL BANDS, a large oval aperture closed by a horny operculum; a broad pale grey-yellow foot, long tentacles and
# a breathing siphon.  Differs from the cs rasp elimia (a tall turreted ribbed cone): round, banded, low spire.
def pila_conica(f, md='move'):
    W, H = 26, 16
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    fr = [C(80, 14, 88), C(72, 14, 86), C(64, 14, 82), C(52, 14, 78)]
    sole = {}
    for x in range(3, 22 + creep):
        for y in (13, 14, 15):
            if (x == 3 and y == 13) or (x == 21 + creep and y == 13): continue
            sole[(x, y)] = fr[0] if y == 13 else fr[1] if y == 14 else fr[2]
    for (x, y) in [(17, 12), (18, 12), (19, 12), (20, 12), (19, 11), (20, 11), (21, 11), (21, 12)]:
        sole[(x + creep, y)] = fr[0] if y == 11 else fr[1]
    for (x, y), c in sole.items():
        edge = any((x + a, y + b) not in sole for a, b in ((1, 0), (-1, 0), (0, -1)))
        px[x, y] = A(fr[3] if (edge and y < 15) else c)
    px[21 + creep, 11] = A(EYE_K)
    for p in line((22 + creep, 11), (24, 7 + tw)) + line((21 + creep, 10), (23, 6 - tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(fr[2], 230)
    # shell: a globe on the foot with a low spire at the top-left; lit top-left; dark spiral bands follow the whorl
    cx, cy, rx, ry = 10.5, 7.6, 7.4, 6.2
    sx, sy = 6.5, 3.0
    Ls = [64, 57, 50, 43, 36]
    shell = {}
    for y in range(H - 2):
        for x in range(W):
            dx, dy = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            inside = dx * dx + dy * dy <= 1.0 or math.hypot(x + 0.5 - sx, y + 0.5 - sy) <= 2.3
            if not inside: continue
            lit = (-(dx) * 0.6 - dy * 0.8)
            k = int(min(4, max(0, (1 - lit) * 2.1)))
            r = math.hypot(x + 0.5 - sx, (y + 0.5 - sy) * 1.15)
            band = int(r * 0.9) % 3 == 1 and r > 2.6
            shell[(x, y)] = (min(4, k + 2) if band else k, band)
    for (x, y), (k, band) in shell.items():
        edge = any((x + a, y + b) not in shell for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        L = Ls[k] - (14 if edge else 0)
        px[x, y] = A(C(max(18, L), 28 if not band else 24, 100 if not band else 60))
    for (x, y) in [(16, 10), (17, 10), (17, 11), (16, 11), (15, 12)]: px[x, y] = A(C(22, 10, 70))          # aperture / operculum edge
    for (x, y) in [(3, 11), (2, 10), (2, 9)]: px[x, y] = A(fr[2], 230)                                     # siphon
    return im


SPECIES = {
    'ms_noble_crayfish_move_46x18_4f.png': (noble_crayfish, 46, 18, 2),
    'ms_european_pond_turtle_move_36x16_4f.png': (european_pond_turtle, 36, 16, 2),
    'ms_chinese_softshell_turtle_swim_46x20_4f.png': (chinese_softshell, 46, 20, 1),
    'ms_eriocheir_sinensis_move_42x16_4f.png': (mitten_crab, 42, 16, 3),
    'ms_somanniathelphusa_sinensis_move_36x14_4f.png': (rice_field_crab, 36, 14, 3),
    'ms_pila_conica_move_26x16_4f.png': (pila_conica, 26, 16, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        if rows_ == 1: rows = [[fn(i) for i in range(4)]]
        else: rows = [[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]]
        sheet(rows, w, h).save(os.path.join(out, name)); print('built', name)
