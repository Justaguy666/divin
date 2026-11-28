"""Remake v3, cold seep batch 7 (floor species, 'move' sheets: rows move + idle): white whelk, deep-sea octopus, giant sea spider,
methane ice worm, sea pig, fragile pink urchin, Dover sole, blind lobster.  The mussel, clam and anemone went to the README reserve
list (no sessile class yet); the isopod (already in uc) became the ice worm; the sea pig, urchin, Dover sole and blind lobster are
Khoi's picks (26 Nov, roster 41).  Each its own build (rule A): the whelk an INFLATED white shell with a bulbous apex and SPIRAL
ridges (not the cw cone whelk); the octopus front-on, a WARTY pink-purple dome over a reddish web and curled arms; the sea spider a
tiny trunk on eight gothic-arch STILT legs; the ice worm a pink segmented tube with pale bristle tufts; the sea pig a plump
lilac sausage on stubby tube-foot legs with two dorsal 'ears'; the urchin a flat pink dome bristling with short spines; the Dover
sole a slimy brown flatfish lying flat, a small round head (not the cw halibut's long one); the blind lobster a FLAT orange
lobster with long SLENDER claws and a serrated carapace edge.  No mouths (rule G).
Photos: Wikimedia Commons - NOAA Okeanos / MBARI / NOAA Photo Library, Smithsonian, YPM, NHM London, Senckenberg, Théel 1882
(Scotoplanes), Fisher (whelk), NOAA/NASA (ice worm) (26 Nov 2026); refs in Claude outputs/pipeline_study/refs_sp7.
usage: python remake_v3_sp7.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
from sp_c import line
import finpoly as fp
from remake_v3_cs8 import gait
from remake_v3_cs7 import amp
from remake_v3_fs2 import fx
from remake_v3_ms5 import ripple
from remake_v3_cw7 import shade_blob, ellipse

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)
SW = [0, 1, 0, -1]


def _floor(im):
    W, H = im.size; bb = im.getbbox()
    if bb and bb[3] < H:
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(im, (0, H - bb[3])); return out
    return im


def put(px, W, H, x, y, c, a=255):
    if 0 <= x < W and 0 <= y < H: px[x, y] = A(c, a)


# ------------------------------------------------------------------------------------------------ white whelk 30x16
# photos / description (Neptunea amianta: a large, THIN, WHITE shell of six whorls with an inflated, BULBOUS apex and close-set
# SPIRAL ridges, a yellowish-brown skin in life - MBARI DSG, Dall 1890; the build from N. pribiloffensis photos): an INFLATED body
# whorl with the spire stepping up and back, a short siphonal canal at the front; a pale cream FOOT gliding under it, a raised
# SIPHON and two small tentacles with eyes.  move: the foot glides (its front reaches and pulls); idle: the siphon sways.
def white_whelk(f, md='move'):
    """v2 (first try read as a bowl): a TALL inflated body whorl, the spire whorls stepping clearly UP and BACK to a bulbous apex,
    the foot directly under the shell"""
    W, H = 30, 16
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    st, tw = gait(f, md)
    foot, footd = C(84, 14, 50), C(70, 16, 45)
    fx1 = 25 + max(st, 0)
    for x in range(8, fx1):                                                                          # the foot, gliding
        put(px, W, H, x, H - 2, foot); put(px, W, H, x, H - 1, footd)
    for (x, y, c) in ((fx1, H - 2, foot), (fx1 + 1, H - 3, foot), (fx1 + 1, H - 2, footd), (fx1 + 2, H - 4, foot)):   # head + tentacle
        put(px, W, H, x, y, c)
    put(px, W, H, fx1, H - 3, EYE_K)
    pal = (C(92, 6, 80), C(82, 10, 75), C(68, 14, 70)); ol = C(46, 14, 65)
    for (cx, cy, rx, ry) in ((3.6, 3.0, 1.6, 1.5), (6.2, 4.6, 2.4, 2.1), (9.6, 6.4, 3.6, 3.0), (15, 9.2, 6.8, 5.6)):
        shade_blob(px, ellipse(cx, cy, rx, ry), pal, ol)
    body = set(ellipse(15, 9.2, 6.0, 4.8))
    for y in (7, 9, 11, 13):                                                                         # spiral ridges
        for x in range(10, 22):
            if (x, y) in body and px[x, y][3]: px[x, y] = A(C(74, 12, 72))
    for (x, y, c) in ((20, 13, C(56, 20, 50)), (21, 13, C(56, 20, 50)), (22, 12, C(80, 12, 75)), (23, 12, C(80, 12, 75)), (24, 11, ol)):
        put(px, W, H, x, y, c)                                                                       # aperture + siphonal canal
    sw = tw if md != 'move' else 0
    for p in line((21, 6), (25 + sw, 3)): put(px, W, H, p[0], p[1], foot)                            # the siphon
    put(px, W, H, 26 + sw, 3, footd)
    return _floor(im)


# ------------------------------------------------------------------------------------------------ deep-sea octopus 38x26
# photos (Graneledone boreopacifica; NOAA Okeanos, MBARI): v2 (Khoi 26 Nov: take the approved uc common octopus as the reference) -
# the uc octopus pose and animation (mantle up and back, the eye on the head side, the arms spread on the mud), re-coloured and
# re-marked for this species: a PINK-PURPLE mantle a step taller and covered in pale WARTS (one wart per few px, its mark), a REDDISH
# WEB at the arm bases, GREY-VIOLET arms, a pale eye; the v3 shading of the uc sheet (per-run ramp, darker outline) is kept by
# carrying each pixel's lightness offset over to the new colours.
UC_OCTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'assets', 'creatures', 'special',
                       'underwater_cave', 'uc_common_octopus_move_38x26_4f.png')


def deep_sea_octopus(f, md='move'):
    """v3 own build on tentacle.py, 3rd pass (Khoi 27 Nov: the 2nd pass leaned on a top-down photo and grew two heads).  Side
    views granv_04 / gran_21 / gran_22 / bathy_23 (Graneledone, Bathypolypus): ONE soft egg-shaped body lying low and long - the
    mantle behind, the head in front - pale PINK with scattered white WARTS; a BIG round BLACK EYE high on the head with a pale
    rim and a small horn above it; thick olive-tan ARMS with white suckers leave from under the head and end in TIGHT COILS - one
    raised in front of the head like a question mark, the others along the floor.  move: the arms sway (A-B-A-C, more toward the
    tips); idle: the raised arm nods, the coils tighten.  The body never moves."""
    from tentacle import Soft, sway, house_body
    from volume import dots
    W, H = 38, 26
    # 5th pass (Khoi 27 Nov): the body is rendered by the game's own volume + outline (house_body: Vol rows, finish), the arms in
    # the same values (base = the lightest broad tone, the underside one and two steps down, the house dark outline, suckers one
    # step up), and ALL arms move together each frame like the uc octopus (one phase, more toward the tips), not each its own way
    mat = (52, 30, 0)
    ramp = (0, 0, -7, -14)
    mats = {'arm': (48, 30, 356), 'far': (40, 26, 356), 'sucker': (55, 26, 0)}
    mv = md == 'move'

    def sw(pts, a=0.7, floor=False):
        q = sway(pts, f, a if mv else a * 0.35, 1)
        return q[:-1] + [(q[-1][0], pts[-1][1])] if floor else q                                     # a floor arm keeps its tip down
    back = Soft(W, H, mats, ramp=ramp, out_l=-24)
    back.arm('far', sw([(17, 18.6), (15, 19.6), (11.5, 21), (8.5, 21.2)]), 2.2, 1.6, ('small', (0, -1)), suckers=None)
    back.arm('far', sw([(21, 18.6), (23, 19.6), (26.5, 21), (29.5, 21.2)]), 2.2, 1.6, ('small', (0, -1)), suckers=None)

    def marks(cr, V):
        V.mark([p for p in dots(cr, 0.05, 0.95, 0.1, 0.85, 3, 3, jit=1, seed=44)], dk=1)              # the warts, a step lighter,
                                                                                                    # all over (Khoi: the lower head too)
    cr = house_body(W, H, [(25.8, 21), (24, 17.6), (25.2, 14.4), (23.8, 11.2), (20.8, 10.2), (19.4, 6.4), (15.6, 3.6), (11, 3.6),
                           (7.6, 5.8), (6.6, 9.4), (8.2, 12.8), (11.8, 15.2), (14.4, 17.4), (13, 21), (19.2, 22)], mat,   # lower head
                                                                                                    # a little narrower (Khoi)
                    marks=marks, eye=(22, 12, C(74, 26, 20)), belly=(-2, -1, -1), frac=0.22)   # Khoi: no banded lower head
    front = Soft(W, H, mats, ramp=ramp, out_l=-24)
    front.arm('arm', sw([(14, 19.4), (12.5, 20.8), (9.5, 23.8), (6.5, 24.9)], floor=True), 3.0, 2.0, ('big', (0, -1)))
    front.arm('arm', sw([(19, 20.2), (19.6, 21.8), (20.8, 24.2), (23.5, 24.9)], 0.4, floor=True), 3.0, 2.0, ('small', (0, -1)))
    front.arm('arm', sw([(23.5, 19.4), (25, 20.8), (28, 23.8), (31, 24.9)], floor=True), 3.0, 2.0, ('big', (0, -1)))
    front.arm('arm', sw([(23.6, 18.4), (26, 18.6), (30, 18.2), (31.8, 14.6), (31.2, 11)], 0.9), 2.8, 2.0, ('big', (-1, 0)))
    body_px = set(cr.body)
    im = back.render(attach=body_px); im.alpha_composite(cr.render([])); im.alpha_composite(front.render(attach=body_px))   # joined
    return im


# ------------------------------------------------------------------------------------------------ giant sea spider 38x22
# photos (Colossendeis colossea; Smithsonian, Yale Peabody): a TINY slim trunk carried HIGH between EIGHT enormous thin legs that
# rise to high 'gothic arch' knees and come down far out on the mud; a long PROBOSCIS hanging down-forward from the front; ORANGE
# to brick red, the far legs darker.  move: high stepping - legs lift in alternating sets; idle: the proboscis twitches.
def giant_sea_spider(f, md='move'):
    W, H = 38, 22
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    st, tw = gait(f, md)
    near, far, body, bodyd = C(60, 50, 45), C(40, 40, 40), C(62, 52, 45), C(48, 50, 42)
    yb = 9
    hips = [17, 19, 21, 23]
    knees = [(10, 2), (15, 1), (24, 1), (29, 2)]
    feet = [(2, H - 1), (11, H - 1), (27, H - 1), (36, H - 1)]
    for layer, col, off in (('far', far, 1), ('near', near, 0)):
        for i in range(4):
            lift = 1 if (md == 'move' and ((i + (layer == 'far')) % 2 == f % 2) and f in (1, 3)) else 0
            hx = hips[i]; kx, ky = knees[i]; fx_, fy = feet[i]
            kx += off * (1 if i < 2 else -1); fx_ += off * (2 if i < 2 else -2)
            for p in line((hx, yb), (kx, ky - lift)) + line((kx, ky - lift), (fx_, fy - lift))[1:]:
                put(px, W, H, p[0], p[1], col)
    for x in range(16, 25):                                                                          # the slim trunk
        put(px, W, H, x, yb - 1, body); put(px, W, H, x, yb, bodyd)
    for x in (17, 19, 21, 23): put(px, W, H, x, yb + 1, bodyd)                                     # segment lobes
    put(px, W, H, 22, yb - 2, body); put(px, W, H, 22, yb - 3, EYE_K)                                # the eye tubercle
    pr = [(25, yb), (26, yb + 1), (27, yb + 2), (28, yb + 3), (28 + (tw if md == 'idle' else 0), yb + 4)]   # the proboscis
    for (x, y) in pr: put(px, W, H, x, y, body); put(px, W, H, x - 1, y + 1, bodyd)
    for x in range(13, 16): put(px, W, H, x, yb, bodyd)                                             # the abdomen stub
    return im


# ------------------------------------------------------------------------------------------------ methane ice worm 30x10
# photos (Hesiocaeca methanicola; NOAA, NASA SEM): a small PINK-RED bristle worm, flattened, of many SEGMENTS, each with a pale
# PARAPODIUM carrying a TUFT of long whitish bristles on both sides; a small head with short tentacles and eyes; it lives burrowed
# in the methane ice.  Static body, the parapodia beat in a wave (A-B-A-C), slower in idle.
def methane_ice_worm(f, md='move'):
    W, H = 30, 10
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    body, bodyl, bodyd, ol = C(54, 52, 15), C(64, 44, 20), C(44, 50, 12), C(32, 40, 12)
    bri, brid = C(88, 10, 60), C(72, 14, 50)
    x0, x1, yt = 3, 25, 4
    ph = [0, 1, 0, -1][f] * (1 if md == 'move' else 0.5)
    for x in range(x0, x1 + 1):                                                                      # the segmented body, 3 px deep
        th = 3 if x0 + 1 < x < x1 - 1 else 2
        y0 = yt + (3 - th) // 2
        for k in range(th):
            c = ol if k == th - 1 else (bodyl if k == 0 else body)
            if x % 2 == 0 and k == 1: c = bodyd                                                      # segment grooves
            put(px, W, H, x, y0 + k, c)
    for x in range(x0 + 1, x1 - 1, 2):                                                               # parapodia + bristle tufts
        k = int(round(math.sin((x - x0) * 0.6 + ph * 1.6)))
        put(px, W, H, x - 1 + k, yt - 1, bri); put(px, W, H, x - 1 + k * 2, yt - 2, brid, 200)
        put(px, W, H, x - 1 - k, yt + 3, bri); put(px, W, H, x - 1 - k * 2, yt + 4, brid, 200)
    put(px, W, H, x1 + 1, yt + 1, body); put(px, W, H, x1 + 2, yt, bodyl); put(px, W, H, x1 + 2, yt + 2, bodyl)   # head tentacles
    put(px, W, H, x1 - 1, yt, EYE_K)
    return _floor(im)


# ------------------------------------------------------------------------------------------------ sea pig 34x18
# photos (Scotoplanes globosa; Théel 1882 plates, MBARI / NOAA): a PLUMP translucent LILAC-PINK sausage walking on 5-7 pairs of
# STUBBY TUBE-FOOT LEGS; two long dorsal papillae ('EARS') rising from the front of the back, curving forward; a ring of small
# feeding tentacles at the front-bottom.  move: the legs step in a wave, the ears sway; idle: the ears sway.
def sea_pig(f, md='move'):
    W, H = 34, 18
    cr = Creature(W, H)
    outline(cr, 4, 29, top=[(0, 10.4), (0.15, 8), (0.4, 6.8), (0.7, 6.6), (0.9, 7.4), (1, 9.4)],
            bot=[(0, 12.4), (0.2, 13.6), (0.5, 14), (0.8, 13.6), (1, 12)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (80, 18, 330) if v < 0.5 else (72, 22, 330))
    V.mark(dots(cr, 0.1, 0.9, 0.15, 0.7, 5, 3, jit=1, seed=372), dk=-2)
    V.apply(); finish(cr)
    st, tw = gait(f, md)
    leg, legd = A(C(78, 18, 330), 235), A(C(66, 22, 330), 235)
    for i, u in enumerate((0.12, 0.26, 0.4, 0.54, 0.68, 0.82)):                                     # stubby tube-foot legs
        x = at(cr, u); b = cr.prof[x][1]; d = st if i % 2 == 0 else -st
        for y in range(b + 1, H):
            cr.extra.append((x + (d if y == H - 1 else 0), y, leg if y < H - 1 else legd))
    sw = SW[f]
    for k, (u, h) in enumerate(((0.8, 5), (0.7, 4))):                                                # the two dorsal 'ears'
        x = at(cr, u); t = cr.prof[x][0]
        for j in range(1, h + 1):
            cr.extra.append((x + (j * (1 + (sw if k == 0 else -sw)) // 3), t - j, A(C(82, 16, 330), 235)))
    xf = cr.x1                                                                                        # the front tentacle ring
    for (dx, dy) in ((1, 0), (1, 2), (2, 1), (1, 3)): cr.extra.append((xf + dx, cr.prof[xf][1] - 3 + dy, A(C(62, 26, 340))))
    xe = at(cr, 0.92); cr.eye = None
    return _floor(cr.render([]))


# ------------------------------------------------------------------------------------------------ fragile pink urchin 24x16
# photos (Strongylocentrotus fragilis; NOAA Okeanos, Olympic Coast NMS): a FLATTENED dome, PINK to rose-lilac, bristling all round
# with SHORT spines with paler tips; it walks slowly on its tube feet.  move: the spines tilt in alternating rows; idle: a slower
# shimmer.
def fragile_pink_urchin(f, md='move'):
    W, H = 24, 16
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    cx, cy, rx, ry = 11.5, 13.0, 6.6, 5.0
    test = [(x, y) for (x, y) in ellipse(cx, cy, rx, ry) if y <= H - 2]
    shade_blob(px, test, (C(72, 34, 355), C(62, 36, 355), C(50, 34, 355)), C(36, 28, 355))
    for (x, y) in test:                                                                              # the spine bases (ambulacral rows)
        if (x * 3 + y) % 5 == 0 and px[x, y][3] and y < cy: px[x, y] = A(C(80, 26, 355))
    ph = [0, 1, 0, -1][f] * (1 if md == 'move' else 0.5)
    T = set(test); mx = (min(x for x, y in T) + max(x for x, y in T)) / 2.0                         # the test's true centre
    for k in range(25):                                                                              # dense fine spines all round
        ang = math.pi * (0.02 + 0.96 * k / 24)
        wob = 0.18 * ph * (1 if k % 2 else -1)
        dx, dy = -math.cos(ang), -math.sin(ang)
        r0 = 0.0
        while (int(round(mx + r0 * dx)), int(round(cy + r0 * dy * (ry / rx)))) in T: r0 += 0.25    # march to the rim
        ex, ey = mx + r0 * dx, cy + r0 * dy * (ry / rx)
        for r, c in ((1, C(72, 30, 355)), (2, C(80, 22, 355)), (3, C(86, 16, 355)), (4, C(92, 10, 355))):
            x = int(round(ex - r * math.cos(ang + wob))); y = int(round(ey - r * math.sin(ang + wob)))
            if y <= H - 2 and (px[x, y][3] == 0 or r == 1): put(px, W, H, x, y, c, 235 if r < 3 else 190)
    for x in range(5, 19, 3): put(px, W, H, x + (1 if (f % 2 and md == 'move') else 0), H - 1, C(60, 30, 355))   # tube feet
    return _floor(im)


# ------------------------------------------------------------------------------------------------ Dover sole 48x12
# photos (Microstomus pacificus; NOAA Photo Library, NOAA Fisheries): a SLIMY, soft, oval-ELONGATE flatfish lying FLAT on the mud,
# seen slightly from above; a SMALL ROUNDED head with both eyes on the right side (top), a tiny mouth; mid to dark BROWN with darker
# BLOTCHES and a slimy sheen; the dorsal and anal fins a fringe all round, a ROUNDED tail.  Body still, the fringe ripples.
def dover_sole(f, md='move'):
    W, H = 48, 12
    cr = Creature(W, H)
    outline(cr, 6, 44, top=[(0, 8.4), (0.15, 7.4), (0.4, 6.6), (0.7, 6.4), (0.88, 6.8), (0.97, 7.6), (1, 8.6)],
            bot=[(0, 9.4), (0.2, 10.2), (0.5, 10.6), (0.85, 10.4), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: (80, 6, 80) if y >= cr.prof[x][1] else (40, 18, 60))
    V.mark(dots(cr, 0.06, 0.86, 0.1, 0.7, 6, 3, shape=((0, 0), (1, 0), (0, 1)), jit=2, seed=373), fixed=C(28, 16, 60))   # blotches
    V.mark([(x, cr.prof[x][0] + 1) for x in range(at(cr, 0.2), at(cr, 0.8), 3)], fixed=C(56, 12, 65))   # slimy sheen
    V.apply(); finish(cr)
    for u in (0.95, 0.91):                                                                           # both eyes on top, near the head
        x = at(cr, u); t = cr.prof[x][0]
        cr.extra += [(x, t - 2, A(C(56, 16, 60))), (x, t - 1, A(EYE_K)), (x + 1, t - 1, A(C(70, 24, 70)))]
    k = 1.0 if md == 'move' else 0.5
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=amp(f, md)[0] * 0.3),
            ripple(cr, f, 0.04, 0.86, 2.0, 0.8 * k, waves=2.6)]
    fx(fins, dict(col=C(48, 16, 62), tip=C(56, 14, 62), alpha=(225, 205)), dict(col=C(50, 16, 62), tip=C(60, 12, 62), rays='lines', alpha=(225, 205)))
    return _floor(cr.render(fins))


# ------------------------------------------------------------------------------------------------ blind lobster 46x16
# photos (Polycheles typhlops; NHM London, NOAA, Senckenberg): a FLAT, broad lobster, the carapace edges SERRATED with small spines,
# ORANGE-PINK; the eyes REDUCED to small pale spots in notches at the front; the first legs are very LONG SLENDER CLAWS held
# forward low, with long thin fingers; a segmented abdomen with a dorsal keel and a TAIL FAN; thin walking legs.
def blind_lobster(f, md='move'):
    W, H = 46, 16
    st, tw = gait(f, md)
    cr = Creature(W, H)
    outline(cr, 6, 30, top=[(0, 9.6), (0.3, 8.4), (0.55, 7.4), (0.85, 7.2), (1, 8.2)],
            bot=[(0, 11.4), (0.3, 12), (0.55, 12.2), (0.85, 12), (1, 10.8)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (66, 34, 45) if v < 0.5 else (58, 38, 42))
    for u in (0.08, 0.16, 0.24, 0.32, 0.4): x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=-2)   # abdomen segments
    xg = at(cr, 0.5); V.mark([(xg, y) for y in range(cr.prof[xg][0] + 1, cr.prof[xg][1])], dk=-2)
    V.apply(); finish(cr)
    lt, md_c, dk, spn = A(C(70, 32, 45)), A(C(60, 36, 42)), A(C(46, 34, 40)), A(C(80, 22, 50))
    for x in range(at(cr, 0.52), cr.x1, 2): cr.extra.append((x, cr.prof[x][0] - 1, spn))             # serrated carapace edge
    for x in range(at(cr, 0.06), at(cr, 0.44), 4): cr.extra.append((x, cr.prof[x][0] - 1, A(C(66, 30, 45))))   # abdominal keel
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2                                                 # tail fan
    for i in range(4):
        for y in range(yc - 1 - i // 2, yc + 2 + i // 2): cr.extra.append((cr.x0 - 1 - i, y, A(C(64, 30, 45), 225)))
    t = cr.prof[cr.x1][0]
    cr.extra += [(cr.x1, t + 1, A(C(90, 16, 50))), (cr.x1 - 1, t + 1, A(C(40, 30, 40)))]               # reduced pale eye in a notch
    for p in line((cr.x1 + 1, t + 1), (W - 1, t - 4 - tw)):                                         # short antennae
        if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(C(68, 30, 45), 190)))
    lift = 1 if (md == 'idle' and f == 2) else 0
    b = cr.prof[cr.x1 - 2][1]
    path = line((cr.x1 - 2, b), (cr.x1 + 4, b + 1)) + line((cr.x1 + 4, b + 1), (W - 10, b - lift))[1:]   # the long slender claw
    for (x, y) in path: cr.extra += [(x, y, lt), (x, y + 1, md_c)]
    wx, wy = path[-1]
    for dx in range(1, 4): cr.extra += [(wx + dx, wy, lt), (wx + dx, wy + 1, md_c)]
    for dx in range(4, 10): cr.extra += [(wx + dx, wy - (1 if dx > 7 else 0), lt), (wx + dx, wy + 2 - (1 if dx > 7 else 0), dk)]   # long thin fingers
    for i, u in enumerate((0.8, 0.7, 0.6, 0.5)):                                                     # thin walking legs
        x = at(cr, u); bb = cr.prof[x][1]; d = st if i % 2 == 0 else -st
        for p in line((x, bb + 1), (x + 1, H - 3)) + line((x + 1, H - 3), (x + d, H - 1)):
            cr.extra.append((p[0], p[1], md_c))
    return _floor(cr.render([]))


SPECIES = {
    'sp_white_whelk_move_30x16_4f.png': (white_whelk, 30, 16, 2),
    'sp_deep_sea_octopus_move_38x26_4f.png': (deep_sea_octopus, 38, 26, 2),
    'sp_giant_sea_spider_move_38x22_4f.png': (giant_sea_spider, 38, 22, 2),
    'sp_methane_ice_worm_move_30x10_4f.png': (methane_ice_worm, 30, 10, 2),
    'sp_sea_pig_move_34x18_4f.png': (sea_pig, 34, 18, 2),
    'sp_fragile_pink_urchin_move_24x16_4f.png': (fragile_pink_urchin, 24, 16, 2),
    'sp_dover_sole_move_48x12_4f.png': (dover_sole, 48, 12, 2),
    'sp_blind_lobster_move_46x16_4f.png': (blind_lobster, 46, 16, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
