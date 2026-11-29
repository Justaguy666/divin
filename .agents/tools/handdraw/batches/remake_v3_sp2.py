"""Remake v3, cold seep batch 2 (eels and long fish): northern cutthroat eel, pelican eel, pacific blackdragon, giant cusk-eel,
ghost catshark.  Rendering: volume.py, checked against creature_style_standard.md.  Bodies TRACED from photos (rule A), each its own
build and different from the approved eels / cusk-eels / sharks (uc moray, conger, cusk eel, brotula, nurse / sand tiger, cw
dogfish): the cutthroat eel a slim grey-brown eel with big eyes and pectorals, the gill slits low on the throat; the pelican eel a
HUGE loose-jawed head on a thin WHIP tail with a red light at its tip (rule G exception: its jaws are drawn); the blackdragon a black
serpentine ribbon with photophore rows and a chin barbel with a glowing bulb; the giant cusk-eel a heavy pale GOLDEN cusk-eel with a
big head and throat filaments; the ghost catshark a soft pale shark with a long flat snout, small dorsals set far back, a long anal
and a LOW tail.  Eels keep a static body and ripple their fin folds.  No mouths except the pelican eel (Khoi 26 Nov).
Photos: Wikimedia Commons / NOAA Ocean Exploration / MBARI / FishBase (26 Nov 2026).
usage: python remake_v3_sp2.py  -> sheets in hd_paths.OUT"""
import sys, os, math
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
from remake_v3_ms5 import ripple
from remake_v3_uc4 import shark_lobe
from remake_v3_sp1 import paint, head_tpl, redraw_eye, TOOTH

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def column_body(px, cols, pal, ol):
    """paint a body given per-column (top, bottom) rows: outline top / bottom, a lit row under the top, base, a darker lower part"""
    for x, (t, b) in cols.items():
        for y in range(t, b + 1):
            if y == t or y == b: c = ol
            elif y == t + 1: c = pal[0]
            elif y >= b - 1 and b - t > 3: c = pal[2]
            else: c = pal[1]
            px[x, y] = A(c)


# ------------------------------------------------------------------------------------------------ northern cutthroat eel 56x14
# photos (Synaphobranchus kaupii): a slim, plain GREY-BROWN eel, darker above, paler grey below, a pointed snout overhanging, BIG
# EYES, the GILL SLITS low on the throat (a dark slit under the head - its name), small PECTORALS; the dorsal starting a little ahead
# of the anal, both folds joining round the tail.  Static body, the folds ripple.
def northern_cutthroat_eel(f):
    W, H = 56, 14
    cr = Creature(W, H)
    outline(cr, 3, 53, top=[(0, 6.8), (0.2, 6.2), (0.5, 5.2), (0.8, 4.8), (0.93, 5), (1, 6)],
            bot=[(0, 7.6), (0.2, 8.4), (0.5, 9.4), (0.8, 9.6), (0.94, 9.2), (1, 7.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 6, 60) if v > 0.6 else (40, 8, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.95, 0.3, C(66, 10, 90))
    xg = at(cr, 0.86); cr.extra += [(xg, cr.prof[xg][1], A(C(18, 8, 60))), (xg + 1, cr.prof[xg][1], A(C(18, 8, 60)))]   # low gill slit
    mem = C(46, 8, 60)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.0, 0.66, 1.6, 0.7, waves=2.4),
            ripple(cr, f, 0.0, 0.58, 1.4, 0.6, waves=2.4, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=C(54, 8, 60), rays='none', alpha=(225, 205))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.86, pect_v=0.5))


