"""Remake v3, hillstream batch 4 (bigger cyprinids and the badis, swim): panda garra, Chinese hook-snout carp, pale chub, Chinese
barred barb, hampala barb, golden mahseer (the showpiece, 72 px), Burmese badis.  The house swimmer way as hs3 (fs1 minnows): body()
traced to each species' proportions with single-column steps smoothed, narrow_mouth (rule G), Vol back / flank / belly with belly
steps, bars / bands / scale nets as value steps or flat signature colours, finpoly fins styled translucent with fx, paired fins,
the house eye.  Photos: Wikimedia Commons + iNaturalist (CC, 27 Nov 2026), refs in Claude outputs/pipeline_study/refs_hs4.
usage: python remake_v3_hs4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from PIL import Image
from volume import *
from volume import dots, barbel
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, minnow_fins, clear_fins
from remake_v3_hs3 import smooth
from remake_v3_fs2 import fx

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (int(a),)


def bars(cr, us, w, v1, v0=0.0):
    return [(x, y) for u in us for x in range(at(cr, u), at(cr, u) + w) for y in range(ypos(cr, x, v0) + (1 if v0 == 0 else 0), ypos(cr, x, v1) + 1)]


def scales(cr, u0=0.04, u1=0.84, v0=0.15, v1=0.85):
    """the big-scale net of barbs and mahseer: a dark-edged scale every 3 px in staggered rows, as value steps"""
    pts = []
    for x in range(at(cr, u0), at(cr, u1)):
        t, b = cr.prof[x]
        for y in range(int(t + (b - t) * v0) + 1, int(t + (b - t) * v1)):
            if (x + (y // 2) * 2) % 4 == 0 and y % 2 == 0: pts.append((x, y))
    return pts


# ------------------------------------------------------------------------------------------------ panda garra 40x16
# garra_02 / _03: a low bottom-hugging garra, a broad rounded head with the sucker disc under it (drawn closed), a flat belly, a
# moderately forked tail; YELLOW-ORANGE broken by big DARK BROWN BANDS and blotches (the 'panda'), the fins pale with dark bars.
def panda_garra(f):
    W, H = 40, 16
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=7, m=0.6, ped=0.42, snout=0.5, top_k=0.66, a_tail=1.7, a_head=1.2, bot_tail=1.6, bot_head=1.0, yc=9)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 44, 70) if v < 0.3 else ((80, 26, 80) if v > 0.8 else (70, 50, 74)))
    V.mark(bars(cr, (0.06, 0.24, 0.42, 0.62), 3, 0.8), fixed=C(28, 20, 50))
    V.mark(bars(cr, (0.78,), 2, 0.5), fixed=C(30, 20, 50))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.3, C(70, 40, 74))
    fins = minnow_fins(cr, f, tail=(6, 4.5), dors=(0.44, 0.6, 4.4), anal=(0.16, 0.3, 3))
    clear_fins(fins, C(78, 24, 80), C(84, 16, 82))
    for fn in fins[:3]: fn['fx'].update(bands=(C(34, 20, 50), 3))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ chinese hook-snout carp 50x20
# opsar_20 / _21 / _22: a long, slim, predatory carp, a long head with a big upturned mouth (drawn closed), the anal fin LONG and big;
# silvery olive with a dozen thin STEEL-BLUE vertical BARS on the flank; the breeding male's fins PINK-ORANGE, the anal brightest.
def hook_snout_carp(f):
    W, H = 50, 20
    cr = Creature(W, H)
    body(cr, W, H, L=40, depth=8.6, m=0.5, ped=0.34, snout=0.36, top_k=0.5, a_tail=1.5, a_head=1.3, head_drop=-0.4, yc=10)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 18, 120) if v < 0.28 + hd(u) else ((86, 6, 200) if v > 0.76 else (76, 10, 180)))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark(bars(cr, [0.08 + 0.065 * k for k in range(11)], 1, 0.7, 0.2), mat=(56, 24, 250))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(76, 10, 180))
    fins = minnow_fins(cr, f, tail=(8, 6), dors=(0.42, 0.56, 4.6), anal=(0.12, 0.36, 6))
    clear_fins(fins, C(76, 30, 30), C(82, 22, 40))
    fins[2]['fx'].update(col=C(70, 46, 34), tip=C(80, 30, 40))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ pale chub 46x20
# zacco_01 / _03 / _22 (breeding male): a slim chub with a high back, a LONG ANAL fin; the flank crossed by 8-9 broad BLUE-GREEN
# bars, between them PINK-RED, the belly silver; the anal and pelvic ORANGE-PINK, the dorsal greenish, the tail grey.
def pale_chub(f):
    W, H = 46, 20
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=9.4, m=0.52, ped=0.34, snout=0.34, top_k=0.54, a_tail=1.5, a_head=1.5, yc=10)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (54, 20, 160) if v < 0.26 else ((86, 6, 200) if v > 0.8 else (64, 36, 15)))
    V.mark(bars(cr, [0.06 + 0.095 * k for k in range(8)], 2, 0.76, 0.18), mat=(56, 28, 190))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(70, 16, 120))
    fins = minnow_fins(cr, f, tail=(7, 5.4), dors=(0.42, 0.56, 4.6), anal=(0.12, 0.34, 6))
    clear_fins(fins, C(74, 10, 190), C(82, 8, 190))
    fins[2]['fx'].update(col=C(70, 44, 40), tip=C(82, 26, 50)); fins[3]['fx'].update(col=C(70, 44, 40))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ chinese barred barb 44x22
# acros_23 / _22: a stout barb, an arched back, a rather pointed head; SILVER-PINK with six or seven bold BLACK vertical BARS, the
# belly reddish in the breeding male; the fins yellow-orange, the tail yellow with a dark rim.
def chinese_barred_barb(f):
    W, H = 44, 22
    cr = Creature(W, H)
    body(cr, W, H, L=34, depth=11, m=0.52, ped=0.32, snout=0.3, top_k=0.56, a_tail=1.4, a_head=1.6, yc=11)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (60, 14, 70) if v < 0.28 else ((70, 36, 34) if v > 0.76 else (80, 10, 40)))
    V.mark(bars(cr, [0.06 + 0.13 * k for k in range(7)], 2, 0.8), fixed=C(22, 8, 60))
    V.mark(scales(cr), dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(76, 12, 50))
    fins = minnow_fins(cr, f, tail=(7, 6), dors=(0.42, 0.58, 5.4), anal=(0.16, 0.3, 4))
    clear_fins(fins, C(78, 46, 80), C(70, 30, 60))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ hampala barb 54x22
# hampala_01 / _03 / _20: a big predatory barb, a long pointed head, BIG SCALES; SILVER-GOLD with a dark vertical BAR under the dorsal,
# the back olive; the tail ORANGE-RED with BLACK upper and lower edges, the other fins orange-red.
def hampala(f):
    W, H = 54, 22
    cr = Creature(W, H)
    body(cr, W, H, L=43, depth=10.6, m=0.5, ped=0.32, snout=0.3, top_k=0.54, a_tail=1.5, a_head=1.4, yc=11)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 22, 110) if v < 0.28 + hd(u) else ((86, 6, 90) if v > 0.78 else (78, 14, 90)))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark(scales(cr), dk=-2)
    V.mark(bars(cr, (0.5,), 2, 0.74), fixed=C(22, 8, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(80, 12, 90))
    fins = minnow_fins(cr, f, tail=(9, 7), dors=(0.44, 0.58, 6), anal=(0.16, 0.3, 4.4))
    clear_fins(fins, C(60, 50, 40), C(66, 44, 44))
    fins[0]['fx'].update(rim=C(20, 8, 60), rim_s=0.3)
    im = cr.render(paired(cr, fins, f))
    px = im.load()                                                                                   # black upper / lower tail edges
    tp = [p for p in fins[0]['px'] if 0 <= p[0] < W and 0 <= p[1] < H and px[p][3]]
    if tp:
        ymin, ymax = min(y for x, y in tp), max(y for x, y in tp)
        for (x, y) in tp:
            if y <= ymin + 1 or y >= ymax - 1: px[x, y] = A(C(20, 8, 60), px[x, y][3])
    return im


# ------------------------------------------------------------------------------------------------ golden mahseer 72x28 (showpiece)
# tor_02 / _04 / _20: the king of the hill rivers - a big, powerful, torpedo barb, a large head with thick lips (drawn closed),
# HUGE SCALES; GOLDEN-YELLOW on the flanks, the back dark olive-gold, the belly pale gold; the fins orange-yellow, the tail deeply
# forked and dusky gold.
def golden_mahseer(f):
    W, H = 72, 28
    cr = Creature(W, H)
    body(cr, W, H, L=60, depth=14, m=0.52, ped=0.3, snout=0.34, top_k=0.54, a_tail=1.5, a_head=1.5, yc=14)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (52, 30, 95) if v < 0.28 else ((84, 30, 90) if v > 0.8 else (72, 44, 88)))
    pts = []                                                                                         # the huge scales: a net of arcs
    for x in range(at(cr, 0.04), at(cr, 0.84)):
        t, b = cr.prof[x]
        for y in range(t + 2, b - 1):
            if (x + 2 * ((y // 3) % 2)) % 4 == 0 and y % 3 == 0: pts.append((x, y))
            elif (x + 2 * ((y // 3) % 2)) % 4 in (1, 3) and y % 3 == 1: pts.append((x, y))
    V.mark(pts, dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(76, 30, 90))
    fins = minnow_fins(cr, f, tail=(12, 9), dors=(0.44, 0.58, 8), anal=(0.14, 0.26, 6), pelv=0.48)
    clear_fins(fins, C(70, 44, 75), C(76, 36, 80))
    fins[0]['fx'].update(col=C(58, 30, 80), tip=C(66, 26, 80))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ burmese badis 30x20
# badis_01 / _21: a small perch-like fish (not a cyprinid), a rounded head, a long spiny dorsal; RUST-RED with dark vertical BARS and
# rows of darker spots, the fins dusky with BLUE-WHITE edges, a dark spot over the pectoral base.
def burmese_badis(f):
    W, H = 30, 20
    cr = Creature(W, H)
    body(cr, W, H, L=22, depth=9, m=0.55, ped=0.4, snout=0.36, top_k=0.55, a_tail=1.4, a_head=1.6, yc=10)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (40, 34, 35) if v < 0.3 else ((58, 26, 40) if v > 0.78 else (48, 38, 34)))
    V.mark(bars(cr, (0.1, 0.28, 0.46, 0.64), 2, 0.8), dk=-4)
    V.mark(dots(cr, 0.08, 0.8, 0.3, 0.7, 2, 2, jit=0, seed=4401), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(56, 30, 35))
    b = BEND[f]
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b),
            fp.spiny(cr, 0.42, 0.82, 3.2, every=2, valley=0.6, lean=0.4),                            # Khoi: the dorsal runs long -
            fp.edge(cr, 0.08, 0.44, 5.0, 'rounded', lean=0.9, flut=FL[f] * 0.5),                      # spiny from the nape, a taller soft
            fp.edge(cr, 0.1, 0.34, 3.6, 'rounded', up=False, lean=0.7, flut=-FL[f] * 0.5),            # part trailing to the tail (photos)
            fp.blade(cr, 0.6, 3, width=2, angle=40, flut=FL[f])]
    edge = C(80, 20, 240)
    mem = dict(col=C(48, 32, 30), tip=edge, tip_from=0.7, alpha=(214, 196))                            # a shade above the body: the fin reads
    fx(fins, mem, mem, mem, mem, dict(col=C(40, 26, 40), tip=edge, tip_from=0.75, alpha=(214, 196)))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'hs_garra_flavatra_swim_40x16_4f.png': (panda_garra, 40, 16, 1),
    'hs_opsariichthys_bidens_swim_50x20_4f.png': (hook_snout_carp, 50, 20, 1),
    'hs_zacco_platypus_swim_46x20_4f.png': (pale_chub, 46, 20, 1),
    'hs_acrossocheilus_fasciatus_swim_44x22_4f.png': (chinese_barred_barb, 44, 22, 1),
    'hs_hampala_macrolepidota_swim_54x22_4f.png': (hampala, 54, 22, 1),
    'hs_tor_putitora_swim_72x28_4f.png': (golden_mahseer, 72, 28, 1),
    'hs_badis_ruber_swim_30x20_4f.png': (burmese_badis, 30, 20, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
