"""Remake v3, muddy river (mr) batch 5: the Amazon floodplain - arapaima (Arapaima gigas, showpiece), redtail catfish
(Phractocephalus hemioliopterus), red-bellied piranha (Pygocentrus nattereri), silver arowana (Osteoglossum bicirrhosum), South
American lungfish (Lepidosiren paradoxa).  Bodies measured on a grid from photos (rr_common.traced), back colour over the head
(hd), colours from the photos.  Own builds: the arapaima a huge flat-headed cylinder with the dorsal and anal far back and
RED-edged rear scales; the redtail a big flat-headed catfish with a WHITE side band and a RED tail; the piranha a deep DISC with a
red belly; the silver arowana a long blade with an UPTURNED mouth, chin barbels and long rear fins; the lungfish an eel-like
rod.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_mr5.
usage: python remake_v3_mr5.py  -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from finkit import adipose
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_rr2 import cyp_fins, scale_net
from rr_common import traced, hd
from mr_common import cat_fins, barbels, scale_arcs


# arapaima 72x24 - ara_05 straightened (shape), ara_06 (colour): a huge flat-topped CYLINDER, L/D ~5.4, the back STRAIGHT, a deep
# peduncle where the dorsal and anal sit far back opposite each other beside a rounded tail (a paddle); a flat head with the eye high;
# dark olive-green head and back, pale olive-grey scales in front, the rear scales edged RED - the red thinning forward along the
# body, not cut off.
def arapaima(f):
    W, H = 72, 24
    cr = Creature(W, H)
    outline(cr, 9, 67, top=[(0, 7.5), (0.1, 7), (0.28, 7), (0.45, 7), (0.62, 7), (0.74, 7.5), (0.84, 8), (0.91, 9), (0.97, 10), (1, 10.8)],
            bot=[(0, 14.5), (0.1, 17.5), (0.28, 18.5), (0.45, 18.5), (0.62, 18), (0.74, 17.5), (0.84, 16.5), (0.91, 14.5), (0.97, 12.5), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (38, 14, 115) if v < 0.24 + hd(u, 0.5) else ((70, 8, 90) if v > 0.82 else (58, 10, 105)))
    rnd = random.Random(501); red, dark = [], []
    for (x, y) in scale_arcs(cr, 0.02, 0.84, 0.3, 0.92):                        # big scales with dark margins; at the rear the margins
        t, b = cr.prof[x]; u = (x - cr.x0) / (cr.x1 - cr.x0); v = (y - t) / max(1, b - t)   # turn RED - dense at the rear and low,
        p = max(0.0, min(1.0, (0.6 - u) / 0.4 + (v - 0.6) * 0.8))                   # thinning forward and up (no cut)
        (red if rnd.random() < p else dark).append((x, y))
    V.mark(dark, fixed=C(42, 10, 110)); V.mark(red, fixed=C(46, 42, 32))
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.22, C(60, 14, 110))
    b = BEND[f]; m = C(36, 12, 110); rd = C(44, 40, 30)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=b * 0.6), fp.edge(cr, 0.02, 0.22, 4, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.2, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.86, 5, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# redtail catfish 64x22 - red_03 straightened (shape and colour), red_07 / _10: a HUGE flat head, the body tapering to a slim rear;
# dark grey back peppered with fine dots; a broad CREAM band from below the eye along the lower flank to the tail base; in front the
# whole belly is white (a dark patch behind the pectoral), behind it the lower edge turns dark grey - the boundary slopes, no cut;
# a RED-ORANGE tail, the dorsal tipped red; 3 pairs of long white barbels.
def redtail_catfish(f):
    W, H = 64, 22
    cr = Creature(W, H)
    outline(cr, 8, 60, top=[(0, 9.5), (0.13, 8.5), (0.33, 7.5), (0.42, 6.5), (0.62, 6), (0.81, 7), (0.94, 9), (1, 11)],
            bot=[(0, 12.5), (0.13, 14), (0.33, 15.5), (0.52, 16), (0.71, 15), (0.9, 13.5), (1, 12)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        if 0.5 < v < 0.8: return (88, 10, 90)                                        # the cream band
        if v >= 0.8 and v > 1.0 - (u - 0.3) * 0.9: return (90, 4, 90)             # white lower belly in front, sloping back
        return (30, 6, 250) if v <= 0.5 else (36, 6, 250)
    V.fill(col)
    V.mark(dots(cr, 0.06, 0.9, 0.05, 0.45, 3, 2, jit=1, seed=501), dk=-2)
    x = at(cr, 0.7); V.mark([(x + dx, ypos(cr, x + dx, 0.86)) for dx in range(3)], fixed=C(30, 6, 250))   # dark patch behind the pectoral
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.4, C(70, 6, 250))
    barbels(cr, f, [((1, 'top'), [(1, -2), (-3, -4), (-10, -4)]), ((1, 'bot'), [(1, 2), (0, 4)]), ((3, 'bot'), [(-1, 3)])], C(84, 6, 90))
    d = C(32, 6, 250); rd = C(58, 56, 45)
    fins = cat_fins(cr, f, (7, 6), (0.6, 0.72, 5), (0.14, 0.26, 3), (0.84, 5), d, rd, adi=(0.12, 0.24, 2), fork=0.4, tail_col=(rd, C(62, 56, 50)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.52))


# red-bellied piranha 34x24 - pir_04 (facing left) on the grid: a DEEP DISC, L/D ~1.9, a blunt head; grey-silver with a glitter of
# pale specks, the throat, belly and anal fin RED-ORANGE; a dark-edged tail, an adipose.
def red_bellied_piranha(f):
    W, H = 34, 24
    cr = Creature(W, H)
    traced(cr, 5, 30, tail=440, snout=105, mid=310, yc=12,
           top=[(440, 302), (420, 282), (360, 247), (280, 227), (200, 237), (140, 257), (105, 300)],
           bot=[(440, 352), (420, 367), (360, 397), (280, 405), (200, 387), (140, 357), (105, 316)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def red(x, y, u, v):                                                                            # the red rises from the belly edge:
        th = 0.56 + 0.44 * min(1.0, max(0.0, (0.62 - u) / 0.5))                                     # it tapers back along the belly and
        return v > th + (0.05 if (x + y) % 2 else 0.0)                                              # ends AT the belly, no vertical cut
    V.fill(lambda x, y, u, v: (44, 8, 240) if v < 0.3 + hd(u) else ((60, 56, 45) if red(x, y, u, v) else (62, 6, 240)))
    V.mark(dots(cr, 0.06, 0.8, 0.12, 0.44, 2, 2, jit=1, seed=503), fixed=C(80, 4, 240))
    V.mark(dots(cr, 0.06, 0.82, 0.46, 0.94, 2, 2, jit=1, seed=504), dk=-2)                       # the specks run down over the lower body
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.36, C(66, 30, 60))
    d = C(40, 6, 240); rd = C(58, 56, 45)
    fins = cyp_fins(cr, f, (5, 5, 0.3), (0.38, 0.56, 4), (0.1, 0.34, 3.5), (0.76, 4), ((d, C(22, 6, 240)), (d, C(46, 6, 240)), (rd, rd), (rd, rd)))
    fins.append(adipose(cr, at(cr, 0.1), at(cr, 0.16), d, h=1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# silver arowana 64x18 - aro_05 (held, facing right) on the grid: a long BLADE, L/D ~6.5, the mouth line UPTURNED steeply, two short
# BARBELS at the chin tip, the dorsal and anal LONG and low along the rear running to a small pointed tail; silver with a pearly
# scale net, an olive-grey back.
def silver_arowana(f):
    W, H = 64, 18
    cr = Creature(W, H)
    traced(cr, 8, 59, tail=40, snout=610, mid=252, yc=9,
           top=[(40, 236), (100, 228), (200, 220), (300, 217), (400, 217), (500, 222), (560, 230), (610, 244)],
           bot=[(40, 268), (100, 280), (200, 286), (300, 288), (400, 285), (500, 276), (560, 268), (610, 250)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (54, 8, 120) if v < 0.2 + hd(u) else (84, 3, 240))
    scale_net(cr, V, 0.02, 0.82, 0.24, 0.84)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(72, 6, 120))
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, t + 1), [(2, -1), (3, -2)], C(80, 6, 90), sway=FL[f] * 0.4)
    b = BEND[f]; m = C(66, 6, 120)
    fins = [fp.tail(cr, 5, 3, 'pointed', bend=b * 0.6), fp.edge(cr, 0.02, 0.34, 3, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.42, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5), fp.blade(cr, 0.86, 4.5, width=2, angle=55, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(72, 6, 120), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# South American lungfish 60x10 - lep_10 (on a tray) / _06: an EEL-LIKE rod, L/D ~20 (drawn 4 px deep), the tail tapering to a point;
# olive-brown with darker blotches; tiny thread pectoral and pelvic fins.
def south_american_lungfish(f):
    W, H = 60, 10
    cr = Creature(W, H)
    outline(cr, 5, 57, top=[(0, 5.0), (0.1, 4.2), (0.5, 3.4), (0.85, 3.4), (0.95, 3.6), (1, 4.6)],
            bot=[(0, 5.8), (0.1, 6.6), (0.5, 7.2), (0.85, 7.2), (0.95, 6.8), (1, 6.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (38, 16, 80) if v < 0.6 else (50, 14, 80))
    V.mark(dots(cr, 0.04, 0.9, 0.0, 0.7, 4, 2, jit=1, seed=505), fixed=C(22, 10, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.96, 0.4, C(56, 14, 80))
    for u in (0.86, 0.5):
        x = at(cr, u); barbel(cr, (x, cr.prof[x][1]), [(-1, 1), (-3, 2)], C(46, 14, 80), alpha=220, sway=FL[f] * 0.5)
    b = BEND[f]; m = C(34, 14, 80)
    fins = [fp.tail(cr, 4, 1.5, 'pointed', bend=b * 0.5), fp.edge(cr, 0.02, 0.3, 1.2, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.26, 1.2, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(40, 14, 80), rays='none', alpha=(222, 204))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


SPECIES = {
    'mr_arapaima_swim_72x24_4f.png': (arapaima, 72, 24, 1),
    'mr_redtail_catfish_swim_64x22_4f.png': (redtail_catfish, 64, 22, 1),
    'mr_red_bellied_piranha_swim_34x24_4f.png': (red_bellied_piranha, 34, 24, 1),
    'mr_silver_arowana_swim_64x18_4f.png': (silver_arowana, 64, 18, 1),
    'mr_south_american_lungfish_swim_60x10_4f.png': (south_american_lungfish, 60, 10, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
