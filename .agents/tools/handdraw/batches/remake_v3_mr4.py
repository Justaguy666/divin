"""Remake v3, muddy river (mr) batch 4: the Nile and Congo - Nile bichir (Polypterus bichir), elephantfish (Mormyrus kannume),
tigerfish (Hydrocynus vittatus), electric catfish (Malapterurus electricus), Nile tilapia (Oreochromis niloticus), African
arowana (Heterotis niloticus), marbled lungfish (Protopterus aethiopicus).  Bodies measured on a grid from photos
(rr_common.traced), back colour over the head (hd), colours from the photos.  Own builds: the bichir a long armoured rod with a
row of FINLETS; the elephantfish a long DOWN-CURVED snout and a long low dorsal; the tigerfish a sleek silver striped torpedo with
a red tail; the electric catfish a fat SAUSAGE with no dorsal, a rounded tail and black spots; the tilapia a DEEP cichlid with a
long spiny dorsal; Heterotis a big-scaled cylinder with the dorsal and anal far back; the lungfish an eel-like rod with thread
fins.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_mr4.
usage: python remake_v3_mr4.py  -> sheets in hd_paths.OUT"""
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
from mr_common import cat_fins, barbels


# Nile bichir 56x12 - bic_08 straightened: a long ROD, L/D ~11, a flat head; pale olive-grey covered with a dense irregular net of DARK
# VERMICULATIONS on the back and upper flank, a darker band along the lower flank, a pale belly; a row of small FINLETS along the back,
# a rounded tail, fleshy pectorals.
def nile_bichir(f):
    W, H = 56, 12
    cr = Creature(W, H)
    outline(cr, 5, 52, top=[(0, 5.2), (0.1, 4.6), (0.4, 4.2), (0.8, 4.2), (0.93, 4.6), (1, 5.6)],
            bot=[(0, 7.0), (0.1, 7.8), (0.4, 8.4), (0.8, 8.4), (0.93, 7.8), (1, 6.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (62, 12, 95) if v < 0.66 else ((40, 10, 90) if v < 0.84 else (78, 8, 90)))
    rnd = random.Random(402); net = []
    for x in range(cr.x0, cr.x1 - 1):
        t, b = cr.prof[x]
        for y in range(t, b):
            v = (y - t) / max(1, b - t)
            if v < 0.66 and ((x + y * 2) % 5 in (0, 1) if rnd.random() < 0.8 else rnd.random() < 0.5): net.append((x, y))
    V.mark(net, fixed=C(26, 8, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.36, C(66, 10, 90))
    b = BEND[f]; m = C(46, 10, 95)
    fins = [fp.tail(cr, 4, 3.5, 'rounded', bend=b * 0.6), fp.spiny(cr, 0.12, 0.72, 2, every=3, valley=0.2, lean=0.3),
            fp.edge(cr, 0.06, 0.16, 2, 'rounded', up=False, lean=0.4, flut=-FL[f] * 0.5), fp.blade(cr, 0.86, 3, width=2, angle=60, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(56, 10, 95), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.26))


# elephantfish 48x20 - mor_11 straightened: DEEP and compressed, L/D ~3.5, the back highest at mid-body, a long THIN down-curved SNOUT;
# a bronze-gold back, silver-pink flank, pale belly; a long low dorsal over the rear half, a short anal, a small forked tail.
def elephantfish(f):
    W, H = 48, 20
    cr = Creature(W, H)
    outline(cr, 6, 44, top=[(0, 9.5), (0.1, 7.5), (0.24, 6), (0.37, 4.5), (0.5, 4), (0.63, 4.5), (0.76, 5.6), (0.89, 7.8), (1, 11.0)],
            bot=[(0, 12), (0.24, 14), (0.37, 15), (0.5, 15.5), (0.63, 14.5), (0.76, 13.2), (0.89, 12.6), (1, 12.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (56, 24, 75) if v < 0.24 + hd(u, 0.3) else ((86, 4, 60) if v > 0.8 else (78, 5, 40)))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.22, C(64, 10, 70))
    b = BEND[f]; g = C(56, 16, 70)
    fins = [fp.tail(cr, 6, 4.5, 'forked', bend=b, fork=0.5), fp.edge(cr, 0.08, 0.58, 2.5, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.08, 0.22, 2.5, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5), fp.blade(cr, 0.78, 3.5, width=2, angle=55, flut=FL[f])]
    fx(fins, *[dict(col=g, tip=C(62, 14, 60), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# tigerfish 52x18 - tig_11 (facing left) on the grid: a sleek torpedo, L/D ~5, a long head; silver with a golden-olive back and thin
# DARK LENGTHWISE LINES; an adipose; the tail and lower fins ORANGE-RED, the tail edged dark.
def tigerfish(f):
    W, H = 52, 18
    cr = Creature(W, H)
    traced(cr, 7, 48, tail=520, snout=25, mid=225, yc=9, tilt=14,
           top=[(520, 205), (440, 190), (360, 183), (280, 180), (200, 185), (120, 195), (60, 210), (25, 235)],
           bot=[(520, 240), (440, 260), (360, 270), (280, 272), (200, 270), (120, 265), (60, 255), (25, 240)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (54, 18, 80) if v < 0.24 + hd(u) else (84, 3, 240))
    for v in (0.4, 0.58):                                                                             # thin continuous lines
        V.mark([(x, ypos(cr, x, v)) for x in range(at(cr, 0.04), at(cr, 0.82))], dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 20, 80))
    rd = C(72, 52, 88); g = C(56, 8, 80)
    fins = cyp_fins(cr, f, (8, 6, 0.55), (0.5, 0.62, 4.5), (0.12, 0.24, 3.5), (0.84, 4), ((rd, C(30, 20, 40)), (g, C(60, 30, 50)), (rd, rd), (C(70, 30, 70), C(70, 30, 70))))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), rd, h=1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.54))


# electric catfish 40x16 - ele_03 / _10 (studio, facing left) on the grid: a fat SAUSAGE, L/D ~4, a blunt rounded head, NO dorsal
# (only an adipose near the tail), a ROUNDED tail with a dark band and a pale rim; pink-grey with irregular BLACK SPOTS; 3 pairs of
# barbels.
def electric_catfish(f):
    W, H = 40, 16
    cr = Creature(W, H)
    traced(cr, 6, 34, tail=545, snout=25, mid=95, yc=8, tilt=14,
           top=[(545, 55), (500, 45), (440, 35), (360, 28), (280, 30), (200, 35), (120, 55), (60, 80), (25, 100)],
           bot=[(545, 120), (500, 135), (440, 150), (360, 158), (280, 160), (200, 158), (120, 150), (60, 135), (25, 110)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (56, 12, 50) if v < 0.36 + hd(u) else (76, 10, 45))
    V.mark(dots(cr, 0.1, 0.84, 0.05, 0.88, 3, 2, jit=1, seed=401), fixed=C(18, 6, 60))                 # spots over the whole flank (ele_03)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(66, 10, 50))
    barbels(cr, f, [((0, 'top'), [(1, 0), (2, 1)]), ((0, 'bot'), [(1, 1), (2, 2)]), ((2, 'bot'), [(0, 2), (-1, 3)])], C(76, 10, 50))
    b = BEND[f]; m = C(56, 12, 50)
    tl = fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6)
    fins = [tl, fp.edge(cr, 0.06, 0.2, 2.5, 'rounded', up=False, lean=0.3, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 3, width=2, angle=60, flut=FL[f])]
    fx(fins, dict(col=C(24, 6, 60), tip=C(56, 10, 50), tip_from=0.85, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)))
    fins.append(adipose(cr, at(cr, 0.06), at(cr, 0.18), C(50, 12, 50), h=2))
    return cr.render(paired(cr, fins, f, pelvic_u=0.44))


# Nile tilapia 44x24 - til_05 (held, facing left) on the grid: DEEP, L/D ~2.2, a long SPINY dorsal; grey-olive with a blue sheen,
# dark-edged scales and faint dark bars, a pale throat; the tail with dark VERTICAL stripes, the dorsal edge and tail tinged red.
def nile_tilapia(f):
    W, H = 44, 24
    cr = Creature(W, H)
    traced(cr, 7, 38, tail=495, snout=25, mid=180, yc=12,
           top=[(495, 120), (440, 95), (360, 78), (280, 70), (200, 80), (120, 105), (60, 145), (25, 178)],
           bot=[(495, 220), (440, 250), (360, 275), (280, 280), (200, 270), (120, 245), (60, 210), (25, 184)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (44, 10, 160) if v < 0.26 + hd(u) else ((82, 4, 100) if v > 0.8 else (62, 8, 170)))
    scale_net(cr, V, 0.04, 0.8, 0.26, 0.78)
    for u in (0.2, 0.36, 0.52, 0.68):
        x = at(cr, u); V.mark([(x, y) for y in range(ypos(cr, x, 0.1), ypos(cr, x, 0.7) + 1)], dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(60, 10, 170))
    b = BEND[f]; m = C(46, 8, 170); rd = C(50, 30, 30)
    tl = fp.tail(cr, 6, 6, 'truncate', bend=b * 0.7)
    fins = [tl, fp.spiny(cr, 0.3, 0.8, 4, every=2, valley=0.6, lean=0.3), fp.edge(cr, 0.06, 0.3, 4.5, 'rounded', lean=0.6, flut=FL[f] * 0.5),
            fp.edge(cr, 0.08, 0.28, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, dict(col=m, tip=rd, spots=(C(26, 6, 170), 2, 1, 1), alpha=(222, 204)), dict(col=m, tip=rd, alpha=(222, 204)),
       dict(col=m, tip=rd, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# African arowana 52x20 - het_04 (on a ruler, facing left) on the grid: a big-scaled CYLINDER, L/D ~4, a small conical head, the
# dorsal and anal set FAR BACK and running into a rounded tail; bronze-grey with BIG scales, paler below.
def african_arowana(f):
    W, H = 52, 20
    cr = Creature(W, H)
    traced(cr, 7, 48, tail=540, snout=55, mid=205, yc=10, tilt=18,
           top=[(540, 150), (480, 138), (400, 130), (320, 128), (240, 135), (160, 150), (100, 175), (55, 208)],
           bot=[(540, 222), (480, 245), (400, 256), (320, 262), (240, 262), (160, 255), (100, 240), (55, 214)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 10, 70) if v < 0.3 + hd(u) else ((76, 6, 70) if v > 0.78 else (60, 8, 70)))
    scale_net(cr, V, 0.04, 0.84, 0.2, 0.8, dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.42, C(64, 8, 70))
    b = BEND[f]; m = C(44, 10, 70)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6), fp.edge(cr, 0.02, 0.32, 3.5, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.26, 3, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.84, 4, width=2, angle=55, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(52, 10, 70), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# marbled lungfish 58x12 - lun_07 (aquarium) / _06: an EEL-LIKE rod tapering to a point, L/D ~11 (drawn 5 px deep); grey with a black
# MARBLED net, paler below; a continuous low fin round the tail; long THREAD-like pectoral and pelvic fins.
def marbled_lungfish(f):
    W, H = 58, 12
    cr = Creature(W, H)
    outline(cr, 5, 55, top=[(0, 6.2), (0.1, 5.2), (0.4, 4.0), (0.7, 3.6), (0.9, 3.8), (1, 5.0)],
            bot=[(0, 7.0), (0.1, 7.8), (0.4, 8.6), (0.7, 8.8), (0.9, 8.4), (1, 6.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (28, 6, 250) if v < 0.66 else (50, 6, 60))                          # dark, a pale net over it
    rnd = random.Random(407)
    V.mark([(x, y) for x in range(cr.x0, cr.x1 - 1) for y in range(cr.prof[x][0], cr.prof[x][1]) if (x + y) % 3 == 0 and rnd.random() < 0.7], fixed=C(58, 8, 250))
    V.apply(); finish(cr)
    eye_at(cr, 0.95, 0.4, C(60, 6, 250))
    for u, pts in ((0.84, [(-1, 2), (-4, 3)]), (0.5, [(-1, 2), (-4, 3)])):
        x = at(cr, u); barbel(cr, (x, cr.prof[x][1]), pts, C(56, 6, 250), alpha=220, sway=FL[f] * 0.5)
    b = BEND[f]; m = C(42, 6, 250)
    fins = [fp.tail(cr, 4, 2, 'pointed', bend=b * 0.5), fp.edge(cr, 0.02, 0.36, 1.5, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.3, 1.5, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(50, 6, 250), rays='none', alpha=(222, 204))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


SPECIES = {
    'mr_nile_bichir_swim_56x12_4f.png': (nile_bichir, 56, 12, 1),
    'mr_elephantfish_swim_48x20_4f.png': (elephantfish, 48, 20, 1),
    'mr_tigerfish_swim_52x18_4f.png': (tigerfish, 52, 18, 1),
    'mr_electric_catfish_swim_40x16_4f.png': (electric_catfish, 40, 16, 1),
    'mr_nile_tilapia_swim_44x24_4f.png': (nile_tilapia, 44, 24, 1),
    'mr_african_arowana_swim_52x20_4f.png': (african_arowana, 52, 20, 1),
    'mr_marbled_lungfish_swim_58x12_4f.png': (marbled_lungfish, 58, 12, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
