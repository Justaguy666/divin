"""Remake v3, bayou batch 4 (mid-size swimmers): threadfin shad, largemouth bass, freshwater drum, bigmouth buffalo, bowfin.
Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body TRACED from photos with
shapes.outline() (rule A: never start from an approved species' build): a deep compressed shad with a thread dorsal ray, a long
bass with a big jaw and a notched dorsal, a hump-backed drum with a sloping forehead and an underslung mouth, a deep sucker
(buffalo) with a big oblique mouth and a long sickle dorsal, a round-bodied bowfin with a blunt head and a long low dorsal.
Sizes (by plan, Khoi 26 Nov: alligator gar 72 showpiece; paddlefish, both small gars, both catfish and the bass in 48-64;
the rest <= 46): bass 70x34 -> 60x26, drum 62x36 -> 46x26, buffalo 74x40 -> 46x26, bowfin 72x32 -> 46x22, shad 44x26 -> 40x24.
Photos: Wikimedia Commons / iNaturalist / FishBase (26 Nov 2026).
usage: python remake_v3_by4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge

P = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def paint(im, pts, col, a=255, only_empty=False):
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and (not only_empty or px[x, y][3] == 0): px[x, y] = P(col, a)


# ------------------------------------------------------------------------------------------------ threadfin shad 40x24
# photos (Dorosoma petenense; open bayou schools): a DEEP, COMPRESSED herring, L/D ~3, a small terminal mouth, a big eye; blue-grey
# back, bright SILVER flank, a dark SHOULDER SPOT behind the gill; the last dorsal ray drawn out into a long THREAD trailing back; a
# long low anal, a deeply forked tail tinged YELLOW, yellowish fins.
def threadfin_shad(f):
    W, H = 40, 24
    cr = Creature(W, H)
    outline(cr, 7, 36, top=[(0, 10.6), (0.14, 9), (0.4, 6.6), (0.6, 6.4), (0.8, 7.4), (0.94, 9.4), (1, 11.4)],
            bot=[(0, 13.6), (0.16, 15.4), (0.42, 17.6), (0.66, 17.4), (0.84, 15.8), (0.95, 14), (1, 12.6)])
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, silver, belly = (56, 18, 230), (84, 4, 220), (90, 3, 200)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.8 else silver))
    V.mark(line_at(cr, 0.06, 0.8, 0.28), dk=-2)
    xs = at(cr, 0.76); ys = ypos(cr, xs, 0.32)
    V.mark([(xs, ys), (xs - 1, ys), (xs, ys + 1), (xs - 1, ys + 1)], fixed=C(26, 10, 240))           # shoulder spot
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(82, 6, 220))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 6, 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.44, 0.58, 4, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.08, 0.38, 2.5, 'low', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.56, 3, width=2, angle=45, flut=FL[f])]
    fx(fins, dict(col=C(74, 52, 95), tip=C(80, 60, 95)), *[dict(col=C(80, 30, 95), tip=C(84, 34, 95))] * 3)
    im = cr.render(paired(cr, fins, f))
    x0 = at(cr, 0.44); y0 = cr.prof[x0][0] - 1; sw = [0, 1, 0, -1][f]
    paint(im, [(x0 - k, y0 - (1 if k < 4 else 0) + (sw if k > 6 else 0)) for k in range(1, 11)], C(84, 10, 100), 220, True)   # the thread
    return im


# ------------------------------------------------------------------------------------------------ largemouth bass 60x26
# photos (Micropterus salmoides; the bayou's top predator): a LONG heavy bass, L/D ~3.6, depth kept to the head (no taper), a BIG
# MOUTH with the jaw reaching BEHIND the eye; green-olive back, a dark irregular BLOTCHY BAND along the side, a white belly; the
# spiny and soft dorsals almost SEPARATED by a deep notch; an emarginate tail; olive fins.
def largemouth_bass(f):
    W, H = 60, 26
    cr = Creature(W, H)
    outline(cr, 10, 55, top=[(0, 11.2), (0.12, 10), (0.36, 7.6), (0.56, 6.8), (0.76, 6.8), (0.9, 7.6), (0.97, 9), (1, 10.6)],
            bot=[(0, 14.6), (0.14, 16.4), (0.4, 18.6), (0.66, 18.8), (0.86, 18.2), (0.96, 16.6), (1, 14)])
    narrow_mouth(cr, 4, drop=0.2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (48, 34, 120), (62, 30, 115), (86, 8, 100)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.7) else (back if v < 0.28 else flank))
    random.seed(91); band = []
    for x in range(at(cr, 0.02), at(cr, 0.84)):
        yb = ypos(cr, x, 0.48 + 0.05 * math.sin(x * 0.9)); band += [(x, yb), (x, yb + 1)]
        if random.random() < 0.35: band.append((x, yb - 1))
    V.mark(band, fixed=C(28, 22, 120))                                                                # blotchy band
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: x = at(cr, 0.9); y = ypos(cr, x, 0.62); V.mark([(x - k, y + (k // 3)) for k in range(5)], dk=-4)   # jaw line past the eye
    V.apply(); finish(cr)
    set_eye(cr, 0.92, 3, C(58, 34, 80))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 7, 'emarginate', bend=b * 0.8),
            fp.spiny(cr, 0.5, 0.7, 4.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.24, 0.46, 5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.34, 4.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=3, angle=40, flut=FL[f])]
    m = C(52, 26, 115)
    fx(fins, *[dict(col=m, tip=C(58, 24, 115))] * 4, dict(col=C(70, 16, 110), tip=C(76, 12, 110), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ freshwater drum 46x26
# photos (Aplodinotus grunniens; muddy bayous and rivers): a HUMP-BACKED fish, the back rising steeply behind a SLOPING FOREHEAD, a
# blunt snout over an UNDERSLUNG mouth, L/D ~2.8; silvery grey with a bronze-olive back; a LONG dorsal (a short high spiny part and
# a long soft part to the tail), a short anal with a heavy 2nd spine, a POINTED-ROUNDED tail, white pelvics with a short filament.
def freshwater_drum(f):
    W, H = 46, 26
    cr = Creature(W, H)
    outline(cr, 7, 42, top=[(0, 12), (0.12, 10.6), (0.36, 8.2), (0.58, 6.2), (0.7, 6), (0.8, 7.2), (0.9, 9.6), (0.97, 12), (1, 13.6)],
            bot=[(0, 14.8), (0.14, 16.8), (0.4, 19.2), (0.66, 19.4), (0.86, 18.4), (0.96, 16.8), (1, 15.4)])
    narrow_mouth(cr, 2, drop=0.6)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (56, 22, 85), (74, 8, 120), (86, 4, 110)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.76) else (back if v < 0.3 else flank))
    V.mark(dots(cr, 0.06, 0.8, 0.12, 0.64, 2, 2, seed=92), dk=-1)                                     # scale rows
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 4, C(70, 10, 110))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.7),
            fp.spiny(cr, 0.56, 0.68, 4.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.06, 0.54, 3.5, 'low', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.3, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=2, angle=42, flut=FL[f])]
    m = C(66, 8, 110)
    fx(fins, *[dict(col=m, tip=C(72, 6, 110))] * 4, dict(col=C(88, 4, 100), tip=C(90, 3, 100), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ bigmouth buffalo 46x26
# photos (Ictiobus cyprinellus; sluggish bayous): a big deep-bodied SUCKER, L/D ~2.8, a rounded back, NO barbels, a LARGE OBLIQUE
# TERMINAL MOUTH (the biggest of the suckers); olive-bronze back, slate-bronze flank, a pale belly; a LONG SICKLE DORSAL from mid-
# back almost to the tail (high in front, low behind), a short anal, a forked tail; dusky slate fins.
def bigmouth_buffalo(f):
    W, H = 46, 26
    cr = Creature(W, H)
    outline(cr, 8, 42, top=[(0, 12.2), (0.12, 10.6), (0.36, 7.8), (0.56, 6.8), (0.74, 7), (0.88, 8.6), (0.96, 10.4), (1, 12)],
            bot=[(0, 15), (0.16, 17.2), (0.42, 19.4), (0.66, 19.4), (0.86, 18.2), (0.96, 16.4), (1, 14.4)])
    narrow_mouth(cr, 4, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (44, 22, 85), (56, 20, 80), (76, 12, 80)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.78) else (back if v < 0.3 else flank))
    V.mark([(x, y) for x in range(at(cr, 0.06), at(cr, 0.82)) for y in range(ypos(cr, x, 0.1), ypos(cr, x, 0.74))
            if (x + 2 * y) % 4 == 0], dk=-2)                                                           # big scale grid
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(60, 20, 80))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 6, 'forked', bend=b, fork=0.45),
            fp.edge(cr, 0.1, 0.62, 7, 'falcate', lean=0.25, flut=FL[f]),
            fp.edge(cr, 0.16, 0.28, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.58, 4, width=2, angle=42, flut=FL[f])]
    m = C(40, 14, 85)
    fx(fins, *[dict(col=m, tip=C(46, 12, 85))] * 3, dict(col=m, tip=C(46, 12, 85), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ bowfin 46x20
# photos (Amia calva; weedy swamp backwaters, a living fossil): a THICK ROUND body, L/D ~4.2 (deeper than a snakehead), depth kept to a BLUNT, broad head with
# short TUBE NOSTRILS and a big mouth; olive with dark RETICULATE mottling, a pale belly; a VERY LONG LOW DORSAL along most of the
# back, a short anal, a ROUNDED tail with a BLACK EYESPOT ringed orange at its upper base (males); olive-green fins mottled dark.
def bowfin(f):
    W, H = 46, 22
    cr = Creature(W, H)
    outline(cr, 7, 43, top=[(0, 9.6), (0.12, 8.6), (0.4, 7.2), (0.7, 6.8), (0.88, 7.2), (0.96, 8.4), (1, 10.2)],
            bot=[(0, 13), (0.16, 14.4), (0.44, 15.6), (0.74, 15.6), (0.9, 15), (0.98, 13.8), (1, 12.6)])
    narrow_mouth(cr, 3, drop=0.1)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (46, 30, 120), (56, 30, 115), (76, 22, 100)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.3 else flank))
    random.seed(95); net = []
    for _ in range(26):                                                                               # irregular dark net blotches
        x = at(cr, random.uniform(0.06, 0.84)); y = ypos(cr, x, random.uniform(0.08, 0.66))
        net += [(x, y), (x + 1, y)] + ([(x, y + 1)] if random.random() < 0.5 else [])
    V.mark(net, dk=-4)
    xs = at(cr, 0.03); ys = ypos(cr, xs, 0.24)                                                        # the tail-base eyespot
    V.mark([(xs + dx, ys + dy) for dx in (0, 1) for dy in (0, 1)], fixed=C(14, 6, 100))
    V.mark([(xs - 1, ys), (xs + 2, ys + 1), (xs, ys - 1), (xs + 1, ys + 2)], fixed=C(66, 56, 60))
    V.apply(); finish(cr)
    set_eye(cr, 0.92, 2, C(56, 24, 90))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.14, 0.66, 4, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.16, 0.26, 3, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=45, flut=FL[f])]
    m = C(48, 34, 135); dk = C(28, 18, 130)
    fx(fins, *[dict(col=m, tip=C(54, 30, 135), spots=(dk, 2, 2, 1))] * 3, dict(col=m, tip=C(54, 30, 135), rays='none'))
    im = cr.render(paired(cr, fins, f))
    t, b_ = cr.prof[cr.x1]
    paint(im, [(cr.x1 + 1, t), (cr.x1 + 1, t - 1)], C(40, 20, 110), 255, True)                        # tube nostril
    return im


SPECIES = {
    'by_threadfin_shad_swim_40x24_4f.png': (threadfin_shad, 40, 24, 1),
    'by_largemouth_bass_swim_60x26_4f.png': (largemouth_bass, 60, 26, 1),
    'by_freshwater_drum_swim_46x26_4f.png': (freshwater_drum, 46, 26, 1),
    'by_bigmouth_buffalo_swim_46x26_4f.png': (bigmouth_buffalo, 46, 26, 1),
    'by_bowfin_swim_46x22_4f.png': (bowfin, 46, 22, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
