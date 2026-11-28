"""Remake v3: the pf / bw / ac crustaceans (Khoi 28 Nov 2026: after the recolour their silhouettes no longer fit the game's
current crustaceans).  Each its own build on the approved bones (bb7 prawn() for shrimps, front-on crab, side-view amphipod);
sizes and rows as the old sheets, so the scenes stay.  Photos (refs_crus/: iNaturalist research-grade + Wikimedia Commons):
amano Caridina multidentata, crystal red shrimp (Caridina cf. cantonensis, red-white form), ghost shrimp Palaemonetes paludosus,
wood shrimp Atya scabra, amazon crab Sylviocarcinus pictus, blue Baikal amphipod Eulimnogammarus cyaneus, giant spiny amphipod
Acanthogammarus victorii.
usage: python remake_v3_crus1.py -> sheets in hd_paths.OUT"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_bb7 import prawn
from remake_v3_cs8 import gait
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def _paint(im, fn):
    """post-pass over the opaque body: fn(x, v, u) -> rgb or None, v 0 top .. 1 bottom of the column, u 0 tail .. 1 head"""
    px = im.load(); W, H = im.size
    cols = {x: [y for y in range(H) if px[x, y][3] >= 200 and px[x, y][3] != 230 and px[x, y][3] != 190] for x in range(W)}
    body = {x: ys for x, ys in cols.items() if len(ys) >= 3}
    if not body: return im
    x0, x1 = min(body), max(body)
    for x, ys in body.items():
        run = [ys[0]]
        for y in ys[1:]:
            if y == run[-1] + 1: run.append(y)
            else: break
        if len(run) < 3: continue
        t, b = run[0], run[-1]
        for y in range(t + 1, b):
            c = fn(x, (y - t) / max(1, b - t), (x - x0) / max(1, x1 - x0))
            if c is not None: a = px[x, y][3]; px[x, y] = A(c, a)
    return im


# ------------------------------------------------------------------------------------------------ amano shrimp 40x18
# amano_02 / _03 / _06: a LONG, slender, see-through grey-green shrimp, the back only gently arched; a row of reddish-brown DASHES
# low along the side (longer on the abdomen) over fine dots, a faint pale line along the back; short rostrum, long antennae.
def amano(f, md='move'):
    im = prawn(f, md, 40, 18, 7, 31,
               top=[(0, 10.6), (0.15, 9.0), (0.32, 7.6), (0.5, 7.2), (0.7, 7.6), (0.88, 7.8), (1, 9.4)],
               bot=[(0, 12.2), (0.2, 12.8), (0.5, 13.0), (0.85, 12.8), (1, 11.6)],
               body_c=(70, 8, 130), leg=C(56, 8, 120), ant=C(58, 10, 110), rostrum=[(1, 0), (2, 0), (3, 0)],
               alpha=228, seg=(0.13, 0.26, 0.39), legs_u=(0.6, 0.7, 0.8), fan_n=5)
    dash, dot = C(48, 30, 45), C(56, 20, 50)
    def mk(x, v, u):
        if 0.6 <= v <= 0.8 and 0.08 < u < 0.92:
            return dash if (x % 4) in (0, 1) and abs(v - 0.7) < 0.08 else None
        if 0.28 <= v <= 0.42 and 0.1 < u < 0.85 and (x * 3) % 7 == 0: return dot
        return None
    return _paint(im, mk)


# ------------------------------------------------------------------------------------------------ crystal red shrimp 32x16
# wm_05 / wm_03 (Caridina cf. cantonensis, red form): a STOCKY shrimp with the hump forward over the carapace, the abdomen tapering
# straight back; WHITE with broad deep-RED bands: the carapace red with a white collar, a red band across the middle abdomen, the
# tail red with a white fan tip; red-and-white legs.
def crystal_red(f, md='move'):
    red, white = C(40, 56, 28), C(90, 4, 90)
    im = prawn(f, md, 32, 16, 5, 24,
               top=[(0, 9.8), (0.2, 8.4), (0.42, 7.2), (0.62, 6.0), (0.78, 5.8), (0.9, 6.6), (1, 8.4)],
               bot=[(0, 11.0), (0.3, 11.8), (0.6, 12.0), (0.9, 11.4), (1, 10.2)],
               body_c=(90, 4, 90), leg=C(60, 30, 30), ant=C(80, 10, 40), rostrum=[(1, 0), (2, 0)],
               seg=(0.16, 0.32, 0.48), legs_u=(0.64, 0.74, 0.84), fan_n=4)
    def band(x, v, u):
        if u > 0.62 and not (0.6 < u < 0.68): return red                       # carapace red, a thin white collar band behind the eye
        if 0.62 < u < 0.7: return None
        if 0.3 <= u <= 0.48: return red                                          # the mid-abdomen saddle
        if u < 0.1: return red                                                   # tail stem
        return None
    im = _paint(im, band)
    px = im.load()                                                               # the fan: red with white tips
    for y in range(16):
        for x in range(0, 6):
            if 0 < px[x, y][3] < 255: px[x, y] = A(white if x <= 1 else red, px[x, y][3])
    return im


# ------------------------------------------------------------------------------------------------ ghost shrimp 32x16
# ghost_00 / _08 / _09 (Palaemonetes paludosus): GLASS-CLEAR, a long upturned ROSTRUM with teeth, the abdomen bent sharply at the
# 3rd segment (a high hump mid-back), the gut a faint line, ORANGE-RED dots on the tail fan and the first legs; small thin claws
# held forward; long antennae.
def ghost(f, md='move'):
    orange = C(62, 50, 55)
    def claws(cr, st, tw):
        b = cr.prof[at(cr, 0.86)][1]
        for p in line((at(cr, 0.86), b + 1), (cr.x1 + 3, b + 2)): cr.extra.append((p[0], p[1], A(C(70, 8, 100), 190)))
        cr.extra.append((cr.x1 + 4, b + 2 - tw * 0, A(orange, 220)))
    im = prawn(f, md, 32, 16, 6, 23,
               top=[(0, 9.2), (0.2, 7.4), (0.38, 5.4), (0.5, 5.4), (0.66, 6.8), (0.86, 7.0), (1, 8.0)],
               bot=[(0, 10.6), (0.3, 11.2), (0.6, 11.4), (0.9, 11.0), (1, 9.8)],
               body_c=(82, 4, 110), leg=C(70, 6, 100), ant=C(72, 6, 100),
               rostrum=[(1, 0), (2, -1), (3, -1), (4, -2), (5, -2)], teeth=[(2, -2), (4, -3)],
               alpha=170, seg=(0.14, 0.28, 0.42), legs_u=(0.58, 0.68, 0.78), fan_n=4, extra=claws)
    gut = C(56, 20, 70)
    im = _paint(im, lambda x, v, u: gut if 0.42 <= v <= 0.55 and 0.15 < u < 0.7 and x % 2 == 0 else None)
    px = im.load()
    for (x, y) in ((2, 9), (3, 11), (13, 9)):                                    # orange dots: tail fan and mid side
        if px[x, y][3]: px[x, y] = A(orange, max(px[x, y][3], 210))
    return im


# ------------------------------------------------------------------------------------------------ wood shrimp 32x16
# atya_04 / _05 / _06 / _07 (Atya scabra): a HEAVY, rough brown-olive shrimp, the carapace tall; the THIRD LEGS enormously thick
# and spiny, set wide; no claws - two pairs of FILTER FANS on short arms in front of the head; short rostrum, short thick antennae.
def wood_shrimp(f, md='move'):
    W, H = 32, 16
    def parts(cr, st, tw):
        # the filter fans (Khoi 28 Nov: the first pass read as a loose silver wedge): two small brushes of brown bristles hanging
        # straight from under the head, joined to it, opening one bristle wider in B / C
        op = [1, 2, 1, 0][f] if md == 'move' else [1, 2, 2, 1][f]
        root, bri = C(34, 20, 60), C(50, 22, 66)
        for k in range(2):
            ax = cr.x1 - 2 * k; ay = cr.prof[ax][1] + 1
            cr.extra.append((ax, ay, A(root)))
            for j in range(op + 2):                                                # bristles fan down-forward from the root
                q = (ax + j, ay + 1 + (1 if j < op + 1 else 0))
                if q not in cr.body and q[1] < H - 1 and q[0] < W: cr.extra.append((q[0], q[1], A(bri, 215)))
            q = (ax + 1, ay + 2 + (op > 0))
            if q[1] < H - 1: cr.extra.append((q[0], q[1], A(bri, 200)))
        x = at(cr, 0.7); b = cr.prof[x][1]; d = st                                 # the huge third leg: thigh forward-down,
        lc, dc, sp = C(56, 24, 70), C(40, 20, 64), C(28, 14, 60)                    # a 3 px thick knee, shin down to the floor
        thigh = line((x, b + 1), (x + 4, b + 2)); shin = line((x + 4, b + 3), (x + 3 + d, H - 1))
        for (px_, py) in thigh: cr.extra += [(px_, py, A(lc)), (px_, py + 1, A(dc)), (px_ - 1, py + 1, A(dc))]
        for (px_, py) in shin: cr.extra += [(px_, py, A(lc)), (px_ + 1, py, A(dc))]
        for (px_, py) in shin[::2]: cr.extra.append((px_ - 1, py, A(sp)))         # spines along the shin
    im = prawn(f, md, W, H, 6, 24,
               top=[(0, 7.0), (0.2, 5.2), (0.4, 3.6), (0.62, 2.8), (0.82, 3.0), (1, 5.0)],
               bot=[(0, 8.8), (0.3, 9.6), (0.6, 10.0), (0.9, 9.4), (1, 8.0)],
               body_c=(40, 26, 64), leg=C(34, 18, 60), ant=C(46, 16, 60), rostrum=[(1, 0)],
               seg=(0.14, 0.28, 0.42), legs_u=(0.56, 0.62), fan_n=4, extra=parts)
    rough = C(28, 20, 58)
    return _paint(im, lambda x, v, u: rough if 0.2 < v < 0.8 and (x * 5 + int(v * 9) * 3) % 7 == 0 else None)


# ------------------------------------------------------------------------------------------------ amazon crab 32x20 (3 rows)
# sylvio_07 / _08 / _01 (Sylviocarcinus pictus): seen FRONT-ON; a ROUNDED, smooth domed carapace a little wider than long with
# small teeth at the front corners, mauve-brown to purple-grey; LONG thin walking legs splayed WIDE out to the sides; two
# equal mid-size claws held LOW at the sides, the palms orange-brown with dark fingers; eyes on short stalks in the front notch.
def amazon_crab(f, md='move'):
    W, H = 32, 20; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 9, 22, top=[(0, 10.4), (0.1, 8.0), (0.25, 7.0), (0.5, 6.6), (0.75, 7.0), (0.9, 8.0), (1, 10.4)],
            bot=[(0, 12.0), (0.15, 13.4), (0.5, 14.0), (0.85, 13.4), (1, 12.0)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (40, 16, 345))
    V.mark([(x, 7) for x in range(12, 20)], dk=2)                                 # the lit front of the dome
    V.mark([(13, 10), (18, 10), (15, 9), (16, 9)], dk=-2)                          # H-groove
    V.mark([(cr.x0 + 1, 8), (cr.x1 - 1, 8)], dk=3)                                 # front-corner teeth catch the light
    V.apply(); finish(cr)
    st = [0, 1, 0, -1][f] if md == 'move' else 0
    lc, dc = C(46, 14, 340), C(34, 12, 340)
    legs = []
    for i in range(4):                                                            # long legs splayed out: thigh up-out, shin down-out
        dx = st if i % 2 == 0 else -st
        sx, sy = cr.x0, 10 + i // 2
        kx, ky = 7 - 2 * i, 7 + i // 2
        c_ = lc if i % 2 else dc
        for (x, y) in line((sx, sy), (kx, ky)): legs += [(x, y, A(c_)), (x, y + 1, A(dc))]     # thigh 2 px
        for (x, y) in line((kx, ky + 2), (max(0, kx - 1 + dx), floor)): legs.append((x, y, A(c_)))  # shin 1 px
    for (x, y, c) in legs: cr.extra += [(x, y, c), (mir(x), y, c)]
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    cl, cm, cd, fing = C(60, 40, 50), C(52, 42, 45), C(40, 36, 40), C(22, 10, 340)
    for side in (-1, 1):                                                          # equal claws, low at the sides
        x0 = 8 if side < 0 else mir(8) - 3
        pts = []
        for dx in range(4):
            for dy in range(3):
                if (dx, dy) in (((0, 0), (3, 2)) if side < 0 else ((3, 0), (0, 2))): continue
                pts.append((x0 + dx, 14 + dy - lift, cl if dy == 0 else (cm if dy == 1 else cd)))
        fx_ = x0 + 4 if side < 0 else x0 - 1
        pts += [(fx_, 14 - lift - o, fing), (fx_, 16 - lift, fing)]
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (14, mir(14)):
        cr.extra += [(ex, 6, A(C(36, 14, 345))), (ex, 5 - up, A(EYE_K)), (ex, 4 - up, A(EYE_W))]
    return cr.render([])


# ------------------------------------------------------------------------------------------------ amphipods (side view)
def amphipod(f, md, W, H, x0, x1, top, bot, mat, seg_u, legs_front, legs_back, ant, leg_c, spines=None, plate_spines=None,
             eye=None, uro=None):
    st, tw = gait(f, md)
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: mat)
    for u in seg_u:                                                               # segment rings
        x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)
    V.apply(); finish(cr)
    floor = H - 1
    for i, (u, ln) in enumerate(legs_front):                                     # legs walk forward-down
        x = at(cr, u); b = cr.prof[x][1]; d = st if i % 2 == 0 else -st
        for p in line((x, b + 1), (x + ln + d, floor)): cr.extra.append((p[0], p[1], A(leg_c, 235)))
    for i, (u, ln) in enumerate(legs_back):                                      # hind legs back-down
        x = at(cr, u); b = cr.prof[x][1]; d = -st if i % 2 == 0 else st
        for p in line((x, b + 1), (x - ln + d, floor)): cr.extra.append((p[0], p[1], A(leg_c, 235)))
    if spines:
        for (u, h_, lean, col) in spines:                                         # tall dorsal spines: solid thorns, 3 px at the
            x = at(cr, u); t = cr.prof[x][0]                                        # base tapering to a point, leaning back, the
            dark, lit = darken_lab(col, 22, 1), C(74, 44, 72)                       # rear edge dark, the front edge lit
            for k in range(1, h_ + 1):
                wk = max(1, int(round(3 * (1 - (k - 1) / h_))))
                xx = x - (k * lean) // h_ - wk // 2
                for j in range(wk):
                    c = dark if (j == 0 and wk > 1) else (lit if j == wk - 1 else col)
                    if k == h_: c = dark
                    cr.extra.append((xx + j, t - k, A(c)))
    if plate_spines:
        for (u, col) in plate_spines:                                             # short spines off the side plates
            x = at(cr, u); b = cr.prof[x][1]; cr.extra.append((x - 1, b + 1, A(col)))
    t = cr.prof[cr.x1][0]
    for k, (dx, dy, ln) in enumerate(ant):                                       # two pairs of antennae
        tip = (min(W - 1, cr.x1 + dx), max(0, t + dy - (tw if k == 0 else -tw)))
        for p in line((cr.x1, t + 1 + k), tip):
            if 0 <= p[1] < H and 0 <= p[0] < W and p not in cr.body: cr.extra.append((p[0], p[1], A(ln, 215)))
    if uro:
        yc = cr.prof[cr.x0][1]
        for (dx, dy) in uro: cr.extra.append((cr.x0 + dx, yc + dy, A(darken_lab(C(*mat), 6, 1))))
    xe = at(cr, 0.92); te = cr.prof[xe][0]
    cr.extra += [(xe, te + 1, A(EYE_W)), (xe, te + 2, A(EYE_K))]
    return cr.render([])


# blue Baikal amphipod 24x14 (Eulimnogammarus cyaneus; shallow stony shore): a SMALL smooth gammarid, the body curved like a
# comma, turquoise-blue all over, the antennae long and paler with orange tips; thin legs.
def blue_amphipod(f, md='move'):
    tip = C(62, 50, 50)
    return amphipod(f, md, 24, 14, 4, 18,
                    top=[(0, 8.6), (0.2, 6.6), (0.45, 5.6), (0.7, 5.6), (0.9, 6.2), (1, 7.6)],
                    bot=[(0, 10.0), (0.3, 10.6), (0.6, 10.8), (0.9, 10.2), (1, 9.0)],
                    mat=(58, 32, 215), seg_u=(0.16, 0.32, 0.48, 0.64, 0.8),
                    legs_front=[(0.86, 2), (0.74, 1), (0.62, 1)], legs_back=[(0.44, 1), (0.3, 2)],
                    ant=[(5, -4, C(72, 20, 210)), (4, 2, tip)], leg_c=C(62, 22, 210),
                    uro=[(-1, -1), (-2, 0), (-3, 0)])


# giant spiny amphipod 40x22 (Acanthogammarus victorii; deep Baikal): a big AMBER-ORANGE gammarid, the back bearing a row of TALL
# SHARP SPINES (one per segment, leaning back, the middle ones longest), short spines off the side plates, long spiny legs and
# long antennae; the abdomen curled under at the rear.
def spiny_amphipod(f, md='move'):
    amber, spine = C(60, 52, 62), C(70, 46, 70)
    sp = [(0.3, 3, 1, amber), (0.46, 6, 2, amber), (0.6, 7, 2, amber), (0.76, 3, 1, amber)]
    return amphipod(f, md, 40, 22, 6, 30,
                    top=[(0, 14.0), (0.2, 11.4), (0.45, 10.2), (0.7, 10.4), (0.9, 11.2), (1, 12.8)],
                    bot=[(0, 16.4), (0.3, 17.0), (0.6, 17.2), (0.9, 16.4), (1, 14.8)],
                    mat=(56, 54, 58), seg_u=(0.12, 0.24, 0.36, 0.48, 0.6, 0.72, 0.84),
                    legs_front=[(0.88, 3), (0.76, 2), (0.64, 2)], legs_back=[(0.46, 2), (0.32, 3), (0.2, 3)],
                    ant=[(9, -8, C(66, 40, 66)), (8, 0, C(62, 44, 62))], leg_c=C(62, 46, 64),
                    spines=sp, plate_spines=[(0.3, spine), (0.5, spine), (0.7, spine)],
                    uro=[(-1, -1), (-2, 0), (-3, 1), (-2, 1)])


SPECIES = {
    'pf_amano_shrimp_move_40x18_4f.png': (amano, 2),
    'pf_caridina_cantonensis_move_32x16_4f.png': (crystal_red, 2),
    'pf_ghost_shrimp_move_32x16_4f.png': (ghost, 2),
    'bw_wood_shrimp_move_32x16_4f.png': (wood_shrimp, 2),
    'bw_amazon_crab_move_32x20_4f.png': (amazon_crab, 3),
    'ac_blue_baikal_amphipod_move_24x14_4f.png': (blue_amphipod, 2),
    'ac_giant_spiny_amphipod_move_40x22_4f.png': (spiny_amphipod, 2),
}

if __name__ == '__main__':
    import re
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
