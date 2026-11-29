"""Remake v3, bayou batch 2 (small fish): cypress darter, pugnose minnow, taillight shiner, sailfin shiner, brook silverside,
pirate perch.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape, pattern, fins from
photos (Wikimedia Commons / iNaturalist / NANFA / FishBase, 26 Nov 2026); render refs: the approved fs darters and shiners, cs
tidewater silverside.  Each differs in BUILD: a tiny round-headed darter with a split dorsal, a slim minnow with a tiny vertical
mouth, a mid shiner, a deep shiner with a tall SAIL dorsal, a glassy pencil silverside with a beak, a stout big-headed perch.
usage: python remake_v3_by2.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, clear_fins, minnow_fins
from remake_v3_fs2 import vbar, darter_fins, fx, pect


# ------------------------------------------------------------------------------------------------ cypress darter 30x20
# photos (Etheostoma proeliare; cypress swamps, quiet weedy pools): a tiny darter, L/D ~5, a short round head; straw-tan with brown
# mottling, a ROW OF DARK DASHES along the mid-side, a dark TEARDROP under the eye; males: the spiny dorsal with a dark base, a
# RED-ORANGE band and a pale edge; a rounded tail with fine dark bands.
def cypress_darter(f):
    W, H = 30, 20
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=6.5, m=0.54, ped=0.4, snout=0.38, top_k=0.5, a_tail=1.4, a_head=1.2, bot_tail=1.4, bot_head=1.5, yc=10)
    narrow_mouth(cr, 2, drop=0.3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, belly = (58, 24, 80), (70, 24, 80), (84, 10, 85)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.08, 0.8, 0.05, 0.32, 3, 2, jit=1, seed=61), dk=-2)                              # brown mottling
    V.mark([(x, ypos(cr, x, 0.52)) for x in range(at(cr, 0.04), at(cr, 0.8)) if x % 3 != 0], fixed=C(30, 14, 70))   # dashes
    xe = at(cr, 0.87); V.mark([(xe, ypos(cr, xe, 0.62)), (xe, ypos(cr, xe, 0.76))], fixed=C(30, 12, 70))   # teardrop
    V.apply(); finish(cr)
    pect(cr, f, 0.74, C(76, 18, 80), length=5, spread=3)
    eye_at(cr, 0.88, 0.36, C(60, 20, 75))
    fins = darter_fins(cr, f, spiny=(0.5, 0.7, 3), soft=(0.24, 0.46, 4), anal=(0.22, 0.36, 3), tail=(5, 5, 'rounded'))
    dk = C(34, 12, 70)
    fx(fins, dict(col=C(76, 16, 80), tip=C(80, 12, 82), bands=(dk, 2)),
       dict(col=C(32, 12, 70), tip=C(88, 6, 90), tip_from=0.8, mid=C(58, 50, 45)),
       dict(col=C(76, 16, 80), tip=C(80, 12, 82), spots=(dk, 2, 2, 1)),
       dict(col=C(82, 10, 82), tip=C(84, 8, 84), rays='none', alpha=(196, 178)))
    fins[1]['fx'].update(col=C(58, 50, 45), tip=C(86, 8, 90), tip_from=0.7)
    return cr.render(paired(cr, fins, f, pelvic_u=0.7))


# ------------------------------------------------------------------------------------------------ pugnose minnow 32x20
# photos (Opsopoeodus emiliae; clear vegetated bayous): slim, L/D ~5, a TINY, almost VERTICAL MOUTH at the tip of a short snout
# (the "pug nose"); straw-olive with every scale edged dark (a crosshatch), a DUSKY STRIPE along the side ending in a small spot at
# the tail base; males: the dorsal BLACK across the middle with clear ends; clear other fins, a forked tail.
def pugnose_minnow(f):
    W, H = 32, 20
    cr = Creature(W, H)
    body(cr, W, H, L=25, depth=6.5, m=0.5, ped=0.36, snout=0.22, top_k=0.5, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.6,
         head_drop=-0.4, yc=9)
    narrow_mouth(cr, 2, drop=-0.8)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.46)
    back, flank, belly = (68, 20, 95), (80, 10, 100), (88, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.74 else flank))
    V.mark([(x, y) for x in range(at(cr, 0.08), at(cr, 0.8)) for y in range(ypos(cr, x, 0.0), ypos(cr, x, 0.4))
            if (x + y) % 3 == 0], dk=-2)                                                               # crosshatch
    V.mark(line_at(cr, 0.04, 0.84, 0.5), dk=-3)                                                       # dusky stripe
    x = at(cr, 0.03); V.mark([(x, ypos(cr, x, 0.5)), (x + 1, ypos(cr, x + 1, 0.5))], fixed=C(28, 8, 90))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.38, C(78, 10, 100))
    fins = minnow_fins(cr, f, tail=(6, 4.5), dors=(0.42, 0.56, 4.5), anal=(0.2, 0.32, 3.5))
    clear_fins(fins, C(82, 8, 100), C(86, 6, 100))
    fins[1]['fx'].update(col=C(22, 6, 90), tip=C(86, 6, 100), tip_from=0.72, alpha=(230, 200))   # black dorsal, clear tip
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ taillight shiner 34x22
# photos (Notropis maculatus; swampy backwaters): a mid shiner, L/D ~4.6; olive back, silver flank with a thin dark stripe, and the
# "TAILLIGHT": a big round BLACK SPOT at the tail base with RED-ORANGE above and below it; breeding males pink-red on the fins with
# a dark front edge to the dorsal.
def taillight_shiner(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=7.5, m=0.5, ped=0.34, snout=0.3, top_k=0.52, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.6, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46)
    back, silver, belly = (64, 22, 95), (84, 6, 200), (88, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.34 + hd(u) else (belly if v > 0.76 else silver))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark(dots(cr, 0.1, 0.8, 0.0, 0.3, 3, 2), dk=-1)
    V.mark(line_at(cr, 0.12, 0.84, 0.48), dk=-2)
    xs = at(cr, 0.02)
    for dx in (0, 1, 2):
        x = xs + dx; ym = ypos(cr, x, 0.5)
        V.mark([(x, ym - 1), (x, ym), (x, ym + 1)], fixed=C(20, 6, 90))                              # the taillight spot
        V.mark([(x, ym - 2), (x, ym + 2)], fixed=C(60, 48, 38))                                       # red above and below
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(78, 10, 100))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.42, 0.56, 4.5), anal=(0.2, 0.32, 3.5))
    clear_fins(fins, C(78, 22, 20), C(82, 14, 30))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ sailfin shiner 34x24
# photos (Pteronotropis hypselopterus; blackwater streams, breeding males): a DEEPER compressed shiner, L/D ~3.8; bronze-gold upper
# side, a BROAD BLUE-BLACK BAND from snout to tail, a pale belly, RED-ORANGE spots at the tail base; a TALL SAIL-LIKE DORSAL and a
# big anal, both black-edged with red; a forked tail.
def sailfin_shiner(f):
    W, H = 34, 24
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=8, m=0.5, ped=0.32, snout=0.28, top_k=0.56, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7, yc=14)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.46)
    back, gold, belly = (60, 34, 80), (72, 40, 80), (86, 8, 90)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.74 else gold))
    V.mark(line_at(cr, 0.0, 1.0, 0.52, thick=2), fixed=C(22, 14, 255))                                # blue-black band
    x = at(cr, 0.05); V.mark([(x, ypos(cr, x, 0.3)), (x, ypos(cr, x, 0.74))], fixed=C(58, 52, 40))   # red tail-base spots
    V.apply(); finish(cr)
    eye_at(cr, 0.87, 0.4, C(70, 24, 80))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 5, 'forked', bend=b),
            fp.edge(cr, 0.32, 0.6, 10, 'sail', lean=0.45, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.54, 3, width=2, angle=45, flut=FL[f])]
    clear_fins(fins, C(60, 46, 38), C(24, 10, 40))
    for i in (1, 2): fins[i]['fx'].update(col=C(50, 44, 36), tip=C(22, 10, 40), tip_from=0.56, alpha=(232, 216))
    fins[0]['fx'].update(col=C(72, 30, 50), tip=C(80, 14, 80))
    fins[3]['fx'].update(col=C(78, 16, 80), tip=C(82, 12, 82))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ brook silverside 38x20
# photos (Labidesthes sicculus; surface schools): Khoi 26 Nov - the first pass reused the cs tidewater silverside build, so it now has
# its own: LONGER and THINNER (L/D ~8), the jaws drawn out into a long thin BEAK (the snout longer than the eye), the head flat;
# GLASSY - the body see-through pale green with the dark BACKBONE showing as a dotted line, a narrow silver stripe only on the rear
# two thirds, a row of dark specks along the mid-back; the first dorsal a tiny nub far back, the second dorsal over the rear of the
# LONG anal (which starts under mid-body), a forked tail with long lobes; clear fins.
def brook_silverside(f):
    W, H = 40, 18
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=4, m=0.5, ped=0.28, snout=0.4, top_k=0.46, x_head=W - 6, a_tail=1.4, a_head=1.0, bot_tail=1.4,
         bot_head=1.1, yc=8)
    V = Vol(cr, top=(-1,), belly=(-1,), frac=0.35)
    glass, belly = (82, 14, 145), (86, 8, 140)
    V.fill(lambda x, y, u, v: glass if v < 0.62 else belly)
    V.mark([(x, ypos(cr, x, 0.0) + 1) for x in range(at(cr, 0.1), at(cr, 0.8), 2)], fixed=C(44, 14, 140))   # back specks
    V.mark([(x, ypos(cr, x, 0.42)) for x in range(at(cr, 0.02), at(cr, 0.78)) if x % 3], fixed=C(40, 10, 140))   # backbone
    V.mark([(x, ypos(cr, x, 0.6)) for x in range(at(cr, 0.04), at(cr, 0.6))], fixed=C(94, 4, 200))      # rear silver stripe
    V.apply(); finish(cr); cr.ol_bottom = 24
    set_eye(cr, 0.86, 2, C(80, 8, 140))
    t, b_ = cr.prof[cr.x1]; ym = (t + b_) // 2
    for k in range(1, 6):                                                                             # the long beak
        cr.extra.append((cr.x1 + k, ym, (int(C(70, 12, 140)[0]), int(C(70, 12, 140)[1]), int(C(70, 12, 140)[2]), 255)))
        if k < 4: cr.extra.append((cr.x1 + k, ym + 1, tuple(int(v) for v in C(52, 10, 140)[:3]) + (255,)))
    b = BEND[f]; clr, ctip = C(84, 10, 140), C(88, 6, 140)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=b, fork=0.7),
            fp.edge(cr, 0.36, 0.4, 1.5, 'triangle', lean=0.4),
            fp.edge(cr, 0.16, 0.28, 3, 'falcate', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.1, 0.52, 3, 'falcate', up=False, lean=0.6, flut=-FL[f] * 0.5)]
    for fn in fins: fn['fx'] = dict(col=clr, tip=ctip, rays='lines', every=2, ray_dl=7, rim='none', alpha=(170, 146))
    im = cr.render(paired(cr, fins, f)); px = im.load()
    for y in range(H):                                                                                # see-through body
        for x in range(W):
            r, g, b2, a = px[x, y]
            if a > 200 and not (r < 70 and g < 70 and b2 < 70): px[x, y] = (r, g, b2, 214)
    return im


# ------------------------------------------------------------------------------------------------ pirate perch 34x24
# photos (Aphredoderus sayanus; swampy root tangles, a night hunter): STOUT, L/D ~3.2, a BIG HEAD with a big mouth; dark purplish-
# brown peppered with black specks, a dark TEARDROP under the eye, TWO DARK BARS at the tail base; one dorsal with a few short
# spines in front, a rounded anal, a slightly emarginate tail; dusky fins.
def pirate_perch(f):
    W, H = 34, 24
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=9.5, m=0.56, ped=0.38, snout=0.3, top_k=0.55, a_tail=1.5, a_head=1.1, bot_tail=1.5, bot_head=1.4,
         head_drop=-0.2, yc=12)
    narrow_mouth(cr, 4, drop=-0.2)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    back, flank, belly = (38, 16, 330), (48, 16, 340), (62, 12, 20)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.06, 0.82, 0.05, 0.72, 2, 2, jit=1, seed=71), dk=-2)                             # black specks
    for u in (0.03, 0.08): V.mark(vbar(cr, u, 0.1, 0.9), fixed=C(22, 8, 330))                        # two bars at the tail base
    xe = at(cr, 0.84); V.mark([(xe, ypos(cr, xe, v)) for v in (0.56, 0.68, 0.8)], fixed=C(22, 8, 330))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(56, 20, 60))
    b = BEND[f]
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.5, 0.58, 3, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.26, 0.5, 4.5, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.22, 0.38, 4, 'rounded', up=False, lean=0.5, flut=-FL[f])]
    fx(fins, *[dict(col=C(40, 14, 340), tip=C(52, 12, 340))] * 4)
    pect(cr, f, 0.72, C(52, 14, 340), length=5, spread=3)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


SPECIES = {
    'by_cypress_darter_swim_30x20_4f.png': (cypress_darter, 30, 20, 1),
    'by_pugnose_minnow_swim_32x20_4f.png': (pugnose_minnow, 32, 20, 1),
    'by_taillight_shiner_swim_34x22_4f.png': (taillight_shiner, 34, 22, 1),
    'by_sailfin_shiner_swim_34x24_4f.png': (sailfin_shiner, 34, 24, 1),
    'by_brook_silverside_swim_40x18_4f.png': (brook_silverside, 40, 18, 1),
    'by_pirate_perch_swim_34x24_4f.png': (pirate_perch, 34, 24, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
