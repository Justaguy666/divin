"""Remake v3, koi pond (kp) batch 2: goldfish (Carassius auratus) of the garden pond - comet, shubunkin, ryukin, oranda, ranchu,
pearlscale.  Each its own build, traced from its photo on a 1 px grid (straight.py): the comet a slim body with a long deeply forked
tail; the shubunkin slimmer still, calico; the ryukin a short deep body with a steep HUMP behind a pointed head and a long veil
tail; the oranda an egg body with the bumpy HOOD (wen) on the head; the ranchu NO dorsal, a smooth arched back, a big hood and a
short tail; the pearlscale a BALL with a raised pearl on every scale.  Colours from the photos; patches are irregular blobs.
Photos: Wikimedia Commons (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_kp2.
usage: python remake_v3_kp2.py  -> sheets in hd_paths.OUT"""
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
from kp_common import blob, wen, veil, carp_scales, pearls, hood_texture, raise_top, fin_fx, ragged, body_v, smooth
import flowfin as ff
from roundbody import round_body


def gfins(cr, f, tail, dors, anal, col, tip, tail_col=None, tail_tip=None):
    """tail (len, spread, kind, fork); dors (u0, u1, h) or None; anal (u0, u1, h)"""
    fins = [veil(cr, f, tail[0], tail[1], tail_col or col, tail_tip or tip, tail[2], tail[3])]
    if dors: fins.append(fp.edge(cr, dors[0], dors[1], dors[2], 'falcate', lean=0.8, flut=FL[f]))
    fins.append(fp.edge(cr, anal[0], anal[1], anal[2], 'rounded', up=False, lean=0.7, flut=-FL[f]))
    for fn in fins[1:]: fn['fx'] = dict(col=col, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 184))
    return fins


# comet 46x24 - com_01 straightened: L/D ~2.9, the back high at mid-body, a small head; ORANGE-RED, a paler orange belly; a LONG deeply
# forked single tail (a third of the length), long pelvics, translucent orange-grey fins.
def comet(f):
    W, H = 46, 24
    cr = Creature(W, H)
    outline(cr, 12, 42, top=[(0, 10), (0.24, 8), (0.39, 7), (0.55, 6.3), (0.79, 7), (0.91, 8.6), (1, 11)],
            bot=[(0, 13.6), (0.24, 16.6), (0.39, 18), (0.55, 18), (0.7, 17.4), (0.85, 15.6), (0.94, 13.8), (1, 12.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (54, 64, 40) if v < 0.26 + hd(u, 0.3) else ((72, 50, 62) if v > 0.82 else (62, 64, 48)))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(62, 50, 50))
    fins = gfins(cr, f, (12, 7, 'forked', 0.6), (0.4, 0.64, 7), (0.12, 0.22, 3.5), C(62, 40, 50), C(70, 20, 60))
    return cr.render(paired(cr, fins, f, pelvic_u=0.54))


# shubunkin 50x24 - shu_02 / _01 / _03: comet-slim, L/D ~3.2, the tail LONG with big ROUNDED lobes (Bristol type, flowfin); CALICO: a
# pale blue-grey ground mottled darker blue, soft orange and red patches, small black specks all over down to the belly, a white
# belly; the fins blue-grey, sparsely speckled black.
def shubunkin(f):
    W, H = 50, 24
    cr = Creature(W, H)
    round_body(cr, 15, 46, 12.3, 'shubunkin')                    # roundbody: quad superellipse fitted to photo traces
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (66, 14, 245) if v < 0.74 else (88, 4, 90))
    V.mark(ragged(blob(cr, 0.5, 0.4, 0.3, 0.5, 60, 0.8)), dk=-2)                                         # darker blue mottling
    for k, (uc, vc, ru, rv) in enumerate(((0.8, 0.4, 0.1, 0.26), (0.46, 0.3, 0.11, 0.26), (0.36, 0.44, 0.09, 0.2))):
        V.mark(ragged(blob(cr, uc, vc, ru, rv, 61 + k, 0.75)), fixed=C(68, 46, 58) if k != 1 else C(56, 54, 40))
    V.mark(dots(cr, 0.04, 0.9, 0.04, 0.92, 4, 3, jit=1, seed=67), fixed=C(18, 4, 260))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(66, 20, 60))
    fins = [ff.veil_tail(cr, f, 17, 6, lobes=2, droop=0.6, width=4.0, tip='point'),
            ff.sail(cr, f, 0.38, 0.64, 6, trail=3, droop=0.5),
            ff.sail(cr, f, 0.12, 0.22, 4, trail=2, up=False),
            ff.paddle(cr, f, 0.56, 0.95, 6, 1.6, angle=40, droop=0.3)]
    fins.append(ff.paddle(cr, f, 0.8, 0.86, 5, 1.6, angle=50, droop=0.3))
    fin_fx(fins, C(74, 10, 245), C(82, 6, 240), rim=C(60, 12, 245), alpha=(214, 130), spots=(C(18, 4, 260), 7, 5, 3))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


