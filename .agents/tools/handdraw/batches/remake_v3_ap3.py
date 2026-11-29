"""Remake v3, asian peat swamp (ap) batch 3: the predators - pikehead, Bangka snakehead, forest snakehead, Asian arowana
(showpiece), Indonesian tiger perch, Bornean knifefish.  House swimmer way; every body TRACED from side-view photos with
shapes.outline() (rule A) and its proportions measured first (Khoi 28 Nov: deepest point, head size and taper, snout - no
template head, no pale gloss band).  Each its own build, apart from the approved ms northern snakehead (barred, blunt), bw silver
arowana (long, tapering, pale scales) and the bw / cs knifefishes: the needle-thin pikehead with its long pointed head and spotted
yellow fan tail; the round-headed mottled red-brown Bangka snakehead; the slimmer pointed-headed forest snakehead with a dark
stripe and blotch row; the deep straight-backed Asian arowana with big gold-edged scales, an upturned chin with two barbels and
orange fins; the deep, barred tiger perch with its sloping forehead; the humped featherback whose long anal fold runs to the tail.
No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), refs in Claude outputs/pipeline_study/refs_ap3.
usage: python remake_v3_ap3.py  -> sheets in hd_paths.OUT"""
import sys, os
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
from remake_v3_ms5 import ripple
from remake_v3_ce1 import band


# ------------------------------------------------------------------------------------------------ pikehead 46x14
# pike_02 / _00 (Luciocephalus pulcher): NEEDLE-thin, L/D ~7.5, the deepest point at mid-body (~0.45), a LONG POINTED head (a
# third of the body) tapering to a sharp snout; brown back with rows of small dark spots, a DARK STRIPE from the snout through the
# eye to the tail; a small dorsal and a short anal set FAR BACK, a big ROUNDED tail, YELLOW with black spots; a thread pelvic.
def pikehead(f):
    W, H = 46, 14
    cr = Creature(W, H)
    outline(cr, 7, 44, top=[(0, 6.0), (0.15, 5.2), (0.35, 4.6), (0.55, 4.7), (0.7, 5.1), (0.86, 5.9), (1, 6.8)],
            bot=[(0, 8.0), (0.15, 8.8), (0.35, 9.6), (0.55, 9.5), (0.7, 9.1), (0.86, 8.3), (1, 7.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (44, 22, 68) if v < 0.36 else ((66, 22, 80) if v > 0.66 else (54, 24, 72)))
    V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.02), cr.x1 + 1)], fixed=C(26, 14, 60))          # dark stripe
    V.mark(dots(cr, 0.06, 0.8, 0.0, 0.3, 3, 2, seed=3), fixed=C(30, 16, 62))                             # spotted back
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.46, C(60, 24, 75))
    b = BEND[f]; yel, spot = C(78, 60, 92), C(22, 10, 60)
    fins = [fp.tail(cr, 6, 4, 'rounded', bend=b * 0.8),
            fp.edge(cr, 0.16, 0.27, 3, 'rounded', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.12, 0.34, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.6)]
    fx(fins, dict(col=yel, tip=spot, tip_from=0.8, alpha=(232, 216)), dict(col=yel, tip=yel, alpha=(226, 206)),
       dict(col=C(60, 20, 75), tip=C(60, 20, 75), alpha=(214, 196)))
    fins.append(fp.blade(cr, 0.7, 2, width=1, angle=40, flut=FL[f]))
    xp = at(cr, 0.7); fp.filament(fins[-1], (xp - 1, cr.prof[xp][1] + 2), (xp - 6, cr.prof[xp][1] + 2 + FL[f]))
    fins[-1]['fx'] = dict(col=C(70, 14, 80), tip=C(70, 14, 80), rays='none', fil_col=C(70, 14, 80), fil_a=215)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    px = im.load(); dk = C(24, 10, 60)
    for x in range(0, cr.x0):                                                       # black spots on the yellow fan tail
        for y in range(H):
            r, g, b_, a_ = px[x, y]
            if a_ and ((x * 2 + y * 3) % 5 == 0) and r > g * 0.9: px[x, y] = dk + (a_,)
    return im


