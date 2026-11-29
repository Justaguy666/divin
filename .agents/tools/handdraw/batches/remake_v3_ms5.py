"""Remake v3, marsh swamp batch 5 (eels, catfish, bottom fish): asian swamp eel, european eel, wels catfish, european weatherfish,
stone loach, european bullhead.  Rendering: volume.py, checked against creature_style_standard.md; fins by paired.py.  Shape,
pattern, fins, barbels from photos (Wikimedia Commons / iNaturalist / FishBase, 25 Nov 2026); render refs: ac Biwa catfish
(barbels), ac Ohrid spined loach (loach), fs lamprey / mottled sculpin / stonecat (approved v3).  The eels swim with a body wave
(shapes.body arch_phase per frame); the move sheets have rows move + idle and the lowest pixel on the floor row.
Sizes (rule B budget, Khoi: at most 6 frames of 48-64 px): swamp eel 58x16 -> 46x12, european eel 66x18 -> 46x14, wels 94x28 ->
64x24 (the biome showpiece), weatherfish 52x12 -> 46x12, stone loach 40x14 -> 38x14, bullhead 38x16.
usage: python remake_v3_ms5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_cs7 import amp



RIP = [0.0, 0.6 * math.pi, 0.0, -0.6 * math.pi]   # fin-fold ripple, A-B-A-C (rule: frame 2 = frame 0)


def ripple(cr, f, u0, u1, h, amp, waves=2.0, up=True, lag=0.0):
    """Eel swim (Khoi 25 Nov, after three rejected body waves): the BODY stays static on its resting curve, exactly like the approved
    fs lamprey, and the motion is carried by the long dorsal / anal fin fold, whose height ripples (the crests swing along the fold,
    A-B-A-C), plus the tail swing.  Moving the body at 5-7 px depth either re-rasterises the
    texture (flicker) or breaks the outline into loose steps; a fin fold can ripple without touching the body."""
    a, b = at(cr, u0), at(cr, u1); px = {}
    for x in range(a, b + 1):
        t = (x - a) / max(1, b - a)
        hh = h * (0.6 + 0.4 * math.sin(math.pi * t)) + amp * math.sin(2 * math.pi * waves * t + RIP[f] + lag)
        n = max(1, int(round(hh)))
        top, bot = cr.prof[x]
        for k in range(1, n + 1):
            y = top - k if up else bot + k
            if 0 <= y < cr.h and (x, y) not in cr.body: px[(x, y)] = 1.0
    return dict(px=px, col=(0, 0, 0))


# ------------------------------------------------------------------------------------------------ asian swamp eel 46x12
# photos (Monopterus albus; rice paddies, mud): a thick round EEL with NO paired fins and only a skin fold at the pointed tail, a
# blunt rounded head with tiny eyes and fleshy lips; olive-brown back, golden-yellow belly, the whole body finely SPECKLED dark.
def asian_swamp_eel(f):
    W, H = 46, 12
    cr = Creature(W, H)
    body(cr, W, H, L=41, depth=5, m=0.62, ped=0.28, snout=0.56, top_k=0.5, a_tail=1.6, a_head=2.6, bot_tail=1.6, bot_head=2.4,
         x_head=W - 3, yc=6, arch=1.3, arch_waves=1.4, arch_env=0.9)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (46, 20, 80), (58, 26, 80), (74, 44, 88)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.72 else flank))
    V.mark(dots(cr, 0.04, 0.94, 0.05, 0.62, 3, 2, jit=1, seed=7), dk=-4)                             # speckles
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.26, C(60, 20, 80))
    mem = C(62, 30, 82)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.6),
            ripple(cr, f, 0.02, 0.3, 1.2, 0.7, waves=1.2),
            ripple(cr, f, 0.02, 0.26, 1.1, 0.6, waves=1.2, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=C(60, 22, 80), rays='none') for _ in range(3)])
    return cr.render(paired(cr, fins, f, pelvic=False, pect=False))


# ------------------------------------------------------------------------------------------------ european eel 46x14
# photos (Anguilla anguilla, yellow eel stage): a long slim eel, the LOWER JAW slightly longer, a small rounded PECTORAL behind the
# head, no pelvics; ONE long low fin from the back (starting well behind the pectoral) around the tail and along the belly; dark
# olive-brown back, a dirty YELLOW belly, plain.
def european_eel(f):
    W, H = 46, 14
    cr = Creature(W, H)
    body(cr, W, H, L=41, depth=5.5, m=0.62, ped=0.32, snout=0.42, top_k=0.5, a_tail=1.8, a_head=2.2, bot_tail=1.8, bot_head=2.0,
         x_head=W - 3, yc=6.5, arch=1.4, arch_waves=1.5, arch_env=0.9)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (42, 16, 100), (56, 20, 98), (76, 42, 95)
    V.fill(lambda x, y, u, v: back if v < 0.4 else (belly if v > 0.74 else flank))
    V.apply(); finish(cr)
    eye_at(cr, 0.95, 0.28, C(58, 24, 95))
    mem = C(58, 22, 98)
    fins = [fp.tail(cr, 3, 2, 'rounded', bend=BEND[f] * 0.6),
            ripple(cr, f, 0.02, 0.58, 1.6, 0.8, waves=2.2),
            ripple(cr, f, 0.02, 0.62, 1.4, 0.7, waves=2.2, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=C(64, 22, 98), rays='none') for _ in range(2)], dict(col=mem, tip=C(64, 22, 98), rays='none'))
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.82, pect_v=0.55))


# ------------------------------------------------------------------------------------------------ wels catfish 64x24
# photos (Silurus glanis): a huge-headed scaleless catfish, the head broad and FLAT with a very wide mouth, TWO very long upper
# BARBELS swept back and four short chin barbels, tiny eyes; a TINY dorsal, a very LONG ANAL fin from mid-body to the rounded tail;
# dark olive-grey back MARBLED with black, a paler greenish flank, a cream belly mottled grey.
def wels_catfish(f):
    W, H = 64, 24
    cr = Creature(W, H)
    body(cr, W, H, L=54, depth=11, m=0.68, ped=0.36, snout=0.22, top_k=0.48, a_tail=1.9, a_head=2.4, bot_tail=1.9, bot_head=2.0,
         head_drop=0.6, x_head=W - 4, yc=10.5)
    narrow_mouth(cr, 5)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (40, 12, 120), (52, 16, 115), (64, 14, 100)                                  # 28 Nov recheck: no pale stripe
    V.fill(lambda x, y, u, v: back if v < 0.32 else (belly if (v > 0.78 or (v > 0.7 and ((x // 2) + y) % 2 == 0)) else flank))
    rnd = random.Random(5)
    for u in [0.06 + 0.075 * k for k in range(12)]:                                                 # black marbling
        x0 = at(cr, u); v0 = rnd.choice((0.12, 0.2, 0.3)); w = rnd.choice((2, 3)); hh = rnd.choice((0.18, 0.26, 0.34))
        V.mark([(x, y) for x in range(x0, x0 + w) for y in range(ypos(cr, x, v0), ypos(cr, x, v0 + hh) + 1)
                if (x - x0 + y) % 5 != 0], fixed=C(28, 8, 120))
    V.mark(dots(cr, 0.08, 0.7, 0.8, 0.95, 4, 2, jit=1, seed=9), dk=-3)                               # mottled belly
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.3, C(64, 20, 100))
    t, bb = cr.prof[cr.x1]; ym = (t + bb) // 2 + 1; dkb, ltb = C(34, 10, 110), C(66, 14, 100)
    s = FL[f]
    barbel(cr, (cr.x1 + 1, ym), [(1, 2), (-2, 5), (-7, 7)], dkb, sway=s)                               # long maxillary
    barbel(cr, (cr.x1 - 2, bb + 1), [(0, 2)], ltb); barbel(cr, (cr.x1 - 5, bb + 1), [(-1, 2)], ltb)   # chin
    b = BEND[f]; mem, tip = C(56, 12, 112), C(62, 12, 112)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.64, 0.7, 2.5, 'rounded', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.03, 0.6, 3, 'low', up=False, lean=0.3, flut=-FL[f])]
    fx(fins, dict(col=mem, tip=tip), dict(col=mem, tip=tip), dict(col=mem, tip=tip, rays='none'))
    return cr.render(paired(cr, fins, f, pelvic_u=0.56))


# ------------------------------------------------------------------------------------------------ european weatherfish 46x12
# photos (Misgurnus fossilis; muddy ditches): a long CYLINDRICAL loach, ten short barbels round the mouth, a small dorsal over the
# pelvics, a rounded tail; yellow-brown with dark LENGTHWISE STRIPES (one broad band along mid-flank, thin ones above and below),
# an orange-yellow belly.
def european_weatherfish(f, md='move'):
    W, H = 46, 12
    cr = Creature(W, H)
    outline(cr, 5, 41, top=[(0, 7.2), (0.2, 6.4), (0.5, 5.4), (0.85, 5.4), (1, 7.2)],
            bot=[(0, 9.6), (0.2, 10.6), (0.4, 11), (0.9, 11), (1, 9.8)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.38)
    back, flank, belly = (60, 28, 80), (66, 34, 82), (76, 52, 75)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.74 else flank))
    for x in range(at(cr, 0.03), at(cr, 0.93) + 1):                                                  # stripes
        V.mark([(x, ypos(cr, x, 0.46)), (x, ypos(cr, x, 0.58))], fixed=C(32, 16, 70))
        if x % 3: V.mark([(x, ypos(cr, x, 0.18))], dk=-4)
    V.apply(); finish(cr)
    xe = at(cr, 0.92); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 26, 75))
    b, fl = amp(f, md); bc = C(68, 26, 75)
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, t + 2), [(1, -1), (2, -1)], bc, sway=fl * 0.5)
    barbel(cr, (cr.x1, bb - 1), [(1, 1), (2, 2)], bc, sway=-fl * 0.5)
    barbel(cr, (cr.x1 - 2, bb), [(0, 1)], bc)
    mem, tip = C(56, 26, 78), C(62, 26, 78); dk = C(34, 14, 70)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.4, 0.5, 3, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.16, 0.25, 2, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)), dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)), dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.44))


# ------------------------------------------------------------------------------------------------ stone loach 38x14
# photos (Barbatula barbatula; stony brooks): a small round loach, six barbels, a slightly NOTCHED tail; olive-brown heavily
# MARBLED with darker blotches that make irregular SADDLES on the back, a dotted lateral line, a pale belly; fins with rows of dots.
def stone_loach(f, md='move'):
    W, H = 38, 14
    cr = Creature(W, H)
    outline(cr, 5, 33, top=[(0, 8.6), (0.25, 7.6), (0.5, 6.4), (0.78, 6), (0.92, 6.6), (1, 8.6)],
            bot=[(0, 10.8), (0.2, 12.4), (0.4, 13), (0.88, 13), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    back, flank, belly = (52, 22, 95), (64, 24, 92), (82, 16, 90)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    rnd = random.Random(3)
    for u in (0.06, 0.18, 0.3, 0.44, 0.58, 0.72):                                                    # irregular saddles
        x0 = at(cr, u); w = rnd.choice((2, 3)); v1 = rnd.choice((0.5, 0.6, 0.66))
        V.mark([(x, y) for x in range(x0, x0 + w) for y in range(cr.prof[x][0] + 1, ypos(cr, x, v1)) if (x * 3 + y) % 4], dk=-5)
    V.mark(dots(cr, 0.06, 0.86, 0.5, 0.7, 3, 3, jit=1, seed=11), dk=-3)
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 22, 90))
    b, fl = amp(f, md); bc = C(70, 20, 90)
    t, bb = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, t + 2), [(1, 0), (2, 1)], bc, sway=fl * 0.5)
    barbel(cr, (cr.x1, bb - 1), [(1, 1), (1, 2)], bc, sway=-fl * 0.5)
    mem, tip = C(64, 18, 92), C(70, 16, 92); dk = C(36, 14, 85)
    fins = [fp.tail(cr, 5, 4, 'emarginate', bend=b * 0.6),
            fp.edge(cr, 0.46, 0.58, 3.5, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.16, 0.26, 2.5, 'rounded', up=False, lean=0.4, flut=-fl)]
    fx(fins, *[dict(col=mem, tip=tip, spots=(dk, 2, 2, 1)) for _ in range(2)], dict(col=mem, tip=tip))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.5))


# ------------------------------------------------------------------------------------------------ european bullhead 38x16
# photos (Cottus gobio; gravel brooks): a sculpin with a BROAD ROUNDED head (blunter and greyer than the fs mottled sculpin), the body
# a club tapering to a slim tail; grey-brown with 3-4 dark BANDS across the back, a pale belly; a low dark spiny dorsal (no orange
# rim), a long soft dorsal and the big fan pectorals finely barred; pelvics plain whitish.
def european_bullhead(f, md='move'):
    W, H = 38, 16
    cr = Creature(W, H)
    outline(cr, 6, 35, top=[(0, 11.6), (0.2, 10.4), (0.45, 8.8), (0.66, 7.4), (0.8, 6.8), (0.92, 7.2), (1, 9.8)],
            bot=[(0, 13.6), (0.2, 14.4), (0.4, 15), (0.9, 15), (1, 13.2)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (48, 10, 75), (58, 12, 75), (80, 8, 85)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.08, 0.86, 0.1, 0.6, 4, 3, jit=1, seed=17), dk=-2)
    for u in (0.12, 0.3, 0.5, 0.68):                                                                 # dark bands
        x = at(cr, u); V.mark([(x + k, y) for k in range(2) for y in range(cr.prof[x + k][0] + 1, ypos(cr, x + k, 0.62))], fixed=C(30, 8, 75))
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 1, C(62, 14, 80))
    b, fl = amp(f, md)
    xp = at(cr, 0.68); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 7, 4, C(64, 10, 75), rim=None, a=214, flap=fl)
    dk = C(34, 8, 75); mem, tip = C(60, 10, 75), C(68, 8, 75)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.62, 0.74, 3, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.16, 0.58, 3.5, 'rounded', lean=0.4, flut=fl),
            fp.edge(cr, 0.1, 0.34, 3, 'rounded', up=False, lean=0.4, flut=-fl)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 198), bands=(dk, 2))
    fins[1]['fx'] = dict(col=C(32, 8, 75), tip=C(40, 8, 75), rays='none', rim='none', alpha=(226, 210))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 198), bands=(dk, 2))
    fins[3]['fx'] = dict(col=C(76, 8, 85), tip=C(80, 6, 85), rays='none', rim='none', alpha=(206, 190))
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.64))


SWIM = {
    'ms_asian_swamp_eel_swim_46x12_4f.png': (asian_swamp_eel, 46, 12, 1),
    'ms_european_eel_swim_46x14_4f.png': (european_eel, 46, 14, 1),
    'ms_wels_catfish_swim_64x24_4f.png': (wels_catfish, 64, 24, 1),
}
MOVE = {
    'ms_european_weatherfish_move_46x12_4f.png': (european_weatherfish, 46, 12, 2),
    'ms_stone_loach_move_38x14_4f.png': (stone_loach, 38, 14, 2),
    'ms_european_bullhead_move_38x16_4f.png': (european_bullhead, 38, 16, 2),
}
SPECIES = {**SWIM, **MOVE}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SWIM.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
    for name, (fn, w, h, rows_) in MOVE.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
