"""Remake v3, underwater cave batch 4 (the big ones, uc size plan, Khoi 26 Nov): goliath grouper (the showpiece, 72), dusky
grouper, atlantic tarpon, nurse shark, sand tiger shark, spotted moray, european conger (48-64).  Rendering: volume.py; fins by
paired.py.  Every body TRACED from photos with shapes.outline() (rule A) and compared with the approved fish of the same kind:
two groupers that differ in bulk and pattern (the massive pale-barred goliath, the dark marbled dusky with white fin edges), the
silver tarpon with its jutting jaw and thread ray, two sharks that differ in head and tail (the blunt barbelled nurse shark with a
long low upper lobe, the pointed ragged-toothed sand tiger with spots), two eels that differ from the ms european eel and from each
other (the spotted moray: no pectorals, an open toothy mouth, a dorsal from the head; the grey conger: pectorals, a black-edged
dorsal starting behind them).  Sharks: a heterocercal tail (a long upper lobe) built by hand.  Eels: static body, rippling fin
folds (ms5 ripple()).  Sizes: goliath 110x48 -> 72x30, dusky 72x34 -> 60x26, tarpon 106x40 -> 60x24, nurse 108x32 -> 64x20,
sand tiger 116x34 -> 64x22, moray 76x24 -> 56x16, conger 86x24 -> 60x16.  Photos: Wikimedia Commons / iNaturalist / FishBase.
usage: python remake_v3_uc4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge
from remake_v3_ms5 import ripple

P = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def paint(im, pts, col, a=255, only_empty=True):
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and (not only_empty or px[x, y][3] == 0): px[x, y] = P(col, a)


def blotches(cr, n, u0, u1, v0, v1, seed, size=2):
    random.seed(seed); pts = []
    for _ in range(n):
        x = at(cr, random.uniform(u0, u1)); y = ypos(cr, x, random.uniform(v0, v1))
        pts += [(x + dx, y + dy) for dx in range(size) for dy in range(size) if random.random() < 0.85]
    return pts


def hetero_tail(cr, f, up, low, rise=0.55):
    """a shark tail: a long UPPER lobe rising back from the top of the peduncle, a short lower lobe; swings with the frame"""
    b = BEND[f]; x0 = cr.x0; t, bt = cr.prof[x0]; px = {}
    for k in range(up + 1):                                                                           # upper lobe, tapering
        x = x0 - k; yc = t + 1 - k * rise + b * k / up * 1.2
        w = max(1, int(round(4.2 * (1 - k / (up + 1)) ** 0.8 + 0.4)))
        for d in range(w): px[(x, int(round(yc)) + d)] = 1.0
    for k in range(low + 1):                                                                          # lower lobe
        x = x0 - k; yc = bt - 1 + k * 0.6 + b * k / max(1, low) * 0.6
        w = max(1, int(round(3.2 * (1 - k / (low + 1)) + 0.4)))
        for d in range(w): px[(x, int(round(yc)) - d)] = 1.0
    return dict(px={p: v for p, v in px.items() if p not in cr.body and 0 <= p[1] < cr.h and 0 <= p[0] < cr.w}, col=(0, 0, 0))


def shark_lobe(cr, L, rise, lower=0, sway=0.0, hb=None):
    """Khoi-style fix (26 Nov): a shark's UPPER TAIL LOBE is part of the body silhouette, not a fin stuck on - extend cr.prof back
    from the peduncle: the lobe tapers from the peduncle height to a 1 px tip while its centre line rises `rise` px per px; the
    outline then runs round body and lobe in one line.  A short lower lobe (`lower` px) is returned as a fin."""
    xp = cr.x0; t, b = cr.prof[xp]; h0 = hb or (b - t); yc0 = (t + b) / 2.0
    for k in range(1, L + 1):
        hk = max(1.0, h0 * (1 - k / (L + 1)) ** 0.45); yc = yc0 - rise * k + sway * (k / L) ** 1.5
        cr.prof[xp - k] = (int(round(yc - hk / 2)), int(round(yc - hk / 2)) + max(1, int(round(hk))) - 1)
    cr.x0 = xp - L
    px = {}
    for k in range(lower):
        x = xp - 1 - k; y0 = b + 1 + int(k * 0.7 + sway * 0.4 * k / max(1, lower))
        for d in range(max(1, 4 - k // 2)): px[(x + d, y0)] = 1.0
    return dict(px={q: 1.0 for q in px if q not in cr.body}, col=(0, 0, 0))


# ------------------------------------------------------------------------------------------------ goliath grouper 72x30
# photos (Epinephelus itajara; wrecks and caves - the showpiece): a MASSIVE, broad-headed grouper, L/D ~3, a huge mouth, small eyes;
# yellowish-olive to brown with FAINT DARK irregular BARS on the body and small BLACK SPOTS on the head and fins; all fins ROUNDED,
# the soft dorsal and anal large, a rounded tail.
def goliath_grouper(f):
    W, H = 72, 30
    cr = Creature(W, H)
    outline(cr, 9, 66, top=[(0, 13.4), (0.12, 12), (0.34, 8.6), (0.56, 6.8), (0.74, 6.8), (0.88, 8.2), (0.97, 11), (1, 13)],
            bot=[(0, 17), (0.12, 18.8), (0.36, 22.4), (0.6, 23.4), (0.8, 23), (0.92, 21), (0.99, 18), (1, 16.4)])
    narrow_mouth(cr, 3, drop=0.2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (60, 22, 82) if mixed_edge(x, y, u, v, 0.76) else (50, 24, 80))
    for u in (0.14, 0.3, 0.46, 0.62): V.mark(vbar(cr, u, 0.06, 0.7, w=3), dk=-3)                     # faint dark bars
    V.mark(dots(cr, 0.78, 0.98, 0.1, 0.7, 2, 2, jit=1, seed=161), fixed=C(22, 10, 70))                # black head spots
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(46, 30, 80))
    b = BEND[f]; m, sp = C(46, 22, 80), C(22, 10, 70)
    fins = [fp.tail(cr, 8, 8, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.46, 0.74, 4, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.12, 0.46, 6, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.12, 0.32, 6, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 6, width=3, angle=38, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(52, 20, 80), spots=(sp, 2, 2, 1))] * 4, dict(col=m, tip=C(52, 20, 80), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ dusky grouper 60x26
# photos (Epinephelus marginatus; Mediterranean caves): SLIMMER and DARKER than the goliath, L/D ~3.4; dark REDDISH-BROWN MARBLED with
# irregular PALE YELLOWISH blotches; the dorsal, anal and tail with a bright WHITE / pale ORANGE EDGE; a rounded tail, a big jaw.
def dusky_grouper(f):
    W, H = 60, 26
    cr = Creature(W, H)
    outline(cr, 8, 56, top=[(0, 11.6), (0.14, 10.6), (0.4, 8), (0.62, 7.2), (0.82, 7.6), (0.95, 9.4), (1, 11.6)],
            bot=[(0, 14.6), (0.14, 16), (0.4, 18.6), (0.66, 19), (0.86, 18.2), (0.96, 16.2), (1, 14)])
    narrow_mouth(cr, 4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (44, 30, 50) if v > 0.76 else (34, 28, 45))
    V.mark(blotches(cr, 20, 0.06, 0.9, 0.08, 0.74, 162), fixed=C(60, 34, 75))                        # pale marbling
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(50, 30, 50))
    b = BEND[f]; m, edge = C(32, 26, 45), C(86, 20, 70)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.44, 0.74, 3.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.12, 0.44, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.12, 0.3, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 5, width=2, angle=40, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=edge, tip_from=0.82)] * 4, dict(col=m, tip=C(40, 26, 45), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ atlantic tarpon 60x24
# photos (Megalops atlanticus; cave mouths at dusk): a big SILVER herring-like fish, L/D ~3.6, HUGE mirror SCALES, a big eye (no mouth drawn, Khoi 26 Nov)
#; blue-grey back, bright silver flank; one dorsal whose LAST RAY is a long THREAD, a deeply
# FORKED tail.
def atlantic_tarpon(f):
    W, H = 60, 24
    cr = Creature(W, H)
    outline(cr, 10, 55, top=[(0, 11.2), (0.12, 10.2), (0.35, 8.0), (0.5, 7.4), (0.7, 7.8), (0.86, 8.8), (0.96, 10), (1, 10.6)],   # real proportions (Khoi 28 Nov):
            bot=[(0, 13.4), (0.14, 14.8), (0.38, 16.8), (0.52, 17.0), (0.72, 16.2), (0.88, 14.6), (0.97, 13), (1, 12.2)])   # deepest mid-body, the head tapering
    narrow_mouth(cr, 3, drop=-0.8)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (48, 12, 240) if v < 0.28 + hd(u) else ((86, 3, 220) if v > 0.7 else (80, 5, 230)))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark([(x, y) for x in range(at(cr, 0.06), at(cr, 0.82)) for y in range(ypos(cr, x, 0.2), ypos(cr, x, 0.84))
            if (x + 3 * y) % 7 == 0], dk=-2)                                                           # big scale edges
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(72, 6, 230))
    b = BEND[f]
    fins = [fp.tail(cr, 9, 8, 'forked', bend=b, fork=0.7),
            fp.edge(cr, 0.46, 0.6, 6, 'falcate', lean=0.95, flut=FL[f] * 0.5),
            fp.edge(cr, 0.16, 0.32, 4, 'falcate', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.56, 4, width=2, angle=42, flut=FL[f])]
    fx(fins, *[dict(col=C(62, 8, 240), tip=C(68, 6, 240))] * 4)
    im = cr.render(paired(cr, fins, f))
    sw = [0, 1, 0, -1][f]; xa = at(cr, 0.46)                                                     # the last dorsal ray drawn out
    pts = [(xa, cr.prof[xa][0] - 1), (xa - 1, cr.prof[xa - 1][0] - 2)]                               # into a THREAD, from the rear of
    pts += [(x, cr.prof[x][0] - 2 - (1 if x > xa - 4 else 0) + (sw if x < xa - 7 else 0)) for x in range(xa - 2, at(cr, 0.26), -1)]
    paint(im, pts, C(72, 6, 240), 220)                                                               # the dorsal back along the back
    return im


# ------------------------------------------------------------------------------------------------ nurse shark 64x20
# photos (Ginglymostoma cirratum; resting in caves): a heavy, smooth BROWN shark, a BROAD BLUNT rounded head with small eyes and
# fleshy BARBELS at the nostrils, a small mouth well under the snout; TWO ROUNDED DORSALS of similar size set FAR BACK, broad
# rounded pectorals; a long LOW upper tail lobe with almost no lower lobe.
def nurse_shark(f):
    W, H = 64, 20
    cr = Creature(W, H)
    outline(cr, 17, 62, top=[(0, 10.4), (0.12, 9.6), (0.4, 7.2), (0.66, 6.6), (0.86, 7), (0.96, 8.2), (1, 10)],
            bot=[(0, 12.4), (0.14, 13), (0.4, 14.4), (0.7, 14.6), (0.9, 14), (0.98, 12.8), (1, 11.6)])
    lower = shark_lobe(cr, 13, 0.22, lower=3, sway=BEND[f] * 1.6, hb=4)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (60, 18, 70) if v > 0.78 else ((43, 20, 72) if v < 0.35 else (46, 20, 72)))
    V.mark([(x, y) for (x, y) in V.mat if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)      # 27 Nov audit: fine texture
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.36, C(40, 20, 70))
    t, bb = cr.prof[cr.x1]; barbel(cr, (cr.x1, bb - 2), [(1, 1), (0, 3)], C(56, 18, 70), sway=FL[f])
    b = BEND[f]; m = C(42, 20, 72)
    fins = [lower,
            fp.edge(cr, 0.52, 0.62, 5, 'rounded', lean=0.5, flut=FL[f] * 0.4),
            fp.edge(cr, 0.36, 0.46, 4, 'rounded', lean=0.5, flut=FL[f] * 0.4),
            fp.edge(cr, 0.3, 0.38, 3, 'triangle', up=False, lean=1.1, flut=-FL[f] * 0.3),
            fp.blade(cr, 0.78, 6, width=3, angle=35, flut=FL[f]),
            fp.blade(cr, 0.5, 4, width=2, angle=28, flut=-FL[f])]
    fx(fins, *[dict(col=m, tip=C(52, 16, 72), rays='none', alpha=(226, 206))] * 6)                 # 27 Nov audit: translucent fins
    return cr.render(paired(cr, fins, f, pelvic=False))


# ------------------------------------------------------------------------------------------------ sand tiger shark 64x22
# photos (Carcharias taurus; caves and wrecks): a BULKY shark with a humped back, a POINTED conical snout and a mouth full of RAGGED
# protruding TEETH; light grey-brown with scattered REDDISH-BROWN SPOTS on the rear half; TWO DORSALS of nearly equal size, a long
# upper tail lobe and a short lower one.
def sand_tiger_shark(f):
    W, H = 64, 22
    cr = Creature(W, H)
    outline(cr, 16, 62, top=[(0, 11.8), (0.12, 10.6), (0.35, 8.2), (0.52, 7.0), (0.7, 7.6), (0.85, 8.8), (0.95, 10.2), (1, 11.4)],   # real proportions (Khoi 28 Nov):
            bot=[(0, 13.6), (0.14, 14.4), (0.4, 15.8), (0.55, 16.0), (0.75, 15.2), (0.9, 13.8), (1, 12.2)])                    # deepest at the 1st dorsal, conical snout
    lower = shark_lobe(cr, 12, 0.62, lower=6, sway=BEND[f] * 1.6, hb=5)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (82, 6, 70) if mixed_edge(x, y, u, v, 0.7) else (62, 10, 70))
    V.mark(dots(cr, 0.24, 0.62, 0.1, 0.6, 3, 2, jit=1, seed=163), fixed=C(44, 26, 50))                  # reddish-brown spots
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(40, 10, 70))
    b = BEND[f]; m = C(58, 10, 70)
    fins = [lower,
            fp.edge(cr, 0.54, 0.64, 5, 'triangle', lean=0.6, flut=FL[f] * 0.4),
            fp.edge(cr, 0.36, 0.46, 4.5, 'triangle', lean=0.6, flut=FL[f] * 0.4),
            fp.edge(cr, 0.3, 0.37, 2.5, 'triangle', up=False, lean=1.1, flut=-FL[f] * 0.3),
            fp.blade(cr, 0.78, 6, width=3, angle=40, flut=FL[f]),
            fp.blade(cr, 0.48, 3, width=2, angle=28, flut=-FL[f])]
    fx(fins, *[dict(col=m, tip=C(64, 8, 70), rays='none', alpha=(240, 228))] * 6)
    im = cr.render(paired(cr, fins, f, pelvic=False))
    return im


# ------------------------------------------------------------------------------------------------ spotted moray 56x16
# photos (Gymnothorax moringa; cave holes): a THICK, muscular eel, NO PECTORAL FINS, a big head with the MOUTH OPEN showing teeth;
# pale yellowish-white DENSELY SPOTTED and blotched dark brown-black; ONE fin fold starting right behind the HEAD running over the
# back round the tail and under it.  Static body; the fold ripples.
def spotted_moray(f):
    W, H = 56, 16
    cr = Creature(W, H)
    outline(cr, 3, 53, top=[(0, 8), (0.2, 7), (0.5, 5.8), (0.8, 5.2), (0.92, 5.2), (1, 6.4)],
            bot=[(0, 9), (0.2, 10.2), (0.5, 11.2), (0.8, 11.6), (0.94, 11.2), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (82, 20, 90) if v > 0.76 else (76, 22, 88))
    V.mark(blotches(cr, 60, 0.0, 0.98, 0.02, 0.9, 164, size=2), fixed=C(26, 14, 60))                 # dense dark spots
    V.apply(); finish(cr)
    eye_at(cr, 0.95, 0.26, C(60, 30, 90))
    mem, sp = C(70, 22, 88), C(28, 14, 60)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.0, 0.86, 1.8, 0.8, waves=2.4),
            ripple(cr, f, 0.0, 0.5, 1.5, 0.7, waves=2.4, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=C(76, 20, 88), rays='none', spots=(sp, 2, 2, 1))] * 3)
    im = cr.render(fins)
    return im


# ------------------------------------------------------------------------------------------------ european conger 60x16
# photos (Conger conger; Mediterranean cave crevices): a LONG thick SCALELESS eel, a big head with THICK LIPS and a BIG EYE; plain
# GREY to grey-brown, a paler belly; PECTORAL FINS; the dorsal starting just BEHIND the pectorals, the dorsal and anal with a BLACK
# EDGE, joined round the tail.  Static body; the fold ripples.
def european_conger(f):
    W, H = 60, 16
    cr = Creature(W, H)
    outline(cr, 3, 57, top=[(0, 8.2), (0.2, 7.4), (0.5, 6.2), (0.8, 5.6), (0.93, 5.8), (1, 7)],
            bot=[(0, 9), (0.2, 10), (0.5, 11), (0.8, 11.4), (0.94, 11), (1, 9.4)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 4, 230) if v > 0.76 else ((48, 5, 230) if v < 0.35 else (52, 5, 230)))
    V.mark([(x, y) for (x, y) in V.mat if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4], dk=-1)      # 27 Nov audit: fine texture
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.3, C(64, 4, 230))
    mem, edge = C(48, 5, 230), C(16, 4, 230)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.0, 0.74, 1.8, 0.8, waves=2.4),
            ripple(cr, f, 0.0, 0.56, 1.6, 0.7, waves=2.4, up=False, lag=0.8)]
    fx(fins, dict(col=mem, tip=edge, rays='none'), *[dict(col=mem, tip=edge, tip_from=0.6, rays='none')] * 2)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.8, pect_v=0.55))


SPECIES = {
    'uc_goliath_grouper_swim_72x30_4f.png': (goliath_grouper, 72, 30, 1),
    'uc_dusky_grouper_swim_60x26_4f.png': (dusky_grouper, 60, 26, 1),
    'uc_atlantic_tarpon_swim_60x24_4f.png': (atlantic_tarpon, 60, 24, 1),
    'uc_nurse_shark_swim_64x20_4f.png': (nurse_shark, 64, 20, 1),
    'uc_sand_tiger_shark_swim_64x22_4f.png': (sand_tiger_shark, 64, 22, 1),
    'uc_spotted_moray_swim_56x16_4f.png': (spotted_moray, 56, 16, 1),
    'uc_european_conger_swim_60x16_4f.png': (european_conger, 60, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
