"""Remake v3, cold seep batch 4 (replacements, Khoi 26 Nov: dumbo octopus, big red jellyfish, glass squid, jewel squid and swimming
sea cucumber moved to the README reserve list - their classes are not ready): orange roughy, shortspine thornyhead, black hagfish,
humpback anglerfish (swimmers) and the tripodfish (crawler, 'move' sheet: rows move + idle).  Rendering: volume.py, checked against
creature_style_standard.md; fins by paired.py; the hagfish on serpent.py (static body, the fin folds ripple).  Bodies TRACED from
photos (rule A), each its own build: the roughy DEEP and short with a huge cavernous bony head; the thornyhead a red rockfish with a
tall spiny dorsal (dark blotch at its rear), spiny head ridges and big fan pectorals; the hagfish a blunt, blind, slimy tube with
snout barbels, a slime-pore row and a paddle finfold; the anglerfish a black GLOBE with a huge fanged mouth (jaw exception, the
sixth), a rod with a pale glowing lure and a pale fan tail; the tripodfish a slim pale fish raised on its pelvic rays and the
lower tail ray, its long pectoral rays held up and forward like feelers.  No mouths except the anglerfish.
Photos: Wikimedia Commons - CSIRO, NOAA Okeanos, MBARI / NOAA, NHM London, FMIB, Ifremer (26 Nov 2026); refs in
Claude outputs/pipeline_study/refs_sp4.
usage: python remake_v3_sp4.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from sp_c import line
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge
from remake_v3_cs7 import amp
from remake_v3_sp1 import paint, head_tpl, redraw_eye
from remake_v3_sp3 import big_eye

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)
SW = [0, 1, 0, -1]                       # A-B-A-C sway


def _floor(im):
    W, H = im.size; bb = im.getbbox()
    if bb and bb[3] < H:
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(im, (0, H - bb[3])); return out
    return im


# ------------------------------------------------------------------------------------------------ orange roughy 40x28
# photos (Hoplostethus atlanticus; CSIRO, NOAA Okeanos, FMIB plate): DEEP and short (L/D ~2.1), a HUGE head (~40 % of the body) of
# bony ridges round mucus caverns, a big eye; BRICK ORANGE-RED all over, paler on the belly; one dorsal, spiny in front and soft
# behind, a deeply FORKED tail, a mid anal, pectorals low on the flank.
def orange_roughy(f):
    W, H = 40, 28
    cr = Creature(W, H)
    outline(cr, 7, 35, top=[(0, 13.2), (0.2, 11.8), (0.45, 8), (0.65, 6.4), (0.8, 6.6), (0.92, 8.6), (1, 12.6)],
            bot=[(0, 15), (0.2, 16.4), (0.45, 19.6), (0.65, 21), (0.82, 20.6), (0.95, 18), (1, 14.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 40, 50) if mixed_edge(x, y, u, v, 0.74) else (54, 50, 42))
    for u0, v0, v1 in ((0.74, 0.25, 0.85), (0.82, 0.5, 0.95), (0.9, 0.55, 0.9)):                     # the bony ridges of the head
        x = at(cr, u0); V.mark([(x, ypos(cr, x, v)) for v in [v0 + (v1 - v0) * k / 5 for k in range(6)]], dk=-2)
    xr = at(cr, 0.86); V.mark([(xr + k, ypos(cr, xr + k, 0.62)) for k in range(-2, 3)], dk=-2)         # the cheek ridge
    V.mark(dots(cr, 0.1, 0.66, 0.15, 0.85, 4, 3, jit=1, seed=341), dk=-1)                              # rough scales
    V.apply(); finish(cr)
    b = BEND[f]; mem, tip = C(48, 46, 40), C(56, 44, 42)
    fins = [fp.tail(cr, 7, 7, 'forked', bend=b, fork=0.55),
            fp.spiny(cr, 0.56, 0.7, 5, every=2, valley=0.6, lean=0.4),
            fp.edge(cr, 0.34, 0.57, 6, 'rounded', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.18, 0.38, 4, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=mem, tip=tip, alpha=(225, 205))] * 4)
    xp = at(cr, 0.7); pectoral_over(cr, xp, ypos(cr, xp, 0.66), 7, 3, C(50, 46, 40), rim=C(44, 44, 40), a=225, flap=FL[f])
    im = cr.render(paired(cr, fins, f, pelvic_u=0.66))
    big_eye(im, cr, 0.88, 0.34, C(60, 26, 240))
    return im


# ------------------------------------------------------------------------------------------------ shortspine thornyhead 46x20
# photos (Sebastolobus alascanus; NOAA Okeanos, MBARI): a RED rockfish (L/D ~3.4) resting on the mud on its big fans; a big head
# with a ridge of SHORT SPINES over the eye, a big eye; a TALL SPINY first dorsal with a DARK BLOTCH at its rear, a lower soft
# dorsal, a rounded tail, HUGE fan PECTORALS low on the flank; red all over, pinker below.
def shortspine_thornyhead(f):
    W, H = 46, 20
    cr = Creature(W, H)
    outline(cr, 7, 41, top=[(0, 9.4), (0.2, 8.2), (0.45, 6), (0.68, 5), (0.84, 5.2), (0.95, 7), (1, 9.8)],
            bot=[(0, 11.4), (0.2, 12.8), (0.45, 15), (0.7, 15.6), (0.88, 15), (1, 12)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (66, 44, 20) if mixed_edge(x, y, u, v, 0.74) else (54, 58, 32))
    V.mark([(x, ypos(cr, x, 0.18)) for x in range(at(cr, 0.8), at(cr, 0.96), 2)], fixed=C(70, 40, 40))   # spines over the eye
    xg = at(cr, 0.76); V.mark([(xg, y) for y in range(cr.prof[xg][0] + 3, cr.prof[xg][1] - 1)], dk=-2)  # gill cover edge
    V.mark(dots(cr, 0.06, 0.72, 0.2, 0.8, 4, 3, jit=1, seed=342), dk=-1)
    V.apply(); finish(cr)
    b = BEND[f]; mem, tip = C(52, 56, 32), C(60, 52, 34)
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=b),
            fp.spiny(cr, 0.5, 0.8, 6, every=2, valley=0.5, lean=0.35),
            fp.edge(cr, 0.24, 0.5, 4, 'rounded', lean=0.5, flut=FL[f] * 0.6),
            fp.edge(cr, 0.2, 0.34, 4, 'rounded', up=False, lean=0.6, flut=-FL[f] * 0.6)]
    fx(fins, *[dict(col=mem, tip=tip, alpha=(225, 205))] * 4)
    xp = at(cr, 0.72); pectoral_over(cr, xp, ypos(cr, xp, 0.58), 11, 6, C(72, 36, 40), rim=C(60, 46, 36), a=240, flap=FL[f])
    im = cr.render(paired(cr, fins, f, pelvic_u=0.7))
    px = im.load()                                                                                    # the dark blotch on the
    for x in range(at(cr, 0.5), at(cr, 0.6) + 1):                                                     # rear of the spiny dorsal
        for y in range(0, cr.prof[x][0]):
            if px[x, y][3] > 0 and y >= cr.prof[x][0] - 4: px[x, y] = A(C(26, 20, 20), px[x, y][3])
    big_eye(im, cr, 0.88, 0.32, C(56, 36, 60))
    return im


# ------------------------------------------------------------------------------------------------ black hagfish 56x12
# photos (Eptatretus deani; NOAA, FMIB type plate): a long soft TUBE, round in section, a BLUNT snout with short paired BARBELS round
# the slit, NO visible eyes (a faint pale eyespot), uniform PURPLISH BLACK; a row of tiny pale SLIME PORES along the lower side, the
# gill pores a short row behind the head; a low FINFOLD on the rear belly running round the tail into a rounded PADDLE.  Static
# body, the finfold ripples, the barbels twitch.
def black_hagfish(f):
    from serpent import Serpent
    W, H = 56, 12
    s = Serpent(W, H, base=(27, 8, 330), lit_dl=10, ol_dl=11)

    def depth(x):
        if x < 6: return 4 + (x - 3) / 3.0
        if x > 50: return 5 - (x - 50) * 0.8
        return 5

    s.body(range(3, 54), lambda x: 6.0, depth)
    s.shade()
    xh = max(s.cols); t, b = s.cols[xh]; yc = (t + b) // 2
    s.photophores(8, 42, 0.8, 3, C(46, 6, 300))                                                     # slime pores
    s.mark([(x, y) for x in range(5, 52) for y in range(s.cols[x][0] + 1, s.cols[x][1]) if (x + 2 * y) % 5 == 0 and (x * 3 + y) % 4],
           C(33, 9, 330))                                                                         # 27 Nov audit: faint mottling
    s.mark([(x, s.cols[x][0] + 1) for x in range(5, 52) if x % 3 == 0], C(36, 8, 330))
    for x in (44, 46): s.mark([(x, s.cols[x][1] - 1)], C(48, 8, 320))                                # gill pores
    s.over_put(xh - 3, s.cols[xh - 3][0] + 1, C(42, 8, 320))                                         # faint eyespot
    tw = SW[f]
    bar = C(52, 16, 20)
    for (dx, dy) in ((1, -1), (2, -2 + (tw > 0)), (1, 1), (2, 2 - (tw < 0)), (1, 0), (2, 0)):        # snout barbels
        y = yc + dy
        if 0 <= y < H: s.barbel([(xh + dx, y)], bar, a=235)
    s.fold(3, 24, up=False, h=lambda t: 1.6 - 0.8 * t, f=f, waves=1.6, amp=0.6, alpha=(205, 150))   # ventral finfold
    s.fold(3, 10, up=True, h=lambda t: 1.4 - 1.2 * t, f=f, waves=1.0, amp=0.5, lag=1.2, alpha=(205, 150))   # caudal fold, top
    for k in range(1, 3):                                                                            # the rounded paddle tip
        s.fin([(3 - k, yc0) for yc0 in range(s.cols[3][0] + k - 1, s.cols[3][1] - k + 2)], C(36, 8, 330), 200)
    return s.render()


# ------------------------------------------------------------------------------------------------ humpback anglerfish 36x28
# photos (Melanocetus johnsonii; NHM London, NOAA, Hawaii specimens): a female - a soft BLACK GLOBE with a high HUMP, a HUGE mouth
# taking the whole front, the lower jaw jutting, long slim FANGS; a stout ROD (illicium) from the snout top with a pale, faintly
# glowing LURE; a tiny eye; small pectorals; a small soft dorsal and anal near the back; a PALE fan tail.  Jaw exception (sixth).
def humpback_anglerfish(f):
    W, H = 36, 28
    cr = Creature(W, H)
    outline(cr, 8, 31, top=[(0, 13.4), (0.2, 11.4), (0.45, 7), (0.62, 5.4), (0.78, 5.8), (0.92, 8.4), (1, 11)],
            bot=[(0, 15.2), (0.2, 17.4), (0.45, 21.6), (0.65, 23), (0.82, 22.6), (0.95, 20.4), (1, 19)])
    V = Vol(cr, top=(-1, -2), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (28, 8, 40))
    V.mark(dots(cr, 0.1, 0.7, 0.2, 0.85, 4, 3, jit=1, seed=343), dk=-1)
    V.apply(); finish(cr)
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'truncate', bend=b),
            fp.edge(cr, 0.12, 0.28, 3, 'rounded', lean=0.6, flut=FL[f] * 0.6),
            fp.edge(cr, 0.12, 0.26, 3, 'rounded', up=False, lean=0.6, flut=-FL[f] * 0.6)]
    fx(fins, dict(col=C(56, 12, 70), tip=C(66, 10, 70), alpha=(225, 200)),
       *[dict(col=C(30, 8, 40), tip=C(38, 8, 40), alpha=(225, 205))] * 2)
    xp = at(cr, 0.56); pectoral_over(cr, xp, ypos(cr, xp, 0.62), 4, 2, C(36, 8, 40), rim=C(30, 8, 40), a=230, flap=FL[f])
    im = cr.render(paired(cr, fins, f, pelvic=False))
    x1 = cr.x1; y0 = cr.prof[x1 - 5][0] + 3                                                          # the huge fanged gape
    head_tpl(im, x1 - 7, y0, ["BBBBBBKK   ",
                              "BBBBBKLLK  ",
                              "BBBBKMTMTK ",
                              "BBBKMMTMM  ",
                              "BBKMMMMMM  ",
                              "BBKMMMMMMM ",
                              "BKMMMMMMMT ",
                              "BKMMMMMTMT ",
                              "BBKMMTMTMTK",
                              "BBBKLLLLLLK",
                              "BBBBKKKKKK "], C(28, 8, 40), C(16, 8, 40), C(40, 10, 40))
    redraw_eye(im, cr, 0.84, 0.22, C(40, 20, 80))
    sw = SW[f]                                                                                        # the rod and its lure
    xr = at(cr, 0.88); yr = cr.prof[xr][0] - 1
    rod = [(xr, yr), (xr, yr - 1), (xr, yr - 2), (xr + 1, yr - 3), (xr + 1, yr - 4), (xr + 2, yr - 5 + (sw < 0))]
    paint(im, rod, C(40, 8, 40))
    ex, ey = xr + 3 + (sw > 0), yr - 5
    paint(im, [(ex, ey), (ex, ey - 1)], C(86, 18, 200))
    px = im.load()
    for (x, y) in ((ex + 1, ey), (ex - 1, ey - 1), (ex, ey - 2), (ex + 1, ey - 1), (ex, ey + 1)):
        if 0 <= x < W and 0 <= y < H and px[x, y][3] == 0: px[x, y] = A(C(64, 30, 200), 120)
    return im


# ------------------------------------------------------------------------------------------------ tripodfish 44x22 (crawl)
# photos (Bathypterois grallator; NOAA Okeanos, Ifremer BIOZAIRE, FMIB plate): a SLIM pale grey-brown fish with a flat pointed head
# and a tiny eye, STANDING on the mud on two long stiff PELVIC rays and the long LOWER TAIL ray (the tripod), facing the current;
# the PECTORAL rays long and thread-like, held UP and FORWARD over the head like feelers; a tall triangular dorsal mid-back, a small
# anal.  It stands still: the body never moves, the feelers sway (A-B-A-C), the dorsal flutters; idle sways less.
def tripodfish(f, md='move'):
    W, H = 44, 22
    cr = Creature(W, H)
    outline(cr, 9, 36, top=[(0, 9.2), (0.3, 8.4), (0.6, 7.8), (0.85, 8), (0.96, 8.8), (1, 9.8)],
            bot=[(0, 10.6), (0.3, 11.6), (0.6, 12.2), (0.85, 12), (1, 10.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 6, 150) if mixed_edge(x, y, u, v, 0.66) else ((46, 8, 110) if v < 0.34 else (58, 6, 130)))
    V.mark([(x, ypos(cr, x, 0.45)) for x in range(at(cr, 0.06), at(cr, 0.8), 2)], dk=-1)            # lateral line
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(44, 10, 70))
    fl = FL[f] * (1 if md == 'move' else 0.5)
    sw = SW[f] if md == 'move' else [0, 0, 1, 0][f]
    fins = [fp.tail(cr, 5, 4, 'forked', bend=0, fork=0.45),
            fp.edge(cr, 0.48, 0.6, 5, 'triangle', lean=0.6, flut=fl * 0.6),
            fp.edge(cr, 0.2, 0.32, 2.5, 'rounded', up=False, lean=0.5, flut=-fl * 0.5)]
    fx(fins, *[dict(col=C(50, 8, 70), tip=C(58, 8, 70), alpha=(220, 195))] * 3)
    ray = A(C(70, 6, 80), 235)
    xv = at(cr, 0.66); yb = cr.prof[xv][1] + 1                                                        # the two pelvic stilts
    for dx in (0, 2):
        for p in line((xv + dx, yb), (xv + dx + 2, H - 1)): cr.extra.append((p[0], p[1], ray))
    xt = cr.x0 - 3; yt = cr.prof[cr.x0][1] + 2                                                        # the lower tail ray
    for p in line((xt, yt), (xt - 3, H - 1)): cr.extra.append((p[0], p[1], ray))
    xp = at(cr, 0.8); yp = ypos(cr, xp, 0.5)                                                          # the feelers: up and forward
    for k, (ex, ey) in enumerate(((W - 3, 1), (W - 6, 0))):
        mx, my = xp + 4, 3 + k
        for p in line((xp, yp), (mx, my)) + line((mx, my), (ex + sw, ey + (1 if sw < 0 else 0))):
            if 0 <= p[0] < W and 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(C(68, 6, 80), 215)))
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False)))


SPECIES = {
    'sp_orange_roughy_swim_40x28_4f.png': (orange_roughy, 40, 28, 1),
    'sp_shortspine_thornyhead_swim_46x20_4f.png': (shortspine_thornyhead, 46, 20, 1),
    'sp_black_hagfish_swim_56x12_4f.png': (black_hagfish, 56, 12, 1),
    'sp_humpback_anglerfish_swim_36x28_4f.png': (humpback_anglerfish, 36, 28, 1),
    'sp_tripodfish_move_44x22_4f.png': (tripodfish, 44, 22, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        if rows_ == 1: sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name))
        else: sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name))
        print('built', name)
