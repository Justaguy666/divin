"""Remake v3, billabong batch 4 (large swimmers): barramundi, northern saratoga, oxeye tarpon, freshwater longtom, snub-nosed
garfish.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py; long bodies keep their depth to the
head (no pencil taper).  Shape, pattern, fins from photos (Wikimedia Commons / iNaturalist / FishBase, 26 Nov 2026); render refs:
ac taimen / lenok, cs florida gar, ms northern pike (approved v3 predators).
Sizes (rule B: at most 6 frames of 48-64 px in bb, the sawfish the one showpiece): barramundi 64x34 -> 60x28, saratoga 66x28 ->
60x24, tarpon 60x30 -> 56x26, longtom 64x20 -> 60x16, garfish 48x20 -> 44x16.
usage: python remake_v3_bb4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins
from remake_v3_fs2 import vbar, fx


# ------------------------------------------------------------------------------------------------ barramundi 60x28
# photos (Lates calcarifer): a big elongate perch, L/D ~3.4, a POINTED head with a CONCAVE forehead dip and a big mouth with the lower
# jaw jutting; olive-grey back over a bright SILVER flank of big scales; the signature GLOWING AMBER-RED eye; a spiny dorsal joined by
# a deep notch to the rounded soft dorsal, a ROUNDED tail.
def barramundi(f):
    W, H = 60, 28
    cr = Creature(W, H)
    outline(cr, 8, 57, top=[(0, 11.6), (0.12, 9.6), (0.3, 7.6), (0.5, 6.4), (0.66, 6.6), (0.8, 8.2), (0.88, 9.4), (0.94, 10),
                             (1, 12.2)],
            bot=[(0, 15.4), (0.12, 17.4), (0.35, 19.6), (0.6, 19.8), (0.8, 18.6), (0.92, 16.4), (1, 13.6)])
    narrow_mouth(cr, 5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (54, 14, 120), (80, 6, 140), (90, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.08, 0.84, 0.0, 0.7, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                       # big scale rows
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(64, 54, 50))                                                              # glowing amber-red eye
    b = BEND[f]
    fins = [fp.tail(cr, 8, 7, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.46, 0.68, 5, every=2, valley=0.55, lean=0.3),
            fp.edge(cr, 0.24, 0.42, 5.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.32, 5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(66, 10, 110), tip=C(72, 8, 110)) for _ in range(4)])
    fins[1]['fx'].update(rays='none')
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ northern saratoga 60x24
# photos (Scleropages jardinii; billabongs): an ARAWANA - long, compressed, a dead-STRAIGHT flat back, a steeply UPTURNED mouth with two
# tiny chin barbels; dark olive with a gold sheen, every big scale holding a RED-ORANGE CRESCENT; the dorsal and anal set FAR BACK
# near a big rounded tail; long pectorals.
def northern_saratoga(f):
    W, H = 60, 24
    cr = Creature(W, H)
    outline(cr, 8, 57, top=[(0, 10.4), (0.1, 8.6), (0.3, 7.4), (0.6, 7), (0.85, 7), (0.95, 7.2), (1, 8)],
            bot=[(0, 13.6), (0.12, 15.4), (0.4, 17.4), (0.7, 17.2), (0.88, 15.6), (0.96, 13), (1, 10.4)])
    narrow_mouth(cr, 4, drop=-1.0)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (44, 22, 110), (62, 24, 100), (78, 16, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    pts = [(x, y) for x in range(at(cr, 0.08), at(cr, 0.86)) for y in range(ypos(cr, x, 0.28), ypos(cr, x, 0.84))
           if (x + 2 * ((y // 2) % 2)) % 4 == 0 and y % 2 == 0]
    V.mark(pts, fixed=C(58, 52, 40))                                                                  # red scale crescents
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.26, C(72, 30, 90))
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1, bb + 1), [(1, 1), (1, 2)], C(56, 20, 90), sway=FL[f])                         # chin barbels
    b = BEND[f]
    fins = [fp.tail(cr, 8, 7, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.04, 0.24, 4.5, 'low', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.04, 0.3, 4.5, 'low', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(50, 20, 100), tip=C(58, 40, 40), tip_from=0.75) for _ in range(3)])
    return cr.render(paired(cr, fins, f, pelvic_u=0.58, pect_u=0.82))


# ------------------------------------------------------------------------------------------------ oxeye tarpon 56x26
# photos (Megalops cyprinoides; billabongs, estuaries): a silvery herring-like hunter, L/D ~3.6, a HUGE EYE and a steeply UPTURNED
# jaw; blue-green back over a mirror-SILVER flank of big scales; one dorsal whose LAST RAY trails as a long FILAMENT, a deeply
# FORKED tail.
def oxeye_tarpon(f):
    W, H = 56, 26
    cr = Creature(W, H)
    body(cr, W, H, L=44, depth=12, m=0.5, ped=0.3, snout=0.36, top_k=0.5, a_tail=1.6, a_head=1.8, bot_tail=1.6, bot_head=1.8,
         head_drop=-0.8, x_head=W - 3, yc=13)
    narrow_mouth(cr, 4, drop=-1.0)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, silver, belly = (54, 16, 200), (84, 4, 220), (90, 3, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else silver))
    V.mark(dots(cr, 0.06, 0.84, 0.0, 0.8, 3, 2, shape=((0, 0), (1, 0))), dk=-1)
    V.apply(); finish(cr)
    x = at(cr, 0.88); cr.eye = (x, cr.prof[x][0] + 2, C(84, 10, 60))
    x2 = x - 1; cr.extra += [(x2, cr.prof[x2][0] + 2, (40, 40, 40, 255))]                              # huge eye: a 2 px pupil
    b = BEND[f]
    dor = fp.edge(cr, 0.42, 0.56, 5, 'falcate', lean=0.6, flut=FL[f])
    xr = min(x for x, y in dor['px']); yr = min(y for x, y in dor['px'] if x == xr)
    for k in range(1, 7):
        p = (xr - k, yr - 1 + (k // 3) + (FL[f] if k > 4 else 0))
        if p not in cr.body and 0 <= p[1] < H: dor['px'][p] = 1.0
    fins = [fp.tail(cr, 8, 8, 'forked', bend=b * 0.8, fork=0.62), dor,
            fp.edge(cr, 0.12, 0.3, 4, 'falcate', up=False, lean=0.5, flut=-FL[f])]
    clear_fins(fins, C(82, 8, 200), C(86, 6, 200))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ freshwater longtom 60x16
# photos (Strongylura krefftii; northern rivers): a NEEDLEFISH - a very long round body (no pencil taper, full to the head) and LONG
# thin BEAK jaws with fine teeth; green back, silver flank with a dark green-blue midline stripe, a white belly; the dorsal and anal
# set far back facing each other, a small square tail.
def freshwater_longtom(f):
    W, H = 60, 16
    cr = Creature(W, H)
    body(cr, W, H, L=42, depth=5.5, m=0.4, ped=0.5, snout=0.5, top_k=0.5, a_tail=2.2, a_head=2.4, bot_tail=2.2, bot_head=2.4,
         x_head=W - 14, yc=8)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    back, flank, belly = (52, 26, 150), (78, 8, 170), (88, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.76 else flank))
    V.mark(line_at(cr, 0.02, 0.96, 0.5), fixed=C(40, 18, 200))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.34, C(80, 8, 170))
    t, bb = cr.prof[cr.x1]; ym = (t + bb) // 2
    for k in range(1, 12):                                                                            # the beak: two long jaws
        cr.extra += [(cr.x1 + k, ym - 1 + (1 if k > 9 else 0), A_(C(50, 20, 150))), (cr.x1 + k, ym + (0 if k > 9 else 0), A_(C(70, 10, 150)))]
    b = BEND[f]
    fins = [fp.tail(cr, 4, 3, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.04, 0.16, 3.5, 'falcate', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.04, 0.18, 3.5, 'falcate', up=False, lean=0.5, flut=-FL[f])]
    clear_fins(fins, C(68, 14, 150), C(74, 10, 150))
    return cr.render(paired(cr, fins, f, pelvic_u=0.42, pect_u=0.86))


def A_(c, a=255): return tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ snub-nosed garfish 44x16
# photos (Arrhamphus sclerolepis; northern rivers): a HALFBEAK - only the LOWER jaw is long (a short beak tipped red-orange), the upper
# jaw a short snub triangle; slim green back, a bright SILVER midlateral stripe, a white belly; the dorsal and anal set far back,
# a forked tail.
def snub_nosed_garfish(f):
    W, H = 44, 16
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=5, m=0.42, ped=0.46, snout=0.46, top_k=0.48, a_tail=2.0, a_head=2.2, bot_tail=2.0, bot_head=2.2,
         x_head=W - 6, yc=7.5)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    back, flank, belly = (56, 26, 140), (78, 10, 160), (88, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.36 else (belly if v > 0.78 else flank))
    V.mark(line_at(cr, 0.02, 0.92, 0.5), fixed=C(92, 4, 200))                                         # silver stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.36, C(80, 8, 160))
    t, bb = cr.prof[cr.x1]
    for k in range(1, 5): cr.extra.append((cr.x1 + k, bb - 1, A_(C(66, 12, 150) if k < 4 else C(60, 46, 40))))   # lower jaw only
    b = BEND[f]
    fins = [fp.tail(cr, 4, 4, 'forked', bend=b * 0.7),
            fp.edge(cr, 0.06, 0.2, 3, 'triangle', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.2, 3, 'triangle', up=False, lean=0.5, flut=-FL[f])]
    clear_fins(fins, C(70, 14, 150), C(76, 10, 150))
    return cr.render(paired(cr, fins, f, pelvic_u=0.42))


SPECIES = {
    'bb_barramundi_swim_60x28_4f.png': (barramundi, 60, 28, 1),
    'bb_northern_saratoga_swim_60x24_4f.png': (northern_saratoga, 60, 24, 1),
    'bb_oxeye_tarpon_swim_56x26_4f.png': (oxeye_tarpon, 56, 26, 1),
    'bb_freshwater_longtom_swim_60x16_4f.png': (freshwater_longtom, 60, 16, 1),
    'bb_snub_nosed_garfish_swim_44x16_4f.png': (snub_nosed_garfish, 44, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
