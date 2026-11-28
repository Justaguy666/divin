"""Remake v3, forest stream batch 4 (sunfish, bass, trout and two small odd ones): central mudminnow, northern studfish, longear
sunfish, rock bass, smallmouth bass, brook trout.  Rendering: volume.py, checked against creature_style_standard.md.  Shape,
pattern, fins from photos (Wikimedia Commons / iNaturalist / NANFA, 25 Nov 2026); render refs: cs redbreast / spotted sunfish
(approved v3 sunfish), ac lenok / taimen (salmonid spots, red fins).  Sizes trimmed: mudminnow 34x24 -> 34x22, studfish 40x26 ->
38x24, rock bass 44x32 -> 42x30, smallmouth bass 60x32 -> 52x28, brook trout 58x26 -> 52x26.
usage: python remake_v3_fs4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import adipose
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_cs3 import rows


def mixed_edge(x, y, u, v, t):
    return v > t or (v > t - 0.08 and ((x // 2) + y) % 2 == 0)


# ------------------------------------------------------------------------------------------------ central mudminnow 34x22
# photos (Umbra limi; bog creeks): a stubby round fish, L/D ~4.4, a short blunt head, a ROUNDED tail, the dorsal set far back over
# the anal; dark olive-brown with 12-14 faint dark vertical bars, a BLACK BAR across the tail base, a paler belly; fins brown.
def central_mudminnow(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=8, m=0.5, ped=0.5, snout=0.42, top_k=0.52, a_tail=1.4, a_head=2.0, bot_tail=1.4, bot_head=1.7, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (48, 22, 90), (58, 24, 88), (72, 18, 86)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    for x in range(at(cr, 0.1), at(cr, 0.8), 2): V.mark(vbar(cr, (x - cr.x0) / (cr.x1 - cr.x0), 0.2, 0.7), dk=-2)
    V.mark(vbar(cr, 0.02, 0.0, 1.0, w=2), fixed=C(18, 6, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(56, 20, 80))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.2, 0.42, 5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.18, 0.3, 4, 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=45, flut=FL[f])]
    fx(fins, dict(col=C(56, 22, 84), tip=C(62, 18, 84)), dict(col=C(56, 22, 84), tip=C(62, 18, 84)),
       dict(col=C(60, 20, 84), tip=C(66, 16, 84)), dict(col=C(66, 16, 84), tip=C(70, 14, 84), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ northern studfish 38x24
# photos (Fundulus catenatus; Ozark males): a big topminnow, L/D ~4.6, a FLAT head and an upturned mouth, the dorsal set far back;
# steel-blue flank with ROWS of red-brown dots forming chain lines, an olive back, a yellow-white belly; fins yellow-orange, the
# tail and dorsal with a dark edge and a pale rim.
def northern_studfish(f):
    W, H = 38, 24
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=8, m=0.44, ped=0.44, snout=0.36, top_k=0.46, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.8,
         head_drop=-0.6, yc=11)
    narrow_mouth(cr, 3, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (58, 22, 120), (72, 14, 210), (84, 18, 90)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.78 else flank))
    V.mark(rows(cr, 0.06, 0.82, (0.36, 0.56), step=3, seed=3), fixed=C(52, 40, 40))           # red-brown chain lines
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.3, C(66, 14, 100))
    b = BEND[f]; yo = C(78, 46, 82)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.16, 0.36, 5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.34, 4.5, 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=45, flut=FL[f])]
    fx(fins, dict(col=yo, tip=C(30, 10, 80), tip_from=0.8), dict(col=yo, tip=C(30, 10, 80), tip_from=0.8),
       dict(col=yo, tip=C(82, 40, 84)), dict(col=yo, tip=C(82, 40, 84), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ longear sunfish 40x30
# photos (Lepomis megalotis; Ozark males): a deep disc, L/D ~2.1; a LONG black ear flap edged white-red, wavy turquoise lines over
# the cheek, the flank orange-red mottled with turquoise-blue spots, a bright ORANGE belly and breast; dusky orange fins, the
# anal and pelvics orange.
def longear_sunfish(f):
    W, H = 40, 30
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=16, m=0.5, ped=0.3, snout=0.3, top_k=0.56, a_tail=1.6, a_head=1.7, bot_tail=1.6, bot_head=1.8, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, orange, teal = (52, 26, 120), (60, 38, 62), (68, 56, 58), (60, 26, 200)
    V.fill(lambda x, y, u, v: orange if (u > 0.3 and mixed_edge(x, y, u, v, 0.68)) else (back if v < 0.2 else flank))
    V.mark(dots(cr, 0.1, 0.74, 0.18, 0.66, 3, 3, seed=7), mat=teal)                                 # turquoise spots
    xe = at(cr, 0.8); ye = ypos(cr, xe, 0.38)                                                      # long ear flap, pale-red rim
    V.mark([(xe - k, ye) for k in range(5)] + [(xe - k, ye + 1) for k in range(4)], fixed=C(14, 4, 250))
    V.mark([(xe - k, ye - 1) for k in range(1, 4)] + [(xe - 4, ye + 1), (xe - 5, ye)], fixed=C(78, 20, 40))
    for k in range(3):                                                                              # wavy cheek lines
        V.mark([(at(cr, 0.84) + j, ypos(cr, at(cr, 0.84) + j, 0.52 + 0.1 * k) + (j % 2)) for j in range(4)], mat=teal)
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(46, 40, 40))
    b = BEND[f]; dusk = C(54, 30, 62)
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.44, 0.74, 4.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.2, 0.46, 5.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 5, width=3, angle=38, flut=FL[f])]
    fx(fins, dict(col=dusk, tip=C(58, 28, 64)), dict(col=dusk, tip=C(58, 28, 64)), dict(col=dusk, tip=C(58, 28, 64)),
       dict(col=C(64, 50, 58), tip=C(68, 46, 60), rays='sparse'), dict(col=C(64, 50, 58), tip=C(68, 46, 60), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ rock bass 42x30
# photos (Ambloplites rupestris; Ozark streams): a chunky sunfish, L/D ~2.4, a big mouth and a big RED EYE; olive-bronze with a dark
# spot at the base of each scale forming ROWS of dark dots along the side, darker mottled blotches, a dark spot on the gill cover;
# a long spiny dorsal joined to the soft dorsal, a large anal (6 spines), olive fins with dark mottling.
def rock_bass(f):
    W, H = 42, 30
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=14, m=0.5, ped=0.32, snout=0.34, top_k=0.56, a_tail=1.6, a_head=1.6, bot_tail=1.6, bot_head=1.8, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, belly = (52, 24, 96), (62, 28, 86), (74, 20, 86)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (belly if v > 0.78 else flank))
    V.mark(rows(cr, 0.08, 0.8, (0.3, 0.44, 0.58, 0.72), step=3, seed=1), dk=-4)               # rows of dark dots
    for u, v in ((0.3, 0.3), (0.5, 0.5), (0.62, 0.28)):                                             # mottled blotches
        x = at(cr, u); y = ypos(cr, x, v); V.mark([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)], dk=-3)
    x = at(cr, 0.8); y = ypos(cr, x, 0.38); V.mark([(x, y), (x - 1, y)], fixed=C(16, 4, 90))         # gill-cover spot
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 4, C(44, 54, 30))
    b = BEND[f]; ol, dk = C(58, 22, 90), C(36, 12, 80)
    fins = [fp.tail(cr, 6, 7, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.42, 0.74, 4.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.18, 0.44, 6, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.14, 0.42, 6, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.62, 5, width=3, angle=38, flut=FL[f])]
    fx(fins, dict(col=ol, tip=C(62, 20, 90), spots=(dk, 2, 2, 1)), dict(col=ol, tip=C(62, 20, 90)),
       dict(col=ol, tip=C(62, 20, 90), spots=(dk, 2, 2, 1)), dict(col=ol, tip=C(62, 20, 90), spots=(dk, 2, 2, 1)),
       dict(col=C(60, 18, 90), tip=C(64, 16, 90), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ smallmouth bass 52x28
# photos (Micropterus dolomieu; river fish): a streamlined bass, L/D ~3.6, the jaw ending under the eye; bronze-brown to olive with
# faint dark VERTICAL BARS (8-15, broken), three dark bars RADIATING back from the eye over the cheek, a RED-ORANGE eye, a pale
# belly; a spiny dorsal joined to the soft dorsal by a shallow notch, an emarginate tail with a dark margin, olive-bronze fins.
def smallmouth_bass(f):
    W, H = 52, 28
    cr = Creature(W, H)
    body(cr, W, H, L=40, depth=12.5, m=0.48, ped=0.32, snout=0.32, top_k=0.55, a_tail=1.6, a_head=1.6, bot_tail=1.6, bot_head=1.8,
         x_head=W - 3, yc=14)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, belly = (50, 26, 90), (62, 32, 80), (80, 16, 86)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.76 else flank))
    for i, u in enumerate((0.12, 0.22, 0.32, 0.42, 0.52, 0.62)):                                    # broken vertical bars
        V.mark([p for p in vbar(cr, u, 0.16, 0.72, w=2) if (p[1] + i) % 4], dk=-3)
    xe = at(cr, 0.86)
    for k, v in enumerate((0.34, 0.46, 0.58)):                                                      # bars radiating from the eye
        V.mark([(xe - j, ypos(cr, xe - j, v + 0.03 * j)) for j in range(1, 5)], dk=-5)
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 4, C(48, 50, 36))
    b = BEND[f]; ol = C(58, 26, 84)
    fins = [fp.tail(cr, 8, 7, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.46, 0.72, 5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.22, 0.46, 6, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.36, 5.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.62, 5, width=3, angle=38, flut=FL[f])]
    fx(fins, dict(col=ol, tip=C(62, 24, 84), rim='dark', rim_dl=12), dict(col=ol, tip=C(62, 24, 84)), dict(col=ol, tip=C(62, 24, 84)),
       dict(col=ol, tip=C(64, 22, 84)), dict(col=C(62, 22, 84), tip=C(66, 20, 84), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ brook trout 52x26
# photos (Salvelinus fontinalis; Appalachian spawners): a trout, L/D ~4.4; a dark olive-green back with pale WORM-LIKE marks
# (vermiculation) that run onto the dorsal fin, the side with pale yellow spots and a few RED spots in BLUE halos, an ORANGE-RED
# belly in spawners; the lower fins orange-red with a WHITE leading edge then a black line; a square tail, an adipose.
def brook_trout(f):
    W, H = 52, 26
    cr = Creature(W, H)
    body(cr, W, H, L=41, depth=10, m=0.48, ped=0.34, snout=0.34, top_k=0.54, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8,
         x_head=W - 3, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (40, 22, 130), (52, 20, 120), (64, 54, 48)
    V.fill(lambda x, y, u, v: belly if (0.12 < u < 0.86 and mixed_edge(x, y, u, v, 0.74)) else (back if v < 0.34 else flank))
    rnd = random.Random(5); worms = []
    for x in range(at(cr, 0.1), at(cr, 0.84), 3):                                                    # pale worm marks on the back
        t = cr.prof[x][0]; y = t + 2 + rnd.randint(0, 1); worms += [(x, y), (x + 1, y + rnd.choice((0, 1)))]
    V.mark(worms, fixed=C(72, 30, 100))
    V.mark(dots(cr, 0.12, 0.8, 0.4, 0.66, 4, 3, seed=3), fixed=C(76, 34, 92))                       # pale yellow spots
    for u, v in ((0.3, 0.56), (0.5, 0.62), (0.66, 0.5)):                                            # red spots in blue halos
        x = at(cr, u); y = ypos(cr, x, v)
        V.mark([(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fixed=C(52, 30, 250)); V.mark([(x, y)], fixed=C(52, 60, 30))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(58, 20, 100))
    b = BEND[f]; xa = at(cr, 0.16)
    fins = [fp.tail(cr, 8, 7, 'truncate', bend=b * 0.8),
            fp.edge(cr, 0.46, 0.62, 6, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.16, 0.3, 5.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.48, 5, width=3, angle=40, flut=FL[f]),
            fp.blade(cr, 0.8, 5, width=3, angle=50, flut=-FL[f]),
            adipose(cr, xa, xa + 2, C(46, 18, 120), h=1)]
    red, wht = C(56, 52, 38), C(92, 4, 100)
    fx(fins, dict(col=C(44, 20, 120), tip=C(52, 30, 40), tip_from=0.8, rim='dark', rim_dl=10),
       dict(col=C(48, 18, 120), tip=C(54, 16, 120), spots=(C(72, 30, 100), 2, 2, 1)),
       dict(col=red, tip=C(60, 48, 40), lead=wht, rays='none'), dict(col=red, tip=C(60, 48, 40), lead=wht, rays='none'),
       dict(col=red, tip=C(60, 48, 40), lead=wht, rays='none'))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'fs_central_mudminnow_swim_34x22_4f.png': (central_mudminnow, 34, 22, 1),
    'fs_northern_studfish_swim_38x24_4f.png': (northern_studfish, 38, 24, 1),
    'fs_longear_sunfish_swim_40x30_4f.png': (longear_sunfish, 40, 30, 1),
    'fs_rock_bass_swim_42x30_4f.png': (rock_bass, 42, 30, 1),
    'fs_smallmouth_bass_swim_52x28_4f.png': (smallmouth_bass, 52, 28, 1),
    'fs_salvelinus_fontinalis_swim_52x26_4f.png': (brook_trout, 52, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
