"""Remake v3, cold water batch 6 (bottom fish, 'move' sheets: rows move + idle, the lowest pixel on the last row): red gurnard,
monkfish, atlantic halibut, thornback ray, sea raven, shorthorn sculpin, montagu's sea snail, black goby, radiated shanny.
Rendering: volume.py; fins by paired.py (floor=True); pectoral fans over the flank (finkit.pectoral_over).  Every body TRACED from
photos (rule A) and compared with the approved bottom fish (uc5 gobies / rockfish, ms bullhead, bb whipray): the red gurnard WALKS on
three free pectoral rays; the monkfish is a huge flat head with a lure, leaning on arm-like pectorals; the halibut lies FLAT on the
floor (Khoi 26 Nov), a thin lens with both eyes on top and a rippling fringe; the thornback ray is a RHOMBOID wedge with a pointed
snout and a thorny tail (not the round bb whipray lens) - its body stays still and only the belly undulates (rule J); the sea raven
is ragged and prickly with a notched dorsal, the shorthorn sculpin smooth and flat-headed with cheek spines; the sea snail a soft
tadpole; the black goby stocky and dark; the shanny long with a dark dorsal blotch.  No mouths (rule G).
Photos: Wikimedia Commons / iNaturalist / FishBase / Seasearch (26 Nov 2026).
usage: python remake_v3_cw6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_c import line
from remake_v3_cs7 import amp
from remake_v3_cs8 import gait
from remake_v3_fs2 import vbar, fx
from remake_v3_ms5 import ripple
from remake_v3_uc5 import goby, blotch

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def fin_d(col, tip, **kw):
    d = dict(col=col, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(215, 195)); d.update(kw); return d


# ------------------------------------------------------------------------------------------------ red gurnard 44x18
# photos (Chelidonichthys cuculus): a tapering body behind a STEEP, BONY, ARMOURED HEAD with a straight sloping profile; BRIGHT RED,
# paler below, a row of tall plates along the lateral line; two dorsals (the first spiny), BIG WING-like PECTORALS, and the lowest
# three pectoral rays FREE, used as LEGS to walk on the floor.
def red_gurnard(f, md='move'):
    W, H = 44, 18
    cr = Creature(W, H)
    outline(cr, 6, 38, top=[(0, 9), (0.2, 8.4), (0.5, 6.8), (0.72, 6), (0.84, 6.2), (0.95, 8.4), (1, 10.6)],
            bot=[(0, 10.6), (0.2, 11.6), (0.5, 13), (0.75, 13.4), (0.92, 13.2), (1, 11.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (78, 20, 40) if v > 0.76 else (54, 52, 30))
    V.mark([(x, ypos(cr, x, 0.4)) for x in range(at(cr, 0.08), at(cr, 0.78), 2)], fixed=C(70, 34, 40))   # lateral plates
    V.mark([(x, ypos(cr, x, 0.2 + 0.12 * ((x // 2) % 2))) for x in range(at(cr, 0.82), at(cr, 0.98))], dk=-2)   # bony head ridges
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 30, 60))
    b, fl = amp(f, md)
    st, tw = gait(f, md)
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 10, 5, C(58, 40, 30), rim=C(48, 30, 230), a=225, flap=fl)
    for i, dx in enumerate((0, 2, 4)):                                                               # three free rays = walking legs
        x = xp + 1 - dx; d = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1 + d, H - 1)):
            cr.extra.append((p[0], p[1], A(C(70, 30, 40))))
    fins = [fp.tail(cr, 5, 4, 'emarginate', bend=b * 0.6),
            fp.spiny(cr, 0.58, 0.76, 4, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.12, 0.54, 3, 'low', lean=0.4, flut=fl * 0.5),
            fp.edge(cr, 0.12, 0.52, 2.5, 'low', up=False, lean=0.4, flut=-fl * 0.5)]
    fx(fins, *[fin_d(C(56, 44, 30), C(64, 38, 30))] * 4)
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False))
    return _floor(im)


def _floor(im):
    """move sheets: make sure the lowest pixel sits on the last row (shift down if the art ends higher)"""
    W, H = im.size; bb = im.getbbox()
    if bb and bb[3] < H:
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(im, (0, H - bb[3])); return out
    return im


# ------------------------------------------------------------------------------------------------ monkfish 56x20
# photos (Lophius piscatorius): a HUGE, broad, FLATTENED HEAD half the length, the body tapering fast to a short tail; MOTTLED brown
# and olive with a FRINGE of small skin TABS along the head edge, small eyes on top; the FISHING ROD (the first dorsal spine) on the
# snout with a fleshy flap, two more spines behind it, a soft second dorsal; ARM-LIKE PECTORALS it leans and walks on.
def monkfish(f, md='move'):
    W, H = 56, 20
    cr = Creature(W, H)
    outline(cr, 6, 50, top=[(0, 14), (0.2, 13), (0.45, 11.4), (0.6, 10), (0.78, 9.6), (0.92, 10.6), (1, 13.6)],
            bot=[(0, 15.4), (0.2, 16.4), (0.45, 18), (0.7, 18.6), (0.9, 18.6), (1, 16.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (60, 14, 70) if v > 0.8 else (42, 18, 75))
    V.mark(dots(cr, 0.04, 0.96, 0.05, 0.7, 3, 2, jit=1, seed=261), dk=-2)
    V.mark(dots(cr, 0.3, 0.9, 0.1, 0.6, 5, 3, jit=1, seed=262), fixed=C(56, 18, 80))
    V.apply(); finish(cr)
    b, fl = amp(f, md); st, tw = gait(f, md)
    xe = at(cr, 0.84); cr.extra += [(xe, cr.prof[xe][0] - 1, A(C(34, 14, 70))), (xe, cr.prof[xe][0], A(EYE_K))]
    for x in range(at(cr, 0.56), cr.x1 + 1, 2):                                                      # skin tabs along the head edge
        cr.extra.append((x, cr.prof[x][1] + 1, A(C(48, 16, 75), 220)))
    xr = at(cr, 0.97); yr = cr.prof[xr][0]
    rod = line((xr, yr - 1), (xr + 2, yr - 6 - tw))
    for p in rod: cr.extra.append((p[0], p[1], A(C(52, 14, 70))))                                    # the fishing rod and its lure
    lx, ly = rod[-1]; cr.extra += [(lx + 1, ly, A(C(80, 20, 70))), (lx + 1, ly + 1, A(C(70, 22, 70)))]
    for u in (0.86, 0.8):
        x = at(cr, u); cr.extra += [(x, cr.prof[x][0] - 1, A(C(40, 16, 70))), (x, cr.prof[x][0] - 2, A(C(40, 16, 70)))]
    xp = at(cr, 0.58)
    for p in line((xp, cr.prof[xp][1] - 2), (xp - 3 + st, H - 1)) + line((xp - 1, cr.prof[xp][1] - 2), (xp - 4 + st, H - 1)):
        cr.extra.append((p[0], p[1], A(C(46, 18, 75))))                                              # arm-like pectoral leaning down
    fins = [fp.tail(cr, 5, 4, 'truncate', bend=b * 0.5),
            fp.edge(cr, 0.14, 0.32, 3, 'rounded', lean=0.5, flut=fl),
            fp.edge(cr, 0.1, 0.26, 2.5, 'rounded', up=False, lean=0.5, flut=-fl)]
    fx(fins, *[fin_d(C(44, 18, 75), C(52, 16, 75))] * 3)
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False)))


# ------------------------------------------------------------------------------------------------ atlantic halibut 60x12
# photos (Hippoglossus hippoglossus): the biggest flatfish LYING FLAT on the floor eyed side up (Khoi 26 Nov: flat on the bottom,
# not the old top-down oval): seen from the side a THIN LENS, plain dark OLIVE-BROWN on top with faint paler mottling, the blind side a
# WHITE edge underneath; BOTH EYES bulging on top near the front; the long dorsal and anal fins as a FRINGE all along, rippling; a
# concave tail.
def atlantic_halibut(f, md='move'):
    """v2 (Khoi chose 'flat on the floor'; a 3 px side lens read as a log): seen slightly from above, as the bw stingray ref - a long
    low OVAL lens lying on the floor, eyed side up, the dorsal / anal fringe rippling along its upper rim, the white blind side only a
    thin edge on the floor."""
    W, H = 60, 14
    cr = Creature(W, H)
    outline(cr, 8, 56, top=[(0, 9.4), (0.12, 7.6), (0.35, 5.8), (0.6, 5.4), (0.82, 5.8), (0.94, 7), (1, 9.4)],
            bot=[(0, 11), (0.12, 12), (0.4, 12.6), (0.85, 12.6), (0.96, 12), (1, 11)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)                            # 27 Nov audit: house volume
    V.fill(lambda x, y, u, v: (84, 4, 90) if y >= cr.prof[x][1] else ((46, 16, 95) if v < 0.5 else (42, 16, 95)))
    V.mark(dots(cr, 0.06, 0.9, 0.08, 0.7, 4, 2, shape=((0, 0), (1, 0)), jit=2, seed=263), dk=2)   # marbling as value steps
    V.mark(dots(cr, 0.1, 0.86, 0.12, 0.65, 6, 3, jit=2, seed=271), dk=-3)
    V.apply(); finish(cr)
    for u in (0.92, 0.87):                                                                           # both eyes on top, near the front
        x = at(cr, u); t = cr.prof[x][0]
        cr.extra += [(x, t - 1, A(C(26, 12, 95))), (x + 1, t - 1, A(C(26, 12, 95))), (x, t, A(EYE_K)), (x + 1, t, A(C(70, 30, 85)))]
    b, fl = amp(f, md)
    fins = [fp.tail(cr, 6, 4, 'emarginate', bend=b * 0.4),
            ripple(cr, f, 0.06, 0.86, 1.6, 0.8, waves=2.4)]
    fx(fins, fin_d(C(36, 14, 95), C(44, 14, 95)), dict(col=C(36, 14, 95), tip=C(48, 12, 95), rays='lines', alpha=(228, 210)))
    return _floor(cr.render(fins))


# ------------------------------------------------------------------------------------------------ thornback ray 56x14
# photos (Raja clavata): a RHOMBOID disc - a POINTED SNOUT and angular wing tips - with a raised middle; BROWN with CREAM SPOTS and
# dark marbling; a row of HOOKED THORNS down the middle of the back onto the tail; a THICK tail (not a whip) with TWO SMALL DORSAL
# fins near its end and a tiny tail fin.  Body still, only the belly undulates (rule J, as the bb whipray).
def thornback_ray(f, md='move'):
    W, H = 56, 14
    floor = H - 1 - 2
    x0, x1, xc = 18, 53, 36
    pal = dict(ol=C(24, 16, 60), lit=C(58, 24, 70), base=C(46, 24, 65), deep=C(38, 22, 62), under=C(70, 10, 75), edge=C(34, 16, 62))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()

    def put(x, y, c, a=255):
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c, a)
    ph = ([0, 1, 0, -1] if md == 'move' else [0, 0.5, 0, -0.5])[f] * math.pi / 2
    sway = ([0, 1, 0, -1] if md == 'move' else [0, 0, 1, 0])[f]
    tops = {}
    for x in range(x0, x1 + 1):                                                                      # a wedge: straight flanks
        r = (x - xc) / ((x1 - xc) if x >= xc else (xc - x0))
        h = 5.6 * (1 - abs(r)) ** (0.8 if x >= xc else 0.9)
        ty = int(round(floor - 0.6 - h)); by = floor if abs(r) < 0.85 else floor - 1
        tops[x] = ty
        for y in range(ty, by + 1):
            c = pal['ol'] if y == ty else pal['lit'] if y == ty + 1 else pal['edge'] if y == by else pal['under'] if y == by - 1 else (pal['base'] if y < ty + (by - ty) * 0.55 else pal['deep'])
            put(x, y, c)
        env = min(1.0, (x - x0) / 5.0, (x1 - x) / 5.0)
        n = int(round(max(0.0, env) * (1 + math.sin(2 * math.pi * (x - x0) / 14.0 + ph))))
        if n > 0 and by - ty > 1:
            for y in range(by, by + n): put(x, y, pal['under'])
            put(x, by + n, pal['edge'])
    random.seed(264)
    for _ in range(12):                                                                              # cream spots and dark marbling
        x = random.randint(x0 + 4, x1 - 6); y = tops[x] + random.randint(2, 3)
        put(x, y, C(80, 20, 85) if random.random() < 0.5 else C(26, 16, 60))
    for x in range(x0 + 2, xc + 8, 3): put(x, tops[x] - 1, C(80, 14, 80))                            # hooked thorns down the back
    xe = 44; put(xe, tops[xe] - 1, EYE_K); put(xe + 1, tops[xe + 1], pal['ol'])
    for x in range(x0, 3, -1):                                                                       # the thick thorny tail
        t = (x0 - x) / (x0 - 4)
        y = int(round(floor - 2 - (1 + sway) * t ** 1.5)); th = 2 if x > 8 else 1
        for d in range(th): put(x, y + d, pal['base'] if d == 0 else pal['deep'])
        if x % 3 == 0: put(x, y - 1, C(80, 14, 80))
    for xx in (12, 8):                                                                               # two small dorsals near the end
        y = int(round(floor - 2 - (1 + sway) * ((x0 - xx) / (x0 - 4)) ** 1.5))
        put(xx, y - 1, pal['base'], 220); put(xx - 1, y - 1, pal['base'], 220); put(xx - 1, y - 2, pal['base'], 200)
    y = int(round(floor - 2 - (1 + sway))); put(3, y, pal['base'], 220); put(3, y + 1, pal['base'], 200)
    return _floor(im)


# ------------------------------------------------------------------------------------------------ sea raven 42x20
# photos (Hemitripterus americanus): a ROUGH, PRICKLY sculpin, a big head covered in RAGGED FLESHY TABS (on the head, over the eye and
# under the chin), a TALL RAGGED first dorsal with a NOTCHED edge; mottled RED-BROWN to yellowish with darker blotches; big fan
# pectorals.
def sea_raven(f, md='move'):
    W, H = 42, 20
    cr = Creature(W, H)
    outline(cr, 6, 37, top=[(0, 12.4), (0.2, 11.4), (0.5, 9.6), (0.72, 8.8), (0.86, 9), (0.96, 10.6), (1, 12.6)],
            bot=[(0, 14.2), (0.2, 15.6), (0.45, 17.6), (0.7, 18.2), (0.92, 17.6), (1, 15)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (66, 30, 70) if v > 0.8 else (48, 36, 45))
    blotch(cr, V, 12, 0.04, 0.94, 0.05, 0.75, C(32, 26, 40), 265)
    V.mark(dots(cr, 0.1, 0.9, 0.1, 0.7, 4, 3, jit=1, seed=266), fixed=C(62, 30, 70))
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(62, 30, 70))
    b, fl = amp(f, md)
    xp = at(cr, 0.72); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 8, 5, C(52, 32, 50), rim=C(66, 30, 70), a=220, flap=fl)
    fins = [fp.tail(cr, 5, 4.5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.52, 0.82, 7, every=2, valley=0.35, lean=0.2),
            fp.edge(cr, 0.14, 0.46, 4, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.14, 0.42, 3, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, fin_d(C(46, 34, 45), C(56, 30, 50), bands=(C(30, 24, 40), 2)), *[fin_d(C(50, 32, 45), C(58, 28, 50))] * 3)
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False))
    px = im.load(); tab = A(C(56, 30, 55))
    for u in (0.9, 0.84, 0.78, 0.96):                                                                # ragged fleshy tabs on the head
        x = at(cr, u); y = cr.prof[x][0] - 1
        if px[x, y][3] == 0: px[x, y] = tab
        if u in (0.84, 0.96) and px[x, y - 1][3] == 0: px[x, y - 1] = tab
    xc = at(cr, 0.96); yb = cr.prof[xc][1] + 1
    if yb < H and px[xc, yb][3] == 0: px[xc, yb] = tab                                               # chin tab
    return _floor(im)


# ------------------------------------------------------------------------------------------------ shorthorn sculpin 40x16
# photos (Myoxocephalus scorpius): a SMOOTH, scaleless sculpin with a BROAD FLAT HEAD and SHORT SPINES on the gill cover, the body
# tapering fast; DARK BROWN and olive with PALE SADDLES and a pale-spotted belly; two dorsals, BIG FAN PECTORALS banded dark.
def shorthorn_sculpin(f, md='move'):
    W, H = 40, 16
    cr = Creature(W, H)
    outline(cr, 6, 35, top=[(0, 10.4), (0.2, 9.6), (0.5, 8.2), (0.72, 7.6), (0.88, 7.6), (0.97, 8.6), (1, 10.6)],
            bot=[(0, 11.8), (0.2, 12.8), (0.45, 14.2), (0.7, 14.8), (0.92, 14.6), (1, 12.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (72, 16, 80) if v > 0.78 else (36, 18, 90))
    for u in (0.16, 0.36, 0.56): V.mark(vbar(cr, u, 0.0, 0.5, w=2), fixed=C(58, 16, 85))             # pale saddles
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 18, 85))
    b, fl = amp(f, md)
    xg = at(cr, 0.76); cr.extra += [(xg + 1, cr.prof[xg][0] + 2, A(C(28, 16, 90))), (xg, cr.prof[xg][0] + 2, A(C(28, 16, 90)))]
    cr.extra += [(xg - 1, cr.prof[xg][0] + 1, A(C(70, 10, 80)))]                                     # the short cheek spine
    xp = at(cr, 0.7); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 8, 4, C(40, 18, 90), rim=C(62, 14, 85), a=225, flap=fl)
    fins = [fp.tail(cr, 4, 3.5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.54, 0.72, 3.5, every=2, valley=0.55, lean=0.3),
            fp.edge(cr, 0.14, 0.5, 3.5, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.14, 0.44, 2.5, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, *[fin_d(C(40, 18, 90), C(56, 14, 85), bands=(C(24, 14, 90), 2))] * 4)
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False)))


# ------------------------------------------------------------------------------------------------ montagu's sea snail 30x12
# photos (Liparis montagui): a small soft TADPOLE - a ROUND head and a body tapering to the tail, loose jelly-like skin; REDDISH-BROWN
# to yellowish with fine dark specks; a long soft dorsal and anal running back to (not joined with) a small rounded tail; it rests on
# its belly sucker.
def montagus_sea_snail(f, md='move'):
    W, H = 30, 12
    cr = Creature(W, H)
    outline(cr, 5, 26, top=[(0, 8.2), (0.3, 7.4), (0.6, 5.6), (0.8, 4.6), (0.92, 4.8), (1, 6.8)],
            bot=[(0, 9.2), (0.3, 10), (0.6, 11), (0.85, 11.2), (0.96, 10.6), (1, 9)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (70, 26, 60) if v > 0.76 else (56, 34, 50))
    V.mark(dots(cr, 0.06, 0.94, 0.05, 0.7, 2, 2, jit=1, seed=267), dk=-2)
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 2, C(60, 30, 50))
    b, fl = amp(f, md)
    fins = [fp.tail(cr, 3, 3, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.6, 2.5, 'low', lean=0.4, flut=fl),
            fp.edge(cr, 0.06, 0.44, 2, 'low', up=False, lean=0.4, flut=-fl)]
    fx(fins, *[fin_d(C(58, 30, 50), C(66, 26, 55), alpha=(200, 180))] * 3)
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False, pect_u=0.74, pect_v=0.6)))


# ------------------------------------------------------------------------------------------------ black goby 34x14
# photos (Gobius niger): a STOCKY dark goby, a broad head with the eyes high; BROWN-BLACK mottled darker with faint pale flecks; a
# TALL first dorsal (males: the spines longer) with a dark spot at its FRONT TOP, a long second dorsal, a rounded tail.
def black_goby(f, md='move'):
    def marks(cr, V):
        blotch(cr, V, 8, 0.04, 0.9, 0.1, 0.8, C(18, 10, 60), 268)
        V.mark(dots(cr, 0.1, 0.85, 0.2, 0.6, 4, 3, jit=1, seed=269), fixed=C(48, 12, 70))
    return goby(f, md, 34, 14, 6, 31, top=[(0, 9.8), (0.2, 8.8), (0.5, 7), (0.74, 6.4), (0.9, 6.6), (1, 8.6)],
                bot=[(0, 11), (0.2, 12), (0.4, 12.6), (0.9, 12.6), (1, 11.4)],
                base=((28, 10, 65), (34, 10, 65), (52, 8, 70)), marks=marks, eye_u=0.86,
                d1=(0.56, 0.72, 6), d2=(0.14, 0.48, 4), anal=(0.14, 0.4, 3), tail=(5, 4), pect=(0.72, 6, 4),
                fin_c=C(30, 10, 65), d1_c=(C(28, 10, 65), C(14, 8, 60)))


# ------------------------------------------------------------------------------------------------ radiated shanny 38x12
# photos (Ulvaria subbifurcata): an ELONGATED prickleback, L/D ~6, a blunt head; BROWN mottled with darker blotches, DARK BARS
# RADIATING down and back from the eye, a pale belly; ONE long spiny dorsal with a DARK OVAL BLOTCH at its front, a long anal, a
# rounded tail.
def radiated_shanny(f, md='move'):
    W, H = 38, 12
    cr = Creature(W, H)
    outline(cr, 5, 34, top=[(0, 7.8), (0.2, 7), (0.5, 5.8), (0.8, 5.4), (0.93, 5.8), (1, 7.4)],
            bot=[(0, 9), (0.2, 9.8), (0.45, 11), (0.85, 11.2), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (70, 16, 75) if v > 0.76 else (48, 22, 70))
    blotch(cr, V, 9, 0.04, 0.82, 0.05, 0.65, C(30, 18, 60), 270)
    xe = at(cr, 0.9)
    for dx, dy in ((-1, 1), (-2, 2), (1, 1), (1, 2)):                                                # bars radiating from the eye
        V.mark([(xe + dx, ypos(cr, xe, 0.35) + dy)], fixed=C(24, 14, 60))
    V.apply(); finish(cr)
    cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 20, 70))
    b, fl = amp(f, md)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.06, 0.82, 3, every=2, valley=0.65, lean=0.3),
            fp.edge(cr, 0.06, 0.5, 2.5, 'low', up=False, lean=0.4, flut=-fl)]
    fx(fins, *[fin_d(C(46, 20, 70), C(56, 18, 70))] * 3)
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False, pect_u=0.78, pect_v=0.6))
    px = im.load(); xd = at(cr, 0.76)                                                                # dark oval blotch on the dorsal front
    for dx in range(3):
        for k in (1, 2):
            y = cr.prof[xd + dx][0] - k
            if 0 <= y < H and px[xd + dx, y][3]: px[xd + dx, y] = A(C(16, 10, 60))
    return _floor(im)


SPECIES = {
    'cw_red_gurnard_move_44x18_4f.png': (red_gurnard, 44, 18, 2),
    'cw_monkfish_move_56x20_4f.png': (monkfish, 56, 20, 2),
    'cw_atlantic_halibut_move_60x14_4f.png': (atlantic_halibut, 60, 14, 2),
    'cw_thornback_ray_move_56x14_4f.png': (thornback_ray, 56, 14, 2),
    'cw_sea_raven_move_42x20_4f.png': (sea_raven, 42, 20, 2),
    'cw_shorthorn_sculpin_move_40x16_4f.png': (shorthorn_sculpin, 40, 16, 2),
    'cw_montagus_sea_snail_move_30x12_4f.png': (montagus_sea_snail, 30, 12, 2),
    'cw_black_goby_move_34x14_4f.png': (black_goby, 34, 14, 2),
    'cw_radiated_shanny_move_38x12_4f.png': (radiated_shanny, 38, 12, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
