"""Remake v3, asian peat swamp (ap) batch 2: the labyrinth fishes - wine red betta, Persephone betta, white-edged betta,
chocolate gourami, licorice gourami, Java combtail, snakeskin gourami, giant gourami (showpiece).  House swimmer way; anabantoid
fins from remake_b4.rear_fin (low in front, rising to a point over the tail), thread pelvics with finpoly.filament, fx styling.
Each its own build: three slim bettas of different length / head / pattern, the round little chocolate gourami, the striped
licorice with a pointed tail, the deep combtail with its comb of rays, the long snakeskin, the huge humped giant gourami.
Betta channoides (planned) has no photos and looks almost the same as B. albimarginata: replaced by B. persephone (Johor peat).
Photos: iNaturalist (CC, 28 Nov 2026), refs in Claude outputs/pipeline_study/refs_ap2.
usage: python remake_v3_ap2.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_hs3 import smooth
from remake_b4 import rear_fin


def thread(fins, cr, f, u, dx, dy, col):
    """a gourami / betta pelvic: a short blade with a long trailing thread"""
    fins.append(fp.blade(cr, u, 3, width=1, angle=40, flut=FL[f]))
    xp = at(cr, u); yp = cr.prof[xp][1]
    fp.filament(fins[-1], (xp - 1, yp + 2), (xp + dx, yp + dy + FL[f]))
    return dict(col=col, tip=col, rays='none', fil_col=col, fil_a=225)


# coc_01 / _06 (Betta coccina): a SLIM wine-red betta, a small GREEN iridescent spot mid-flank, a long anal fin from the belly
# to the tail, a short dorsal far back, a ROUNDED tail; the fins dark red edged blue-green.
def wine_red_betta(f):
    W, H = 36, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=6.6, m=0.5, ped=0.44, snout=0.36, top_k=0.48, a_tail=1.4, a_head=1.5, yc=9)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (38, 40, 18) if v < 0.28 else ((50, 38, 16) if v > 0.76 else (44, 46, 18)))
    xg = at(cr, 0.52); V.mark([(xg, ypos(cr, xg, 0.46)), (xg + 1, ypos(cr, xg + 1, 0.46)), (xg, ypos(cr, xg, 0.58))], fixed=C(60, 40, 160))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(44, 36, 20))
    b = BEND[f]; fin, rim = C(40, 38, 16), C(56, 30, 180)
    fins = [fp.tail(cr, 7, 7, 'rounded', bend=b * 0.8), rear_fin(cr, 0.1, 0.28, 3, reach=1, flut=FL[f]),
            rear_fin(cr, 0.08, 0.62, 3, up=False, reach=1, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=rim, tip_from=0.75, rays='lines'), dict(col=fin, tip=rim, tip_from=0.7), dict(col=fin, tip=rim, tip_from=0.7))
    fins[-1]['fx']['alpha'] = (226, 206)
    pel = thread(fins, cr, f, 0.66, 3, 5, C(40, 30, 16)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# pers_00 / _06 (Betta persephone): a small DARK betta, near-black brown with rows of shining BLUE-GREEN scales on the flank and
# the gill cover, the fins dark with a fine blue edge; a little stockier than the wine red.
def persephone_betta(f):
    W, H = 34, 18
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=7.4, m=0.52, ped=0.44, snout=0.4, top_k=0.52, a_tail=1.4, a_head=1.6, yc=8)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (30, 10, 50) if v < 0.3 else ((38, 12, 40) if v > 0.76 else (34, 12, 45)))
    sp = dots(cr, 0.1, 0.84, 0.3, 0.7, 2, 2, jit=0, seed=2207)
    V.mark(sp, fixed=C(56, 34, 175))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(34, 20, 175))
    b = BEND[f]; fin, rim = C(30, 10, 50), C(56, 34, 200)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.8), rear_fin(cr, 0.1, 0.3, 3, reach=1, flut=FL[f]),
            rear_fin(cr, 0.08, 0.58, 3, up=False, reach=1, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=rim, tip_from=0.75), dict(col=fin, tip=rim, tip_from=0.7), dict(col=fin, tip=rim, tip_from=0.7))
    for fn in fins: fn['fx']['alpha'] = (230, 210)
    pel = thread(fins, cr, f, 0.66, 2, 4, C(30, 10, 60)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# albi_01 / _04 (Betta albimarginata, white-edged betta): a LONG small betta with a large head, ORANGE-RED with two faint dark
# lines along the side; the anal and tail fins with a BLACK band and a bright WHITE edge, the dorsal plain.
def white_edged_betta(f):
    W, H = 38, 18
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=6.0, m=0.56, ped=0.42, snout=0.42, top_k=0.46, a_tail=1.5, a_head=1.3, yc=8)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (46, 40, 40) if v < 0.28 else ((62, 34, 50) if v > 0.76 else (54, 48, 42)))
    V.mark(line_at(cr, 0.06, 0.8, 0.36), dk=-2); V.mark(line_at(cr, 0.06, 0.74, 0.6), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(56, 40, 40))
    b = BEND[f]; fin = C(48, 40, 40)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=b * 0.8), rear_fin(cr, 0.12, 0.28, 2, reach=1, flut=FL[f]),
            rear_fin(cr, 0.08, 0.56, 3, up=False, reach=1, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=C(16, 6, 40), tip_from=0.55, rim=C(94, 2, 90)), dict(col=fin, tip=fin),
       dict(col=fin, tip=C(16, 6, 40), tip_from=0.4, rim=C(94, 2, 90)))
    for fn in fins: fn['fx']['alpha'] = (228, 210)
    pel = thread(fins, cr, f, 0.68, 2, 4, C(50, 36, 40)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# choc_01 / _05 (Sphaerichthys osphromenoides): a SMALL, deep, OVAL gourami with a pointed snout, CHOCOLATE-brown crossed by three
# or four CREAM BARS (one through the eye), the fins dusky with a pale yellow edge, a rounded tail.
def chocolate_gourami(f):
    W, H = 30, 24
    cr = Creature(W, H)
    body(cr, W, H, L=20, depth=12, m=0.48, ped=0.3, snout=0.3, top_k=0.62, a_tail=1.2, a_head=1.3, bot_tail=1.2, bot_head=1.3, yc=11)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (30, 22, 48) if v < 0.3 else (36, 20, 52))
    for u in (0.2, 0.46, 0.7): V.mark(vbar(cr, u, 0.08, 0.92, w=1), mat=(78, 22, 80))
    V.mark(vbar(cr, 0.92, 0.1, 0.6, w=1), mat=(78, 22, 80))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(40, 20, 50))
    b = BEND[f]; fin = C(34, 16, 55)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.8), rear_fin(cr, 0.1, 0.36, 3, reach=1, flut=FL[f]),
            rear_fin(cr, 0.08, 0.46, 3, up=False, reach=1, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=C(80, 40, 90), tip_from=0.72), dict(col=fin, tip=C(80, 40, 90), tip_from=0.72), dict(col=fin, tip=C(80, 40, 90), tip_from=0.72))
    pel = thread(fins, cr, f, 0.62, 2, 4, C(40, 18, 55)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# lic2_01 / _06 (Parosphromenus, licorice gourami): a SLIM tiny gourami, CREAM with two bold dark-brown STRIPES along the body,
# the dorsal and anal long and edged RED then BLUE, the tail a POINTED spade.
def licorice_gourami(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=22, depth=6.4, m=0.5, ped=0.4, snout=0.36, top_k=0.48, a_tail=1.5, a_head=1.4, yc=10)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 24, 80) if v < 0.3 else ((80, 14, 80) if v > 0.72 else (76, 20, 80)))
    V.mark(line_at(cr, 0.02, 0.98, 0.26), fixed=C(26, 16, 50)); V.mark(line_at(cr, 0.02, 0.9, 0.6, thick=2), fixed=C(24, 14, 50))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(60, 30, 40))
    b = BEND[f]; fin = C(30, 16, 50)
    fins = [fp.tail(cr, 7, 4, 'pointed', bend=b * 0.8), rear_fin(cr, 0.08, 0.5, 3, reach=1, flut=FL[f]),
            rear_fin(cr, 0.08, 0.56, 3, up=False, reach=1, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=C(46, 50, 30), tip_from=0.7), dict(col=fin, tip=C(48, 52, 30), tip_from=0.6),
       dict(col=fin, tip=C(48, 52, 30), tip_from=0.6))
    pel = thread(fins, cr, f, 0.66, 2, 4, C(40, 20, 50)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# bel_00 / _01 / _06 (Belontia hasselti, Java combtail): a DEEP, heavy oval gourami, warm brown with a dark NET over every scale
# and a dark spot at the base of the dorsal rear; the tail ROUNDED with its rays running out past the edge like a COMB.
def java_combtail(f):
    W, H = 40, 28
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=12.4, m=0.5, ped=0.42, snout=0.36, top_k=0.52, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.6, yc=13)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (40, 26, 55) if v < 0.3 else ((58, 26, 70) if v > 0.78 else (50, 30, 62)))
    V.mark([(x, y) for x in range(at(cr, 0.04), at(cr, 0.84)) for y in range(cr.prof[x][0] + 2, cr.prof[x][1] - 1)
            if (x + y) % 3 == 0 or (x - y) % 3 == 0 and (x + y) % 2], dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(56, 30, 60))
    b = BEND[f]; fin = C(40, 24, 55)
    fins = [fp.tail(cr, 7, 7, 'rounded', bend=b * 0.8), rear_fin(cr, 0.06, 0.6, 5, reach=4, flut=FL[f]),
            rear_fin(cr, 0.04, 0.5, 5, up=False, reach=4, flut=-FL[f])]
    xt = cr.x0; t0, b0 = cr.prof[xt]; yc0 = (t0 + b0) / 2
    for k in (-5, -2, 1, 4):                                                           # the comb: ray tips past the tail edge
        fp.filament(fins[0], (xt - 7, yc0 + k + b * 0.8), (xt - 9, yc0 + k * 1.2 + b))
    fx(fins, dict(col=fin, tip=fin, fil_col=C(30, 20, 50), fil_a=235), dict(col=fin, tip=fin, spots=(C(30, 18, 50), 3, 3, 2)),
       dict(col=fin, tip=fin, spots=(C(30, 18, 50), 3, 3, 2)))
    pel = thread(fins, cr, f, 0.66, 2, 5, C(44, 24, 55)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# pect_00 / _05 / _07 (Trichopodus pectoralis, snakeskin gourami): a LONG oval gourami, olive-grey with a dark stripe from the eye
# to the tail and OBLIQUE dark zig-zag bars across the flank (the 'snakeskin'), a long low dorsal and anal; very long pelvic threads.
def snakeskin_gourami(f):
    W, H = 44, 26
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=10, m=0.5, ped=0.4, snout=0.32, top_k=0.5, a_tail=1.5, a_head=1.5, yc=12)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (52, 14, 110) if v < 0.3 else ((74, 10, 95) if v > 0.76 else (62, 12, 105)))
    V.mark(line_at(cr, 0.04, 0.9, 0.46), fixed=C(30, 10, 90))
    for u in (0.12, 0.24, 0.36, 0.48, 0.6, 0.72):                                     # oblique zig-zag bars
        x0 = at(cr, u)
        V.mark([(x0 + (y - cr.prof[x0][0]) // 3, y) for y in range(cr.prof[x0][0] + 2, cr.prof[x0][1] - 1)], dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.4, C(60, 20, 60))
    b = BEND[f]; fin = C(56, 12, 100)
    fins = [fp.tail(cr, 7, 5, 'emarginate', bend=b * 0.8), rear_fin(cr, 0.08, 0.4, 4, reach=3, flut=FL[f]),
            rear_fin(cr, 0.04, 0.62, 4, up=False, reach=4, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=fin), dict(col=fin, tip=fin, spots=(C(36, 10, 90), 3, 3, 2)), dict(col=fin, tip=fin))
    pel = thread(fins, cr, f, 0.7, -3, 7, C(66, 10, 95)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


# gor_00 / _02 / _05 (Osphronemus goramy, giant gourami - the showpiece): a HUGE, very deep, compressed body with a STEEP forehead
# rising into a fleshy HUMP, a small head and a big thick lower jaw (no mouth drawn), pale pinkish-grey with faint darker bars
# (adults), a long dorsal and anal running back, a rounded tail, long pelvic threads.
def giant_gourami(f):
    W, H = 64, 40
    cr = Creature(W, H)
    body(cr, W, H, L=44, depth=20, m=0.42, ped=0.4, snout=0.22, top_k=0.6, a_tail=1.4, a_head=1.3, bot_tail=1.5, bot_head=1.2, yc=18)   # deepest behind the middle, the head small (Khoi)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 12, 84))                     # one even grey-olive: no light band (Khoi 28 Nov: read as a gloss)
    for u in (0.18, 0.32, 0.46, 0.6, 0.74): V.mark(vbar(cr, u, 0.1, 0.82, w=2), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.42, C(48, 40, 30))
    b = BEND[f]; fin = C(58, 12, 85)
    fins = [fp.tail(cr, 9, 8, 'rounded', bend=b * 0.8), rear_fin(cr, 0.06, 0.5, 6, reach=5, flut=FL[f]),
            rear_fin(cr, 0.04, 0.56, 7, up=False, reach=5, flut=-FL[f])]
    fx(fins, dict(col=fin, tip=fin), dict(col=fin, tip=fin), dict(col=fin, tip=fin))
    pel = thread(fins, cr, f, 0.74, -4, 10, C(74, 10, 45)); fins[-1]['fx'] = pel
    return cr.render(paired(cr, fins, f, pelvic=False))


SPECIES = {
    'ap_wine_red_betta_swim_36x20_4f.png': (wine_red_betta, 36, 20, 1),
    'ap_persephone_betta_swim_34x18_4f.png': (persephone_betta, 34, 18, 1),
    'ap_white_edged_betta_swim_38x18_4f.png': (white_edged_betta, 38, 18, 1),
    'ap_chocolate_gourami_swim_30x24_4f.png': (chocolate_gourami, 30, 24, 1),
    'ap_licorice_gourami_swim_32x20_4f.png': (licorice_gourami, 32, 20, 1),
    'ap_java_combtail_swim_40x28_4f.png': (java_combtail, 40, 28, 1),
    'ap_snakeskin_gourami_swim_44x26_4f.png': (snakeskin_gourami, 44, 26, 1),
    'ap_giant_gourami_swim_64x40_4f.png': (giant_gourami, 64, 40, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
