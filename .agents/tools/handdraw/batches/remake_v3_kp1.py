"""Remake v3, koi pond (kp) batch 1: koi (Cyprinus carpio, nishikigoi) - kohaku, taisho sanke, showa, yamabuki ogon, asagi and a
butterfly koi.  The five standard varieties share one koi body (Khoi ok 28 Nov 2026: varieties of one species, only the colour
differs); the body traced from mag_06 / koh_06 (straight.py), the back colour over the head (hd), the patches irregular blobs that
end in a broken rounded edge.  The butterfly koi has its own build: a shorter body and long flowing fins.  No mouths (rule G);
short barbels.  Photos: Wikimedia Commons / iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_kp1, refs_kp4/mag.
usage: python remake_v3_kp1.py  -> sheets in hd_paths.OUT"""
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
from rr_common import hd
from mr_common import scale_arcs
from kp_common import blob, veil, fin_fx
import flowfin as ff
from roundbody import round_body
from finkit import pectoral_over

KOI_TOP = [(0, 9.8), (0.15, 8), (0.36, 5.6), (0.55, 4.8), (0.74, 5.4), (0.86, 6.8), (0.94, 8.8), (1, 11.2)]
KOI_BOT = [(0, 14), (0.15, 16.2), (0.36, 18), (0.55, 18.2), (0.74, 17), (0.86, 15.6), (0.94, 14), (1, 12.4)]


