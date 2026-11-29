"""Remake v3, billabong batch 5 (catfish and ancient fish): hyrtl's tandan, rendahl's catfish, salmon-tailed catfish, australian
lungfish, freshwater sawfish.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py (the lungfish's
lobed paddles and the sawfish's big pectorals drawn here).  Shape, pattern, fins from photos (Wikimedia Commons / iNaturalist /
FishBase, 26 Nov 2026); render refs: ac Biwa catfish (barbels), cs florida gar / ms northern pike (long bodies, no pencil taper).
The two eel-tailed catfish differ in build (long slim olive-bronze tandan vs short stocky pinkish rendahl's).
Sizes (rule B): the sawfish is the bb showpiece (88x28 -> 72x26); lungfish 70x24 -> 62x22, salmon-tailed 62x28 -> 60x24;
tandan 52x20 -> 46x18, rendahl's 42x16 -> 40x16.
usage: python remake_v3_bb5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth, outline
import finpoly as fp
from paired import paired
from finkit import adipose
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins
from remake_v3_fs2 import vbar, fx
from remake_cs2 import long_upper_lobe

A_ = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def eeltail(cr, f, top_u, bot_u, h_top, h_bot):
    """eel-tailed catfish: the second dorsal, the tail and the anal fin run together round a POINTED tail"""
    b = BEND[f]
    return [fp.tail(cr, 4, 2, 'pointed', bend=b * 0.6),
            fp.edge(cr, 0.0, top_u, h_top, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.0, bot_u, h_bot, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5)]


def four_barbels(cr, f, col, long_=4):
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1, t + 1), [(2, -1), (long_, -1)], col, sway=FL[f])                             # nasal
    barbel(cr, (cr.x1, bb - 1), [(2, 1), (long_, 2)], col, sway=-FL[f])                              # maxillary
    barbel(cr, (cr.x1 - 1, bb), [(1, 2)], col); barbel(cr, (cr.x1 - 3, bb), [(0, 2)], col)           # chin pair


# ------------------------------------------------------------------------------------------------ hyrtl's tandan 46x18
# photos (Neosilurus hyrtlii; northern rivers): a LONG, slim EEL-TAILED catfish, L/D ~6, a small head with four pairs of barbels; olive-
# bronze with a grey sheen, a pale belly; a small first dorsal, the long second dorsal, tail and anal joined round a pointed tail.
def hyrtls_tandan(f):
    W, H = 46, 18
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=7, m=0.66, ped=0.24, snout=0.46, top_k=0.52, a_tail=1.6, a_head=2.2, bot_tail=1.6, bot_head=2.0,
         x_head=W - 6, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, flank, belly = (52, 18, 95), (64, 18, 90), (82, 10, 85)
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if v > 0.78 else flank))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.3, C(66, 14, 90))
    four_barbels(cr, f, C(70, 16, 85))
    fins = eeltail(cr, f, 0.48, 0.44, 2.5, 2.5) + [fp.edge(cr, 0.66, 0.74, 4, 'triangle', lean=0.5, flut=FL[f])]
    fx(fins, *[dict(col=C(58, 16, 90), tip=C(64, 14, 90)) for _ in range(4)])
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ rendahl's catfish 40x16
# photos (Porochilus rendahli; weedy billabongs): a SHORT, stocky little eel-tailed catfish with a ROUND blunt head and a deep front,
# L/D ~4.2; translucent PINKISH-BROWN, darker mottling, four pairs of barbels; a tall first dorsal, the joined fin round the tail.
def rendahls_catfish(f):
    W, H = 40, 16
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=8, m=0.7, ped=0.2, snout=0.56, top_k=0.52, a_tail=1.4, a_head=2.6, bot_tail=1.4, bot_head=2.4,
         x_head=W - 5, yc=7.5)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    back, flank, belly = (56, 22, 30), (68, 22, 35), (80, 14, 40)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.06, 0.8, 0.05, 0.6, 3, 2, jit=1, seed=61), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(64, 16, 35))
    four_barbels(cr, f, C(74, 18, 40), long_=3)
    fins = eeltail(cr, f, 0.52, 0.5, 2.5, 2) + [fp.edge(cr, 0.68, 0.78, 3.5, 'triangle', lean=0.5, flut=FL[f])]
    fx(fins, *[dict(col=C(66, 20, 35), tip=C(72, 18, 35)) for _ in range(4)])
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


# ------------------------------------------------------------------------------------------------ salmon-tailed catfish 60x24
# photos (Neoarius graeffei; rivers and billabongs): a FORK-TAILED sea catfish, L/D ~4; a bony flat head shield, three pairs of
# barbels; BLUE-GREY / silvery back, white belly; a tall spined dorsal, an adipose fin, a deeply FORKED tail washed SALMON-PINK.
def salmon_tailed_catfish(f):
    W, H = 60, 24
    cr = Creature(W, H)
    body(cr, W, H, L=46, depth=11, m=0.62, ped=0.32, snout=0.44, top_k=0.52, a_tail=1.8, a_head=2.2, bot_tail=1.8, bot_head=2.0,
         head_drop=0.4, x_head=W - 5, yc=12)
    narrow_mouth(cr, 4)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (52, 16, 240), (70, 10, 230), (88, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.78 else flank))
    x0 = at(cr, 0.8); V.mark([(x, cr.prof[x][0] + 1) for x in range(x0, at(cr, 0.98))], fixed=C(60, 10, 240))   # head shield
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(70, 8, 230))
    t, bb = cr.prof[cr.x1]; bc = C(76, 8, 220)
    barbel(cr, (cr.x1, bb - 2), [(1, 1), (2, 3), (1, 5)], bc, sway=FL[f])
    barbel(cr, (cr.x1 - 1, bb), [(1, 2)], bc); barbel(cr, (cr.x1 - 3, bb), [(0, 2)], bc)
    b = BEND[f]; xa = at(cr, 0.16)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b * 0.8, fork=0.55),
            fp.edge(cr, 0.56, 0.66, 6, 'falcate', lean=0.5, flut=FL[f]),
            adipose(cr, xa, xa + 4, C(60, 14, 240), h=2),
            fp.edge(cr, 0.14, 0.3, 4, 'falcate', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=C(70, 26, 30), tip=C(66, 34, 30)), dict(col=C(58, 12, 240), tip=C(64, 10, 240)), {},
       dict(col=C(76, 14, 30), tip=C(80, 12, 30)))
    fins[2].pop('fx', None)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# ------------------------------------------------------------------------------------------------ australian lungfish 62x22
# photos (Neoceratodus forsteri; Mary / Burnett rivers): a LONG heavy body (full to the head) of BIG SCALES, a flat broad head with
# small eyes; olive-brown with scattered dark spots, a paler belly; PADDLE-shaped LOBED pectoral and pelvic fins; the dorsal, tail and
# anal joined in ONE pointed paddle fin around the tail.
def australian_lungfish(f):
    W, H = 62, 22
    cr = Creature(W, H)
    body(cr, W, H, L=50, depth=10, m=0.45, ped=0.22, snout=0.34, top_k=0.5, a_tail=2.0, a_head=1.5, bot_tail=2.0, bot_head=1.4,   # real: deepest mid-body
         x_head=W - 3, yc=9.5)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (50, 24, 85), (60, 24, 85), (74, 22, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.06, 0.9, 0.0, 0.8, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                         # big scales
    V.mark(dots(cr, 0.1, 0.86, 0.1, 0.6, 5, 3, jit=1, seed=71), fixed=C(30, 12, 80))                   # dark spots
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.3, C(60, 16, 85))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 3, 'pointed', bend=b * 0.6),
            fp.edge(cr, 0.0, 0.46, 4, 'low', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.0, 0.36, 3.5, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=C(56, 22, 85), tip=C(62, 22, 85)) for _ in range(3)])
    # lobed PADDLE fins (fleshy, scaled, a fringe of rays): hand-placed leaves hanging back from the belly, flapping with the frame
    pal = {'M': A_(C(54, 24, 85)), 'L': A_(C(66, 24, 85)), 'D': A_(C(34, 16, 80)), 'F': A_(C(72, 20, 85), 220)}
    PEC = ["MM.....", "MLLM...", ".MLLM..", "..MLLM.", "...MLLD", "....DFF"]
    PEL = ["MM....", "MLLM..", ".MLLD.", "..DFF."]
    for rows, u in ((PEC, 0.8), (PEL, 0.42)):
        x = at(cr, u); y0 = cr.prof[x][1]
        for r, row in enumerate(rows):
            sh = (FL[f] if r >= 3 else 0)
            for c, ch in enumerate(row[::-1]):                                                        # swept BACK (head is right)
                xx = x + 2 - len(row) + 1 + c - sh
                if ch != '.' and (xx, y0 + r) not in cr.body: cr.extra.append((xx, y0 + r, pal[ch]))
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


# ------------------------------------------------------------------------------------------------ freshwater sawfish 72x26 (showpiece)
# photos (Pristis pristis; northern rivers): a SHARK-like ray with a long flat SAW snout, 18-22 teeth along each edge; grey-brown to
# sandy-olive back, a pale belly; two big dorsal fins (the first ahead of the pelvics), broad pectorals, a shark tail with the UPPER
# lobe long.
def freshwater_sawfish(f):
    W, H = 72, 26
    cr = Creature(W, H)
    outline(cr, 11, 56, top=[(0, 12.4), (0.15, 11), (0.4, 9.4), (0.6, 8.8), (0.8, 9.4), (0.92, 11), (1, 12.4)],
            bot=[(0, 14), (0.15, 15.2), (0.45, 17), (0.7, 16.8), (0.88, 15.4), (1, 13.6)])
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (58, 24, 85), (66, 22, 85), (84, 10, 85)
    V.fill(lambda x, y, u, v: back if v < 0.4 else (belly if v > 0.78 else flank))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.28, C(62, 18, 85))
    t, bb = cr.prof[cr.x1]; ys = (t + bb) // 2
    saw, tooth = A_(C(56, 22, 85)), A_(C(86, 8, 85))
    for k in range(1, 14):                                                                            # the saw rostrum
        x = cr.x1 + k
        cr.extra += [(x, ys - 1, saw), (x, ys, saw)]
        if k % 2 == 1: cr.extra += [(x, ys - 2, tooth), (x, ys + 1, tooth)]
    b = BEND[f]
    fins = [long_upper_lobe(fp.tail(cr, 8, 7, 'forked', bend=b * 0.6, fork=0.4), extra=3),
            fp.edge(cr, 0.58, 0.7, 7, 'falcate', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.2, 0.3, 6, 'falcate', lean=0.5, flut=FL[f]),
            fp.blade(cr, 0.82, 9, width=4, angle=55, flut=FL[f]),                                    # broad pectoral
            fp.blade(cr, 0.5, 5, width=3, angle=50, flut=-FL[f])]                                    # pelvic
    fx(fins, *[dict(col=C(60, 22, 85), tip=C(66, 20, 85), rays='none') for _ in range(3)],
       *[dict(col=C(48, 20, 85), tip=C(40, 18, 85), rays='none', alpha=(236, 226)) for _ in range(2)])     # paired fins darker so they read
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


SPECIES = {
    'bb_hyrtls_tandan_swim_46x18_4f.png': (hyrtls_tandan, 46, 18, 1),
    'bb_rendahls_catfish_swim_40x16_4f.png': (rendahls_catfish, 40, 16, 1),
    'bb_salmon_tailed_catfish_swim_60x24_4f.png': (salmon_tailed_catfish, 60, 24, 1),
    'bb_australian_lungfish_swim_62x22_4f.png': (australian_lungfish, 62, 22, 1),
    'bb_freshwater_sawfish_swim_72x26_4f.png': (freshwater_sawfish, 72, 26, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
