"""Remake v3, coral reef batch 4 (odd shapes): Picasso triggerfish, clown triggerfish, yellow boxfish, porcupinefish, trumpetfish,
yellow seahorse, ribbon eel.  The coral reef rules (ce2 v5 / ce3, Khoi 27 Nov): shapes traced on photos (trace.py); body and fins ONE
MASS (solidfin.Solid) where the fins carry the body's colour, no seam line; the body never moves, the FINS do; reef fish row on their
PECTORALS (pectoral.flap_pectoral).  Each swims its own way:
  * triggerfish (balistiform) and the boxfish (ostraciiform) are driven by waves along the soft dorsal and anal - Solid.flutter(wave=)
    runs a wave along the whole fin edge - the tail almost still (BEND x0.3);
  * the porcupinefish sculls with its big pectorals, dorsal and anal far back; the tail a little;
  * the trumpetfish is a straight stick, the small dorsal / anal far back stir, the small tail beats;
  * the seahorse stands upright, only its little dorsal fin flickers (and the pectoral behind the head);
  * the ribbon eel on serpent.py (a static body - eels never wave - with the yellow dorsal fold rippling); its mouth CLOSED (rule G),
    the nostril flares at the snout tip.
Photos: Wikimedia Commons (27 Nov 2026), refs in Claude outputs/pipeline_study/refs_ce4 (grids _g_*.jpg).
usage: python remake_v3_ce4.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import darken_lab, mix
from trace import Trace, level_axis
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs2 import fx
from remake_v3_sp1 import paint
from pectoral import flap_pectoral
from solidfin import Solid, RIP
from serpent import Serpent

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


def solid_mat(S, base, regions, fin=None, fin_regions=()):
    def mat(x, y, u, v):
        m = base
        for R, c in regions:
            if (x, y) in R: m = c
        if fin is not None and (x, y) in S.fins: m = fin
        for R, c in fin_regions:
            if (x, y) in S.fins and (x, y) in R: m = c
        return m
    return mat


def solid_vol(S, mat, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), rays=True, ray_kw=None, scales=True):
    from solidfin import house_vol
    return house_vol(S, mat, top=top, belly=belly, rays=rays, ray_kw=ray_kw, scales=scales)


def clear_eye(im, x, y, ring, big=False):
    """an eye that reads (Khoi 27 Nov: the porcupinefish / seahorse / ribbon eel eyes were not clear - then: 'the ring makes the eye a
    bit big'): a black pupil (2x2 when big) with a white catchlight, and a pale ring only on the back and lower sides (the house eye:
    pupil + catchlight + three ring pixels), so the eye stands out without growing"""
    px = im.load(); W, H = im.size
    if big:
        pup = [(x, y), (x - 1, y), (x, y + 1), (x - 1, y + 1)]; hl = (x, y)
        ringp = [(x - 2, y), (x - 2, y + 1), (x - 1, y + 2), (x, y + 2)]
    else:
        pup = [(x, y)]; hl = (x, y - 1)
        ringp = [(x - 1, y), (x, y + 1), (x - 1, y + 1)]
    def put(q, c):
        if 0 <= q[0] < W and 0 <= q[1] < H and px[q][3]: px[q] = A(c)
    for q in ringp: put(q, ring)
    for q in pup: put(q, C(8, 4, 60))
    put(hl, C(97, 2, 100))


def dots(T, pts, r=0):
    """photo points -> sprite pixels (r=1: a plus)"""
    out = set()
    for (x, y) in pts:
        a, b = T.ipt(x, y); out.add((a, b))
        if r: out |= {(a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)}
    return out


def line_px(T, p0, p1):
    (x0, y0), (x1, y1) = T.pt(*p0), T.pt(*p1)
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    return {(int(round(x0 + (x1 - x0) * k / max(1, n - 1))), int(round(y0 + (y1 - y0) * k / max(1, n - 1)))) for k in range(n)}


# ------------------------------------------------------------------------------------------------ Picasso triggerfish 38x24
# picasso_02 (+ _03 / _12): a lozenge-shaped trigger, a long pointed BEIGE face with BLUE lips and a YELLOW stripe from the mouth back
# along the jaw; blue lines from the eye down to the pectoral; a pale grey-violet back, a BLACK flank patch crossed by WHITE and blue
# diagonal stripes and one rusty stripe up to the back; a WHITE belly; an olive rear patch with rows of black dots before the tail; the
# soft dorsal and anal clear grey, waving; a clear rounded tail.
PI_FULL = [(95, 400), (120, 370), (200, 310), (260, 250), (330, 210), (420, 190), (470, 185), (545, 190), (570, 140), (600, 118),
           (650, 160), (720, 200), (760, 240), (775, 265), (780, 280), (780, 330), (760, 360), (720, 420), (680, 470), (640, 495),
           (600, 500), (560, 510), (530, 535), (480, 545), (400, 530), (300, 505), (200, 470), (140, 440), (105, 425)]
PI_BODY = [(95, 400), (120, 370), (200, 310), (260, 250), (330, 210), (420, 190), (470, 186), (540, 196), (620, 222), (700, 256),
           (778, 278), (780, 330), (700, 368), (620, 410), (580, 450), (540, 500), (480, 540), (400, 530), (300, 505), (200, 470),
           (140, 440), (105, 425)]
PI_TAIL = [(780, 275), (800, 250), (830, 150), (870, 170), (900, 260), (895, 330), (880, 400), (850, 440), (820, 400), (800, 360),
           (780, 335)]


def picasso_triggerfish(f):
    T = Trace(38, 24, PI_FULL, PI_TAIL, PI_BODY, flip=True, axis=level_axis(PI_BODY))
    S = Solid(T); cr = S.cr
    face = T.region([(95, 400), (200, 310), (280, 240), (300, 270), (345, 330), (372, 445), (300, 462), (200, 442), (110, 425)])
    yel = T.region([(110, 372), (135, 380), (250, 425), (410, 462), (405, 488), (250, 458), (150, 432), (112, 418)])
    lips = T.region([(92, 385), (130, 380), (150, 400), (130, 420), (95, 415)])
    dark = T.region([(360, 300), (450, 268), (560, 250), (630, 290), (650, 330), (600, 420), (560, 452), (440, 412), (372, 382)])
    rust = T.region([(440, 292), (468, 205), (505, 202), (482, 292)])
    belly = T.region([(372, 405), (560, 450), (545, 535), (400, 540), (320, 508), (362, 458)])
    olive = T.region([(585, 238), (780, 268), (782, 338), (650, 345), (600, 300)])
    stripes = line_px(T, (470, 372), (625, 440)) | line_px(T, (505, 358), (640, 405)) | line_px(T, (545, 345), (650, 370))
    blue = line_px(T, (300, 285), (362, 440))
    V = solid_vol(S, solid_mat(S, (74, 6, 290), [(olive, (66, 26, 100)), (dark, (16, 8, 290)), (rust, (46, 40, 55)),
                                                 (belly, (94, 3, 250)), (face, (84, 12, 85)), (yel, (78, 70, 78)), (lips, (66, 34, 240))],
                                fin=(76, 6, 240)))
    V.mark(stripes & T.body, fixed=C(94, 4, 240)); V.mark(blue & T.body, fixed=C(66, 34, 235))
    V.mark(dots(T, [(690, 305), (720, 300), (750, 302), (705, 322), (740, 322), (775, 315)]) & T.body, fixed=C(16, 8, 280))
    V.apply(); finish(cr)
    ex, ey = T.ipt(305, 270); cr.eye = (ex, ey, C(80, 60, 90))
    fins = [S.tail(f, 0.3), fp.blade(cr, 0.6, 3, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(76, 6, 240), tip=C(82, 4, 240), alpha=(220, 196), rays='lines', ray_axis='row'),
       dict(col=C(80, 6, 240), tip=C(86, 4, 240), rays='none', alpha=(225, 205)))
    flap_pectoral(cr, T.ipt(372, 360), 3, 3, C(84, 8, 240), f, a_in=0.6)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    S.soften(im)
    S.flutter(im, f, wave=0.7)
    return im


# ------------------------------------------------------------------------------------------------ clown triggerfish 40x26
# clown_01 (+ _04 / _10 / _11): a BLACK trigger; big WHITE round spots over the lower half; a YELLOW saddle with black leopard spots
# on the back; a yellow ring round the mouth and a pale bar in front of the eye; a yellow patch on the tail base; the soft dorsal and
# anal grey-clear, waving; the tail black with a grey-blue crescent and a white edge.
CL_FULL = [(130, 330), (160, 300), (220, 250), (280, 220), (330, 195), (370, 185), (480, 180), (540, 190), (560, 160), (600, 140),
           (650, 160), (690, 200), (710, 250), (720, 280), (720, 330), (700, 360), (690, 400), (670, 440), (640, 450), (600, 430),
           (560, 450), (500, 465), (420, 470), (330, 450), (250, 420), (190, 400), (150, 370), (135, 350)]
CL_BODY = [(130, 330), (160, 300), (220, 250), (280, 220), (330, 198), (380, 188), (480, 185), (560, 198), (640, 232), (700, 270),
           (720, 285), (720, 330), (680, 372), (620, 410), (560, 445), (500, 465), (420, 470), (330, 450), (250, 420), (190, 400),
           (150, 370), (135, 350)]
CL_TAIL = [(720, 280), (760, 240), (790, 210), (820, 230), (830, 300), (820, 380), (780, 400), (740, 350), (720, 330)]


def clown_triggerfish(f):
    T = Trace(40, 26, CL_FULL, CL_TAIL, CL_BODY, flip=True, axis=level_axis(CL_BODY))
    S = Solid(T); cr = S.cr
    saddle = T.region([(300, 200), (530, 190), (535, 270), (300, 282)])
    mouth = T.region([(125, 300), (175, 300), (178, 372), (128, 368)])
    bar = T.region([(200, 262), (272, 280), (268, 305), (198, 288)])
    ped = T.region([(670, 275), (722, 280), (722, 335), (672, 330)])
    spots = dots(T, [(320, 370), (385, 355), (470, 365), (570, 365), (640, 340), (210, 410), (255, 395), (290, 420), (345, 410), (425, 425),
                     (510, 415), (590, 392), (320, 452), (460, 458), (390, 450)], r=1)
    leo = dots(T, [(330, 220), (380, 215), (430, 225), (480, 212), (350, 250), (410, 250), (470, 248), (515, 235)])
    V = solid_vol(S, solid_mat(S, (12, 6, 270), [(saddle, (80, 72, 98)), (mouth, (80, 72, 95)), (bar, (88, 20, 210)),
                                                 (ped, (80, 72, 98))], fin=(48, 6, 240)))
    V.mark(spots & T.body, fixed=C(94, 6, 230)); V.mark(leo & saddle, fixed=C(14, 6, 270))
    V.apply(); finish(cr)
    ex, ey = T.ipt(290, 265); cr.eye = (ex, ey, C(30, 10, 270))
    fins = [S.tail(f, 0.3), fp.blade(cr, 0.6, 3, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(14, 6, 270), tip=C(70, 14, 230), tip_from=0.55, alpha=(240, 225), rim=C(94, 4, 240), rays='lines', ray_axis='row'),
       dict(col=C(40, 6, 240), tip=C(50, 6, 240), rays='none', alpha=(225, 205)))
    flap_pectoral(cr, T.ipt(380, 340), 3, 3, C(60, 6, 240), f, a_in=0.6)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    S.soften(im)
    S.flutter(im, f, wave=0.7)
    return im


# ------------------------------------------------------------------------------------------------ yellow boxfish 32x22 (juvenile-adult)
# boxfish_07 (+ _04 / _11): a BOX - a stiff, square-sectioned body with a blunt face; LEMON YELLOW with round BLACK spots; a small
# dorsal and anal far back that scull, and the pectorals; a yellow rounded tail held almost still.
BX_FULL = [(160, 460), (175, 420), (200, 370), (240, 320), (300, 280), (380, 262), (460, 255), (560, 265), (600, 240), (630, 270),
           (680, 310), (730, 330), (750, 345), (750, 400), (705, 440), (705, 470), (690, 520), (660, 510), (640, 490), (560, 535),
           (470, 545), (400, 540), (320, 520), (250, 500), (200, 480), (170, 470)]
BX_BODY = [(160, 460), (175, 420), (200, 370), (240, 320), (300, 280), (380, 262), (460, 255), (560, 265), (620, 290), (680, 312),
           (730, 330), (750, 345), (750, 400), (700, 442), (640, 488), (560, 535), (470, 545), (400, 540), (320, 520), (250, 500),
           (200, 480), (170, 470)]
BX_TAIL = [(745, 345), (800, 365), (870, 390), (890, 450), (880, 490), (830, 470), (770, 420), (745, 400)]


def yellow_boxfish(f):
    T = Trace(32, 22, BX_FULL, BX_TAIL, BX_BODY, flip=True, axis=level_axis(BX_BODY))
    S = Solid(T); cr = S.cr
    V = solid_vol(S, solid_mat(S, (84, 82, 98), []))
    sp = set()
    for (x, y) in T.body:                                                                          # the round black spots
        if (x * 3 + (y // 3) * 2) % 7 == 0 and y % 3 == 1: sp.add((x, y))
    xs0, xs1 = min(x for x, y in T.body), max(x for x, y in T.body)
    sp = {p for p in sp if xs0 + 1 < p[0] < xs1 - 1}
    V.mark(sp, fixed=C(14, 8, 80))
    V.apply(); finish(cr)
    ex, ey = T.ipt(290, 365); cr.eye = (ex, ey, C(90, 60, 100))
    fins = [S.tail(f, 0.3)]
    fx(fins, dict(col=C(84, 76, 100), tip=C(80, 70, 100), alpha=(230, 205), rays='lines', ray_axis='row'))
    flap_pectoral(cr, T.ipt(350, 420), 3, 3, C(90, 50, 100), f, a_in=0.6, angles=(25, 5, 25, 50))
    im = cr.render(paired(cr, fins, f, pelvic=False))
    S.soften(im)
    S.flutter(im, f, wave=1.2)
    return im


# ------------------------------------------------------------------------------------------------ porcupinefish 36x22 (deflated)
# porcupine_10 (+ _01 / _04 / _09): a long-snouted puffer, deflated - the SPINES lie flat back along the body as pale streaks; olive-tan
# with darker saddles and small dark spots, a paler belly; HUGE eyes; big rounded PECTORALS that scull; the dorsal and anal far back
# near the rounded tail.
PO_FULL = [(815, 445), (810, 400), (785, 345), (720, 300), (640, 268), (540, 250), (430, 245), (350, 250), (330, 245), (320, 230),
           (290, 190), (255, 185), (245, 215), (240, 250), (225, 290), (240, 310), (250, 360), (280, 380), (320, 362), (340, 322),
           (420, 360), (500, 420), (600, 465), (700, 485), (760, 480), (800, 465)]
PO_BODY = [(815, 445), (810, 400), (785, 345), (720, 300), (640, 268), (540, 250), (430, 247), (340, 252), (240, 255), (225, 290),
           (340, 318), (420, 362), (500, 420), (600, 465), (700, 485), (760, 480), (800, 465)]
PO_TAIL = [(232, 255), (200, 235), (150, 195), (110, 180), (85, 230), (90, 270), (140, 290), (200, 285), (230, 290)]


def porcupinefish(f):
    T = Trace(36, 22, PO_FULL, PO_TAIL, PO_BODY, flip=False, axis=level_axis(PO_BODY))
    S = Solid(T); cr = S.cr
    belly = T.region([(420, 380), (520, 410), (640, 440), (780, 455), (780, 490), (600, 480), (450, 420)])
    sad = T.region([(560, 250), (620, 260), (640, 330), (570, 320)]) | T.region([(420, 245), (470, 245), (480, 310), (420, 305)])
    V = solid_vol(S, solid_mat(S, (62, 30, 85), [(belly, (80, 16, 85)), (sad, (46, 28, 70))], fin=(70, 22, 85)))
    spn = set()                                                                                     # the flat spines: short pale streaks
    for (x, y) in T.body:
        if (x + 2 * y) % 5 == 0 and (x // 2 + y) % 2 == 0: spn.add((x, y))
    V.mark(spn, dk=2)
    V.mark({p for p in T.body if (p[0] * 7 + p[1] * 3) % 11 == 0}, dk=-2)
    V.apply(); finish(cr)
    ex, ey = T.ipt(720, 425)
    fins = [S.tail(f, 0.6)]
    fx(fins, dict(col=C(70, 24, 85), tip=C(76, 18, 85), alpha=(225, 200), rays='lines', ray_axis='row'))
    flap_pectoral(cr, T.ipt(560, 405), 5, 4, C(74, 26, 85), f, a_in=0.7, root_w=2.4)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    clear_eye(im, ex, ey, C(82, 50, 88))                                                           # the big eye (Khoi: not too big)
    S.soften(im)
    S.flutter(im, f, rear=0.6)
    return im


# ------------------------------------------------------------------------------------------------ trumpetfish 64x12 (yellow phase)
# trumpet_07 (+ _02 / _06): a long straight STICK with a tube snout; the yellow phase all YELLOW (olive above); a small black spot at
# the chin and two on the tail; the small dorsal and anal far back, a small rounded tail; a chin barbel (left out at this size).
TR_FULL = [(150, 248), (250, 260), (300, 263), (400, 280), (500, 298), (600, 316), (700, 338), (720, 333), (735, 322), (752, 338),
           (780, 356), (800, 370), (800, 386), (770, 396), (760, 412), (740, 406), (720, 388), (600, 362), (500, 342), (400, 320),
           (300, 302), (250, 292), (160, 264)]
TR_BODY = [(150, 248), (250, 260), (300, 263), (400, 280), (500, 298), (600, 316), (700, 340), (760, 358), (800, 372), (800, 386),
           (760, 386), (720, 378), (600, 360), (500, 340), (400, 318), (300, 300), (250, 290), (160, 264)]
TR_TAIL = [(800, 368), (850, 376), (900, 386), (905, 398), (860, 404), (800, 390)]


def trumpetfish(f):
    T = Trace(64, 12, TR_FULL, TR_TAIL, TR_BODY, flip=True, axis=level_axis(TR_BODY), cover=0.36)
    S = Solid(T); cr = S.cr
    V = solid_vol(S, solid_mat(S, (80, 60, 92), []))                                    # Khoi 27 Nov: house volume, not a flat stick
    V.mark([(x, y) for (x, y) in T.body if (x + y) % 6 == 0 and (x * 3 + y) % 4], dk=-2)          # faint dark freckles
    V.mark(dots(T, [(175, 262)]) & T.body, fixed=C(14, 8, 80))
    V.apply(); finish(cr)
    ex, ey = T.ipt(312, 280); cr.eye = (ex, ey, C(70, 50, 95))
    fins = [S.tail(f, 0.8)]
    fx(fins, dict(col=C(82, 66, 96), tip=C(78, 60, 96), alpha=(230, 205), rays='lines', ray_axis='row'))
    im = cr.render(paired(cr, fins, f, pelvic=False, pect=False))
    tp = [p for p in fins[0]['px'] if 0 <= p[0] < im.width and 0 <= p[1] < im.height and im.getpixel(p)[3]]
    if tp:                                                                                          # the two black spots on the tail
        cx = sorted(x for x, y in tp)[len(tp) // 2]; ys = [y for x, y in tp if x == cx]
        if ys: paint(im, [(cx, min(ys) + 1)], C(14, 8, 80))
    S.soften(im)
    S.flutter(im, f, rear=1.0)
    return im


# ------------------------------------------------------------------------------------------------ yellow seahorse 20x40
# seahorse_08 (+ _02 / _06 / _10): UPRIGHT, the horse head bent forward on a tube snout, a small coronet; the trunk ringed, the
# prehensile tail tapering down and its tip curled forward; tan-yellow with dark speckles, a browner back, black spots behind the head;
# the small clear DORSAL fin on the back flickers (it is how a seahorse swims), the tiny pectoral behind the head too.
SH_FULL = [(380, 195), (420, 200), (470, 225), (500, 255), (515, 290), (525, 340), (530, 400), (545, 430), (560, 470), (550, 520),
           (522, 560), (530, 620), (540, 700), (535, 800), (520, 900), (500, 1000), (480, 1080), (465, 1110), (440, 1132), (412, 1122),
           (410, 1098), (432, 1092), (448, 1078), (470, 1000), (485, 900), (485, 800), (475, 700), (460, 620), (440, 560), (420, 520),
           (405, 470), (400, 420), (400, 380), (405, 330), (400, 300), (375, 320), (355, 345), (335, 380), (318, 375), (330, 345),
           (345, 300), (345, 265), (355, 240), (370, 205)]
SH_FIN = [(528, 428), (552, 450), (562, 490), (550, 524), (526, 520)]


def yellow_seahorse(f):
    W, H = 20, 40
    T = Trace(W, H, SH_FULL, (), None, flip=False, cover=0.36)
    fin = T.region(SH_FIN) - set()
    body = T.full - fin
    # the HEAD hand-placed (Khoi 27 Nov: 'the seahorse head is not clear' - traced at this size the snout came out a 1-px stub): a
    # coronet, the rounded skull, the eye, and a 2-px TUBE SNOUT reaching forward and a little down
    HEAD = ["....................",
            ".........oo.........",
            "........oooo........",
            ".......oooooo.......",
            "......ooooooo.......",
            "...ooooooooooo......",
            "..oooooooooooo......",
            "..oo....oooooo......"]
    body = {(x, y) for (x, y) in body if y >= len(HEAD) and not (y < 10 and x < 8)} | \
           {(x, y) for y, r in enumerate(HEAD) for x, ch in enumerate(r) if ch == 'o'}
    back = T.region([(470, 225), (520, 300), (540, 520), (520, 560), (500, 540), (490, 300)])
    spots = {p for p in dots(T, [(462, 268), (480, 292), (495, 330), (505, 360)]) if p[1] >= 8}    # the black spots, below the head
    snout = {(x, y) for (x, y) in body if y in (5, 6, 7) and x <= 6}
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    base, backc, belly, sn = C(66, 34, 80), C(48, 34, 60), C(76, 30, 85), C(74, 46, 85)
    rows = {}
    for (x, y) in body: rows.setdefault(y, []).append(x)
    for (x, y) in body:
        l, r = min(rows[y]), max(rows[y]); v = (x - l) / max(1, r - l)
        c = sn if (x, y) in snout else (backc if (x, y) in back else base)
        if v < 0.3 and (x, y) not in snout: c = belly
        if y % 3 == 0 and y > H * 0.45: c = darken_lab(c, -6, 1.0)                                  # the tail rings
        if (x * 5 + y * 3) % 7 == 0 and y >= 8: c = darken_lab(c, 10, 1.0)                          # speckles (not on the head)
        if (x, y) in spots: c = C(14, 8, 60)
        out = any(q not in body for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
        if out: c = darken_lab(c, 18, 1.0)
        px[x, y] = A(c)
    ex, ey = 8, 4
    clear_eye(im, ex, ey, C(86, 30, 88))
    # the dorsal fin: clear, rays, its free edge flickering A-B-A-C (a wave down its edge)
    fr = {}
    for (x, y) in fin: fr.setdefault(y, []).append(x)
    for y, xs in fr.items():
        xe = max(xs) + int(round(math.sin(y * 1.3 + RIP[f])))
        for x in range(min(xs), xe + 1):
            if (x, y) in body or not (0 <= x < W): continue
            c = C(84, 20, 85) if (x + y) % 2 else C(76, 24, 85)
            px[x, y] = A(c, 215 if x < xe else 235)
    # the pectoral behind the head: a 2-px fan that beats
    pyp = 9; pxp = max(x for (x, y) in body if y == pyp)                                              # on the neck, behind the head
    for k, (dx, dy) in enumerate(((1, 0), (2, -1 + (FL[f] > 0)), (2, 0 + (FL[f] < 0)))):
        q = (pxp + dx, pyp + dy)
        if 0 <= q[0] < W and 0 <= q[1] < H: px[q] = A(C(86, 18, 85), 220)
    return im.transpose(Image.FLIP_LEFT_RIGHT)                                                     # Khoi 27 Nov: it swam backwards - face right like every sprite


# ------------------------------------------------------------------------------------------------ ribbon eel 64x16 (blue male)
# ribbon_04 (+ _02 / _06 / _08): a very long, thin, compressed eel; the male ELECTRIC BLUE with a YELLOW head and snout and a long YELLOW
# dorsal fin edged white along the whole back; the snout tipped by leaf-like NOSTRIL FLARES; a small eye ringed yellow; the mouth
# drawn closed (rule G).  On serpent.py: the body a static gentle curve, the dorsal fold rippling A-B-A-C.
def ribbon_eel(f):
    W, H = 64, 16
    s = Serpent(W, H, base=(40, 48, 285), lit_dl=12, ol_dl=14)                      # Khoi 27 Nov: house chroma

    def centre(x): return 9.5 - 2.2 * math.sin((x - 2) / 60.0 * math.pi) + (0.0 if x < 52 else -(x - 52) * 0.25)

    def depth(x):
        if x < 8: return 1.0 + (x - 1) * 0.35
        if x > 56: return 3.4 - (x - 56) * 0.25
        return 3.4

    s.body(range(1, 62), centre, depth)
    s.shade()
    for x in range(51, 62):                                                                          # the yellow head
        t, b = s.cols[x]
        for y in range(t, b + 1): s.mark([(x, y)], C(82, 58, 96) if (x + y) % 3 else C(76, 56, 94))
    for x in range(51, 62):
        t, b = s.cols[x]; s.mark([(x, t)], C(70, 60, 100)); s.mark([(x, b)], C(66, 60, 98))
    s.fold(2, 52, up=True, h=lambda t: 1.6, f=f, waves=3.0, col=C(82, 58, 96), ray=C(76, 54, 94), amp=0.7, alpha=(222, 200))   # the yellow dorsal
    xe = 58; t, b = s.cols[xe]
    xt = max(s.cols); tt, bb = s.cols[xt]
    s.over_put(xt + 1, tt - 1 - (1 if FL[f] > 0 else 0), C(86, 70, 100), 230)                       # the nostril flare
    s.over_put(xt + 1, tt, C(80, 70, 100), 230)
    im = s.render()
    clear_eye(im, xe, (t + b) // 2, C(92, 40, 100))                                                  # eye ringed pale yellow
    return im


SPECIES = {
    'ce_picasso_triggerfish_swim_38x24_4f.png': (picasso_triggerfish, 38, 24, 1),
    'ce_clown_triggerfish_swim_40x26_4f.png': (clown_triggerfish, 40, 26, 1),
    'ce_yellow_boxfish_swim_32x22_4f.png': (yellow_boxfish, 32, 22, 1),
    'ce_porcupinefish_swim_36x22_4f.png': (porcupinefish, 36, 22, 1),
    'ce_trumpetfish_swim_64x12_4f.png': (trumpetfish, 64, 12, 1),
    'ce_yellow_seahorse_swim_20x40_4f.png': (yellow_seahorse, 20, 40, 1),
    'ce_ribbon_eel_swim_64x16_4f.png': (ribbon_eel, 64, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
