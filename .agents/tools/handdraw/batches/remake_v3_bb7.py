"""Remake v3, billabong batch 7 (floor invertebrates, 'move' sheets: rows move + idle, the lowest pixel on the floor row):
cherabin (Macrobrachium spinipes), common yabby (Cherax destructor), redclaw crayfish (Cherax quadricarinatus), glass shrimp
(Paratya australiensis), tadpole shrimp (Triops australiensis), notopala river snail (Notopala sublineata).
Built on the approved non-fish: fs7 crayfish() for the two Cherax, a prawn() on the same bones for the two shrimps, hand-placed
pixel shields / shells for the tadpole shrimp and the snail (as ms pila / cs rasp elimia).  Related species differ in BUILD
(Khoi 25 Nov): the yabby compact with short broad SMOOTH claws; the redclaw long, blue-green, keeled, a red patch on the outer
claw; the cherabin a humped prawn with a long toothed rostrum and very long thin blue claws; the glass shrimp a tiny see-through
prawn; the tadpole shrimp a flat shield over a beating leg fringe with two tail filaments; the notopala a smooth conical banded
river snail (not a globe like pila, not ribbed like elimia).  Limbs sweep back (rule H).  Anatomy from photos (Wikimedia Commons /
iNaturalist / Australian museum guides, 26 Nov 2026).
Sizes: cherabin 64x20 -> 56x18, yabby 46x18, redclaw 52x14 -> 52x18 (leg rows), glass shrimp 30x10 -> 30x12, tadpole shrimp
32x8 -> 32x10, notopala 24x16.
usage: python remake_v3_bb7.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_cs8 import gait
import remake_v3_fs7 as fs7

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ common yabby 46x18
# photos (Cherax destructor; billabongs, dams): Khoi 26 Nov - the first pass copied the fs appalachian brook build, so it now has its
# own: a LONGER, LOWER, flatter body (a broad flat abdomen, a low smooth carapace, no dome), a short triangular rostrum, BIG
# PADDLE-LIKE smooth claws (wider and deeper than the brook crayfish's), the fingers ending in CREAM tips; dark olive-black (the
# common billabong colour) with a paler sandy underside, pale knuckles on the claw.
fs7.CHELA['yabby'] = ["..LLLLLL..",
                      ".LPPPPPPFT",
                      "LPPWPPPD..",
                      "DPPPPPPMMT",
                      ".DPPPPD...",
                      "..DDDD...."]


def yabby(f, md='move'):
    return fs7.crayfish(f, md, 46, 18, 7, 31,
                        top=[(0, 10.8), (0.12, 10), (0.4, 9.4), (0.5, 8.8), (0.58, 8.2), (0.82, 8), (0.94, 8.6), (1, 10)],
                        bot=[(0, 13), (0.14, 13.8), (0.4, 14.2), (0.88, 14.2), (0.96, 13.6), (1, 11.8)],
                        body_c=(32, 12, 115), leg=C(26, 10, 110), ant=C(42, 10, 110), claw=C(34, 12, 115), claw_d=C(22, 10, 115),
                        tip=C(82, 14, 85), tub=C(54, 12, 95), chela='yabby', rostrum=[(1, 1), (2, 1)],
                        seg=(0.1, 0.2, 0.3, 0.4, 0.5), seg_dk=-2)


# ------------------------------------------------------------------------------------------------ redclaw crayfish 52x18
# photos (Cherax quadricarinatus; northern rivers): LONG and slim, blue-green to olive-blue with fine cream speckles, FOUR KEELS on
# the head (two show from the side as pale lines), long smooth claws with a soft BRIGHT RED PATCH on the outer margin.
fs7.CHELA['redclaw'] = [".BBBBB.....",
                        "LPPPPPPFFTT",
                        "DPPPPD.....",
                        ".DPPPPMMMT.",
                        "..DD......."]


def redclaw(f, md='move'):
    def marks(cr, V):
        for v in (0.3, 0.55):                                                                          # the head keels
            V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.66), at(cr, 0.95))], fixed=C(54, 16, 195))
        V.mark(dots(cr, 0.06, 0.55, 0.15, 0.6, 3, 3, seed=74), fixed=C(70, 14, 95))                  # cream speckles
    return fs7.crayfish(f, md, 52, 18, 9, 38,
                        top=[(0, 11.2), (0.14, 10.6), (0.44, 10.2), (0.54, 9.4), (0.6, 8.6), (0.84, 8.4), (0.95, 9), (1, 10.4)],
                        bot=[(0, 13), (0.16, 13.4), (0.46, 13.8), (0.9, 13.8), (0.97, 13.2), (1, 12)],
                        body_c=(40, 20, 205), leg=C(28, 16, 210), ant=C(50, 16, 205), claw=C(44, 22, 210), claw_d=C(30, 20, 210),
                        tip=C(70, 14, 190), band=C(48, 62, 30), chela='redclaw', rostrum=[(1, 1), (2, 1), (3, 2)], marks=marks,
                        seg_col=C(30, 18, 210))


# ------------------------------------------------------------------------------------------------ prawn (cherabin, glass shrimp)
# a caridean prawn side-on: the abdomen ARCHED (highest at the 3rd segment), a carapace in front with a long toothed rostrum
# rising forward, a stalked eye, long antennae forward-up, thin walking legs to the floor (stepping in pairs), swimmerets under the
# abdomen beating in a wave, a tail fan.  Optional long chelipeds held forward along the floor.
joints_c = C(60, 40, 55)


def prawn(f, md, W, H, x0, x1, top, bot, body_c, leg, ant, rostrum, teeth=(), chel=None, chel_c=None, joints=None,
          stripe=None, alpha=255, seg=(0.12, 0.24, 0.36, 0.48), ant_back=False, legs_u=(0.62, 0.7, 0.78), fan_n=5,
          extra=None):
    """(by7 added ant_back / legs_u / fan_n / extra(cr, st, tw); the defaults keep the bb sheets as approved)"""
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: body_c)
    for u in seg:
        x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-1)
    xg = at(cr, 0.6); V.mark([(xg, y) for y in range(cr.prof[xg][0] + 1, cr.prof[xg][1])], dk=-1)
    if stripe: V.mark([(x, ypos(cr, x, 0.5)) for x in range(cr.x0 + 1, cr.x1 - 1) if x % 2 == 0], fixed=stripe)
    V.apply(); finish(cr); cr.ol_top = cr.ol_side = 28
    st, tw = gait(f, md)
    t, b = cr.prof[cr.x1]
    rc = darken_lab(C(*body_c), 6, 1)
    for (dx, dy) in rostrum: cr.extra.append((cr.x1 + dx, t + dy, A(rc)))
    for (dx, dy) in teeth: cr.extra.append((cr.x1 + dx, t + dy, A(darken_lab(rc, 14, 1))))
    xe = at(cr, 0.93); cr.extra += [(xe, cr.prof[xe][0] - 1, A(EYE_K)), (xe + 1, cr.prof[xe][0] - 1, A(EYE_K))]
    if ant_back:                                                                                      # antennae swept back over the body
        for p in line((cr.x1, t - 1), (cr.x1 - 4, 1)) + line((cr.x1 - 4, 1), (cr.x0 + 2, 2 + tw)):
            if 0 <= p[1] < H and 0 <= p[0] < W and p not in cr.body: cr.extra.append((p[0], p[1], A(ant, 190)))
        for p in line((cr.x1, t), (W - 2, t - 2 - tw)):
            if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(ant, 180)))
    else:
        for p in line((cr.x1, t), (W - 2, 1 + tw)):
            if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(ant, 200)))
        for p in line((cr.x1, t + 1), (W - 3, 4 - tw)):
            if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(ant, 180)))
    if chel:                                                                                          # long chelipeds
        y0 = b + 1; tipx = W - 2; yy = H - 3 + (tw if md != 'move' else 0)
        pts = line((at(cr, 0.84), b), (cr.x1 + 2, y0)) + line((cr.x1 + 2, y0), (tipx - 3, yy))
        for i, (x, y) in enumerate(pts):
            cr.extra += [(x, y, A(chel_c[0])), (x, y + 1, A(chel_c[1]))]
            if joints and i in joints: cr.extra.append((x, y, A(joints_c)))
        cr.extra += [(tipx - 2, yy, A(chel_c[0])), (tipx - 1, yy, A(chel_c[0])), (tipx, yy, A(chel_c[2])),
                     (tipx - 2, yy + 1, A(chel_c[1])), (tipx - 1, yy + 1, A(chel_c[2]))]
    if extra: extra(cr, st, tw)
    for i, u in enumerate(legs_u):                                                                    # walking legs, sweep back
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1, H - 3)) + line((x - 1, H - 3), (x - 2 + dx, H - 1)):
            cr.extra.append((p[0], p[1], A(leg, 230)))
    for i, u in enumerate((0.18, 0.3, 0.42)):                                                         # swimmerets beating
        x = at(cr, u); bb = cr.prof[x][1]
        k = ([0, 1, 0, -1][f] + i) % 2 if md == 'move' else 0
        cr.extra += [(x - k, bb + 1, A(leg, 200)), (x - 1 - k, bb + 2, A(leg, 170))]
    fan = {}
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for i in range(fan_n):
        for y in range(yc - 1 - i // 2, yc + 2 + i // 2):
            fan[(cr.x0 - i, y + (tw if i > 2 and md == 'move' else 0))] = 1.0
    fins = [dict(px=fan, col=(0, 0, 0))]
    fins[0]['fx'] = dict(col=C(*body_c), tip=C(body_c[0] + 4, body_c[1], body_c[2]), rays='lines', every=2, ray_dl=6, rim='none',
                         alpha=(224, 204))
    im = cr.render(fins)
    if alpha < 255:                                                                                   # see-through body
        px = im.load()
        for y in range(H):
            for x in range(W):
                r, g, b_, a = px[x, y]
                if a: px[x, y] = (r, g, b_, min(a, alpha))
    return im


# cherabin 56x18 (Macrobrachium spinipes / rosenbergii; northern rivers): a big prawn, olive-grey and slightly see-through, the
# abdomen strongly arched, a LONG ROSTRUM rising forward with a row of teeth, and very LONG THIN BLUE CLAWS held forward along the
# floor, orange joints on them.
def cherabin(f, md='move'):
    return prawn(f, md, 56, 18, 8, 38,
                 top=[(0, 10.6), (0.12, 9.2), (0.28, 7.2), (0.4, 6.4), (0.5, 6.8), (0.6, 7.6), (0.85, 7.8), (0.95, 8.6), (1, 10)],
                 bot=[(0, 12.4), (0.15, 13), (0.35, 13.4), (0.6, 13), (0.9, 12.8), (1, 11.6)],
                 body_c=(56, 16, 100), leg=C(38, 14, 95), ant=C(44, 12, 95),
                 rostrum=[(1, 0), (2, 0), (3, -1), (4, -1), (5, -2), (6, -2), (7, -3)], teeth=[(2, -1), (4, -2)],
                 chel=True, chel_c=(C(48, 34, 255), C(32, 30, 260), C(60, 40, 55)), joints=(4, 11))


# glass shrimp 30x12 (Paratya australiensis; weedy billabongs): a tiny SEE-THROUGH prawn, a short rostrum, a small arch, faint
# brown lines and orange flecks along the side, thin legs; no big claws.
def glass_shrimp(f, md='move'):
    return prawn(f, md, 30, 12, 6, 22,
                 top=[(0, 6.6), (0.25, 4.8), (0.42, 4.2), (0.6, 4.8), (0.9, 5.2), (1, 6.4)],
                 bot=[(0, 8), (0.4, 8.6), (0.9, 8.4), (1, 7.6)],
                 body_c=(76, 6, 100), leg=C(56, 8, 90), ant=C(60, 8, 90), rostrum=[(1, 0), (2, 0), (3, -1)],
                 stripe=C(54, 32, 55), alpha=215, seg=(0.15, 0.3, 0.45))


# ------------------------------------------------------------------------------------------------ tadpole shrimp 32x10
# photos (Triops australiensis; ephemeral claypans and billabongs): a flat SHIELD carapace over the front two thirds, olive-brown
# with a darker rim and the two eyes close together on top near the front; under the shield a FRINGE of many small legs beating
# in waves; a narrow segmented abdomen behind, ending in TWO LONG THIN TAIL FILAMENTS.
def tadpole_shrimp(f, md='move'):
    W, H = 32, 10; floor = H - 1
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    ph = [0, 1, 0, 2][f] if md == 'move' else [0, 0, 1, 0][f]
    sw = [0, 1, 0, -1][f] if md == 'move' else [0, 0, 1, 0][f]
    pal = dict(ol=C(26, 14, 95), lit=C(56, 24, 98), base=C(48, 26, 96), deep=C(40, 24, 94), rim=C(62, 18, 98),
               leg=C(52, 24, 70), tail=C(44, 20, 92), seg=C(32, 18, 92))

    def put(x, y, c, a=255):
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c, a)
    for x in range(14, 29):                                                                           # the leg fringe
        for y in (floor - 1, floor):
            if (x + ph + (y - floor)) % 3 != 0: put(x, y, pal['leg'], 220 if y == floor else 240)
    for x in range(3, 15):                                                                            # the segmented abdomen
        th = 2 if x > 7 else 1
        y0 = 6 + (1 if x < 9 else 0)
        for d in range(th): put(x, y0 + d, pal['seg'] if (x % 2 == 0 and th == 2) else pal['tail'])
    for p in line((3, 7), (0, 5 - sw)): put(p[0], p[1], pal['tail'], 210)                         # two tail filaments
    for p in line((3, 7), (0, 8 + max(0, sw))): put(p[0], p[1], pal['tail'], 190)
    x0, x1, xc = 11, 30, 23
    for x in range(x0, x1 + 1):                                                                       # the shield
        r = (x - xc) / ((x1 - xc) if x >= xc else (xc - x0))
        ty = int(round(7 - 4.6 * max(0.0, 1 - r * r) ** 0.6))
        by = 7 if x > x0 + 1 else 6
        for y in range(ty, by + 1):
            c = pal['ol'] if y == ty else pal['lit'] if y == ty + 1 else pal['rim'] if y == by else \
                pal['base'] if y < ty + (by - ty) * 0.6 else pal['deep']
            put(x, y, c)
    put(26, 2, EYE_K); put(27, 2, EYE_K)                                                              # the eyes on top
    for (x, y) in ((16, 5), (19, 4), (21, 5), (23, 4)): put(x, y, pal['deep'])                       # faint shield marks
    for (x, y) in ((14, 5), (18, 5), (20, 6), (22, 6), (25, 5), (27, 4), (17, 6), (24, 3)):          # 27 Nov audit: mottling
        if px[x, y][3] and px[x, y][:3] != tuple(int(v) for v in pal['ol']): put(x, y, C(58, 22, 96) if (x + y) % 2 else C(40, 22, 94))
    for x in range(14, 29, 4):                                                                        # the leg fringe in two tones
        if px[x, floor][3]: put(x, floor, C(44, 22, 70), 220)
    return im


# ------------------------------------------------------------------------------------------------ notopala river snail 24x16
# photos (Notopala sublineata, a viviparid of inland rivers): a smooth CONICAL shell with rounded whorls and deep sutures, a
# moderately tall spire, olive- to red-brown with thin DARK SPIRAL LINES, a round aperture with a horny operculum; a grey foot,
# short tentacles.  Differs from pila (a globe with a low spire) and elimia (a tall ribbed turret).
def notopala(f, md='move'):
    W, H = 24, 16
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    creep = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    fr = [C(66, 6, 80), C(58, 6, 80), C(50, 6, 78), C(38, 6, 76)]
    sole = {}
    for x in range(3, 20 + creep):
        for y in (13, 14, 15):
            if (x == 3 and y == 13) or (x == 19 + creep and y == 13): continue
            sole[(x, y)] = fr[0] if y == 13 else fr[1] if y == 14 else fr[2]
    for (x, y) in [(16, 12), (17, 12), (18, 12), (18, 11), (19, 11), (19, 12)]:
        sole[(x + creep, y)] = fr[0] if y == 11 else fr[1]
    for (x, y), c in sole.items():
        edge = any((x + a, y + b) not in sole for a, b in ((1, 0), (-1, 0), (0, -1)))
        px[x, y] = A(fr[3] if (edge and y < 15) else c)
    px[19 + creep, 11] = A(EYE_K)
    for p in line((20 + creep, 11), (22, 8 + tw)):
        if 0 <= p[0] < W and 0 <= p[1] < H: px[p] = A(fr[2], 230)
    whorls = [(10.0, 8.4, 6.0, 4.6), (7.0, 4.6, 3.8, 2.9), (5.0, 2.2, 2.2, 1.8), (3.8, 0.9, 1.1, 1.0)]
    Ls = [60, 53, 46, 39, 32]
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
        below = shell.get((x, y + 1))
        suture = below is not None and below[1] < w
        line_ = (w == 0 and y in (7, 10) or w == 1 and y == 4) and not edge
        L = Ls[k] - (16 if (edge or suture) else 0) - (16 if line_ else 0)
        px[x, y] = A(C(max(16, L), 24, 75))
    for (x, y) in [(14, 10), (15, 10), (15, 11), (14, 11), (13, 12)]: px[x, y] = A(C(22, 12, 60))      # aperture / operculum
    return im


SPECIES = {
    'bb_cherabin_move_56x18_4f.png': (cherabin, 56, 18, 2),
    'bb_cherax_destructor_move_46x18_4f.png': (yabby, 46, 18, 2),
    'bb_redclaw_crayfish_move_52x18_4f.png': (redclaw, 52, 18, 2),
    'bb_glass_shrimp_move_30x12_4f.png': (glass_shrimp, 30, 12, 2),
    'bb_tadpole_shrimp_move_32x10_4f.png': (tadpole_shrimp, 32, 10, 2),
    'bb_notopala_river_snail_move_24x16_4f.png': (notopala, 24, 16, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
