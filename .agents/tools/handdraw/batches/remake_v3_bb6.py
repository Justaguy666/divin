"""Remake v3, billabong batch 6 (floor animals): freshwater whipray, sleepy cod (replaces the arafura file snake: no snakes in the game, Khoi 26 Nov), mary river, northern snake-necked, northern
snapping and pig-nosed turtles.  Turtles follow the approved crawl_turtle (remake_v3_cs8: a low shell, short slim legs, a small
head on a neck as deep as its lower part, coming out from under the shell); each differs in BUILD: algae-tufted Mary River with
chin barbels and a long tail, the snake-neck with a neck as long as its flat shell, the big-headed snapper with a saw-edged rear
shell, the pig-nose with a smooth leathery shell, a fleshy pig snout and sea-turtle FLIPPERS (swept back).  Ray and snake: the
body stays static (no body wave, creature_style_standard rule J); the ray ripples its wing tips and whips the tail, the snake
(history: the snake was replaced by the sleepy cod); the ray now keeps a still body and undulates only its belly (Khoi 26 Nov).  Anatomy from photos (Wikimedia Commons / iNaturalist, 26 Nov 2026).
Sizes: whipray 66x10 -> 56x14 (a thicker disc, rows for the wave), sleepy cod 46x18 (new), mary river 42x12 -> 42x16, snake-necked 50x12 -> 50x14,
snapping 40x14 -> 40x16, pig-nosed 38x10 -> 40x14 (limb rows under a low shell).
usage: python remake_v3_bb6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import body, at, ypos, outline
from sp_c import line
from remake_v3_cs8 import pixmap, turtle_shell, crawl_turtle, down, HIND_S
from remake_v3_cs7 import amp
from remake_v3_fs1 import line_at
import finpoly as fp
from paired import paired

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ freshwater whipray 56x12
# photos (Urogymnus dalyensis; sandy river beds): a flat round DISC with a low dome, the eyes and spiracles raised on top at the
# front, a pale rim; sandy brown-olive above; a long thin WHIP tail with a spine near its base.  Side view: a flat lens on the floor.
def _ray_drawing(sway, belly=None):
    """the whipray drawing Khoi chose (26 Nov, 2nd pass): a lens disc from two smooth curves (domed top, nearly flat underside),
    rasterised column by column - outline, a lit row, body, deeper rows, a pale underside row, a dark bottom edge; freckles on the
    middle; a raised eye and spiracle; the tail from under the rear of the disc, 3 px at the root tapering to a 1 px whip with a
    clean straight top line, the sting flush on it.  The drawing sits 2 rows above the floor; belly(x) -> 0..2 extra pixel rows
    added under the disc at column x (the pale underside row repeated, the dark edge moved down) - the body itself never moves."""
    W, H = 56, 14
    floor = H - 1 - 2
    x0, x1, xc = 22, 53, 39
    pal = dict(ol=C(30, 14, 70), lit=C(72, 22, 80), base=C(62, 24, 78), deep=C(54, 24, 76), under=C(82, 10, 80),
               edge=C(46, 18, 74), frk=C(48, 22, 72), pale=C(84, 12, 80), mid=C(58, 24, 77), dot=C(66, 22, 79))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()

    def put(x, y, c):
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    tip_y = floor - 3 - sway
    tail = {}
    for x in range(31, 1, -1):
        t = (31 - x) / 29.0
        top = int(round((floor - 2) + (tip_y - (floor - 2)) * t))
        th = 3 if x > 20 else (2 if x > 11 else 1)
        tail[x] = top
        for d in range(th):
            put(x, top + d, pal['edge'] if (d == 0 and th > 1) else (pal['under'] if d == th - 1 and th == 3 else pal['base']))
    put(20, tail[20] - 1, pal['lit']); put(19, tail[19] - 1, pal['lit'])
    for x in range(x0, x1 + 1):
        r = (x - xc) / ((x1 - xc) if x >= xc else (xc - x0))
        dome = max(0.0, 1 - r * r) ** 0.75
        ty = int(round(floor - 0.6 - 6.4 * dome)); by = max(ty, int(round(floor - 0.2 - 1.6 * (r * r) ** 1.5)))
        for y in range(ty, by + 1):
            if by - ty <= 1: c = pal['edge'] if y == ty else pal['under']
            elif y == ty: c = pal['ol']
            elif y == ty + 1: c = pal['lit']
            elif y == by: c = pal['edge']
            elif y == by - 1: c = pal['under']
            else:                                                              # 27 Nov audit: one more step + a fine texture
                k = (y - ty) / max(1, by - ty)
                c = pal['base'] if k < 0.45 else (pal['mid'] if k < 0.7 else pal['deep'])
                if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4: c = pal['dot'] if k < 0.45 else pal['frk']
            put(x, y, c)
        n = belly(x) if belly else 0
        if n > 0 and by - ty > 1:                                              # the belly wave: extra rows under the disc
            for y in range(by, by + n): put(x, y, pal['under'])
            put(x, by + n, pal['edge'])
    for (x, dy) in ((32, 2), (35, 3), (37, 2), (40, 3), (43, 2), (34, 4), (41, 4)):
        r = (x - xc) / (xc - x0 if x < xc else x1 - xc); ty = int(round(floor - 0.6 - 6.4 * max(0, 1 - r * r) ** 0.75))
        put(x, ty + dy, pal['frk'])
    xe = 45; r = (xe - xc) / (x1 - xc); te = int(round(floor - 0.6 - 6.4 * max(0, 1 - r * r) ** 0.75))
    put(xe, te - 1, EYE_K); put(xe - 1, te - 1, pal['ol']); put(42, te, pal['ol'])
    return im, x0, x1


def freshwater_whipray(f, md='move'):
    """Khoi 26 Nov: the body (2nd-pass drawing) stays exactly still; only the BELLY moves - 0..2 pixel rows added under the disc
    following a sine wave (wavelength 16 px, ~2 waves across the disc, tapering to nothing at the thin front and rear tips).  The
    wave shifts a quarter wavelength in B and the other way in C (A-B-A-C).  The whip tip sways.  Idle: an eighth-wavelength shift."""
    ph = ([0, 1, 0, -1] if md == 'move' else [0, 0.5, 0, -0.5])[f] * math.pi / 2
    sway = ([0, 1, 0, -1] if md == 'move' else [0, 0, 1, 0])[f]
    x0, x1 = 22, 53

    def belly(x):
        env = min(1.0, (x - x0) / 5.0, (x1 - x) / 5.0)
        return int(round(max(0.0, env) * (1 + math.sin(2 * math.pi * (x - x0) / 16.0 + ph))))
    return _ray_drawing(sway, belly)[0]


# ------------------------------------------------------------------------------------------------ sleepy cod 46x18
# Khoi 26 Nov: no snakes in the game - the Arafura file snake is replaced by the SLEEPY COD (Oxyeleotris lineolata), the big
# northern sleeper that lies still on the bottom of billabongs and snaps prey (food and aquarium fish).  photos: a long, heavy goby-
# like body, a BROAD FLAT head with a big mouth and a JUTTING lower jaw, small eyes high on the head; olive-brown to bronze with dark
# mottling and thin dark LINES along the scale rows, a paler belly; two rounded dorsals, a rounded anal, a ROUNDED tail, all fins
# finely spotted.  Differs from the ms amur sleeper (a deep, short swimmer): long, flat-headed, resting on the floor.
def sleepy_cod(f, md='move'):
    W, H = 46, 18
    cr = Creature(W, H)
    outline(cr, 7, 42, top=[(0, 10.6), (0.2, 9.8), (0.45, 8.8), (0.7, 8.2), (0.86, 8.6), (0.95, 10), (1, 12)],
            bot=[(0, 15.4), (0.2, 16.2), (0.45, 17), (0.88, 17), (0.97, 16), (1, 14.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, flank, belly = (46, 22, 75), (56, 24, 78), (72, 16, 80)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.8 else flank))
    for v in (0.42, 0.56, 0.7): V.mark([p for p in line_at(cr, 0.06, 0.8, v) if p[0] % 4], dk=-2)   # thin lines along scale rows
    V.mark(dots(cr, 0.08, 0.84, 0.05, 0.5, 4, 3, shape=((0, 0), (1, 0), (0, 1)), jit=1, seed=93), dk=-3)   # mottling
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 22, 75))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: t, bb = cr.prof[cr.x1]; cr.extra += [(cr.x1 + 1, bb - 1, A(C(52, 20, 75))), (cr.x1 + 1, bb - 2, A(C(52, 20, 75)))]   # jutting lower jaw
    b, fl = amp(f, md)
    dk = C(34, 14, 70); mem, tip = C(54, 22, 78), C(60, 20, 78)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.56, 0.68, 3.5, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.22, 0.46, 4, 'rounded', lean=0.5, flut=fl),
            fp.edge(cr, 0.2, 0.42, 3, 'rounded', up=False, lean=0.5, flut=-fl)]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(220, 202), spots=(dk, 2, 2, 1))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ mary river turtle 42x16
# photos (Elusor macrurus, the "punk turtle"; Mary River): a long, fairly low brown shell often tufted with GREEN ALGAE, a head with
# two long fleshy CHIN BARBELS, a very LONG thick tail.
MARY = {'K': C(30, 10, 60), 'D': C(40, 12, 60), 'M': C(50, 14, 60), 'L': C(60, 14, 60), 'S': C(44, 12, 60), 'J': C(66, 16, 60),
        'E': EYE_W, 'B': EYE_K, 'R': C(72, 20, 60), 'C': C(24, 8, 60)}
MARY_HEAD = [".......KKK..",
             ".....KKMLLK.",
             "KKKKKMMLELLK",
             "MMMMMMLLBLLK",
             "DDDDDDJJJJK.",
             "......R..R..",
             ".......R..R."]


def mary_river_turtle(f, md='move'):
    W, H = 42, 16

    def shell():
        sh = turtle_shell(W, H, (6, 31, [(0, 12), (0.1, 9.6), (0.25, 7.2), (0.45, 5.6), (0.6, 5.4), (0.75, 6.2), (0.88, 8), (0.96, 10),
                                          (1, 11.6)],
                                 [(0, 12.4), (0.15, 13), (0.5, 13.5), (0.85, 13), (1, 12.4)]),
                          ((50, 22, 70), (66, 26, 75)), seams=((0.34, -1), (0.56, 0), (0.76, 1)))
        g1, g2 = A(C(56, 44, 140)), A(C(46, 40, 145))
        for u, n in ((0.3, 2), (0.42, 3), (0.55, 2), (0.66, 3)):                                          # green algae tufts
            x = at(sh, u); t = sh.prof[x][0]
            sh.extra += [(x, t - 1, g1), (x + 1, t - 1, g2)] + ([(x, t - 2, g1)] if n == 3 else [])
        return sh
    return crawl_turtle(f, md, W, H, MARY, MARY_HEAD, (28, 8), (24, 13), (8, 13), [(5, 12, 'M'), (4, 13, 'M'), (3, 13, 'D'), (2, 14, 'D')],
                        shell)


# ------------------------------------------------------------------------------------------------ northern snake-necked turtle 50x14
# photos (Chelodina oblonga / rugosa; billabongs): a FLAT, broad dark-brown shell and a NECK as LONG as the shell, held straight out,
# ending in a small flat head with a pale throat.
SNK = {'K': C(24, 8, 70), 'D': C(34, 10, 70), 'M': C(44, 12, 70), 'L': C(54, 12, 70), 'J': C(70, 16, 80), 'E': EYE_W, 'B': EYE_K,
       'C': C(20, 6, 70), 'S': C(40, 10, 70)}
SNK_HEAD = ["..................KKK...",
            ".................KMLLLK.",
            "KKKKKKKKKKKKKKKKKMLELLLK",
            "MMMMMMMMMMMMMMMMMMLBLLLK",
            "DDDDDDDDDDDDDDDDDJJJJJK."]


def snake_necked_turtle(f, md='move'):
    W, H = 50, 14
    sh = lambda: turtle_shell(W, H, (4, 26, [(0, 10.4), (0.12, 8.6), (0.3, 7.2), (0.5, 6.6), (0.7, 6.8), (0.88, 8), (1, 9.8)],
                                         [(0, 11), (0.2, 11.4), (0.5, 11.6), (0.8, 11.4), (1, 11)]),
                              ((36, 14, 60), (58, 24, 75)), seams=((0.32, -1), (0.55, 0), (0.76, 1)))
    return crawl_turtle(f, md, W, H, SNK, SNK_HEAD, (22, 6), (19, 11), (6, 11), [(3, 10, 'M'), (2, 11, 'D')], sh)


# ------------------------------------------------------------------------------------------------ northern snapping turtle 40x16
# photos (Elseya dentata; big northern rivers): a broad, moderately domed olive-brown shell whose REAR edge is SERRATED, a BIG head
# with a strong hooked jaw and a yellowish lower jaw.
SNAP = {'K': C(30, 12, 100), 'D': C(40, 14, 100), 'M': C(50, 16, 100), 'L': C(60, 16, 100), 'J': C(72, 26, 92), 'E': EYE_W,
        'B': EYE_K, 'C': C(22, 8, 100), 'S': C(44, 14, 100)}
SNAP_HEAD = ["........KKK..",
             "......KKMLLK.",
             "KKKKKKMLLELLK",
             "MMMMMMMLLBLLK",              # pupil under the eye light (Khoi 26 Nov: the eye looked off)
             "MMMMMMDJJJJJK",
             "DDDDDDDDDJJK."]


def snapping_turtle(f, md='move'):
    W, H = 40, 16

    def shell():
        sh = turtle_shell(W, H, (5, 28, down([(0, 10.2), (0.1, 7.4), (0.25, 4.8), (0.45, 3.2), (0.6, 3.0), (0.74, 3.8), (0.86, 5.4),
                                               (0.95, 7.4), (1, 9.4)], 2),
                                 down([(0, 10), (0.12, 10.5), (0.28, 11), (0.45, 11.5), (0.6, 11.5), (0.76, 11), (0.9, 10.5),
                                       (1, 10)], 2)),
                          ((46, 18, 95), (64, 24, 90)), seams=((0.3, -1), (0.52, 0), (0.74, 1)))
        dk = A(C(34, 14, 95))
        for i, x in enumerate(range(sh.x0, sh.x0 + 8)):                                                 # serrated rear edge
            if i % 2 == 0: sh.extra.append((x, sh.prof[x][1] + 1, dk))
        return sh
    return crawl_turtle(f, md, W, H, SNAP, SNAP_HEAD, (26, 7), (20, 13), (7, 13), [(4, 12, 'M'), (3, 13, 'D')], shell)


# ------------------------------------------------------------------------------------------------ pig-nosed turtle 40x14
# photos (Carettochelys insculpta; northern rivers): a fully aquatic turtle with a smooth, LEATHERY grey shell (no scutes, finely
# pitted, a pale rim), a FLESHY PIG SNOUT with the nostrils at the tip, and sea-turtle-like FLIPPERS.  Move row: the front flipper
# rows back (B) and recovers (C), its tip on the floor; flippers SWEEP BACK (head right).
PIG = {'K': C(36, 6, 230), 'D': C(46, 6, 230), 'M': C(56, 6, 230), 'L': C(66, 6, 230), 'J': C(80, 6, 230), 'N': C(30, 6, 230),
       'E': EYE_W, 'B': EYE_K, 'C': C(84, 6, 230)}
PIG_HEAD = ["......KKKK...",
            "....KKMLLLKK.",
            "KKKKMMLELLLLK",
            "MMMMMMLBLLLNN",
            "DDDDDDJJJJKK."]
FLIP = {'A': ["..MLLLM.", ".MLLLMD.", "CLLLMD..", "CMDD...."],
        'B': ["...MLLLM", "..MLLMD.", ".LLMD...", "CDD....."],
        'C': ["..MLLLM.", "..MLLLMD", "..CLLMD.", "...CMD.."]}
PIG_HIND = ["MLLM", "LLMD", "CMD."]


def pig_nosed_turtle(f, md='move'):
    W, H = 40, 14
    key = 'ABAC'[f] if md == 'move' else ['A', 'A', 'B', 'A'][f]
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    parts = pixmap(PIG_HEAD, 26, 5, PIG) + pixmap(PIG_HIND, 5, 10, PIG)
    parts += [(3, 9, PIG['M']), (2, 10, PIG['D'])]
    for x, y, c in parts:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    sh = Creature(W, H)
    outline(sh, 4, 28, top=[(0, 9), (0.1, 7), (0.3, 4.6), (0.5, 3.8), (0.7, 4.2), (0.9, 6.4), (1, 8.6)],
            bot=[(0, 9.6), (0.2, 10), (0.5, 10.2), (0.8, 10), (1, 9.6)])
    V = Vol(sh, top=(-1,), belly=(-2, -1), frac=0.36, tail_steps=0)
    V.fill(lambda x, y, u, v: (60, 8, 230) if v < 0.82 else (74, 8, 230))
    V.mark(dots(sh, 0.08, 0.92, 0.1, 0.7, 3, 2, jit=1, seed=91), dk=-1)                                 # fine pitting
    V.apply(); finish(sh)
    im.alpha_composite(sh.render([]))
    px = im.load()
    for x, y, c in pixmap(FLIP[key], 17, 10, PIG):                                                   # the near flipper lies over the shell side
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    return im


SPECIES = {
    'bb_freshwater_whipray_move_56x14_4f.png': (freshwater_whipray, 56, 14, 2),
    'bb_sleepy_cod_move_46x18_4f.png': (sleepy_cod, 46, 18, 2),
    'bb_mary_river_turtle_move_42x16_4f.png': (mary_river_turtle, 42, 16, 2),
    'bb_northern_snake_necked_turtle_move_50x14_4f.png': (snake_necked_turtle, 50, 14, 2),
    'bb_northern_snapping_turtle_move_40x16_4f.png': (snapping_turtle, 40, 16, 2),
    'bb_pig_nosed_turtle_move_40x14_4f.png': (pig_nosed_turtle, 40, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
