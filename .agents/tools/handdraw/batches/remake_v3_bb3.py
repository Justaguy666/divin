"""Remake v3, billabong batch 3 (medium fish): banded grunter, sooty grunter, spangled perch, primitive and seven-spot archerfish,
mouth almighty, bony bream.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape, pattern,
fins from photos (Wikimedia Commons / iNaturalist / FishBase, 26 Nov 2026).  Grunters / spangled perch (terapontids): a spiny
dorsal joined to a soft one, a slightly forked tail.  Archerfish: a STRAIGHT FLAT back from the pointed snout to a dorsal set far
back over the anal, a deep belly, big eyes; the two differ in build (lighter slim primitive, deeper spotted seven-spot).
Sizes: sooty grunter 52x32 -> 46x28 (budget), the rest trimmed a little.
usage: python remake_v3_bb3.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins
from remake_v3_fs2 import vbar, fx


def perch_fins(cr, f, sp=(0.46, 0.7, 4), so=(0.24, 0.46, 4.5), anal=(0.18, 0.36, 4), tail=(6, 6), kind='emarginate'):
    b = BEND[f]
    return [fp.tail(cr, tail[0], tail[1], kind, bend=b * 0.7),
            fp.spiny(cr, sp[0], sp[1], sp[2], every=2, valley=0.6, lean=0.3),
            fp.edge(cr, so[0], so[1], so[2], 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.5, flut=-FL[f])]


def fins_col(fins, col, tip, spiny=None, spots=None):
    for i, fn in enumerate(fins):
        d = dict(col=col, tip=tip, rays='lines' if i != 1 else 'none', every=2, ray_dl=8, rim='none', alpha=(216, 198))
        if spots and i in (1, 2, 3): d['spots'] = spots
        fn['fx'] = d
    if spiny: fins[1]['fx'].update(col=spiny[0], tip=spiny[1])


# ------------------------------------------------------------------------------------------------ banded grunter 42x24
# photos (Amniataba percoides; northern rivers): a silvery-olive grunter, L/D ~2.9; FIVE to SIX dark VERTICAL BANDS across the back
# and upper flank fading toward the belly, a dark blotch on the spiny dorsal, yellowish fins.
def banded_grunter(f):
    W, H = 42, 24
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=11, m=0.52, ped=0.34, snout=0.3, top_k=0.56, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.8, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (58, 20, 110), (76, 12, 110), (86, 6, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    for u in (0.12, 0.27, 0.42, 0.57, 0.72): V.mark(vbar(cr, u, 0.0, 0.62, w=2), dk=-4)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(72, 10, 100))
    fins = perch_fins(cr, f)
    fins_col(fins, C(76, 30, 95), C(82, 24, 95), spiny=(C(30, 8, 100), C(70, 20, 95)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ sooty grunter 46x28
# photos (Hephaestus fuliginosus; big northern rivers): a DEEP, heavy grunter, L/D ~2.6, a steep forehead and THICK LIPS; SOOTY
# dark brown-black all over, a little paler on the cheek; dark rounded soft dorsal and anal, a slightly forked tail.
def sooty_grunter(f):
    W, H = 46, 28
    cr = Creature(W, H)
    body(cr, W, H, L=35, depth=14, m=0.52, ped=0.32, snout=0.32, top_k=0.58, a_tail=1.6, a_head=1.7, bot_tail=1.5, bot_head=1.8, yc=14)
    narrow_mouth(cr, 4)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (36, 8, 70), (46, 8, 70), (54, 8, 70)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.06, 0.8, 0.1, 0.7, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                       # scale rows
    x = at(cr, 0.98); V.mark([(x, ypos(cr, x, 0.56)), (x - 1, ypos(cr, x - 1, 0.6))], fixed=C(58, 14, 40))   # thick lips
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.32, C(56, 14, 70))
    fins = perch_fins(cr, f, sp=(0.48, 0.7, 4.5), so=(0.24, 0.48, 5.5), anal=(0.18, 0.38, 5), tail=(7, 7))
    fins_col(fins, C(44, 8, 70), C(50, 8, 70), spiny=(C(40, 8, 70), C(48, 8, 70)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ spangled perch 42x24
# photos (Leiopotherapon unicolor; everywhere in inland Australia): an olive-silver grunter, L/D ~3.1, a pointed head; the whole body
# SPANGLED with small RUSTY-RED / brown spots, a pale belly; the fins greyish with a dark edge on the dorsal.
def spangled_perch(f):
    W, H = 42, 24
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=10, m=0.52, ped=0.34, snout=0.28, top_k=0.55, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (56, 24, 115), (72, 16, 110), (86, 6, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.06, 0.86, 0.06, 0.74, 2, 2, jit=1, seed=41), fixed=C(52, 40, 45))                 # rust spangles
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(70, 14, 100))
    fins = perch_fins(cr, f)
    fins_col(fins, C(70, 10, 110), C(30, 8, 100), spiny=(C(62, 12, 110), C(30, 8, 100)))
    for i in (1, 2, 3): fins[i]['fx'].update(tip_from=0.8)
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


def archer_body(cr, W, H, x0, x1, d, yb):
    """archerfish (Khoi 26 Nov: the first try was a round fish): a WEDGE - the back runs dead STRAIGHT from the pointed snout tip
    (which sits level with the back) to the dorsal fin far back; the lower jaw and throat slope steeply down to the deepest point
    under the anal fin (rear half); a short, deep peduncle"""
    outline(cr, x0, x1, top=[(0, yb - d * 0.3), (0.12, yb - d * 0.5), (0.3, yb - d * 0.6), (0.55, yb - d * 0.66), (0.78, yb - d * 0.63),
                             (0.92, yb - d * 0.56), (1, yb - d * 0.5)],   # Khoi 26 Nov: a gentle arch, not a ruler line
            bot=[(0, yb + d * 0.02), (0.14, yb + d * 0.22), (0.36, yb + d * 0.38), (0.55, yb + d * 0.3), (0.75, yb + d * 0.06),
                 (0.92, yb - d * 0.32), (1, yb - d * 0.5)])
    narrow_mouth(cr, 3, drop=-0.8)


# ------------------------------------------------------------------------------------------------ primitive archerfish 40x24
# photos (Toxotes lorentzi; northern rivers): the plainer archer, a little slimmer; olive-silver with a dusky back and NO bold spots
# (a faint darker saddle or two), yellowish fins; the archer shape: flat back, pointed snout, big eyes, dorsal and anal far back.
def primitive_archerfish(f):
    W, H = 40, 24
    cr = Creature(W, H)
    archer_body(cr, W, H, 6, 37, 14, 12.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (56, 18, 100), (76, 12, 100), (86, 6, 100)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.8 else flank))
    for u in (0.36, 0.56): V.mark(vbar(cr, u, 0.0, 0.3, w=3), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.22, C(74, 12, 100))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=b * 0.7),
            fp.spiny(cr, 0.2, 0.34, 3.5, every=2, valley=0.6, lean=0.4),
            fp.edge(cr, 0.06, 0.2, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.36, 4, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fins_col(fins, C(74, 34, 95), C(80, 28, 95))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ seven-spot archerfish 44x28
# photos (Toxotes chatareus; billabongs, mangroves): the deeper archer; SILVER-WHITE with SIX to SEVEN big BLACK SPOTS along the upper
# flank, large and small alternating, a dark back; the rear dorsal and anal dusky with dark edges, a yellowish tail.
def seven_spot_archerfish(f):
    W, H = 44, 28
    cr = Creature(W, H)
    archer_body(cr, W, H, 7, 41, 16, 15.5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (54, 14, 120), (82, 6, 120), (90, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.22 else (belly if v > 0.8 else flank))
    for k, u in enumerate((0.14, 0.26, 0.37, 0.48, 0.58, 0.68, 0.78)):                              # spots hanging from the back
        x = at(cr, u); big = k % 2 == 0
        pts = [(x + a, cr.prof[x + a][0] + 1 + b) for a in range(2 + big) for b in range(2 + 2 * big)]
        V.mark(pts, fixed=C(18, 6, 100))
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.22, C(78, 10, 100))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 6, 'truncate', bend=b * 0.7),
            fp.spiny(cr, 0.2, 0.34, 4, every=2, valley=0.6, lean=0.4),
            fp.edge(cr, 0.06, 0.2, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.36, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fins_col(fins, C(50, 10, 100), C(26, 6, 100))
    fins[0]['fx'].update(col=C(76, 30, 95), tip=C(80, 26, 95))
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ mouth almighty 38x24
# photos (Glossamia aprion; weedy billabongs, a cardinalfish): a BIG HEAD with a HUGE oblique mouth and big eyes, L/D ~3; olive-brown
# MOTTLED darker, a dark STRIPE from the snout through the eye; two separate dorsals, a rounded anal, a ROUNDED tail, all mottled.
def mouth_almighty(f):
    W, H = 38, 24
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=11, m=0.58, ped=0.42, snout=0.44, top_k=0.52, a_tail=1.5, a_head=1.8, bot_tail=1.5, bot_head=2.0,
         head_drop=-0.6, yc=12)
    narrow_mouth(cr, 5, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (50, 22, 80), (62, 22, 80), (76, 14, 85)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.06, 0.8, 0.1, 0.8, 3, 3, shape=((0, 0), (1, 0), (0, 1)), jit=1, seed=51), dk=-3)    # mottling
    xe = at(cr, 0.86); V.mark([(xe + k, ypos(cr, xe + k, 0.42 + 0.06 * k)) for k in range(-4, 5)], fixed=C(30, 10, 70))   # eye stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 16, 80))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.52, 0.64, 4, 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.24, 0.42, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.38, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fins_col(fins, C(60, 20, 80), C(66, 18, 80), spots=(C(36, 12, 70), 2, 2, 1))
    fins[0]['fx'].update(spots=(C(36, 12, 70), 2, 2, 1))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# ------------------------------------------------------------------------------------------------ bony bream 42x26
# photos (Nematalosa erebi; the commonest billabong fish, a gizzard shad): a DEEP compressed silver herring, L/D ~2.8, a small blunt
# head; blue-grey back, bright silver flank, a white belly with a keel; ONE dorsal whose LAST RAY trails as a long FILAMENT, a deeply
# FORKED tail, clear fins.
def bony_bream(f):
    W, H = 42, 26
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=13, m=0.52, ped=0.24, snout=0.32, top_k=0.52, a_tail=1.6, a_head=1.7, bot_tail=1.5, bot_head=1.6, yc=12)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, silver, belly = (56, 14, 240), (82, 5, 220), (90, 3, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else silver))
    V.mark(dots(cr, 0.08, 0.8, 0.0, 0.3, 3, 2, shape=((0, 0), (1, 0))), dk=-1)
    x = at(cr, 0.8); V.mark([(x, ypos(cr, x, 0.36))], fixed=C(40, 12, 240))                           # dark shoulder spot
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(84, 6, 220))
    b = BEND[f]
    dor = fp.edge(cr, 0.4, 0.56, 5, 'falcate', lean=0.6, flut=FL[f])
    xr = min(x for x, y in dor['px']); yr = min(y for x, y in dor['px'] if x == xr)
    for k in range(1, 6):                                                                             # trailing last ray
        p = (xr - k, yr - 1 + (k // 2) + (FL[f] if k > 3 else 0))
        if p not in cr.body and 0 <= p[1] < H: dor['px'][p] = 1.0
    fins = [fp.tail(cr, 7, 7, 'forked', bend=b * 0.8, fork=0.6), dor,
            fp.edge(cr, 0.12, 0.3, 3, 'triangle', up=False, lean=0.5, flut=-FL[f])]
    clear_fins(fins, C(84, 6, 220), C(88, 4, 220))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {
    'bb_banded_grunter_swim_42x24_4f.png': (banded_grunter, 42, 24, 1),
    'bb_sooty_grunter_swim_46x28_4f.png': (sooty_grunter, 46, 28, 1),
    'bb_spangled_perch_swim_42x24_4f.png': (spangled_perch, 42, 24, 1),
    'bb_primitive_archerfish_swim_40x24_4f.png': (primitive_archerfish, 40, 24, 1),
    'bb_seven_spot_archerfish_swim_44x28_4f.png': (seven_spot_archerfish, 44, 28, 1),
    'bb_mouth_almighty_swim_38x24_4f.png': (mouth_almighty, 38, 24, 1),
    'bb_bony_bream_swim_42x26_4f.png': (bony_bream, 42, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
