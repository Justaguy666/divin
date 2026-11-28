"""Remake v3, hillstream batch 1 (the hillstream loaches, crawl gait - move sheets: row 0 move, row 1 idle): reticulated
hillstream loach (Sewellia), butterfly hillstream loach (Beaufortia), spotted borneo sucker (Gastromyzon), chinese hillstream loach
(Pseudogastromyzon), Vanmanenia, saddled hillstream loach (Homaloptera).  v2 (Khoi 27 Nov: 'you forgot the game's style'): built
the HOUSE floor-fish way, like the approved ms stone loach / fs sculpins - outline() body on Vol with back / flank / belly
materials, patterns as VALUE STEPS (mark dk=, broken by the texture rule) never flat colours, fins from finpoly styled with fx
(soft, translucent, pale rim), the spread pectoral and pelvic fans laid over the flank with finkit.pectoral_over (the house fan),
paired(floor=True), the house eye.  The sucker loaches differ by build: fan size, body depth, head, tail, dorsal.  Coral reef
rules: the body never moves - fans flap, tail and dorsal flutter; frame 2 = frame 0.
Photos: Wikimedia Commons + iNaturalist (CC, 27 Nov 2026), refs in Claude outputs/pipeline_study/refs_hs1.  No mouths (rule G).
usage: python remake_v3_hs1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import FL
from remake_v3_cs7 import amp
from remake_v3_fs2 import fx

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


def texture(pts):
    """the house rule for marks: broken by the pixel texture so they keep the volume (ms stone loach)"""
    return [(x, y) for (x, y) in pts if (x * 3 + y) % 4]


def fans(cr, f, front, back, col):
    """the spread paired fins, the house fan over the flank (finkit.pectoral_over): front = (u, v, length, spread), back the same
    for the pelvic; both flap with the frame (the body never moves)"""
    for (u, v, L, sp), k in ((back, -1), (front, 1)):
        x = at(cr, u); pectoral_over(cr, x, ypos(cr, x, v), L, sp, col, a=200, flap=FL[f] * k)


# ------------------------------------------------------------------------------------------------ reticulated hillstream loach 38x14
# sewellia_02 / _22 / _25: a broad flat sucker loach, the head a rounded shovel, the back gently arched; GOLDEN-YELLOW with a dark
# brown MAZE of wavy lines; the huge pectoral and pelvic fins spread wide, barred with dark rays; dorsal and tail barred too.
def sewellia(f, md='move'):
    W, H = 38, 14
    cr = Creature(W, H)
    outline(cr, 6, 33, top=[(0, 8.4), (0.25, 7.2), (0.5, 6.2), (0.75, 5.8), (0.9, 6.4), (1, 8.6)],
            bot=[(0, 10.8), (0.2, 12.2), (0.45, 13), (0.88, 13), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    back, flank, belly = (66, 44, 82), (74, 46, 86), (84, 30, 88)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    maze = [(x, y) for x in range(cr.x0, cr.x1 + 1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.74))
            if (y + (x // 2) % 2) % 2 == 0 and x % 4 != 1]
    V.mark(texture(maze), dk=-5)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 40, 84))
    b, fl = amp(f, md)
    mem, tip, dk = C(70, 40, 84), C(80, 34, 88), C(38, 26, 64)
    fans(cr, f, (0.78, 0.66, 7, 5), (0.46, 0.7, 5, 4), C(68, 40, 84))
    fins = [fp.tail(cr, 5, 4, 'emarginate', bend=b * 0.6),
            fp.edge(cr, 0.44, 0.6, 3.6, 'rounded', lean=0.4, flut=fl)]
    fx(fins, dict(col=mem, tip=tip, bands=(dk, 2)), dict(col=mem, tip=tip, bands=(dk, 2)))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


# ------------------------------------------------------------------------------------------------ butterfly hillstream loach 32x14
# beaufortia_01 / _20 / _23: the roundest of them - a short body that is almost all head-disc, a high rounded crown, a short tail;
# OLIVE-GREY finely peppered with small dark spots, a pale belly; the pectoral and pelvic fins one round sucker disc - the biggest
# fans of the batch, overlapping, spotted; a small dorsal, a short square tail.
def beaufortia(f, md='move'):
    W, H = 32, 14
    cr = Creature(W, H)
    outline(cr, 6, 28, top=[(0, 9), (0.25, 7.4), (0.5, 5.6), (0.75, 5), (0.92, 5.6), (1, 8.4)],
            bot=[(0, 11), (0.2, 12.4), (0.45, 13), (0.9, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (52, 14, 98), (60, 14, 96), (78, 10, 88)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.05, 0.97, 0.06, 0.66, 2, 2, jit=1, seed=1101), dk=-4)
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 1, C(58, 14, 96))
    b, fl = amp(f, md)
    mem, tip, dk = C(60, 14, 96), C(72, 12, 92), C(40, 12, 92)
    fans(cr, f, (0.8, 0.6, 8, 6), (0.5, 0.62, 7, 5), C(62, 14, 96))
    fins = [fp.tail(cr, 4, 3, 'truncate', bend=b * 0.5),
            fp.edge(cr, 0.46, 0.58, 2.6, 'rounded', lean=0.4, flut=fl)]
    fx(fins, dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)), dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


# ------------------------------------------------------------------------------------------------ spotted borneo sucker 34x14
# gastromyzon_22 / _23: a TEARDROP sucker loach, the head broad and rounded, tapering evenly to the tail; DARK charcoal-olive with
# round WHITE SPOTS; two separate dark fans (pectoral under the head, pelvic under the middle), white-spotted; a rounded dorsal
# behind the middle, a rounded tail.
def gastromyzon(f, md='move'):
    W, H = 34, 14
    cr = Creature(W, H)
    outline(cr, 6, 30, top=[(0, 9.2), (0.3, 7.6), (0.55, 6.4), (0.78, 5.8), (0.93, 6.4), (1, 8.6)],
            bot=[(0, 11), (0.25, 12.4), (0.5, 13), (0.9, 13), (1, 11.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    back, flank, belly = (34, 10, 112), (40, 10, 110), (56, 8, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.06, 0.94, 0.1, 0.7, 3, 3, jit=1, seed=1201), mat=(84, 6, 95))                 # white spots keep the volume
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 8, 100))
    b, fl = amp(f, md)
    mem, tip, sp = C(40, 10, 110), C(52, 8, 105), C(80, 6, 95)
    fans(cr, f, (0.76, 0.66, 6, 4), (0.42, 0.72, 4, 3), C(44, 10, 110))
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.38, 0.54, 3, 'rounded', lean=0.4, flut=fl)]
    fx(fins, dict(col=mem, tip=tip, spots=(sp, 2, 2, 1)), dict(col=mem, tip=tip, spots=(sp, 3, 2, 1)))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


# ------------------------------------------------------------------------------------------------ chinese hillstream loach 38x14
# pseudogastro_20 / _23 (P. cheni / its genus): longer and slimmer, flat below, a gently arched back; GOLDEN-BROWN with dark
# WORM-LINES breaking into bars toward the tail; the DORSAL tall, its edge ORANGE-RED with a black spot at the front (the male
# flag); smaller fans, barred; a slightly forked barred tail.
def pseudogastromyzon(f, md='move'):
    W, H = 38, 14
    cr = Creature(W, H)
    outline(cr, 6, 33, top=[(0, 9), (0.25, 8.2), (0.5, 7.2), (0.75, 6.8), (0.92, 7.4), (1, 9.2)],
            bot=[(0, 11.2), (0.2, 12.4), (0.45, 13), (0.88, 13), (1, 11.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (56, 32, 70), (64, 32, 74), (80, 22, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    worm = [(x, y) for x in range(cr.x0, cr.x1 + 1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.74))
            if ((x + (0, 1, 1, 0)[y % 4]) % 3 == 0 and x > at(cr, 0.4)) or (x <= at(cr, 0.4) and x % 4 < 2)]
    V.mark(texture(worm), dk=-5)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(62, 30, 74))
    b, fl = amp(f, md)
    mem, tip, dk = C(62, 30, 72), C(72, 26, 78), C(36, 20, 60)
    fans(cr, f, (0.8, 0.68, 5, 3), (0.46, 0.74, 4, 3), C(64, 30, 72))
    fins = [fp.tail(cr, 6, 4, 'emarginate', bend=b * 0.6),
            fp.edge(cr, 0.44, 0.64, 5, 'rounded', lean=0.4, flut=fl)]
    fx(fins, dict(col=mem, tip=tip, bands=(dk, 2)), dict(col=C(60, 30, 70), tip=C(58, 60, 40), tip_from=0.6))   # orange-red flag
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False))
    x = at(cr, 0.62); px = im.load()                                                                 # the dark spot at its front
    for y in range(cr.prof[x][0] - 3, cr.prof[x][0] - 1):
        if 0 <= y < H and px[x, y][3]: px[x, y] = tuple(int(v) for v in C(24, 10, 60)) + (px[x, y][3],)
    return im


# ------------------------------------------------------------------------------------------------ vanmanenia 40x12
# vanmanenia_20 / _23 / _24: a long, low, ROUND-BODIED loach (not a disc), the head flat and rounded; CREAM to sand with broad dark
# brown irregular BARS across the back, marbling between; the paired fins small bright YELLOW fans, the dorsal yellowish with a
# dark band, the tail barred.
def vanmanenia(f, md='move'):
    W, H = 40, 12
    cr = Creature(W, H)
    outline(cr, 8, 35, top=[(0, 7.0), (0.3, 5.6), (0.55, 4.6), (0.75, 4.8), (0.92, 6.0), (1, 7.8)],                # spritesig 27 Nov:
            bot=[(0, 9.6), (0.2, 10.6), (0.45, 11), (0.9, 11), (1, 10.2)])                          # stocky, a humped back
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (74, 20, 78), (80, 18, 80), (88, 12, 84)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    bars = [(x, y) for x in range(cr.x0, cr.x1 - 2) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.72))
            if (x - cr.x0) % 5 in (0, 1, 2) and not (x - cr.x0) % 5 == 2 == y % 2]
    V.mark(bars, dk=-6)
    V.mark(texture([(x, y) for x in range(cr.x0, cr.x1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.5)) if (x + y) % 4 == 0]), dk=-3)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(80, 18, 80))
    b, fl = amp(f, md)
    fans(cr, f, (0.78, 0.7, 4, 3), (0.42, 0.74, 3, 2), C(82, 58, 94))
    mem, tip, dk = C(78, 20, 80), C(86, 14, 82), C(40, 22, 62)
    fins = [fp.tail(cr, 5, 3.4, 'emarginate', bend=b * 0.6),
            fp.edge(cr, 0.46, 0.62, 3.2, 'rounded', lean=0.4, flut=fl)]
    fx(fins, dict(col=mem, tip=tip, bands=(dk, 2)), dict(col=C(80, 46, 92), tip=C(86, 30, 90), bands=(dk, 3)))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


# ------------------------------------------------------------------------------------------------ saddled hillstream loach 44x14
# homaloptera_20 / _21 (H. orthogoniata): the slimmest - a long body, a POINTED snout, a FORKED tail; ORANGE-RED with big dark
# CHOCOLATE SADDLES across the back reaching low down the sides; the fins orange with a dark band, the DORSAL a tall pointed
# triangle, the pectoral fan the biggest of its fins.
def homaloptera(f, md='move'):
    W, H = 44, 14
    cr = Creature(W, H)
    outline(cr, 8, 40, top=[(0, 8.6), (0.25, 7.8), (0.5, 6.8), (0.72, 6.6), (0.9, 7.2), (1, 9.4)],
            bot=[(0, 10.6), (0.2, 12), (0.45, 13), (0.88, 13), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (52, 50, 44), (60, 50, 46), (74, 36, 55)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    sad = [(x, y) for u0, u1 in ((0.06, 0.18), (0.32, 0.44), (0.58, 0.68), (0.8, 0.86)) for x in range(at(cr, u0), at(cr, u1) + 1)
           for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.72))]
    V.mark(texture(sad), dk=-6)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 46, 50))
    b, fl = amp(f, md)
    org, tip, dk = C(62, 48, 48), C(72, 40, 55), C(34, 26, 45)
    fans(cr, f, (0.8, 0.66, 6, 4), (0.44, 0.72, 4, 3), C(64, 46, 50))
    fins = [fp.tail(cr, 7, 4.4, 'forked', bend=b * 0.6),
            fp.edge(cr, 0.48, 0.6, 4.6, 'triangle', lean=0.6, flut=fl)]
    fx(fins, dict(col=org, tip=tip, bands=(dk, 3)), dict(col=dk, tip=org, tip_from=0.5))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


SPECIES = {
    'hs_sewellia_lineolata_move_38x14_4f.png': (sewellia, 38, 14, 2),
    'hs_beaufortia_kweichowensis_move_32x14_4f.png': (beaufortia, 32, 14, 2),
    'hs_gastromyzon_punctulatus_move_34x14_4f.png': (gastromyzon, 34, 14, 2),
    'hs_pseudogastromyzon_cheni_move_38x14_4f.png': (pseudogastromyzon, 38, 14, 2),
    'hs_vanmanenia_pingchowensis_move_40x12_4f.png': (vanmanenia, 40, 12, 2),
    'hs_homaloptera_orthogoniata_move_44x14_4f.png': (homaloptera, 44, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