# ------------------------------------------------------------------------------------------------ Bangka snakehead 52x18
# bank_05 / _01 (Channa bankanensis): a long ROUND-sectioned body, L/D ~6, the back nearly STRAIGHT, deepest just behind mid-body;
# a ROUNDED, slightly flattened head (about a fifth of the length) with a blunt round snout; RED-BROWN with two rows of irregular
# dark blotches and a pale yellowish belly; a LONG dorsal and long anal, both spotted, a ROUNDED tail.
def bangka_snakehead(f):
    W, H = 52, 18
    cr = Creature(W, H)
    outline(cr, 8, 50, top=[(0, 6.6), (0.2, 5.4), (0.45, 4.9), (0.7, 5.0), (0.85, 5.6), (0.95, 6.6), (1, 7.6)],
            bot=[(0, 10.6), (0.2, 11.8), (0.45, 12.4), (0.62, 12.3), (0.8, 11.6), (0.93, 10.6), (1, 9.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (42, 30, 48) if v < 0.34 else ((70, 30, 82) if v > 0.72 else (52, 32, 52)))
    import random
    rnd = random.Random(7); blot = []
    for u in (0.06, 0.17, 0.29, 0.4, 0.52, 0.63, 0.74):                 # irregular blotches along the mid-flank
        x = at(cr, u + rnd.uniform(-0.02, 0.02)); w_, h_ = rnd.choice(((3, 3), (4, 2), (2, 3), (3, 2)))
        v0 = rnd.uniform(0.32, 0.46)
        blot += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(w_) for dy in range(h_) if not (dx in (0, w_ - 1) and dy in (0, h_ - 1) and rnd.random() < 0.6)]
    for u in (0.12, 0.35, 0.58):                                          # smaller saddles on the back
        x = at(cr, u); blot += [(x, ypos(cr, x, 0.12)), (x + 1, ypos(cr, x + 1, 0.12)), (x, ypos(cr, x, 0.12) + 1)]
    V.mark(blot, fixed=C(28, 18, 40))
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.34, C(50, 30, 50))
    b = BEND[f]; fin = C(50, 30, 60)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.8),
            fp.edge(cr, 0.04, 0.7, 3.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.04, 0.48, 3, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, *[dict(col=fin, tip=C(28, 16, 45), tip_from=0.75, alpha=(228, 210))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.76))


