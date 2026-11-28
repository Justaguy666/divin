"""Remake v2, clear spring batch 5 (large swimmers): piracanjuba, golden dorado, florida gar, pintado, gulf sturgeon.
Design card per species (Commons photos + anatomy + refs).  cs water band: L49 C21 h-176 (aquamarine).  Head = high x.
Outline: remake_cs1.soft_ol; mouths capped with shapes.narrow_mouth (<= 3 px) except the gar's beak (a long 2-3 px snout)."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pfdraw import *
from sp_a import BEND, FL
from finkit import adipose
from pal import ramp, lch, Paint, outlines
from shapes import body, at, ypos, span, narrow_mouth
import finpoly as fp
from remake_b1 import scale_pts, line_fit, gill_arc, fin_px
from remake_b3 import eye_at
from remake_cs1 import soft_ol
from remake_cs2 import tail_streak, long_upper_lobe
from remake_cs3 import dashed, blob
from marks import barbel_lines


def spots(P, cr, rnd, n, u0, u1, v0, v1, name='dark', tone=0, sizes=((1, 1), (2, 1), (2, 2))):
    for _ in range(n):
        x = rnd.randint(at(cr, u0), at(cr, u1)); w, h = rnd.choice(sizes)
        y = ypos(cr, x, rnd.uniform(v0, v1)); P.mark(blob(x, y, w, h), tone, name=name)


# ---------------------------------------------------------------- piracanjuba 62x30
# photos (Brycon orbignyanus): big deep-ish Brycon (L/D ~3.6), silver with a bronze-gold cast, olive-grey back, the scale rows
# edged dark so the flank shows fine lengthwise dotted LINES, a red-orange tail with a dark central streak, red anal and pelvics,
# grey dorsal, adipose.  refs: ac taimen (large predator, red tail), pf congo tetra (silver + red fins).
# colour: bronze-silver L76 C16 h80, back L52, scale lines L48, fins red L56 C48 h36.
def piracanjuba(f):
    W, H = 62, 30
    cr = Creature(W, H)
    body(cr, W, H, L=48, depth=17, m=0.56, ped=0.26, snout=0.32, top_k=0.6, a_tail=1.6, a_head=1.9, bot_tail=1.5, bot_head=1.8, yc=15)
    narrow_mouth(cr, 3)
    R = {'body': ramp(78, 16, 80), 'back': ramp(54, 16, 100, Ls=[54, 47, 40, 32, 23, 10]), 'line': ramp(52, 14, 80)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 and x > at(cr, 0.04))
    for k, v in enumerate((0.36, 0.56)): P.mark(dashed(cr, at(cr, 0.08), at(cr, 0.8), v, 3, k), 0, name='line')
    P.mark(gill_arc(cr, 0.82), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.9, 4, lch(80, 18, 80))
    red, rtip = lch(56, 48, 36), lch(62, 42, 40)
    fins = [fp.tail(cr, 10, 9, 'forked', bend=BEND[f] * 0.8, fork=0.42),           # moderate fork
            fp.edge(cr, 0.5, 0.6, 6, 'rounded', lean=0.5, flut=FL[f]),              # dorsal over the hump
            fp.edge(cr, 0.08, 0.42, 4.5, 'low', up=False, lean=0.4, flut=-FL[f]),   # long-based anal (Brycon)
            fp.blade(cr, 0.56, 5, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.8, 5, width=2, angle=58, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.16), lch(60, 14, 90), h=1)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(226, 204))
    fins[1]['fx'] = dict(col=lch(62, 10, 100), tip=lch(68, 8, 100), rays='lines', every=2, ray_dl=9, rim='none', alpha=(206, 182))
    for i in (2, 3): fins[i]['fx'] = dict(col=red, tip=rtip, rays='sparse', every=2, ray_dl=9, rim='none', alpha=(222, 198))
    fins[4]['fx'] = dict(col=lch(66, 24, 60), tip=lch(72, 20, 64), rays='none', rim='none', alpha=(204, 184))
    im = cr.render(fins)
    tail_streak(im, cr, lch(22, 6, 60), 8, f)
    return im


# ---------------------------------------------------------------- golden dorado 64x30
# photos (Salminus brasiliensis): powerful golden predator (L/D ~3.8), a big head with strong jaws, bright GOLD body with rows of
# small dark dots (one per scale) running in lengthwise lines, an orange-red tail with a black central stripe, gold-orange fins,
# adipose.  refs: ac taimen (big predator, warm fins), bw diamond tetra (dot rows).  colour: gold L76 C54 h82 (the focal colour,
# warm against the aquamarine water), dots L36, tail L60 C54 h45.
def golden_dorado(f):
    W, H = 64, 30
    cr = Creature(W, H)
    body(cr, W, H, L=54, depth=12, m=0.44, ped=0.36, snout=0.3, top_k=0.5, a_tail=1.5, a_head=1.15, bot_tail=1.5, bot_head=1.3, yc=15)
    narrow_mouth(cr, 3)
    R = {'body': ramp(76, 54, 82), 'back': ramp(60, 44, 76, Ls=[60, 52, 44, 36, 26, 12]), 'dot': ramp(38, 24, 70)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.22 and x > at(cr, 0.04))
    for k, v in enumerate((0.3, 0.44, 0.58, 0.72)): P.mark(dashed(cr, at(cr, 0.06), at(cr, 0.8), v, 4, 2 * k), 0, name='dot')
    P.mark(gill_arc(cr, 0.8), 2)
    P.top_rim(1); P.belly((2, 1), frac=0.18)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.91, 3, lch(86, 30, 85))
    xj = at(cr, 0.95); cr.extra.append((xj - 1, ypos(cr, xj, 0.62), tuple(R['body'][4])))      # long jaw line under the eye
    red, rtip, gold = lch(60, 54, 45), lch(66, 48, 50), lch(72, 50, 70)
    fins = [fp.tail(cr, 12, 9, 'forked', bend=BEND[f] * 0.8, fork=0.62),           # deep fork, long lobes
            fp.edge(cr, 0.42, 0.5, 7, 'falcate', lean=0.7, flut=FL[f]),             # tall pointed dorsal mid-back
            fp.edge(cr, 0.14, 0.26, 4.5, 'falcate', up=False, lean=0.7, flut=-FL[f]),  # short anal
            fp.blade(cr, 0.44, 5, width=2, angle=46, flut=FL[f]),
            fp.blade(cr, 0.76, 5, width=2, angle=56, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.16), gold, h=1)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(228, 206))
    for i in (1, 2, 3, 4): fins[i]['fx'] = dict(col=gold, tip=lch(78, 44, 74), rays='lines', every=2, ray_dl=9, rim='none', alpha=(220, 196))
    im = cr.render(fins)
    tail_streak(im, cr, lch(16, 4, 60), 9, f)
    return im


# ---------------------------------------------------------------- florida gar 62x26
# photos (Lepisosteus platyrhincus): long cylindrical gar (L/D ~8) with a long narrow BEAK (shorter and broader than a longnose gar),
# olive-brown back, pale yellowish flank and belly, dark round SPOTS all over the body, head and fins, the dorsal and anal set far
# back over the tail, a rounded tail, ganoid scales.  refs: bw silver arowana (long body, rear fins), ac burbot (spotted long body).
# colour: olive L60 C22 h92, back L44, spots L22, fins olive-amber with spots.
def florida_gar(f):
    W, H = 62, 26
    cr = Creature(W, H)
    body(cr, W, H, L=46, depth=8, m=0.5, ped=0.42, snout=0.5, top_k=0.5, a_tail=1.6, a_head=1.6, bot_tail=1.6, bot_head=1.6,
         x_head=W - 12, yc=13)
    t, b = cr.prof[cr.x1]; mid = (t + b) // 2
    for k in range(1, 11):                                                     # the beak: 3 px, narrowing to 2 px at the tip
        cr.prof[cr.x1 + 1] = (mid - 1, mid + 1) if k < 6 else (mid - 1, mid); cr.x1 += 1
    R = {'body': ramp(64, 22, 92), 'back': ramp(46, 20, 95, Ls=[46, 40, 34, 27, 19, 9]), 'dark': ramp(22, 8, 80, Ls=[22, 18, 14, 11, 8, 5])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.36 and x > at(cr, 0.02))
    rnd = random.Random(851)
    spots(P, cr, rnd, 26, 0.02, 0.8, 0.2, 0.86)
    P.top_rim(1); P.belly((1,), frac=0.16)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.78, 2, lch(84, 20, 90))
    mem, tip, dk = lch(62, 24, 85), lch(68, 20, 88), lch(26, 8, 80)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=BEND[f] * 0.6),
            fp.edge(cr, 0.06, 0.18, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.2, 5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.4, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.7, 4, width=2, angle=58, flut=-FL[f])]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), spots=(dk, 2, 2, 1))
    return cr.render(fins)


# ---------------------------------------------------------------- pintado 86x28
# photos (Pseudoplatystoma corruscans): huge long shovelnose catfish (L/D ~7), a long FLAT spatulate head, three pairs of barbels
# (the maxillary pair very long, trailing back past the pectorals), slate-grey back with round dark SPOTS and narrow dark vertical
# BARS on the upper body, a sharp boundary to a white belly, spotted fins, forked tail, adipose.  refs: bw banded leporinus (bars),
# bw clown pleco (dark spots), ac baikal sturgeon (long bottom-swimming body).  colour: slate L64 C8 h230, spots / bars L24, belly L90.
def pintado(f):
    W, H = 86, 28
    cr = Creature(W, H)
    body(cr, W, H, L=70, depth=12, m=0.6, ped=0.28, snout=0.3, top_k=0.52, a_tail=1.6, a_head=1.3, bot_tail=1.6, bot_head=1.5,
         x_head=W - 3, yc=14)
    narrow_mouth(cr, 3)
    R = {'body': ramp(66, 8, 230), 'back': ramp(52, 10, 235, Ls=[52, 45, 38, 31, 22, 10]), 'belly': ramp(90, 4, 90),
         'dark': ramp(24, 6, 230, Ls=[24, 20, 16, 12, 9, 6])}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.24 and x > at(cr, 0.02))
    P.region('belly', lambda x, y, v: v > 0.64 and x > at(cr, 0.06))
    for u in (0.12, 0.22, 0.32, 0.42, 0.52, 0.62, 0.72):                          # narrow vertical bars over the back half
        x = at(cr, u); P.mark([(x + dx, ypos(cr, x, v)) for v in (0.14, 0.24, 0.34, 0.44, 0.54) for dx in (0, 1)], 0, name='dark')
    rnd = random.Random(853)
    spots(P, cr, rnd, 18, 0.06, 0.92, 0.1, 0.56, sizes=((2, 2), (2, 1)))
    P.top_rim(1); P.belly((1,), frac=0.12)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.95, 2, lch(84, 10, 90))
    mem, tip, dk = lch(66, 8, 230), lch(72, 6, 230), lch(28, 6, 230)
    fins = [fp.tail(cr, 10, 7, 'forked', bend=BEND[f] * 0.7, fork=0.5),
            fp.edge(cr, 0.6, 0.7, 7, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.14, 0.28, 5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.46, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.82, 6, width=2, angle=50, flut=-FL[f]),
            adipose(cr, at(cr, 0.1), at(cr, 0.2), mem, h=2)]
    for fn in fins[:5]: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(214, 190), spots=(dk, 2, 2, 1))
    im = cr.render(fins)
    xm = cr.x1; tb, bb = cr.prof[xm]; bc = lch(80, 6, 90) + (255,)
    barbel_lines(im, [(xm, bb - 1, -14, 6, 1)], f % 3, col=bc)                      # long maxillary barbel trailing back under the head
    barbel_lines(im, [(xm - 1, bb, 2, 3, 0), (xm - 3, bb, -1, 3, 0)], (f + 1) % 3, col=bc)
    return im


# ---------------------------------------------------------------- gulf sturgeon 78x26
# photos (Acipenser oxyrinchus desotoi): shark-like sturgeon (L/D ~7), a long POINTED snout, 4 barbels under the snout in front of
# the toothless underslung mouth, FIVE rows of bony SCUTES (one along the back, one along each side, one each lower flank) that read
# as pale bumps, the dorsal set far back, a HETEROCERCAL tail (long upper lobe), olive-brown back fading to a pale belly.
# refs: ac baikal sturgeon (same family), ac taimen (long body).  colour: olive-brown L52 C14 h80, belly L84, scutes L76 with a dark base.
def gulf_sturgeon(f):
    W, H = 78, 26
    cr = Creature(W, H)
    body(cr, W, H, L=64, depth=10, m=0.56, ped=0.26, snout=0.2, top_k=0.52, a_tail=1.6, a_head=1.1, bot_tail=1.6, bot_head=1.3,
         x_head=W - 3, yc=12)
    narrow_mouth(cr, 2)
    R = {'body': ramp(54, 14, 80), 'back': ramp(42, 14, 85, Ls=[42, 36, 30, 24, 17, 8]), 'belly': ramp(84, 8, 85),
         'scute': ramp(78, 10, 80)}
    P = Paint(cr, R)
    P.region('back', lambda x, y, v: v < 0.3 and x > at(cr, 0.02))
    P.region('belly', lambda x, y, v: v > 0.66 and x > at(cr, 0.06))
    for x in range(at(cr, 0.12), at(cr, 0.82), 4):                             # scute rows: dorsal, lateral, lower lateral
        P.mark([(x, cr.prof[x][0] + 1)], 0, name='scute')
        P.mark([(x + 1, ypos(cr, x + 1, 0.46))], 0, name='scute'); P.mark([(x + 1, ypos(cr, x + 1, 0.46) + 1)], 3)
        P.mark([(x + 2, ypos(cr, x + 2, 0.72))], 1, name='scute')
    P.top_rim(1); P.belly((1,), frac=0.14)
    P.apply(); cr.ol_cols = soft_ol(R)
    eye_at(cr, 0.88, 3, lch(80, 10, 85))
    mem, tip = lch(54, 12, 82), lch(60, 10, 82)
    tail = long_upper_lobe(fp.tail(cr, 9, 6, 'forked', bend=BEND[f] * 0.6, fork=0.4), 5)
    fins = [tail,
            fp.edge(cr, 0.1, 0.2, 5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.1, 0.18, 4, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.34, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.76, 6, width=2, angle=46, flut=-FL[f])]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=9, rim='none', alpha=(212, 188))
    im = cr.render(fins)
    bc = lch(88, 10, 85) + (255,)                                              # 4 barbels in a row under the snout, 3 px, pale
    # barbels as on the earlier sheet Khoi liked: a pair hanging under the snout 4 and 2 px behind the tip, curling toward each other
    BARB = (("#.#", "#.#", "##.", ".#."), ("#.#", "#.#", "#.#", "##."), ("#.#", "#.#", "##.", ".#."), ("#.#", "###", "@##"))
    px = im.load(); x0 = cr.x1 - 4; y0 = max(cr.prof[x][1] for x in range(x0, x0 + 3)) + 1
    for xx in (x0, x0 + 2):                                                    # roots: join each barbel to the snout's underside
        for y in range(cr.prof[xx][1] + 1, y0):
            if px[xx, y][3] == 0: px[xx, y] = bc
    for dy, row in enumerate(BARB[f]):
        for dx, ch in enumerate(row):
            if ch == '#' or ch == '@':
                x, y = x0 + dx - (1 if ch == '@' or (f == 3 and dy == 2) else 0), y0 + dy
                if 0 <= x < W and 0 <= y < H and px[x, y][3] == 0: px[x, y] = bc
    return im


SPECIES = {
    'cs_piracanjuba_swim_62x30_4f.png': (piracanjuba, 62, 30, 1),
    'cs_golden_dorado_swim_64x30_4f.png': (golden_dorado, 64, 30, 1),
    'cs_florida_gar_swim_62x26_4f.png': (florida_gar, 62, 26, 1),
    'cs_pintado_swim_86x28_4f.png': (pintado, 86, 28, 1),
    'cs_gulf_sturgeon_swim_78x26_4f.png': (gulf_sturgeon, 78, 26, 1),
}
