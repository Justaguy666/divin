"""Remake v3, coral reef batch 6 (floor fish, crawl gait - move sheets: row 0 move, row 1 idle): bluespotted ribbontail ray,
tasselled wobbegong, clown frogfish, leaf scorpionfish.  On the house floor-fish builds (bb6 whipray lens disc, cw6 monkfish /
red gurnard: outline() bodies on Vol, fp fins with paired(floor=True), arm-like pectorals that step with gait(), _floor()), muted
natural colours; the coral reef rules: the body never moves - only fins, the ray's belly wave, the walking 'arms', tails and lures.
Photos: Wikimedia Commons (27 Nov 2026), refs in Claude outputs/pipeline_study/refs_ce6.  No mouths (rule G).
usage: python remake_v3_ce6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw
from volume import *
from pfdraw import Creature, EYE_K, EYE_W
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_c import line
from sp_a import BEND, FL
from remake_v3_cs7 import amp
from remake_v3_cs8 import gait
from remake_v3_fs2 import fx
from remake_v3_cw6 import fin_d, _floor
from remake_v3_ms5 import ripple
from remake_v3_ce5 import paddle
from pfdraw import darken_lab, mix

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


# ------------------------------------------------------------------------------------------------ bluespotted ribbontail ray 50x12
# ribbontail_04 / _08 (+ _05 / _11): seen side on like the house whipray (bb6, the drawing Khoi chose): a lens disc, domed top, flat
# underside; OLIVE-TAN with bright BLUE SPOTS, a paler underside; the eyes raised and yellow-rimmed, the spiracle behind; a fairly short
# thick tail with two BLUE STRIPES along its sides and a flat fin fold under it.  The body never moves: the belly wave runs under the
# disc (move), the tail tip sways.
def ribbontail_ray(f, md='move'):
    W, H = 50, 12
    floor = H - 1 - 1
    x0, x1, xc = 18, 47, 33
    ph = ([0, 1, 0, -1] if md == 'move' else [0, 0.5, 0, -0.5])[f] * math.pi / 2
    sway = ([0, 1, 0, -1] if md == 'move' else [0, 0, 1, 0])[f]
    pal = dict(ol=C(34, 16, 75), lit=C(66, 26, 85), base=C(58, 26, 82), deep=C(50, 24, 80), under=C(80, 12, 80),
               edge=C(42, 16, 74), spot=C(56, 46, 262), pale=C(84, 12, 80), blue=C(52, 44, 262))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    def put(x, y, c):
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    def dome(x):
        r = (x - xc) / ((x1 - xc) if x >= xc else (xc - x0))
        return max(0.0, 1 - r * r) ** 0.75, r
    tip_y = floor - 2 - sway                                                                            # the tail, 2 px with blue sides
    for x in range(x0 + 2, 1, -1):
        t = (x0 + 2 - x) / float(x0); top = int(round((floor - 2) + (tip_y - (floor - 2)) * t))
        th = 2 if x > 6 else 1
        for d in range(th): put(x, top + d, pal['blue'] if (d == 0 and x % 3 != 0 and th == 2) else pal['base'])
        if x > 8 and x % 2 == 0: put(x, top + th, pal['under'])                                     # the fin fold under the tail
    for x in range(x0, x1 + 1):
        dm, r = dome(x)
        ty = int(round(floor - 0.6 - 5.6 * dm)); by = max(ty, int(round(floor - 0.2 - 1.4 * (r * r) ** 1.5)))
        for y in range(ty, by + 1):
            if by - ty <= 1: c = pal['edge'] if y == ty else pal['under']
            elif y == ty: c = pal['ol']
            elif y == ty + 1: c = pal['lit']
            elif y == by: c = pal['edge']
            elif y == by - 1: c = pal['under']
            else: c = pal['base'] if y < ty + (by - ty) * 0.55 else pal['deep']
            put(x, y, c)
        env = min(1.0, (x - x0) / 5.0, (x1 - x) / 5.0)
        n = int(round(max(0.0, env) * (1 + math.sin(2 * math.pi * (x - x0) / 14.0 + ph)))) if md == 'move' else \
            int(round(max(0.0, env) * (0.5 + 0.5 * math.sin(2 * math.pi * (x - x0) / 14.0 + ph))))
        if n > 0 and by - ty > 1:
            for y in range(by, by + n): put(x, y, pal['under'])
            put(x, by + n, pal['edge'])
    rnd = random.Random(7)
    for i, x in enumerate(range(x0 + 3, x1 - 2, 3)):                                                 # the blue spots, scattered
        dm, r = dome(x); ty = int(round(floor - 0.6 - 5.6 * dm))
        for dy in ((2, 4) if i % 2 == 0 else (3,)):
            if rnd.random() < 0.7 and ty + dy < floor - 1: put(x + rnd.randint(-1, 0), ty + dy, pal['spot'])
    xe = 41; dm, r = dome(xe); te = int(round(floor - 0.6 - 5.6 * dm))
    put(xe, te - 1, C(76, 50, 90)); put(xe, te - 2, EYE_K); put(xe - 1, te - 1, C(76, 50, 90))      # the raised yellow-rimmed eye
    put(xe - 3, te, pal['ol'])                                                                        # spiracle
    return _floor(im)


# ------------------------------------------------------------------------------------------------ tasselled wobbegong 60x14
# wobbegong_10 / _11 (+ _03 / _04): a FLAT carpet shark lying on the floor, the broad flat head edged all round the front with a
# FRINGE of branched skin TASSELS; tan with a fine dark RETICULATED net and darker saddles; two dorsals set far back, a low tail;
# broad pectorals and pelvics spread on the sand.  It creeps: the pectoral and pelvic 'feet' step, the tail sways; the body still.
def tasselled_wobbegong(f, md='move'):
    W, H = 60, 14
    cr = Creature(W, H)
    outline(cr, 8, 56, top=[(0, 9.6), (0.2, 8.4), (0.45, 7.2), (0.65, 6.8), (0.85, 7.2), (0.95, 8.2), (1, 10)],
            bot=[(0, 11), (0.2, 11.6), (0.5, 12), (0.85, 12), (1, 11.4)])
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.4, tail_steps=0)
    V.fill(lambda x, y, u, v: (64, 22, 78) if v > 0.75 else (56, 22, 75))
    V.mark(dots(cr, 0.04, 0.96, 0.05, 0.75, 2, 2, jit=0, seed=611), dk=-2)                           # the fine dark net
    V.mark(dots(cr, 0.1, 0.9, 0.1, 0.5, 7, 3, shape=((0, 0), (1, 0), (2, 0), (1, 1)), jit=1, seed=612), dk=-3)   # darker saddles
    V.apply(); finish(cr)
    b, fl = amp(f, md); st, tw = gait(f, md)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(50, 16, 75))
    tas, tas_d = C(82, 18, 82), C(64, 24, 78)                                                         # Khoi: the fringe must read
    for x in range(at(cr, 0.8), cr.x1 + 1):
        y = cr.prof[x][1]
        n = 3 if x % 2 == 0 else 2                                                                    # branched tassels hanging down
        for k in range(1, n + 1): cr.extra.append((x, min(H - 1, y + k), A(tas if k < n else tas_d)))
        if x % 3 == 0: cr.extra.append((x - 1, min(H - 1, y + n), A(tas)))
    t, bb_ = cr.prof[cr.x1]
    for k, (dx, dy) in enumerate(((1, 0), (2, 1), (1, 2), (2, -1), (3, 1))):                         # tassels in front of the snout
        cr.extra.append((cr.x1 + dx, bb_ - 1 + dy, A(tas if k % 2 == 0 else tas_d)))
    for u, d in ((0.72, st), (0.3, -st)):                                                            # pectoral and pelvic feet spread on the sand
        x = at(cr, u)
        for p in line((x, cr.prof[x][1]), (x - 3 + d, H - 1)) + line((x + 1, cr.prof[x][1]), (x - 2 + d, H - 1)):
            cr.extra.append((p[0], p[1], A(C(52, 22, 75))))
    fins = [fp.tail(cr, 7, 2.5, 'pointed', bend=b * 0.5),
            fp.edge(cr, 0.2, 0.3, 3, 'rounded', lean=0.5, flut=fl * 0.5),
            fp.edge(cr, 0.07, 0.16, 2.5, 'rounded', lean=0.5, flut=fl * 0.5)]
    fx(fins, *[fin_d(C(54, 22, 75), C(60, 20, 75), rays='none')] * 3)
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False)))


# ------------------------------------------------------------------------------------------------ clown frogfish 30x22
# frogfish_04 / _12 (+ _06): a globular, lumpy anglerfish; WHITE with big RED-BROWN saddles edged darker and small warts; the fins
# rimmed red-brown, the tail banded; the first dorsal spine a short ROD with a lure over the snout; it WALKS on arm-like pectorals and
# pelvics ('hands'), which step in turn; the body still.
def clown_frogfish(f, md='move'):
    W, H = 30, 22
    cr = Creature(W, H)
    outline(cr, 7, 26, top=[(0, 13.4), (0.2, 10.8), (0.45, 7.4), (0.7, 6.4), (0.88, 7.4), (1, 11.2)],                # sits low on the floor
            bot=[(0, 15.4), (0.2, 17.6), (0.5, 19.6), (0.78, 19.4), (0.95, 17.2), (1, 14.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    sad = lambda x, y, u, v: (0.18 < u < 0.4 and v < 0.7) or (0.58 < u < 0.76 and v < 0.5) or (0.82 < u < 0.92 and 0.3 < v < 0.6)
    V.fill(lambda x, y, u, v: (44, 40, 30) if sad(x, y, u, v) else (88, 8, 85))
    V.mark(dots(cr, 0.08, 0.95, 0.15, 0.85, 3, 3, jit=1, seed=631), dk=-1)                           # small warts
    V.apply(); finish(cr)
    b, fl = amp(f, md); st, tw = gait(f, md)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 2, C(70, 20, 60))
    xr = at(cr, 0.95); yr = cr.prof[xr][0]                                                           # the rod and its lure
    rod = line((xr, yr - 1), (xr + 1, yr - 3 - (tw > 0)))
    for p in rod: cr.extra.append((p[0], p[1], A(C(70, 10, 80))))
    lx, ly = rod[-1]; cr.extra += [(lx + 1, ly, A(C(84, 10, 85))), (lx + 1, ly - 1, A(C(78, 20, 60)))]
    brown, rim = C(44, 40, 30), C(34, 40, 30)
    skin, skin_d = C(84, 8, 85), C(70, 10, 82)
    # Khoi 27 Nov: ONE pair of legs - the two PECTORAL fins, one each side of the body, broad PADDLES (not thin legs); the belly lies
    # close to the surface; it crawls by rowing the two paddles. Side on: the near paddle over the flank, the far one a step behind
    # it, darker; both swing together (reach forward / plant / push back), never staggered; the body never moves.
    # slanted like oars, from the low flank down and back to the floor; they row a little (reach / plant / push) together
    xr = at(cr, 0.56); yr = ypos(cr, xr, 0.5)
    ang = ((58, 70, 58, 46) if md == 'move' else (58, 61, 58, 55))[f]                                # degrees below 'straight back'
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.5),
            fp.edge(cr, 0.12, 0.52, 3, 'rounded', lean=0.4, flut=fl * 0.6),
            fp.edge(cr, 0.1, 0.36, 2.5, 'rounded', up=False, lean=0.4, flut=-fl * 0.6)]
    fx(fins, *[fin_d(C(86, 8, 85), rim, tip_from=0.6, rays='none', bands=(rim, 3))] * 3)
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False))
    return frog_paddles(im, cr, (xr, yr), 8.5, ang, skin, rim)


def frog_paddles(im, cr, root, L, ang, skin, rim):
    """the frogfish's ONE pair of pectoral paddles, one each side, rowing together. The belly lies on the floor row (the body set
    down by its own lowest pixel, the same every frame). Far paddle: behind the body, 2 px back, darker. Near paddle: over the low
    flank - one mass with the body (no edge on its upper side, a lighter blade, a mid-tone under-edge), and past the body a normal
    outlined blade whose red-rimmed fan lies flat on the floor."""
    W, H = im.size
    dy = H - 1 - max(y for x, y in cr.body)
    body = Image.new('RGBA', (W, H), (0, 0, 0, 0)); body.alpha_composite(im, (0, dy))
    bpx = body.load()
    ol = bpx[at(cr, 0.55), H - 1][:3]                                                               # the body's own outline colour
    hi, lo, far_k = mix(skin, (255, 255, 255), 0.3), darken_lab(skin, 32, 1.0), 16
    a = math.radians(ang); ax, ay = -math.cos(a), math.sin(a)
    nx, ny = -ay, ax
    def blade(dx):
        x0, y0 = root[0] + dx, root[1] + dy
        P = lambda t, w: (x0 + ax * t + nx * w, y0 + ay * t + ny * w)
        # a fleshy ARM (3 px) to a narrower wrist, then the HAND - a broad fan, widest at its rounded end
        half = [(0, 1.7), (0.5 * L, 1.3), (0.68 * L, 1.6), (0.86 * L, 2.7), (L, 2.4)]
        poly = [P(t, -w) for t, w in half] + [P(L + 0.6, 0)] + [P(t, w) for t, w in reversed(half)]
        m = Image.new('L', (W * 4, H * 4)); ImageDraw.Draw(m).polygon([(u * 4 + 2, v * 4 + 2) for u, v in poly], fill=255)
        m = m.resize((W, H), Image.BOX); mp = m.load()
        pts = {(x, y) for x in range(W) for y in range(H) if mp[x, y] > 110}
        tip = lambda x, y: (x - x0) * ax + (y - y0) * ay > 0.66 * L
        return pts, tip
    def paint(px, pts, tip, near):
        for (x, y) in pts:
            if not 0 <= x < W: continue
            nb = [(x + i, y + j) in pts for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))]
            edge = not all(nb)
            on_body = bool(bpx[x, y][3])
            if near and on_body and not tip(x, y):
                under = (x, y + 1) not in pts or (x - 1, y) not in pts                                # its lower-back side only
                c = lo if under else hi
            elif tip(x, y):                                                                          # the hand: pale, its fringe red
                c = (rim if (x + y) % 2 or not on_body else mix(rim, ol, 0.5)) if edge else mix(skin, rim, 0.18)
            else:
                c = ol if edge else skin
            if not near: c = darken_lab(c, far_k, 1.0)
            px[x, y] = tuple(int(v) for v in c) + (255,)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); opx = out.load()
    paint(opx, *blade(-3), near=False)
    out.alpha_composite(body); opx = out.load()
    paint(opx, *blade(0), near=True)
    return out


# ------------------------------------------------------------------------------------------------ leaf scorpionfish 30x24
# leafscorp_08 / _10 (+ _02 / _05): a thin, deep, leaf-like scorpionfish; YELLOW (also red, brown, white phases) mottled paler; the
# DORSAL a tall SAIL from just behind the eyes to the tail, its edge ragged; small skin flaps; it rocks like a drifting leaf - here the
# sail edge ripples and the pectoral 'hand' steps on the floor; the body still.
def leaf_scorpionfish(f, md='move'):
    W, H = 30, 24
    cr = Creature(W, H)
    outline(cr, 6, 26, top=[(0, 13.6), (0.2, 12), (0.5, 10.6), (0.78, 10.2), (0.92, 11.4), (1, 14)],
            bot=[(0, 15.6), (0.2, 17.4), (0.5, 19.6), (0.8, 19.4), (0.95, 17.4), (1, 15.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (80, 58, 95) if v > 0.7 else (76, 62, 92))
    V.mark(dots(cr, 0.06, 0.9, 0.1, 0.8, 3, 3, jit=1, seed=641), fixed=C(86, 40, 98))               # paler mottling
    V.apply(); finish(cr)
    b, fl = amp(f, md); st, tw = gait(f, md)
    xe = at(cr, 0.84); cr.eye = (xe, cr.prof[xe][0] + 2, C(66, 50, 90))
    x = at(cr, 0.6)
    for p in line((x, cr.prof[x][1] - 1), (x - 2 + st, H - 1)):                                       # the pectoral 'hand'
        cr.extra.append((p[0], p[1], A(C(70, 60, 90))))
    sail = ripple(cr, f, 0.04, 0.86, 7.0, 1.0, waves=1.6)                                            # the tall ragged sail
    fins = [fp.tail(cr, 4, 4, 'rounded', bend=b * 0.4), sail,
            fp.edge(cr, 0.1, 0.36, 4, 'rounded', up=False, lean=0.4, flut=-fl * 0.6)]
    fx(fins, *[fin_d(C(76, 60, 92), C(82, 48, 96), rays='lines')] * 3)
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False))
    px = im.load()
    for xx in range(cr.x0, cr.x1):                                                                    # the ragged sail edge
        col = [y for y in range(H) if px[xx, y][3] and (xx, y) not in cr.body and y < cr.prof.get(xx, (H, H))[0]]
        if col and xx % 3 == 0: px[xx, min(col)] = (0, 0, 0, 0)
    return _floor(im)


SPECIES = {
    'ce_ribbontail_ray_move_50x12_4f.png': (ribbontail_ray, 50, 12, 2),
    'ce_tasselled_wobbegong_move_60x14_4f.png': (tasselled_wobbegong, 60, 14, 2),
    'ce_clown_frogfish_move_30x22_4f.png': (clown_frogfish, 30, 22, 2),
    'ce_leaf_scorpionfish_move_30x24_4f.png': (leaf_scorpionfish, 30, 24, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
