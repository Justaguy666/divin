"""Remake v3, koi pond (kp) batch 4: masu salmon (yamame, Oncorhynchus masou, river form), white-spotted char (iwana, Salvelinus
leucomaenis - in place of the ayu, already in the game as ac koayu), Rhinogobius goby (yoshinobori), orange medaka (himedaka,
Oryzias latipes), wild black carp (magoi, Cyprinus carpio), black moor goldfish.  Traced on a 1 px grid from photos (straight.py),
back colour over the head, patterns from the photos down to the belly.  No mouths (rule G).
Photos: iNaturalist / Wikimedia Commons (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_kp4.
usage: python remake_v3_kp4.py  -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from finkit import adipose
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_rr2 import cyp_fins
from remake_v3_rr1 import salmo_fins
from rr_common import hd
from mr_common import scale_arcs
from kp_common import veil, carp_scales, fin_fx, body_v, smooth
import flowfin as ff
from roundbody import round_body


# yamame 50x18 - yam_06 straightened, yam_04 / _05: a trout, L/D ~4.6; olive-green back with small black dots, a greenish-gold flank
# with a row of 9 dark grey oval PARR MARKS along the middle, a white belly; olive fins, an adipose.
def yamame(f):
    W, H = 50, 18
    cr = Creature(W, H)
    outline(cr, 7, 46, top=[(0, 7), (0.2, 5), (0.46, 4), (0.72, 4.5), (0.9, 6), (1, 8)],
            bot=[(0, 11), (0.2, 13), (0.46, 13.5), (0.72, 13), (0.9, 11.5), (1, 9.5)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (48, 22, 115) if v < 0.24 + hd(u, 0.3) else ((88, 4, 90) if v > 0.8 else (70, 24, 100)))
    for k in range(9):
        x = at(cr, 0.06 + 0.095 * k)
        V.mark([(x + dx, y) for dx in range(2) for y in range(ypos(cr, x, 0.36), ypos(cr, x, 0.72) + 1)], fixed=C(44, 10, 130))
    V.mark(dots(cr, 0.06, 0.86, 0.04, 0.34, 3, 2, jit=1, seed=101), fixed=C(20, 8, 120))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(66, 20, 100))
    fins = salmo_fins(cr, f, (6, 5.5), (0.46, 0.6, 4.5), (0.12, 0.26, 3.5), (0.84, 4), C(56, 18, 105), C(62, 18, 100))
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(52, 18, 105), h=1))
    return cr.render(paired(cr, fins, f))


# white-spotted char 52x18 - iwa_00 straightened, iwa_01 / _06: L/D ~4.6; dark olive-grey back and flank covered with PALE cream SPOTS -
# small on the back, bigger low down to the belly; a cream-orange belly; the lower fins with a WHITE leading edge.
def iwana(f):
    W, H = 52, 18
    cr = Creature(W, H)
    outline(cr, 7, 48, top=[(0, 7.5), (0.2, 5.5), (0.44, 4.6), (0.68, 4.8), (0.88, 6), (1, 8.5)],
            bot=[(0, 10.5), (0.2, 12.6), (0.44, 13.4), (0.68, 13.2), (0.88, 12), (1, 10)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (38, 10, 120) if v < 0.3 + hd(u, 0.3) else ((74, 26, 70) if v > 0.82 else (52, 10, 105)))
    V.mark(dots(cr, 0.06, 0.88, 0.04, 0.4, 3, 2, jit=1, seed=111), fixed=C(76, 10, 90))
    V.mark(dots(cr, 0.06, 0.86, 0.44, 0.8, 4, 3, shape=((0, 0), (1, 0), (0, 1), (1, 1)), jit=1, seed=112), fixed=C(82, 12, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.36, C(64, 12, 110))
    fins = salmo_fins(cr, f, (6, 5.5), (0.46, 0.6, 4.5), (0.12, 0.26, 3.5), (0.84, 4), C(46, 10, 110), C(52, 10, 110))
    for fn in fins[2:]: fn['fx']['tip'] = C(90, 6, 90); fn['fx']['tip_from'] = 0.0
    fins.append(adipose(cr, at(cr, 0.12), at(cr, 0.18), C(46, 10, 110), h=1))
    return cr.render(paired(cr, fins, f))


# Rhinogobius goby 40x12 - yos_05 straightened, yos_04: a GOBY, L/D ~7, a rounded head with a high eye, TWO dorsals (the first tall and
# spiny), a ROUNDED tail with a dark BAR at its base; brown with a row of dark blotches along the middle and mottling down the flank.
def yoshinobori(f):
    W, H = 40, 12
    cr = Creature(W, H)
    outline(cr, 6, 36, top=[(0, 5.2), (0.3, 4.4), (0.63, 3.8), (0.87, 3.6), (1, 4.6)],
            bot=[(0, 7.0), (0.3, 7.8), (0.63, 8.2), (0.87, 8.2), (1, 7.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 16, 70) if v < 0.6 + hd(u, 0.2) else (66, 12, 75))
    for k in range(7):
        x = at(cr, 0.06 + 0.12 * k); V.mark([(x + dx, ypos(cr, x, 0.52) + dy) for dx in range(2) for dy in range(2)], fixed=C(24, 10, 60))
    V.mark(dots(cr, 0.06, 0.86, 0.0, 0.9, 3, 2, jit=1, seed=121), fixed=C(32, 12, 65))
    x = cr.x0; V.mark([(x, y) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], fixed=C(18, 8, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.2, C(60, 14, 70))
    b = BEND[f]; m = C(56, 14, 70)
    fins = [fp.tail(cr, 5, 3.5, 'rounded', bend=b * 0.6), fp.spiny(cr, 0.6, 0.72, 4, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.28, 0.52, 3, 'rounded', lean=0.5, flut=FL[f] * 0.5), fp.edge(cr, 0.26, 0.48, 2.5, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(64, 14, 70), spots=(C(30, 12, 65), 2, 2, 1), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# orange medaka 30x10 - hime2_00 / _01: small, a FLAT back, a big eye high on a broad head, the dorsal set far back over the long anal,
# a truncate tail; ORANGE-YELLOW all over, a paler belly, translucent yellow fins.
def himedaka(f):
    W, H = 30, 10
    cr = Creature(W, H)
    outline(cr, 5, 27, top=[(0, 4.2), (0.27, 3.4), (0.6, 3.0), (0.87, 3.0), (1, 3.8)],
            bot=[(0, 5.8), (0.27, 6.6), (0.6, 7.2), (0.87, 6.8), (1, 5.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (74, 50, 78) if v < 0.66 else (84, 32, 82))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(80, 30, 80))
    b = BEND[f]; m = C(80, 34, 80)
    fins = [fp.tail(cr, 4, 3, 'truncate', bend=b * 0.6), fp.edge(cr, 0.14, 0.26, 2, 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.48, 2, 'low', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(84, 24, 80), alpha=(214, 190))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# wild carp (magoi) 60x24 - mag_06 straightened, mag_01 / _07: L/D ~3.1, the back rising behind a long head; bronze-olive back, a
# GOLDEN flank and pale gold belly, every scale big and clear - its rear rim a dark arc, a lit middle (kp_common.carp_scales, marked
# with dk so the shading stays); the dorsal LONG with a tall stiff front and a low rear; a big forked tail with the lower lobe and
# the anal / pelvic fins tinged orange-red; short barbels.
def magoi(f):
    W, H = 60, 24
    cr = Creature(W, H)
    round_body(cr, 8, 55, 13.0, 'carp_traced', depth=0.9)                    # roundbody: quad superellipse fitted to photo traces
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 28, 90) if v < 0.22 + hd(u, 0.4) else ((76, 34, 85) if v > 0.8 else (62, 36, 85)))
    r, l = carp_scales(cr, 0.03, 0.75, 0.06, 0.92, cw=5, rh=4)                 # scales stop at the gill cover: the head is smooth
    V.mark(r, dk=-2); V.mark(l, dk=1)
    gill, lip = [], []                                                         # the gill cover's rear edge, bowed back at mid-height
    for y in range(min(t for t, _ in cr.prof.values()), max(b for _, b in cr.prof.values()) + 1):
        xs = [x for x, (t, b) in cr.prof.items() if t + 1 < y < b - 1 and x > at(cr, 0.6)]
        if not xs: continue
        vv = [(x, V.uv(x, y)) for x in xs]
        cand = [(abs(uv[0] - (0.82 - 0.07 * (1 - ((uv[1] - 0.5) / 0.45) ** 2))), x) for x, uv in vv if 0.12 < uv[1] < 0.9]
        if cand:
            x = min(cand)[1]; gill.append((x, y)); lip.append((x + 1, y))
    V.mark(gill, dk=-2); V.mark(lip, dk=1)
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.42, C(66, 36, 80))
    t, bb = cr.prof[cr.x1 - 1]
    barbel(cr, (cr.x1 - 1, bb), [(1, 1), (1, 2)], C(60, 24, 80), sway=FL[f] * 0.4)
    b = BEND[f]; d, o = C(44, 22, 80), C(52, 40, 50)
    fins = [fp.tail(cr, 10, 8, 'forked', bend=b, fork=0.45), ff.sail(cr, f, 0.28, 0.64, 6, trail=0, peak=0.08),
            fp.edge(cr, 0.12, 0.22, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f] * 0.5), fp.blade(cr, 0.5, 5, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=d, tip=o, tip_from=0.5, alpha=(222, 200)), dict(col=d, tip=C(40, 20, 80), alpha=(222, 204)),
       dict(col=o, tip=o, alpha=(222, 204)), dict(col=o, tip=o, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# black moor 46x32 - moor_00 / _01 / _03 straightened: an egg body, L/D ~1.9; velvet BLACK, the lower flank and belly showing BRONZE
# scale rims (moor_00); bulging TELESCOPE eyes with an orange-bronze ring; a TALL dorsal sweeping back, a long smoky twin VEIL tail with
# trailing lobes, long pelvics and anal fins - smoky black fins, a dark bronze rim, translucent at the tips.
def black_moor(f):
    W, H = 46, 32
    cr = Creature(W, H)
    body_v(cr, 18, 42, 16.1, 'black_moor', H)                    # roundbody: quad superellipse fitted to photo traces
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def moor(x, y, u, v):                     # velvet black; the lower flank glows dark bronze, the zone tapering to the belly at both ends
        e = 0.56 + 0.9 * abs(u - 0.46) ** 1.6
        if v > e + 0.14: return (26, 16, 62)
        return (21, 10, 62) if v > e and (x + y) % 2 == 0 else (16, 6, 280)
    V.fill(moor)
    r, l = carp_scales(cr, 0.08, 0.8, 0.3, 0.94)
    sheen = lambda p: (p[1] - cr.prof[p[0]][0]) / max(1, cr.prof[p[0]][1] - cr.prof[p[0]][0]) > 0.56 + 0.9 * abs((p[0] - cr.x0) / (cr.x1 - cr.x0) - 0.46) ** 1.6
    if not smooth():
        V.mark([p for p in r if sheen(p)], dk=-1); V.mark([p for p in l if sheen(p)], dk=1)
        V.mark([p for p in r if not sheen(p)], dk=1)
    V.apply(); finish(cr)
    xe = at(cr, 0.86); ye = ypos(cr, xe, 0.38); ring = C(48, 42, 55)
    for (dx, dy, c) in ((0, -1, ring), (1, -1, ring), (-1, 0, ring), (2, 0, ring), (-1, 1, ring), (2, 1, ring), (0, 2, ring), (1, 2, ring),
                        (0, 0, C(10, 4, 280)), (1, 0, C(10, 4, 280)), (0, 1, C(10, 4, 280)), (1, 1, C(84, 10, 70))):
        cr.extra.append((xe + dx, ye + dy, tuple(int(v) for v in c[:3]) + (255,)))                        # the bulging telescope eye
    fins = [ff.veil_tail(cr, f, 18, 7.5, lobes=2, droop=3.5, width=4.6, frill=0.1, tip='point'),
            ff.sail(cr, f, 0.32, 0.64, 9, trail=6, droop=2.0, peak=0.2),
            ff.sail(cr, f, 0.08, 0.22, 5, trail=4, up=False, droop=-2.0),
            ff.paddle(cr, f, 0.56, 0.95, 9, 2.0, angle=50, droop=0.4)]
    fins.append(ff.paddle(cr, f, 0.8, 0.84, 7, 1.8, angle=55, droop=0.3))
    fin_fx(fins, C(18, 6, 280), C(30, 12, 60), rim=C(34, 18, 65), alpha=(226, 150), tip_from=0.65)
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


SPECIES = {
    'kp_yamame_swim_50x18_4f.png': (yamame, 50, 18, 1),
    'kp_white_spotted_char_swim_52x18_4f.png': (iwana, 52, 18, 1),
    'kp_rhinogobius_swim_40x12_4f.png': (yoshinobori, 40, 12, 1),
    'kp_orange_medaka_swim_30x10_4f.png': (himedaka, 30, 10, 1),
    'kp_wild_carp_swim_60x24_4f.png': (magoi, 60, 24, 1),
    'kp_black_moor_swim_46x32_4f.png': (black_moor, 46, 32, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