def koi(f, paint, fin, fin_tip, base_fin=None):
    """56x24: the shared koi body; paint(cr, V) colours it"""
    W, H = 56, 24
    cr = Creature(W, H)
    outline(cr, 8, 51, top=KOI_TOP, bot=KOI_BOT)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    paint(cr, V)
    V.apply(); finish(cr)
    eye_at(cr, 0.91, 0.42, C(70, 10, 80))
    t, bb = cr.prof[cr.x1 - 1]
    barbel(cr, (cr.x1 - 1, bb), [(1, 1), (1, 2)], C(80, 10, 70), sway=FL[f] * 0.4)
    b = BEND[f]
    fins = [fp.tail(cr, 9, 7, 'forked', bend=b, fork=0.4), fp.edge(cr, 0.3, 0.66, 4, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.22, 3.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.8, 5, width=2, angle=50, flut=FL[f])]
    bc = base_fin or fin
    fx(fins, dict(col=fin, tip=fin_tip, alpha=(214, 190)), dict(col=bc, tip=fin_tip, alpha=(214, 190)),
       dict(col=fin, tip=fin_tip, alpha=(214, 190)), dict(col=bc, tip=fin_tip, alpha=(214, 190)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


WHITE, RED, BLACK = (92, 3, 90), (52, 62, 38), (16, 4, 260)


# kohaku - koh_00 / _01 / _02: snow white with big RED patches over the back, one on the head; the red never reaches the belly.
def kohaku(f):
    def paint(cr, V):
        V.fill(lambda x, y, u, v: WHITE if v < 0.8 else (88, 3, 90))
        for k, (uc, vc, ru, rv) in enumerate(((0.86, 0.2, 0.1, 0.32), (0.58, 0.28, 0.14, 0.42), (0.3, 0.3, 0.12, 0.4))):
            V.mark(blob(cr, uc, vc, ru, rv, 11 + k), fixed=C(*RED))
    return koi(f, paint, C(90, 4, 90), C(86, 4, 90))


# taisho sanke - san_00 / _01 / _06: kohaku with small BLACK (sumi) spots on the back - none on the head.
def sanke(f):
    def paint(cr, V):
        V.fill(lambda x, y, u, v: WHITE if v < 0.8 else (88, 3, 90))
        for k, (uc, vc, ru, rv) in enumerate(((0.86, 0.18, 0.08, 0.3), (0.6, 0.3, 0.13, 0.4), (0.34, 0.26, 0.1, 0.36))):
            V.mark(blob(cr, uc, vc, ru, rv, 21 + k), fixed=C(*RED))
        for k, (uc, vc) in enumerate(((0.68, 0.34), (0.46, 0.2), (0.22, 0.4), (0.4, 0.56))):
            V.mark(blob(cr, uc, vc, 0.04, 0.16, 31 + k, 0.3), fixed=C(*BLACK))
    return koi(f, paint, C(90, 4, 90), C(86, 4, 90))


# showa - sho_03 / _07 / _01: a BLACK koi with red and white patches; the black wraps over the head and down to the belly, the
# pectoral fins black at the base.
def showa(f):
    def paint(cr, V):
        V.fill(lambda x, y, u, v: BLACK)
        for k, (uc, vc, ru, rv) in enumerate(((0.84, 0.3, 0.1, 0.34), (0.5, 0.26, 0.12, 0.34), (0.2, 0.3, 0.09, 0.3))):
            V.mark(blob(cr, uc, vc, ru, rv, 41 + k), fixed=C(*RED))
        for k, (uc, vc, ru, rv) in enumerate(((0.66, 0.72, 0.12, 0.3), (0.32, 0.7, 0.1, 0.32), (0.92, 0.66, 0.06, 0.3))):
            V.mark(blob(cr, uc, vc, ru, rv, 51 + k), fixed=C(*WHITE))
    return koi(f, paint, C(84, 4, 90), C(80, 4, 90), base_fin=C(20, 4, 260))


# yamabuki ogon - ogo_01 / ogo2_00: a single metallic GOLD-yellow, a fine net of shining scale rims, the back a deeper gold.
def ogon(f):
    def paint(cr, V):
        V.fill(lambda x, y, u, v: (72, 56, 80) if v < 0.22 + hd(u, 0.3) else ((86, 40, 88) if v > 0.8 else (80, 50, 85)))
        V.mark(scale_arcs(cr, 0.04, 0.82, 0.1, 0.86), fixed=C(86, 44, 88))
    return koi(f, paint, C(84, 40, 88), C(88, 34, 90))


# asagi - asa_00 / _01 / _03: a BLUE-GREY back with a pale net of scale rims, the cheeks and the lower flank RED-ORANGE - the red rises
# toward the tail and runs along the belly to the head, no straight edge.
def asagi(f):
    def paint(cr, V):
        def red(x, y, u, v): return v > 0.6 + 0.16 * max(0.0, u - 0.4) / 0.6 - (0.06 if (x + y) % 2 else 0.0)
        V.fill(lambda x, y, u, v: (66, 44, 45) if (red(x, y, u, v) or (u > 0.84 and v > 0.5)) else (54, 16, 255))
        V.mark([p for p in scale_arcs(cr, 0.04, 0.82, 0.06, 0.6)], fixed=C(76, 8, 250))
    return koi(f, paint, C(78, 22, 50), C(84, 14, 60))


# butterfly koi 64x28 - but_00 / _01 / _06 / _07: a SHORT koi body and long FLOWING fins (flowfin ribbons, Khoi 28 Nov: the straight
# triangles could not do it): a twin tail of two long lobes that hang and wave, a dorsal running back into a trailing pennant, long
# pectorals hanging under the body, long pelvics; yellow-gold (kigoi) body with a white head (but_00); the fins white, translucent at
# the tips, a pale rim, fine rays.
def butterfly_koi(f):
    W, H = 64, 28
    cr = Creature(W, H)
    round_body(cr, 22, 58, 12.5, 'carp', depth=1.05)                    # roundbody: quad superellipse fitted to photo traces
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        nz = (0, 1, -1, 1, 2, 0, -1)[y % 7] / max(1.0, cr.x1 - cr.x0)                          # a ragged edge: no straight vertical run
        if u > 0.76 + 0.3 * (v - 0.45) ** 2 + 0.1 * (v - 0.5) + nz - 0.03 * ((x + y) % 2): return (92, 6, 90)   # the white head
        return (72, 58, 80) if v < 0.26 else ((84, 34, 85) if v > 0.8 else (80, 52, 82))
    V.fill(col)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.42, C(70, 10, 80))
    t, bb = cr.prof[cr.x1 - 1]
    barbel(cr, (cr.x1 - 1, bb), [(1, 1), (1, 2)], C(84, 8, 80), sway=FL[f] * 0.4)
    fins = [ff.veil_tail(cr, f, 21, 6.5, lobes=2, droop=2.0, width=3.8, frill=0.12, tip='point'),
            ff.sail(cr, f, 0.3, 0.64, 6, trail=12, droop=2.5, frill=0.1),
            ff.sail(cr, f, 0.08, 0.2, 4, trail=6, up=False, droop=-1.5),
            ff.paddle(cr, f, 0.5, 0.95, 8, 2.2, angle=34, droop=0.6),
            ff.paddle(cr, f, 0.8, 0.66, 13, 3.6, angle=20, droop=1.0, frill=0.12)]
    fin_fx(fins, C(92, 6, 90), C(88, 12, 85), rim=C(96, 4, 90), alpha=(218, 130))
    return cr.render(fins)


SPECIES = {
    'kp_kohaku_swim_56x24_4f.png': (kohaku, 56, 24, 1),
    'kp_taisho_sanke_swim_56x24_4f.png': (sanke, 56, 24, 1),
    'kp_showa_swim_56x24_4f.png': (showa, 56, 24, 1),
    'kp_yamabuki_ogon_swim_56x24_4f.png': (ogon, 56, 24, 1),
    'kp_asagi_swim_56x24_4f.png': (asagi, 56, 24, 1),
    'kp_butterfly_koi_swim_64x28_4f.png': (butterfly_koi, 64, 28, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