# ------------------------------------------------------------------------------------------------ pelican eel 64x18
# v3 (Khoi 26 Nov: from the NORFANZ photo + more references - MBARI DSG, FishBase, Fishes of Australia, Australian Museum), built on
# serpent.py.  The SKULL is tiny, the JAWS huge: the upper jaw a long tapering BEAK from a deep shoulder to a sharp tip, the tiny eye
# near the tip; the LOWER JAW a thin ROD hinged far back under a downward HOOK, the gape a long narrow V (half the length before the
# vent) with the dark pouch skin at its back and a few small teeth (rule G exception); a TINY pectoral behind the head; the LONG low
# DORSAL starting over the shoulder and running to the tail, a thin PALE LINE beside it, a low anal from the vent; the body thins into
# a very long compressed WHIP ending in a pink luminous TAIL ORGAN with small tentacles that flashes red.  Ultra-black.
def pelican_eel(f):
    from serpent import Serpent
    W, H = 64, 18
    s = Serpent(W, H, base=(24, 5, 300), lit_dl=9, ol_dl=12)
    sw = [0, 1, 0, -1][f]

    def depth(x):
        if x < 16: return 1
        if x < 30: return 2 + (x - 16) / 14.0 * 2
        return 4 + (x - 30) / 13.0 * 2.6

    def centre(x):
        if x < 8: return 9 + sw * (8 - x) / 8.0
        return 9 if x < 30 else 9 - (x - 30) / 13.0 * 0.8
    s.body(range(4, 44), centre, depth)
    for x in range(44, 63):                                                                           # the upper jaw: a tapering beak
        k = (x - 44) / 18.0
        s.set_col(x, int(round(5 + 3 * k)), int(round(9.4 - 1.4 * k)))
    for x, b in ((41, 12), (42, 13), (43, 14), (44, 14), (45, 13)):                                   # the hinge and its downward hook
        s.set_col(x, s.cols[x][0], b)
    s.shade()
    for x in range(18, 44): s.mark([(x, s.cols[x][0] + 1)], C(42, 4, 300))                           # the thin pale line beside the dorsal
    lit, ol = C(38, 5, 300), s.ol
    rod = [(x, int(round(13 - (x - 46) * 3 / 15.0))) for x in range(46, 62)]                          # the long thin lower-jaw rod
    for (x, y) in rod: s.over_put(x, y, lit); s.over_put(x, y + 1, ol)
    for x in range(46, 50):                                                                           # dark pouch skin at the back of the V
        for y in range(s.cols[x][1] + 1, rod[x - 46][1]): s.over_put(x, y, C(16, 6, 300), 235)
    for x in (52, 56): s.over_put(x, s.cols[x][1] + 1, C(70, 4, 90))                                  # small teeth
    xe = 54; te = s.cols[xe][0]                                                                        # the small eye, high near the tip
    s.over_put(xe, te, C(88, 6, 250)); s.over_put(xe, te + 1, (6, 6, 8)); s.over_put(xe - 1, te + 1, C(52, 10, 250))
    s.fold(8, 44, up=True, h=lambda t: 0.6 + 0.9 * t, f=f, waves=2.6, alpha=(200, 80))               # long low dorsal: fine rays
    s.fold(8, 30, up=False, h=lambda t: 0.5 + 0.6 * t, f=f, waves=2.6, lag=0.8, alpha=(200, 80))   # anal from the vent
    s.fin([(42, 10), (41, 10), (40, 11)], C(34, 5, 300), 215)                                         # tiny pectoral
    yt = 9 + sw                                                                                        # the luminous tail organ
    glow = [C(66, 40, 0), C(58, 62, 25), C(66, 40, 0), C(60, 34, 0)][f]
    for (x, y, c) in ((2, yt, glow), (1, yt, glow), (2, yt - 1, C(52, 30, 0)), (2, yt + 1, C(52, 30, 0)), (1, yt - 1, C(44, 24, 0)),
                      (0, yt - 2, C(44, 24, 0)), (0, yt + 1, C(44, 24, 0)), (0, yt, C(50, 30, 0))):
        if 0 <= y < H: s.over_put(x, y, c, 235)
    s.over_put(3, yt, C(30, 6, 300))
    return s.render()


