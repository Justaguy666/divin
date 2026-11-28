"""Remake v3, marsh swamp batch 2 (sunfish and small spiny fish): okefenokee pygmy sunfish, blackbanded sunfish, bluespotted sunfish,
pumpkinseed, ninespine stickleback, three-spined stickleback, ruffe.  Rendering: volume.py, checked against
creature_style_standard.md; fins by paired.py.  Shape, pattern, fins from photos (Wikimedia Commons / iNaturalist / FishBase /
NANFA, 25 Nov 2026); render refs: cs redbreast / spotted sunfish, fs longear sunfish (approved v3 sunfish), pf german blue ram.
Sizes trimmed: pygmy 30x24 -> 28x20, blackbanded / bluespotted 36x30 -> 34x28, pumpkinseed 42x30 -> 40x30, sticklebacks -> 32x18 /
32x20, ruffe 38x24 -> 36x22.
usage: python remake_v3_ms2.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge
from remake_v3_cs3 import rows


def disc(cr, W, H, L, depth, yc):
    body(cr, W, H, L=L, depth=depth, m=0.5, ped=0.3, snout=0.3, top_k=0.56, a_tail=1.6, a_head=1.7, bot_tail=1.6, bot_head=1.8, yc=yc)
    narrow_mouth(cr, 3)


def sun_fins(cr, f, tail=(6, 6, 'rounded'), spiny=(0.44, 0.74, 4.5), soft=(0.2, 0.46, 5.5), anal=(0.16, 0.36, 5), pelv=(0.64, 5)):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], tail[2], bend=b * 0.7),
            fp.spiny(cr, spiny[0], spiny[1], spiny[2], every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, soft[0], soft[1], soft[2], 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, pelv[0], pelv[1], width=3, angle=38, flut=FL[f])]


# ------------------------------------------------------------------------------------------------ okefenokee pygmy sunfish 28x20
# photos (Elassoma okefenokee; breeding males, Okefenokee swamp): a TINY stubby fish, L/D ~3, a rounded tail, ONE dorsal (a few
# spines then soft rays); the breeding male nearly BLACK-BLUE with iridescent BLUE spangles and faint bars, blue-edged fins; a
# small eye with a dark bar under it.
def okefenokee_pygmy_sunfish(f):
    W, H = 28, 20
    cr = Creature(W, H)
    body(cr, W, H, L=20, depth=7.5, m=0.5, ped=0.42, snout=0.4, top_k=0.54, a_tail=1.5, a_head=1.7, bot_tail=1.5, bot_head=1.7, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank = (36, 14, 270), (42, 16, 265)
    V.fill(lambda x, y, u, v: back if v < 0.3 else flank)
    V.mark(dots(cr, 0.1, 0.84, 0.2, 0.8, 2, 2, seed=71), fixed=C(62, 30, 235))                       # blue spangles
    for u in (0.2, 0.4, 0.6): V.mark(vbar(cr, u, 0.1, 0.9), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(40, 14, 260))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.2, 0.52, 3.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 3, 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.6, 3, width=2, angle=40, flut=FL[f])]
    fx(fins, *[dict(col=C(40, 14, 265), tip=C(60, 28, 235), tip_from=0.7, alpha=(222, 206)) for _ in range(4)])
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ blackbanded sunfish 34x28
# photos (Enneacanthus chaetodon; blackwater ponds): a small DEEP disc, L/D ~2; pale silvery-tan with SIX bold BLACK vertical BANDS
# (the first through the eye, the third into the dorsal), the front of the dorsal black, the first rays of the pelvics ORANGE-RED.
def blackbanded_sunfish(f):
    W, H = 34, 28
    cr = Creature(W, H)
    disc(cr, W, H, 24, 14, 14)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (80, 10, 80) if v < 0.7 else (84, 8, 80))
    for k, u in enumerate((0.04, 0.22, 0.4, 0.58, 0.74, 0.9)):                                        # six black bands
        V.mark(vbar(cr, u, 0.0, 1.0, w=2 if k in (2, 3) else 1), fixed=C(20, 6, 80))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(40, 30, 50))
    fins = sun_fins(cr, f, tail=(5, 6, 'rounded'), spiny=(0.42, 0.72, 4.5), soft=(0.18, 0.44, 5.5), anal=(0.14, 0.36, 5))
    fx(fins, dict(col=C(76, 8, 80), tip=C(80, 6, 80)), dict(col=C(20, 6, 80), tip=C(70, 8, 80), tip_from=0.5),
       dict(col=C(74, 8, 80), tip=C(80, 6, 80), spots=(C(30, 8, 80), 2, 2, 1)), dict(col=C(74, 8, 80), tip=C(80, 6, 80)),
       dict(col=C(66, 10, 80), tip=C(70, 8, 80), rays='none', lead=C(56, 50, 36)))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ bluespotted sunfish 34x28
# photos (Enneacanthus gloriosus; weedy ponds): a small deep sunfish, L/D ~2.2, a rounded tail; DARK olive-brown with ROWS of
# iridescent BLUE-SILVER SPOTS over the flank, cheek and fins, a dark ear spot, faint dark bars; fins dusky with blue dots.
def bluespotted_sunfish(f):
    W, H = 34, 28
    cr = Creature(W, H)
    disc(cr, W, H, 24, 13, 14)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (40, 16, 100) if v < 0.3 else (46, 16, 95))
    V.mark(dots(cr, 0.08, 0.92, 0.14, 0.86, 3, 3, seed=72), fixed=C(72, 26, 215))                  # blue-silver spots
    for u in (0.24, 0.44, 0.64): V.mark(vbar(cr, u, 0.1, 0.8), dk=-1)
    x = at(cr, 0.78); y = ypos(cr, x, 0.4); V.mark([(x, y), (x - 1, y), (x, y + 1)], fixed=C(14, 4, 250))   # ear spot
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(46, 30, 40))
    fins = sun_fins(cr, f, tail=(5, 6, 'rounded'))
    sp = (C(70, 24, 215), 2, 2, 1)
    fx(fins, *[dict(col=C(42, 14, 100), tip=C(48, 14, 100), spots=sp) for _ in range(4)], dict(col=C(44, 14, 100), tip=C(48, 14, 100), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ pumpkinseed 40x30
# photos (Lepomis gibbosus; european and american ponds): a deep sunfish, L/D ~2.2; olive-gold flank speckled ORANGE and BLUE-GREEN,
# a bright ORANGE-YELLOW breast and belly, wavy TURQUOISE lines on the cheek, a short black EAR FLAP with a bright RED SPOT at its
# tip; dusky olive fins, the soft dorsal spotted.
def pumpkinseed(f):
    W, H = 40, 30
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=17, m=0.54, ped=0.24, snout=0.24, top_k=0.6, a_tail=1.4, a_head=1.9, bot_tail=1.4, bot_head=1.6, yc=15)
    narrow_mouth(cr, 2)                                                                             # spritesig 27 Nov: own build
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, breast = (54, 26, 110), (62, 30, 90), (74, 56, 72)
    V.fill(lambda x, y, u, v: breast if (u > 0.3 and mixed_edge(x, y, u, v, 0.66)) else (back if v < 0.2 else flank))
    V.mark(dots(cr, 0.08, 0.76, 0.18, 0.66, 3, 3, seed=73), fixed=C(64, 46, 50))                     # orange specks
    V.mark(dots(cr, 0.1, 0.74, 0.24, 0.62, 4, 3, seed=74), fixed=C(60, 26, 190))                     # blue-green specks
    xe = at(cr, 0.8); ye = ypos(cr, xe, 0.38)
    V.mark([(xe - k, ye) for k in range(3)] + [(xe - k, ye + 1) for k in range(2)], fixed=C(14, 4, 250))
    V.mark([(xe - 3, ye), (xe - 2, ye + 1)], fixed=C(52, 60, 32))                                   # red spot at the flap tip
    for k in range(3):
        V.mark([(at(cr, 0.84) + j, ypos(cr, at(cr, 0.84) + j, 0.5 + 0.1 * k) + (j % 2)) for j in range(4)], mat=(60, 30, 200))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(46, 40, 40))
    fins = sun_fins(cr, f, tail=(5, 6.4, 'emarginate'), spiny=(0.48, 0.78, 4), soft=(0.22, 0.5, 6), anal=(0.18, 0.4, 5.4))
    d = C(52, 22, 95)
    fx(fins, dict(col=d, tip=C(58, 20, 95)), dict(col=d, tip=C(58, 20, 95)), dict(col=d, tip=C(58, 20, 95), spots=(C(64, 40, 55), 2, 2, 1)),
       dict(col=C(60, 36, 70), tip=C(64, 32, 72)), dict(col=C(60, 36, 70), tip=C(64, 32, 72), rays='none'))
    return cr.render(paired(cr, fins, f))


def stickle_spines(cr, u0, u1, n, h, col, alt=None):
    """free dorsal spines: separate 1 px spikes leaning back (no membrane between them, the stickleback mark)"""
    out = {}
    for k in range(n):
        u = u0 + (u1 - u0) * k / max(1, n - 1); x = at(cr, u); t = cr.prof[x][0]
        hh = h[k] if isinstance(h, (list, tuple)) else h
        for j in range(1, hh + 1): out[(x - j // 3, t - j)] = alt if (alt and j == hh) else col
    return out


# ------------------------------------------------------------------------------------------------ ninespine stickleback 32x18
# photos (Pungitius pungitius; bog ponds): a slender stickleback, L/D ~5.5; NINE small FREE spines along the back before the soft
# dorsal, a VERY NARROW peduncle with a small keel, a truncate tail; olive-brown with dark irregular blotches and bars, silvery
# below; pelvic spines; breeding males black-throated.
def ninespine_stickleback(f):
    W, H = 32, 18
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=5.5, m=0.6, ped=0.18, snout=0.34, top_k=0.52, a_tail=1.2, a_head=1.4, bot_tail=1.2, bot_head=1.6, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, flank, belly = (54, 20, 105), (68, 16, 100), (82, 8, 100)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.12, 0.8, 0.1, 0.6, 3, 2, shape=((0, 0), (0, 1)), jit=1, seed=75), dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(70, 14, 100))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 3, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.12, 0.3, 3, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.12, 0.3, 3, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, *[dict(col=C(72, 12, 100), tip=C(78, 10, 100)) for _ in range(3)])
    im = cr.render(paired(cr, fins, f, pelvic_u=0.56)); px = im.load()
    for (x, y), c in stickle_spines(cr, 0.36, 0.66, 9, 2, C(70, 10, 100), alt=C(40, 12, 100)).items():
        if 0 <= y < H and px[x, y][3] == 0: px[x, y] = c + (255,)
    return im


# ------------------------------------------------------------------------------------------------ three-spined stickleback 32x20
# photos (Gasterosteus aculeatus; breeding males): a stout little fish, L/D ~4; THREE FREE dorsal spines (two big, a small third),
# a row of bony LATERAL PLATES (fine vertical lines), a strong PELVIC SPINE, a narrow keeled peduncle; olive-green back, silver
# flank, the breeding male with a RED throat and belly and a BLUE eye.
def three_spined_stickleback(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=7.5, m=0.56, ped=0.2, snout=0.34, top_k=0.54, a_tail=1.3, a_head=1.5, bot_tail=1.3, bot_head=1.7, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, red = (50, 22, 120), (74, 10, 150), (58, 54, 34)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (red if (v > 0.6 and u > 0.42) else flank))
    for x in range(at(cr, 0.3), at(cr, 0.82), 2):                                                    # lateral plates
        V.mark([(x, y) for y in range(ypos(cr, x, 0.36), ypos(cr, x, 0.6) + 1)], dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(60, 30, 230))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.12, 0.32, 3.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.12, 0.3, 3, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, *[dict(col=C(74, 12, 110), tip=C(80, 10, 110)) for _ in range(3)])
    im = cr.render(paired(cr, fins, f, pelvic_u=0.6)); px = im.load()
    for (x, y), c in stickle_spines(cr, 0.4, 0.72, 3, (2, 4, 4), C(40, 12, 110), alt=C(66, 10, 110)).items():
        if 0 <= y < H and px[x, y][3] == 0: px[x, y] = c + (255,)
    x = at(cr, 0.62); bb = cr.prof[x][1]                                                             # pelvic spine
    for j, (dx, dy) in enumerate(((0, 1), (-1, 2), (-2, 3))):
        if px[x + dx, bb + dy][3] == 0: px[x + dx, bb + dy] = C(44, 12, 110) + (255,)
    return im


# ------------------------------------------------------------------------------------------------ ruffe 36x22
# photos (Gymnocephalus cernua; slow rivers, ponds): a small perch, L/D ~3.6, a big head and a big EYE (purple-blue sheen), the
# spiny and soft dorsal JOINED; olive-brown, heavily MOTTLED and spotted darker, a pale belly; the dorsal membranes with ROWS of dark
# spots, the tail spotted.
def ruffe(f):
    W, H = 36, 22
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=9, m=0.52, ped=0.34, snout=0.36, top_k=0.54, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (52, 22, 90), (64, 24, 88), (80, 12, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.06, 0.84, 0.0, 0.66, 3, 2, jit=1, seed=76), dk=-3)
    V.apply(); finish(cr)
    x = at(cr, 0.86); t, b_ = cr.prof[x]; cr.eye = (x, int(round(t + (b_ - t) * 0.3)), C(56, 22, 300))
    cr.extra += [(x + 1, int(round(t + (b_ - t) * 0.3)), C(56, 22, 300) + (255,))]                  # big eye
    b = BEND[f]; dk = (C(30, 10, 80), 2, 2, 1); ol = C(64, 20, 88)
    fins = [fp.tail(cr, 6, 5, 'emarginate', bend=b * 0.6),
            fp.spiny(cr, 0.3, 0.72, 4.5, every=2, valley=0.7, lean=0.3),
            fp.edge(cr, 0.18, 0.32, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.64, 4, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=ol, tip=C(70, 18, 88), spots=dk), dict(col=ol, tip=C(70, 18, 88), spots=dk),
       dict(col=C(72, 14, 88), tip=C(76, 12, 88)), dict(col=C(72, 14, 88), tip=C(76, 12, 88), rays='none'))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'ms_okefenokee_pygmy_sunfish_swim_28x20_4f.png': (okefenokee_pygmy_sunfish, 28, 20, 1),
    'ms_blackbanded_sunfish_swim_34x28_4f.png': (blackbanded_sunfish, 34, 28, 1),
    'ms_bluespotted_sunfish_swim_34x28_4f.png': (bluespotted_sunfish, 34, 28, 1),
    'ms_pumpkinseed_swim_40x30_4f.png': (pumpkinseed, 40, 30, 1),
    'ms_ninespine_stickleback_swim_32x18_4f.png': (ninespine_stickleback, 32, 18, 1),
    'ms_three_spined_stickleback_swim_32x20_4f.png': (three_spined_stickleback, 32, 20, 1),
    'ms_ruffe_swim_36x22_4f.png': (ruffe, 36, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
