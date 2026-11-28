"""Remake v3, cold water batch 5: spiny dogfish, atlantic wolffish, common cuttlefish.  Rendering: volume.py, checked against
creature_style_standard.md.  Bodies TRACED from photos (rule A), each its own build: the dogfish a SLENDER little shark with a
pointed snout, a spine before each dorsal, NO anal fin and rows of white spots (not the heavy uc nurse / sand tiger); its upper
tail lobe is part of the outline (uc4 shark_lobe).  The wolffish a long heavy eel-like body with a big blunt head, dark bands and
one long dorsal - static body, the folds ripple.  The cuttlefish a broad oval mantle fringed all round by a thin fin that ripples
(the body stays still), the head with W-shaped pupils and short arms.  No mouths (rule G; no wolffish teeth either).
Photos: Wikimedia Commons / iNaturalist / FishBase / Seasearch (26 Nov 2026).
usage: python remake_v3_cw5.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge
from remake_v3_ms5 import ripple
from remake_v3_uc4 import shark_lobe

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ spiny dogfish 64x18
# photos (Squalus acanthias): a SLENDER little shark, L/D ~7, a long POINTED snout, big eye; SLATE GREY with a row or two of small
# WHITE SPOTS along the flank, pale belly; TWO small dorsals each with a sharp SPINE at its front edge, NO ANAL FIN, pectorals
# swept back, a tail with a longer upper lobe.
def spiny_dogfish(f):
    W, H = 64, 18
    cr = Creature(W, H)
    outline(cr, 13, 62, top=[(0, 9), (0.14, 8.2), (0.42, 6), (0.66, 5.4), (0.86, 6), (0.96, 7.6), (1, 9.2)],
            bot=[(0, 11), (0.14, 12), (0.42, 13.4), (0.7, 13.4), (0.88, 12.6), (0.97, 11.4), (1, 10.2)])
    lower = shark_lobe(cr, 10, 0.5, lower=5, sway=BEND[f] * 1.4, hb=4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (84, 4, 240) if mixed_edge(x, y, u, v, 0.66) else (50, 8, 240))
    for x in range(at(cr, 0.24), at(cr, 0.76), 4):                                                   # rows of small white spots
        V.mark([(x, ypos(cr, x, 0.3))], fixed=C(90, 2, 240))
        if (x // 4) % 2: V.mark([(x + 2, ypos(cr, x + 2, 0.5))], fixed=C(90, 2, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(70, 10, 120))
    m = C(46, 8, 240)
    fins = [lower,
            fp.edge(cr, 0.58, 0.66, 4, 'triangle', lean=0.7, flut=FL[f] * 0.4),
            fp.edge(cr, 0.24, 0.31, 3.5, 'triangle', lean=0.7, flut=FL[f] * 0.4),
            fp.blade(cr, 0.76, 5, width=3, angle=35, flut=FL[f]),
            fp.blade(cr, 0.34, 3, width=2, angle=28, flut=-FL[f])]
    fx(fins, *[dict(col=m, tip=C(54, 6, 240), rays='none', alpha=(240, 228))] * 5)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    px = im.load(); sp = A(C(32, 6, 240))
    for u in (0.66, 0.31):                                                                            # the dorsal spines (dark, short)
        x = at(cr, u); y = cr.prof[x][0] - 1
        for k in range(2):
            if 0 <= y - k < H and px[x, y - k][3] < 200: px[x, y - k] = sp
    return im


# ------------------------------------------------------------------------------------------------ atlantic wolffish 64x22
# photos (Anarhichas lupus): LONG and HEAVY, L/D ~5.5, a BIG BLUNT rounded head with a steep forehead, the body tapering to a thin
# tail; BLUE-GREY to olive-grey with TEN or more DARK VERTICAL BANDS (broken, running onto the dorsal); ONE long dorsal from the neck
# to the tail, a long anal, BIG rounded PECTORALS, a small rounded tail; no pelvics.  Static body, the folds ripple.
def atlantic_wolffish(f):
    W, H = 64, 22
    cr = Creature(W, H)
    outline(cr, 4, 59, top=[(0, 10.6), (0.2, 9.6), (0.5, 7.6), (0.78, 6.4), (0.9, 6.4), (0.97, 7.6), (1, 10)],
            bot=[(0, 11.6), (0.2, 13), (0.5, 15), (0.78, 15.8), (0.92, 15.4), (1, 12.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 6, 220) if mixed_edge(x, y, u, v, 0.74) else (54, 8, 225))
    for u in [0.08 + 0.07 * k for k in range(11)]:                                                   # dark vertical bands
        V.mark(vbar(cr, u, 0.0, 0.62, w=1), fixed=C(28, 8, 230))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.3, C(60, 8, 220))
    mem = C(50, 8, 225)
    fins = [fp.tail(cr, 3, 2.5, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.0, 0.84, 2.6, 0.9, waves=2.2),
            ripple(cr, f, 0.0, 0.46, 2.2, 0.8, waves=2.2, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=C(56, 8, 225), rays='lines', every=3, alpha=(232, 214))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.8, pect_v=0.62))
    px = im.load(); bd = A(C(28, 8, 230))
    for u in [0.08 + 0.07 * k for k in range(11)]:                                                   # bands running onto the dorsal
        x = at(cr, u); y = cr.prof[x][0] - 1
        for k in range(2):
            if 0 <= y - k < H and px[x, y - k][3] > 100: px[x, y - k] = (*bd[:3], px[x, y - k][3])
    return im


# ------------------------------------------------------------------------------------------------ common cuttlefish 44x24
# photos (Sepia officinalis): a broad OVAL MANTLE, flat-backed, fringed ALL ROUND by a thin rippling FIN; the head in front with big
# eyes (W-shaped pupils) and EIGHT short ARMS held together in a point; brown and cream ZEBRA STRIPES on the back (male display), a
# pale fin edge, pale below.  Static body: the fringe ripples, the arm tips sway.
def common_cuttlefish(f):
    W, H = 44, 24
    cr = Creature(W, H)
    outline(cr, 4, 30, top=[(0, 11), (0.1, 9), (0.3, 7.6), (0.6, 7.2), (0.82, 7.8), (0.94, 9), (1, 10.2)],
            bot=[(0, 12.6), (0.1, 14.4), (0.35, 15.8), (0.65, 16), (0.85, 15.4), (0.95, 14.2), (1, 13.2)])
    t1, b1 = cr.prof[cr.x1]
    for dx, (dt, db) in enumerate(((0, 0), (0, 0), (0, 0), (0, 0), (1, 0), (1, -1)), 1):            # the head, joined to the mantle
        cr.prof[cr.x1 + dx] = (t1 + dt, b1 + db)
    cr.x1 += 6
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    brown, cream, pale = (46, 22, 60), (80, 14, 80), (78, 10, 75)
    V.fill(lambda x, y, u, v: pale if mixed_edge(x, y, u, v, 0.7) else brown)
    xm = at(cr, 0.8)
    for x in range(cr.x0 + 2, xm, 3):                                                                # zebra bars on the mantle back
        t = cr.prof[x][0]
        V.mark([(x, y) for y in range(t + 1, ypos(cr, x, 0.55))], fixed=C(*cream))
    V.apply(); finish(cr)
    xe = cr.x1 - 3; ye = cr.prof[xe][0] + 2
    cr.extra += [(xe, ye, A(C(86, 30, 85))), (xe + 1, ye, A(C(86, 30, 85))), (xe, ye + 1, A(EYE_K)), (xe + 1, ye + 1, A(EYE_K)),
                 (xe - 1, ye + 1, A(C(86, 30, 85)))]                                                  # eye with a W pupil
    sw = [0, 1, 0, -1][f]
    t, b = cr.prof[cr.x1]; ac, ad = C(44, 22, 60), C(26, 16, 55)
    yc = (t + b) / 2.0 + 0.5
    for k in range(7):                                                                               # the arms, a tapering cone
        x = cr.x1 + 1 + k; h = max(1, 5 - (k * 2) // 3)
        y0 = int(round(yc - h / 2)) + (sw if k > 3 else 0)
        for y in range(y0, y0 + h):
            if 0 <= x < W and 0 <= y < H: cr.extra.append((x, y, A(ad if (y == y0 or y == y0 + h - 1 or k == 6) else ac)))
    fins = [ripple(cr, f, 0.02, 0.78, 1.3, 0.7, waves=2.0),
            ripple(cr, f, 0.02, 0.78, 1.3, 0.7, waves=2.0, up=False, lag=1.2)]
    tailfin = {}
    for y in range(cr.prof[cr.x0][0], cr.prof[cr.x0][1] + 1):                                         # fringe round the rear
        tailfin[(cr.x0 - 1, y)] = 1.0
        if (y + f) % 2: tailfin[(cr.x0 - 2, y)] = 1.0
    fins.append(dict(px=tailfin, col=(0, 0, 0)))
    fx(fins, *[dict(col=C(52, 18, 62), tip=C(80, 10, 78), tip_from=0.5, rays='none', alpha=(220, 200))] * 3)
    return cr.render(fins)


SPECIES = {
    'cw_spiny_dogfish_swim_64x18_4f.png': (spiny_dogfish, 64, 18, 1),
    'cw_atlantic_wolffish_swim_64x22_4f.png': (atlantic_wolffish, 64, 22, 1),
    'cw_common_cuttlefish_swim_44x24_4f.png': (common_cuttlefish, 44, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
