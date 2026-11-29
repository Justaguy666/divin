"""Remake v3, forest stream batch 5 (big and long fish): american shad, muskellunge, walleye, sauger, american brook lamprey.
Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern, fins from photos (Wikimedia Commons /
iNaturalist / USFWS plates, 25 Nov 2026); render refs: ac taimen / lenok (big predators), cs florida gar (long predator, v3),
ac siberian dace (silver).  Sizes cut hard (rule B, frames <= 64): shad 60x32 -> 46x26, muskellunge 80x28 -> 62x22, walleye
66x28 -> 54x22, sauger 62x26 -> 46x20, lamprey 48x16 -> 46x14 (its old sheet broke the A-B-A-C cycle).
usage: python remake_v3_fs5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx


# ------------------------------------------------------------------------------------------------ american shad 46x26
# photos (Alosa sapidissima; spawning run): a deep, COMPRESSED herring, L/D ~3.5; bright silver with a metallic blue-green back,
# a row of DARK SPOTS behind the gill cover (one big, then 3-4 smaller fading back), a saw-edged belly keel, an upper jaw notch;
# a deeply FORKED tail dusky at the edge, small clear fins.
def american_shad(f):
    W, H = 46, 26
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=11.5, m=0.52, ped=0.26, snout=0.3, top_k=0.48, a_tail=1.6, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, silver, belly = (58, 20, 200), (82, 5, 215), (86, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.76 else silver))
    V.mark(dots(cr, 0.1, 0.8, 0.26, 0.6, 3, 2), dk=-1)                                               # faint scale net
    x = at(cr, 0.76); y = ypos(cr, x, 0.3)
    V.mark([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)], fixed=C(22, 6, 220))                    # shoulder spot
    for k, u in enumerate((0.68, 0.61, 0.54)):
        xx = at(cr, u); V.mark([(xx, ypos(cr, xx, 0.34 + 0.02 * k))], fixed=C(34 + 6 * k, 6, 220))
    V.mark([(x, cr.prof[x][1] - 1) for x in range(at(cr, 0.2), at(cr, 0.82), 2)], dk=-2)              # belly keel scutes
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(80, 6, 100))
    b = BEND[f]
    fins = [fp.tail(cr, 10, 9, 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.46, 0.6, 5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.14, 0.32, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.48, 3, width=2, angle=45, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=60, flut=-FL[f])]
    fx(fins, dict(col=C(74, 8, 200), tip=C(46, 12, 210), tip_from=0.8), dict(col=C(74, 8, 200), tip=C(80, 6, 200)),
       dict(col=C(80, 6, 200), tip=C(84, 5, 200)), dict(col=C(82, 5, 200), tip=C(86, 4, 200), rays='none'),
       dict(col=C(82, 5, 200), tip=C(86, 4, 200), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ muskellunge 62x22
# photos (Esox masquinongy; tiger / barred musky, river fish): a long PIKE, L/D ~6, a flat DUCK-BILL snout with a long jaw; light
# olive-silver with dark BARS and spots on the side (barred phase), a darker olive back, a pale belly; the dorsal and anal set
# FAR BACK near the tail, a forked tail with pointed lobes; fins red-brown with dark spots.
def muskellunge(f):
    W, H = 62, 22
    cr = Creature(W, H)
    body(cr, W, H, L=50, depth=8, m=0.36, ped=0.5, snout=0.32, top_k=0.48, a_tail=2.0, a_head=2.2, bot_tail=2.0, bot_head=1.7,
         x_head=W - 3, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (52, 24, 110), (70, 20, 100), (84, 10, 95)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    for i, u in enumerate([0.08 + 0.065 * k for k in range(11)]):                                    # dark bars, broken
        V.mark([p for p in vbar(cr, u, 0.18, 0.72, w=1) if (p[1] + i) % 3], dk=-5)
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: V.mark([(x, ypos(cr, x, 0.54)) for x in range(cr.x1 - 6, cr.x1 + 1)], dk=-4)                     # long jaw line
    xo = at(cr, 0.8); V.mark([(xo - (1 if 0.3 < (y - cr.prof[xo][0]) / (cr.prof[xo][1] - cr.prof[xo][0]) < 0.7 else 0), y)
                              for y in range(ypos(cr, xo, 0.2), ypos(cr, xo, 0.9) + 1)], dk=-5)            # gill cover edge
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.26, C(74, 20, 90))
    b = BEND[f]; rb, dk = C(56, 34, 56), (C(30, 10, 60), 2, 2, 1)
    fins = [fp.tail(cr, 8, 6, 'forked', bend=b * 0.8, fork=0.5),
            fp.edge(cr, 0.06, 0.2, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.18, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.4, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.78, 7, width=4, angle=44, flut=-FL[f])]                               # pectoral, low behind the gill
    fx(fins, dict(col=rb, tip=C(60, 30, 58), spots=dk), dict(col=rb, tip=C(60, 30, 58), spots=dk), dict(col=rb, tip=C(60, 30, 58), spots=dk),
       dict(col=C(62, 30, 58), tip=C(66, 26, 60), rays='none'), dict(col=rb, tip=C(60, 30, 58), rays='lines', every=2, ray_dl=8))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ walleye 54x22
# photos (Sander vitreus; river fish): a long perch, L/D ~5, a big mouth with canines and a LARGE GLASSY eye (pale, opaque look);
# olive-gold flank with brassy flecks, 5-6 faint dark saddles, a white belly; two SEPARATE dorsals, the spiny one with a BLACK
# BLOTCH at its rear base; the tail's LOWER LOBE TIPPED WHITE (with the anal tip) - the tell against the sauger.
def walleye(f):
    W, H = 54, 22
    cr = Creature(W, H)
    body(cr, W, H, L=43, depth=8.5, m=0.48, ped=0.36, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.3, bot_tail=1.5, bot_head=1.5,
         x_head=W - 3, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (54, 28, 96), (70, 36, 88), (86, 8, 92)
    V.fill(lambda x, y, u, v: back if v < 0.3 + hd(u) else (belly if v > 0.78 else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark(dots(cr, 0.1, 0.82, 0.3, 0.7, 3, 2, jit=1, seed=4), fixed=C(78, 40, 88))                  # brassy flecks
    for u in (0.16, 0.3, 0.44, 0.58, 0.7): V.mark(vbar(cr, u, 0.0, 0.42, w=2), dk=-2)                # faint saddles
    V.apply(); finish(cr)
    x = at(cr, 0.88); t, b_ = cr.prof[x]; ye = int(round(t + (b_ - t) * 0.3))                         # big glassy eye
    cr.eye = (x, ye, C(80, 12, 90)); cr.extra += [(x + 1, ye, C(80, 12, 90) + (255,)), (x + 1, ye - 1, C(84, 8, 90) + (255,))]
    b = BEND[f]; ol = C(62, 28, 90)
    fins = [fp.tail(cr, 8, 6, 'forked', bend=b * 0.8, fork=0.4),
            fp.spiny(cr, 0.5, 0.74, 4.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.24, 0.44, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.3, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.62, 4, width=2, angle=45, flut=FL[f])]
    fx(fins, dict(col=ol, tip=C(66, 26, 90)), dict(col=ol, tip=C(66, 26, 90), spots=(C(30, 10, 80), 2, 2, 1)),
       dict(col=ol, tip=C(66, 26, 90)), dict(col=ol, tip=C(92, 3, 100), tip_from=0.6, rays='sparse'), dict(col=C(66, 28, 90), tip=C(70, 26, 90), rays='none'))
    im = cr.render(paired(cr, fins, f)); px = im.load()
    xs = sorted({x for x, y in fins[1]['px']}); xb = xs[0]
    for x in (xb, xb + 1):                                                                           # black blotch at the spiny dorsal's rear base
        for y in range(cr.prof[x][0] - 2, cr.prof[x][0]):
            if px[x, y][3] and px[x, y][3] < 250: px[x, y] = C(18, 4, 80) + (240,)
    ys = [y for x, y in fins[0]['px'] if x == min(xx for xx, _ in fins[0]['px'])]                     # white lower tail tip
    for x, y in fins[0]['px']:
        if y >= max(yy for _, yy in fins[0]['px']) - 1 and px[x, y][3]: px[x, y] = C(92, 3, 100) + (240,)
    return im


# ------------------------------------------------------------------------------------------------ sauger 46x20
# photos (Sander canadensis; big rivers): slimmer than the walleye, L/D ~5.6; brassy-tan with 3-4 sharp dark brown SADDLES that
# reach down the side and dark blotches between, a white belly, a glassy eye; the spiny dorsal with ROWS of black SPOTS (no rear
# blotch), the tail barred dark, no white lower tip.
def sauger(f):
    W, H = 46, 20
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=7, m=0.48, ped=0.36, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.3, bot_tail=1.5, bot_head=1.5,
         x_head=W - 3, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (60, 30, 80), (72, 30, 78), (86, 8, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    for u in (0.16, 0.36, 0.56): V.mark(vbar(cr, u, 0.0, 0.66, w=3), fixed=C(34, 16, 60))           # sharp saddles
    for u in (0.26, 0.46, 0.66): x = at(cr, u); V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x, 0.5))], dk=-4)
    V.apply(); finish(cr)
    x = at(cr, 0.88); t, b_ = cr.prof[x]; ye = int(round(t + (b_ - t) * 0.3))
    cr.eye = (x, ye, C(80, 12, 90)); cr.extra += [(x + 1, ye, C(80, 12, 90) + (255,))]
    b = BEND[f]; ol, dk = C(68, 22, 78), (C(26, 8, 60), 2, 2, 1)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=b * 0.8, fork=0.4),
            fp.spiny(cr, 0.5, 0.74, 4, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.24, 0.44, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.3, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.62, 4, width=2, angle=45, flut=FL[f])]
    fx(fins, dict(col=ol, tip=C(72, 20, 78), bands=(C(30, 10, 60), 2)), dict(col=ol, tip=C(72, 20, 78), spots=dk),
       dict(col=ol, tip=C(72, 20, 78), spots=dk), dict(col=C(80, 10, 85), tip=C(84, 8, 85), rays='none'),
       dict(col=C(72, 18, 80), tip=C(76, 16, 80), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ american brook lamprey 46x14
# photos (Lethenteron appendix; creek adults): an eel-shaped lamprey, no paired fins and no jaws - a round ORAL DISC under the
# head, a small eye, a row of 7 GILL PORES behind it; smooth grey-brown, darker on the back, a pale yellowish belly; two low dorsal
# fins on the rear half running into a small spade-shaped tail.  Rests in a gentle curve.
def american_brook_lamprey(f):
    W, H = 46, 14
    cr = Creature(W, H)
    body(cr, W, H, L=39, depth=4.5, m=0.55, ped=0.3, snout=0.5, top_k=0.5, a_tail=1.2, a_head=2.0, bot_tail=1.2, bot_head=2.0,
         x_head=W - 3, yc=6.5, arch=1.8, arch_waves=1.0)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.34)
    back, flank, belly = (48, 12, 70), (60, 14, 75), (78, 18, 88)
    V.fill(lambda x, y, u, v: back if v < 0.36 else (belly if v > 0.7 else flank))
    xg = at(cr, 0.8)
    V.mark([(xg - 2 * k, ypos(cr, xg - 2 * k, 0.45)) for k in range(7)], dk=-4)           # 7 gill pores
    V.apply(); finish(cr)
    x = cr.x1 - 1; t, b_ = cr.prof[x]; cr.extra += [(x, b_ + 1, C(70, 18, 60) + (255,)), (x + 1, b_, C(70, 18, 60) + (255,))]   # oral disc
    eye_at(cr, 0.92, 0.3, C(66, 12, 80))
    b = BEND[f]; mem = C(62, 14, 75)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.4),
            fp.edge(cr, 0.06, 0.24, 2, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.3, 0.44, 1.6, 'low', lean=0.3, flut=FL[f] * 0.5)]
    fx(fins, dict(col=mem, tip=C(66, 12, 75), rays='none'), dict(col=mem, tip=C(66, 12, 75), rays='none'),
       dict(col=mem, tip=C(66, 12, 75), rays='none'))
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


SPECIES = {
    'fs_american_shad_swim_46x26_4f.png': (american_shad, 46, 26, 1),
    'fs_muskellunge_swim_62x22_4f.png': (muskellunge, 62, 22, 1),
    'fs_walleye_swim_54x22_4f.png': (walleye, 54, 22, 1),
    'fs_sauger_swim_46x20_4f.png': (sauger, 46, 20, 1),
    'fs_american_brook_lamprey_swim_46x14_4f.png': (american_brook_lamprey, 46, 14, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
