"""Remake v3, forest stream batch 1 (small minnows): blacknose dace, longnose dace, rosyside dace, southern redbelly dace,
rosyface shiner, saffron shiner, warpaint shiner.  Rendering: volume.py, checked against creature_style_standard.md.  Shape,
pattern, fins from photos (Wikimedia Commons / iNaturalist / NANFA, 25 Nov 2026); pf / bw / ac refs only for how to render
(pf white cloud, ac ohrid spirlin: small striped minnows).  Sizes trimmed to the small class (rule B).
usage: python remake_v3_fs1.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL


def line_at(cr, u0, u1, v, thick=1, minh=5):
    pts = []
    for x in range(at(cr, u0), at(cr, u1) + 1):
        t, b_ = cr.prof[x]; y0 = int(round(t + (b_ - t) * v))
        pts += [(x, y0 + k) for k in range(thick if b_ - t >= minh else 1)]
    return pts


def eye_at(cr, u, v, ring):
    x = at(cr, u); t, b_ = cr.prof[x]; cr.eye = (x, int(round(t + (b_ - t) * v)), ring)


def clear_fins(fins, col, tip, alpha=(214, 196), rays=3):
    for i, fn in enumerate(fins):
        fn['fx'] = dict(col=col, tip=tip, rays='lines' if i < rays else 'none', every=2, ray_dl=8, rim='none', alpha=alpha)


def minnow_fins(cr, f, tail=(6, 4), dors=(0.42, 0.56, 4.5), anal=(0.18, 0.32, 3.5), pelv=0.52, pect=None):
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], 'forked', bend=b),
            fp.edge(cr, dors[0], dors[1], dors[2], 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, anal[0], anal[1], anal[2], 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, pelv, 3, width=2, angle=45, flut=FL[f])]
    if pect: fins.append(fp.blade(cr, pect[0], pect[1], width=pect[2], angle=pect[3], flut=-FL[f]))
    return fins


# ------------------------------------------------------------------------------------------------ blacknose dace 34x20
# photos (Rhinichthys atratulus; riffle fish, in hand): small slim dace, L/D ~4.5, a small mouth under a blunt snout; olive-brown
# back peppered with dark speckles, a BLACK band from the snout tip through the eye to the tail base, cream-silver below it (a
# rusty tinge along the band in spring); clear olive fins, rounded small.
def blacknose_dace(f):
    W, H = 34, 20
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=7.5, m=0.48, ped=0.38, snout=0.36, top_k=0.55, a_tail=1.4, a_head=1.5, bot_tail=1.4, bot_head=1.6, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46)
    back, upper, pale = (62, 30, 80), (70, 28, 82), (86, 10, 92)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (upper if v < 0.48 else pale))
    V.mark(dots(cr, 0.1, 0.8, 0.05, 0.38, 4, 3, jit=1, seed=2), dk=-3)                               # dark speckles
    V.mark(line_at(cr, 0.12, 0.8, 0.6), mat=(62, 28, 60))                                           # rusty edge under the band
    V.mark(line_at(cr, 0.0, 1.0, 0.48, thick=2), fixed=C(22, 6, 80))                                # black nose-to-tail band
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(30, 8, 80))
    fins = minnow_fins(cr, f, tail=(6, 4), dors=(0.42, 0.55, 4), anal=(0.18, 0.3, 3))
    clear_fins(fins, C(78, 16, 88), C(84, 12, 90))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ longnose dace 36x20
# photos (Rhinichthys cataractae; riffle bottom fish): elongate, L/D ~5, a long fleshy SNOUT overhanging the small mouth, a slightly
# humped back, a flat belly; dusky olive with darker MOTTLED blotches on back and upper side, a faint dark stripe, cream belly; BIG
# low pectorals spread on the stones, fins clear olive.
def longnose_dace(f):
    W, H = 36, 20
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=7.5, m=0.52, ped=0.34, snout=0.3, top_k=0.6, a_tail=1.4, a_head=1.2, bot_tail=1.4, bot_head=2.2,
         head_drop=-0.6, yc=10)
    narrow_mouth(cr, 3, drop=-0.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, side, pale = (60, 28, 80), (68, 26, 82), (84, 10, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (side if v < 0.66 else pale))
    V.mark(dots(cr, 0.1, 0.8, 0.05, 0.5, 4, 3, shape=((0, 0), (1, 0), (0, 1)), jit=1, seed=5), dk=-3)  # mottled blotches
    V.mark(line_at(cr, 0.06, 0.84, 0.54), dk=-2)                                                    # faint stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.82, 0.34, C(60, 12, 90))
    fins = minnow_fins(cr, f, tail=(6, 4), dors=(0.42, 0.55, 4), anal=(0.18, 0.3, 3), pect=(0.74, 5, 3, 72))
    clear_fins(fins, C(76, 16, 86), C(82, 12, 88))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ rosyside dace 36x22
# photos (Clinostomus funduloides; breeding males, Appalachian creeks): compressed dace, L/D ~3.8, a LARGE oblique mouth; olive
# back with dark-edged scales, a thin gold stripe above a faint dark midline, silver below, and the lower side from the pectorals
# to the anal fin washed ROSE-RED in spring; fins clear olive, the lower fins with a red-orange base.
def rosyside_dace(f):
    W, H = 36, 22
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=9, m=0.5, ped=0.34, snout=0.36, top_k=0.54, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7,
         head_drop=-0.4, yc=10)
    narrow_mouth(cr, 3, drop=-0.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46)
    back, silver = (62, 26, 98), (84, 6, 140)

    def mat(x, y, u, v):
        if v < 0.3: return back
        w = max(0.0, 1 - math.hypot((u - 0.56) / 0.3, (v - 0.86) / 0.42))
        if w > 0.15 + 0.1 * ((x // 2 + y) % 2): return (68, 54, 30)                                # rose lower side, mixed edge
        return silver
    V.fill(mat)
    V.mark(dots(cr, 0.1, 0.84, 0.0, 0.28, 3, 2, seed=1), dk=-1)                                      # dark-edged back scales
    V.mark(line_at(cr, 0.14, 0.82, 0.32), mat=(74, 26, 88))                                         # gold stripe (hue)
    V.mark(line_at(cr, 0.04, 0.8, 0.44), dk=-2)                                                     # faint dark midline
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(64, 14, 90))
    fins = minnow_fins(cr, f, tail=(7, 5), dors=(0.4, 0.54, 5), anal=(0.16, 0.32, 4))
    clear_fins(fins, C(80, 12, 95), C(85, 10, 95))
    fins[2]['fx'].update(col=C(62, 34, 40)); fins[3]['fx'].update(col=C(62, 34, 40), tip=C(70, 26, 50))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ southern redbelly dace 34x20
# photos (Chrosomus erythrogaster; breeding males): tiny fine-scaled dace, L/D ~4.2; olive-brown back with small dark spots, TWO
# black stripes - a thin one high on the side, a broad one from the snout through the eye to the tail - a gold-cream stripe between
# them, a scarlet belly under the broad stripe; yellow fins.
def southern_redbelly_dace(f):
    W, H = 34, 20
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=7.5, m=0.5, ped=0.36, snout=0.36, top_k=0.55, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.26)
    back, cream, red = (66, 28, 86), (86, 30, 88), (70, 64, 36)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (cream if v < 0.54 else (red if 0.1 < u < 0.86 else cream)))
    V.mark(dots(cr, 0.12, 0.82, 0.0, 0.16, 4, 2, jit=1, seed=4), dk=-2)
    V.mark(line_at(cr, 0.22, 0.86, 0.26), fixed=C(28, 8, 80))                                         # thin upper stripe
    V.mark(line_at(cr, 0.0, 1.0, 0.44, thick=2), fixed=C(20, 6, 80))                                 # broad lower stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(30, 8, 80))
    fins = minnow_fins(cr, f, tail=(6, 4), dors=(0.42, 0.55, 4), anal=(0.18, 0.3, 3))
    clear_fins(fins, C(80, 50, 88), C(84, 44, 90))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ rosyface shiner 36x20
# photos (Notropis rubellus; breeding males, riffles): slender pointed-snout shiner, L/D ~5.5; olive back with dark-edged scales and
# a thin dark stripe along the mid-back, bright silver flank, white belly; the HEAD and the front of the body flushed rose-red in
# spring; clear fins.
def rosyface_shiner(f):
    W, H = 36, 20
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=7, m=0.5, ped=0.34, snout=0.3, top_k=0.52, x_head=W - 3, a_tail=1.4, a_head=1.3, bot_tail=1.4, bot_head=1.6, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46)
    back, silver, rose = (66, 24, 98), (86, 5, 210), (68, 52, 26)

    def mat(x, y, u, v):
        if u > 0.66 + 0.04 * ((x // 2 + y) % 2) and v > 0.2: return rose                          # rose head, mixed edge
        return back if v < 0.34 else silver
    V.fill(mat)
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.3, 3, 2), dk=-1)
    V.mark(line_at(cr, 0.06, 0.8, 0.5), dk=-1)                                                      # lateral line
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(78, 8, 100))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.44, 0.56, 4.5), anal=(0.2, 0.32, 3.5))
    clear_fins(fins, C(82, 10, 100), C(86, 8, 100))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ saffron shiner 34x22
# photos (Notropis rubricroceus; breeding males, Tennessee creeks): small shiner, L/D ~4.5; the breeding male saffron-red all over
# the flank with an olive-red back and a faint dusky stripe, a pale throat; fins bright yellow, the dorsal and tail with a red
# base.
def saffron_shiner(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=7.0, m=0.44, ped=0.38, snout=0.4, top_k=0.5, a_tail=1.5, a_head=1.4, bot_tail=1.5, bot_head=1.8, yc=10)
    narrow_mouth(cr, 3)                                                                             # spritesig 27 Nov: own build
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46)
    back, flank, throat = (60, 40, 50), (70, 64, 46), (80, 34, 70)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (throat if (v > 0.66 and u > 0.7) else flank))
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.26, 3, 2), dk=-1)
    V.mark(line_at(cr, 0.06, 0.82, 0.48), dk=-2)                                                    # faint dusky stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(60, 30, 50))
    fins = minnow_fins(cr, f, tail=(7, 5), dors=(0.46, 0.58, 5.2), anal=(0.16, 0.28, 3.6))
    clear_fins(fins, C(78, 56, 82), C(82, 50, 86))
    for i in (0, 1): fins[i]['fx'].update(col=C(60, 46, 44), tip=C(80, 48, 86), tip_from=0.45)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ warpaint shiner 38x24
# photos (Luxilus coccogenis; Appalachian rivers): deep-ish shiner, L/D ~3.8, silver with an olive back of dark-edged scales; the
# "war paint": a RED bar on the cheek behind the eye and red on the upper lip; a dark vertical SHOULDER bar behind the gill cover;
# the dorsal fin with a black band across its upper half and a red base; the tail with a dusky edge.
def warpaint_shiner(f):
    W, H = 38, 24
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=10, m=0.48, ped=0.32, snout=0.32, top_k=0.56, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, silver, belly = (60, 20, 105), (84, 6, 200), (86, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else silver))
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.3, 3, 2, shape=((0, 0), (1, 0))), dk=-2)                        # dark-edged scales on the back
    x = at(cr, 0.74); V.mark([(x, y) for y in range(ypos(cr, x, 0.24), ypos(cr, x, 0.62) + 1)], fixed=C(34, 8, 110))   # shoulder bar
    x = at(cr, 0.85); V.mark([(x, y) for y in range(ypos(cr, x, 0.5), ypos(cr, x, 0.8) + 1)], fixed=C(50, 54, 32))     # red cheek bar
    V.mark([(cr.x1, ypos(cr, cr.x1, 0.2)), (cr.x1 - 1, cr.prof[cr.x1 - 1][0])], fixed=C(52, 50, 34))                  # red upper lip
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(76, 8, 100))
    fins = minnow_fins(cr, f, tail=(7, 6), dors=(0.42, 0.56, 5.5), anal=(0.18, 0.32, 4))
    clear_fins(fins, C(80, 10, 100), C(85, 8, 100))
    fins[0]['fx'].update(rim='dark', rim_dl=14)
    fins[1]['fx'].update(col=C(54, 40, 34), tip=C(24, 6, 90), tip_from=0.4, alpha=(220, 210))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'fs_blacknose_dace_swim_34x20_4f.png': (blacknose_dace, 34, 20, 1),
    'fs_longnose_dace_swim_36x20_4f.png': (longnose_dace, 36, 20, 1),
    'fs_rosyside_dace_swim_36x22_4f.png': (rosyside_dace, 36, 22, 1),
    'fs_southern_redbelly_dace_swim_34x20_4f.png': (southern_redbelly_dace, 34, 20, 1),
    'fs_rosyface_shiner_swim_36x20_4f.png': (rosyface_shiner, 36, 20, 1),
    'fs_saffron_shiner_swim_34x22_4f.png': (saffron_shiner, 34, 22, 1),
    'fs_warpaint_shiner_swim_38x24_4f.png': (warpaint_shiner, 38, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
