"""Remake v3, cold seep batch 1 (deep-sea swimmers): blacktail snailfish, black swallower, stoplight loosejaw, fangtooth,
barreleye, viperfish.  The biome is new (the generator sheets in _gen/out_sp were never installed; they serve as the 'old' column).
Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Every body TRACED from photos with
shapes.outline() (rule A).  The water is near-black teal (L ~19): dark fish keep a lit back, a darker-shade outline and bright
photophores so they read.  JAWS / TEETH: Khoi 26 Nov made an EXCEPTION to rule G for the five deep-sea fish known by their jaws -
the black swallower, the stoplight loosejaw, the fangtooth, the viperfish (here) and the pelican eel (sp2): their teeth / jaw are drawn.
Photos: Wikimedia Commons / NOAA Ocean Exploration / MBARI / FishBase (26 Nov 2026).
usage: python remake_v3_sp1.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from sp_c import line
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)
TOOTH = C(92, 4, 90)


def paint(im, pts, col, only_empty=False):
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and (not only_empty or px[x, y][3] == 0): px[x, y] = A(col)


MOUTH = C(10, 6, 300)


def gape(im, cr, depth, open_, v=0.55, up=(), down=(), lower_ext=0, jaw_c=None, outside=()):
    """an OPEN MOUTH cut into the head (rule G exception for the jaw fish): a wedge from the snout tip back `depth` px, `open_` px
    half-height at the tip, painted mouth-dark inside the body and cleared beyond it, so the silhouette shows the jaws apart; the
    lower jaw can reach `lower_ext` px past the upper one; teeth are white strokes hanging from the upper jaw edge (`up`: (dx back
    from the tip, length)) and rising from the lower jaw edge (`down`); `outside`: extra tooth pixels (dx, dy) relative to
    (tip, mouth line) for fangs that stick out past the head."""
    px = im.load(); W, H = im.size
    x1 = cr.x1; ym = ypos(cr, x1 - 1, v); o = int(round(open_))
    jc = jaw_c or cr.prof and im.getpixel((x1 - 2, ym))
    if lower_ext:                                                                                        # lower jaw jutting past
        for k in range(1, lower_ext + 1):
            for y in (ym + o, ym + o + 1):
                if 0 <= x1 + k < W and 0 <= y < H: px[x1 + k, y] = A(jaw_c) if jaw_c else jc
    edges = {}
    for i in range(depth + 1):
        x = x1 - i; h = open_ * (1 - i / depth)
        top, bot = int(round(ym - h)), int(round(ym + h))
        edges[x] = (top, bot)
        for y in range(top, bot + 1):
            if 0 <= y < H: px[x, y] = A(MOUTH) if i > 0 else (0, 0, 0, 0)
    for x in range(x1 + 1, x1 + lower_ext + 1):                                                         # open gap above the jutting jaw
        for y in range(ym - o, ym + o):
            if 0 <= x < W and 0 <= y < H: px[x, y] = (0, 0, 0, 0)
    for (dx, n) in up:
        x = x1 - dx; t = edges[x][0] if x in edges else ym - o
        for k in range(n):
            if 0 <= x < W and 0 <= t + k < H: px[x, t + k] = A(TOOTH)
    for (dx, n) in down:
        x = x1 - dx; b = edges[x][1] if x in edges else ym + o
        for k in range(n):
            if 0 <= x < W and 0 <= b - k < H: px[x, b - k] = A(TOOTH)
    for (dx, dy) in outside:
        x, y = x1 + dx, ym + dy
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(TOOTH)


def head_tpl(im, x0, y0, rows, B, K, L=None, M=None):
    """hand-placed jaw pixels (Khoi 26 Nov: the cut wedge read as noise): a small grid placed with its top-left at (x0, y0);
    B body, L light jaw, K outline, M mouth inside, T tooth, ' ' clear to water, '.' keep what is there"""
    px = im.load(); W, H = im.size
    pal = dict(B=B, K=K, L=L or B, M=M or MOUTH, T=TOOTH)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            x, y = x0 + i, y0 + j
            if not (0 <= x < W and 0 <= y < H) or ch == '.': continue
            px[x, y] = (0, 0, 0, 0) if ch == ' ' else A(pal[ch])


def redraw_eye(im, cr, u, v, ring, big=False):
    """the jaw template can cover the eye: put it back - a light pixel over a near-black pupil, an iris pixel at the lower left"""
    px = im.load(); x = at(cr, u); t, b = cr.prof[x]; y = int(round(t + (b - t) * v))
    pts = [(x, y, EYE_K), (x, y - 1, C(94, 4, 90)), (x - 1, y, ring)]
    if big: pts += [(x + 1, y, EYE_K), (x + 1, y - 1, EYE_K), (x - 1, y - 1, ring), (x, y + 1, ring)]
    for (xx, yy, c) in pts: px[xx, yy] = A(c)
    return x, y


# ------------------------------------------------------------------------------------------------ blacktail snailfish 36x18
# photos (Careproctus melanurus; NE Pacific slope): a soft GELATINOUS TADPOLE - a big round head, the body tapering to a thin tail;
# PALE PINK, translucent; a long low dorsal and anal running into the tail, the tail end and fin tips BLACK; a small eye.
def blacktail_snailfish(f):
    W, H = 36, 18
    cr = Creature(W, H)
    outline(cr, 6, 32, top=[(0, 9), (0.3, 8.2), (0.6, 6.4), (0.82, 5.2), (0.94, 5.4), (1, 7.4)],
            bot=[(0, 10), (0.3, 11), (0.6, 12.4), (0.85, 12.8), (0.96, 12), (1, 10)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (84, 18, 10) if mixed_edge(x, y, u, v, 0.7) else (76, 26, 10))
    V.mark(dots(cr, 0.3, 0.9, 0.1, 0.6, 4, 3, jit=1, seed=301), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(70, 24, 10))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 3.5, 'rounded', bend=b),
            fp.edge(cr, 0.0, 0.66, 3, 'low', lean=0.4, flut=FL[f] * 0.6),
            fp.edge(cr, 0.0, 0.5, 2.5, 'low', up=False, lean=0.4, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=C(74, 24, 10), tip=C(22, 8, 300), tip_from=0.0, alpha=(220, 200))] * 3)
    fins[0]['fx'].update(col=C(22, 8, 300), tip=C(16, 6, 300))
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.78, pect_v=0.6))


# ------------------------------------------------------------------------------------------------ black swallower 40x20
# photos (Chiasmodon niger): a slim BLACK fish that swallows prey bigger than itself - the belly hangs as a huge PALE, stretched
# translucent SAC with the swallowed fish showing through; a long head with long jaws and hooked TEETH (rule G exception); two
# dorsals and a long anal, a forked tail.
def black_swallower(f):
    W, H = 40, 20
    cr = Creature(W, H)
    outline(cr, 6, 35, top=[(0, 8), (0.2, 7.4), (0.5, 6.2), (0.75, 5.8), (0.9, 6.2), (1, 7.4)],
            bot=[(0, 9.2), (0.15, 10), (0.32, 14.6), (0.5, 16.4), (0.66, 15.2), (0.8, 10.4), (1, 8.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    def fill(x, y, u, v):
        t, b = cr.prof[x]
        if 0.22 < u < 0.74 and y > 9: return (70, 8, 60)                                           # the stretched pale sac
        return (30, 8, 280)
    V.fill(fill)
    V.mark([(x, y) for x in range(at(cr, 0.38), at(cr, 0.58)) for y in (12, 13)], fixed=C(48, 10, 220))   # the swallowed fish inside
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'forked', bend=b, fork=0.45),
            fp.edge(cr, 0.56, 0.68, 3.5, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.44, 3, 'low', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.08, 0.2, 2.5, 'low', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, *[dict(col=C(28, 8, 280), tip=C(36, 8, 280), alpha=(220, 200))] * 4)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.8))
    x1 = cr.x1; y0 = ypos(cr, x1, 0.3)                                                                  # long toothed jaws, ajar
    head_tpl(im, x1 - 6, y0, ["BBBBBBK...",
                              "BBBKKKKKK.",
                              "BBKMTMTMT ",
                              "BBBKTKTKKK",
                              "BBBBBBBK  "], C(30, 8, 280), C(14, 8, 280), C(40, 8, 280))
    redraw_eye(im, cr, 0.86, 0.3, C(44, 8, 280))
    return im


# ------------------------------------------------------------------------------------------------ stoplight loosejaw 48x16
# photos (Malacosteus niger): an ELONGATE BLACK fish with a big head and a very LONG LOWER JAW with NO FLOOR (a bare open frame, rule G
# exception), a big RED photophore under the eye and a small GREEN-BLUE one behind it; the dorsal and anal set FAR BACK opposite each
# other, a small tail.
def stoplight_loosejaw(f):
    W, H = 48, 16
    cr = Creature(W, H)
    outline(cr, 5, 38, top=[(0, 7.2), (0.3, 6.6), (0.6, 5.6), (0.82, 5), (0.95, 5.2), (1, 6.2)],
            bot=[(0, 8.4), (0.3, 9.2), (0.6, 10.4), (0.85, 10.6), (0.96, 10), (1, 8.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (26, 8, 300))
    V.mark([(x, cr.prof[x][1] - 1) for x in range(at(cr, 0.1), at(cr, 0.8), 3)], fixed=C(40, 18, 220))   # faint ventral photophores
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.32, C(40, 8, 300))
    b = BEND[f]
    fins = [fp.tail(cr, 4, 3, 'emarginate', bend=b),
            fp.edge(cr, 0.04, 0.2, 3, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.04, 0.22, 3, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(24, 8, 300), tip=C(32, 8, 300), alpha=(215, 195))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.5))
    xe = at(cr, 0.92); ye = ypos(cr, xe, 0.32)
    paint(im, [(xe, ye + 2), (xe + 1, ye + 2), (xe, ye + 3)], C(56, 70, 28))                          # the big red 'stoplight'
    paint(im, [(xe - 3, ye + 1)], C(76, 30, 190))                                                     # small blue-green light
    x1 = cr.x1; y0 = ypos(cr, x1, 0.4)                                                                  # the floorless jaw, open
    head_tpl(im, x1 - 6, y0, ["BBBBBBK....",
                              "BBBBBKKKKK.",
                              "BBBBKMT    ",
                              "BBBK       ",
                              "BBBKLLLLLLK",
                              "BBBBKKKKKK "], C(26, 8, 300), C(12, 8, 300), C(44, 10, 300))
    xe, ye = redraw_eye(im, cr, 0.92, 0.3, EYE_K, big=True)                                           # the big BLACK eye
    paint(im, [(xe - 1, ye + 1), (xe, ye + 1), (xe + 1, ye + 1), (xe - 1, ye + 2), (xe, ye + 2)], C(56, 70, 28))   # red 'stoplight' rim right under it
    paint(im, [(xe - 4, ye + 1)], C(76, 30, 190))                                                     # small blue-green light
    return im


# ------------------------------------------------------------------------------------------------ fangtooth 34x22
# photos (Anoplogaster cornuta): a SHORT, DEEP body behind a HUGE HEAD (~40 % of the fish) with SCULPTURED bony ridges and pits, a
# small eye high up, and enormous FANGS - the two lower ones longest (rule G exception); DARK BROWN-BLACK, rough; small fins, a forked
# tail.
def fangtooth(f):
    W, H = 34, 22
    cr = Creature(W, H)
    outline(cr, 6, 29, top=[(0, 10), (0.2, 9), (0.45, 6.6), (0.65, 5.2), (0.85, 5.2), (0.95, 6.6), (1, 9)],
            bot=[(0, 12), (0.2, 13.2), (0.45, 15.6), (0.65, 16.8), (0.88, 16.6), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (32, 12, 60) if u > 0.58 else (28, 10, 50))
    xs = [at(cr, u) for u in (0.66, 0.76, 0.86)]
    for x in xs: V.mark([(x, y) for y in range(cr.prof[x][0] + 2, cr.prof[x][1] - 1)], dk=-2)     # bony head ridges
    V.mark(dots(cr, 0.62, 0.95, 0.2, 0.8, 3, 3, jit=1, seed=304), dk=-2)                             # pits
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.26, C(40, 10, 60))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'forked', bend=b, fork=0.4),
            fp.edge(cr, 0.3, 0.52, 3.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.36, 3, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(28, 10, 50), tip=C(36, 10, 50), alpha=(220, 200))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.62))
    x1 = cr.x1; y0 = ypos(cr, x1 - 3, 0.42)                                                             # huge fangs in a wide gape
    head_tpl(im, x1 - 6, y0, ["BBBBBBBK.",
                              "BBBBKKKKK",
                              "BBBKMTMTK",
                              "BBKMMTMM ",
                              "BBKMTMMT ",
                              "BBBKTLLT ",
                              "BBBBLLLLK",
                              "KKKKKKKK "], C(30, 10, 55), C(14, 8, 50), C(40, 12, 55))
    return im


# ------------------------------------------------------------------------------------------------ barreleye 38x22
# photos (Macropinna microstoma; MBARI, NOAA, Schmidt Ocean; Khoi's reference sheet 26 Nov): a STOUT, deep, very DARK brown-black fish
# (L/D ~2.6); the head is NOT raised - it continues the body outline, a big blunt rounded front, but its upper part is a TRANSPARENT
# shield with ONE big GREEN eye inside it (Khoi's reference drawing 26 Nov: no dark dot 'eyes' on the face), a grey head-shield band
# behind it; the lower face is BODY-COLOURED; LARGE dark PECTORALS and pelvics, a tall
# rounded DORSAL mid-back, a translucent forked tail.
def barreleye(f):
    W, H = 38, 22
    cr = Creature(W, H)
    outline(cr, 8, 34, top=[(0, 10.8), (0.18, 9.6), (0.42, 6.6), (0.62, 5.6), (0.8, 5.8), (0.92, 7), (1, 10.4)],
            bot=[(0, 12.4), (0.18, 13.6), (0.42, 16.4), (0.66, 17.2), (0.86, 16.6), (0.96, 14.6), (1, 12.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (26, 10, 55))
    V.mark(dots(cr, 0.08, 0.6, 0.15, 0.8, 3, 2, seed=306), dk=-1)                                    # scales
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b, fork=0.35),
            fp.edge(cr, 0.36, 0.56, 5, 'rounded', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.14, 0.3, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=C(58, 8, 200), tip=C(70, 6, 200), alpha=(170, 140)),
       *[dict(col=C(24, 10, 55), tip=C(32, 10, 55), alpha=(225, 205))] * 2)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.52))
    px = im.load()
    body = {(x, y) for x in range(cr.x0, cr.x1 + 1) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)}
    xh = at(cr, 0.7)
    face = int(round(ypos(cr, cr.x1 - 3, 0.56)))                                                     # the lower face stays body-coloured
    for (x, y) in body:                                                                               # the transparent head shield
        t, bt = cr.prof[x]
        if x < xh - (y - cr.prof[xh][0]) // 3 or y > face: continue
        edge = any((x + a_, y + b_) not in body for a_, b_ in ((1, 0), (0, -1), (-1, 0)))
        px[x, y] = A(C(86, 10, 195), 230) if edge else A(C(60, 16, 200), 95)
    for x in range(xh - 1, cr.x1):                                                                    # the soft head inside, seen through
        t = cr.prof[x][0]
        for y in range(t + 3, face + 1):
            if px[x, y][3] < 200: px[x, y] = A(C(46, 14, 215), 140)
    for y in range(H):                                                                                # grey head-shield band behind it
        for x in range(xh - 4, xh + 2):
            if (x, y) in body and px[x, y][3] == 255 and 0 <= x + 1 < W and px[x + 1, y][3] < 255:
                px[x, y] = A(C(40, 8, 230)); break
    xt = xh + 1                                                                                       # pale tissue at the back of the shield
    for (x, y) in ((xt, cr.prof[xt][0] + 1), (xt + 1, cr.prof[xt + 1][0] + 1), (xt, cr.prof[xt][0] + 2)):
        px[x, y] = A(C(84, 14, 80), 200)
    ex = at(cr, 0.8); ey = cr.prof[ex][0] + 2                                                         # the two green barrel eyes, inside
    for (dx, dy, c) in ((0, 0, C(66, 52, 145)), (1, 0, C(62, 50, 145)), (0, 1, C(48, 44, 150)), (1, 1, C(44, 42, 150)),   # far eye
                        (2, -1, C(90, 50, 135)), (3, -1, C(84, 54, 138)), (2, 0, C(80, 58, 140)), (3, 0, C(74, 56, 140)),   # near lens
                        (2, 1, C(56, 48, 148)), (3, 1, C(52, 46, 148)), (2, 2, C(40, 36, 160)), (3, 2, C(36, 34, 160))):    # tube going down
        px[ex + dx, ey + dy] = A(c)
    px[ex + 2, ey - 1] = A(C(96, 20, 130))                                                            # the glint on the lens
    xp = at(cr, 0.66); yp = cr.prof[xp][1] - 1; fl = int(round(FL[f]))                                # big dark pectoral, swept back
    for j, (dx, dy) in enumerate(((-8, 1), (-8, 2 + fl), (-7, 3 + fl), (-5, 4 + fl))):
        pts = line((xp, yp), (xp + dx, yp + dy))
        for k_, (x, y) in enumerate(pts):
            if 0 <= x < W and 0 <= y < H: px[x, y] = A(C(40, 10, 55) if j in (0, 3) else C(32, 10, 55), 235)
    return im


# ------------------------------------------------------------------------------------------------ viperfish 52x16
# photos (Chauliodus sloani): ELONGATE, compressed, dark with a SILVERY-BLUE iridescent sheen, rows of photophores along the belly;
# NEEDLE FANGS so long they stick out past the head (rule G exception); the FIRST DORSAL RAY a long arching filament with a lure tip;
# dorsal set forward, adipose and anal far back, a forked tail.
def viperfish(f):
    W, H = 52, 16
    cr = Creature(W, H)
    outline(cr, 6, 45, top=[(0, 8), (0.3, 7.4), (0.6, 6.4), (0.82, 6), (0.94, 6.2), (1, 7)],
            bot=[(0, 9), (0.3, 9.8), (0.6, 10.8), (0.85, 11), (0.96, 10.4), (1, 9.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (34, 14, 245) if v < 0.5 else (46, 12, 240))
    V.mark([(x, cr.prof[x][1] - 1) for x in range(at(cr, 0.08), at(cr, 0.86), 2)], fixed=C(74, 30, 220))   # belly photophores
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.34, C(60, 14, 240))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'forked', bend=b, fork=0.5),
            fp.edge(cr, 0.68, 0.76, 3, 'triangle', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.08, 0.2, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(32, 12, 245), tip=C(42, 12, 245), alpha=(210, 190))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.55))
    xd = at(cr, 0.75); yd = cr.prof[xd][0] - 3
    path = line((xd, yd), (xd + 3, yd - 3)) + line((xd + 3, yd - 3), (xd + 7, yd - 3 + (1 if FL[f] > 0 else 0)))
    paint(im, path, C(40, 12, 245), only_empty=True)                                                  # the arching dorsal filament
    lx, ly = path[-1]; paint(im, [(lx + 1, ly + 1)], C(84, 40, 200))                                  # its glowing lure
    x1 = cr.x1; y0 = cr.prof[x1][0] - 3                                                                 # needle fangs outside the jaws
    head_tpl(im, x1 - 5, y0, ["......T..",
                              "......T..",
                              "BBBBBLLT.",
                              "BBBBKMMT ",
                              "BBBBBLLLL",
                              "BBBBBBKT ",
                              ".......T."], C(34, 14, 245), C(16, 12, 245), C(56, 12, 240))
    redraw_eye(im, cr, 0.88, 0.34, C(60, 14, 240))
    return im


SPECIES = {
    'sp_blacktail_snailfish_swim_36x18_4f.png': (blacktail_snailfish, 36, 18, 1),
    'sp_black_swallower_swim_40x20_4f.png': (black_swallower, 40, 20, 1),
    'sp_stoplight_loosejaw_swim_48x16_4f.png': (stoplight_loosejaw, 48, 16, 1),
    'sp_fangtooth_swim_34x22_4f.png': (fangtooth, 34, 22, 1),
    'sp_barreleye_swim_38x22_4f.png': (barreleye, 38, 22, 1),
    'sp_viperfish_swim_52x16_4f.png': (viperfish, 52, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
