"""hillstream (hs) remake v3, batch 5: torrent catfishes hs28-hs30 (crawl: move / idle rows). House way: outline + Vol + fx fins
(fins fixed to the rest pose), paired(floor=True), barbels, pectoral fans over the stone."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math, random
from PIL import Image
from volume import *
from volume import dots, barbel
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import adipose, pectoral_over
from sp_a import BEND, FL
from remake_v3_cs7 import amp
from remake_v3_fs2 import fx
from remake_v3_hs2 import texture


def whiskers(cr, fl, col, long=4):
    t, b = cr.prof[cr.x1]
    barbel(cr, (cr.x1, t + 1), [(2, -1), (3, -2)], col, sway=fl)                                       # nasal
    barbel(cr, (cr.x1 - 1, b - 1), [(2, 1)] + [(2 + k, 1 + k // 2) for k in range(1, long)], col, sway=-fl)   # maxillary
    barbel(cr, (cr.x1 - 3, b), [(1, 1)], col)                                                         # chin


# ------------------------------------------------------------------------------------------------ three-lined torrent catfish 44x14
# glypto_01 (Day's plate), glypto_22: a slim torrent catfish, the head flat and broad, the body tapering to a long slender tail stem;
# olive-brown with THREE PALE CREAM LINES (one down the middle of the flank, one each side of the back - from the side the mid line
# and the upper one show); a tall pointed dorsal with a stout spine, a long adipose, a deeply FORKED tail; broad flat pectorals and
# pelvics spread on the stone (thoracic sucker); small eyes high on the head.
def glyptothorax(f, md='move'):
    W, H = 44, 14
    cr = Creature(W, H)
    outline(cr, 7, 40, top=[(0, 8.6), (0.3, 7.6), (0.55, 6.2), (0.72, 5.6), (0.86, 6.2), (1, 9.0)],
            bot=[(0, 10.6), (0.3, 11.6), (0.55, 12.6), (0.88, 12.8), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, flank, belly = (40, 18, 80), (50, 18, 78), (74, 12, 80)
    V.fill(lambda x, y, u, v: back if v < 0.35 else (belly if v > 0.8 else flank))
    V.mark(texture([(x, y) for x in range(cr.x0, cr.x1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.7))
                    if (x + y) % 5 == 0]), dk=-3)
    cream = (80, 18, 86)
    V.mark([(x, ypos(cr, x, 0.52)) for x in range(cr.x0, at(cr, 0.84))], mat=cream)                      # mid-flank line
    V.mark([(x, ypos(cr, x, 0.2)) for x in range(at(cr, 0.08), at(cr, 0.8)) if (x * 7) % 11], mat=cream)  # back line
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 16, 82))
    b, fl = amp(f, md)
    whiskers(cr, fl, C(56, 16, 80), long=4)
    mem, tip, dk = C(56, 18, 80), C(72, 14, 84), C(32, 14, 80)
    fins = [fp.tail(cr, 7, 4.4, 'forked', bend=b * 0.6),
            fp.edge(cr, 0.6, 0.76, 5.4, 'falcate', lean=0.5, flut=fl),
            fp.edge(cr, 0.12, 0.24, 2.6, 'rounded', up=False, lean=0.5, flut=-fl)]
    fx(fins, dict(col=mem, tip=tip, lead=dk), dict(col=mem, tip=tip, lead=dk), dict(col=mem, tip=tip))
    fins.append(adipose(cr, at(cr, 0.14), at(cr, 0.4), C(46, 18, 80), h=1))
    xp = at(cr, 0.8); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 6, 3, C(60, 16, 80), rim=None, a=210, flap=fl)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.5))


# ------------------------------------------------------------------------------------------------ wasp stream catfish 32x12
# Akysis (no free photo of A. vespa itself - akysis_02 / _23 / _24, same genus): a tiny stout catfish with a rough granular skin,
# the head broad and flat; PALE YELLOW-CREAM crossed by broad DARK BROWN-BLACK SADDLES like a wasp's bands (head, under the dorsal,
# behind the adipose, the tail stem); a tall dark DORSAL with a pale tip, a small adipose, a short truncate tail with a dark band;
# four pairs of barbels.
def akysis(f, md='move'):
    W, H = 32, 12
    cr = Creature(W, H)
    outline(cr, 6, 29, top=[(0, 7.6), (0.3, 6.8), (0.55, 5.4), (0.75, 5.0), (0.9, 5.6), (1, 7.8)],
            bot=[(0, 9.0), (0.3, 10.0), (0.55, 10.8), (0.88, 10.8), (1, 9.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    yel, belly, band = (80, 40, 88), (86, 18, 88), (22, 10, 60)
    V.fill(lambda x, y, u, v: belly if v > 0.8 else yel)
    for u0, u1 in ((0.0, 0.1), (0.26, 0.38), (0.56, 0.68), (0.88, 0.96)):                              # the wasp bands
        V.mark([(x, y) for x in range(at(cr, u0), at(cr, u1) + 1) for y in range(cr.prof[x][0] + 1, ypos(cr, x, 0.82))],
               fixed=C(*band))
    V.mark([(x, y) for x in range(cr.x0, cr.x1) for y in range(cr.prof[x][0] + 1, cr.prof[x][1]) if (x * 3 + y * 5) % 11 == 0],
           dk=-2)                                                                                     # granular skin (light: the bands read)
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 20, 80))
    b, fl = amp(f, md)
    whiskers(cr, fl, C(62, 20, 80), long=3)
    dk, pale = C(28, 12, 60), C(80, 24, 86)
    fins = [fp.tail(cr, 4, 3.4, 'emarginate', bend=b * 0.5),
            fp.edge(cr, 0.58, 0.7, 4.6, 'falcate', lean=0.4, flut=fl),
            fp.edge(cr, 0.1, 0.2, 2.2, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, dict(col=C(66, 26, 84), tip=pale, bands=(dk, 3)), dict(col=dk, tip=pale, tip_from=0.7), dict(col=C(70, 24, 84), tip=pale))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.26), C(60, 24, 80), h=1))
    xp = at(cr, 0.76); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 5, 3, C(68, 24, 84), rim=None, a=210, flap=fl)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.46))


# ------------------------------------------------------------------------------------------------ chinese torrent catfish 42x14
# Liobagrus (no free photo of L. styani - lio_02 / _04 / _24, same genus): a long soft eel-like catfish, the head flat and wide,
# tiny eyes; ONE COLOUR, reddish ORANGE-BROWN, paler below; a small dorsal well forward, the ADIPOSE a long low keel that runs
# into the ROUNDED tail (one continuous fin edge, paler rim), the anal long too; four pairs of barbels, the maxillary long.
def liobagrus(f, md='move'):
    W, H = 42, 14
    cr = Creature(W, H)
    outline(cr, 6, 38, top=[(0, 8.6), (0.3, 7.6), (0.6, 6.8), (0.85, 6.6), (1, 9.0)],
            bot=[(0, 11.0), (0.3, 12.0), (0.6, 12.6), (0.88, 12.6), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    rust, belly = (52, 30, 58), (70, 22, 70)
    V.fill(lambda x, y, u, v: belly if v > 0.78 else rust)
    V.mark(dots(cr, 0.06, 0.86, 0.15, 0.6, 4, 3, jit=1, seed=3001), dk=-2)                             # a faint mottle, no stripe
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 24, 66))
    b, fl = amp(f, md)
    whiskers(cr, fl, C(60, 26, 66), long=5)
    mem, tip = C(56, 28, 60), C(74, 22, 72)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.68, 0.76, 3.4, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.0, 0.5, 1.6, 'low', lean=0.3),                                              # adipose keel run into the tail
            fp.edge(cr, 0.02, 0.34, 2.2, 'low', up=False, lean=0.3, flut=-fl)]
    fx(fins, *[dict(col=mem, tip=tip, tip_from=0.7)] * 4)
    xp = at(cr, 0.8); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 5, 3, C(60, 26, 64), rim=None, a=210, flap=fl)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.5))


SPECIES = {
    'hs_glyptothorax_trilineatus_move_44x14_4f.png': (glyptothorax, 44, 14, 2),
    'hs_akysis_vespa_move_32x12_4f.png': (akysis, 32, 12, 2),
    'hs_liobagrus_styani_move_42x14_4f.png': (liobagrus, 42, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