# ryukin 46x32 - ryu_02 straightened, ryu_00 / _03: a SHORT DEEP body, L/D ~1.6, a steep HUMP behind a small POINTED head; RED with a
# white belly and a white blaze on the shoulder; a TALL dorsal that sweeps back, a long twin VEIL tail whose lobes hang and wave, long
# pelvics; the fins red fading to pale tips with a red rim.
def ryukin(f):
    W, H = 46, 32
    cr = Creature(W, H)
    body_v(cr, 18, 42, 15.9, 'ryukin', H)                    # roundbody: quad superellipse fitted to photo traces
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    def col(x, y, u, v):
        if v > 0.72 + 0.16 * max(0.0, 0.4 - u) / 0.4 - (0.05 if (x + y) % 2 else 0): return (90, 6, 60)
        return (50, 64, 38) if v < 0.2 + hd(u, 0.3) else (56, 66, 40)
    V.fill(col)
    V.mark(blob(cr, 0.64, 0.36, 0.06, 0.14, 71, 0.6), dk=2)
    if not smooth(): r, l = carp_scales(cr, 0.06, 0.74, 0.1, 0.7); V.mark(r, dk=-1); V.mark(l, dk=1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.5, C(64, 40, 45))
    fins = [ff.veil_tail(cr, f, 20, 7.5, lobes=2, droop=3.5, width=4.6, frill=0.1, tip='point'),
            ff.sail(cr, f, 0.3, 0.6, 10, trail=6, droop=2.0, peak=0.2),
            ff.sail(cr, f, 0.08, 0.2, 5, trail=4, up=False, droop=-2.0),
            ff.paddle(cr, f, 0.56, 0.95, 9, 2.0, angle=50, droop=0.4)]
    fins.append(ff.paddle(cr, f, 0.8, 0.84, 7, 1.8, angle=55, droop=0.3))
    fin_fx(fins, C(58, 56, 40), C(76, 30, 30), rim=C(52, 60, 36), alpha=(222, 130), tip_from=0.72)
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


# oranda 44x30 - ora_04 / _00 / _01: an EGG body, L/D ~2.2; a big bumpy HOOD (wen) swelling over the top of the head (part of the outline,
# raise_top) - the red cap of ora_04 on a white body; a tall dorsal, a long twin veil tail hanging, long pelvics; white fins, pale rim.
def oranda(f):
    W, H = 44, 30
    cr = Creature(W, H)
    body_v(cr, 17, 40, 15.0, 'oranda', H)                    # roundbody: quad superellipse fitted to photo traces
    raise_top(cr, 0.58, 0.93, 4.5)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    hood = lambda x, y, u, v: ((u - 0.88) / 0.25) ** 2 + ((v + 0.1) / 0.66) ** 2 < 1.0 - (0.14 * ((x + y) % 2) if v > 0.2 else 0)
    V.fill(lambda x, y, u, v: (50, 62, 38) if hood(x, y, u, v) else ((86, 8, 60) if v < 0.3 else (91, 5, 60)))
    lit, dark = hood_texture(cr, 0.66, 0.5, 83)
    lit = [p for p in lit if hood(p[0], p[1], *cr.uv(*p))] if hasattr(cr, 'uv') else lit
    V.mark([p for p in lit if p[0] >= at(cr, 0.7)], dk=2); V.mark([p for p in dark if p[0] >= at(cr, 0.7)], dk=-1)
    if not smooth(): r, l = carp_scales(cr, 0.06, 0.68, 0.1, 0.8); V.mark(r, dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.58, C(64, 44, 50))
    fins = [ff.veil_tail(cr, f, 18, 7, lobes=2, droop=3.5, width=4.4, frill=0.1, tip='point'),
            ff.sail(cr, f, 0.34, 0.62, 8, trail=5, droop=1.5),
            ff.sail(cr, f, 0.08, 0.2, 4.5, trail=3, up=False, droop=-1.5),
            ff.paddle(cr, f, 0.56, 0.95, 8, 1.8, angle=48, droop=0.4)]
    fins.append(ff.paddle(cr, f, 0.8, 0.84, 6, 1.8, angle=55, droop=0.3))
    fin_fx(fins, C(90, 6, 70), C(92, 4, 80), rim=C(80, 10, 60), alpha=(214, 130))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