# ------------------------------------------------------------------------------------------------ pacific blackdragon 56x14
# v3 (Khoi 26 Nov: from a specimen photo + more references - Fishes of Australia, FNAM key, Wikipedia), built on serpent.py.  A female:
# an extremely long BLACK serpent (depth ~5 % of length) on a gentle static S, a SMALL deeper head with a blunt snout (no mouth,
# rule G), a small eye with a tiny POSTORBITAL light; a CHIN BARBEL about twice the head length ending in a PALE, leaf-like,
# laterally compressed luminous tip; NO pectorals, a short PELVIC at mid-body; a VERY LONG low DORSAL starting before mid-body and an
# ANAL about half as long, both ending just before the small forked tail; TWO ROWS of photophores low on the side.
def pacific_blackdragon(f):
    from serpent import Serpent
    W, H = 56, 14
    s = Serpent(W, H, base=(24, 6, 280), lit_dl=9, ol_dl=12)

    def centre(x):
        return 7 + 0.8 * math.sin(2 * math.pi * (x - 47) / 34.0) if x < 47 else 7

    def depth(x):
        if x < 10: return 2.4 + (x - 6) * 0.3
        if x < 48: return 3.8
        return {48: 4.6, 49: 5.2, 50: 5.4, 51: 5.4, 52: 5.2, 53: 4.6, 54: 3.8, 55: 2.4}[x]
    s.body(range(6, 56), centre, depth)
    s.shade()
    s.photophores(10, 47, v=1.0, every=3, col=C(44, 20, 230))                                         # two rows low on the side
    s.photophores(11, 47, v=0.7, every=3, col=C(56, 24, 230), offset=1)
    t, b = s.cols[52]
    s.over_put(52, t + 1, C(80, 8, 280)); s.over_put(52, t + 2, (6, 6, 8))                            # the small eye
    s.over_put(50, t + 2, C(60, 30, 230))                                                              # tiny postorbital light
    s.fold(9, 33, up=True, h=lambda t_: 1.2 + 0.4 * math.sin(math.pi * t_), f=f, waves=2.0)           # very long dorsal
    s.fold(9, 21, up=False, h=lambda t_: 1.1 + 0.3 * math.sin(math.pi * t_), f=f, waves=1.2, lag=0.8)  # anal, half as long
    xp = 30; bp = s.cols[xp][1]                                                                        # short pelvic at mid-body
    s.fin([(xp, bp + 1), (xp - 1, bp + 1), (xp - 2, bp + 2 if bp + 2 < H else bp + 1)], C(30, 6, 280), 215)
    sw = [0, 1, 0, -1][f]
    y6 = s.cols[6]; yc = (y6[0] + y6[1]) // 2                                                          # small forked tail
    s.fin([(5, yc - 1), (4, yc - 2), (3, yc - 2 - (1 if sw > 0 else 0)), (5, yc + 1), (4, yc + 2), (3, yc + 2 + (1 if sw > 0 else 0)),
           (5, yc)], C(30, 6, 280), 225)
    bh = s.cols[51][1]                                                                                 # the chin barbel, ~2x the head
    path = line((51, bh + 1), (50, H - 2)) + line((50, H - 2), (45, H - 1)) + line((45, H - 1), (40 + sw, H - 1))
    path = [p for i, p in enumerate(path) if p not in path[:i]]
    lx, ly = path[-1]
    s.barbel(path, C(32, 6, 280), bulb=[(lx - 1, ly, C(86, 8, 220)), (lx - 2, ly, C(78, 12, 220)), (lx - 1, ly - 1, C(70, 14, 220)),
                                         (lx - 3, ly, C(64, 14, 220))])
    return s.render()


