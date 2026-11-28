"""Remake v2, clear spring batch 2 (small swimmers): ironcolor shiner, moenkhausia bonita, yellowtail lambari, spotted pyrrhulina,
seminole killifish, tidewater silverside.  Design card per species (Commons photos + anatomy + refs).
cs water band: L49 C21 h-176 (aquamarine).  Head = high x.  Outline: remake_cs1.soft_ol (one soft colour all round)."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import adipose
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b3 import eye_at
from remake_cs1 import soft_ol


def peduncle_wedge(P, cr, u_end, name='dark', thick=2):
    """black wedge on the caudal peduncle, thinning toward the body (tetras)"""
    for x in range(cr.x0, at(cr, u_end) + 1):
        t, b = cr.prof[x]; m = (t + b) // 2; w = 1 if x > at(cr, u_end * 0.6) else thick
        P.mark([(x, y) for y in range(m - w + 1, m + w)], 0, name=name)


def tail_streak(im, cr, col, length, f, rows=1):
    """dark streak running from the peduncle into the middle rays of the tail (drawn over the rendered fin)"""
    t, b = cr.prof[cr.x0]; m = (t + b) // 2; sw = BEND[f] * 0.8
    pts = []
    for k in range(1, length + 1):
        y = m + int(round(sw * k / length))
        for r in range(rows): pts.append((cr.x0 - k, y + r - rows // 2))
    fin_px(im, pts, col)


def long_upper_lobe(fin, extra=2):
    """pyrrhulina: the upper caudal lobe longer than the lower - extend the top tip of a tail fin dict"""
    px = fin['px']; ymin = min(y for (x, y) in px); xs = [x for (x, y) in px if y == ymin]; xt = min(xs)
    v = px[(xt, ymin)]
    for k in range(1, extra + 1): px[(xt - k, ymin - (1 if k == extra else 0))] = v
    return fin


# ---------------------------------------------------------------- ironcolor shiner 36x26
# photos (Notropis chalybaeus): slim minnow (L/D ~4.7), golden-amber; a BLACK band from the lips through the eye to a caudal spot,
# a pale gold stripe riding on top of it, olive back with dark-edged scales; breeding fish blush tangerine on the lower flank and
# fins.  refs: pf zebra danio (one clean band on a slim body), pf neon tetra (band + pale stripe above).
# colour: gold L70 C30 h80 (warm, against the cyan water), band L20, pale stripe L86 C26 h88, blush tangerine L66 C36 h55.
def ironcolor_shiner(f):
    W, H = 36, 26
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=7, m=0.5, ped=0.3, snout=0.32, top_k=0.52, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7, yc=12)
    R = {'body': ramp(72, 38, 80), 'back': ramp(54, 28, 76, Ls=[54, 46, 39, 31, 22, 10]), 'blush': ramp(68, 36, 56),
         'band': ramp(22, 8, 60, Ls=[22, 18, 14, 11, 8, 5]), 'pale': ramp(88, 26, 90)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.04))
    P.region('blush', lambda x, y, v: v > 0.72 and at(cr, 0.12) < x < at(cr, 0.8))
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.8), 0.0, 0.26, dx=3, dy=2, shape=((0, 0),)), 2, name='back')
    P.mark(line_fit(cr, cr.x0, at(cr, 0.86), 0.5), 0, name='band')
    P.mark(line_fit(cr, cr.x0, at(cr, 0.86), 0.62), 1, name='band')
    P.mark(line_fit(cr, at(cr, 0.08), at(cr, 0.86), 0.38), 0, name='pale')
    xs = cr.x0; P.mark([(xs, ypos(cr, xs, 0.5) - 1), (xs + 1, ypos(cr, xs, 0.5) - 1)], 0, name='band')       # caudal spot
    xm = at(cr, 0.95); P.mark([(xm, ypos(cr, xm, 0.55)), (xm + 1, ypos(cr, xm + 1, 0.55))], 0, name='band')   # band on the lips
    P.top_rim(1); P.belly((1,), frac=0.16)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 3, lch(90, 20, 88))
    tan, ttip = lch(70, 36, 58), lch(76, 30, 62)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=BEND[f] * 0.9, fork=0.5),
            fp.edge(cr, 0.44, 0.56, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.24, 0.36, 3.5, 'falcate', up=False, lean=0.7, flut=-FL[f]),
            fp.blade(cr, 0.5, 3, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.76, 3, width=2, angle=58, flut=-FL[f])]
    fins[0]['fx'] = dict(col=lch(72, 34, 70), tip=lch(78, 28, 74), rays='lines', every=2, ray_dl=9, rim='none', alpha=(210, 184))
    fins[1]['fx'] = dict(col=lch(72, 30, 74), tip=lch(80, 20, 78), rays='lines', every=2, ray_dl=9, rim='none', alpha=(204, 178))
    for i in (2, 3): fins[i]['fx'] = dict(col=tan, tip=ttip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(216, 192))
    fins[4]['fx'] = dict(col=lch(74, 22, 74), tip=lch(80, 18, 78), rays='none', rim='none', alpha=(196, 176))
    return cr.render(fins)


# ---------------------------------------------------------------- moenkhausia bonita 38x28
# photos (Moenkhausia bonita / the 'loreto tetra' group): small high-backed tetra (L/D ~2.8), translucent warm silver, a pale shine
# line along the midline, the TOP of the eye bright red, a black WEDGE on the peduncle running into the tail base, dorsal, anal
# and pelvic tips milk-WHITE, a dark humeral comma behind the gill, adipose.  refs: bw diamond tetra (silver tetra with a few bright
# pixels), pf congo tetra (white-tipped fins).  colour: silver L82 C9 h85, wedge L18, eye red L50 C52 h30, fin tips L95.
def moenkhausia_bonita(f):
    W, H = 38, 28
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=12, m=0.48, ped=0.3, snout=0.28, top_k=0.58, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7, yc=13)
    R = {'body': ramp(84, 12, 82), 'back': ramp(70, 16, 86, Ls=[68, 60, 52, 44, 32, 14]), 'shine': ramp(94, 4, 90),
         'dark': ramp(18, 4, 80, Ls=[18, 15, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.22 and x > at(cr, 0.1))
    P.mark(line_fit(cr, at(cr, 0.14), at(cr, 0.8), 0.46), 0, name='shine')
    peduncle_wedge(P, cr, 0.14)
    xh = at(cr, 0.72); P.mark([(xh, ypos(cr, xh, 0.3)), (xh, ypos(cr, xh, 0.3) + 1), (xh - 1, ypos(cr, xh, 0.3) + 2)], 0, name='dark')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.22)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(50, 52, 30))
    clr, wht = lch(80, 12, 82), lch(97, 2, 90)
    fins = [fp.tail(cr, 7, 6, 'forked', bend=BEND[f] * 0.8, fork=0.55),
            fp.edge(cr, 0.44, 0.56, 6, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.12, 0.42, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.56, 4, width=2, angle=52, flut=FL[f]),
            adipose(cr, at(cr, 0.15), at(cr, 0.19), lch(76, 8, 85), h=1)]
    fins[0]['fx'] = dict(col=clr, tip=lch(86, 6, 85), rays='lines', every=2, ray_dl=9, rim='none', alpha=(196, 168))
    for i in (1, 2, 3): fins[i]['fx'] = dict(col=clr, tip=wht, tip_from=0.62, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(204, 220))
    im = cr.render(fins)
    tail_streak(im, cr, lch(18, 4, 80), 3, f)
    return im


# ---------------------------------------------------------------- yellowtail lambari 42x30
# photos (Astyanax lacustris): deep silver characin (L/D ~2.6) with BIG mirror scales, a long horizontal black HUMERAL oval behind
# the gill, a black caudal spot that runs on as a streak through the middle of the tail, the tail, anal, pelvic and adipose bright
# YELLOW, dorsal yellow-washed.  refs: pf congo tetra (big silver body, bright fins), bw diamond tetra (scale glints).
# colour: silver L84 C5 h100 (neutral, the yellow is the accent), scale glints L94, spots L18, fins yellow L80 C62 h95.
def yellowtail_lambari(f):
    W, H = 42, 30
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=13, m=0.46, ped=0.28, snout=0.28, top_k=0.54, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7, yc=14)
    R = {'body': ramp(84, 5, 220), 'back': ramp(66, 12, 225, Ls=[66, 58, 50, 42, 30, 12]), 'glint': ramp(96, 2, 220),
         'dark': ramp(18, 4, 90, Ls=[18, 15, 12, 9, 7, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.2 and x > at(cr, 0.08))
    P.mark(scale_pts(cr, at(cr, 0.1), at(cr, 0.76), 0.22, 0.6, dx=5, dy=3, shape=((0, 0),)), 0, name='glint')       # mirror-scale glints
    xh = at(cr, 0.7); yh = ypos(cr, xh, 0.34)
    P.mark([(xh + dx, yh + dy) for dx in range(-2, 2) for dy in (0, 1) if not (dy == 1 and dx in (-2, 1))], 0, name='dark')
    xs = at(cr, 0.06); ys = ypos(cr, xs, 0.5)
    P.mark([(xs + dx, ys + dy) for dx in range(-2, 2) for dy in (-1, 0, 1) if abs(dy) + (dx in (-2, 1)) < 2], 0, name='dark')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.2)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(70, 30, 85))
    yel, ytip = lch(80, 62, 95), lch(86, 54, 98)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=BEND[f] * 0.8, fork=0.55),
            fp.edge(cr, 0.46, 0.58, 6, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.12, 0.4, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.56, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=60, flut=-FL[f]),
            adipose(cr, at(cr, 0.14), at(cr, 0.18), yel, h=1)]
    fins[0]['fx'] = dict(col=yel, tip=ytip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(226, 204))
    fins[1]['fx'] = dict(col=lch(80, 34, 95), tip=lch(86, 28, 98), rays='lines', every=2, ray_dl=9, rim='none', alpha=(206, 182))
    for i in (2, 3): fins[i]['fx'] = dict(col=yel, tip=ytip, rays='sparse', every=2, ray_dl=9, rim='none', alpha=(222, 198))
    fins[4]['fx'] = dict(col=lch(82, 14, 95), tip=lch(88, 10, 95), rays='none', rim='none', alpha=(190, 170))
    im = cr.render(fins)
    tail_streak(im, cr, lch(18, 4, 90), 5, f)
    return im


# ---------------------------------------------------------------- spotted pyrrhulina 38x26
# photos (Pyrrhulina australis): slender cylindrical surface fish (L/D ~5), pinkish tan, a dark EYE STRIPE from the snout through
# the eye to the gill, two loose rows of rust-red dots on the flank, a BLACK SPOT on the dorsal, the UPPER tail lobe longer than the
# lower, tangerine anal and pelvic fins.  refs: pf neon tetra (slim body, one head stripe), bw dwarf pike cichlid (spots on a long body).
# colour: tan L72 C24 h62, back L56, dots rust L52 C48 h34, stripe L24, fins tangerine L68 C38 h50.
def spotted_pyrrhulina(f):
    W, H = 38, 26
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=7, m=0.52, ped=0.32, snout=0.3, top_k=0.5, a_tail=1.4, a_head=1.5, bot_tail=1.4, bot_head=1.6, yc=12)
    R = {'body': ramp(74, 24, 62), 'back': ramp(56, 22, 66, Ls=[56, 48, 41, 33, 24, 11]), 'dot': ramp(52, 48, 34),
         'dark': ramp(24, 8, 50, Ls=[24, 20, 16, 12, 9, 6])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.04))
    rnd = random.Random(812)
    for row, v in ((0, 0.42), (1, 0.64)):
        for x in range(at(cr, 0.16) + row * 2, at(cr, 0.76), 4):
            P.mark([(x, ypos(cr, x, v) + rnd.choice((0, 0, 1)))], 0, name='dot')
    xe = at(cr, 0.8); P.mark([(x, ypos(cr, x, 0.46)) for x in range(xe, cr.x1 + 1)], 0, name='dark')            # eye stripe
    P.top_rim(1); P.belly((1,), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 2, lch(86, 14, 70))
    tan, ttip = lch(68, 38, 50), lch(74, 32, 54)
    tail = long_upper_lobe(fp.tail(cr, 7, 5, 'forked', bend=BEND[f] * 0.7, fork=0.45), 3)
    fins = [tail,
            fp.edge(cr, 0.4, 0.52, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.34, 3.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.54, 3, width=2, angle=50, flut=FL[f])]
    fins[0]['fx'] = dict(col=lch(74, 16, 66), tip=lch(80, 12, 70), rays='lines', every=2, ray_dl=9, rim='none', alpha=(200, 172))
    fins[1]['fx'] = dict(col=lch(74, 22, 62), tip=lch(80, 18, 66), rays='none', rim='none', alpha=(214, 190))
    for i in (2, 3): fins[i]['fx'] = dict(col=tan, tip=ttip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(218, 194))
    im = cr.render(fins)
    dp = sorted(fins[1]['px'], key=lambda p: (p[1], -p[0]))                       # black spot in the middle of the dorsal
    ys = sorted({y for x, y in dp}); ym = ys[len(ys) // 2]
    row = sorted(x for x, y in dp if y == ym); xm = row[len(row) // 2]
    fin_px(im, [(xm, ym), (xm - 1, ym), (xm, ym + 1)], lch(16, 4, 50))
    return im


# ---------------------------------------------------------------- seminole killifish 40x26
# photos (Fundulus seminolis): the biggest killifish - long (L/D ~4.6), FLAT head with an upturned mouth, olive-gold back over a pale
# silvery-gold flank with rows of fine dark DOTS (denser on the rear half), dorsal and anal set far back, opposite each other, the
# tail square-rounded with a dusky edge, pale yellow fins.  refs: ac omul / lenok (long silvery body, dark dots), pf boesemani
# rainbow (fins set back).  colour: olive-gold L70 C22 h95, back L54, dots L28, fins pale yellow L80 C22 h92 with a dusky rim.
def seminole_killifish(f):
    W, H = 40, 26
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=9, m=0.58, ped=0.3, snout=0.36, top_k=0.46, a_tail=1.6, a_head=1.0, bot_tail=1.6, bot_head=1.7,
         head_drop=-0.3, yc=12)
    R = {'body': ramp(72, 22, 95), 'back': ramp(54, 22, 100, Ls=[54, 46, 39, 31, 22, 10]), 'dark': ramp(28, 8, 90, Ls=[28, 23, 18, 14, 10, 6])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.02))
    rnd = random.Random(815)
    for r, v in enumerate((0.36, 0.5, 0.64)):
        for x in range(at(cr, 0.06) + r % 2, at(cr, 0.62), 3):
            if rnd.random() < (0.6 if x < at(cr, 0.4) else 0.25): P.mark([(x, ypos(cr, x, v))], 0, name='dark')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((1,), frac=0.16)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 2, lch(84, 16, 92))
    mem, tip, rim = lch(80, 22, 92), lch(86, 18, 94), lch(48, 14, 90)
    fins = [fp.tail(cr, 6, 4, 'truncate', bend=BEND[f] * 0.7),
            fp.edge(cr, 0.2, 0.34, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.34, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.48, 3, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.74, 3, width=2, angle=58, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim=rim, alpha=(210, 186))
    for i in (1, 2): fins[i]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(212, 188))
    for i in (3, 4): fins[i]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(196, 176))
    return cr.render(fins)


# ---------------------------------------------------------------- tidewater silverside 38x24
# photos (Menidia beryllina): slender glassy pencil (L/D ~6.5), translucent straw-green, a bright SILVER lateral stripe with a dark
# upper edge from the pectoral to the tail, a BIG eye, two small dorsals (spiny first), a long sickle anal, deeply FORKED tail.
# refs: ac ohrid spirlin (slim silver body, clean fins), pf neon tetra (one clean stripe).  colour: straw L80 C14 h98 (translucent
# look via a light ramp), stripe L95, its upper edge L34, fins nearly clear.
def tidewater_silverside(f):
    W, H = 38, 24
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=6, m=0.54, ped=0.3, snout=0.3, top_k=0.48, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.6, yc=11)
    R = {'body': ramp(80, 14, 98), 'back': ramp(70, 16, 100, Ls=[70, 63, 56, 48, 34, 14]), 'silver': ramp(95, 3, 100),
         'dark': ramp(34, 10, 100, Ls=[34, 28, 22, 17, 12, 7])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.28 and x > at(cr, 0.02))
    P.mark(line_fit(cr, cr.x0, at(cr, 0.78), 0.52), 0, name='silver')
    P.mark(line_fit(cr, cr.x0, at(cr, 0.78), 0.36), 0, name='dark')
    P.top_rim(1); P.belly((1,), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 2, lch(92, 6, 100))
    x = at(cr, 0.88); ey = cr.prof[x][0] + 2
    cr.extra.append((x + 1, ey, (24, 22, 18)))                                  # big eye: 2 px pupil
    clr, ctip = lch(82, 10, 98), lch(88, 8, 100)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=BEND[f] * 0.9, fork=0.62),
            fp.spiny(cr, 0.5, 0.58, 3, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.32, 0.42, 3.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.44, 3.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.7, 3, width=2, angle=40, flut=FL[f])]
    for fn in fins: fn['fx'] = dict(col=clr, tip=ctip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(186, 160))
    return cr.render(fins)


SPECIES = {
    'cs_ironcolor_shiner_swim_36x26_4f.png': (ironcolor_shiner, 36, 26, 1),
    'cs_moenkhausia_bonita_swim_38x28_4f.png': (moenkhausia_bonita, 38, 28, 1),
    'cs_yellowtail_lambari_swim_42x30_4f.png': (yellowtail_lambari, 42, 30, 1),
    'cs_spotted_pyrrhulina_swim_38x26_4f.png': (spotted_pyrrhulina, 38, 26, 1),
    'cs_seminole_killifish_swim_40x26_4f.png': (seminole_killifish, 40, 26, 1),
    'cs_tidewater_silverside_swim_38x24_4f.png': (tidewater_silverside, 38, 24, 1),
}
