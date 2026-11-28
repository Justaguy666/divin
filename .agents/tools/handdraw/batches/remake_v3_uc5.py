"""Remake v3, underwater cave batch 5 (bottom fish, 'move' sheets: rows move + idle, the belly on the floor row): bentuvia's goby,
leopard-spotted goby, liechtenstein's goby, steinitz's cave goby, blackface blenny (a triplefin), madeira rockfish.  Rendering:
volume.py; fins by paired.py (floor=True); pectoral fans over the flank (finkit.pectoral_over), as the approved ms bullhead.
Every body TRACED from photos with shapes.outline() and compared with the approved bottom fish: four gobies that differ in BUILD
(the tiny stubby liechtenstein's, the small big-eyed bentuvia's, the mid leopard-spotted with a tall first dorsal, the long pale
cave goby with big fins), the triplefin with THREE dorsals and a black face, the big-headed warty scorpionfish.  No mouths (rule G).
Sizes: bentuvia's 30x14 -> 28x12, leopard-spotted 34x14, liechtenstein's 24x12 -> 24x10, steinitz's 36x14 -> 34x14, blackface
blenny 32x12, madeira rockfish 38x18 -> 36x18.  Photos: Wikimedia Commons / iNaturalist / FishBase / Reef Life Survey (26 Nov 2026).
usage: python remake_v3_uc5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from remake_v3_cs7 import amp
from remake_v3_fs1 import line_at
from remake_v3_fs2 import vbar, fx


def goby(f, md, W, H, x0, x1, top, bot, base, marks, eye_u, d1, d2, anal, tail, pect, fin_c, fin_spots=None, d1_c=None):
    """a goby on the floor: a cylindrical body resting on the last row, the eyes HIGH on the head, two separate dorsals, a rounded
    tail, a pectoral fan over the flank (the fused pelvic disc lies under the belly, hidden on the floor)"""
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    back, flank, belly = base
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.8 else flank))
    marks(cr, V)
    V.apply(); finish(cr)
    xe = at(cr, eye_u); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 14, 60))
    b, fl = amp(f, md)
    xp = at(cr, pect[0]); pectoral_over(cr, xp, cr.prof[xp][1] - 2, pect[1], pect[2], fin_c, rim=None, a=210, flap=fl)
    fins = [fp.tail(cr, tail[0], tail[1], 'rounded', bend=b * 0.6),
            fp.edge(cr, d1[0], d1[1], d1[2], 'rounded', lean=0.4, flut=fl * 0.5),
            fp.edge(cr, d2[0], d2[1], d2[2], 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.4, flut=-fl)]
    d = dict(col=fin_c, tip=C(min(94, fin_c_L(fin_c) + 6), 8, 60), rays='lines', every=2, ray_dl=8, rim='none', alpha=(210, 190))
    for i, fn in enumerate(fins):
        fn['fx'] = dict(d)
        if fin_spots: fn['fx']['spots'] = (fin_spots, 2, 2, 1)
    if d1_c: fins[1]['fx'].update(col=d1_c[0], tip=d1_c[1])
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


def fin_c_L(c):
    from pfdraw import to_lab
    return to_lab(c)[0]


def blotch(cr, V, n, u0, u1, v0, v1, col, seed, size=2):
    random.seed(seed); pts = []
    for _ in range(n):
        x = at(cr, random.uniform(u0, u1)); y = ypos(cr, x, random.uniform(v0, v1))
        pts += [(x + dx, y + dy) for dx in range(size) for dy in range(size) if random.random() < 0.8]
    V.mark(pts, fixed=col)


# ------------------------------------------------------------------------------------------------ bentuvia's goby 28x12
# photos (Didogobius bentuvii; Mediterranean cave sand): a SMALL goby with a BIG EYE and a short snout; PALE translucent beige-pink
# with ORANGE-BROWN SADDLES and blotches along the back and side; clear fins with faint orange spots.
def bentuvias_goby(f, md='move'):
    def marks(cr, V):
        blotch(cr, V, 8, 0.08, 0.8, 0.0, 0.5, C(56, 36, 50), 171)
    return goby(f, md, 28, 12, 5, 25, top=[(0, 8.8), (0.2, 7.8), (0.5, 6.8), (0.76, 6.2), (0.9, 6.4), (1, 8.4)],
                bot=[(0, 10.4), (0.2, 11.2), (0.4, 11.4), (0.9, 11.4), (1, 10.6)],
                base=((74, 14, 50), (80, 12, 45), (86, 6, 50)), marks=marks, eye_u=0.86,
                d1=(0.56, 0.7, 4), d2=(0.16, 0.46, 3.5), anal=(0.14, 0.36, 2), tail=(5, 4), pect=(0.7, 6, 3),
                fin_c=C(82, 10, 50), fin_spots=C(64, 34, 50))


# ------------------------------------------------------------------------------------------------ leopard-spotted goby 34x14
# photos (Thorogobius ephippiatus; cave mouths): a mid-size goby, a broad head; PALE CREAM covered in big ORANGE-RED to brown LEOPARD
# SPOTS ringed darker; a TALL rounded first dorsal with a dark spot at its rear base, a long second dorsal, spotted fins.
def leopard_spotted_goby(f, md='move'):
    def marks(cr, V):
        blotch(cr, V, 14, 0.04, 0.84, 0.05, 0.75, C(50, 46, 45), 172, size=2)
    return goby(f, md, 34, 14, 6, 31, top=[(0, 10), (0.2, 9), (0.5, 7.6), (0.74, 6.8), (0.9, 7), (1, 9)],
                bot=[(0, 12), (0.2, 12.8), (0.4, 13.4), (0.9, 13.4), (1, 12.4)],
                base=((78, 12, 70), (84, 10, 70), (88, 6, 70)), marks=marks, eye_u=0.86,
                d1=(0.52, 0.68, 5.5), d2=(0.12, 0.46, 4), anal=(0.12, 0.36, 2.5), tail=(6, 5), pect=(0.7, 7, 4),
                fin_c=C(82, 10, 70), fin_spots=C(54, 44, 45))


# ------------------------------------------------------------------------------------------------ liechtenstein's goby 24x10
# photos (Corcyrogobius liechtensteini; Mediterranean cave crevices): a TINY STUBBY goby, a blunt round head; DARK BROWN with 4-5 PALE
# CREAM VERTICAL BANDS; dusky fins.
def liechtensteins_goby(f, md='move'):
    def marks(cr, V):
        for u in (0.12, 0.32, 0.52, 0.72): V.mark(vbar(cr, u, 0.0, 0.9), fixed=C(80, 14, 75))
    return goby(f, md, 24, 10, 4, 21, top=[(0, 7.2), (0.2, 6.4), (0.5, 5.4), (0.78, 4.8), (0.92, 5), (1, 6.6)],
                bot=[(0, 8.4), (0.2, 9), (0.4, 9.4), (0.92, 9.4), (1, 8.8)],
                base=((34, 18, 55), (40, 18, 55), (50, 14, 60)), marks=marks, eye_u=0.86,
                d1=(0.56, 0.7, 3), d2=(0.16, 0.46, 3), anal=(0.14, 0.34, 2), tail=(4, 3), pect=(0.7, 5, 2),
                fin_c=C(40, 14, 55))


# ------------------------------------------------------------------------------------------------ steinitz's cave goby 34x14
# photos (Gammogobius steinitzi; deep Mediterranean caves): a LONG, slender, PALE goby - whitish-yellow and translucent, big eyes,
# LARGE fins (a tall first dorsal with a DARK SPOT, a long second dorsal and anal, a big rounded tail), faint yellow on the head.
def steinitzs_cave_goby(f, md='move'):
    def marks(cr, V):
        V.mark([(x, ypos(cr, x, 0.5)) for x in range(at(cr, 0.8), cr.x1)], fixed=C(84, 40, 92))
    return goby(f, md, 34, 14, 7, 31, top=[(0, 10.4), (0.2, 9.8), (0.5, 8.8), (0.78, 8.2), (0.92, 8.4), (1, 10)],
                bot=[(0, 12), (0.2, 12.6), (0.4, 13.4), (0.9, 13.4), (1, 12.4)],
                base=((84, 10, 90), (88, 8, 90), (90, 5, 90)), marks=marks, eye_u=0.88,
                d1=(0.56, 0.7, 5), d2=(0.1, 0.46, 4), anal=(0.08, 0.38, 3), tail=(7, 5), pect=(0.72, 7, 3),
                fin_c=C(86, 8, 90), d1_c=(C(30, 8, 60), C(86, 8, 90)))


# ------------------------------------------------------------------------------------------------ blackface blenny 32x12
# photos (Tripterygion delaisi, a triplefin; cave walls, breeding male): a slim blenny with a pointed head and THREE separate
# DORSAL fins (a small first, a long second, a third); the male bright YELLOW with a BLACK HEAD (the "black face"), dark bars on the
# body; yellow fins.
def blackface_blenny(f, md='move'):
    W, H = 32, 12
    cr = Creature(W, H)
    outline(cr, 5, 29, top=[(0, 8.6), (0.2, 7.8), (0.5, 6.6), (0.78, 6), (0.92, 6.4), (1, 8.4)],
            bot=[(0, 10.2), (0.2, 10.8), (0.4, 11.4), (0.9, 11.4), (1, 10.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (22, 8, 60) if u > 0.74 else ((80, 60, 92) if v > 0.7 else (74, 64, 90)))   # black face, yellow body
    for u in (0.16, 0.34, 0.52, 0.68): V.mark(vbar(cr, u, 0.0, 0.6), dk=-3)
    V.apply(); finish(cr)
    xe = at(cr, 0.88); cr.eye = (xe, cr.prof[xe][0] + 1, C(70, 40, 90))
    b, fl = amp(f, md)
    xp = at(cr, 0.72); pectoral_over(cr, xp, cr.prof[xp][1] - 2, 5, 3, C(78, 60, 90), rim=None, a=214, flap=fl)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.7, 0.78, 3, 'triangle', lean=0.3, flut=fl * 0.5),                          # 1st dorsal
            fp.edge(cr, 0.4, 0.66, 3, 'rounded', lean=0.3, flut=fl),                                  # 2nd
            fp.edge(cr, 0.12, 0.36, 2.5, 'rounded', lean=0.3, flut=fl),                               # 3rd
            fp.edge(cr, 0.1, 0.5, 2, 'low', up=False, lean=0.3, flut=-fl)]
    fx(fins, *[dict(col=C(76, 56, 90), tip=C(82, 48, 90), alpha=(214, 196))] * 5)
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False))


# ------------------------------------------------------------------------------------------------ madeira rockfish 36x18
# photos (Scorpaena maderensis; cave ledges): a SCORPIONFISH - a BIG HEAD with SPINES and fleshy SKIN FLAPS, a stout body resting on
# its fins; mottled RED-BROWN, pink and cream, WARTY; a long spiny dorsal, big rounded PECTORAL fans, a rounded tail with dark bands.
def madeira_rockfish(f, md='move'):
    W, H = 36, 18
    cr = Creature(W, H)
    outline(cr, 7, 32, top=[(0, 11.6), (0.2, 10.4), (0.46, 8.4), (0.7, 7.2), (0.86, 7.4), (0.96, 9), (1, 11)],
            bot=[(0, 13.8), (0.2, 15), (0.4, 16.4), (0.6, 16.8), (0.92, 16.6), (1, 14.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (64, 20, 40) if v > 0.8 else (48, 34, 38))
    random.seed(176); pts = []
    for _ in range(26):
        x = at(cr, random.uniform(0.04, 0.96)); y = ypos(cr, x, random.uniform(0.04, 0.8)); pts.append((x, y))
    V.mark(pts[:13], fixed=C(74, 16, 60)); V.mark(pts[13:], fixed=C(30, 24, 35))                     # warty pale / dark mottling
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(60, 30, 40))
    b, fl = amp(f, md)
    xp = at(cr, 0.7); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 8, 5, C(56, 30, 38), rim=C(70, 20, 50), a=220, flap=fl)
    fins = [fp.tail(cr, 5, 5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.4, 0.8, 4, every=2, valley=0.4, lean=0.3),
            fp.edge(cr, 0.16, 0.38, 3.5, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.14, 0.3, 2.5, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, dict(col=C(56, 28, 40), tip=C(62, 24, 40), bands=(C(30, 22, 35), 2)), dict(col=C(52, 30, 38), tip=C(66, 22, 45)),
       dict(col=C(56, 28, 40), tip=C(62, 24, 40)), dict(col=C(56, 28, 40), tip=C(62, 24, 40)))
    im = cr.render(paired(cr, fins, f, floor=True, pelvic=False))
    px = im.load(); xe2 = at(cr, 0.84); te = cr.prof[xe2][0]                                          # skin flaps over the eye
    for (x, y) in ((xe2, te - 1), (xe2 + 2, te - 1), (xe2 + 2, te - 2)):
        if 0 <= y < H and px[x, y][3] == 0: px[x, y] = tuple(int(v) for v in C(60, 26, 40)[:3]) + (255,)
    return im


SPECIES = {
    'uc_bentuvias_goby_move_28x12_4f.png': (bentuvias_goby, 28, 12, 2),
    'uc_leopard_spotted_goby_move_34x14_4f.png': (leopard_spotted_goby, 34, 14, 2),
    'uc_liechtensteins_goby_move_24x10_4f.png': (liechtensteins_goby, 24, 10, 2),
    'uc_steinitzs_cave_goby_move_34x14_4f.png': (steinitzs_cave_goby, 34, 14, 2),
    'uc_blackface_blenny_move_32x12_4f.png': (blackface_blenny, 32, 12, 2),
    'uc_madeira_rockfish_move_36x18_4f.png': (madeira_rockfish, 36, 18, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