# ------------------------------------------------------------------------------------------------ forest snakehead 60x18
# luc_05 / _08 (Channa lucius): SLIMMER, L/D ~7, the deepest point at mid-body; a POINTED, pike-like head (a quarter of the
# length) tapering to a sharp snout; olive-grey back, a DARK STRIPE from the snout through the eye along the flank breaking
# into a row of big dark BLOTCHES, a pale cream-green belly; a long dark dorsal and anal, a ROUNDED tail.
def forest_snakehead(f):
    W, H = 60, 18
    cr = Creature(W, H)
    outline(cr, 9, 58, top=[(0, 6.8), (0.2, 5.8), (0.45, 5.1), (0.62, 5.1), (0.78, 5.6), (0.9, 6.6), (1, 8.0)],
            bot=[(0, 10.4), (0.2, 11.4), (0.45, 11.9), (0.62, 11.9), (0.78, 11.4), (0.9, 10.6), (1, 9.2)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (40, 12, 120) if v < 0.36 else ((72, 16, 110) if v > 0.68 else (50, 12, 115)))
    stripe = [(x, ypos(cr, x, 0.46)) for x in range(at(cr, 0.7), cr.x1 + 1)]
    for u in (0.08, 0.2, 0.32, 0.44, 0.56, 0.66):
        x = at(cr, u); stripe += [(x + dx, ypos(cr, x + dx, 0.36) + dy) for dx in range(-1, 2) for dy in range(0, 3)]
    V.mark(stripe, fixed=C(20, 8, 120))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(52, 16, 100))
    b = BEND[f]; fin = C(36, 10, 120)
    fins = [fp.tail(cr, 6, 4.5, 'rounded', bend=b * 0.8),
            fp.edge(cr, 0.04, 0.66, 3, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.04, 0.46, 2.5, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, *[dict(col=fin, tip=C(28, 8, 120), alpha=(226, 206))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.76))


# ------------------------------------------------------------------------------------------------ Asian arowana 72x32 (showpiece)
# aro_02 / _06 (Scleropages formosus, golden): DEEP for an arowana, L/D ~3.9, the BACK STRAIGHT from the snout to the dorsal, the
# belly deepest at mid-body; the head a quarter of the length with the lower jaw slanting UP to an upturned chin carrying TWO
# BARBELS; FIVE rows of BIG scales, each edged bright gold, the back a darker green-bronze band; dorsal and anal FAR BACK, a
# big ROUNDED tail, orange fins, long low pectorals.
def asian_arowana(f):
    W, H = 72, 32
    cr = Creature(W, H)
    outline(cr, 12, 68, top=[(0, 12.0), (0.15, 10.6), (0.3, 9.4), (0.5, 8.6), (0.7, 8.3), (0.88, 8.4), (0.97, 8.8), (1, 9.4)],
            bot=[(0, 16.6), (0.15, 19.2), (0.3, 21.6), (0.45, 22.4), (0.6, 22.0), (0.75, 21.0), (0.85, 19.4), (0.93, 16.4), (1, 10.6)])

    import math
    def scale(x, y, u, v):
        if v < 0.16: return (40, 22, 120)                                                       # green-bronze back
        if u > 0.82: return (62, 40, 92)                                                        # gill cover, no scales
        row = int((v - 0.16) / 0.17); yy = (v - 0.16) / 0.17 - row
        xx = (x + 3 * (row % 2)) % 6
        if abs(xx - 1.6 * (1 - math.sin(math.pi * yy))) < 0.7: return (74, 50, 88)               # '(' rim on each big scale
        return (58, 42, 96) if row < 3 else (63, 38, 90)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(scale); V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.3, C(62, 50, 60))
    xc = cr.x1 - 1; yc = cr.prof[xc][1]
    barbel(cr, (xc + 1, yc - 1), [(2, -2)], C(70, 40, 80), alpha=225, sway=FL[f] * 0.5)
    barbel(cr, (xc, yc), [(2, -1)], C(70, 40, 80), alpha=225, sway=-FL[f] * 0.5)
    b = BEND[f]; org, red = C(62, 60, 56), C(54, 64, 44)
    fins = [fp.tail(cr, 9, 7.5, 'rounded', bend=b),
            fp.edge(cr, 0.1, 0.28, 7, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.06, 0.34, 7, 'rounded', up=False, lean=0.6, flut=-FL[f])]
    fx(fins, dict(col=org, tip=red, tip_from=0.6, alpha=(232, 214)), dict(col=C(56, 50, 70), tip=org, tip_from=0.6),
       dict(col=org, tip=red, tip_from=0.6, alpha=(232, 214)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5, pect_u=0.8, pect_v=0.75))


# ------------------------------------------------------------------------------------------------ Indonesian tiger perch 44x30
# tig_02 traced on a grid (Datnioides microlepis): VERY DEEP, L/D ~2 (body without the tail); the SNOUT LOW (a fifth of the depth
# up from the chin), the forehead rising in a STRAIGHT steep slope to the highest back over the spiny dorsal (0.35-0.5), the back
# staying high to the end of the soft dorsal, then dropping ABRUPTLY to a short narrow caudal peduncle; the belly nearly flat.
# GOLDEN-yellow with BROAD BLACK BARS slanting back from the dorsal (one through the eye, four on the body, one on the
# peduncle); a spiny dorsal joined to a rounded soft dorsal, a rounded anal, big DARK pelvics, a rounded tail.
def slant_bar(cr, u, half, slant):
    """a bar whose top leans toward the head by `slant` px (the bottom toward the tail)"""
    pts = []
    for x in range(at(cr, u) - 5, at(cr, u) + 6):
        t, b = cr.prof.get(x, (0, -1))
        for y in range(t, b + 1):
            v = (y - t) / max(1, b - t); c = at(cr, u) + slant * (0.5 - v)
            if abs(x - c) <= half: pts.append((x, y))
    return pts


