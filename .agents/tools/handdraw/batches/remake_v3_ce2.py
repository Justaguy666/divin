"""Remake v3, coral reef batch 2 (deep-bodied fish), v3 (Khoi 27 Nov: 'the silhouettes look good but the fins, body ... are not
expressed well enough - gather more photos and information; colourful, varied shapes may need more modules').  emperor angelfish,
flame angelfish, copperband butterflyfish, longnose butterflyfish, moorish idol.
  * references: 10-14 more photos per species (refs_ce2/_more_*.jpg) and the species accounts (Wikipedia, FishBase): the emperor's
    dark mask, the blackish band over the pectoral edged bright blue in front and thin yellow behind, the dark blue anal with
    lighter blue stripes, the yellow tail; the flame angel's bars and the blue-and-black banded rear of the dorsal and anal; the
    copperband's bands, the dorsal eyespot and the dark bar on the tail base; the longnose's black-over-white head and the black
    spot on the anal; the idol's two black bands, the yellow rear, the yellow snout saddle, the whip dorsal and the black tail
    edged white;
  * bodies on trace.py (measured on the photos), the body proper only; the soft dorsal / anal, tail, pelvics and pectorals as
    separate MEMBRANES on reefkit.py, made the way pf_angelfish / bw_altum / bw_festivum are (read pixel by pixel): a mottled
    fill, a coloured rim, a dark leading edge where the species has one, colour bands that run on from the body; the body never
    moves, the fins SWING about their bases (A-B-A-C), the pelvics trail as filaments;
  * stripes and bands follow the body contour (reefkit.stripes).
v4 (approved 27 Nov): back on the house pipeline and animation.  v5 (Khoi 27 Nov, from ce3: 'fins carrying the body pattern need no
outline between body and fin' + 'the animation moves the fins only, not the body'): solidfin.Solid one mass + flutter, the traced
tail, pectoral.flap_pectoral - see the v5 block below.
No mouths (rule G): the snouts stay closed.
usage: python remake_v3_ce2.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import EYE_K, EYE_W
from sp_a import FL
from trace import Trace
from reefkit import stripes
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs2 import fx
from remake_v3_sp1 import paint
from solidfin import Solid
from pectoral import flap_pectoral

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


EMP_FULL = [(120, 92), (135, 82), (200, 78), (260, 75), (330, 92), (400, 125), (470, 160), (540, 195), (568, 212), (555, 235),
            (535, 270), (525, 292), (522, 345), (505, 355), (440, 352), (370, 340), (300, 318), (240, 285), (205, 240),
            (175, 205), (150, 180), (130, 150), (118, 115)]
EMP_BODY = [(120, 92), (135, 82), (200, 80), (300, 112), (400, 158), (470, 200), (512, 236), (520, 290), (512, 322), (440, 316),
            (360, 300), (300, 286), (240, 264), (205, 240), (175, 205), (150, 180), (130, 150), (118, 115)]
EMP_TAIL = [(525, 292), (560, 288), (612, 295), (615, 330), (600, 362), (545, 365), (522, 345)]
FLM_FULL = [(30, 228), (45, 195), (80, 150), (130, 100), (190, 55), (260, 38), (340, 35), (410, 45), (460, 70), (495, 110),
            (480, 170), (470, 200), (470, 280), (505, 330), (470, 375), (400, 392), (320, 385), (240, 365), (170, 335),
            (110, 300), (65, 268), (40, 248)]
FLM_BODY = [(30, 228), (45, 195), (80, 150), (130, 105), (190, 80), (260, 72), (340, 78), (405, 100), (445, 140), (462, 200),
            (462, 280), (440, 312), (400, 330), (320, 340), (240, 332), (170, 314), (110, 292), (65, 268), (40, 248)]
FLM_TAIL = [(470, 200), (530, 180), (600, 168), (625, 205), (634, 250), (622, 298), (600, 330), (520, 320), (470, 280)]
CPR_FULL = [(105, 272), (150, 262), (178, 245), (205, 190), (245, 130), (295, 90), (350, 66), (410, 52), (460, 48), (490, 62),
            (505, 110), (507, 250), (505, 330), (495, 375), (470, 400), (420, 398), (360, 385), (300, 365), (250, 340),
            (205, 312), (170, 292), (140, 284), (108, 280)]
CPR_BODY = [(105, 272), (150, 262), (178, 245), (205, 195), (250, 140), (300, 106), (360, 90), (410, 92), (445, 112), (455, 160),
            (455, 300), (440, 330), (400, 342), (340, 340), (280, 330), (230, 316), (190, 300), (150, 286), (108, 280)]
CPR_TAIL = [(505, 235), (560, 225), (575, 280), (565, 335), (505, 330)]
LNG_FULL = [(135, 100), (200, 93), (300, 92), (360, 96), (420, 130), (480, 175), (552, 210), (552, 222), (470, 240),
            (400, 265), (330, 285), (250, 290), (180, 288), (140, 282), (132, 240), (132, 150)]
LNG_BODY = [(178, 120), (300, 110), (360, 108), (420, 135), (480, 178), (552, 210), (552, 222), (470, 240), (400, 262),
            (330, 272), (250, 272), (190, 266), (175, 250), (172, 140)]
LNG_TAIL = [(132, 160), (92, 150), (85, 205), (95, 250), (132, 240)]
IDL_FULL = [(100, 54), (90, 50), (84, 44), (78, 32), (72, 18), (66, 6), (56, 14), (44, 26), (30, 36), (20, 42), (18, 46),
            (18, 56), (28, 66), (40, 76), (50, 90), (56, 98), (64, 86), (74, 72), (84, 64), (92, 60)]
IDL_BODY = [(100, 52), (93, 46), (84, 38), (72, 30), (56, 28), (36, 34), (20, 42), (18, 46), (18, 56), (26, 62), (40, 70),
            (56, 74), (72, 70), (84, 64), (94, 58)]
IDL_TAIL = [(18, 44), (4, 38), (2, 50), (4, 62), (18, 56)]

# ================================================================================================ the game's pipeline (as ce1)
# Khoi 27 Nov: 'anim is wrong, style not consistent with the game'.  v4 goes back to the house pipeline every approved sprite uses:
# Creature + Vol shading + finish, fins as finpoly fin dicts coloured by fx (pal.fins_v2), the pf light rim, paired() pelvics /
# pectorals, cr.render(); and the house animation: the tail sheared by BEND (A-B-A-C), dorsal / anal fluttering by FL at their rear,
# pelvics by FL.  Only the SHAPES come from the photos (trace.py): the body outline and the dorsal / anal outlines, measured.

def traced_edge(cr, Z, up, f, amp=1):
    """a dorsal (up) / anal fin with the traced outline Z, animated the house way (fp.edge's flut): the rear part of the free edge
    grows / shrinks by FL[f] toward the tail, the front stays put"""
    Z = set(Z)
    if not Z: return dict(px={}, col=(0, 0, 0))
    xs = sorted({x for x, y in Z}); xa, xb = xs[0], xs[-1]
    px = {p: 1.0 for p in Z if p not in cr.body}
    fl = FL[f] * amp
    if fl:
        d = -1 if up else 1
        for x in xs:
            t = (x - xa) / max(1, xb - xa)
            if t > 0.45: continue
            col = [y for (xx, y) in Z if xx == x]
            yo = min(col) if up else max(col)
            if fl > 0: px[(x, yo + d)] = 1.0
            elif len(col) > 1: px.pop((x, yo), None)
    return dict(px=px, col=(0, 0, 0))


def traced_tail(cr, T, kind, f, k=1.0):
    S = T.tail
    xs = [x for x, y in S]; ys = [y for x, y in S]
    L = max(2, cr.x0 + 1 - min(xs)); spread = (max(ys) - min(ys)) / 2.0
    return fp.tail(cr, L, spread, kind, bend=BEND[f] * k)


def fin_paint(im, cr, pts, col):
    """recolour fin pixels already drawn (keeps their alpha): colour bands / spots on a membrane"""
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and px[x, y][3] and (x, y) not in cr.body: px[x, y] = A(col, px[x, y][3])


def fin_px(im, cr):
    W, H = im.size
    return {(x, y) for x in range(W) for y in range(H) if im.getpixel((x, y))[3] and (x, y) not in cr.body}


def shaded(cr, mat, top=(-1,), belly=(-2, -1)):
    V = Vol(cr, top=top, belly=belly, frac=0.44)
    V.fill(mat)
    return V


def regions_mat(base, regions):
    def mat(x, y, u, v):
        m = base
        for S, c in regions:
            if (x, y) in S: m = c
        return m
    return mat


def zones(T, cr):
    d, a = T.zone_fins(cr, 0, amp=0)
    return set(d['px']), set(a['px'])


# ================================================================================================ v5: one mass, fins only move
# Khoi 27 Nov (ce3): fins that carry the body's pattern or colour, or a body in one piece, need no outline between body and fin;
# the animation moves the fins only, never the body.  solidfin.Solid: the traced full silhouette (body + soft dorsal + anal) is
# one mass, shaded and patterned in one go (bands run on into the fins as in the photos), outlined only round the outside, the fin
# margin the light translucent house rim (or the species' coloured margin); built once at rest, Solid.flutter moves only the fin
# edges; the traced tail with no seam line; pectoral.flap_pectoral rows (these fish cruise on their pectorals).

def solid_mat(S, base, regions, fin_regions=()):
    def mat(x, y, u, v):
        m = base
        for R, c in regions:
            if (x, y) in R: m = c
        for R, c in fin_regions:
            if (x, y) in S.fins and (x, y) in R: m = c
        return m
    return mat


def solid_vol(S, mat, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), rays=True, ray_kw=None, scales=True):
    from solidfin import house_vol
    return house_vol(S, mat, top=top, belly=belly, rays=rays, ray_kw=ray_kw, scales=scales)


def rear_of(Z, k=0.5):
    xs = [x for x, y in Z]
    return (min(xs) + k * (max(xs) - min(xs))) if xs else -1


# ------------------------------------------------------------------------------------------------ emperor angelfish 42x30 (adult)
# photos emperor3 / _16 / _18 + species account: the flank BLUE with thin YELLOW stripes running on into the soft dorsal; the face
# pale blue, a dark navy MASK through the eye edged bright blue; a yellow-green nape; a BLACKISH band over the pectoral edged bright
# blue in front, thin yellow behind; the anal DARK BLUE with light blue lines; a YELLOW tail; the dark pectoral rowing.
def emperor_angelfish(f):
    T = Trace(42, 30, EMP_FULL, EMP_TAIL, EMP_BODY, flip=True, axis=((130, 120), (525, 318)))
    S = Solid(T); cr = S.cr
    face = T.region([(115, 90), (172, 80), (182, 130), (168, 200), (150, 182), (118, 118)])
    mask = T.region([(170, 74), (216, 72), (210, 140), (190, 210), (160, 200), (178, 130)])
    mask_ed = T.region([(160, 74), (172, 74), (166, 204), (154, 200)])
    nape = T.region([(216, 72), (276, 70), (278, 122), (212, 124)])
    patch = T.region([(212, 124), (272, 124), (280, 255), (232, 262), (204, 240), (206, 150)])
    blue_ed = T.region([(200, 124), (214, 122), (210, 245), (196, 240)])
    yel_ed = T.region([(272, 124), (282, 124), (288, 255), (278, 258)])
    xs = T.ipt(290, 0)[0]
    flank = {p for p in (T.body | S.D) if p[0] < xs}
    V = solid_vol(S, solid_mat(S, (40, 52, 268), [(nape, (72, 56, 110)), (face, (82, 16, 236)), (mask, (16, 14, 272)),
                                                  (mask_ed, (58, 54, 255)), (patch, (14, 10, 272)), (blue_ed, (58, 54, 255)),
                                                  (yel_ed, (82, 66, 95))], fin_regions=[(S.An, (22, 40, 272))]), rays=False)
    V.mark(stripes(cr, flank, period=3, width=1, slope=0.18), fixed=C(82, 70, 92))
    V.mark([p for p in S.An if p[1] % 2 == 0], fixed=C(50, 46, 258))
    V.apply(); finish(cr)
    ex, ey = T.ipt(193, 120); cr.eye = (ex, ey, C(58, 50, 255))
    fins = [S.tail(f, 0.7), fp.blade(cr, 0.62, 6, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(80, 72, 94), tip=C(84, 60, 98), alpha=(240, 226), rays='lines', ray_axis='row'),
       dict(col=C(80, 66, 92), tip=C(86, 54, 95), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(240, 222), 5, 3, C(18, 16, 272), f, tip=C(80, 66, 92), tip_from=0.8, a_in=0.85)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.62))
    S.soften(im, margin=lambda x, y: C(70, 28, 240) if (x, y) in S.D else C(50, 50, 258))
    S.flutter(im, f)
    return im


# ------------------------------------------------------------------------------------------------ flame angelfish 30x20
# photos flame2 / _13 / _14 / _18: an oval dwarf angel, RED-ORANGE (more orange toward the head), four or five black BARS; the soft
# dorsal and anal one mass with the body, their rear with alternating PURPLE-BLUE and black bands and a blue edge; a rounded orange
# tail, clear at the edge; orange pelvics; a clear orange pectoral rowing.
def flame_angelfish(f):
    T = Trace(30, 20, FLM_FULL, FLM_TAIL, FLM_BODY, flip=True)
    S = Solid(T); cr = S.cr
    bars = set()
    for (x0, w, y0, y1) in ((180, 14, 140, 280), (228, 14, 112, 300), (276, 14, 108, 304), (322, 13, 112, 300), (368, 12, 125, 285)):
        bars |= T.region([(x0, y0), (x0 + w, y0 - 4), (x0 + w + 2, y1), (x0 + 2, y1 + 4)])
    head = T.region([(20, 150), (160, 100), (165, 330), (20, 300)])
    xr = cr.x0 + 6
    rear = {p for p in S.fins if p[0] <= xr}
    V = solid_vol(S, solid_mat(S, (52, 76, 38), [(head, (60, 72, 50)), (bars & T.body, (14, 14, 30))]))
    V.mark([p for p in rear if p[0] % 2 == 0], fixed=C(44, 62, 292))
    V.mark([p for p in rear if p[0] % 2 == 1], fixed=C(12, 12, 290))
    V.apply(); finish(cr)
    ex, ey = T.ipt(75, 205); ex -= 2; cr.eye = (ex, ey, C(46, 40, 40))                 # Khoi: set in from the edge
    fins = [S.tail(f, 0.7), fp.blade(cr, 0.64, 5, width=2, angle=36, flut=FL[f])]
    fx(fins, dict(col=C(58, 68, 46), tip=C(66, 50, 52), tip_from=0.6, alpha=(235, 205), rays='lines', ray_axis='row'),
       dict(col=C(56, 74, 42), tip=C(62, 66, 48), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(118, 250), 4, 3, C(66, 58, 52), f, a_in=0.7)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.64))
    S.soften(im, margin=lambda x, y: C(46, 64, 292) if x <= xr else None)
    S.flutter(im, f)
    return im


# ------------------------------------------------------------------------------------------------ copperband butterflyfish 36x28
# photos copper3 / _11 / _12 / _13: a tall thin disc on a LONG tube snout; SILVERY WHITE; copper-orange bands edged dark - through
# the eye, two on the flank, a broad one over the rear body running on into the soft dorsal and anal (one mass), where the black
# EYESPOT ringed white sits on the dorsal; a dark bar on the tail base; the soft fins' rear edged black; a clear truncate tail.
def copperband_butterflyfish(f):
    T = Trace(36, 28, CPR_FULL, CPR_TAIL, CPR_BODY, flip=True)
    S = Solid(T); cr = S.cr
    B = {}
    for k, (x0, x1) in enumerate(((182, 200), (238, 256), (306, 326), (392, 440))):
        B[k] = T.region([(x0, 20), (x1, 20), (x1 + 8, 430), (x0 + 8, 430)])
    tailbar = T.region([(470, 20), (500, 20), (508, 430), (478, 430)])
    regions = [(B[k], (68, 62, 64)) for k in B] + [(tailbar, (16, 8, 270))]
    edges = set()
    for k in B: edges |= {(x - 1, y) for (x, y) in B[k] if (x - 1, y) not in B[k]}
    V = solid_vol(S, solid_mat(S, (92, 4, 238), [(edges, (40, 40, 50))] + regions))
    dp = [p for p in S.D if p in B[3]]                                                               # the eyespot, on the dorsal over the broad band
    if dp:
        sx = (min(x for x, y in dp) + max(x for x, y in dp)) // 2
        col = [y for (x, y) in dp if x == sx]; sy = (min(col) + max(col)) // 2
        V.mark([(sx - 1, sy - 1), (sx, sy - 1), (sx - 1, sy), (sx + 1, sy), (sx - 1, sy + 1), (sx, sy + 1)], fixed=C(94, 4, 240))
        V.mark([(sx, sy)], fixed=C(10, 6, 270))
    V.apply(); finish(cr)
    ex, ey = T.ipt(190, 250); ex -= 2; ey += 1; cr.eye = (ex, ey, C(60, 62, 62))     # Khoi: set in from the edge
    fins = [S.tail(f, 0.6), fp.blade(cr, 0.62, 5, width=2, angle=38, flut=FL[f])]
    fx(fins, dict(col=C(88, 4, 240), tip=C(80, 6, 240), alpha=(205, 185), rays='lines', ray_axis='row'),
       dict(col=C(80, 50, 85), tip=C(88, 30, 90), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(222, 300), 4, 3, C(90, 8, 240), f, a_in=0.6)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.62))
    # Khoi: 'looks like two eyes' - the only near-black spot on the head is the eye
    px = im.load(); ol = px[ex + 1, ey - 5] if im.getpixel((ex + 1, ey - 5))[3] else (120, 70, 40, 255)
    for x in range(ex - 3, min(im.width, ex + 6)):
        for y in range(ey - 4, ey + 5):
            c = px[x, y]
            if c[3] and (x, y) != (ex, ey) and sum(c[:3]) < 150 and (x, y) not in cr.extra: px[x, y] = ol
    S.soften(im)                                                                                       # the dark tail-base bar already closes the rear
    S.flutter(im, f)
    return im


# ------------------------------------------------------------------------------------------------ longnose butterflyfish 36x26
# photos longnose3 / _11 / _12 / _13: a squarish YELLOW body, the soft dorsal and anal one mass with it, squared off behind with a thin
# dark blue rear edge; the head a triangle - BLACK above the snout-eye line, WHITE below - running into a VERY LONG snout; a BLACK SPOT
# on the rear anal; a clear truncate tail; yellow pelvics; a clear pectoral rowing.
def longnose_butterflyfish(f):
    T = Trace(36, 26, LNG_FULL, LNG_TAIL, LNG_BODY, flip=False)
    S = Solid(T); cr = S.cr
    black = T.region([(358, 94), (420, 128), (480, 174), (556, 208), (556, 214), (470, 206), (400, 196), (362, 188)])
    white = T.region([(362, 188), (400, 196), (470, 206), (556, 214), (556, 226), (470, 242), (400, 266), (364, 274)])
    V = solid_vol(S, solid_mat(S, (84, 80, 96), [(black, (14, 8, 272)), (white, (92, 4, 240))]))
    ax, ay = T.ipt(150, 262)
    V.mark([(ax, ay), (ax + 1, ay), (ax, ay - 1), (ax + 1, ay - 1)], fixed=C(10, 6, 270))
    V.apply(); finish(cr)
    ex, ey = T.ipt(433, 198); cr.eye = (ex, ey, C(40, 20, 80))
    fins = [S.tail(f, 0.6), fp.blade(cr, 0.7, 5, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(88, 6, 240), tip=C(80, 8, 240), alpha=(205, 185), rays='lines', ray_axis='row'),
       dict(col=C(84, 78, 95), tip=C(90, 60, 98), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(398, 236), 4, 3, C(90, 40, 98), f, a_in=0.6)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    xr = rear_of(S.fins, 0.3)
    S.soften(im, margin=lambda x, y: C(30, 34, 268) if x <= xr else None)
    S.flutter(im, f)
    return im


# ------------------------------------------------------------------------------------------------ moorish idol 34x34
# photos idol1 / _31 / _35 / _38 / _44 + species account: a compressed DISC on a tube snout with a YELLOW SADDLE; white face; a broad
# BLACK band through the eye running on into the dorsal and anal (one mass) and the black pelvics; white; a YELLOW patch toward the
# rear; a second BLACK band at the rear; the front dorsal spines drawn into a long WHITE WHIP; a black forked tail edged white.
def moorish_idol(f):
    T = Trace(34, 34, IDL_FULL, IDL_TAIL, IDL_BODY, flip=False, box=(1, 3, 1, 1))
    S = Solid(T); cr = S.cr
    blk1 = T.region([(60, 0), (78, 0), (78, 100), (60, 100)])
    yel = T.region([(30, 0), (46, 0), (46, 100), (30, 100)])
    blk2 = T.region([(16, 0), (28, 0), (28, 100), (16, 100)])
    snt = T.region([(88, 36), (100, 36), (100, 46), (88, 46)])
    V = solid_vol(S, solid_mat(S, (92, 4, 95), [(yel, (84, 70, 95)), (blk1, (14, 6, 272)), (blk2, (14, 6, 272)), (snt, (80, 68, 90))]))
    V.apply(); finish(cr)
    ex, ey = T.ipt(80, 42); ex -= 2; ey += 1; cr.eye = (ex, ey, C(40, 10, 80))       # Khoi: set in from the edge
    fins = [S.tail(f, 0.8), fp.blade(cr, 0.6, 5, width=2, angle=34, flut=FL[f])]
    fx(fins, dict(col=C(16, 6, 272), tip=C(20, 6, 272), alpha=(240, 225), rim=C(94, 4, 95), rays='lines', ray_axis='row'),
       dict(col=C(16, 6, 272), tip=C(22, 6, 272), rays='none', alpha=(240, 225)))
    flap_pectoral(cr, T.ipt(78, 55), 4, 3, C(90, 6, 95), f, a_in=0.35, lead_dl=6)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.6))
    S.soften(im)
    S.flutter(im, f)
    sy = min(y for (x, y) in T.full); sx = max(x for (x, y) in T.full if y == sy)                   # the whip, swaying with FL
    pts = []
    for k in range(18):
        t = k / 17.0
        pts.append((sx - int(round(t * 17 + t * t * FL[f] * 1.5)), sy - int(round(3 * math.sin(math.pi * min(1, t * 1.6) / 2))) + int(round(8 * t * t))))
    paint(im, [p for p in pts if p[1] >= 0], C(94, 4, 95), only_empty=True)
    return im


SPECIES = {
    'ce_emperor_angelfish_swim_42x30_4f.png': (emperor_angelfish, 42, 30, 1),
    'ce_flame_angelfish_swim_30x20_4f.png': (flame_angelfish, 30, 20, 1),
    'ce_copperband_butterflyfish_swim_36x28_4f.png': (copperband_butterflyfish, 36, 28, 1),
    'ce_longnose_butterflyfish_swim_36x26_4f.png': (longnose_butterflyfish, 36, 26, 1),
    'ce_moorish_idol_swim_34x34_4f.png': (moorish_idol, 34, 34, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
