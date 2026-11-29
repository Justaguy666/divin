"""Remake v3, coral reef batch 5 (the big ones): hawksbill sea turtle (the showpiece), humphead (Napoleon) wrasse, bumphead
parrotfish, blacktip reef shark, spotted eagle ray.  The coral reef rules (ce2 v5 / ce3 / ce4, Khoi 27 Nov): shapes from photos
(trace.py), body and fins one mass where they share colour (solidfin.Solid), no seam line, the BODY NEVER MOVES - only fins,
flippers and wings; reef fish row on their pectorals (pectoral.flap_pectoral); every eye clear but not big.
  * the turtle rows with its FRONT FLIPPERS - the flipper turns about the shoulder A-B-A-C (back / up / back / down), the rear
    flipper steers a little; the shell, head and body still;
  * the wrasse and the parrotfish row on their pectorals, the tail flexes a little;
  * the shark's fins are stiff - only the tail beats (BEND), the pectoral barely moves;
  * the eagle ray FLIES - the near wing beats up and down about the body (mid / up / mid / down), the far wing shows its white
    underside when the near one is down; the long whip tail trails.
v2 (Khoi 27 Nov: 'they do not look like the same style as the other species in the game'): every part on the house rendering -
Creature + Vol (the lit row under the top, the belly steps, the outline a darker shade of the colour inside), muted natural colours
(no saturated fills or noise patterns), marks from volume.dots; the turtle built like the house turtles (each part a shaded
Creature: shell with scute seams, head, flippers), the shark on the house shark (uc4: outline() body, the upper tail lobe in the body
silhouette by shark_lobe, fp fins), the ray seen side on like the house rays (bb whipray, cw thornback) - a flat disc - its wing
tips beating.
Photos: Wikimedia Commons (27 Nov 2026), refs in Claude outputs/pipeline_study/refs_ce5 (grids _g_*.jpg).  No mouths (rule G).
usage: python remake_v3_ce5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw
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
from remake_v3_ce4 import solid_mat, solid_vol, line_px, clear_eye
from pfdraw import Creature
from shapes import at, ypos, outline
from remake_v3_fs1 import eye_at
from remake_v3_fs4 import mixed_edge
from remake_v3_uc4 import shark_lobe
import volume

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


def rot(poly, pivot, deg):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a); px, py = pivot
    return [(px + (x - px) * ca - (y - py) * sa, py + (x - px) * sa + (y - py) * ca) for (x, y) in poly]


def shade_mask(px, mask, colfn, top_lit=6, ol_top=18, ol_bot=22, ol_side=16, belly_dk=6, over=None):
    """the v3 row shading for hand-built parts: a lit row under the top edge, the lower rows a step darker, the outline a darker
    shade of the colour inside it; `over`: pixels already drawn that this part lies on (no outline between them)"""
    cols = {}
    for (x, y) in mask: cols.setdefault(x, []).append(y)
    W, H = len(px.__class__.__name__), 0
    for (x, y) in mask:
        c = colfn(x, y)
        t, b = min(cols[x]), max(cols[x])
        out = [q for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q not in mask and (over is None or q not in over)]
        if (x, y - 1) in out or (y == t and (x, y - 1) not in (over or ())): c = darken_lab(c, ol_top, 1.0) if (x, y - 1) in out else c
        elif (x, y + 1) in out: c = darken_lab(c, ol_bot, 1.0)
        elif out: c = darken_lab(c, ol_side, 1.0)
        elif y - t == 1: c = darken_lab(c, -top_lit, 1.0)
        elif b - y <= 2: c = darken_lab(c, belly_dk, 1.0)
        px[x, y] = A(c)


def part(W, H, pts):
    """a hand-built part as a house Creature: its profile per column from the pixel set (the part must be one run per column)"""
    cr = Creature(W, H); cols = {}
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H: cols.setdefault(x, []).append(y)
    cr.prof = {x: (min(v), max(v)) for x, v in cols.items()}
    xs = sorted(cr.prof); cr.x0, cr.x1 = xs[0], xs[-1]
    return cr


def shade_part(cr, mat, marks=(), top=(-1,), belly=(-2, -1), frac=0.4):
    V = Vol(cr, top=top, belly=belly, frac=frac, tail_steps=0)
    V.fill(mat)
    for pts, kw in marks: V.mark([p for p in pts if p[0] in cr.prof and cr.prof[p[0]][0] <= p[1] <= cr.prof[p[0]][1]], **kw)
    V.apply(); finish(cr)
    return cr.render([])


def darken_im(im, dl):
    px = im.load()
    for x in range(im.width):
        for y in range(im.height):
            c = px[x, y]
            if c[3]: px[x, y] = tuple(int(v) for v in darken_lab(c[:3], dl, 1.0)) + (c[3],)
    return im


def sprinkle(pts, every, seed):
    rnd = random.Random(seed); pts = sorted(pts)
    return [p for p in pts if rnd.random() < 1.0 / every]


# ------------------------------------------------------------------------------------------------ hawksbill sea turtle 72x34
# turtle_06 (+ _05 / _09): side on, swimming; a low dome CARAPACE, tortoiseshell - warm brown with amber flames on every scute, the
# scute seams darker, the rim paler and serrated behind; the skin and plastron cream-yellow; the narrow head with a hooked hawk BEAK,
# brown plates edged cream; the long FRONT FLIPPER with brown plates edged cream and a pale trailing edge - it rows, turning about the
# shoulder back / up / back / down; the small rear flipper steers; shell, head and body still.  Built like the house turtles: every
# part a shaded Creature, drawn back to front.
TT_SHELL = [(330, 215), (400, 205), (500, 215), (600, 250), (680, 300), (740, 345), (778, 375), (765, 388), (700, 372), (600, 360),
            (500, 345), (420, 330), (360, 312), (318, 292)]
TT_BODY = [(300, 300), (360, 312), (420, 330), (500, 345), (600, 360), (700, 372), (690, 392), (640, 405), (550, 412), (420, 405),
           (330, 382), (292, 340)]
TT_HEAD = [(85, 352), (95, 322), (130, 300), (180, 290), (230, 294), (300, 300), (300, 345), (250, 352), (200, 370), (150, 376),
           (100, 370)]
TT_FRONT = [(250, 290), (238, 230), (258, 160), (300, 100), (360, 58), (400, 55), (392, 100), (362, 170), (342, 240), (332, 300)]
TT_REAR = [(640, 395), (700, 392), (790, 395), (860, 430), (920, 490), (880, 497), (800, 470), (730, 440), (700, 470), (718, 500),
           (690, 502), (650, 450)]
TT_PIVOT = (305, 300)
TT_AXIS = ((150, 330), (770, 378))                                                            # head - shell rear: levelled


def paddle(W, H, root, L, w, ang_deg, taper=0.35):
    """a flipper: a paddle from the root, widest a third along, tapering to a rounded tip; ang = degrees below 'straight back'"""
    a = math.radians(ang_deg); dx, dy = -math.cos(a), math.sin(a); nx, ny = -dy, dx
    x0, y0 = root
    P = lambda t, s: (x0 + dx * t + nx * s, y0 + dy * t + ny * s)
    r = w * 0.38                                                                                    # Khoi: the tips ROUND
    tipc = L - r
    arc = [P(tipc + r * math.cos(t_), r * math.sin(t_)) for t_ in [(-math.pi / 2) + k * math.pi / 8 for k in range(9)]]
    poly = [P(0, -w * 0.35), P(L * 0.35, -w / 2), P(tipc, -r)] + arc + [P(tipc, r), P(L * 0.35, w * 0.45), P(0, w * 0.35)]
    m = Image.new('L', (W * 4, H * 4)); ImageDraw.Draw(m).polygon([(a_ * 4 + 2, b_ * 4 + 2) for a_, b_ in poly], fill=255)
    m = m.resize((W, H), Image.BOX); mp = m.load()
    return {(x, y) for x in range(W) for y in range(H) if mp[x, y] > 110}


def hawksbill_turtle(f):
    """Khoi 27 Nov: 'the turtle swims at a slant' then 'the turtle still is not right' - rebuilt on the house shapes, level, side on:
    the carapace a smooth low DOME from outline() (highest a little before the middle, its front rounding down over the neck, the rear
    lower), the cream plastron band under it, the head on a short neck with the hooked beak, the long FRONT FLIPPER a paddle from the
    shoulder that rows (back / up / back / down), the far front flipper a step behind it, the small rear flipper steering"""
    W, H = 72, 34
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ang = (28, -38, 28, 70)[f]
    skin, plate, edge = (70, 28, 84), (36, 22, 58), C(72, 26, 84)
    def flipper(pts, seed, dark=0):
        cr = part(W, H, pts)
        flecks = sprinkle(pts, 5, seed)
        return shade_part(cr, lambda x, y, u, v: (plate[0] + 4 - dark, plate[1], plate[2]),
                          marks=[(flecks, dict(fixed=darken_lab(edge, dark + 6, 1.0)))], belly=(-1,))
    # back to front: far front flipper, rear flipper, plastron/body, head, shell, near front flipper
    far = paddle(W, H, (47, 20), 15, 5, ang + 14)
    im.alpha_composite(darken_im(flipper(far, 3), 10))
    rear = paddle(W, H, (19, 20), 9, 4, (18, 10, 18, 26)[f])
    im.alpha_composite(flipper(rear, 5))
    body = set()
    for x in range(17, 52):
        for y in range(18, 22 - (1 if x < 21 or x > 48 else 0)): body.add((x, y))
    im.alpha_composite(shade_part(part(W, H, body), lambda x, y, u, v: skin, belly=(-1,)))
    hcr = Creature(W, H)
    outline(hcr, 50, 64, top=[(0, 15.6), (0.35, 14.6), (0.7, 13.4), (0.9, 13.6), (1, 15)],
            bot=[(0, 20.4), (0.35, 19.6), (0.7, 18.8), (0.9, 18), (1, 16.8)])
    hpts = [(x, y) for x in hcr.prof for y in range(hcr.prof[x][0], hcr.prof[x][1] + 1)]
    im.alpha_composite(shade_part(hcr, lambda x, y, u, v: (64, 30, 80),
                                  marks=[(sprinkle([p for p in hpts if p[0] > 55], 3, 11), dict(fixed=C(*plate)))], belly=(-1,)))
    scr = Creature(W, H)
    outline(scr, 14, 53, top=[(0, 17), (0.08, 13.6), (0.25, 10.2), (0.5, 8.4), (0.68, 8.2), (0.84, 9.4), (0.95, 12.2), (1, 15.6)],
            bot=[(0, 18.2), (0.2, 18.8), (0.5, 19), (0.8, 18.8), (1, 18)])
    shell = [(x, y) for x in scr.prof for y in range(scr.prof[x][0], scr.prof[x][1] + 1)]
    seams = []
    for u, tilt in ((0.3, -1), (0.5, 0), (0.7, 1)):
        x0 = at(scr, u); t, b = scr.prof[x0]
        seams += [(x0 + int(round(tilt * (y - t) / max(1, b - t))), y) for y in range(t + 1, b - 1)]
    flames = []
    for u in (0.2, 0.4, 0.6, 0.8):
        x0 = at(scr, u); t, b = scr.prof[x0]
        for k in range(-2, 3):
            flames += [(x0 + k, y) for y in range(t + 1 + abs(k), t + 1 + abs(k) + max(1, (b - t) // 3))]
    rim = [(x, scr.prof[x][1]) for x in scr.prof]
    im.alpha_composite(shade_part(scr, lambda x, y, u, v: (46, 32, 62), top=(-1,), belly=(-1,),
                                  marks=[(flames, dict(fixed=C(62, 40, 72))), (sprinkle(shell, 9, 7), dict(dk=-3)),
                                         (seams, dict(dk=-2)), (rim, dict(fixed=C(66, 32, 74)))]))
    px = im.load()
    for x in range(14, 21):                                                                         # the serrated rear rim
        if x % 2 == 0:
            b = scr.prof[x][1]
            if b + 1 < H and not px[x, b + 1][3]: px[x, b + 1] = A(C(56, 30, 70))
    for (x, y) in ((65, 15), (65, 16), (64, 17)):                                                   # the hooked hawk beak
        if not px[x, y][3]: px[x, y] = A(C(56, 22, 75))
    near = paddle(W, H, (48, 19), 19, 6, ang)
    im.alpha_composite(flipper(near, 1))
    clear_eye(im, 61, 15, C(74, 30, 84))
    return im


# ------------------------------------------------------------------------------------------------ humphead (Napoleon) wrasse 56x26
# napoleon_01 (+ _02 / _05 / _12): a huge wrasse, a bulging forehead and THICK LIPS; muted blue-green, every scale crossed by a fine dark
# WAVY vertical line, the face a fine maze; two dark lines behind the eye; the soft dorsal and anal one mass with the body; the rounded
# tail darker with a pale yellow margin; the pectoral rows.
NP_FULL = [(185, 385), (200, 345), (222, 285), (250, 222), (285, 190), (330, 184), (375, 198), (450, 205), (550, 200), (650, 210), (720, 225),
           (770, 250), (795, 290), (800, 370), (760, 420), (700, 450), (620, 465), (500, 470), (400, 462), (330, 455), (270, 440),
           (220, 420), (190, 405)]
NP_BODY = [(185, 385), (200, 345), (222, 286), (250, 225), (285, 194), (330, 189), (378, 206), (500, 218), (600, 226), (700, 250), (790, 292),
           (800, 370), (720, 410), (620, 448), (500, 465), (400, 460), (330, 455), (270, 440), (220, 420), (190, 405)]
NP_TAIL = [(800, 285), (860, 245), (900, 250), (925, 300), (920, 360), (890, 385), (850, 395), (800, 375)]


def napoleon_wrasse(f):
    T = Trace(56, 26, NP_FULL, NP_TAIL, NP_BODY, flip=True, axis=level_axis(NP_BODY))
    S = Solid(T); cr = S.cr
    face = T.region([(185, 385), (230, 300), (300, 255), (370, 240), (380, 470), (190, 410)])
    lips = T.region([(176, 372), (222, 362), (232, 415), (186, 418)])
    V = solid_vol(S, solid_mat(S, (54, 18, 185), [(face, (58, 16, 175)), (lips, (70, 14, 120))]), rays=False)
    wavy = {(x, y) for (x, y) in (T.body | S.fins) if (x + (0, 0, 1, 1, 1, 0)[y % 6]) % 3 == 0 and (x, y) not in face}
    V.mark(wavy, dk=-1)
    V.mark({(x, y) for (x, y) in face if (x + 2 * y) % 7 == 0}, dk=-1)
    V.mark(line_px(T, (300, 330), (360, 325)) | line_px(T, (300, 345), (350, 342)), dk=-3)
    V.apply(); finish(cr)
    ex, ey = T.ipt(283, 332)
    fins = [S.tail(f, 0.5), fp.blade(cr, 0.6, 4, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(40, 16, 190), tip=C(74, 40, 95), tip_from=0.82, alpha=(240, 228), rays='lines', ray_axis='row'),
       dict(col=C(56, 16, 185), tip=C(62, 14, 185), rays='none', alpha=(230, 210)))
    flap_pectoral(cr, T.ipt(400, 400), 6, 4, C(60, 16, 185), f, a_in=0.6, root_w=2.4)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.62))
    clear_eye(im, ex, ey, C(66, 30, 90))
    S.soften(im)
    S.flutter(im, f, rear=0.5)
    return im


# ------------------------------------------------------------------------------------------------ bumphead parrotfish 48x30
# bumphead_04 (+ _01 / _07): the largest parrotfish, a big blunt BUMP on the forehead; muted blue-green, greener on the head, the front
# of the bump a pale pinkish band; the beak drawn closed (rule G); a small eye high on the head; scale edges in fine darker dots; the
# pectoral rows; a lunate tail.
# Khoi 27 Nov: 'the bumphead looks bent, as if its spine were crooked' (bumphead_04 swims bent) - the silhouette is now drawn on a
# straight axis (0-100 x 0-60 box, head right) after the photos' proportions: a deep oblong body, the forehead BUMP rising almost
# vertical over a blunt front, a lunate tail.
BP_FULL = [(10, 27), (22, 20), (32, 12), (48, 6), (62, 1), (74, -4), (84, -8), (92, -7), (98, -2), (102, 7), (103, 18), (101, 28),
           (96, 35), (92, 40), (94, 46), (90, 51),
           (78, 55), (60, 57), (44, 58), (32, 53), (22, 44), (10, 37)]
BP_BODY = [(10, 27), (22, 22), (34, 16), (48, 11), (62, 5), (74, -2), (84, -6), (92, -6), (98, -2), (102, 7), (103, 18), (101, 28),
           (96, 35), (92, 40), (94, 46), (90, 51),
           (78, 54), (60, 54), (46, 53), (32, 48), (22, 42), (10, 37)]
BP_TAIL = [(11, 26), (5, 20), (0, 13), (3, 24), (4, 32), (3, 40), (0, 51), (5, 43), (11, 38)]


def bumphead_parrotfish(f):
    T = Trace(48, 30, BP_FULL, BP_TAIL, BP_BODY, flip=False)
    S = Solid(T); cr = S.cr
    bump = T.region([(94, -5), (99, -1), (103, 8), (103, 19), (101, 28), (97, 33), (98, 20), (96, 6), (90, -4)])   # the pale hump front
    beak = T.region([(89, 39), (94, 38), (96, 46), (90, 51), (86, 47)])
    def mat(x, y, u, v):
        if (x, y) in beak: return (80, 10, 120)
        if (x, y) in bump: return (72, 18, 30)
        return (48, 27, 172) if u > 0.7 + ((x + y) % 2) * 0.04 else (46, 24, 182)
    V = solid_vol(S, mat)
    V.mark(volume.dots(cr, 0.14, 0.66, 0.18, 0.82, 3, 3, shape=((0, 0), (0, 1))), dk=-1)            # scale edges in rows
    V.apply(); finish(cr)
    ex, ey = T.ipt(86, 22)
    fins = [S.tail(f, 0.5), fp.blade(cr, 0.62, 4, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=C(48, 24, 185), tip=C(54, 22, 185), alpha=(240, 225), rays='lines', ray_axis='row'),
       dict(col=C(52, 22, 180), tip=C(58, 20, 180), rays='none', alpha=(230, 210)))
    flap_pectoral(cr, T.ipt(74, 36), 6, 4, C(56, 24, 175), f, a_in=0.6, root_w=2.4)
    im = cr.render(paired(cr, fins, f, pelvic_u=0.62))
    clear_eye(im, ex, ey, C(62, 24, 170))
    S.soften(im)
    S.flutter(im, f, rear=0.5)
    return im


# ------------------------------------------------------------------------------------------------ blacktip reef shark 72x24
# blacktip_07 (+ _02 / _06 / _09): a slim requiem shark, a short rounded snout; grey-brown above, white below with a pale band running
# back along the flank; the first dorsal, the pectorals and the lower tail lobe tipped jet BLACK, the second dorsal and the upper lobe
# edged black.  On the house shark (uc4 sand tiger): outline() body, the upper lobe in the body silhouette (shark_lobe), fp fins.
def blacktip_reef_shark(f):
    W, H = 72, 24
    cr = Creature(W, H)
    outline(cr, 18, 69, top=[(0, 12.4), (0.12, 11.4), (0.4, 9), (0.62, 8.2), (0.8, 8.6), (0.93, 10.2), (1, 12.2)],
            bot=[(0, 13.6), (0.14, 14.4), (0.42, 16), (0.7, 16), (0.88, 15), (0.97, 13.8), (1, 12.8)])
    lower = shark_lobe(cr, 15, 0.6, lower=6, sway=BEND[f] * 1.6, hb=5)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (84, 6, 75) if mixed_edge(x, y, u, v, 0.62) else (58, 12, 68))
    band = [(x, ypos(cr, x, 0.58) + (x // 5) % 2) for x in range(at(cr, 0.2), at(cr, 0.6))]
    V.mark(band, fixed=C(80, 6, 72))                                                                 # the pale flank band
    xs = sorted(cr.prof)[:2]
    V.mark([(x, y) for x in xs for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], fixed=C(16, 6, 260))   # black-edged upper lobe tip
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.36, C(44, 10, 70))
    m, blk = C(56, 12, 68), C(14, 6, 260)
    fins = [lower,
            fp.edge(cr, 0.55, 0.66, 7, 'triangle', lean=0.7, flut=FL[f] * 0.3),
            fp.edge(cr, 0.28, 0.33, 3, 'triangle', lean=0.6, flut=FL[f] * 0.3),
            fp.edge(cr, 0.24, 0.29, 2.5, 'triangle', up=False, lean=1.0, flut=-FL[f] * 0.3),
            fp.blade(cr, 0.76, 7, width=3, angle=40, flut=FL[f]),
            fp.blade(cr, 0.42, 3, width=2, angle=30, flut=-FL[f])]
    fx(fins, dict(col=m, tip=blk, tip_from=0.6, rays='none', alpha=(245, 235)),
       dict(col=m, tip=blk, tip_from=0.72, rays='none', alpha=(245, 235)),
       dict(col=m, tip=blk, tip_from=0.6, rays='none', alpha=(245, 235)),
       dict(col=m, tip=blk, tip_from=0.7, rays='none', alpha=(245, 235)),
       dict(col=m, tip=blk, tip_from=0.72, rays='none', alpha=(245, 235)),
       dict(col=m, tip=C(64, 10, 70), rays='none', alpha=(240, 228)))
    return cr.render(paired(cr, fins, f, pelvic=False))


# ------------------------------------------------------------------------------------------------ spotted eagle ray 72x30
# eagleray_03 / _04 (+ _05 / _09): seen side on like the house rays (bb whipray, cw thornback) - a FLAT DISC with a thick projecting
# head and duck-bill snout - but swimming: it flies, the wing tips beat up and down (mid / up / mid / down) while the disc stays still;
# the back blue-black with small WHITE SPOTS, the underside white; a very long thin black WHIP tail trailing, its tip swaying.
def spotted_eagle_ray(f):
    W, H = 72, 30
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cr = Creature(W, H)
    outline(cr, 26, 66, top=[(0, 16.6), (0.15, 15.2), (0.4, 13.8), (0.62, 13.2), (0.8, 13.6), (0.9, 14.2), (0.96, 15), (1, 16.2)],
            bot=[(0, 17.6), (0.2, 18.6), (0.5, 19.2), (0.75, 19), (0.9, 18.4), (1, 17.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4, tail_steps=0)
    V.fill(lambda x, y, u, v: (86, 4, 230) if v > 0.55 else (26, 12, 255))
    V.mark(sprinkle([(x, y) for x in cr.prof for y in range(cr.prof[x][0] + 1, cr.prof[x][0] + 3) if x % 2 == 0], 4, 31),
           fixed=C(78, 6, 230))
    V.apply(); finish(cr)
    # TWO WINGS (Khoi 27 Nov: 'frame 0 and the animation do not show its two wings'): both beat together.  Side on, a raised wing
    # turns its white UNDERSIDE to us when it is the near one and its spotted BACK when it is the far one; lowered, the other way
    # round.  The far wing is drawn behind the body, a step back and a little smaller; the near wing in front.  Frame 0 / 2: the
    # wings half up (the glide pose, both clearly seen), 1: high, 3: down below the body.
    yb = 15.5
    up = (-7, -12, -7, 7)[f]
    def wing_px(root0, root1, tip, k=1.0):
        poly = [root0, root1, (tip[0], root0[1] + (tip[1] - root0[1]) * k)]
        m = Image.new('L', (W * 4, H * 4)); ImageDraw.Draw(m).polygon([(a * 4 + 2, b * 4 + 2) for a, b in poly], fill=255)
        m = m.resize((W, H), Image.BOX); mp = m.load()
        return {(x, y) for x in range(W) for y in range(H) if mp[x, y] > 110}
    farp = wing_px((42, yb - 1.5), (62, yb - 2), (53, yb + up - (1 if up < 0 else -1)), 0.9)
    nearp = wing_px((34, yb + 0.5), (54, yb), (40, yb + up))
    dark_side = lambda pts: shade_part(part(W, H, pts), lambda x, y, u, v: (24, 12, 255), top=(-1,), belly=(-1,),
                                       marks=[(sprinkle(pts, 8, 41), dict(fixed=C(78, 6, 230)))])
    pale_side = lambda pts: shade_part(part(W, H, pts), lambda x, y, u, v: (86, 4, 230), top=(-1,), belly=(-1,))
    raised = up < 0
    far_im = darken_im(dark_side(farp) if raised else pale_side(farp), 8)
    near_im = pale_side(nearp) if raised else dark_side(nearp)
    body = cr.render([])
    im.alpha_composite(far_im); im.alpha_composite(body); im.alpha_composite(near_im)
    px = im.load()
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for k, x in enumerate(range(cr.x0 - 1, 0, -1)):                                                 # the whip tail
        y = yc + int(round(0.04 * k + (0.8 * math.sin(k / 8.0 + RIP[f]) if k > 12 else 0)))
        if 0 <= y < H and not px[x, y][3]: px[x, y] = A(C(20, 8, 255), 245 if k < 28 else 210)
    t, b = cr.prof[cr.x1]
    for (x, y) in ((cr.x1 + 1, b - 1), (cr.x1 + 2, b - 1), (cr.x1 + 1, b)):                         # the duck-bill snout
        if 0 <= x < W and not px[x, y][3]: px[x, y] = A(C(70, 8, 240))
    xe = at(cr, 0.9); clear_eye(im, xe, cr.prof[xe][0] + 1, C(70, 8, 240))
    return im


SPECIES = {
    'ce_hawksbill_turtle_swim_72x34_4f.png': (hawksbill_turtle, 72, 34, 1),
    'ce_napoleon_wrasse_swim_56x26_4f.png': (napoleon_wrasse, 56, 26, 1),
    'ce_bumphead_parrotfish_swim_48x30_4f.png': (bumphead_parrotfish, 48, 30, 1),
    'ce_blacktip_reef_shark_swim_72x24_4f.png': (blacktip_reef_shark, 72, 24, 1),
    'ce_spotted_eagle_ray_swim_72x30_4f.png': (spotted_eagle_ray, 72, 30, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
