"""ancient cold lake (ac) remake v3, batch 1 - the spritesig round (Khoi 27 Nov 2026): species that shared another species'
build get their own: koayu (shared one generic body with siberian dace / black neon / penguin / rummy nose), khovsgol and white
grayling (shared the black grayling's body), ohrid trout (shared the lenok's), ohrid spirlin (shared the biwa higai's).  Sizes
kept.  House way (body / Vol / fx fins / paired), fins pale and filled like the ac sprites.  Photos: Wikimedia / iNaturalist."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os
from PIL import Image
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, minnow_fins
from remake_v3_fs2 import fx
from remake_v3_hs3 import smooth
from finkit import adipose


def ac_fins(fins, **kw):
    for fn in fins:
        d = dict(col=C(78, 12, 85), tip=C(84, 10, 85), rays='none', rim='none', alpha=(170, 140)); d.update(kw); fn['fx'] = d


# ------------------------------------------------------------------------------------------------ koayu 32x28
# koayu_01 / _02 / _03 (Plecoglossus altivelis ryukyuensis): a SLENDER, long ayu with a small POINTED head; pale olive-grey back,
# silvery flank, a small YELLOW-ORANGE spot behind the gill; a fairly tall dorsal mid-body, a long low ADIPOSE, yellowish fins.
def koayu(f):
    W, H = 32, 28
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=6.2, m=0.56, ped=0.3, snout=0.4, top_k=0.48, a_tail=1.7, a_head=1.6, yc=14)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.3)
    V.fill(lambda x, y, u, v: (64, 16, 100) if v < 0.34 else ((86, 6, 90) if v > 0.72 else (78, 8, 95)))
    xs = at(cr, 0.76); ys = ypos(cr, xs, 0.4)
    V.mark([(xs, ys), (xs + 1, ys), (xs, ys + 1)], fixed=C(74, 52, 80))                                # the gill spot
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(74, 20, 90))
    fins = minnow_fins(cr, f, tail=(6, 4.6), dors=(0.44, 0.58, 5), anal=(0.12, 0.3, 3))
    ac_fins(fins, col=C(80, 26, 92), tip=C(84, 22, 92))
    fins.append(adipose(cr, at(cr, 0.1), at(cr, 0.26), C(72, 14, 95), h=1))                          # the long adipose
    return cr.render(paired(cr, fins, f))


def grayling_sail(cr, f, u0, u1, h, col, tip, spots):
    s = fp.edge(cr, u0, u1, h, 'sail', lean=0.7, flut=FL[f] * 0.6)
    s['fx'] = dict(col=col, tip=tip, tip_from=0.7, spots=spots, rays='none', rim='none', alpha=(220, 200)); return s


# ------------------------------------------------------------------------------------------------ khovsgol grayling 42x32
# khovs_21 / _22 (Thymallus nigrescens, the Khovsgol grayling; arctic grayling for the fin): a COMPACT, deep grayling with a
# small head; dark bronze-brown, scattered dark spots on the front half; a HUGE rounded SAIL dorsal reaching to the adipose, purple
# with rows of orange-red spots and a pale edge.
def khovsgol_grayling(f):
    W, H = 42, 32
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=10.4, m=0.58, ped=0.32, snout=0.32, top_k=0.56, a_tail=1.4, a_head=1.5, yc=19)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.36)
    V.fill(lambda x, y, u, v: (34, 14, 70) if v < 0.3 else ((60, 10, 75) if v > 0.76 else (44, 16, 72)))
    V.mark(dots(cr, 0.5, 0.82, 0.3, 0.6, 3, 3, jit=1, seed=81), fixed=C(22, 8, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(60, 20, 70))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'forked', bend=b, fork=0.45), fp.edge(cr, 0.1, 0.28, 3.4, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.56, 4, width=2, angle=40, flut=FL[f])]
    ac_fins(fins, col=C(50, 14, 72), tip=C(58, 12, 72), alpha=(200, 180))
    fins.append(grayling_sail(cr, f, 0.28, 0.66, 9.5, C(40, 30, 320), C(72, 20, 320), (C(56, 48, 40), 2, 2, 1)))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.2), C(40, 14, 72), h=1))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ white grayling 42x32
# wgray_01 / _02 / _21 (Thymallus brevirostris, the Mongolian grayling): the BIG one - LONG and LOW with a BIG HEAD and a wide
# mouth; golden-olive with fine dark LINES along the scale rows and a few dark spots behind the head; a LOWER, longer dorsal than
# the other graylings, grey-green with rows of pale spots.
def white_grayling(f):
    W, H = 42, 32
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=8.2, m=0.62, ped=0.3, snout=0.52, top_k=0.52, a_tail=1.8, a_head=2.1, yc=19)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.34)
    V.fill(lambda x, y, u, v: (54, 22, 95) if v < 0.32 else ((84, 10, 90) if v > 0.76 else (68, 24, 92)))
    for v in (0.42, 0.54, 0.66):                                                                       # lines along the scale rows
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.06), at(cr, 0.8)) if x % 4], dk=-2)
    V.mark(dots(cr, 0.72, 0.84, 0.3, 0.55, 2, 2, jit=1, seed=82), fixed=C(30, 10, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(66, 24, 90))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5.4, 'forked', bend=b, fork=0.5), fp.edge(cr, 0.1, 0.26, 3.2, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.56, 4, width=2, angle=40, flut=FL[f])]
    ac_fins(fins, col=C(70, 18, 90), tip=C(78, 16, 90))
    fins.append(grayling_sail(cr, f, 0.3, 0.7, 6.4, C(56, 14, 160), C(76, 10, 160), (C(80, 10, 100), 2, 2, 1)))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.2), C(56, 18, 92), h=1))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ ohrid trout 44x28
# otrout_01 / _02 / _21 (Salmo letnica): a DEEP-BODIED lake trout with a BLUNT head; olive-brown back, silvery-pink flank with a
# faint PINK band, many small BLACK and a few RED spots; a SQUARE-ish broad tail, an ADIPOSE, olive fins.
def ohrid_trout(f):
    W, H = 44, 28
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=11, m=0.5, ped=0.36, snout=0.3, top_k=0.55, a_tail=1.4, a_head=1.7, yc=14)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.36)
    V.fill(lambda x, y, u, v: (48, 22, 95) if v < 0.3 else ((84, 10, 60) if v > 0.76 else (70, 16, 40)))
    V.mark(line_at(cr, 0.1, 0.8, 0.52, thick=2), mat=(66, 26, 20))                                     # the pink band
    V.mark(dots(cr, 0.08, 0.84, 0.1, 0.62, 3, 3, jit=1, seed=83), fixed=C(22, 8, 60))                  # black spots
    V.mark(dots(cr, 0.2, 0.7, 0.42, 0.6, 6, 4, jit=1, seed=84), fixed=C(50, 50, 32))                    # a few red
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(70, 20, 90))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6.4, 'truncate', bend=b), fp.edge(cr, 0.46, 0.6, 5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.26, 3.8, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.5, 4, width=2, angle=40, flut=FL[f])]
    ac_fins(fins, col=C(58, 16, 90), tip=C(64, 14, 90), alpha=(206, 186))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.2), C(48, 20, 95), h=2))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ ohrid spirlin 32x28
# spirlin_01 / _21 / _22 (Alburnoides ohridanus): a small cyprinid with an arched back and a DEEP belly curve, olive-gold above and
# silver below; the LATERAL LINE bordered above and below by a row of dark dots - the spirlin's double 'stitch' line; a long anal,
# yellowish fins.
def ohrid_spirlin(f):
    W, H = 32, 28
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=8.6, m=0.54, ped=0.32, snout=0.34, top_k=0.46, a_tail=1.5, a_head=1.4, bot_tail=1.3, bot_head=1.6, yc=14)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.3)
    V.fill(lambda x, y, u, v: (58, 28, 95) if v < 0.36 else ((86, 6, 95) if v > 0.66 else (78, 12, 95)))
    for v, ph in ((0.46, 0), (0.58, 1)):                                                               # the double stitch line
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.06), at(cr, 0.82)) if (x + ph) % 2 == 0], fixed=C(26, 10, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(76, 24, 90))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.44, 0.56, 4.4), anal=(0.12, 0.38, 3.4))
    ac_fins(fins, col=C(80, 30, 92), tip=C(84, 26, 92))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'ac_koayu_swim_32x28_4f.png': (koayu, 32, 28, 1),
    'ac_khovsgol_grayling_swim_42x32_4f.png': (khovsgol_grayling, 42, 32, 1),
    'ac_white_grayling_swim_42x32_4f.png': (white_grayling, 42, 32, 1),
    'ac_ohrid_trout_swim_44x28_4f.png': (ohrid_trout, 44, 28, 1),
    'ac_ohrid_spirlin_swim_32x28_4f.png': (ohrid_spirlin, 32, 28, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
