"""Remake v3, underwater cave batch 2 (cave reef fish): glasseye, red bigeye, blackbar soldierfish, longspine squirrelfish,
swallowtail seaperch, painted comber, pearlfish, blue devilfish (redrawn in v3 - Khoi 26 Nov, earlier kept as it was).
Rendering: volume.py; fins by paired.py.  Every body TRACED from photos with shapes.outline() (rule A) and compared with the
approved fish of the same kind: the deep oval glasseye with a rounded tail, the longer bigeye with a jutting jaw and lunate tail,
the deep soldierfish with its black gill bar, the long squirrelfish with a long upper tail lobe, the anthias with tail filaments,
the barred comber, the eel-like translucent pearlfish, the oblong blue devil with big rounded fins.  Photos: Wikimedia Commons /
iNaturalist / FishBase / Reef Life Survey (26 Nov 2026).
usage: python remake_v3_uc2.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at, ypos, outline, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs4 import mixed_edge

P = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def paint(im, pts, col, a=255, only_empty=True):
    px = im.load(); W, H = im.size
    for (x, y) in pts:
        if 0 <= x < W and 0 <= y < H and (not only_empty or px[x, y][3] == 0): px[x, y] = P(col, a)


# ------------------------------------------------------------------------------------------------ glasseye 38x26
# photos (Heteropriacanthus cruentatus; night cave reefs): a DEEP OVAL, L/D ~2.3, an ENORMOUS eye and an upturned mouth; RED mottled
# with SILVERY blotches; one continuous spiny-to-soft dorsal and a matching anal, both rounded behind; a ROUNDED-truncate tail.
def glasseye(f):
    W, H = 38, 26
    cr = Creature(W, H)
    outline(cr, 7, 33, top=[(0, 11.4), (0.14, 9.8), (0.4, 7.4), (0.62, 6.8), (0.82, 7.4), (0.94, 9.2), (1, 11)],
            bot=[(0, 14), (0.14, 15.8), (0.4, 18.4), (0.62, 18.6), (0.84, 17.6), (0.95, 15.6), (1, 13.2)])
    narrow_mouth(cr, 3, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    red, silver = (52, 50, 32), (78, 10, 40)
    V.fill(lambda x, y, u, v: red)
    random.seed(141); blot = []
    for _ in range(7):                                                                               # irregular silver blotches
        x = at(cr, random.uniform(0.1, 0.74)); y = ypos(cr, x, random.uniform(0.22, 0.7))
        blot += [(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1), (x + 2, y + random.randint(0, 1)), (x - 1, y + 1)]
    V.mark(blot, fixed=C(*silver))
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.36, C(54, 40, 32)); cr.eye_big = True
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'truncate', bend=b * 0.7),
            fp.spiny(cr, 0.34, 0.68, 4, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.1, 0.34, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.1, 0.34, 5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 4, width=2, angle=42, flut=FL[f])]
    fx(fins, *[dict(col=C(50, 46, 32), tip=C(56, 42, 32), alpha=(214, 196))] * 4, dict(col=C(40, 30, 32), tip=C(44, 28, 32), rays='none'))
    im = cr.render(paired(cr, fins, f))
    xe = at(cr, 0.84); ye = ypos(cr, xe, 0.36)                                                       # the huge eye: a 2x2 pupil
    px = im.load()
    for (dx, dy, c) in ((0, 0, C(14, 6, 30)), (-1, 0, C(14, 6, 30)), (0, 1, C(14, 6, 30)), (-1, 1, C(14, 6, 30)), (1, -1, C(88, 4, 60))):
        px[xe + dx, ye + dy] = P(c)
    return im


# ------------------------------------------------------------------------------------------------ red bigeye 40x24
# photos (Priacanthus arenatus): LONGER and more compressed than the glasseye, L/D ~3, the LOWER JAW JUTTING up, a huge eye; plain
# bright RED; a long continuous dorsal, a long anal, a LUNATE tail with long lobes, long dark-edged pelvics.
def red_bigeye(f):
    W, H = 40, 24
    cr = Creature(W, H)
    outline(cr, 7, 35, top=[(0, 10.6), (0.14, 9.6), (0.4, 7.8), (0.64, 7.4), (0.84, 7.8), (0.95, 9.2), (1, 10.8)],
            bot=[(0, 13), (0.14, 14.4), (0.4, 16.2), (0.64, 16.4), (0.84, 15.8), (0.95, 14.6), (1, 12.4)])
    narrow_mouth(cr, 3, drop=-0.8)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 44, 36) if v > 0.8 else (50, 54, 32))
    V.mark(dots(cr, 0.06, 0.8, 0.1, 0.7, 2, 2, seed=142), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(54, 44, 32))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 7, 'forked', bend=b, fork=0.7),
            fp.spiny(cr, 0.36, 0.7, 3.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.08, 0.36, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.08, 0.36, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 6, width=2, angle=38, flut=FL[f])]
    fx(fins, *[dict(col=C(50, 50, 32), tip=C(40, 40, 30), tip_from=0.7, alpha=(214, 196))] * 4,
       dict(col=C(48, 46, 32), tip=C(22, 12, 30), tip_from=0.6, rays='none'))
    im = cr.render(paired(cr, fins, f))
    return im


# ------------------------------------------------------------------------------------------------ blackbar soldierfish 38x26
# photos (Myripristis jacobus; cave ceilings, Caribbean): DEEP and chunky, L/D ~2.4, a big eye, rows of big ROUGH SCALES; RED with
# a BLACK VERTICAL BAR just behind the gill cover; the spiny dorsal red, the soft dorsal, anal, pelvics and tail with WHITE LEADING
# EDGES; a forked tail.
def blackbar_soldierfish(f):
    W, H = 38, 26
    cr = Creature(W, H)
    outline(cr, 7, 33, top=[(0, 11.6), (0.14, 10), (0.4, 7.6), (0.62, 7), (0.82, 7.4), (0.94, 9.2), (1, 11.4)],
            bot=[(0, 14), (0.14, 15.8), (0.4, 18.2), (0.64, 18.4), (0.84, 17.4), (0.95, 15.4), (1, 13.4)])
    narrow_mouth(cr, 3, drop=-0.3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 34, 40) if v > 0.78 else (50, 50, 34))
    V.mark([(x, y) for x in range(at(cr, 0.06), at(cr, 0.76)) for y in range(ypos(cr, x, 0.06), ypos(cr, x, 0.84))
            if (x + 2 * y) % 4 == 0], dk=-2)                                                           # rough scale rows
    V.mark(vbar(cr, 0.76, 0.06, 0.9, w=2), fixed=C(14, 6, 30))                                       # the black bar
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(56, 40, 34))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'forked', bend=b, fork=0.5),
            fp.spiny(cr, 0.4, 0.72, 4.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.14, 0.38, 5, 'falcate', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.34, 4.5, 'falcate', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.68, 4, width=2, angle=42, flut=FL[f])]
    wt = C(90, 4, 60)
    fx(fins, dict(col=C(50, 46, 34), tip=C(56, 44, 34)), dict(col=C(50, 48, 34), tip=C(60, 42, 34)),
       dict(col=C(50, 46, 34), tip=wt, tip_from=0.8), dict(col=C(50, 46, 34), tip=wt, tip_from=0.8),
       dict(col=C(50, 46, 34), tip=wt, tip_from=0.6, rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ longspine squirrelfish 42x26
# photos (Holocentrus rufus): LONG and pointed-snouted, L/D ~3.2, a big eye; RED with SILVERY-WHITE horizontal STRIPES; a long spiny
# dorsal with WHITE SPOT TIPS, a soft dorsal, a long anal spine; a deeply FORKED tail with a LONGER UPPER LOBE.
def longspine_squirrelfish(f):
    W, H = 42, 26
    cr = Creature(W, H)
    outline(cr, 9, 37, top=[(0, 11.8), (0.14, 10.8), (0.4, 9), (0.62, 8.6), (0.82, 9), (0.95, 10.6), (1, 12)],
            bot=[(0, 14), (0.14, 15.2), (0.4, 16.8), (0.64, 17), (0.84, 16.4), (0.95, 15), (1, 13.2)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 30, 40) if v > 0.8 else (50, 52, 32))
    for v in (0.3, 0.5, 0.68): V.mark(line_at(cr, 0.04, 0.8, v), fixed=C(80, 14, 40))                 # silver-white stripes
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(56, 40, 34))
    b = BEND[f]
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b, fork=0.65),
            fp.spiny(cr, 0.36, 0.74, 4.5, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.14, 0.34, 5, 'falcate', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.3, 5, 'falcate', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=C(50, 50, 32), tip=C(58, 44, 34)), dict(col=C(48, 50, 32), tip=C(90, 4, 60), tip_from=0.8),
       dict(col=C(50, 48, 32), tip=C(58, 44, 34)), dict(col=C(50, 48, 32), tip=C(58, 44, 34)))
    im = cr.render(paired(cr, fins, f))
    x0 = cr.x0 - 8; y0 = cr.prof[cr.x0][0] - 4 + (1 if f == 3 else (-1 if f == 1 else 0))           # longer upper lobe
    paint(im, [(x0, y0), (x0 - 1, y0 - 1), (x0 + 1, y0)], C(50, 48, 32), 230)
    return im


# ------------------------------------------------------------------------------------------------ swallowtail seaperch 40x26
# photos (Anthias anthias; Mediterranean cave walls): a slim ANTHIAS, L/D ~3; PINK-RED with YELLOW STRIPES across the head and cheek;
# a high dorsal (the 3rd spine longest), a deeply LUNATE tail with LONG FILAMENT lobes, LONG YELLOW pelvics.
def swallowtail_seaperch(f):
    W, H = 40, 26
    cr = Creature(W, H)
    outline(cr, 10, 36, top=[(0, 11.6), (0.14, 10.6), (0.4, 9), (0.64, 8.4), (0.84, 8.8), (0.95, 10.2), (1, 11.6)],
            bot=[(0, 13.8), (0.14, 15), (0.4, 16.8), (0.64, 17), (0.86, 16.2), (0.96, 14.8), (1, 13)])
    narrow_mouth(cr, 3, drop=-0.3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 34, 20) if v > 0.76 else (58, 44, 15))
    for k, v in enumerate((0.44, 0.64)):                                                             # yellow head stripes
        V.mark([(x, ypos(cr, x, v + 0.05 * (at(cr, 0.92) - x))) for x in range(at(cr, 0.78), at(cr, 0.92))], fixed=C(80, 60, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(60, 40, 20))
    b = BEND[f]
    fins = [fp.tail(cr, 7, 7, 'forked', bend=b, fork=0.75),
            fp.spiny(cr, 0.46, 0.72, 5, every=2, valley=0.6, lean=0.3, kind='falcate'),
            fp.edge(cr, 0.16, 0.44, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.18, 0.36, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.66, 7, width=2, angle=34, flut=FL[f])]
    fx(fins, *[dict(col=C(56, 42, 15), tip=C(62, 38, 15))] * 4, dict(col=C(80, 56, 90), tip=C(84, 50, 90), rays='none'))
    im = cr.render(paired(cr, fins, f))
    tx = cr.x0 - 7; tt, tb = cr.prof[cr.x0]                                                            # long tail filaments
    paint(im, [(tx - k, tt - 4 - k // 2) for k in range(3)] + [(tx - k, tb + 3 + k // 2) for k in range(3)], C(60, 40, 15), 220)
    return im


# ------------------------------------------------------------------------------------------------ painted comber 40x22
# photos (Serranus scriba; Mediterranean rocky caves): an elongate little SEA BASS, L/D ~3.6, a pointed head; olive-brown with 5-7
# DARK VERTICAL BARS, a BLUE PATCH on the belly, WAVY red and blue LINES on the head ("scribbled"); a long continuous dorsal, a
# truncate tail; yellowish fins.
def painted_comber(f):
    W, H = 40, 22
    cr = Creature(W, H)
    outline(cr, 7, 36, top=[(0, 10), (0.14, 9.2), (0.4, 7.6), (0.66, 7.2), (0.86, 7.6), (0.96, 8.8), (1, 10)],
            bot=[(0, 12.4), (0.14, 13.4), (0.4, 15), (0.66, 15.2), (0.86, 14.6), (0.96, 13.2), (1, 11.6)])
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 20, 85) if v > 0.8 else (52, 26, 75))
    for u in (0.1, 0.22, 0.34, 0.46, 0.58, 0.7): V.mark(vbar(cr, u, 0.0, 0.76, w=2), dk=-4)           # dark bars
    xb = at(cr, 0.5); V.mark([(x, y) for x in range(xb, xb + 4) for y in (ypos(cr, x, 0.7), ypos(cr, x, 0.8))], fixed=C(48, 30, 250))
    for k, v in enumerate((0.3, 0.5, 0.68)):                                                         # scribbled head lines
        V.mark([(x, ypos(cr, x, v) + ((x + k) % 2)) for x in range(at(cr, 0.8), cr.x1 - 1)], fixed=(C(50, 46, 30) if k % 2 else C(56, 30, 240)))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(56, 30, 70))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'truncate', bend=b * 0.7),
            fp.spiny(cr, 0.4, 0.74, 3.5, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.14, 0.4, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.32, 3.5, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(66, 34, 85), tip=C(72, 30, 85), spots=(C(46, 30, 40), 2, 2, 1))] * 4)
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ pearlfish 40x16
# Khoi 26 Nov: the eel-like translucent pearlfish - keep the EARLIER silhouette and colour scheme, change only the style: restyle.py re-renders the old sheet
# (src/uc_pearlfish_src.png, one old frame per frame) with volume.py base / shading / outline, the old markings kept, v3 fin rays.
def pearlfish(f):
    from restyle import restyle
    cr, fins = restyle(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'uc_pearlfish_src.png'), f, 40, 16,
                       base_q=0.75, belly=(-2, -1), mark_dl=12.0)
    im = cr.render(fins)
    return im


# ------------------------------------------------------------------------------------------------ blue devilfish 34x28
# Khoi 26 Nov: the blue devil (dark navy, electric-blue spots, big rounded fins) - keep the EARLIER silhouette and colour scheme, change only the style: restyle.py re-renders the old sheet
# (src/uc_blue_devilfish_src.png, one old frame per frame) with volume.py base / shading / outline, the old markings kept, v3 fin rays.
def blue_devilfish(f):
    from restyle import restyle
    cr, fins = restyle(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'uc_blue_devilfish_src.png'), f, 34, 28)
    im = cr.render(fins)
    return im


SPECIES = {
    'uc_glasseye_swim_38x26_4f.png': (glasseye, 38, 26, 1),
    'uc_red_bigeye_swim_40x24_4f.png': (red_bigeye, 40, 24, 1),
    'uc_blackbar_soldierfish_swim_38x26_4f.png': (blackbar_soldierfish, 38, 26, 1),
    'uc_longspine_squirrelfish_swim_42x26_4f.png': (longspine_squirrelfish, 42, 26, 1),
    'uc_swallowtail_seaperch_swim_40x26_4f.png': (swallowtail_seaperch, 40, 26, 1),
    'uc_painted_comber_swim_40x22_4f.png': (painted_comber, 40, 22, 1),
    'uc_pearlfish_swim_40x16_4f.png': (pearlfish, 40, 16, 1),
    'uc_blue_devilfish_swim_34x28_4f.png': (blue_devilfish, 34, 28, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
