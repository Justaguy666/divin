"""Remake v3, hillstream batch 2 (loaches and gobies): Annamia normani, Mahnert's stone loach, banded stone loach (crawl gait -
move sheets: row 0 move, row 1 idle), yoyo loach (swim), Zhou's goby, neon blue goby, red-tailed goby (crawl).  The house way
(Khoi 27 Nov: 'keep the game's style'): outline() bodies on Vol with back / flank / belly materials, patterns as value steps (or a
flat signature colour where the photos show a crisp mark, as the approved logperch bars), finpoly fins styled with fx, the
spread pectoral fan over the flank (finkit.pectoral_over), paired(floor=True), barbels as 1 px pale lines, the house eye.  Gobies
carry two dorsals and a rounded tail; each species its own build.  Coral reef rules: the body never moves; frame 2 = frame 0.
Photos: Wikimedia Commons + iNaturalist (CC, 27 Nov 2026), refs in Claude outputs/pipeline_study/refs_hs2.  No mouths (rule G).
usage: python remake_v3_hs2.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from volume import dots, barbel
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_v3_cs7 import amp
from remake_v3_fs2 import fx

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


def texture(pts):
    return [(x, y) for (x, y) in pts if (x * 3 + y) % 4]


def fan(cr, f, u, v, L, sp, col, k=1):
    x = at(cr, u); pectoral_over(cr, x, ypos(cr, x, v), L, sp, col, a=200, flap=FL[f] * k)


def barbels(cr, f, col, n=2):
    t, b = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, b - 1), [(1, 0), (2, 1)], col, sway=FL[f] * 0.5)
    if n > 1: barbel(cr, (cr.x1, b), [(1, 1), (1, 2)], col, sway=-FL[f] * 0.5)


# ------------------------------------------------------------------------------------------------ annamia 40x12
# annamia_20 / _31: a flattened hillstream loach, longer than the sucker loaches, the head a broad shovel, the body low and even;
# OLIVE-GREEN to khaki with PALE CREAM spots and darker blotches along the back; the pectorals big fans spread on the stone, the
# pelvics too; a small dorsal over the middle, an emarginate tail.
def annamia(f, md='move'):
    W, H = 40, 12
    cr = Creature(W, H)
    outline(cr, 4, 37, top=[(0, 8.2), (0.2, 7.6), (0.45, 6.8), (0.7, 6.4), (0.85, 6.6), (0.95, 7.6), (1, 8.8)],     # spritesig 27 Nov:
            bot=[(0, 9.2), (0.2, 10.2), (0.45, 11), (0.92, 11), (1, 10.2)])                          # long, flat, a slim tail stem
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (50, 22, 105), (58, 22, 100), (76, 14, 92)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.76 else flank))
    V.mark(texture([(x, y) for x in range(cr.x0, cr.x1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.45))
                    if (x // 3) % 2 == 0]), dk=-4)
    V.mark(dots(cr, 0.06, 0.92, 0.1, 0.7, 3, 3, jit=1, seed=2101), dk=4)                             # pale cream spots
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(66, 20, 100))
    b, fl = amp(f, md)
    fan(cr, f, 0.8, 0.64, 6, 4, C(58, 22, 100)); fan(cr, f, 0.46, 0.7, 4, 3, C(58, 22, 100), k=-1)
    mem, tip, dk = C(56, 20, 100), C(68, 16, 98), C(36, 16, 100)
    fins = [fp.tail(cr, 5, 3.4, 'emarginate', bend=b * 0.6), fp.edge(cr, 0.46, 0.6, 3, 'rounded', lean=0.4, flut=fl)]
    fx(fins, dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)), dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


# ------------------------------------------------------------------------------------------------ mahnert's stone loach 40x14
# smahnerti_20 .. _24: a slim round stone loach (Schistura), a blunt head with three pairs of short barbels; SAND to tan with MANY
# THIN dark brown BARS (a dozen or more) from the back down past the middle, a dark spot at the tail base; the dorsal and tail
# barred with rows of dark dots; pale fins.
def schistura_mahnerti(f, md='move'):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 6, 35, top=[(0, 8.6), (0.25, 7.6), (0.5, 6.6), (0.78, 6.2), (0.92, 6.8), (1, 8.4)],
            bot=[(0, 10.6), (0.2, 12), (0.45, 13), (0.88, 13), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (66, 22, 78), (74, 20, 80), (86, 10, 84)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    for i, x in enumerate(range(at(cr, 0.05), at(cr, 0.86), 2)):                                     # many thin bars
        V.mark(texture([(x, y) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.66 if i % 2 else 0.58) + 1)]), dk=-5)
    x = cr.x0 + 1; V.mark([(x, ypos(cr, x, 0.4)), (x, ypos(cr, x, 0.6))], fixed=C(22, 10, 70))       # tail-base spot
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(72, 18, 80))
    b, fl = amp(f, md)
    barbels(cr, f, C(80, 12, 80))
    mem, tip, dk = C(76, 14, 80), C(82, 10, 82), C(40, 16, 70)
    fins = [fp.tail(cr, 5, 4, 'emarginate', bend=b * 0.6),
            fp.edge(cr, 0.46, 0.6, 3.6, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.16, 0.26, 2.4, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, *[dict(col=mem, tip=tip, spots=(dk, 2, 2, 1))] * 2, dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.5))


# ------------------------------------------------------------------------------------------------ banded stone loach 40x14
# sbalteata_22 / _23: a heavier stone loach than Mahnert's, deeper in front; warm ORANGE-TAN to olive with only FOUR or five BROAD
# dark brown BANDS girdling the body, pale between; a dark bar at the tail base; the dorsal with a dark band, the tail pale with
# two dark crescents; short barbels.
def schistura_balteata(f, md='move'):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 6, 35, top=[(0, 8.4), (0.25, 7.2), (0.5, 6), (0.75, 5.6), (0.92, 6.4), (1, 8.4)],
            bot=[(0, 10.6), (0.2, 12.2), (0.45, 13), (0.88, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (58, 34, 66), (66, 36, 70), (82, 18, 78)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    for u0, u1 in ((0.02, 0.1), (0.24, 0.34), (0.46, 0.56), (0.66, 0.74), (0.82, 0.86)):               # the broad bands
        V.mark([(x, y) for x in range(at(cr, u0), at(cr, u1) + 1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.86))], dk=-6)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 30, 70))
    b, fl = amp(f, md)
    barbels(cr, f, C(78, 18, 74))
    mem, tip, dk = C(70, 26, 72), C(80, 16, 76), C(36, 22, 60)
    fins = [fp.tail(cr, 5, 4, 'emarginate', bend=b * 0.6),
            fp.edge(cr, 0.46, 0.6, 3.8, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.16, 0.26, 2.6, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, dict(col=mem, tip=tip, bands=(dk, 3)), dict(col=mem, tip=tip, bands=(dk, 3)), dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.5))


# ------------------------------------------------------------------------------------------------ yoyo loach 44x18 (swim)
# botia_01 / _21 / _22 / _23: a botiid loach - a compressed body, an arched back, a POINTED down-turned snout with short barbels,
# a deeply FORKED tail; SILVER-GREY with a black lace pattern that reads 'Y-O-Y-O' along the side (dark loops and bars from the
# back down to the middle), the fins pale with dark bars across the tail lobes.
def yoyo_loach(f):
    W, H = 44, 18
    cr = Creature(W, H)
    outline(cr, 8, 39, top=[(0, 8.4), (0.2, 7), (0.45, 5.4), (0.65, 5), (0.82, 5.6), (0.94, 7.4), (1, 9.4)],
            bot=[(0, 10.4), (0.2, 11.8), (0.45, 12.8), (0.7, 12.8), (0.9, 12), (1, 10.6)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (66, 6, 240), (76, 5, 240), (88, 3, 240)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    lace = []                                                                                        # the Y-O-Y-O lace: loops and bars
    for k, u in enumerate((0.12, 0.3, 0.48, 0.66, 0.82)):
        x0 = at(cr, u)
        if k % 2 == 0:                                                                               # a 'Y' / bar
            lace += [(x0, y) for y in range(cr.prof[x0][0] + 1, ypos(cr, x0, 0.86))] + [(x0 - 1, ypos(cr, x0, 0.62)), (x0 + 1, ypos(cr, x0, 0.62))]   # down to the belly (Khoi 28 Nov)
            lace += [(x0 + 1, y) for y in range(ypos(cr, x0, 0.62), ypos(cr, x0, 0.86))]
        else:                                                                                        # an 'O' loop
            ym = ypos(cr, x0, 0.4)
            lace += [(x0 - 2, ym), (x0 + 2, ym), (x0 - 1, ym - 1), (x0, ym - 1), (x0 + 1, ym - 1), (x0 - 1, ym + 1), (x0, ym + 1), (x0 + 1, ym + 1)]
            lace += [(x, y) for x in (x0, x0 + 1) for y in range(ypos(cr, x0, 0.6), ypos(cr, x0, 0.86))]   # the loop's stem to the belly
    lace += [(x, cr.prof[x][0] + 1) for x in range(at(cr, 0.06), at(cr, 0.9)) if x % 2 == 0]       # the dark saddle line on the back
    V.mark(lace, fixed=C(22, 6, 240))
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, ypos(cr, xe, 0.3), C(70, 6, 240))
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1, bb - 1), [(1, 1), (1, 2)], C(80, 5, 240), sway=FL[f] * 0.5)
    mem, tip, dk = C(78, 5, 240), C(86, 4, 240), C(30, 6, 240)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=BEND[f]),
            fp.edge(cr, 0.46, 0.62, 4, 'triangle', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.3, 3, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=mem, tip=tip, bands=(dk, 2)), dict(col=mem, tip=tip, bands=(dk, 3)), dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def goby_fins(cr, f, md, d1, d2, anal, tail):
    b, fl = amp(f, md)
    return [fp.tail(cr, tail[0], tail[1], 'rounded', bend=b * 0.6),
            fp.edge(cr, d1[0], d1[1], d1[2], 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, d2[0], d2[1], d2[2], 'rounded', lean=0.5, flut=fl),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.5, flut=-fl)]


# ------------------------------------------------------------------------------------------------ zhou's goby 34x14
# rhino_01 / _30 (Rhinogobius zhoui and its genus): a small stream goby, a big rounded head, a round body; SAND-OLIVE with rows of
# RED-ORANGE dots along the side, red-orange lines on the cheek, a dark spot at the front of the first dorsal; the first dorsal
# rounded with an orange rim, the second and the tail spotted orange; the pectoral fan, the pelvic sucker under the chest.
def rhinogobius(f, md='move'):
    W, H = 34, 14
    cr = Creature(W, H)
    outline(cr, 6, 30, top=[(0, 8.6), (0.25, 7.6), (0.5, 6.6), (0.75, 5.8), (0.92, 6.2), (1, 8.4)],
            bot=[(0, 10.6), (0.2, 12), (0.45, 13), (0.88, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (62, 20, 85), (70, 18, 82), (84, 10, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.06, 0.78, 0.3, 0.7, 3, 2, jit=0, seed=2201), fixed=C(58, 52, 40))              # rows of red-orange dots
    xc = at(cr, 0.88); V.mark([(xc, ypos(cr, xc, 0.55)), (xc + 1, ypos(cr, xc + 1, 0.6)), (xc - 1, ypos(cr, xc - 1, 0.7))], fixed=C(56, 54, 38))   # cheek lines
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 18, 82))
    fan(cr, f, 0.74, 0.6, 5, 4, C(72, 16, 82))
    fins = goby_fins(cr, f, md, (0.56, 0.68, 3), (0.24, 0.48, 3.4), (0.22, 0.42, 2.6), (5, 3.6))
    orange, mem, dk = C(64, 44, 50), C(70, 14, 82), C(44, 40, 40)
    fx(fins, dict(col=mem, tip=mem, spots=(dk, 2, 2, 1)), dict(col=C(56, 30, 240), tip=orange, tip_from=0.6),
       dict(col=mem, tip=mem, spots=(dk, 2, 2, 1)), dict(col=mem, tip=C(76, 12, 82)))
    im = cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.66))
    x = at(cr, 0.66); y = cr.prof[x][0] - 2; px = im.load()                                          # dark spot at the front of D1
    if 0 <= y < H and px[x, y][3]: px[x, y] = A(C(20, 10, 60), px[x, y][3])
    return im


# ------------------------------------------------------------------------------------------------ neon blue goby 32x14
# stiphodon_01 / _20 / _21 (male): a slender goby, a rounded snout; the back and flanks DARK, washed with an iridescent NEON BLUE
# that shines along the upper body, the belly dark grey; the first dorsal tall, the fins dark with a blue sheen and pale rims, the
# tail rounded.
def stiphodon(f, md='move'):
    W, H = 32, 14
    cr = Creature(W, H)
    outline(cr, 6, 28, top=[(0, 9), (0.25, 8.2), (0.5, 7.4), (0.75, 7), (0.92, 7.4), (1, 9)],
            bot=[(0, 10.8), (0.2, 12), (0.45, 13), (0.88, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def mat(x, y, u, v):
        if v < 0.45: return (50, 34, 245) if u < 0.9 else (40, 20, 245)                               # the neon-blue sheen on the back
        return (30, 10, 250) if v < 0.8 else (40, 8, 250)
    V.fill(mat)
    V.mark(texture([(x, y) for x in range(cr.x0, cr.x1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.45)) if x % 3 == 0]), dk=2)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(52, 20, 245))
    fan(cr, f, 0.74, 0.6, 5, 4, C(34, 12, 250))
    fins = goby_fins(cr, f, md, (0.56, 0.7, 4.4), (0.24, 0.48, 3.2), (0.22, 0.42, 2.6), (5, 3.4))
    mem, tip = C(28, 12, 250), C(54, 26, 245)
    fx(fins, *[dict(col=mem, tip=tip, tip_from=0.6)] * 4)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ red-tailed goby 40x14
# sicyo_20 / _21 / _22: a long sicydiine goby, a blunt overhanging snout, the body even and round; OLIVE-GREEN with dark saddles and
# blotches along the back and a row along the middle; the TAIL edged RED-ORANGE (the male), the second dorsal and anal with a red
# rim, the first dorsal tall; the pectoral fan, the pelvic sucker.
def sicyopterus(f, md='move'):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 7, 36, top=[(0, 8.6), (0.25, 7.6), (0.5, 6.8), (0.75, 6.4), (0.9, 6.6), (0.97, 7.4), (1, 9.4)],
            bot=[(0, 10.6), (0.2, 12), (0.45, 13), (0.88, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    back, flank, belly = (50, 22, 120), (58, 20, 115), (74, 12, 100)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.78 else flank))
    sad = [(x, y) for u0 in (0.08, 0.26, 0.44, 0.62, 0.78) for x in range(at(cr, u0), at(cr, u0) + 3)
           for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.4))]
    V.mark(texture(sad), dk=-5)
    V.mark([(x, ypos(cr, x, 0.55)) for x in range(at(cr, 0.06), at(cr, 0.84)) if (x // 2) % 2 == 0], dk=-4)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 18, 115))
    fan(cr, f, 0.76, 0.6, 5, 4, C(58, 18, 115))
    fins = goby_fins(cr, f, md, (0.58, 0.7, 4.4), (0.24, 0.5, 3.4), (0.22, 0.46, 2.8), (6, 4))
    mem, red = C(54, 16, 115), C(56, 52, 38)
    fx(fins, dict(col=mem, tip=red, tip_from=0.5), dict(col=mem, tip=C(64, 14, 110)),
       dict(col=mem, tip=red, tip_from=0.7), dict(col=mem, tip=red, tip_from=0.7))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.68))


SPECIES = {
    'hs_annamia_normani_move_40x12_4f.png': (annamia, 40, 12, 2),
    'hs_schistura_mahnerti_move_40x14_4f.png': (schistura_mahnerti, 40, 14, 2),
    'hs_schistura_balteata_move_40x14_4f.png': (schistura_balteata, 40, 14, 2),
    'hs_botia_almorhae_swim_44x18_4f.png': (yoyo_loach, 44, 18, 1),
    'hs_rhinogobius_zhoui_move_34x14_4f.png': (rhinogobius, 34, 14, 2),
    'hs_stiphodon_ornatus_move_32x14_4f.png': (stiphodon, 32, 14, 2),
    'hs_sicyopterus_lagocephalus_move_40x14_4f.png': (sicyopterus, 40, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        if rows_ == 1: sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name))
        else: sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name))
        print('built', name)
