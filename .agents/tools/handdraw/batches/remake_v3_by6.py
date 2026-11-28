"""Remake v3, bayou batch 6 (floor animals, 'move' sheets: rows move + idle, lowest pixel on the last row): american alligator,
alligator snapping turtle, razorback musk turtle, mississippi map turtle (NEW: replaces the rainbow snake - no snakes in the game,
Khoi 26 Nov), lesser siren, tadpole madtom, hogchoker.  Turtles follow the approved crawl_turtle (remake_v3_cs8: a low shell,
short slim near legs, a head on a deep neck) and differ in BUILD: the alligator snapper with three spiked keels, a huge hooked
head and a long crested tail; the razorback with a steep roof-shaped shell; the map turtle with a low shell, a knobbed keel and
yellow map lines.  The alligator: one traced silhouette (head, body, tail), back and tail scutes, short sprawled legs.  The siren:
a static eel-like body, red gill tufts and a tail fin fold that ripple, tiny front legs only.  The madtom: a chubby tadpole-shaped
catfish, the adipose fin joined to a rounded tail.  The hogchoker: a small sole seen on its eyed side, an oval disc with a fin
fringe and thin dark crossbars.  Photos: Wikimedia Commons / iNaturalist / NANFA (26 Nov 2026).
Sizes: alligator 98x16 -> 64x12 (the old silhouette scaled, Khoi 26 Nov), alligator snapper 48x16 -> 44x16, razorback 32x14, map turtle 40x14 (new), siren 50x14 ->
44x12, madtom 36x12 -> 32x12, hogchoker 34x22 -> 32x20.
usage: python remake_v3_by6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from sp_a import BEND, FL
from remake_v3_cs8 import pixmap, turtle_shell, crawl_turtle, down
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# legs in the style of the approved salamanders (amphib_ms AX_LEGS / FB_LEGS, Khoi 25 Nov): near-upright, 3-4 px wide rows with a
# dark-light-dark upper limb, a knee / elbow row, and a foot with dark claws or toes on the floor row; the leg WALKS as a whole
# (lower rows step forward / back, A-B-A-C), the top row overlaps the body edge so the limb comes out of the body.
FRONT4 = ["nln", "unlu", "unlu", "BknB"]
HIND4 = ["nlln", "unlu", "unlu", "BknB"]
OFF4 = {'front': {'A': [0, 0, 1, 1], 'B': [0, 1, 2, 3], 'C': [0, 0, 0, -1]},
        'hind': {'A': [0, 0, -1, -2], 'B': [0, -1, -2, -3], 'C': [0, 0, 0, 0]}}
FRONT3 = ["ln", "nl", "BcB"]
OFF3 = {'A': [0, 1, 2], 'B': [0, 2, 3], 'C': [0, 0, 0]}


def leg(rows, x0, y0, pal, offs):
    out = []
    for r, (line_, dx) in enumerate(zip(rows, offs)):
        for c, ch in enumerate(line_):
            if ch != '.': out.append((x0 + c + dx, y0 + r, pal[ch]))
    return out


def mvp(f, md):
    """(step, flutter) per frame: legs step in 'move', idle only twitches"""
    return ([0, 1, 0, -1][f] if md == 'move' else 0), ([0, 1, 0, -1][f] if md == 'move' else [0, 0, 1, 0][f])


# ------------------------------------------------------------------------------------------------ american alligator 64x12
# photos (Alligator mississippiensis; resting on the bayou bottom): a long body, HIGH over the hips and shoulders, a long tail
# tapering from the hips, a long flat U-shaped snout with the EYES and NOSTRILS raised on top, upper teeth along the jaw; rows of
# bony SCUTES on the back, a double CREST along the tail; short legs; near-black olive above, a cream belly.
# Khoi 26 Nov: keep the SILHOUETTE of the earlier sheet (98x16), only scaled - its profile was measured column by column and scaled
# x0.65 into the points below (the scutes and the eye bump drawn as extras on top), legs where the old ones were.
ALG = {'K': C(20, 8, 110), 'D': C(28, 10, 110), 'M': C(36, 12, 110), 'L': C(44, 12, 110), 'C': C(16, 6, 110)}


def american_alligator(f, md='move'):
    W, H = 64, 12
    st, fl = mvp(f, md)
    cr = Creature(W, H)
    outline(cr, 1, 62, top=down([(0, 8.2), (0.12, 6.4), (0.25, 5.0), (0.38, 3.6), (0.5, 2.6), (0.6, 2.8), (0.7, 3.6), (0.76, 3.8),
                                 (0.84, 4.0), (0.9, 4.8), (1, 5.6)], -1),
            bot=down([(0, 8.6), (0.2, 8.8), (0.3, 9.4), (0.4, 9.8), (0.65, 9.8), (0.75, 9.4), (0.86, 9.2), (0.95, 8.8), (1, 8.2)], -1))
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4, tail_steps=0)
    back, flank, belly = (30, 12, 110), (38, 12, 105), (74, 14, 90)
    V.fill(lambda x, y, u, v: belly if (v > 0.78 and 0.3 < u < 0.86) else (back if v < 0.4 else flank))
    for u in (0.06, 0.13, 0.2, 0.27, 0.34): V.mark(vbar(cr, u, 0.0, 0.7), dk=-2)                      # faint tail bands
    for u in (0.44, 0.52, 0.6, 0.68): V.mark(vbar(cr, u, 0.05, 0.4), dk=-2)                          # back scute rows
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: xe = at(cr, 0.84); V.mark([(x, ypos(cr, x, 0.62)) for x in range(xe, cr.x1)], dk=-5)               # jaw line
    V.apply(); finish(cr)
    dk = A(C(18, 6, 110))
    for x in range(at(cr, 0.36), at(cr, 0.76), 2): cr.extra.append((x, cr.prof[x][0] - 1, dk))       # back scutes
    for i, x in enumerate(range(at(cr, 0.02), at(cr, 0.36), 2)):                                     # tail crest
        cr.extra.append((x, cr.prof[x][0] - 1, dk))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: for x in range(at(cr, 0.88), cr.x1 - 1, 2): cr.extra.append((x, ypos(cr, x, 0.62) + 1, A(C(86, 8, 95))))   # upper teeth
    xe = at(cr, 0.86); te = cr.prof[xe][0]
    cr.extra += [(xe, te - 1, A(C(30, 10, 110))), (xe + 1, te - 1, A(C(30, 10, 110)))]                # raised eye bump
    cr.eye = (xe, te, C(70, 50, 95))
    cr.extra.append((cr.x1 - 1, cr.prof[cr.x1 - 1][0] - 1, A(C(30, 10, 110))))                        # nostril bump
    im = cr.render([])
    key = 'ABAC'[f] if md == 'move' else 'A'
    lp = {'n': C(22, 8, 110), 'l': C(40, 12, 110), 'u': C(32, 10, 110), 'k': C(28, 10, 110), 'B': C(16, 6, 110)}
    legs = leg(HIND4, at(cr, 0.38), 8, lp, OFF4['hind'][key]) + leg(FRONT4, at(cr, 0.66), 8, lp, OFF4['front'][key])
    px = im.load()
    for x, y, c in legs:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    if md != 'move' and fl:                                                                          # idle: the tail tip flicks up
        p = im.load(); col = {}
        for x in range(0, at(cr, 0.06)):
            for y in range(H): col[(x, y)] = p[x, y]; p[x, y] = (0, 0, 0, 0)
        for (x, y), c in col.items():
            if c[3] and 0 <= y - fl < H: p[x, y - fl] = c
    return im


# ------------------------------------------------------------------------------------------------ alligator snapping turtle 44x16
# photos (Macrochelys temminckii; bayou bottoms, the biggest freshwater turtle): a ROUGH dark carapace with THREE ROWS OF SPIKED
# KEELS (the side view shows a saw-tooth top line), often algae-dusted; a HUGE triangular head with a strongly HOOKED beak; a LONG
# thick tail with a crest of small spikes; thick short legs with claws.  Dark brown-grey.
AST = {'K': C(22, 8, 80), 'D': C(30, 10, 80), 'M': C(38, 10, 80), 'L': C(46, 10, 80), 'J': C(56, 12, 75), 'E': EYE_W, 'B': EYE_K,
       'C': C(18, 6, 80), 'S': C(34, 10, 80)}
AST_HEAD = ["......KKKK....",
            "....KKMMLLKK..",
            "KKKKMMLLELLLK.",
            "MMMMMMLLBLLLLK",
            "MMMMMDDJJJJJKK",
            "DDDDDDDDJJJK.K"]


def alligator_snapping_turtle(f, md='move'):
    W, H = 44, 16

    def shell():
        sh = turtle_shell(W, H, (6, 30, down([(0, 10.2), (0.1, 7.6), (0.25, 5.2), (0.45, 3.6), (0.6, 3.4), (0.74, 4.2), (0.86, 5.8),
                                               (0.95, 7.6), (1, 9.4)], 2),
                                 down([(0, 10), (0.12, 10.5), (0.3, 11), (0.5, 11.4), (0.7, 11.4), (0.88, 10.8), (1, 10)], 2)),
                          ((34, 10, 80), (52, 14, 80)), seams=((0.3, -1), (0.52, 0), (0.74, 1)))
        dk, mid = A(C(20, 8, 80)), A(C(28, 10, 80))
        for i, x in enumerate(range(at(sh, 0.1), at(sh, 0.9))):                                       # saw-tooth keel spikes
            if i % 3 == 0: sh.extra += [(x, sh.prof[x][0] - 1, dk), (x, sh.prof[x][0] - 2, dk)]
            elif i % 3 == 1: sh.extra.append((x, sh.prof[x][0] - 1, mid))
        for i, x in enumerate(range(at(sh, 0.2), at(sh, 0.8), 4)):                                    # side keel knobs
            sh.extra.append((x, ypos(sh, x, 0.4), dk))
        return sh
    tail = [(x, 13 if x > 1 else 14, 'M') for x in range(1, 7)] + [(x, 12, 'K') for x in (2, 4)] + [(5, 12, 'D')]
    return crawl_turtle(f, md, W, H, AST, AST_HEAD, (29, 7), (24, 13), (8, 13), tail, shell)


# ------------------------------------------------------------------------------------------------ razorback musk turtle 32x14
# photos (Sternotherus carinatus; bayou streams): a small turtle with a TALL ROOF-SHAPED carapace - steep sides rising to a SHARP
# midline keel (the side view is a peaked tent), tan to orange-brown with DARK SPOTS and streaks and dark scute edges; a small
# head with a long pointed snout, pinkish-grey with dark spots; short legs, a short tail.
RAZ = {'K': C(28, 10, 85), 'D': C(38, 12, 85), 'M': C(48, 14, 85), 'L': C(58, 14, 85), 'J': C(70, 16, 85), 'E': EYE_W, 'B': EYE_K,
       'C': C(22, 8, 85), 'S': C(30, 10, 85)}
# vs the cs loggerhead musk turtle (same genus; Khoi 26 Nov - a species must not look like its ref): a TALLER, NARROWER TENT of a
# shell with STRAIGHT steep sides meeting in a 1 px ridge, pale TAN with BLACK scute edges and black spots; a SMALL olive head on a
# long neck with a LONG POINTED snout and dark spots (the loggerhead has a huge pink head under a round dome).
RAZ_HEAD = [".......KK....",
            "KKKKKKKMEK...",
            "MMSMMMSLBLLK.",
            "DDDDDDDJJJJJK"]


def razorback_musk_turtle(f, md='move'):
    W, H = 32, 14

    def shell():
        sh = turtle_shell(W, H, (5, 21, [(0, 9.6), (0.12, 7.6), (0.25, 5.4), (0.38, 3.2), (0.5, 1.2), (0.62, 3.2), (0.75, 5.4),
                                         (0.88, 7.6), (1, 9.6)],
                                 [(0, 10), (0.2, 10.6), (0.5, 11), (0.8, 10.6), (1, 10)]),
                          ((70, 24, 75), (74, 22, 80)), seams=((0.3, -1.5), (0.5, 0), (0.7, 1.5)))
        bk = A(C(20, 8, 70))
        for u in (0.3, 0.5, 0.7):                                                                     # black scute edges, bolder
            x = at(sh, u); sh.extra += [(x, y, bk) for y in range(sh.prof[x][0] + 1, ypos(sh, x, 0.74), 2)]
        for (u, v) in ((0.2, 0.55), (0.4, 0.4), (0.44, 0.62), (0.58, 0.5), (0.64, 0.66), (0.8, 0.6), (0.36, 0.7)):
            x = at(sh, u); sh.extra.append((x, ypos(sh, x, v), bk))                                   # black spots
        return sh
    return crawl_turtle(f, md, W, H, RAZ, RAZ_HEAD, (17, 6), (15, 11), (5, 11), [(4, 10, 'M'), (3, 11, 'D')], shell)


# ------------------------------------------------------------------------------------------------ mississippi map turtle 40x14
# photos (Graptemys pseudogeographica kohnii; Louisiana bayous and rivers, a common pet turtle): a fairly LOW carapace with a
# MEDIAN KEEL of dark KNOBS (sawback), the rear edge slightly serrated; olive-brown with fine YELLOW MAP-LIKE lines on every scute;
# an olive head and neck with thin YELLOW STRIPES and a YELLOW CRESCENT BEHIND THE EYE; a pale yellow plastron.
MAP = {'K': C(26, 10, 100), 'D': C(36, 14, 100), 'M': C(46, 16, 100), 'L': C(56, 16, 100), 'Y': C(80, 46, 95), 'J': C(70, 30, 92),
       'E': EYE_W, 'B': EYE_K, 'C': C(20, 6, 100), 'S': C(40, 14, 100)}
MAP_HEAD = [".......KKK..",
            "....YKKMLLK.",
            "KKKKYYMEYLLK",              # the yellow crescent behind the eye
            "MYMYMMMBLLLK",              # yellow neck stripes (pupil under the eye light)
            "DDYDDDJJJJK."]


def map_turtle(f, md='move'):
    W, H = 40, 14

    def shell():
        sh = turtle_shell(W, H, (5, 28, [(0, 9.8), (0.12, 7.6), (0.3, 5.4), (0.5, 4.4), (0.66, 4.4), (0.8, 5.2), (0.92, 7), (1, 9.2)],
                                 [(0, 10.2), (0.2, 10.8), (0.5, 11.2), (0.8, 10.8), (1, 10.2)]),
                          ((44, 16, 100), (74, 34, 92)), seams=((0.3, -1), (0.52, 0), (0.74, 1)), plastron_band=True)
        y1, dk = A(C(58, 30, 95)), A(C(22, 8, 100))
        for x in range(at(sh, 0.06), at(sh, 0.94)):                                                   # yellow map lines: thin
            t = sh.prof[x][0]; yb = ypos(sh, x, 0.72)                                                 # contours following the
            for y in range(t + 2, yb):                                                                # shell, broken into loops
                if ((y - t) % 2 == 0 and (x + (y - t)) % 5 != 0) or (x % 5 == 0 and (y - t) % 2 == 1): sh.extra.append((x, y, y1))
        for x in range(at(sh, 0.2), at(sh, 0.8), 3): sh.extra.append((x, sh.prof[x][0] - 1, dk))   # knobbed keel
        for i, x in enumerate(range(sh.x0, sh.x0 + 6)):                                              # serrated rear edge
            if i % 2 == 0: sh.extra.append((x, sh.prof[x][1] - 2, dk))
        return sh
    return crawl_turtle(f, md, W, H, MAP, MAP_HEAD, (26, 6), (21, 11), (7, 11), [(4, 10, 'M'), (3, 11, 'D')], shell)


# ------------------------------------------------------------------------------------------------ lesser siren 44x12
# photos (Siren intermedia; muddy bayou bottoms): an EEL-LIKE SALAMANDER.  Khoi 26 Nov: the first pass read as a fish - now the
# salamander marks: a BROAD BLUNT HEAD set off by a NARROWER NECK where three BUSHY red GILL TUFTS stand up and back, small eyes and
# no fins on the body; COSTAL GROOVES (vertical skin folds) all along the trunk; TINY FRONT LEGS with toes right behind the gills,
# reaching the floor; no hind legs; a laterally flattened tail with a low fin fold only near its tip; olive-grey with dark spots.
def lesser_siren(f, md='move'):
    W, H = 44, 12
    st, fl = mvp(f, md)
    cr = Creature(W, H)
    outline(cr, 3, 42, top=[(0, 6.2), (0.16, 5.2), (0.4, 4.4), (0.7, 4.4), (0.76, 5.0), (0.8, 6.0), (0.84, 5.4), (0.88, 4.0),
                            (0.95, 3.8), (1, 5.4)],
            bot=[(0, 7.8), (0.16, 8.8), (0.4, 9.6), (0.7, 9.6), (0.76, 9.2), (0.8, 8.8), (0.86, 9.6), (0.97, 9.4), (1, 8.2)])
    for x in range(at(cr, 0.77), at(cr, 0.83)):                                                     # the NECK: narrower than body and
        t, b = cr.prof[x]; cr.prof[x] = (t + 1, b)                                                  # head (outline() keeps one peak)
    for x in range(at(cr, 0.85), at(cr, 0.97)):                                                     # the broad head
        t, b = cr.prof[x]; cr.prof[x] = (t - 1, b)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    back, flank, belly = (36, 10, 120), (44, 10, 115), (56, 8, 100)
    V.fill(lambda x, y, u, v: belly if v > 0.78 else (back if v < 0.4 else flank))
    V.mark(dots(cr, 0.04, 0.8, 0.1, 0.4, 3, 2, jit=1, seed=111), dk=-2)
    for x in range(at(cr, 0.2), at(cr, 0.78), 2):                                                    # costal grooves
        V.mark([(x, y) for y in range(ypos(cr, x, 0.3), ypos(cr, x, 0.9))], dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.95, 0.3, C(36, 10, 120))
    fold = fp.edge(cr, 0.0, 0.16, 1.5, 'low', lean=0.3, flut=FL[f] * 0.6)                            # fin fold near the tail tip
    fold['fx'] = dict(col=C(42, 10, 120), tip=C(50, 8, 120), rays='none', rim='none', alpha=(200, 180))
    red, pink, dark = A(C(46, 54, 25)), A(C(64, 42, 25)), A(C(36, 40, 25))
    xg = at(cr, 0.82)
    for k in range(3):                                                                               # three feathery gill fronds from
        w = ([0, 1, 0, -1][f] if md == 'move' else [0, 0, 1, 0][f]) * (1 if k != 1 else -1)          # the neck, fanned up and back
        x = xg - k; tg = cr.prof[x][0]
        h = (3, 2, 2)[k]; dx = (0, 1, 2)[k]
        stem = [(x - j * dx // 2 - (j if k else 0) // 2, tg - 1 - j) for j in range(h)]
        br = [(px_, py_, red) for px_, py_ in stem]
        tx, ty = stem[-1]
        br += [(tx - 1 + w, ty - 1, pink), (tx + (1 if k == 0 else -2), ty, pink), (tx - 1 + w, ty, pink)]
        cr.extra += [p for p in br if p[1] >= 0]
    im = cr.render([fold]); px = im.load()
    key = 'ABAC'[f] if md == 'move' else 'A'
    lp = {'n': C(30, 10, 115), 'l': C(48, 10, 115), 'c': C(40, 10, 115), 'B': C(24, 8, 115)}
    for x, y, c in leg(FRONT3, at(cr, 0.78), H - 3, lp, OFF3[key]):                                    # tiny front leg with toes
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    return im


# ------------------------------------------------------------------------------------------------ tadpole madtom 32x12
# photos (Noturus gyrinus; weedy bayou mud): a tiny CHUBBY catfish shaped like a TADPOLE - a round deep head and front, the body
# tapering back; the ADIPOSE fin JOINED to a ROUNDED tail as one fringe; 8 short barbels; uniform brown-grey with a thin dark line
# along the side and dark lines over the muscle segments, a pale belly.
def tadpole_madtom(f, md='move'):
    W, H = 32, 12
    st, fl = mvp(f, md)
    cr = Creature(W, H)
    outline(cr, 6, 29, top=[(0, 7.6), (0.2, 6.6), (0.5, 5), (0.78, 4.2), (0.92, 4.8), (1, 6.6)],
            bot=[(0, 9.4), (0.2, 10.4), (0.5, 11.4), (0.84, 11.4), (0.96, 10.8), (1, 9.6)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    back, flank, belly = (40, 14, 75), (50, 14, 75), (70, 12, 80)
    V.fill(lambda x, y, u, v: belly if v > 0.78 else (back if v < 0.36 else flank))
    V.mark(line_at(cr, 0.02, 0.8, 0.5), dk=-3)                                                       # mid-side line
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(50, 12, 75))
    t, bb = cr.prof[cr.x1]; bc, lc = C(34, 10, 75), C(70, 12, 80)
    barbel(cr, (cr.x1, t + 1), [(1, -1), (2, -2)], bc)
    barbel(cr, (cr.x1, bb - 2), [(1, 1), (3, 1)], bc, sway=fl)
    b = BEND[f] * (1 if md == 'move' else 0.5)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.0, 0.42, 2, 'low', lean=0.2, flut=FL[f] * 0.5),                            # adipose joined to the tail
            fp.edge(cr, 0.6, 0.7, 3, 'rounded', lean=0.5, flut=FL[f])]
    fx(fins, *[dict(col=C(46, 12, 75), tip=C(52, 10, 75), rays='none')] * 3)
    return cr.render(fins)


# ------------------------------------------------------------------------------------------------ hogchoker 32x20
# photos (Trinectes maculatus; a little sole of bayou mud flats): seen on its eyed side - a ROUND-OVAL disc, the head end rounded,
# both small eyes close together on the right side near the snout; dark brown with 7-8 THIN DARK CROSSBARS and fine dark spots; a
# FIN FRINGE all round (dorsal from over the eye to the tail, anal under), a small rounded tail; NO pectoral fins.
def hogchoker(f, md='move'):
    W, H = 32, 20
    st, fl = mvp(f, md)
    cr = Creature(W, H)
    outline(cr, 6, 30, top=down([(0, 8.2), (0.15, 5.4), (0.45, 3.6), (0.75, 3.8), (0.9, 5.2), (1, 7.8)], 1),
            bot=down([(0, 10.8), (0.15, 13.6), (0.45, 15.4), (0.75, 15.2), (0.9, 13.6), (1, 11)], 1))
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    base = (46, 22, 80)
    V.fill(lambda x, y, u, v: base)
    for u in (0.1, 0.22, 0.34, 0.46, 0.58, 0.7, 0.8): V.mark(vbar(cr, u, 0.02, 0.98), fixed=C(26, 12, 75))   # thin crossbars
    V.mark(dots(cr, 0.06, 0.84, 0.1, 0.9, 3, 3, jit=1, seed=112), dk=-2)
    V.apply(); finish(cr)
    xe = at(cr, 0.9)
    cr.eye = (xe, ypos(cr, xe, 0.3), C(50, 20, 80))
    cr.extra += [(xe - 1, ypos(cr, xe - 1, 0.5), A(EYE_K)), (xe - 1, ypos(cr, xe - 1, 0.5) - 1, A(C(60, 16, 80)))]   # 2nd eye
    m = C(40, 20, 80)
    fins = [fp.tail(cr, 4, 4, 'rounded', bend=BEND[f] * 0.4),
            fp.edge(cr, 0.04, 0.9, 3, 'low', lean=0.2, flut=FL[f] * 0.5),
            fp.edge(cr, 0.04, 0.84, 4, 'low', up=False, lean=0.2, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(46, 18, 80), spots=(C(24, 10, 75), 2, 2, 1))] * 3)
    return cr.render(fins)


SPECIES = {
    'by_american_alligator_move_64x12_4f.png': (american_alligator, 64, 12, 2),
    'by_alligator_snapping_turtle_move_44x16_4f.png': (alligator_snapping_turtle, 44, 16, 2),
    'by_razorback_musk_turtle_move_32x14_4f.png': (razorback_musk_turtle, 32, 14, 2),
    'by_mississippi_map_turtle_move_40x14_4f.png': (map_turtle, 40, 14, 2),
    'by_lesser_siren_move_44x12_4f.png': (lesser_siren, 44, 12, 2),
    'by_tadpole_madtom_move_32x12_4f.png': (tadpole_madtom, 32, 12, 2),
    'by_hogchoker_move_32x20_4f.png': (hogchoker, 32, 20, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
