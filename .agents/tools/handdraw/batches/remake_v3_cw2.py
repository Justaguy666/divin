"""Remake v3, cold water batch 2 (wrasses, lumpfish, john dory, herring): cuckoo wrasse, ballan wrasse, tautog, lumpfish, john
dory, atlantic herring.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body TRACED
from photos with shapes.outline() (rule A), each with its own build and different from the cw1 wrasses: the LONG pointed cuckoo
wrasse, the BIG heavy ballan with a pale-spotted flank, the tautog with a STEEP rounded forehead, the GLOBULAR lumpfish with rows of
knobs, the tall thin OVAL john dory with long dorsal filaments and the eyespot (not the uc spadefish disc), the streamlined keeled
herring.  No mouths (rule G).  Photos: Wikimedia Commons / iNaturalist / FishBase / Seasearch (26 Nov 2026).
usage: python remake_v3_cw2.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from rr_common import hd
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge


# ------------------------------------------------------------------------------------------------ cuckoo wrasse 42x20
# photos (Labrus mixtus, male): LONG and slim for a wrasse, L/D ~4, a long POINTED head; ORANGE body, the head ELECTRIC BLUE, BLUE
# STRIPES running back from the head along the upper side; a long dorsal and anal edged blue, a rounded-square tail with a blue edge.
def cuckoo_wrasse(f):
    W, H = 42, 20
    cr = Creature(W, H)
    outline(cr, 6, 37, top=[(0, 8.8), (0.18, 8), (0.42, 6.4), (0.55, 6.1), (0.72, 6.5), (0.88, 7.6), (1, 9.2)],   # real proportions:
            bot=[(0, 10.8), (0.2, 11.8), (0.42, 13.2), (0.56, 13.1), (0.76, 12.4), (0.92, 11.2), (1, 10.2)])   # long pointed head
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    org, blue, belly = (64, 62, 55), (52, 46, 245), (76, 44, 70)
    V.fill(lambda x, y, u, v: blue if u > 0.8 + 0.05 * v else (belly if mixed_edge(x, y, u, v, 0.74) else org))
    for vv, u1 in ((0.2, 0.62), (0.42, 0.42)):
        V.mark([(x, ypos(cr, x, vv)) for x in range(at(cr, 0.2 if vv < 0.3 else 0.36), at(cr, 0.82))], fixed=C(54, 44, 245))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(60, 40, 240))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4.5, 'truncate', bend=b),
            fp.edge(cr, 0.12, 0.78, 3.5, 'low', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.42, 3, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(60, 56, 55), tip=C(56, 44, 245), tip_from=0.6, alpha=(220, 200))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.76))


# ------------------------------------------------------------------------------------------------ ballan wrasse 50x24
# photos (Labrus bergylta): the BIGGEST wrasse, heavy, L/D ~3.4, a big head with THICK LIPS, a gently arched back; GREEN-BROWN to
# reddish-brown, every scale with a PALE CENTRE so the flank is covered in PALE SPOTS in rows, a pale belly; a long low dorsal, a
# rounded tail.
def ballan_wrasse(f):
    W, H = 50, 24
    cr = Creature(W, H)
    outline(cr, 7, 44, top=[(0, 10.4), (0.18, 9.2), (0.42, 6.6), (0.55, 6.1), (0.72, 6.6), (0.86, 7.8), (0.96, 9.4), (1, 10.6)],   # real proportions:
            bot=[(0, 12.8), (0.2, 14.4), (0.42, 16.4), (0.55, 16.6), (0.74, 15.8), (0.9, 14), (1, 12.4)])                    # wrasse snout
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (40, 22, 110), (48, 24, 95), (64, 22, 80)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.76) else (back if v < 0.34 else flank))
    V.mark(dots(cr, 0.06, 0.88, 0.12, 0.8, 2, 2, seed=221), fixed=C(68, 20, 85))                    # pale scale centres
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(50, 26, 90))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5.5, 'rounded', bend=b),
            fp.spiny(cr, 0.36, 0.78, 3.5, every=2, valley=0.62),
            fp.edge(cr, 0.1, 0.38, 4, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.4, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(42, 22, 100), tip=C(52, 22, 95), alpha=(220, 200))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.72))


# ------------------------------------------------------------------------------------------------ tautog 50x26
# photos (Tautoga onitis, blackfish): STOUT and DEEP, L/D ~3, a STEEP ROUNDED FOREHEAD dropping to a short blunt snout, thick lips;
# DARK GREY-BLACK to olive with darker blotches, a PALE CHIN and throat; a long dorsal, a broad square tail.
def tautog(f):
    W, H = 50, 26
    cr = Creature(W, H)
    outline(cr, 7, 44, top=[(0, 11), (0.18, 9.8), (0.45, 7), (0.66, 6), (0.8, 6.2), (0.9, 7.6), (0.97, 10), (1, 12)],
            bot=[(0, 13.4), (0.2, 15), (0.45, 18), (0.72, 18.4), (0.9, 17.2), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly, chin = (28, 8, 120), (34, 8, 110), (46, 8, 100), (74, 6, 90)
    V.fill(lambda x, y, u, v: chin if (u > 0.82 and v > 0.62) else (belly if mixed_edge(x, y, u, v, 0.8) else (back if v < 0.34 else flank)))
    V.mark(dots(cr, 0.06, 0.8, 0.1, 0.75, 5, 4, shape=((0, 0), (1, 0), (0, 1), (1, 1)), jit=1, seed=222), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(40, 10, 110))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'truncate', bend=b),
            fp.spiny(cr, 0.38, 0.76, 4, every=2, valley=0.62),
            fp.edge(cr, 0.1, 0.4, 4.5, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.38, 4, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(30, 8, 120), tip=C(38, 8, 120), alpha=(225, 205))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.72))


# ------------------------------------------------------------------------------------------------ lumpfish 36x28
# photos (Cyclopterus lumpus): GLOBULAR, almost round, L/D ~1.8, a skin-covered HUMP instead of a first dorsal, THREE ROWS of bony
# KNOBS along each side, a short thick tail stalk; blue-grey to greenish (males reddish below in spring), paler belly; a small
# second dorsal and anal set far back, a rounded tail, the pelvic SUCKER disc under the belly.
def lumpfish(f):
    W, H = 36, 28
    cr = Creature(W, H)
    outline(cr, 7, 32, top=[(0, 12), (0.14, 10.6), (0.32, 7.4), (0.5, 5.4), (0.66, 5.6), (0.84, 7.6), (0.96, 10.4), (1, 12.6)],
            bot=[(0, 14.4), (0.14, 16.4), (0.35, 20), (0.55, 21.4), (0.78, 20.6), (0.92, 18), (1, 14.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (52, 16, 215), (60, 14, 205), (70, 20, 60)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.74) else (back if v < 0.36 else flank))
    for vv, (u0, u1) in ((0.12, (0.22, 0.8)), (0.42, (0.12, 0.84)), (0.7, (0.2, 0.72))):              # three rows of knobs
        for x in range(at(cr, u0), at(cr, u1), 3):
            y = ypos(cr, x, vv); V.mark([(x, y)], fixed=C(78, 10, 200)); V.mark([(x, y + 1)], fixed=C(36, 14, 215))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(56, 14, 210))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b),
            fp.edge(cr, 0.12, 0.3, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.12, 0.3, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(54, 14, 210), tip=C(62, 12, 210), alpha=(220, 200))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.72, pect_v=0.55))


# ------------------------------------------------------------------------------------------------ john dory 44x38
# photos (Zeus faber): a TALL, very thin OVAL (not a round disc), L/D ~1.7, the head with a steep concave upper profile and a long
# upturned jaw line (no mouth drawn); OLIVE-GREY to golden with faint wavy lines, a big BLACK EYESPOT ringed PALE YELLOW in the middle
# of the flank; the spiny dorsal with very LONG trailing FILAMENTS, rows of small spines along the dorsal and anal bases, a rounded
# tail.
def john_dory(f):
    W, H = 44, 38
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 17.4), (0.12, 15.6), (0.3, 12.4), (0.5, 10.4), (0.66, 10.2), (0.78, 11.6), (0.9, 14.4), (1, 17)],
            bot=[(0, 19.6), (0.12, 21.6), (0.3, 25), (0.5, 27), (0.7, 26.6), (0.86, 24), (0.96, 21.4), (1, 19.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (56, 20, 95), (64, 22, 90), (74, 16, 85)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.78) else (back if v < 0.3 else flank))
    for k in range(3):                                                                                # faint wavy lines
        V.mark([(x, ypos(cr, x, 0.25 + 0.22 * k) + ((x // 3) % 2)) for x in range(at(cr, 0.12), at(cr, 0.8), 2)], dk=-1)
    xs = at(cr, 0.52); ys = ypos(cr, xs, 0.5)
    ring = [(xs + dx, ys + dy) for dx in range(-2, 3) for dy in range(-2, 3) if abs(dx) + abs(dy) in (2, 3) and max(abs(dx), abs(dy)) == 2]
    V.mark(ring, fixed=C(82, 40, 95))
    V.mark([(xs + dx, ys + dy) for dx in range(-1, 2) for dy in range(-1, 2)], fixed=C(14, 6, 60))      # the eyespot
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.3, C(64, 26, 90))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b),
            fp.edge(cr, 0.1, 0.48, 4, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.5, 4, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(58, 20, 90), tip=C(66, 18, 90), alpha=(214, 196))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.66))
    # the spiny dorsal (Khoi 27 Nov, photo: 'the band does not look like a john dory'): a FAN of separate spines from the front of the
    # back - the front ones near upright, the rear ones leaning back, the front longest - a tan membrane between their lower part, the
    # rest of each spine a long pale trailing filament; the tips sway A-B-A-C
    px = im.load()
    spine, mem, memk = (*C(80, 32, 86)[:3], 240), (*C(44, 22, 80)[:3], 215), (*C(34, 18, 75)[:3], 225)
    rays = []
    for u, ang, L in ((0.77, 6, 9), (0.68, 22, 10), (0.59, 38, 9), (0.5, 54, 7)):
        x0 = at(cr, u); y0 = cr.prof[x0][0]; L = min(L, y0 - 1)                                       # stays inside the frame
        a_ = math.radians(ang + FL[f] * 4 * (L / 13.0))
        pts = []
        for j in range(1, L + 1):
            xx = int(round(x0 - math.sin(a_) * j)); yy = int(round(y0 - math.cos(a_) * j))
            if 0 <= xx < W and 0 <= yy < H and (not pts or pts[-1] != (xx, yy)): pts.append((xx, yy))
        rays.append(pts)
    for r0, r1 in zip(rays, rays[1:]):                                                               # membrane between the lower spines
        n = min(len(r0), len(r1)); k = max(2, int(n * 0.5))
        poly = r0[:k] + r1[:k][::-1]
        if len(poly) >= 3:
            for (xx, yy) in fp._raster(W, H, poly):
                if px[xx, yy][3] == 0: px[xx, yy] = memk if (xx + yy) % 3 == 0 else mem
    for pts in rays:
        for (xx, yy) in pts:
            if (xx, yy) not in cr.body: px[xx, yy] = spine
    return im


# ------------------------------------------------------------------------------------------------ atlantic herring 44x20
# photos (Clupea harengus): STREAMLINED, L/D ~4.6, a pointed head with the lower jaw jutting a little, a sharp KEELED belly line; a
# dark BLUE-GREEN back, bright SILVER sides with a soft violet sheen, white below; ONE dorsal in the MIDDLE of the back, a small
# anal far back, a deeply FORKED tail.
def atlantic_herring(f):
    W, H = 44, 20
    cr = Creature(W, H)
    outline(cr, 7, 40, top=[(0, 9), (0.2, 8.2), (0.45, 6.8), (0.6, 6.9), (0.78, 7.4), (0.92, 8.4), (1, 9.4)],   # real proportions (Khoi 28 Nov):
            bot=[(0, 10.6), (0.2, 11.8), (0.45, 13.4), (0.6, 13.2), (0.78, 12.4), (0.92, 11.2), (1, 10.2)])   # the head tapering
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (38, 26, 205), (76, 8, 250), (90, 3, 240)
    V.fill(lambda x, y, u, v: belly if mixed_edge(x, y, u, v, 0.72) else (back if v < 0.4 + hd(u) + 0.06 * ((x + y) % 2) else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark([(x, ypos(cr, x, 0.32)) for x in range(at(cr, 0.06), at(cr, 0.84))], fixed=C(66, 12, 280))   # violet sheen line
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(80, 6, 240))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.55),
            fp.edge(cr, 0.46, 0.6, 4, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.24, 2.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(62, 10, 220), tip=C(70, 8, 220), alpha=(200, 180))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.48))


SPECIES = {
    'cw_cuckoo_wrasse_swim_42x20_4f.png': (cuckoo_wrasse, 42, 20, 1),
    'cw_ballan_wrasse_swim_50x24_4f.png': (ballan_wrasse, 50, 24, 1),
    'cw_tautog_swim_50x26_4f.png': (tautog, 50, 26, 1),
    'cw_lumpfish_swim_36x28_4f.png': (lumpfish, 36, 28, 1),
    'cw_john_dory_swim_44x38_4f.png': (john_dory, 44, 38, 1),
    'cw_atlantic_herring_swim_44x20_4f.png': (atlantic_herring, 44, 20, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
