"""Remake v3, muddy river (mr) batch 1: Mekong giants - Mekong giant catfish (Pangasianodon gigas, showpiece), striped catfish
(P. hypophthalmus), giant barb (Catlocarpio siamensis, showpiece), Jullien's golden carp (Probarbus jullieni), Siamese
tigerfish (Datnioides pulcher).  Every body measured on a grid from a side-view photo (rr_common.traced); the back colour runs
over the head (rr_common.hd); colours only from the photos.  Own builds: the giant catfish a huge DEEP-bellied shark-catfish with a
low eye and no barbels; the striped catfish SLIM with a long anal fin and 2 pairs of barbels; the giant barb DEEP with an ENORMOUS
head; Probarbus a long carp with black stripes; Datnioides a deep, sloping-headed perch with black bars.  No mouths (rule G).
Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_mr1.
usage: python remake_v3_mr1.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_rr2 import cyp_fins, scale_net
from rr_common import traced, hd
from mr_common import cat_fins, barbels, scale_arcs
from finkit import adipose


# Mekong giant catfish 72x28 - gca_01 straightened on a sprite-px grid (straight.py, Khoi 28 Nov: observe closely): L/D ~3.4, the back
# nearly straight, the belly DEEP and round behind the pectoral; a blunt rounded head, the EYE LOW at the mouth line; no barbels;
# a narrow dark-grey back over a silver-white flank and white belly; the dorsal at 0.4-0.5 of the body (behind the head, not over it),
# pale pectoral / pelvic / anal fins, a big deeply forked grey tail.
def mekong_giant_catfish(f):
    W, H = 72, 28
    cr = Creature(W, H)
    outline(cr, 10, 66, top=[(0, 10), (0.08, 9.4), (0.18, 8.4), (0.36, 7.4), (0.62, 6.5), (0.8, 7.5), (0.89, 9), (0.95, 10.5), (1, 12.4)],   # slim peduncle,
            bot=[(0, 13.6), (0.08, 14.6), (0.18, 16.8), (0.3, 19.4), (0.44, 21.2), (0.56, 21.4), (0.66, 20.4), (0.76, 18.6), (0.86, 16.4), (0.94, 14.4), (1, 13.2)])   # the belly one smooth curve (Khoi 28 Nov)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (42, 6, 250) if v < 0.16 + hd(u, 0.25) else ((92, 2, 90) if v > 0.6 else (80, 3, 250)))
    V.apply(); finish(cr)
    eye_at(cr, 0.875, 0.7, C(62, 4, 250))
    g = C(56, 4, 250); p = C(80, 6, 40)
    b = BEND[f]
    fins = [fp.tail(cr, 11, 9, 'forked', bend=b, fork=0.62), fp.edge(cr, 0.38, 0.5, 7, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.24, 4, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 6, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=g, tip=C(62, 4, 250), alpha=(222, 204)), dict(col=g, tip=C(48, 6, 250), alpha=(222, 204)),
       dict(col=C(76, 6, 40), tip=C(70, 6, 40), alpha=(214, 196)), dict(col=p, tip=C(74, 6, 40), alpha=(222, 204)))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.17), g, h=1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.4))


# striped catfish 56x18 - str_06 (the juvenile 'iridescent shark') straightened: SLIM, L/D ~6, a pointed head with a big low eye;
# slate-black back, ONE pale silver line along the middle with a dark band under it, a silver belly edge; a tall dark dorsal, a long
# dark anal fin, the tail lobes dark-striped; 2 pairs of short barbels.
def striped_catfish(f):
    W, H = 56, 18
    cr = Creature(W, H)
    outline(cr, 8, 51, top=[(0, 7.2), (0.1, 6.4), (0.25, 4.6), (0.45, 3.4), (0.63, 3.0), (0.86, 4.8), (1, 7.4)],
            bot=[(0, 9.0), (0.1, 9.6), (0.25, 10.6), (0.45, 11.2), (0.63, 11.0), (0.8, 10.2), (0.92, 9.4), (1, 8.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (24, 8, 260) if v < 0.46 + hd(u, 0.2) else ((70, 4, 250) if v > 0.74 else (46, 6, 255)))
    V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.1), at(cr, 0.88))], fixed=C(70, 4, 90))   # ONE fine silver line, fading out
    V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.04), at(cr, 0.1))], fixed=C(60, 4, 250))  # before the tail
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.62, C(64, 30, 85))
    barbels(cr, f, [((0, 'bot'), [(1, 1), (1, 2)])], C(56, 6, 250))
    d = C(24, 8, 260)
    b = BEND[f]
    fins = [fp.tail(cr, 8, 6, 'forked', bend=b, fork=0.65), fp.edge(cr, 0.62, 0.72, 5, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.06, 0.42, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5), fp.blade(cr, 0.86, 4.5, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=d, tip=C(60, 6, 250), alpha=(222, 204)), dict(col=d, tip=C(20, 8, 260), alpha=(222, 204)),
       dict(col=C(50, 6, 250), tip=C(62, 6, 250), alpha=(200, 180)), dict(col=d, tip=d, alpha=(222, 204)))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), d, h=1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.54))


# giant barb 72x36 - gba_09 straightened, gba_00 for colour: DEEP, L/D ~2.6, the back rising steeply to a high point at 0.5 and the
# HUGE head (a third of the body) curving down to a low snout; dark bronze-grey with a bold NET of big scales - dark margins, paler
# centres - a paler grey-pink head; dark fins, a tall dorsal at 0.3-0.55.
def giant_barb(f):
    W, H = 72, 36
    cr = Creature(W, H)
    outline(cr, 9, 66, top=[(0, 15), (0.1, 13.5), (0.19, 11.5), (0.28, 9), (0.37, 7.5), (0.46, 6.5), (0.54, 6.5), (0.63, 7), (0.72, 8),
                            (0.81, 10), (0.89, 13), (0.95, 16), (1, 19)],
            bot=[(0, 23), (0.1, 26), (0.19, 27), (0.37, 28), (0.54, 28), (0.63, 27), (0.72, 26), (0.81, 25), (0.89, 24), (0.95, 22.5), (1, 20.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (50, 6, 60) if u > 0.66 + 0.04 * abs(v - 0.5) else ((34, 8, 75) if v < 0.2 else ((62, 8, 75) if v > 0.84 else (50, 10, 75))))
    V.mark(scale_arcs(cr, 0.02, 0.64, 0.08, 0.92), fixed=C(24, 8, 70))                             # the scale net: dark margins
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.35, C(62, 8, 40))
    d = C(30, 6, 60)
    b = BEND[f]
    fins = [fp.tail(cr, 10, 9, 'forked', bend=b, fork=0.45), fp.edge(cr, 0.3, 0.55, 8, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.22, 5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.62, 6, width=2, angle=50, flut=FL[f])]
    fx(fins, *[dict(col=d, tip=C(36, 6, 60), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.42))


# Jullien's golden carp 58x24 - jul_04 straightened, jul_02 for colour: a long carp, L/D ~3.4, the back high at 0.3-0.6, a long blunt
# head with the eye high; olive-GREEN back and head, a pale CREAM-YELLOW flank with 5 thin BLACK stripes along the scale rows, a red
# eye ring; grey-green fins.
def probarbus(f):
    W, H = 58, 24
    cr = Creature(W, H)
    outline(cr, 8, 54, top=[(0, 8), (0.04, 7), (0.15, 5.5), (0.26, 4.8), (0.48, 4.5), (0.65, 5), (0.74, 6.5), (0.87, 8.5), (0.96, 10.5), (1, 12.4)],
            bot=[(0, 15), (0.15, 17), (0.37, 18), (0.59, 17), (0.8, 15.5), (0.91, 14.5), (1, 13)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (50, 24, 115) if (v < 0.22 + hd(u, 0.5) or u > 0.82) else ((88, 10, 95) if v > 0.86 else (82, 24, 95)))
    for v in (0.28, 0.46, 0.64, 0.82):                                                                 # 4 thin stripes, the pale rows wider
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.03), at(cr, 0.8))], fixed=C(20, 6, 100))
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.3, C(50, 44, 35))
    gr = C(60, 12, 140)
    fins = cyp_fins(cr, f, (8, 6.5, 0.5), (0.42, 0.58, 6), (0.14, 0.24, 4), (0.84, 5), ((gr, C(66, 10, 140)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# Siamese tigerfish 44x26 - dat_03 straightened (shape), dat_01 (colour): DEEP and compressed, L/D ~2.2, the forehead a straight slope
# to a pointed snout, a deep peduncle; CREAM-GOLD with 5 black bars NARROWER than the gaps (one through the eye, one on the peduncle);
# a tall spiny dorsal and a rounded soft dorsal, dark-edged.
def siamese_tigerfish(f):
    W, H = 44, 26
    cr = Creature(W, H)
    outline(cr, 7, 40, top=[(0, 8.6), (0.12, 7.4), (0.3, 4.8), (0.5, 4.0), (0.6, 4.2), (0.76, 6.2), (0.9, 9.4), (1, 12.4)],
            bot=[(0, 16.6), (0.12, 18.0), (0.3, 19.6), (0.5, 20.0), (0.7, 19.2), (0.85, 17.0), (0.95, 14.6), (1, 13.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (74, 30, 85) if v < 0.72 else (84, 20, 88))
    for u0, u1 in ((0.04, 0.08), (0.24, 0.3), (0.44, 0.5), (0.62, 0.68), (0.84, 0.88)):
        V.mark([(x, y) for x in range(at(cr, u0), at(cr, u1) + 1) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], fixed=C(16, 6, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 30, 85))
    b = BEND[f]; d = C(30, 8, 80)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.7), fp.spiny(cr, 0.42, 0.7, 5, every=2, valley=0.55, lean=0.3),
            fp.edge(cr, 0.14, 0.42, 4.5, 'rounded', lean=0.5, flut=FL[f] * 0.5), fp.edge(cr, 0.12, 0.32, 4, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, dict(col=C(66, 24, 85), tip=d, alpha=(222, 204)), *[dict(col=d, tip=C(60, 20, 85), alpha=(222, 204))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


SPECIES = {
    'mr_mekong_giant_catfish_swim_72x28_4f.png': (mekong_giant_catfish, 72, 28, 1),
    'mr_striped_catfish_swim_56x18_4f.png': (striped_catfish, 56, 18, 1),
    'mr_giant_barb_swim_72x36_4f.png': (giant_barb, 72, 36, 1),
    'mr_jullien_golden_carp_swim_58x24_4f.png': (probarbus, 58, 24, 1),
    'mr_siamese_tigerfish_swim_44x26_4f.png': (siamese_tigerfish, 44, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