# ranchu 40x28 - ran_03 / _00 / _06: NO DORSAL, the back one smooth arch falling to a short peduncle that angles down, a deep round
# belly; a BIG hood over the whole head and cheeks (raise_top + lumps); orange-yellow body, the hood and face red; a short twin tail
# held low, small rounded pelvics and anal fins.
def ranchu(f):
    W, H = 40, 28
    cr = Creature(W, H)
    body_v(cr, 12, 36, 15.4, 'ranchu', H)                    # roundbody: quad superellipse fitted to photo traces
    raise_top(cr, 0.58, 0.93, 3.0)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    hood = lambda x, y, u, v: u > 0.64 + 0.4 * (v - 0.3) ** 2 + 0.06 * v - (0.04 if (x + y) % 2 and v > 0.2 else 0) - (0.03 if (x // 2 + y) % 3 == 0 and v > 0.2 else 0) - (0, 0.04, -0.04, 0.04, 0.08, 0, -0.04)[y % 7]
    def rcol(x, y, u, v):                     # the red head fades into the orange body over a 2-3 px band (no hard gill line)
        if hood(x, y, u, v): return (50, 62, 38)
        if hood(x, y, u + 0.07, v): return (58, 62, 48) if (x + y) % 2 == 0 or hood(x, y, u + 0.035, v) else (66, 58, 60)
        return (70, 54, 68) if v < 0.24 else ((84, 36, 80) if v > 0.82 else (76, 52, 72))
    V.fill(rcol)
    lit, dark = hood_texture(cr, 0.7, 0.9, 93)
    V.mark(lit, dk=2); V.mark(dark, dk=-1)
    if not smooth(): r, l = carp_scales(cr, 0.06, 0.66, 0.1, 0.8); V.mark(r, dk=-1); V.mark(l, dk=1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.6, C(62, 40, 45))
    fins = [ff.veil_tail(cr, f, 10, 4.5, lobes=2, droop=3.0, width=3.4),
            ff.sail(cr, f, 0.08, 0.2, 4, trail=2, up=False, droop=-1.0),
            ff.paddle(cr, f, 0.56, 0.95, 6, 1.8, angle=40, droop=0.3)]
    fins.append(ff.paddle(cr, f, 0.8, 0.86, 5, 1.6, angle=55, droop=0.3))
    fin_fx(fins, C(82, 32, 75), C(90, 14, 80), rim=C(74, 40, 70), alpha=(214, 160))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


# pearlscale 38x30 - pea_00 / _01 / _05: a BALL, L/D ~1.3, a small pointed head; orange with a raised PEARL in every scale - a bright
# bead with a shadow under it, smaller toward the back and head; a dorsal, a medium twin tail, long pelvics.
def pearlscale(f):
    W, H = 38, 30
    cr = Creature(W, H)
    body_v(cr, 13, 34, 16.7, 'pearlscale', H)                    # roundbody: quad superellipse fitted to photo traces
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (54, 62, 46) if v < 0.2 + hd(u, 0.3) else ((72, 46, 60) if v > 0.84 else (62, 60, 52)))
    beads, shade = pearls(cr, 0.04, 0.8, 0.12, 0.92) if not smooth() else pearls(cr, 0.1, 0.72, 0.3, 0.86, cw=4, rh=4)
    V.mark(beads, dk=3 if not smooth() else 2); V.mark(shade, dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.5, C(60, 40, 50))
    fins = [ff.veil_tail(cr, f, 12, 5.5, lobes=2, droop=2.0, width=3.8),
            ff.sail(cr, f, 0.38, 0.64, 7, trail=3, droop=1.0),
            ff.sail(cr, f, 0.1, 0.2, 4, trail=2, up=False, droop=-1.0),
            ff.paddle(cr, f, 0.56, 0.95, 7, 1.8, angle=44, droop=0.3)]
    fins.append(ff.paddle(cr, f, 0.8, 0.86, 5, 1.6, angle=55, droop=0.3))
    fin_fx(fins, C(76, 36, 62), C(88, 16, 70), rim=C(66, 44, 56), alpha=(214, 160))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56, pect=False))


SPECIES = {
    'kp_comet_goldfish_swim_46x24_4f.png': (comet, 46, 24, 1),
    'kp_shubunkin_swim_50x24_4f.png': (shubunkin, 50, 24, 1),
    'kp_ryukin_swim_46x32_4f.png': (ryukin, 46, 32, 1),
    'kp_oranda_swim_44x30_4f.png': (oranda, 44, 30, 1),
    'kp_ranchu_swim_40x28_4f.png': (ranchu, 40, 28, 1),
    'kp_pearlscale_swim_38x30_4f.png': (pearlscale, 38, 30, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
