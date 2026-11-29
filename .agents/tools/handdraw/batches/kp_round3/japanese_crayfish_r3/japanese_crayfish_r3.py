"""Japanese crayfish (zarigani, Cambaroides japonicus) - replaces the pond mussel in the koi pond roster (Khoi, 29 Nov).  Its OWN
build, apart from the rocky-river stone and white-clawed crayfish: SMALL and STOUT (32x14), a smooth domed carapace with the
cervical groove, a short rostrum, short BROAD claws held forward, a compact abdomen of five segments and a wide tail fan; chestnut
red-brown above, paler beneath, the claw tips light.  Crawler sheet like the other crayfish: row 1 move (the legs step A-B-A-C),
row 2 idle (the claws open, the antennae sway).  House palette rule: every outline pixel a dark shade of its region; no back
highlight.  Experimental only - nothing goes into the game."""
import os
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); W, H = 32, 14
PAL = {'1': (150, 78, 52), '2': (122, 58, 40), 'b': (182, 122, 88), 'O': (62, 26, 18), 'o': (98, 52, 36),
       'T': (164, 98, 68), 't': (190, 130, 96), 'U': (80, 38, 24),
       'c': (138, 62, 40), 'C': (112, 48, 30), 'w': (214, 160, 120), 'P': (58, 22, 14),
       'l': (132, 72, 50), 'L': (100, 54, 38), 'a': (156, 104, 78), 'K': (16, 10, 8)}
def sp(d): return {(x, y) for y, (a, b) in d.items() for x in range(a, b + 1)}
# drawn part by part {row: (x0, x1)}: a domed CARAPACE with the rostrum; a narrower ABDOMEN of scalloped segments; a wide
# TAIL FAN; a big CLAW (arm, broad palm, two fingers) held forward; four walking legs; a long antenna and a short antennule
CARA = sp({3: (17, 22), 4: (15, 24), 5: (14, 25), 6: (14, 26), 7: (14, 27), 8: (14, 26), 9: (14, 25), 10: (15, 24)})
ABDO = sp({7: (4, 13), 8: (4, 13), 9: (4, 13), 10: (5, 13)}) | {(x, 6) for x in (5, 6, 8, 9, 11, 12, 13)}   # notches at x7, x10
FAN = sp({4: (1, 2), 5: (0, 3), 6: (0, 3), 7: (0, 3), 8: (0, 3), 9: (0, 3), 10: (0, 3), 11: (0, 3), 12: (1, 2)})
GROOVE = {(19, 4), (19, 5), (18, 6), (18, 7), (18, 8)}
JOINTS = {(7, 7), (7, 8), (7, 9), (10, 7), (10, 8), (10, 9)}
ARM = {(24, 10), (25, 10)}
PALM = sp({8: (27, 29), 9: (26, 30), 10: (26, 30), 11: (26, 30), 12: (27, 29)})   # a broad oval palm
LEGS_X = (16, 18, 20, 22)


def frame(f, row):
    out = {}
    def shape(S, base, under, top_o, bot_o, extra=None, nb=None):
        N = nb or S
        for (x, y) in S:
            c = base
            if (x, y + 1) not in S: c = under
            if extra and (x, y) in extra: c = extra[(x, y)]
            if any(q not in N for q in ((x, y - 1), (x - 1, y), (x + 1, y))) and (x, y + 1) in S: c = top_o
            if (x, y + 1) not in S: c = bot_o if any(q not in N for q in ((x - 1, y), (x + 1, y))) else under
            out[(x, y)] = c
    shape(FAN, 'T', 't', 'U', 'U', {q: 't' for q in ((1, 8), (2, 8), (1, 7), (2, 9))}, nb=FAN | ABDO)
    shape(ABDO, '1', 'b', 'O', 'o', {q: '2' for q in JOINTS}, nb=ABDO | FAN | CARA)
    shape(CARA, '1', 'b', 'O', 'o', {q: '2' for q in GROOVE})
    out[(26, 5)] = 'K'; out[(26, 4)] = 'O'
    sway = (0, 1, 0, -1)[f] if row == 1 else (0, 0, 0, 1)[f]
    for q in ((28, 5), (28, 4), (29, 3), (29, 2 - (sway > 0)), (30, 1 - (sway > 0) + (sway < 0)), (31, 0 + (sway < 0))):
        if 0 <= q[1] < H: out[q] = 'a'
    for q in ((28, 7), (29, 7), (30, 6), (31, 6 - (sway > 0))): out[q] = 'a'
    opn = row == 1 and f in (1, 3)
    for q in ARM: out[q] = 'c'
    for (x, y) in PALM:
        edge = any(q not in PALM for q in ((x, y - 1), (x, y + 1), (x - 1, y)))
        out[(x, y)] = 'P' if edge else ('C' if y >= 11 else 'c')
    if opn: fingers = {(31, 8): 'w', (31, 9): 'c', (31, 11): 'c', (31, 12): 'w'}            # the pincer open
    else: fingers = {(31, 9): 'w', (31, 10): 'P', (31, 11): 'w'}                             # closed
    out.update(fingers)
    for i, lx in enumerate(LEGS_X):
        d = 0
        if row == 0 and f == 1: d = 1 if i % 2 == 0 else -1
        if row == 0 and f == 3: d = -1 if i % 2 == 0 else 1
        for q, k in (((lx, 11), 'l'), ((lx - 1 + d, 12), 'l'), ((lx - 1 + d, 13), 'L')):
            if q not in out: out[q] = k
    for q in ((8, 11), (11, 11)): out.setdefault(q, 'b')
    return out


def render(f, row):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for (x, y), k in frame(f, row).items():
        if 0 <= x < W and 0 <= y < H: im.putpixel((x, y), PAL[k] + (255,))
    return im


if __name__ == '__main__':
    sh = Image.new('RGBA', (W * 4, H * 2), (0, 0, 0, 0))
    for r in range(2):
        for i in range(4): sh.paste(render(i, r), (i * W, r * H))
    sh.save(os.path.join(OUT, 'japanese_crayfish_r3_move_32x14_4f.png'))
    bg = Image.new('RGBA', (W * 4 * 10 + 30, H * 2 * 10 + 10), (70, 112, 96, 255))
    for r in range(2):
        for i in range(4): bg.alpha_composite(render(i, r).resize((W * 10, H * 10), Image.NEAREST), (i * (W * 10 + 10), r * (H * 10 + 10)))
    ref = Image.open(os.path.join(OUT, '../../../../.agents/tools/handdraw/_out/rr_stone_crayfish_move_34x14_4f.png')).convert('RGBA').crop((0, 0, 34, 14))
    s1 = Image.new('RGBA', (300, 60), (70, 112, 96, 255)); s1.alpha_composite(render(0, 0), (10, 20)); s1.alpha_composite(ref, (60, 20))
    s1.alpha_composite(render(0, 0).resize((60, 28), Image.NEAREST), (120, 16)); s1.alpha_composite(ref.resize((68, 28), Image.NEAREST), (200, 16))
    full = Image.new('RGBA', (bg.width, bg.height + 70), (236, 236, 232, 255)); full.paste(bg, (0, 0)); full.paste(s1, (0, bg.height + 5))
    full.save(os.path.join(OUT, 'japanese_crayfish_r3_views.png')); print('ok')