# ------------------------------------------------------------------------------------------------ giant cusk-eel 50x18
# photos (Spectrunculus grandis): a HEAVY cusk-eel, L/D ~5, a BIG broad HEAD with small eyes, the body tapering to a pointed tail; PALE
# GOLDEN-TAN to pinkish-brown, soft; the long dorsal and anal joined round the tail into one fringe; the pelvic fins two thin FILAMENTS
# under the throat.  Static body, the fringe ripples.
def giant_cusk_eel(f):
    W, H = 50, 18
    cr = Creature(W, H)
    outline(cr, 3, 46, top=[(0, 9), (0.2, 8), (0.5, 6.2), (0.75, 5.2), (0.9, 5.4), (1, 7.2)],
            bot=[(0, 10), (0.2, 11), (0.5, 12.8), (0.78, 13.4), (0.93, 12.8), (1, 10.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (76, 22, 75) if v > 0.7 else (66, 28, 72))
    V.mark(dots(cr, 0.06, 0.9, 0.1, 0.6, 4, 3, jit=1, seed=311), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.3, C(64, 24, 72))
    mem = C(64, 24, 72)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.0, 0.72, 2.2, 0.8, waves=2.2),
            ripple(cr, f, 0.0, 0.56, 2, 0.7, waves=2.2, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=C(74, 18, 72), rays='lines', every=3, alpha=(215, 195))] * 3)
    im = cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.82, pect_v=0.55))
    xt = at(cr, 0.9); yt = cr.prof[xt][1] + 1; sw = int(round(FL[f]))
    for k in range(5):                                                                               # throat filaments
        paint(im, [(xt - k, yt + k // 2 + (sw if k > 2 else 0))], C(70, 20, 72), only_empty=True)
    return im


# ------------------------------------------------------------------------------------------------ ghost catshark 58x18
# photos (Apristurus manis): a soft, flabby, PALE GREY-BROWN shark with a LONG FLATTENED SNOUT, big REFLECTIVE GREEN eyes, two SMALL
# dorsal fins set FAR BACK, a LONG ANAL fin, and a LOW TAIL - the upper lobe hardly raised, a long low fin along it.
def ghost_catshark(f):
    W, H = 58, 18
    cr = Creature(W, H)
    outline(cr, 12, 56, top=[(0, 8.6), (0.2, 8), (0.45, 6.8), (0.65, 7.0), (0.82, 7.6), (0.94, 8.2), (1, 8.8)],   # real proportions (Khoi 28 Nov):
            bot=[(0, 10.2), (0.2, 11.2), (0.45, 12.6), (0.62, 12.4), (0.8, 11.4), (0.94, 10.2), (1, 9.6)])   # deepest mid-body, a long flat snout
    lower = shark_lobe(cr, 9, 0.12, lower=4, sway=BEND[f] * 1.2, hb=5)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: (70, 6, 60) if mixed_edge(x, y, u, v, 0.7) else (54, 8, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(70, 40, 150))
    m = C(50, 8, 60)
    fins = [lower,
            fp.edge(cr, 0.3, 0.38, 2.5, 'rounded', lean=0.6, flut=FL[f] * 0.4),
            fp.edge(cr, 0.16, 0.24, 2.5, 'rounded', lean=0.6, flut=FL[f] * 0.4),
            fp.edge(cr, 0.12, 0.32, 2.5, 'low', up=False, lean=0.5, flut=-FL[f] * 0.4),
            fp.edge(cr, 0.68, 0.8, 3.5, 'triangle', up=False, lean=1.2, flut=-FL[f] * 0.4),
            fp.edge(cr, 0.4, 0.47, 2.5, 'triangle', up=False, lean=1.1, flut=-FL[f] * 0.3)]
    fx(fins, *[dict(col=m, tip=C(58, 8, 60), rays='none', alpha=(235, 220))] * 6)
    im = cr.render(fins)
    xe = at(cr, 0.86); ye = ypos(cr, xe, 0.34); paint(im, [(xe + 1, ye)], C(84, 50, 150))             # the reflective green eye-shine
    return im


SPECIES = {
    'sp_northern_cutthroat_eel_swim_56x14_4f.png': (northern_cutthroat_eel, 56, 14, 1),
    'sp_pelican_eel_swim_64x18_4f.png': (pelican_eel, 64, 18, 1),
    'sp_pacific_blackdragon_swim_56x14_4f.png': (pacific_blackdragon, 56, 14, 1),
    'sp_giant_cusk_eel_swim_50x18_4f.png': (giant_cusk_eel, 50, 18, 1),
    'sp_ghost_catshark_swim_58x18_4f.png': (ghost_catshark, 58, 18, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