def tiger_perch(f):
    W, H = 44, 30
    cr = Creature(W, H)
    outline(cr, 9, 40, top=[(0, 14.2), (0.05, 13.4), (0.09, 9.4), (0.2, 7.4), (0.35, 7.0), (0.5, 7.0), (0.6, 7.4), (0.7, 9.2),
                            (0.8, 11.6), (0.9, 13.8), (1, 16.4)],
            bot=[(0, 18.2), (0.05, 19.4), (0.08, 21.6), (0.3, 22.6), (0.5, 22.8), (0.65, 22.4), (0.8, 21.4), (0.9, 20.0),
                 (0.97, 18.6), (1, 17.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (60, 36, 70) if u > 0.84 else (74, 46, 86))
    blk = C(18, 6, 60)
    for (u, hw, sl) in ((0.02, 0.7, 0), (0.2, 1.2, 3), (0.35, 1.3, 3), (0.5, 1.3, 3), (0.65, 1.2, 3), (0.82, 1.0, 2)):
        V.mark(slant_bar(cr, u, hw, sl), fixed=blk)
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.5, C(56, 36, 70))
    b = BEND[f]; fin = C(64, 36, 80)
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.26, 0.56, 5, every=2, valley=0.7, lean=0.3),
            fp.edge(cr, 0.07, 0.27, 5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.07, 0.23, 3, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=blk, tip_from=0.7, alpha=(226, 208)), dict(col=C(40, 20, 70), tip=fin, tip_from=0.8, alpha=(232, 214)),
       dict(col=fin, tip=C(40, 20, 70), tip_from=0.7), dict(col=fin, tip=blk, tip_from=0.7, alpha=(232, 214)))
    fins.append(fp.blade(cr, 0.55, 6, width=3, angle=28, flut=FL[f]))
    fins[-1]['fx'] = dict(col=blk, tip=fin, tip_from=0.85, rays='none', alpha=(236, 220))
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.62, pect_v=0.55))


# ------------------------------------------------------------------------------------------------ Bornean knifefish 64x30
# kni_04 / _03 (Chitala borneensis, a featherback): a SMALL head with a dip at the nape, the back rising in a HUMP to its highest
# at ~0.7 and the belly deepest there too, the body then tapering to a THIN tail; plain SILVER, grey-green on the back; a LONG
# ANAL fold from the belly to the tail tip where it joins a tiny tail, a small feather-like dorsal mid-back.  It swims by rippling
# the anal fold: the body stays still (house eel rule).
def bornean_knifefish(f):
    W, H = 64, 30
    cr = Creature(W, H)
    outline(cr, 6, 60, top=[(0, 13.0), (0.15, 12.2), (0.35, 10.6), (0.55, 8.0), (0.68, 6.7), (0.76, 6.8), (0.84, 8.8), (0.9, 10.2), (0.96, 11.4), (1, 12.6)],
            bot=[(0, 14.4), (0.15, 15.8), (0.35, 18.4), (0.55, 20.8), (0.68, 21.4), (0.78, 20.6), (0.88, 18.0), (0.95, 15.4), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 8, 170) if v < 0.24 else (70, 4, 220))
    V.mark(dots(cr, 0.12, 0.66, 0.3, 0.7, 4, 4, jit=1, seed=5), fixed=C(56, 6, 210))           # faint fine spots
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.4, C(66, 6, 200))
    b = BEND[f]; fin = C(66, 6, 200)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=b * 0.4),
            ripple(cr, f, 0.0, 0.7, 4, 1.0, waves=2.0, up=False),
            fp.blade(cr, 0.5, 4, width=2, angle=55, up=True, flut=FL[f])]
    fx(fins, *[dict(col=fin, tip=fin, rays='lines', alpha=(212, 192))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.82, pect_v=0.62))


SPECIES = {
    'ap_pikehead_swim_46x14_4f.png': (pikehead, 46, 14, 1),
    'ap_bangka_snakehead_swim_52x18_4f.png': (bangka_snakehead, 52, 18, 1),
    'ap_forest_snakehead_swim_60x18_4f.png': (forest_snakehead, 60, 18, 1),
    'ap_asian_arowana_swim_72x32_4f.png': (asian_arowana, 72, 32, 1),
    'ap_indonesian_tiger_perch_swim_44x30_4f.png': (tiger_perch, 44, 30, 1),
    'ap_bornean_knifefish_swim_64x30_4f.png': (bornean_knifefish, 64, 30, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
