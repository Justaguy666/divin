"""Marsh swamp amphibians (lô ms 6): axolotl, chinese fire-bellied newt, great crested newt, hand-placed layer grids in the style of
Khoi's Aseprite salamanders (Claude outputs/salamander_aseprite/build_salamanders.lua = the salamander reference: native layers
Tail / Body / Markings / Legs / Gills / Head_Details, near legs only with the feet on the floor row and an open belly arch, front
leg forward and hind leg back, a smooth paddle tail that lifts / dips 1 px at the tip with the hip anchored, a 1 px neck dip).
Each layer is a list of segments (y, x, "chars"), '.' = empty; the palette maps chars to RGBA.  Move row: A-B-A-C walk; idle row:
legs still, tail drifting, gills swaying.
usage: python amphib_ms.py  -> sheets + layer strips in hd_paths.OUT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image


def hx(s, a=255):
    return (int(s[1:3], 16), int(s[3:5], 16), int(s[5:7], 16), a)


def grid(W, H, segs):
    g = {}
    for y, x, s in segs:
        for i, ch in enumerate(s):
            if ch not in '. ' and 0 <= x + i < W and 0 <= y < H: g[(x + i, y)] = ch
    return g


def shift(g, fn):
    """move tail pixels: fn(x) -> dy (the hip end stays anchored)"""
    return {(x, y + fn(x)): c for (x, y), c in g.items()}


def thick(g, ys):
    """Khoi 25 Nov: bodies 1 px deeper so the legs do not look too stout - every row above ys moves up 1 px and row ys is doubled
    (the legs stay on the floor)"""
    out = {}
    for (x, y), c in g.items():
        if y < ys: out[(x, y - 1)] = c
        else:
            out[(x, y)] = c
            if y == ys: out[(x, y - 1)] = c
    return out


def closer(legs, mid, d=1):
    """Khoi 25 Nov: legs less splayed - the hind leg moves d px forward and the front leg d px back"""
    return [(y, x + d if x < mid else x - d, c) for (y, x, c) in legs]


def lift(g, ys):
    """the detail layers (eyes, spots) ride with the body above ys without being doubled (a 2 px eye or spot looks wrong)"""
    return {((x, y - 1) if y < ys else (x, y)): c for (x, y), c in g.items()}


def compose(W, H, pal, layers):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for g in layers:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for (x, y), ch in g.items():
            if 0 <= x < W and 0 <= y < H: lay.putpixel((x, y), pal[ch])
        im = Image.alpha_composite(im, lay)
    return im


def gills(stalks, root_col, mid_col, tip_col, fringe_col):
    """axolotl gill stalks: each a list of (x, y) from root to tip; fringe filaments on every other stalk pixel, one pixel above"""
    segs = []
    for pts in stalks:
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            c = root_col if i == 0 else (tip_col if i == n - 1 else mid_col)
            segs.append((y, x, c))
            if 1 <= i < n - 1 and i % 2 == 1: segs.append((y - 1, x, fringe_col))
    return segs


# ================================================================================================ AXOLOTL 40x16
# photos (Ambystoma mexicanum, leucistic aquarium morph - the current game sprite is pink): a BROAD flat head wider than the neck,
# a wide mouth line that turns up at the corner ("smile"), small dark eyes; THREE pairs of feathery external GILLS on stalks behind
# the head (the near three show), fanning up and back; a low translucent DORSAL FIN from behind the head onto a tall paddle tail with
# a ventral fin; slim limbs, 4 fingers.  Differs from the fs mudpuppy: pink, a fin crest along the whole back, wider head, fringed
# gill stalks fanning upward (mudpuppy: three crimson plumes lying back).
AX_PAL = {
    'O': hx('#6a3442'), 'o': hx('#86505c'), 'u': hx('#7a4250'), 'K': hx('#1a0f12'), 'E': hx('#f2e6e0'),
    'L': hx('#f2c4c6'), 'M': hx('#e0a6ac'), 'm': hx('#c98a93'), 'D': hx('#a2616d'),
    'b': hx('#d898a0'), 'g': hx('#bb7c86'), 'B': hx('#f8d8d6'),
    'f': hx('#f6d4d6', 214), 'F': hx('#e2aab1', 232),
    'T': hx('#e8b2b7'), 't': hx('#cf9098'),
    'r': hx('#c9425e'), 'R': hx('#e86a82'), 'p': hx('#f7a3b2'), 'G': hx('#8e2c45'),
    'l': hx('#eab2b7'), 'n': hx('#d2939b'), 'k': hx('#a8646f'), 'c': hx('#8c5260'),
}
AX_BODY = [
    (6, 31, "OOOO"),
    (7, 17, "OOOOOOOOOOO"), (7, 30, "OMMMMO"),
    (8, 15, "OO" + "M" * 11 + "OO"), (8, 30, "LLLLLMO"),
    (9, 15, "M" + "L" * 21 + "O"),
    (10, 15, "m" + "L" * 21 + "O"),
    (11, 15, "m" + "M" * 20 + "mO"),
    (12, 15, "gg" + "bbb" + "u" * 8 + "b" + "gggg" + "bbbb" + "O"),
    (13, 15, "uuuuu"), (13, 28, "u" * 9),
]
AX_CREST = [(6, 16, "F" + "f" * 7)]          # low translucent dorsal fin from behind the head
def tail_from(top, ctop, cbot, fbot, rim='F', fin='f', ol='T', up='T', lo='t', olb='t'):
    """paddle tail from hand-set contour tables {x: y}: fin top edge, core top, core bottom, fin bottom edge"""
    segs = []
    for x in top:
        a, b, c, d = top[x], ctop[x], cbot[x], fbot[x]
        for y in range(a, b): segs.append((y, x, rim if y == a else fin))
        segs.append((b, x, ol))
        mid = (b + c) / 2.0
        for y in range(b + 1, c): segs.append((y, x, up if y <= mid else lo))
        if c > b: segs.append((c, x, olb))
        for y in range(c + 1, d + 1): segs.append((y, x, rim if y == d else fin))
    return segs


#            x:   0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15  16
_X = list(range(17))
AX_TAIL = tail_from(dict(zip(_X, [10, 9, 8, 8, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6])),
                    dict(zip(_X, [10, 10, 9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8])),
                    dict(zip(_X, [10, 10, 10, 10, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 12, 12, 12])),
                    dict(zip(_X, [10, 10, 11, 11, 11, 12, 12, 12, 12, 13, 13, 13, 13, 13, 13, 13, 12])))
AX_MARK = [(9, 19, "m"), (9, 25, "m"), (10, 22, "m"), (8, 21, "D")]
AX_HEAD = [(8, 33, "E"), (9, 33, "K"), (9, 36, "m")]                 # no mouth line (Khoi 25 Nov)
AX_LEGS = {      # Khoi 25 Nov: legs nearly upright under the body (2 px slant), not splayed out; thinner (4 px)
    'A': [(12, 17, "nln"), (13, 17, "unlu"), (14, 16, "unlu"), (15, 15, "BknB"),
          (12, 29, "nln"), (13, 29, "unlu"), (14, 30, "unlu"), (15, 30, "BknB")],
    'B': [(12, 17, "nln"), (13, 16, "unlu"), (14, 15, "unlu"), (15, 14, "BknB"),
          (12, 29, "nln"), (13, 30, "unlu"), (14, 31, "unlu"), (15, 32, "BknB")],
    'C': [(12, 17, "nln"), (13, 17, "unlu"), (14, 17, "unlu"), (15, 17, "BknB"),
          (12, 29, "nln"), (13, 29, "unlu"), (14, 29, "unlu"), (15, 28, "BknB")],
}


def ax_gills(dx):
    """three feathery gill stalks fanning from one root behind the head: a steep upper one, a middle one at ~30 deg, a low one
    lying back along the neck; each stalk dark red with pale fringe ticks on its outer side; the tips sway dx px."""
    px = {}
    up = [(29, 7), (29, 6), (29, 5), (28, 4), (28, 3), (27 + dx, 2)]               # steep (one px shorter: the body grew 1 px)
    md = [(29, 8), (28, 6), (27, 5), (26, 5), (25, 4), (24 + dx, 4), (23 + dx, 3)]   # ~35 deg
    lo = [(28, 8), (28, 7), (27, 6), (26, 6), (25, 6), (24 + dx, 6), (23 + dx, 6)]   # low, back over the shoulders
    for pts, fr in ((up, (1, 0)), (md, (0, -1)), (lo, (0, 1))):
        for i, (x, y) in enumerate(pts):
            px[(x, y)] = 'G' if i == 0 else ('p' if i == len(pts) - 1 else 'r')
            if 1 <= i < len(pts) - 1 and i % 2 == 1: px[(x + fr[0], y + fr[1])] = 'R'
    return [(y, x, c) for (x, y), c in px.items()]


def axolotl(row, f):
    W, H = 40, 16
    key = 'ABAC'[f]
    tail = grid(W, H, AX_TAIL)
    tail = {p_: c for p_, c in tail.items() if p_[0] >= 1}                    # keep a pixel off the frame edge
    if row == 'move':
        tdy = {'A': lambda x: 0, 'B': lambda x: -1 if x <= 9 else 0, 'C': lambda x: 1 if x <= 9 else 0}[key]
        legs = AX_LEGS[key]
    else:
        tdy = {'A': lambda x: 0, 'B': lambda x: -1 if x <= 5 else 0, 'C': lambda x: 1 if x <= 5 else 0}[key]
        legs = AX_LEGS['A']
    gdx = {'A': 0, 'B': -1, 'C': 1}[key]
    T = lambda g: thick(g, 9)
    layers = [T(shift(tail, tdy)), T(grid(W, H, AX_CREST)), T(grid(W, H, AX_BODY)), lift(grid(W, H, AX_MARK), 9), grid(W, H, legs),
              T(grid(W, H, ax_gills(gdx))), lift(grid(W, H, AX_HEAD), 9)]
    return compose(W, H, AX_PAL, layers)


# ================================================================================================ CHINESE FIRE-BELLIED NEWT 34x12
# photos (Cynops orientalis): a small slim smooth-skinned newt, the back and sides plain very dark brown-black, the BELLY bright
# ORANGE-RED with black blotches (from the side: an orange band low on the flank and the throat), an orange line under the tail; a
# small rounded head, the tail compressed with low fins to a fine point; thin legs, orange under the toes.
FB_PAL = {
    'O': hx('#140f0c'), 'o': hx('#22190f'), 'u': hx('#6a2612'), 'K': hx('#0b0807'), 'E': hx('#e6ddcf'),
    'L': hx('#54423a'), 'M': hx('#44352d'), 'm': hx('#382b24'),
    'Y': hx('#e8642a'), 'y': hx('#c44c1c'), 'k': hx('#1d1410'),
    'f': hx('#6c5648', 206), 'F': hx('#7c6454', 222), 'T': hx('#4c3c33'), 't': hx('#3c2f28'), 'Z': hx('#d8582a', 226),
    'l': hx('#4c3c33'), 'n': hx('#3c2f28'), 'B': hx('#e07a3a'), 'c': hx('#2a1f18'),
}
FB_BODY = [
    (4, 28, "OO"),
    (5, 13, "O" * 12), (5, 27, "OMMO"),
    (6, 11, "OO" + "M" * 12 + "OO"), (6, 27, "MLLLLO"),
    (7, 11, "M" + "L" * 20 + "O"),
    (8, 11, "m" + "M" * 15 + "YYYY" + "o"),
    (9, 11, "YY" + "u" * 7 + "YYYYYYYY"),
    (10, 11, "uuu"), (10, 21, "u" * 7),
]
_FX = list(range(13))
FB_TAIL = tail_from(dict(zip(_FX, [7, 7, 6, 6, 6, 5, 5, 5, 5, 5, 5, 5, 5])),
                    dict(zip(_FX, [7, 7, 7, 7, 7, 6, 6, 6, 6, 6, 6, 6, 6])),
                    dict(zip(_FX, [7, 7, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9])),
                    dict(zip(_FX, [7, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9])), rim='F', fin='f', up='T', lo='t')
FB_TAIL_LINE = [(8, 3, "ZZZZZZ")]                                # the orange line under the tail
FB_MARK = [(8, 13, "y"), (8, 16, "Y"), (8, 19, "y"), (8, 22, "Y"), (9, 22, "k"), (9, 25, "k"), (8, 28, "k")]   # orange flecks low on the flank, black blotches on the orange
FB_HEAD = [(5, 29, "E"), (6, 29, "K")]
FB_LEGS = {
    'A': [(9, 13, "nl"), (10, 12, "ln"), (11, 10, "BcB"), (9, 23, "ln"), (10, 24, "nl"), (11, 25, "BcB")],
    'B': [(9, 13, "nl"), (10, 11, "ln"), (11, 9, "BcB"), (9, 23, "ln"), (10, 25, "nl"), (11, 26, "BcB")],
    'C': [(9, 13, "nl"), (10, 13, "ln"), (11, 12, "BcB"), (9, 23, "ln"), (10, 23, "nl"), (11, 23, "BcB")],
}


def fire_bellied_newt(row, f):
    W, H = 34, 12
    key = 'ABAC'[f]
    tail = grid(W, H, FB_TAIL + FB_TAIL_LINE)
    tail = {p_: c for p_, c in tail.items() if p_[0] >= 1}                    # keep a pixel off the frame edge
    if row == 'move':
        tdy = {'A': lambda x: 0, 'B': lambda x: -1 if x <= 6 else 0, 'C': lambda x: 1 if x <= 6 else 0}[key]; legs = FB_LEGS[key]
    else:
        tdy = {'A': lambda x: 0, 'B': lambda x: -1 if x <= 3 else 0, 'C': lambda x: 1 if x <= 3 else 0}[key]; legs = FB_LEGS['A']
    T = lambda g: thick(g, 7)
    layers = [T(shift(tail, tdy)), T(grid(W, H, FB_BODY)), lift(grid(W, H, FB_MARK), 7), grid(W, H, legs), lift(grid(W, H, FB_HEAD), 7)]
    return compose(W, H, FB_PAL, layers)


# ================================================================================================ GREAT CRESTED NEWT 40x16
# photos (Triturus cristatus, breeding male): a big dark grey-brown WARTY newt with round black spots, WHITE STIPPLING on the lower
# flanks, an ORANGE-YELLOW belly with black blotches; a tall JAGGED crest along the back that stops with a clear NOTCH at the hips,
# then a smooth tail crest; a SILVER-WHITE stripe along the side of the tail; orange-banded toes.  Size 36x14 -> 40x16 (the crest
# needs rows).
GC_PAL = {
    'O': hx('#14110e'), 'o': hx('#231d18'), 'u': hx('#5a3410'), 'K': hx('#0c0a08'), 'E': hx('#e4dccb'), 'Q': hx('#ecd28e'),
    'L': hx('#6a6157'), 'M': hx('#575047'), 'm': hx('#48423b'), 'D': hx('#1e1a16'),
    'Y': hx('#eaa030'), 'y': hx('#c8801e'), 'k': hx('#1a140f'), 'W': hx('#aba79b'),
    'C': hx('#4a433c', 226), 'c': hx('#6e655b', 230),
    'f': hx('#5a524a', 206), 'F': hx('#766c61', 222), 'T': hx('#5c544b'), 't': hx('#4a443d'), 'S': hx('#c2c6c0'),
    'l': hx('#5c544b'), 'n': hx('#48423b'), 'B': hx('#e8a030'), 'g': hx('#2e2924'),
}
GC_BODY = [
    (7, 17, "O" * 11), (7, 31, "OOOO"),
    (8, 15, "OO" + "M" * 11 + "OO"), (8, 30, "MMMMMO"),
    (9, 15, "M" + "L" * 20 + "O"),
    (10, 15, "m" + "L" * 21 + "O"),
    (11, 15, "m" + "M" * 20 + "o"),
    (12, 15, "yy" + "YYY" + "u" * 8 + "Y" + "yyyy" + "YYY" + "o"),
    (13, 15, "uuuuu"), (13, 28, "u" * 8),
]
_CX = list(range(17, 30))
_CT = [6, 5, 4, 5, 4, 3, 4, 3, 4, 4, 5, 5, 6]                       # jagged breeding crest
GC_CREST = [(y, x, "c" if y == t else "C") for x, t in zip(_CX, _CT) for y in range(t, 7)]
_GX = list(range(17))
GC_TAIL = tail_from(dict(zip(_GX, [10, 9, 8, 8, 7, 7, 6, 6, 6, 6, 6, 6, 7, 7, 8, 8, 8])),
                    dict(zip(_GX, [10, 10, 9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 8, 8, 8])),
                    dict(zip(_GX, [10, 10, 10, 10, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 12, 12, 12])),
                    dict(zip(_GX, [10, 10, 11, 11, 11, 12, 12, 12, 12, 13, 13, 13, 13, 13, 13, 13, 12])), rim='F', fin='f', up='T', lo='t')
GC_STRIPE = [(10, 3, "S" * 9)]                                      # male's silver tail stripe
GC_MARK = [(8, 19, "D"), (9, 23, "D"), (8, 26, "D"), (10, 18, "D"), (9, 28, "D"), (10, 25, "D"), (9, 20, "D"),
           (11, 18, "W"), (11, 22, "W"), (11, 26, "W"), (11, 30, "W"),
           (12, 22, "k"), (12, 31, "k")]
GC_HEAD = [(8, 33, "Q"), (9, 33, "K")]
GC_LEGS = {k: [(y, x, s_.replace('c', 'g')) for (y, x, s_) in v] for k, v in AX_LEGS.items()}   # 'c' is the crest rim here


def great_crested_newt(row, f):
    W, H = 40, 16
    key = 'ABAC'[f]
    tail = grid(W, H, GC_TAIL + GC_STRIPE)
    tail = {p_: c for p_, c in tail.items() if p_[0] >= 1}                    # keep a pixel off the frame edge
    if row == 'move':
        tdy = {'A': lambda x: 0, 'B': lambda x: -1 if x <= 9 else 0, 'C': lambda x: 1 if x <= 9 else 0}[key]; legs = GC_LEGS[key]
    else:
        tdy = {'A': lambda x: 0, 'B': lambda x: -1 if x <= 5 else 0, 'C': lambda x: 1 if x <= 5 else 0}[key]; legs = GC_LEGS['A']
    T = lambda g: thick(g, 9)
    layers = [T(shift(tail, tdy)), T(grid(W, H, GC_CREST)), T(grid(W, H, GC_BODY)), lift(grid(W, H, GC_MARK), 9), grid(W, H, legs),
              lift(grid(W, H, GC_HEAD), 9)]
    return compose(W, H, GC_PAL, layers)


SPECIES = {'ms_axolotl_move_40x16_4f.png': (axolotl, 40, 16),
           'ms_chinese_fire_bellied_newt_move_34x12_4f.png': (fire_bellied_newt, 34, 12),
           'ms_great_crested_newt_move_40x16_4f.png': (great_crested_newt, 40, 16)}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from hd_paths import OUT as out
    for name, (fn, W, H) in SPECIES.items():
        sh = Image.new('RGBA', (W * 4, H * 2), (0, 0, 0, 0))
        for r, row in enumerate(('move', 'idle')):
            for f in range(4): sh.alpha_composite(fn(row, f), (f * W, r * H))
        sh.save(os.path.join(out, name)); print('built', name)
