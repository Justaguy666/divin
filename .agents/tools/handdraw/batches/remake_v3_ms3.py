"""Remake v3, marsh swamp batch 3 (carps and mid-size fish): crucian carp, golden shiner, rudd, tench, paradise fish, amur sleeper.
Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape, pattern, fins from photos (Wikimedia
Commons / iNaturalist / FishBase, 25 Nov 2026); render refs: ac siberian dace, ac lenok (bronze cyprinids), pf / bw labyrinth fish.
The three golden carps are told apart by BUILD (Khoi on the fs crayfish): crucian = a tall humped disc with a long convex dorsal,
golden shiner = compressed, small upturned mouth, a dipping lateral line, a long anal; rudd = deep with an upturned mouth, the
dorsal set BEHIND the pelvics and blood-red fins.  Sizes trimmed: crucian 46x30 -> 44x30, golden shiner 46x28 -> 44x26, rudd
46x28 -> 44x26, tench 50x28 -> 48x26, paradise fish 46x30 -> 44x28, amur sleeper 40x26 -> 40x24.
usage: python remake_v3_ms3.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at
from remake_v3_fs2 import vbar, fx
from remake_v3_fs3 import scales
from remake_b4 import rear_fin


# ------------------------------------------------------------------------------------------------ crucian carp 44x30
# photos (Carassius carassius; ponds): a DEEP, HUMPED carp, L/D ~2.1, the back rising steeply behind the head, a LONG CONVEX dorsal,
# no barbels, a short rounded mouth; deep golden-bronze with a greenish back, large dark-edged scales, a faint dark spot on the tail
# base (young); reddish-bronze fins, a slightly forked tail.
def crucian_carp(f):
    W, H = 44, 30
    cr = Creature(W, H)
    body(cr, W, H, L=32, depth=16, m=0.5, ped=0.3, snout=0.3, top_k=0.6, a_tail=1.6, a_head=1.5, bot_tail=1.6, bot_head=1.9, yc=16)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, belly = (52, 26, 110), (66, 40, 80), (76, 30, 78)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (belly if v > 0.78 else flank))
    V.mark(scales(cr, 0.08, 0.82, 0.0, 0.78, seed=81), dk=-2)
    x = cr.x0 + 1; V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5))], dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.3, C(66, 30, 70))
    b = BEND[f]; fin = C(56, 34, 50)
    fins = [fp.tail(cr, 8, 7, 'emarginate', bend=b * 0.7),
            fp.edge(cr, 0.18, 0.62, 4.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.14, 0.3, 5, 'triangle', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.48, 5, width=3, angle=40, flut=FL[f])]
    fx(fins, *[dict(col=fin, tip=C(60, 32, 52)) for _ in range(3)], dict(col=fin, tip=C(60, 32, 52), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ golden shiner 44x26
# photos (Notemigonus crysoleucas; weedy ponds): a COMPRESSED shiner, L/D ~3.5, a small sharply UPTURNED mouth, the lateral line
# DIPPING low in a curve, a scaleless keel on the belly, a LONG falcate anal; brassy-gold flank under an olive back, big scales,
# clear yellow fins (orange in spring), a deeply forked tail.
def golden_shiner(f):
    W, H = 44, 26
    cr = Creature(W, H)
    body(cr, W, H, L=34, depth=11, m=0.5, ped=0.3, snout=0.3, top_k=0.48, a_tail=1.5, a_head=1.4, bot_tail=1.5, bot_head=1.8,
         head_drop=-1.0, yc=12)
    narrow_mouth(cr, 3, drop=-0.8)
    V = Vol(cr, top=(-1,), belly=(-2, -2, -1), frac=0.44)   # 28 Nov recheck: a softer belly, no bright band above it
    back, gold = (58, 24, 110), (72, 34, 88)                                                          # 28 Nov recheck: one gold flank, no bright band
    V.fill(lambda x, y, u, v: back if v < 0.28 else gold)
    V.mark(scales(cr, 0.08, 0.82, 0.0, 0.7, seed=82), dk=-1)
    V.mark([(x, ypos(cr, x, 0.6 - 0.18 * abs((x - cr.x0) / (cr.x1 - cr.x0) - 0.55) / 0.55)) for x in range(at(cr, 0.06), at(cr, 0.84))], dk=-2)   # dipping lateral line
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(78, 20, 90))
    b = BEND[f]; y_ = C(78, 34, 88)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b, fork=0.55),
            fp.edge(cr, 0.46, 0.6, 6, 'falcate', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.4, 5, 'falcate', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.5, 4, width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=y_, tip=C(82, 30, 88)) for _ in range(3)], dict(col=y_, tip=C(82, 30, 88), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ rudd 44x26
# photos (Scardinius erythrophthalmus; reedy lakes): a DEEP roach-like fish, L/D ~2.8, an UPTURNED mouth, the dorsal set BEHIND the
# pelvic fins, a keeled belly; brassy-golden flank with a dark olive back, big scales, an orange eye; the pelvic, anal and tail BLOOD
# RED, the dorsal red-brown.
def rudd(f):
    W, H = 44, 26
    cr = Creature(W, H)
    body(cr, W, H, L=33, depth=13, m=0.52, ped=0.3, snout=0.3, top_k=0.56, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.8,
         head_drop=-0.8, yc=12)
    narrow_mouth(cr, 3, drop=-0.6)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, gold, belly = (50, 24, 120), (72, 32, 82), (80, 22, 80)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.8 else gold))
    V.mark(scales(cr, 0.08, 0.82, 0.0, 0.78, seed=83), dk=-2)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.34, C(58, 50, 50))
    b = BEND[f]; red, rtip = C(50, 56, 32), C(56, 52, 34)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b, fork=0.45),
            fp.edge(cr, 0.34, 0.48, 6, 'triangle', lean=0.5, flut=FL[f] * 0.5),                     # dorsal BEHIND the pelvics
            fp.edge(cr, 0.12, 0.3, 5, 'falcate', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.5, 5, width=3, angle=40, flut=FL[f])]
    fx(fins, dict(col=red, tip=rtip), dict(col=C(46, 30, 40), tip=C(52, 28, 40)), dict(col=red, tip=rtip),
       dict(col=red, tip=rtip, rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ tench 48x26
# photos (Tinca tinca; weedy ponds): a THICK, slimy carp, L/D ~3.3, a deep PEDUNCLE, tiny scales (smooth look), ONE PAIR of short
# BARBELS at the mouth corners, a small RED-ORANGE eye; deep olive-green to bronze, darker above; all fins ROUNDED and dark olive,
# the tail nearly square; males with huge pelvic fins.
def tench(f):
    W, H = 48, 26
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=12, m=0.48, ped=0.5, snout=0.36, top_k=0.55, a_tail=1.3, a_head=1.6, bot_tail=1.3, bot_head=1.8, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (42, 24, 120), (54, 30, 105), (66, 30, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.32, C(52, 48, 44))
    t, b_ = cr.prof[cr.x1]; barbel(cr, (cr.x1 - 1, b_), [(1, 2)], C(56, 24, 100), alpha=220, sway=FL[f])
    b = BEND[f]; d = C(40, 22, 115)
    fins = [fp.tail(cr, 7, 6, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.42, 0.58, 5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.3, 5, 'rounded', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.48, 5, width=4, angle=40, flut=FL[f])]
    fx(fins, *[dict(col=d, tip=C(44, 22, 115), alpha=(226, 210)) for _ in range(3)], dict(col=d, tip=C(44, 22, 115), rays='none', alpha=(226, 210)))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ paradise fish 44x28
# photos (Macropodus opercularis; rice fields, males): a labyrinth fish, L/D ~3; alternating RED-ORANGE and BLUE-GREEN VERTICAL BARS,
# a dark gill spot ringed orange, a grey-blue head with dark lines through the eye; a LONG pointed dorsal and anal sweeping back, a
# FORKED tail with long lobe FILAMENTS, red with blue edges; pelvics with a long white ray.
def paradise_fish(f):
    W, H = 44, 28
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=10, m=0.5, ped=0.4, snout=0.3, top_k=0.5, a_tail=1.4, a_head=1.5, bot_tail=1.4, bot_head=1.6, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42)
    red, blue, head = (56, 50, 40), (52, 28, 210), (58, 14, 230)
    V.fill(lambda x, y, u, v: head if u > 0.8 else red)
    x = at(cr, 0.06); k = 0
    while x < at(cr, 0.78):
        w = 2 if k % 2 == 0 else 1
        V.mark([(x + dx + (1 if (y - cr.prof[x][0]) > (cr.prof[x][1] - cr.prof[x][0]) * 0.55 else 0), y)
                for dx in range(w) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)], mat=blue)
        x += 3 + (k % 2); k += 1
    xg = at(cr, 0.82); yg = ypos(cr, xg, 0.5)
    V.mark([(xg, yg), (xg, yg - 1)], fixed=C(18, 6, 250)); V.mark([(xg - 1, yg), (xg + 1, yg)], fixed=C(60, 46, 50))
    xe = at(cr, 0.92); V.mark([(xe - 1, ypos(cr, xe - 1, 0.5)), (xe + 1, ypos(cr, xe + 1, 0.42))], dk=-3)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(52, 50, 34))
    b = BEND[f]; rf, rtip, bl = C(48, 46, 36), C(54, 42, 40), C(62, 30, 220)
    fins = [fp.tail(cr, 10, 7, 'lyre', bend=b * 0.9),
            rear_fin(cr, 0.06, 0.52, 6, reach=7, flut=FL[f]),
            rear_fin(cr, 0.06, 0.64, 6, up=False, reach=8, flut=-FL[f]),
            fp.blade(cr, 0.7, 4, width=2, angle=30, flut=FL[f])]
    xt = cr.x0 - 10; t0, b0 = cr.prof[cr.x0]; yc0 = (t0 + b0) / 2
    fp.filament(fins[0], (xt + 1, yc0 - 7 + b * 0.9), (xt - 2, yc0 - 9 + b))
    fp.filament(fins[0], (xt + 1, yc0 + 7 + b * 0.9), (xt - 2, yc0 + 9 + b))
    xp = at(cr, 0.7); yp = cr.prof[xp][1]
    fp.filament(fins[3], (xp - 2, yp + 3), (xp - 5, yp + 6 + FL[f]))
    fx(fins, dict(col=rf, tip=rtip, ray_dl=10, rim=bl, fil_col=rf, fil_a=230), dict(col=rf, tip=rtip, ray_dl=10, rim=bl, spots=(bl, 3, 3, 2)),
       dict(col=rf, tip=rtip, ray_dl=10, rim=bl, spots=(bl, 3, 3, 2)),
       dict(col=C(80, 12, 220), tip=C(84, 10, 220), rays='none', fil_col=C(86, 8, 220), fil_a=220))
    return cr.render(paired(cr, fins, f, pelvic=False))                                       # its pelvic is the thoracic filament fin


# ------------------------------------------------------------------------------------------------ amur sleeper 40x24
# photos (Perccottus glenii; invasive in marsh ponds): a chunky sleeper goby, L/D ~3.4, a BIG flat head with a wide mouth and the
# lower jaw jutting; dark olive-brown heavily MOTTLED with darker blotches; two ROUNDED dorsals (a short spiny one, a longer soft
# one), a rounded anal, a big ROUNDED tail crossed by dark bands, big rounded pectorals.
def amur_sleeper(f):
    W, H = 40, 24
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=10, m=0.58, ped=0.44, snout=0.44, top_k=0.52, a_tail=1.3, a_head=2.0, bot_tail=1.3, bot_head=1.8,
         head_drop=-0.4, x_head=W - 3, yc=11)
    narrow_mouth(cr, 3, drop=-0.3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (40, 18, 90), (50, 20, 88), (62, 14, 85)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.06, 0.86, 0.0, 0.7, 4, 3, shape=((0, 0), (1, 0), (0, 1)), jit=1, seed=84), dk=-2)
    V.mark(dots(cr, 0.1, 0.8, 0.3, 0.7, 6, 4, jit=1, seed=85), dk=1)
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.26, C(60, 26, 70))
    pass  # mouth removed (Khoi 26 Nov: no mouths drawn on any creature) - was: t, b_ = cr.prof[cr.x1]; cr.extra.append((cr.x1 + 1, b_ - 1, C(42, 16, 90) + (255,)))           # jutting lower jaw
    b = BEND[f]; mem, tip, dk = C(48, 18, 88), C(54, 16, 88), C(28, 10, 80)
    xp = at(cr, 0.74); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 6, 4, C(58, 18, 88), rim=None, a=214, flap=FL[f])
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.52, 0.66, 4, every=2, valley=0.6, lean=0.3, kind='rounded'),
            fp.edge(cr, 0.2, 0.44, 5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.16, 0.34, 4, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, dict(col=mem, tip=tip, bands=(dk, 2)), dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)),
       dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)), dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, pelvic_u=0.66))


SPECIES = {
    'ms_crucian_carp_swim_44x30_4f.png': (crucian_carp, 44, 30, 1),
    'ms_golden_shiner_swim_44x26_4f.png': (golden_shiner, 44, 26, 1),
    'ms_rudd_swim_44x26_4f.png': (rudd, 44, 26, 1),
    'ms_tench_swim_48x26_4f.png': (tench, 48, 26, 1),
    'ms_paradise_fish_swim_44x28_4f.png': (paradise_fish, 44, 28, 1),
    'ms_amur_sleeper_swim_40x24_4f.png': (amur_sleeper, 40, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
