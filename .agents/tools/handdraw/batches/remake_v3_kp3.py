"""Remake v3, koi pond (kp) batch 3: Japanese natives - Japanese catfish (namazu, Silurus asotus), dojo loach (Misgurnus
anguillicaudatus), Japanese dace (ugui, Pseudaspius hakonensis, breeding colours), dark chub (kawamutsu, Nipponocypris temminckii -
in place of the oikawa, already in the game as hs Zacco platypus), tamoroko (Gnathopogon elongatus), Japanese bitterling (Tanakia
lanceolata).  Bodies traced on a 1 px grid from photos (straight.py), back colour over the head (hd), patterns down to the belly
where the photos show them.  No mouths (rule G).  Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_kp3.
usage: python remake_v3_kp3.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_rr2 import cyp_fins
from rr_common import hd
from mr_common import scale_arcs, barbels


def mottle(cr, V, p, col, v1=0.92, seed=1):
    rnd = random.Random(seed); pts = []
    for x in range(cr.x0, cr.x1 - 1):
        t, b = cr.prof[x]
        for y in range(t, b + 1):
            if (y - t) / max(1, b - t) <= v1 and rnd.random() < p and ((x // 2 + y) % 2 == 0): pts += [(x, y), (x + 1, y)]
    V.mark(pts, fixed=col)


# Japanese catfish 60x14 - nam_07 straightened, nam_00 / _08: long, L/D ~13, a broad FLAT head, the body compressed toward the tail; a
# TINY dorsal, a LONG anal fin joining the small rounded tail; olive-grey-brown MOTTLED darker all over, a paler belly; one long pair
# of barbels from the upper jaw, a short pair under the chin.
def namazu(f):
    W, H = 60, 14
    cr = Creature(W, H)
    outline(cr, 6, 56, top=[(0, 6.2), (0.28, 5.5), (0.58, 5.0), (0.84, 5.0), (0.95, 5.4), (1, 6.6)],
            bot=[(0, 7.8), (0.28, 9.2), (0.58, 10.0), (0.84, 9.6), (0.95, 8.8), (1, 7.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (42, 12, 85) if v < 0.7 else (62, 10, 80))
    mottle(cr, V, 0.22, C(28, 10, 80), 0.9, 81)
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.3, C(60, 10, 80))
    barbels(cr, f, [((1, 'top'), [(1, -1), (-3, 1), (-7, 3)]), ((2, 'bot'), [(0, 2)])], C(56, 10, 80))
    b = BEND[f]; m = C(40, 12, 85)
    fins = [fp.tail(cr, 5, 3, 'rounded', bend=b * 0.6), fp.edge(cr, 0.64, 0.68, 2, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.02, 0.62, 2, 'low', up=False, lean=0.3, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(48, 12, 85), alpha=(222, 204))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


# dojo loach 46x10 - doj_10 / _11 / _09: an EEL-like tube, L/D ~10, a small head with 5 pairs of short BARBELS; olive-brown speckled
# with small dark spots over the whole body (sparser on the pale belly), a dark spot at the top of the tail base; a rounded tail.
def dojo(f):
    W, H = 46, 10
    cr = Creature(W, H)
    outline(cr, 5, 42, top=[(0, 4.2), (0.2, 3.6), (0.5, 3.2), (0.85, 3.2), (0.95, 3.6), (1, 4.4)],
            bot=[(0, 6.0), (0.2, 6.8), (0.5, 7.2), (0.85, 7.0), (0.95, 6.6), (1, 5.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (54, 20, 80) if v < 0.7 else (72, 14, 80))
    V.mark(dots(cr, 0.02, 0.92, 0.0, 0.95, 3, 2, jit=1, seed=91), fixed=C(32, 12, 70))
    x = at(cr, 0.03); V.mark([(x, cr.prof[x][0]), (x + 1, cr.prof[x + 1][0])], fixed=C(20, 8, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.95, 0.36, C(62, 16, 80))
    barbels(cr, f, [((0, 'bot'), [(1, 1), (1, 2)]), ((1, 'bot'), [(0, 2)])], C(60, 16, 80))
    b = BEND[f]; m = C(54, 18, 80)
    fins = [fp.tail(cr, 4, 2.5, 'rounded', bend=b * 0.5), fp.edge(cr, 0.4, 0.52, 2, 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.16, 0.26, 1.6, 'rounded', up=False, lean=0.4, flut=-FL[f] * 0.5)]
    fx(fins, *[dict(col=m, tip=C(62, 16, 80), spots=(C(32, 12, 70), 2, 2, 1), alpha=(222, 204))] * 3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.42))


# Japanese dace (breeding) 48x14 - ugu_00 / _04: SLIM, L/D ~6.5; dark olive back, a BLACK band along the upper flank, a bright RED
# stripe along the lower flank from behind the head to the tail - both thin out at their ends, no square cut; silver-white belly;
# red-orange pelvic and anal fins.
def ugui(f):
    W, H = 48, 14
    cr = Creature(W, H)
    outline(cr, 6, 44, top=[(0, 5.5), (0.24, 4.0), (0.5, 3.4), (0.76, 3.6), (0.92, 5.0), (1, 6.4)],
            bot=[(0, 8.5), (0.24, 9.6), (0.5, 10.2), (0.76, 9.6), (0.92, 8.4), (1, 7.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        w = min(1.0, min(u, 0.9 - u) / 0.12) if 0 < u < 0.9 else 0.0                     # stripe width tapers at both ends
        if abs(v - 0.62) < 0.11 * w + 0.01: return (54, 62, 38)
        if abs(v - 0.4) < 0.08 * w: return (22, 8, 120)
        return (40, 16, 110) if v < 0.3 + hd(u, 0.3) else (86, 4, 90)
    V.fill(col)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(70, 10, 100))
    g, rd = C(50, 12, 110), C(56, 50, 40)
    fins = cyp_fins(cr, f, (6, 4.5, 0.55), (0.44, 0.56, 4), (0.12, 0.24, 3), (0.86, 3.5), ((g, C(44, 12, 110)), (g, C(46, 12, 110)), (rd, rd), (rd, rd)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# dark chub (kawamutsu) 48x16 - kaw_07 straightened: slim, L/D ~5, a big eye; olive-brown back, a broad BLUE-BLACK lateral band from the
# eye to the tail base, silver-gold flank and white belly below it; yellow-orange pectorals and pelvics, a tall dorsal, a long anal.
def kawamutsu(f):
    W, H = 48, 16
    cr = Creature(W, H)
    outline(cr, 6, 44, top=[(0, 6.5), (0.24, 5.0), (0.5, 4.0), (0.71, 4.4), (0.89, 6.0), (1, 7.6)],
            bot=[(0, 9.5), (0.24, 11.0), (0.5, 12.0), (0.71, 11.6), (0.89, 10.0), (1, 8.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        w = min(1.0, u / 0.08) if u < 0.88 else 0.6
        if 0.42 - 0.1 * w < v < 0.42 + 0.12 * w: return (26, 12, 260)
        return (44, 16, 90) if v < 0.28 + hd(u, 0.3) else ((88, 4, 90) if v > 0.78 else (76, 14, 85))
    V.fill(col)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.42, C(72, 14, 85))
    g, y_ = C(56, 12, 90), C(76, 40, 80)
    fins = cyp_fins(cr, f, (7, 5, 0.55), (0.46, 0.58, 5), (0.1, 0.28, 3.5), (0.84, 4), ((g, C(62, 10, 90)), (g, C(62, 10, 90)), (y_, y_), (y_, y_)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# tamoroko 40x12 - tam_00 straightened, tam_09: SLIM and small, L/D ~5.6, a short pointed head; yellow-olive back speckled darker,
# a thin dark lateral stripe, silver belly; small clear fins with a yellow tinge.
def tamoroko(f):
    W, H = 40, 12
    cr = Creature(W, H)
    outline(cr, 5, 36, top=[(0, 4.8), (0.28, 3.6), (0.55, 3.2), (0.8, 3.4), (0.94, 4.4), (1, 5.6)],
            bot=[(0, 7.2), (0.28, 8.4), (0.55, 8.8), (0.8, 8.4), (0.94, 7.4), (1, 6.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (60, 22, 90) if v < 0.4 + hd(u, 0.2) else (84, 6, 90))
    V.mark(dots(cr, 0.06, 0.86, 0.0, 0.4, 2, 2, jit=1, seed=93), fixed=C(40, 14, 85))
    V.mark([(x, ypos(cr, x, 0.48)) for x in range(at(cr, 0.04), at(cr, 0.86))], fixed=C(34, 10, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(72, 14, 85))
    p = C(72, 22, 85)
    fins = cyp_fins(cr, f, (5, 3.5, 0.5), (0.46, 0.58, 3.5), (0.14, 0.24, 2.5), (0.84, 3), ((p, C(68, 16, 85)),) * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# Japanese bitterling 40x18 - tan_09 straightened, tan_08: compressed, L/D ~3.3, a small head; silver with dark-edged scales over the
# body (fainter low down), a dark streak along the rear of the lateral line that thins forward, a dark spot on the shoulder; the dorsal
# yellowish with a dark edge, the anal orange edged black (male).
def tanakia(f):
    W, H = 40, 18
    cr = Creature(W, H)
    outline(cr, 6, 36, top=[(0, 7.0), (0.3, 4.5), (0.53, 3.5), (0.8, 4.0), (0.93, 6.0), (1, 8.2)],
            bot=[(0, 11.0), (0.3, 13.5), (0.53, 14.0), (0.8, 12.5), (0.93, 11.0), (1, 9.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (64, 12, 95) if v < 0.2 + hd(u, 0.3) else ((90, 3, 90) if v > 0.82 else (82, 5, 240)))
    pts = scale_arcs(cr, 0.04, 0.8, 0.08, 0.84)
    V.mark([p for p in pts if (p[1] - cr.prof[p[0]][0]) / max(1, cr.prof[p[0]][1] - cr.prof[p[0]][0]) < 0.56], fixed=C(64, 8, 240))
    V.mark([p for p in pts if (p[1] - cr.prof[p[0]][0]) / max(1, cr.prof[p[0]][1] - cr.prof[p[0]][0]) >= 0.56], fixed=C(76, 5, 240))
    for x in range(at(cr, 0.04), at(cr, 0.5)):
        u = (x - cr.x0) / (cr.x1 - cr.x0)
        if u < 0.36 or x % 2: V.mark([(x, ypos(cr, x, 0.5))], fixed=C(30, 10, 260))
    x = at(cr, 0.78); V.mark([(x, ypos(cr, x, 0.32)), (x + 1, ypos(cr, x + 1, 0.32)), (x, ypos(cr, x, 0.4))], fixed=C(34, 16, 220))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(72, 10, 240))
    y_, o, k = C(74, 30, 90), C(62, 50, 55), C(26, 8, 260)
    fins = cyp_fins(cr, f, (6, 5, 0.45), (0.3, 0.56, 5), (0.12, 0.36, 4), (0.82, 4), ((y_, C(76, 22, 90)), (y_, k), (o, k), (C(80, 10, 90), C(80, 10, 90))))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


SPECIES = {
    'kp_japanese_catfish_swim_60x14_4f.png': (namazu, 60, 14, 1),
    'kp_dojo_loach_swim_46x10_4f.png': (dojo, 46, 10, 1),
    'kp_japanese_dace_swim_48x14_4f.png': (ugui, 48, 14, 1),
    'kp_dark_chub_swim_48x16_4f.png': (kawamutsu, 48, 16, 1),
    'kp_tamoroko_swim_40x12_4f.png': (tamoroko, 40, 12, 1),
    'kp_japanese_bitterling_swim_40x18_4f.png': (tanakia, 40, 18, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
