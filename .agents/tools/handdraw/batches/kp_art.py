"""kp_art - koi pond fancy goldfish drawn BY HAND as a pixel artist would (Khoi, 29 Nov 2026: the parametric bodies kept missing;
"đóng vai 1 họa sĩ 2d pixel art").  Each sprite is painted over its photo pixelised to the sprite size (underlay.py, Claude
outputs/pipeline_study/round/ul_*.png): the body silhouette is written column by column (top / bottom row of every column, chosen
for clean pixel arcs: runs that lengthen toward the flat of a curve, no lone steps), the colour zones and marks by hand, the fins as
hand-placed polygons whose tips move per frame (A-B-A-C).  Rendering stays the house one (Vol rows, per-pixel outline, fins_v2
colour / rays / rim), so the style matches the other biomes.
Rules learnt here: the belly rounds off and lifts BEFORE the tail - a narrow peduncle (4-6 px) is left between the body and the
tail, the anal fins hang under the rear belly clear of the tail's lower lobe; the back curve flows into the upper tail lobe."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from kp_common import fin_fx, blob, ragged
from PIL import Image, ImageDraw

MOVE = (0, 1, 0, -1)                      # A-B-A-C: frame 2 = frame 0


def body_cols(cr, x0, cols):
    """the silhouette, hand-written: cols = [(top, bottom), ...] for x = x0, x0+1, ..."""
    cr.prof = {x0 + i: (t, b) for i, (t, b) in enumerate(cols)}
    cr.x0, cr.x1 = x0, x0 + len(cols) - 1


def fin(cr, f, pts, amp=1.0):
    """a hand-placed fin: pts = [(x, y, w), ...] - w (0 root .. 1 tip) is how much the vertex follows the frame's flutter
    (up 1 on frame 1, down 1 on frame 3, times amp)"""
    d = MOVE[f] * amp
    poly = [(x, y - w * d) for x, y, w in pts]
    m = Image.new('L', (cr.w, cr.h), 0); ImageDraw.Draw(m).polygon([(round(x), round(y)) for x, y in poly], fill=255, outline=255)
    p = m.load()
    return dict(px={(x, y): 1.0 for y in range(cr.h) for x in range(cr.w) if p[x, y] and (x, y) not in cr.body}, col=(0, 0, 0))


# ---------------------------------------------------------------- ryukin 46x32
# underlay ryu_c13 (shape: the deep hunched body, the hump at mid-body, the small pointed head) and ryu_02 (colour: red, the lower
# third white from the chin to the belly).  Body 26 px (x 20..45), 20 px deep; the peduncle 6 px (x 20-21); the belly's lowest run
# x 31-36, then it lifts in 1 px steps to the peduncle so the anal fins hang free under it.
RYU_TOP = {20: 14, 21: 14, 22: 13, 23: 12, 24: 11, 25: 10, 26: 9, 27: 9, 28: 8, 29: 8, 30: 7, 31: 7, 32: 7, 33: 6, 34: 6, 35: 6, 36: 6,
           37: 6, 38: 7, 39: 7, 40: 8, 41: 9, 42: 10, 43: 11, 44: 13, 45: 15}
# runs along the back: 2 at the peduncle (concave), 1-1-1 up the steep middle, then 2-2-3 and a 5 px crown (convex): an S, not a facet
RYU_BOT = {20: 19, 21: 19, 22: 19, 23: 19, 24: 19, 25: 19, 26: 20, 27: 22, 28: 23, 29: 24, 30: 25, 31: 25, 32: 26, 33: 26, 34: 26,
           35: 26, 36: 26, 37: 26, 38: 25, 39: 25, 40: 24, 41: 23, 42: 22, 43: 21, 44: 19, 45: 17}
# the POT BELLY (ryu_c13 / ryu_02): the chest drops steeply right behind the mouth (2-2 then single steps), the belly hangs in a
# round 6 px bottom just behind mid-body, then lifts steeply (1-1-1-2) into a 6 px neck under the peduncle: a ball with the head on
# its top-front, not a lemon with a gentle chin
RYU_COLS = [(RYU_TOP[x], RYU_BOT[x]) for x in range(20, 46)]
RYU_WHITE = {45: 17, 44: 18, 43: 19, 42: 19, 41: 20, 40: 20, 39: 20, 38: 21, 37: 21, 36: 21, 35: 22, 34: 22, 33: 22, 32: 23, 31: 23, 30: 24, 29: 24}
# the white wraps the chin, runs back level, then curves down and ends on the keel (a taper, not a slant stripe)


def ryukin(f):
    W, H = 46, 32
    cr = Creature(W, H)
    body_cols(cr, 20, RYU_COLS)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        wb = RYU_WHITE.get(x)
        if wb is not None and y >= wb: return (90, 6, 60)                                           # the white belly, ending at the keel
        return (50, 64, 38)
    V.fill(col)
    gill = [(39, y) for y in range(10, 18)] + [(38, 18), (38, 19)]                               # gill cover: a soft arc, bowed back
    V.mark(gill, dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.24, C(64, 40, 45))
    fins = [
        fin(cr, f, [(21, 14, 0), (18, 12, .2), (15, 10, .4), (12, 8, .6), (8, 7, .8), (5, 7, .9), (3, 8, 1), (1, 10, 1), (1, 12, 1),
                    (2, 14, 1), (5, 15, .9), (9, 16, .7), (12, 17, .5), (14, 18, .4), (21, 18, 0)]),                  # upper lobe: one broad arch
        fin(cr, f, [(21, 17, 0), (14, 18, .4), (12, 18, .5), (9, 19, .6), (5, 21, .8), (2, 24, .9), (1, 27, 1), (2, 29, 1), (4, 30, 1),
                    (8, 29, .9), (12, 26, .7), (15, 23, .5), (18, 21, .3), (21, 20, 0)]),                             # lower lobe, longer, hanging
        fin(cr, f, [(36, 6, 0), (35, 3, .4), (34, 1, .7), (33, 0, 1), (31, 0, 1), (28, 1, 1), (25, 3, 1), (22, 6, 1), (21, 8, 1),
                    (24, 8, .6), (27, 8, .3), (30, 7, .1), (33, 6, 0)], amp=0.6),                                     # dorsal
        fin(cr, f, [(38, 25, 0), (37, 28, .4), (35, 30, .8), (33, 31, 1), (31, 31, 1), (32, 29, .6), (34, 27, .3), (35, 26, 0)], amp=-0.8),
        fin(cr, f, [(29, 24, 0), (28, 27, .4), (26, 29, .8), (23, 30, 1), (21, 29, 1), (22, 27, .6), (24, 23, .3), (26, 20, 0)], amp=-0.8),
        fin(cr, f, [(42, 21, 0), (41, 24, .5), (40, 27, 1), (38, 28, 1), (39, 25, .5), (40, 22, 0)], amp=-0.6),
    ]
    fin_fx(fins, C(58, 56, 40), C(80, 30, 28), rim=C(52, 60, 36), alpha=(222, 150), tip_from=0.6)
    return cr.render(fins)


# ---------------------------------------------------------------- ranchu 40x28
# underlay ran_c00 (shape: NO dorsal, the back one broad arch, flat on top, the blunt rounded face, the belly deepest at mid-body)
# and ran_03 (colour: orange-yellow body, the head red).  Body 26 px (x 12..37), 17 px deep; the peduncle 5 px (x 12-13) set a
# little LOW (the ranchu holds its tail down); the short twin tail, the anal fins under the rear belly.
RAN_TOP = [13, 12, 11, 10, 9, 8, 7, 7, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 7, 8, 9, 10, 11]
RAN_BOT = [17, 17, 17, 17, 17, 17, 17, 18, 20, 21, 22, 22, 23, 23, 23, 23, 23, 23, 23, 22, 22, 21, 20, 19, 17, 15]
# the ranchu's POT BELLY (ran_c00 / ran_03): a deep round underside from just behind the head to the anal fins - the chest drops
# steeply behind the mouth (2-2-1-1), a 7 px round bottom, then a steep lift (2-1-1) into the 7 px neck; the face over the belly
RAN_COLS = list(zip(RAN_TOP, RAN_BOT))


def ranchu(f):
    W, H = 40, 28
    cr = Creature(W, H)
    body_cols(cr, 12, RAN_COLS)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        hx = 30 + (0, 1, 0, -1, 1, 0, 0)[y % 7] + max(0, y - 16) // 2                             # the red head: a curved, broken edge
        if x > hx: return (50, 62, 38)
        if x == hx: return (58, 62, 48)
        return (84, 36, 80) if v > 0.8 else (76, 52, 72)
    V.fill(col)
    lumps = [(33, 7), (35, 8), (34, 10), (36, 11), (32, 9), (35, 13)]                                 # the hood: a few soft lumps
    V.mark(lumps, dk=1); V.mark([(x + 1, y + 1) for x, y in lumps], dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.52, C(62, 40, 45))
    fins = [
        fin(cr, f, [(13, 12, 0), (11, 10, .3), (8, 9, .6), (5, 9, .8), (3, 10, 1), (2, 12, 1), (3, 14, 1), (6, 15, .7), (10, 15, .3),
                    (13, 15, 0)]),                                                                                  # upper lobe: short, broad
        fin(cr, f, [(13, 15, 0), (10, 17, .3), (7, 18, .6), (4, 20, .8), (3, 22, 1), (4, 24, 1), (6, 24, 1), (9, 22, .6), (11, 19, .3),
                    (13, 17, 0)]),                                                                                  # lower lobe, held low
        fin(cr, f, [(28, 23, 0), (29, 25, .5), (28, 27, 1), (26, 27, 1), (25, 26, 1), (25, 24, .5), (27, 23, 0)], amp=-0.8),  # pelvic: a fan
        fin(cr, f, [(19, 18, 0), (21, 21, .5), (20, 24, 1), (18, 25, 1), (16, 24, 1), (16, 21, .5), (18, 18, 0)], amp=-0.8),  # anal: a fan
        fin(cr, f, [(33, 19, 0), (33, 22, .5), (31, 24, 1), (30, 24, 1), (31, 21, .5), (31, 19, 0)], amp=-0.6),               # pectoral
    ]
    fin_fx(fins, C(82, 32, 75), C(90, 14, 80), rim=C(74, 40, 70), alpha=(214, 160))
    return cr.render(fins)


SPECIES = {'kp_ryukin_swim_46x32_4f.png': (ryukin, 46, 32, 1), 'kp_ranchu_swim_40x28_4f.png': (ranchu, 40, 28, 1)}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT
    out = os.environ.get('ART_OUT', os.path.join(OUT, 'art'))
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
