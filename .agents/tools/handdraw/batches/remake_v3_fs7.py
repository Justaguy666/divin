"""Remake v3, forest stream batch 7 (not fish, 'move' sheets: rows move + idle, the lowest pixel on the floor row):
appalachian brook crayfish, cambarus robustus (big water crayfish), rusty crayfish, eastern musk turtle, eastern elliptio.
Rendering: volume.py on silhouettes traced with shapes.outline (carapaces, shells); limbs, heads, claws, siphons and feet as hand-
placed pixel clusters (Khoi's turtle rules: near legs only, a gap under the body, feet with a direction, toes and claws).
Anatomy from photos and field guides (Wikimedia Commons / iNaturalist / state wildlife guides, 25 Nov 2026).
render refs: cs florida cave crayfish, cs loggerhead musk turtle, cs rasp elimia (approved v3 non-fish).
usage: python remake_v3_fs7.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_cs8 import gait, pixmap, turtle_shell, MUSK, MUSK_FRONT, MUSK_HIND, crawl_turtle, down

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ crayfish
# Khoi 25 Nov: the three crayfish read as palette swaps of one sprite.  Each now has its own BUILD, from the characters field keys use
# to tell them apart: body proportions (compact / heavy / slender), the rostrum (short blunt / short / long tapering point), the
# chela (short broad / massive with two rows of tubercles / long smooth fingers with a gape, a black band and orange tips), the
# carapace texture (smooth / granular / smooth with rusty spots), the leg weight.
def crayfish(f, md, W, H, x0, x1, top, bot, body_c, leg, ant, claw, claw_d, tip, chela, rostrum, band=None, marks=None,
             legw=1, seg=(0.1, 0.19, 0.28, 0.37, 0.46), seg_dk=-2, seg_col=None, tub=None):
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: body_c)
    for u in seg:                                                                                    # abdomen segments
        x = at(cr, u)
        if seg_col: V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], fixed=seg_col)
        else: V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], dk=seg_dk)
    xg = at(cr, 0.6); V.mark([(xg, y) for y in range(cr.prof[xg][0], cr.prof[xg][1] - 1)], dk=-2)    # cervical groove
    if marks: marks(cr, V)
    V.apply(); finish(cr); cr.ol_top = cr.ol_side = 28
    st, tw = gait(f, md)
    t, b = cr.prof[cr.x1]
    rc = darken_lab(C(*body_c), 4, 1)
    for i, (dx, dy) in enumerate(rostrum): cr.extra.append((cr.x1 + dx, t + dy, A(rc)))              # rostrum
    xe = at(cr, 0.92); cr.extra += [(xe, cr.prof[xe][0] - 1, A(EYE_K)), (xe - 1, cr.prof[xe][0], A(C(*body_c)))]   # stalked eye
    for p in line((cr.x1, t), (W - 2, 2 + tw)) + [(W - 2, 1 + tw)]:                                  # long antenna
        if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(ant, 214)))
    for p in line((cr.x1, t + 1), (W - 4, 5 - tw)):                                                  # antennule
        if 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(ant, 200)))
    gape = (tw if md != 'move' else 0)
    rows = CHELA[chela]
    cx, cy = cr.x1 + 1, b - len(rows) + 1
    for p in line((at(cr, 0.86), b), (cx, b - 1)):                                                   # claw arm, 2 px thick
        cr.extra += [(p[0], p[1], A(leg)), (p[0], p[1] - 1, A(claw))]
    pal = {'P': claw, 'L': darken_lab(claw, -8, 1), 'D': claw_d, 'F': claw, 'B': band or claw_d, 'T': tip, 'M': claw_d,
           'W': tub or darken_lab(claw, -16, 1)}
    ch_px = {}
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            if ch == '.': continue
            yy = cy + r + (gape if r >= len(rows) - 2 and c >= 4 else 0)
            ch_px[(cx + c, yy)] = (ch, pal[ch])
    rim = darken_lab(claw_d, 22, 1.0)                                                                # a dark rim so the claw reads
    for (x, y), (ch, c) in ch_px.items():
        edge = any(q not in ch_px and q not in cr.body for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
        cr.extra.append((x, y, A(rim if (edge and ch in 'PLDM') else c)))
    for i, u in enumerate((0.56, 0.64, 0.72, 0.8)):                                                  # walking legs
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x - 1, H - 3)) + line((x - 1, H - 3), (x - 1 + dx, H - 1)):
            cr.extra.append((p[0], p[1], A(leg)))
            if legw > 1 and p[1] < H - 2: cr.extra.append((p[0] + 1, p[1], A(darken_lab(leg, 8, 1))))
    fan = {}                                                                                         # tail fan (telson + uropods)
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for i in range(6):
        x = cr.x0 - i
        for y in range(yc - 1 - i // 2 - (1 if i > 2 else 0), yc + 2 + i // 2 + (1 if i > 2 else 0)):
            fan[(x, y + (tw if i > 3 and md == 'move' else 0))] = 1.0
    fins = [dict(px=fan, col=(0, 0, 0))]
    fins[0]['fx'] = dict(col=C(*body_c), tip=C(body_c[0] + 4, body_c[1], body_c[2]), rays='lines', every=2, ray_dl=6, rim='none',
                         alpha=(224, 204))
    return cr.render(fins)


CHELA = {
    # short, broad chela, one row of pale tubercles on the inner edge (bartonii)
    'broad': ["..LLL...",
              ".LPPPPFT",
              "LPPWPD..",
              "DPPPMMT.",
              ".DDD...."],
    # massive chela with two rows of tubercles and long heavy fingers (robustus)
    'massive': ["..LLLLL....",
                ".LPWPWPPFFT",
                "LPPPPPPD...",
                "PPWPWPPMMMT",
                "DPPPPPD....",
                ".DDDD......"],
    # long smooth fingers with a wide gape, a black band before the orange tips (rusty)
    'slender': [".LLL.......",
                "LPPPPPFFBTT",
                "DPPPD......",
                ".DPPPMMMBT.",
                "..DD......."],
}


# appalachian brook crayfish 52x18 (Cambarus bartonii; mountain streams): small and COMPACT - a tall, wide, smooth carapace, a
# short abdomen, a SHORT BLUNT rostrum without spines, SHORT BROAD claws with one row of tubercles; olive-tan to brown.
def appalachian_brook_crayfish(f, md='move'):
    return crayfish(f, md, 52, 18, 15, 40,
                    top=[(0, 11), (0.12, 10.2), (0.36, 9.4), (0.46, 8.2), (0.54, 7), (0.78, 6.6), (0.92, 7.4), (1, 9.4)],
                    bot=[(0, 13), (0.14, 13.8), (0.4, 14.2), (0.88, 14.4), (0.96, 13.6), (1, 11.6)],
                    body_c=(60, 26, 78), leg=C(50, 24, 76), ant=C(62, 18, 76), claw=C(62, 30, 72), claw_d=C(44, 26, 70),
                    tip=C(80, 18, 80), chela='broad', rostrum=[(1, 1)], seg=(0.1, 0.2, 0.3, 0.4), seg_dk=-1)


# cambarus robustus 44x18 (big water crayfish; rocky rivers): HEAVY - a deep granular carapace, thick legs, MASSIVE claws with two
# rows of pale tubercles and long heavy fingers, orange tips; brown with a green-blue cast.
def cambarus_robustus(f, md='move'):
    def marks(cr, V):
        V.mark(dots(cr, 0.56, 0.94, 0.1, 0.6, 2, 2, seed=52), dk=-1)                                 # granular carapace
    return crayfish(f, md, 44, 18, 8, 31,
                    top=[(0, 10.6), (0.12, 9.6), (0.38, 8.8), (0.48, 7.6), (0.56, 6.4), (0.8, 6), (0.93, 6.8), (1, 9)],
                    bot=[(0, 13), (0.12, 13.8), (0.4, 14.4), (0.9, 14.4), (0.97, 13.6), (1, 11.8)],
                    body_c=(50, 18, 120), leg=C(44, 16, 115), ant=C(56, 14, 115), claw=C(52, 20, 118), claw_d=C(36, 18, 118),
                    tip=C(64, 44, 56), tub=C(74, 14, 100), chela='massive', rostrum=[(1, 1), (2, 1)], marks=marks, legw=2)


# rusty crayfish 52x18 (Faxonius rusticus; invasive in eastern streams): SLENDER - a long smooth carapace and a long abdomen with
# dark segment margins, a LONG rostrum tapering to a point, a RUSTY SPOT on each side of the carapace, smooth claws with LONG
# fingers and a wide gape, a BLACK BAND before the ORANGE tips; grey-green to brown.
def rusty_crayfish(f, md='move'):
    def marks(cr, V):
        x = at(cr, 0.7); y = ypos(cr, x, 0.46)
        V.mark([(x, y), (x + 1, y), (x - 1, y + 1), (x, y + 1), (x + 1, y + 1), (x, y + 2)], fixed=C(50, 44, 42))
        V.mark(dots(cr, 0.06, 0.5, 0.15, 0.6, 3, 3, seed=53), dk=-1)                               # fine speckles on the tail
    return crayfish(f, md, 52, 18, 11, 36,                                                            # spritesig 27 Nov: own build -
                    top=[(0, 11.8), (0.18, 11.2), (0.42, 11.0), (0.5, 10.2), (0.58, 9.4), (0.8, 9.2), (0.94, 9.8), (1, 11)],   # a lower,
                    bot=[(0, 13.4), (0.2, 13.8), (0.5, 14.2), (0.9, 14.2), (1, 12.8)],                         # shorter body
                    body_c=(58, 16, 108), leg=C(50, 14, 100), ant=C(62, 14, 100), claw=C(62, 20, 105), claw_d=C(44, 18, 105),
                    tip=C(64, 54, 58), band=C(20, 6, 90), chela='slender',
                    rostrum=[(1, 1), (2, 1), (3, 1), (4, 2), (5, 2)], marks=marks, seg_col=C(38, 12, 105))


# ------------------------------------------------------------------------------------------------ eastern musk turtle 32x16
# photos (Sternotherus odoratus; "stinkpot", eastern streams): a small turtle with a smooth, HIGH-DOMED dark olive-brown to black
# carapace (often algae-dusted), a tiny plastron; a pointed snout, TWO PALE YELLOW STRIPES on the side of the head (above and below
# the eye) running back to the neck, BARBELS on the chin and the throat; short legs with webbed feet and claws, a short tail.
# Built as the approved cs loggerhead musk turtle (same genus): hand-placed head and limbs under a traced dome.
EM = dict(MUSK)
EM.update({'K': C(26, 8, 80), 'D': C(34, 10, 80), 'M': C(42, 10, 80), 'L': C(50, 10, 80), 'S': C(30, 8, 80), 'Y': C(76, 40, 92),
           'J': C(62, 14, 80), 'R': C(70, 18, 80), 'C': C(20, 6, 80)})
EM_HEAD = ["....KKK..",
           "...KYYYK.",                 # pale stripe ABOVE the eye
           "..KMMEMLK",
           ".KMLLBLLK",
           "KYYYYYYDK",                 # pale stripe BELOW the eye, both running back to the neck
           "MMDJJJJK.",
           "DDDMMMK..",
           "..R.R.R.."]                 # chin and throat barbels
EM_HEAD_N = ["..." + EM_HEAD[0], "..." + EM_HEAD[1], "..." + EM_HEAD[2], "KKKKKMLLBLLK", "MMMMYYYYYYDK", "MMMMMDJJJJK.",
             "DDDDDDMMMK..", "..." + EM_HEAD[7]]          # Khoi 25 Nov: a neck from under the shell, the head attached


EM_HEAD2 = [".......KKK..",              # Khoi 26 Nov: head scaled down to match the shell
            ".....KYYYYK.",              # pale stripe ABOVE the eye
            "KKKKKMMELLLK",
            "MMMMMMLBLLDK",
            "YYYYYYYYYYK.",              # pale stripe BELOW the eye, running back along the neck
            "....R.R.R..."]              # chin and throat barbels


def eastern_musk_turtle(f, md='move'):
    W, H = 32, 16
    return crawl_turtle(f, md, W, H, EM, EM_HEAD2, (19, 8), (15, 13), (3, 13), [(3, 12, 'M'), (2, 13, 'D')],
                        lambda: turtle_shell(W, H, (4, 24, down([(0, 10.2), (0.1, 7.2), (0.25, 4.4), (0.45, 2.6), (0.6, 2.4),
                                                                (0.75, 3.4), (0.88, 5.4), (0.96, 7.6), (1, 9.6)], 2),
                                                     down([(0, 10), (0.12, 10.5), (0.3, 11), (0.5, 11.4), (0.7, 11), (0.88, 10.5),
                                                           (1, 10)], 2)),
                                             ((40, 16, 85), (60, 26, 80)), seams=((0.36, 0), (0.62, 0)),
                                             streaks=((0.3, 0.4), (0.5, 0.28), (0.66, 0.42))))


# ------------------------------------------------------------------------------------------------ eastern elliptio 24x12
# photos (Elliptio complanata; sandy stream beds): a freshwater MUSSEL, an elongated trapezoid shell (rounded front, a longer
# straighter rear with a faint ridge), the beak (umbo) near the front, dark brown to black with concentric GROWTH LINES (juveniles
# rayed green); it lies half buried, the pale orange-white FOOT pushing into the sand at the front, two short SIPHONS (dark-
# edged, fringed) open at the rear.  render refs: cs rasp elimia (shell lit top-left, darker toward the bottom, outline a darker
# shade of the shell).
def eastern_elliptio(f, md='move'):
    W, H = 24, 12
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()
    push = [0, 1, 1, 0][f] if md == 'move' else 0
    tw = [0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f]
    foot = C(74, 22, 62); foot_d = C(62, 24, 58)
    for (x, y) in [(19, 9), (20, 9), (20, 10), (21, 10), (21, 11), (22, 11), (19, 10), (20, 11)]:        # foot into the sand
        px[x + push, y] = A(foot if y < 11 else foot_d)
    for (x, y, c) in [(2, 4, C(66, 18, 60)), (1, 4 - (tw > 0), C(30, 10, 60)), (2, 5, C(60, 18, 60)), (1, 6, C(30, 10, 60)),
                      (2, 6, C(66, 18, 60))]:                                                         # siphons, dark-fringed
        px[x, y] = A(c)
    shell = {}
    cx, cy, a, b = 11.5, 6.6, 9.4, 4.0
    for y in range(H - 1):
        for x in range(W):
            dx = (x + 0.5 - cx) / a; dy = (y + 0.5 - cy) / b
            k = 2.2 if dx < 0 else 2.0                                                               # squarer rear
            if abs(dx) ** k + abs(dy) ** 2 <= 1.0: shell[(x, y)] = math.hypot(dx * 1.0, dy * 1.2)
    Ls = [46, 40, 34, 28]
    for (x, y), r in shell.items():
        edge = any((x + a_, y + b_) not in shell for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        k = 0 if y < 5 else (1 if y < 7 else (2 if y < 9 else 3))                                     # lit top, darker toward the bed
        ring = math.hypot((x + 0.5 - 7.0) / 1.6, (y + 0.5 - 3.0) / 1.0)
        if int(ring) % 3 == 2 and not edge: k = min(3, k + 1)                                          # growth lines around the beak
        L = Ls[k] - (12 if edge else 0)
        px[x, y] = A(C(max(16, L), 14, 70 - 4 * k))
    px[7, 3] = A(C(56, 10, 72)); px[8, 3] = A(C(52, 10, 72))                                            # eroded beak, paler
    return im


SPECIES = {
    'fs_appalachian_brook_crayfish_move_52x18_4f.png': (appalachian_brook_crayfish, 52, 18, 2),
    'fs_cambarus_robustus_move_44x18_4f.png': (cambarus_robustus, 44, 18, 2),
    'fs_rusty_crayfish_move_52x18_4f.png': (rusty_crayfish, 52, 18, 2),
    'fs_eastern_musk_turtle_move_32x16_4f.png': (eastern_musk_turtle, 32, 16, 2),
    'fs_elliptio_complanata_move_24x12_4f.png': (eastern_elliptio, 24, 12, 2),
}
NEW_SPECIES = ()

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
