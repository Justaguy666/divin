"""Remake v3, cold water batch 3 (long slim fish): fifteen-spined stickleback, snake pipefish, lesser sandeel, atlantic mackerel,
rock gunnel.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body TRACED from photos
with shapes.outline() (rule A), each its own build: the stickleback a thin rod with a TUBE SNOUT and a row of free spines, the
pipefish a 3 px SNAKE with blue-edged rings and no tail fan, the sandeel a pointed silver needle with a long dorsal, the mackerel a
TORPEDO with tiger bars and finlets, the gunnel a compressed ribbon with a row of ringed black spots.  The pipefish and the gunnel
keep a STATIC body and ripple their fin folds (rule: eels / eel-likes).  No mouths (rule G).
Photos: Wikimedia Commons / iNaturalist / FishBase / Seasearch (26 Nov 2026).
usage: python remake_v3_cw3.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge
from remake_v3_ms5 import ripple

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ fifteen-spined stickleback 42x14
# photos (Spinachia spinachia): VERY LONG and THIN, L/D ~9, a long pointed TUBE-like SNOUT, a very thin long tail stalk; OLIVE-BROWN
# to greenish above, paler golden below; a row of about FIFTEEN small FREE SPINES along the back, a small soft dorsal and anal set
# far back, opposite each other, a small rounded tail.
def fifteen_spined_stickleback(f):
    W, H = 42, 14
    cr = Creature(W, H)
    outline(cr, 6, 39, top=[(0, 7), (0.3, 6.6), (0.5, 5.8), (0.75, 5.6), (0.88, 6.2), (0.94, 6.6), (1, 6.8)],
            bot=[(0, 7.8), (0.3, 8.2), (0.5, 8.8), (0.75, 9), (0.88, 8.4), (0.94, 7.8), (1, 7.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 26, 85) if v > 0.6 else (46, 22, 115))
    V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.1), at(cr, 0.84), 3)], dk=-1)
    V.mark([(x, y) for (x, y) in V.mat if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)      # 27 Nov audit: fine scale texture
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(56, 20, 110))
    b = BEND[f]
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b),
            fp.edge(cr, 0.14, 0.3, 3, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.14, 0.3, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(50, 20, 110), tip=C(58, 18, 110), alpha=(210, 190))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.6))
    px = im.load(); sp = A(C(30, 18, 110))
    for x in range(at(cr, 0.34), at(cr, 0.8), 2):                                                    # the free spines
        y = cr.prof[x][0] - 1
        if px[x, y][3] < 120: px[x, y] = sp
    return im


# ------------------------------------------------------------------------------------------------ snake pipefish 56x12
# photos (Entelurus aequoreus): a very long, THIN SNAKE (3 px deep), a TUBE SNOUT, NO tail fan (the tail ends in a fine point);
# YELLOW-BROWN crossed by many narrow PALE rings edged BLUE, a darker line through the eye; a small dorsal fin midway that does the
# swimming.  Static body: only the dorsal ripples.
def snake_pipefish(f):
    W, H = 56, 12
    cr = Creature(W, H)
    outline(cr, 2, 49, top=[(0, 6.4), (0.3, 5.8), (0.6, 5), (0.86, 4.8), (0.92, 5.2), (1, 5.6)],
            bot=[(0, 7), (0.3, 7.4), (0.6, 8), (0.86, 8.2), (0.92, 7.4), (1, 6.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (64, 40, 80))
    for x in range(at(cr, 0.04), at(cr, 0.88), 3):                                                   # pale rings edged blue
        V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], fixed=C(82, 16, 90))
        V.mark([(x + 1, y) for y in range(cr.prof[x + 1][0], cr.prof[x + 1][1] + 1)], fixed=C(52, 30, 240))
    V.apply(); finish(cr)
    t, b = cr.prof[cr.x1]
    for dx in range(1, 6): cr.extra.append((cr.x1 + dx, t + 1, A(C(56, 36, 80))))                   # the tube snout
    eye_at(cr, 0.9, 0.3, C(50, 30, 80))
    fins = [ripple(cr, f, 0.5, 0.64, 2.2, 1.0, waves=1.6)]
    fx(fins, dict(col=C(70, 30, 85), tip=C(78, 22, 85), rays='lines', alpha=(200, 180)))
    return cr.render(fins)


# ------------------------------------------------------------------------------------------------ lesser sandeel 40x14
# photos (Ammodytes tobianus): a slender silver NEEDLE, L/D ~8, a sharply POINTED head with the lower jaw jutting past the upper,
# GREEN-BLUE back, bright SILVER sides; a LONG low dorsal along most of the back, a long anal, a small FORKED tail, no pelvics.
def lesser_sandeel(f):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 5, 37, top=[(0, 6.8), (0.3, 6.0), (0.55, 5.6), (0.75, 5.8), (0.9, 6.4), (1, 7.0)],   # real proportions (Khoi 28 Nov):
            bot=[(0, 7.8), (0.3, 8.6), (0.55, 9), (0.75, 8.8), (0.9, 8.2), (1, 7.6)])                      # a pointed snout
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (40, 24, 190) if v < 0.34 else ((90, 3, 240) if v > 0.7 else (82, 6, 220)))
    V.mark([(x, y) for (x, y) in V.mat if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)      # 27 Nov audit: fine scale texture
    V.apply(); finish(cr)
    pass  # jutting lower jaw removed (rule G: no projecting lower jaw) - was: cr.extra += [(cr.x1 + 1, b - 1, A(C(70, 8, 220))), (cr.x1 + 2, b - 1, A(C(56, 10, 220)))]   # jutting jaw
    eye_at(cr, 0.92, 0.3, C(74, 8, 220))
    b_ = BEND[f]
    fins = [fp.tail(cr, 4, 3.5, 'forked', bend=b_, fork=0.5),
            fp.edge(cr, 0.08, 0.74, 2, 'low', lean=0.3, flut=FL[f] * 0.4),
            fp.edge(cr, 0.08, 0.4, 2, 'low', up=False, lean=0.3, flut=-FL[f] * 0.4)]
    fx(fins, *[dict(col=C(70, 10, 210), tip=C(78, 8, 210), alpha=(196, 176))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.82))


# ------------------------------------------------------------------------------------------------ atlantic mackerel 52x18
# photos (Scomber scombrus): a TORPEDO, L/D ~5, a pointed head, a thin tail stalk with small keels; IRIDESCENT BLUE-GREEN back with
# bold dark WAVY TIGER BARS, silver-white belly; TWO small dorsals set far apart, a row of tiny FINLETS behind the second dorsal and
# the anal, a deeply FORKED tail.
def atlantic_mackerel(f):
    W, H = 52, 18
    cr = Creature(W, H)
    outline(cr, 8, 47, top=[(0, 8.2), (0.15, 7.6), (0.4, 6.0), (0.52, 5.6), (0.68, 5.9), (0.84, 6.6), (0.95, 7.6), (1, 8.2)],   # real proportions (Khoi 28 Nov):
            bot=[(0, 9.4), (0.15, 10.2), (0.4, 11.8), (0.52, 12), (0.7, 11.6), (0.86, 10.8), (1, 9.4)])                  # a spindle, pointed head
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (58, 34, 180), (82, 8, 220), (92, 3, 200)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.66) else (back if v < 0.46 + hd(u) else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    for x in range(at(cr, 0.1), at(cr, 0.84), 3):                                                    # wavy tiger bars
        t = cr.prof[x][0]
        V.mark([(x + (1 if k % 2 else 0), t + 1 + k) for k in range(max(1, ypos(cr, x, 0.44) - t))], fixed=C(16, 14, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(70, 14, 200))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.56, 0.68, 3.5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.3, 0.38, 2.5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.28, 0.36, 2.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(46, 24, 200), tip=C(56, 20, 200), alpha=(214, 196))] * 4)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.66))
    px = im.load(); fl = A(C(40, 26, 200))
    for x in range(at(cr, 0.06), at(cr, 0.27), 2):                                                   # finlets above and below
        for y in (cr.prof[x][0] - 1, cr.prof[x][1] + 1):
            if 0 <= y < H and px[x, y][3] < 120: px[x, y] = fl
    return im


# ------------------------------------------------------------------------------------------------ rock gunnel 44x14
# photos (Pholis gunnellus, butterfish): a COMPRESSED RIBBON, L/D ~8, a small blunt head; YELLOW-BROWN mottled darker; a row of about
# a DOZEN BLACK SPOTS RINGED PALE along the base of the long dorsal; a dark bar through the eye; one long low dorsal and a long anal
# joined to a small rounded tail; tiny pectorals.  Static body: the folds ripple.
def rock_gunnel(f):
    W, H = 44, 14
    cr = Creature(W, H)
    outline(cr, 3, 40, top=[(0, 6.8), (0.2, 6), (0.5, 5), (0.8, 4.8), (0.93, 5.2), (1, 6.4)],
            bot=[(0, 7.8), (0.2, 8.6), (0.5, 9.4), (0.8, 9.4), (0.94, 8.8), (1, 7.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (72, 30, 80) if v > 0.72 else (58, 34, 72))
    V.mark(dots(cr, 0.04, 0.86, 0.3, 0.8, 3, 2, jit=1, seed=231), dk=-2)
    for x in range(at(cr, 0.06), at(cr, 0.84), 3):                                                   # black spots ringed pale
        t = cr.prof[x][0]
        V.mark([(x, t + 1)], fixed=C(14, 8, 60)); V.mark([(x - 1, t + 1), (x + 1, t + 1)], fixed=C(84, 20, 85))
    xe = at(cr, 0.93); V.mark([(xe, y) for y in range(cr.prof[xe][0] + 1, cr.prof[xe][1])], fixed=C(26, 14, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.3, C(60, 30, 75))
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.0, 0.88, 1.6, 0.7, waves=2.2),
            ripple(cr, f, 0.0, 0.5, 1.4, 0.6, waves=2.2, up=False, lag=0.8)]
    fx(fins, *[dict(col=C(60, 30, 75), tip=C(66, 26, 75), rays='none')] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.84, pect_v=0.55))


SPECIES = {
    'cw_fifteen_spined_stickleback_swim_42x14_4f.png': (fifteen_spined_stickleback, 42, 14, 1),
    'cw_snake_pipefish_swim_56x12_4f.png': (snake_pipefish, 56, 12, 1),
    'cw_lesser_sandeel_swim_40x14_4f.png': (lesser_sandeel, 40, 14, 1),
    'cw_atlantic_mackerel_swim_52x18_4f.png': (atlantic_mackerel, 52, 18, 1),
    'cw_rock_gunnel_swim_44x14_4f.png': (rock_gunnel, 44, 14, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
