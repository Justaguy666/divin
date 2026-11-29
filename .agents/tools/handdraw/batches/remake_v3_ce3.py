"""Remake v3, coral reef batch 3 (surgeons and kin): blue tang, yellow tang, orangespine unicornfish, foxface rabbitfish, longfin
batfish.  The house pipeline and animation (as ce2 v4, approved 27 Nov); the shapes measured on photos (trace.py).
v2 (Khoi 27 Nov, 'watch videos of these species'): frame sheets from Commons videos (refs_ce3/video) show these fish cruise on
their PECTORALS - pectoral.flap_pectoral rows the clear fan A-B-A-C; the tail flexes less (BEND x0.7; the unicornfish x1).
v4 (Khoi 27 Nov: 'the animation only needs the fins to move, not the body'): the body mass is built once at rest, Solid.flutter
moves fin pixels only.
v3 (Khoi 27 Nov: 'the fin shapes / colouring are not right; fins that carry the body pattern or colour, or a body in one piece as in
many reef fish, need no outline between body and fin - in the photos they are one'): solidfin.Solid - the traced FULL silhouette
(body + dorsal + anal) is one mass, shaded and patterned in one go, outlined only round the outside; the fins are told by fine rays,
their own colour where the species has one, the light translucent margin and their motion; the TAIL is the traced tail (its true
shape) with no seam line.
Photos: Wikimedia Commons (27 Nov 2026), refs in Claude outputs/pipeline_study/refs_ce3 (grids _g_*.jpg, video frames video/_d_*.jpg).
No mouths (rule G).
usage: python remake_v3_ce3.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from trace import Trace, level_axis
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs2 import fx
from remake_v3_sp1 import paint
from pectoral import flap_pectoral
from solidfin import Solid

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def mat_of(base, regions, fin=None, fin_regions=()):
    """material: base, then regions in order; on the fins (Solid zones) the fin colour and fin regions when the species has them"""
    def build(S):
        def mat(x, y, u, v):
            m = base
            for R, c in regions:
                if (x, y) in R: m = c
            if fin is not None and (x, y) in S.fins: m = fin
            for R, c in fin_regions:
                if (x, y) in S.fins and (x, y) in R: m = c
            return m
        return mat
    return build


def solid_body(S, build, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), rays=True, ray_kw=None, scales=True):
    from solidfin import house_vol
    return house_vol(S, build(S), top=top, belly=belly, rays=rays, ray_kw=ray_kw, scales=scales)


# ------------------------------------------------------------------------------------------------ blue tang 38x24
# bluetang_01 (+ _03 / _08, video bluetang_b): an oval surgeon, ROYAL BLUE; the black 'palette' from the eye along the back to the
# tail and looping down round a blue oval; the dorsal and anal blue with a BLACK margin (one mass with the body); the tail YELLOW
# with black upper and lower edges; the pectoral blue with a yellow tip, rowing.
BT_FULL = [(250, 195), (205, 160), (260, 135), (350, 112), (450, 102), (550, 108), (650, 125), (720, 150), (780, 190), (820, 240),
           (852, 290), (868, 338), (864, 378), (826, 430), (760, 470), (680, 490), (580, 495), (480, 480), (400, 450), (320, 400),
           (250, 330), (190, 270), (200, 255), (250, 250)]
BT_BODY = [(250, 195), (300, 160), (400, 137), (500, 130), (600, 137), (700, 162), (770, 200), (820, 245), (852, 290), (868, 338),
           (864, 378), (826, 430), (760, 465), (680, 478), (580, 478), (480, 458), (400, 425), (330, 378), (280, 318), (250, 262)]
BT_TAIL = [(255, 205), (200, 165), (130, 145), (30, 125), (25, 150), (30, 270), (80, 265), (180, 256), (255, 248)]


def blue_tang(f):
    (ax_, ay_), (bx_, by_) = level_axis(BT_BODY)                                       # 28 Nov recheck: head lifted a little more (it read nose-down)
    T = Trace(38, 24, BT_FULL, BT_TAIL, BT_BODY, flip=False, axis=((ax_, ay_), (bx_, by_ + 22)))
    S = Solid(T); cr = S.cr
    black = T.region([(205, 165), (300, 140), (450, 125), (600, 130), (700, 152), (760, 192), (805, 245), (790, 285), (760, 255),
                      (720, 232), (655, 236), (645, 272), (600, 302), (500, 303), (420, 297), (330, 282), (260, 262), (200, 255)]) | \
            T.region([(735, 235), (790, 230), (815, 270), (800, 310), (760, 315), (735, 290)])
    oval = T.region([(410, 215), (450, 197), (560, 194), (632, 213), (642, 240), (600, 270), (520, 276), (430, 252)])
    V = solid_body(S, mat_of((48, 66, 268), [(black, (12, 8, 270)), (oval, (50, 66, 266))]))
    V.apply(); finish(cr)
    ex, ey = T.ipt(765, 278); ex -= 1; cr.eye = (ex, ey, C(40, 30, 268))
    fins = [S.tail(f, 0.7), fp.blade(cr, 0.7, 3, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(84, 70, 112), tip=C(80, 72, 110), alpha=(240, 228), rays='lines', ray_axis='row'),
       dict(col=C(48, 60, 268), tip=C(56, 50, 266), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(640, 330), 5, 3, C(58, 52, 262), f, tip=C(84, 70, 112), tip_from=0.75)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    S.soften(im, margin=lambda x, y: C(44, 66, 268) if (x, y) in S.D else C(12, 8, 270))
    S.flutter(im, f)                                                                     # fins only (Khoi: the body does not move)
    px = im.load(); tp = [(x, y) for (x, y) in fins[0]['px'] if 0 <= x < im.width and 0 <= y < im.height and px[x, y][3] and (x, y) not in cr.body]
    if tp:                                                                                             # the tail's black upper / lower edges
        xa = min(x for x, y in tp); xb = max(x for x, y in tp)
        for x in {x for x, y in tp}:
            if x > xa + 0.7 * (xb - xa): continue
            ys = [y for (xx, y) in tp if xx == x]
            for y in (min(ys), max(ys)): px[x, y] = A(C(14, 10, 270), 240)
    return im


# ------------------------------------------------------------------------------------------------ yellow tang 32x26
# yellowtang_08 (+ _01 / _06, video yellowtang_a): a deep disc on a pointed snout, all LEMON YELLOW; the tall dorsal and anal SAILS
# one mass with the body, only finely rayed; a white scalpel on the tail base; an emarginate yellow tail; a clear pectoral rowing.
YT_FULL = [(130, 385), (180, 330), (210, 230), (250, 170), (320, 120), (400, 95), (500, 85), (580, 85), (610, 110), (650, 160),
           (690, 215), (715, 260), (712, 290), (705, 300), (705, 345), (720, 380), (715, 420), (690, 470), (640, 510), (560, 520),
           (480, 500), (380, 485), (300, 470), (240, 450), (180, 410), (140, 395)]
YT_BODY = [(130, 385), (180, 330), (210, 252), (262, 205), (340, 175), (440, 168), (540, 192), (620, 242), (680, 285), (705, 300),
           (705, 345), (640, 385), (560, 412), (460, 422), (360, 422), (280, 416), (220, 402), (180, 395)]
YT_TAIL = [(705, 300), (760, 285), (870, 252), (880, 320), (860, 440), (800, 400), (705, 345)]


def yellow_tang(f):
    T = Trace(32, 26, YT_FULL, YT_TAIL, YT_BODY, flip=True, axis=level_axis(YT_BODY))
    S = Solid(T); cr = S.cr
    V = solid_body(S, mat_of((84, 82, 100), []))
    V.apply(); finish(cr)
    ex, ey = T.ipt(228, 262); ex -= 1; cr.eye = (ex, ey, C(70, 60, 95))
    fins = [S.tail(f, 0.7), fp.blade(cr, 0.72, 4, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(84, 80, 100), tip=C(82, 76, 98), alpha=(240, 225), rays='lines', ray_axis='row'),
       dict(col=C(86, 76, 100), tip=C(90, 60, 100), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(275, 372), 4, 3, C(94, 42, 102), f, lead_dl=20, a_in=0.7)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.72))
    S.soften(im)
    S.flutter(im, f)                                                                     # fins only (Khoi: the body does not move)
    sx, sy = T.ipt(690, 322); paint(im, [(sx, sy), (sx + 1, sy)], C(96, 4, 100))                    # the white scalpel
    return im


# ------------------------------------------------------------------------------------------------ orangespine unicornfish 40x24
# naso_02 (+ _07 / _13, video naso_a): a long oval surgeon, grey-olive; the face dark brown with a yellow crest over the eye and a
# yellow crescent round the cheek; the low dorsal BLACK edged white; the anal ORANGE; two orange spine plates on the tail base; a pale
# lyre tail edged white with long streamers, swept by the tail beat.
NA_FULL = [(170, 180), (200, 150), (250, 125), (300, 110), (350, 110), (420, 125), (500, 150), (580, 190), (640, 240), (690, 290),
           (720, 340), (730, 370), (725, 402), (650, 412), (550, 407), (450, 392), (390, 377), (330, 342), (290, 302), (250, 262),
           (215, 227), (180, 205)]
NA_BODY = [(170, 180), (200, 150), (250, 128), (300, 118), (350, 121), (420, 138), (500, 168), (580, 213), (640, 263), (690, 313),
           (715, 360), (700, 393), (600, 393), (500, 383), (420, 363), (340, 330), (290, 295), (250, 258), (215, 222), (180, 205)]
NA_TAIL = [(728, 372), (780, 370), (830, 360), (915, 355), (870, 382), (830, 422), (800, 495), (780, 440), (750, 402), (725, 400)]


def orangespine_unicornfish(f):
    T = Trace(40, 24, NA_FULL, NA_TAIL, NA_BODY, flip=True, axis=level_axis(NA_BODY))
    S = Solid(T); cr = S.cr
    face = T.region([(165, 175), (200, 145), (250, 122), (300, 112), (340, 115), (330, 160), (300, 200), (260, 250), (215, 225), (180, 205)])
    crest = T.region([(270, 120), (340, 112), (360, 150), (330, 175), (300, 170), (285, 140)])
    cheek = T.region([(195, 175), (230, 162), (275, 165), (285, 178), (250, 182), (220, 195), (205, 215), (190, 200)])
    V = solid_body(S, mat_of((54, 8, 90), [(face, (26, 10, 60)), (crest, (82, 68, 95)), (cheek, (82, 68, 95))],
                             fin_regions=[(S.D, (18, 8, 60)), (S.An, (62, 74, 55))]), ray_kw=dict(dk=0))
    V.apply(); finish(cr)
    ex, ey = T.ipt(310, 165); ex -= 1; ey += 1; cr.eye = (ex, ey, C(84, 40, 95))
    xs_ = [x for x, y in T.tail]; ys_ = [y for x, y in T.tail]
    tl = fp.tail(cr, max(2, cr.x0 + 1 - min(xs_)), (max(ys_) - min(ys_)) / 2.0, 'lyre', bend=BEND[f])     # streamers: the house lyre
    fins = [tl, fp.blade(cr, 0.7, 4, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(78, 6, 230), tip=C(84, 4, 230), alpha=(228, 208), rim=C(94, 4, 95), rays='lines', ray_axis='row'),
       dict(col=C(30, 10, 60), tip=C(40, 10, 60), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(300, 250), 5, 3, C(40, 8, 70), f, a_in=0.75)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    S.soften(im, margin=lambda x, y: C(92, 4, 95) if (x, y) in S.D else C(64, 76, 55))
    S.flutter(im, f)                                                                     # fins only (Khoi: the body does not move)
    t, b = cr.prof[cr.x0 + 1]; m = (t + b) // 2                                                      # the two orange spine plates
    m = min(m, max(y for (x, y) in T.body if x == cr.x0 + 2) - 1) if any(x == cr.x0 + 2 for x, y in T.body) else m
    paint(im, [(cr.x0 + 1, m), (cr.x0 + 2, m), (cr.x0 + 4, m), (cr.x0 + 5, m)], C(70, 80, 62))
    return im


# ------------------------------------------------------------------------------------------------ foxface rabbitfish 36x22
# foxface_05 (+ _01 / _10 / _11, video siganus_a for the gait): an oval rabbitfish, BRIGHT YELLOW, the long spiny dorsal and anal one
# mass with the body (rayed); the head WHITE with a BLACK band from the snout through the eye to the nape and a black throat-chest
# patch; a forked yellow tail; a pale pectoral rowing.
FX_FULL = [(90, 335), (130, 315), (200, 280), (270, 225), (320, 200), (400, 185), (500, 178), (600, 178), (700, 182), (780, 195),
           (845, 210), (830, 250), (800, 282), (798, 300), (800, 360), (810, 390), (790, 420), (750, 440), (650, 465), (560, 485),
           (480, 495), (380, 480), (320, 460), (250, 420), (200, 390), (150, 370), (100, 360)]
FX_BODY = [(90, 335), (130, 315), (200, 280), (270, 228), (320, 208), (400, 202), (500, 200), (600, 202), (700, 217), (770, 252),
           (800, 300), (800, 360), (760, 392), (680, 422), (560, 450), (450, 465), (350, 450), (280, 412), (220, 387), (150, 370), (100, 360)]
FX_TAIL = [(800, 300), (870, 250), (945, 190), (935, 300), (945, 420), (900, 410), (840, 370), (800, 360)]


def foxface_rabbitfish(f):
    T = Trace(36, 22, FX_FULL, FX_TAIL, FX_BODY, flip=True, axis=level_axis(FX_BODY))
    S = Solid(T); cr = S.cr
    white = T.region([(85, 300), (200, 270), (300, 190), (395, 195), (400, 360), (330, 420), (250, 420), (150, 380), (85, 370)])
    black = T.region([(86, 322), (150, 305), (235, 255), (290, 200), (330, 200), (330, 262), (300, 305), (240, 342), (160, 368), (96, 366)])
    chest = T.region([(215, 385), (300, 345), (330, 330), (325, 405), (300, 440), (250, 425)])
    V = solid_body(S, mat_of((84, 82, 98), [(white, (94, 6, 230)), (black, (12, 6, 270)), (chest, (12, 6, 270))],
                             fin=(84, 82, 98)))
    V.apply(); finish(cr)
    ex, ey = T.ipt(232, 312); ex -= 1; cr.eye = (ex, ey, C(60, 10, 230))
    fins = [S.tail(f, 0.7), fp.blade(cr, 0.7, 4, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(84, 80, 98), tip=C(86, 70, 100), alpha=(240, 225), rays='lines', ray_axis='row'),
       dict(col=C(92, 8, 230), tip=C(94, 6, 230), rays='none', alpha=(235, 215)))
    flap_pectoral(cr, T.ipt(345, 378), 5, 3, C(94, 14, 100), f, tip=C(86, 60, 100), a_in=0.8)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    S.soften(im)
    S.flutter(im, f)                                                                     # fins only (Khoi: the body does not move)
    return im


# ------------------------------------------------------------------------------------------------ longfin batfish 34x30 (adult)
# batfish_01 (+ _03 / _07): a tall round DISC, the high dorsal and anal one mass with the body; SILVER, a dark band through the eye
# and a fainter one behind the pectoral, both running on into the dorsal and anal (batfish_03); the dorsal and anal with a BLACK rear
# margin; the tail grey-blue edged black; long YELLOW pelvics; a yellow patch at the pectoral base; a clear pectoral rowing.
BF_FULL = [(310, 370), (330, 330), (360, 270), (400, 210), (450, 160), (520, 120), (580, 95), (640, 98), (690, 130), (720, 170),
           (740, 220), (735, 270), (712, 302), (710, 360), (730, 390), (745, 440), (740, 490), (700, 512), (640, 515), (580, 490),
           (520, 470), (470, 455), (430, 440), (400, 420), (360, 400), (320, 385)]
BF_BODY = [(310, 370), (330, 320), (370, 262), (430, 217), (500, 202), (580, 212), (650, 252), (700, 300), (712, 330), (700, 370),
           (650, 410), (580, 440), (500, 450), (430, 440), (380, 415), (330, 390)]
BF_TAIL = [(712, 302), (760, 280), (805, 235), (810, 330), (825, 445), (780, 410), (740, 370), (710, 360)]


def longfin_batfish(f):
    T = Trace(34, 30, BF_FULL, BF_TAIL, BF_BODY, flip=True, axis=level_axis(BF_BODY))
    S = Solid(T); cr = S.cr
    band1 = T.region([(355, 230), (400, 120), (420, 120), (420, 520), (370, 420)])
    band2 = T.region([(470, 60), (525, 60), (545, 540), (490, 540)])
    yel = T.region([(450, 340), (510, 330), (520, 420), (460, 440)])
    V = solid_body(S, mat_of((84, 8, 220), [(band2, (70, 8, 220)), (band1, (44, 14, 70)), (yel, (78, 56, 105))]))
    V.apply(); finish(cr)
    ex, ey = T.ipt(382, 310); ex -= 1; cr.eye = (ex, ey, C(80, 8, 220))
    fins = [S.tail(f, 0.7), fp.blade(cr, 0.7, 8, width=2, angle=28, flut=FL[f])]
    fx(fins, dict(col=C(76, 14, 220), tip=C(70, 14, 225), alpha=(235, 218), rim=C(14, 8, 260), rays='lines', ray_axis='row'),
       dict(col=C(80, 70, 100), tip=C(30, 20, 90), tip_from=0.7, rays='none', alpha=(240, 225)))
    flap_pectoral(cr, T.ipt(455, 345), 5, 3, C(86, 30, 105), f, tip=C(90, 8, 220), a_in=0.75)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    xs = [x for x, y in S.fins]; xr = min(xs) + 0.5 * (max(xs) - min(xs))
    S.soften(im, margin=(C(14, 8, 260), lambda x, y: x <= xr))
    S.flutter(im, f)                                                                     # fins only (Khoi: the body does not move)
    return im


SPECIES = {
    'ce_blue_tang_swim_38x24_4f.png': (blue_tang, 38, 24, 1),
    'ce_yellow_tang_swim_32x26_4f.png': (yellow_tang, 32, 26, 1),
    'ce_orangespine_unicornfish_swim_40x24_4f.png': (orangespine_unicornfish, 40, 24, 1),
    'ce_foxface_rabbitfish_swim_36x22_4f.png': (foxface_rabbitfish, 36, 22, 1),
    'ce_longfin_batfish_swim_34x30_4f.png': (longfin_batfish, 34, 30, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
