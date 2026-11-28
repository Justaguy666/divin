"""Remake v3, cold seep batch 5 (bottom fish, 'move' sheets: rows move + idle, the lowest pixel on the last row): blob sculpin,
bigfin eelpout, seep (snubnose) eelpout, pink sea toad, thorny skate.  Rendering: volume.py; fins by paired.py (floor=True), fan
pectorals by finkit.pectoral_over, eelpout folds by ms5.ripple (static body, the folds ripple).  Bodies TRACED from photos (rule A),
each its own build and different from the approved floor fish: the blob sculpin a soft PALE TADPOLE with a huge round head and big
pale fan pectorals (not the slim sp snailfish); the bigfin eelpout long and TAPERING to a point, brown-bluish, fins EDGED BLACK, a
big round pectoral; the seep eelpout STOUT with a BULB head, uniform dark brown, the head and pectoral darker, the belly bluish; the
sea toad a PINK prickly GLOBE propped on arm-like pectorals; the thorny skate a ROUNDED disc arching high in the middle (not the cw
thornback wedge), brown with dark spots, a row of FEW BIG hooked THORNS; its body stays still and only the disc edge undulates
(rule J).  No mouths (rule G).
Photos: Wikimedia Commons - NOAA CBNMS / Okeanos / MBARI, Canadian Museum of Nature, Zugmayer 1912, Fishes of the NE Atlantic;
AFSC RACE key and Wikipedia for the eelpout colours (26 Nov 2026); refs in Claude outputs/pipeline_study/refs_sp5.
usage: python remake_v3_sp5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import pectoral_over
from remake_v3_fs2 import fx
from remake_v3_fs4 import mixed_edge
from remake_v3_cs7 import amp
from remake_v3_ms5 import ripple
from remake_v3_sp1 import paint

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def _floor(im):
    W, H = im.size; bb = im.getbbox()
    if bb and bb[3] < H:
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(im, (0, H - bb[3])); return out
    return im


def fan(cr, xp, yp, R, a0, a1, col, rim, fl=0.0, ray=None):
    """a rounded pectoral FAN spread back and down from (xp, yp) - drawn over the body and out past the belly so the silhouette
    shows it (Khoi 26 Nov: the fans hidden inside the body read as nothing); angles in rad from 'straight back' towards 'down'"""
    a0 += 0.08 * fl; a1 += 0.08 * fl
    for x in range(int(xp - R - 1), xp + 1):
        for y in range(yp, cr.h):
            dx, dy = xp - x, y - yp; r = math.hypot(dx, dy); ang = math.atan2(dy, max(dx, 0.01))
            if r <= R and a0 <= ang <= a1:
                edge = r > R - 1 or ang < a0 + 0.12 or ang > a1 - 0.12
                c = rim if edge else (ray if (ray and int(round(ang * 6)) % 2 == 0 and r > 2) else col)
                cr.extra.append((x, y, A(c, 235)))


def fd(col, tip, **kw):
    d = dict(col=col, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(215, 195)); d.update(kw); return d


# ------------------------------------------------------------------------------------------------ blob sculpin 48x20
# photos (Psychrolutes phrictus; NOAA CBNMS, MBARI): a soft gelatinous TADPOLE resting on the mud - a HUGE ROUND head (about half the
# length), the body tapering behind to a small tail; PALE pinkish GREY with fine dark specks, the skin loose and prickly; big PALE
# rounded FAN pectorals spread at the sides, small pelvics; a low dorsal and anal along the tail; a small dark eye.
def blob_sculpin(f, md='move'):
    W, H = 48, 20
    cr = Creature(W, H)
    outline(cr, 6, 44, top=[(0, 9.6), (0.25, 8.6), (0.5, 5.6), (0.68, 2.8), (0.82, 2.2), (0.93, 3.2), (1, 6.6)],
            bot=[(0, 11.2), (0.25, 12.2), (0.5, 13.6), (0.7, 14.6), (0.86, 14.8), (0.96, 13.8), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (80, 10, 20) if mixed_edge(x, y, u, v, 0.74) else (70, 12, 10))
    V.mark(dots(cr, 0.2, 0.98, 0.05, 0.85, 3, 2, jit=1, seed=351), dk=-3)                             # fine dark specks
    V.mark(dots(cr, 0.55, 0.95, 0.1, 0.6, 5, 3, jit=1, seed=352), dk=2)                              # loose prickly skin
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, ypos(cr, xe, 0.34), C(48, 16, 260))
    b, fl = amp(f, md)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.04, 0.5, 3.5, 'low', lean=0.4, flut=fl * 0.6),
            fp.edge(cr, 0.04, 0.4, 3, 'low', up=False, lean=0.4, flut=-fl * 0.6)]
    fx(fins, *[fd(C(66, 12, 15), C(74, 10, 15), alpha=(210, 185))] * 3)
    xp = at(cr, 0.7); yp = cr.prof[xp][1] - 3                                                      # the big pale fan, down to the mud
    a0, a1 = -0.5 + 0.06 * fl, 1.05 + 0.06 * fl
    for x in range(xp - 12, xp + 1):
        for y in range(yp - 6, H):
            dx, dy = xp - x, y - yp; r = math.hypot(dx, dy); ang = math.atan2(dy, max(dx, 0.01))
            if r <= 9.6 and a0 <= ang <= a1:
                edge = r > 8.6 or ang < a0 + 0.12 or ang > a1 - 0.12
                ray = (int(round(ang * 6)) % 2 == 0) and r > 2
                cr.extra.append((x, y, A(C(66, 10, 20) if edge else (C(80, 8, 20) if ray else C(88, 6, 20)), 235)))
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.7)))


# ------------------------------------------------------------------------------------------------ bigfin eelpout 44x14
# photos / key (Lycodes cortezianus; NOAA SWFSC, AFSC RACE key; the Lycodes build from the FMIB plates): LONG, deepest at the
# pectoral and TAPERING evenly to a POINTED tail; BROWN to blue-black, no bars; the dorsal and anal run back into the tail as one
# fold, EDGED BLACK; a LARGE ROUNDED pectoral (its name); a broad head, the eye high; tiny pelvics.  Lies on the mud: static body,
# the fold ripples.
def bigfin_eelpout(f, md='move'):
    W, H = 44, 14
    cr = Creature(W, H)
    outline(cr, 3, 41, top=[(0, 8.8), (0.2, 8.4), (0.45, 7), (0.7, 5.6), (0.86, 5.2), (0.96, 6), (1, 7.8)],
            bot=[(0, 9.2), (0.2, 9.8), (0.45, 10.8), (0.72, 11.4), (0.9, 11.2), (1, 9.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (42, 12, 60) if v > 0.8 else (36, 14, 62))
    V.apply(); finish(cr)
    xe = at(cr, 0.93); cr.eye = (xe, cr.prof[xe][0] + 1, C(52, 16, 80))
    k = 1.0 if md == 'move' else 0.5
    fins = [ripple(cr, f, 0.08, 0.68, 1.8, 0.6 * k, waves=2.2),
            ripple(cr, f, 0.08, 0.52, 1.6, 0.6 * k, waves=2.2, up=False, lag=0.8)]
    fx(fins, *[fd(C(42, 12, 62), C(16, 6, 60), rays='none', alpha=(225, 210))] * 2)
    fan(cr, at(cr, 0.8), ypos(cr, at(cr, 0.8), 0.6), 5.4, 0.35, 1.75, C(50, 12, 62), C(14, 6, 60), amp(f, md)[1] * k)
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False)))


# ------------------------------------------------------------------------------------------------ seep (snubnose) eelpout 46x14
# photos / description (Pachycara bulbiceps; Canadian Museum of Nature specimen, Zugmayer 1912 plate VI, Anderson & Peden 1988): a
# STOUT eelpout with a BULB-shaped, blunt head and a thick body of even depth that tapers only in the last third; UNIFORM DARK
# BROWN, the head and the long, wide, rounded pectoral darker, the belly BLUISH; no pelvics; the dorsal and anal one low fold round
# the tail.  Static body, the fold ripples.
def seep_eelpout(f, md='move'):
    W, H = 46, 14
    cr = Creature(W, H)
    outline(cr, 3, 43, top=[(0, 8.6), (0.25, 7.6), (0.5, 6.8), (0.76, 6.6), (0.82, 4.6), (0.9, 3.6), (0.97, 4.2), (1, 6.4)],
            bot=[(0, 9.4), (0.25, 10.4), (0.5, 11), (0.76, 11.2), (0.86, 12), (0.95, 11.8), (1, 9.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (36, 12, 250) if v > 0.84 else ((26, 14, 50) if u > 0.84 else (32, 18, 55)))
    V.apply(); finish(cr)
    xe = at(cr, 0.94); cr.eye = (xe, cr.prof[xe][0] + 2, C(46, 24, 250))
    k = 1.0 if md == 'move' else 0.5
    fins = [ripple(cr, f, 0.0, 0.62, 1.6, 0.6 * k, waves=1.8),
            ripple(cr, f, 0.0, 0.5, 1.4, 0.6 * k, waves=1.8, up=False, lag=0.8)]
    fx(fins, *[fd(C(34, 16, 55), C(40, 14, 55), rays='none', alpha=(220, 200))] * 2)
    fan(cr, at(cr, 0.8), ypos(cr, at(cr, 0.8), 0.62), 6.4, 0.25, 1.55, C(24, 14, 50), C(46, 14, 55), amp(f, md)[1] * k)
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False)))


# ------------------------------------------------------------------------------------------------ pink sea toad 32x20
# photos (Chaunacops coloratus; NOAA Okeanos 2016, MBARI): a loose, flabby, round GLOBE - big head, short body, a small fan tail;
# PINK to rosy red, the skin PRICKLY with tiny spinules and dotted with pale sensory pores; a small eye high on the head; it props
# itself on ARM-LIKE PECTORALS and the pelvics on the floor and 'walks'; a low soft dorsal on the rear of the back.
def pink_sea_toad(f, md='move'):
    W, H = 32, 20
    cr = Creature(W, H)
    outline(cr, 6, 29, top=[(0, 10.6), (0.2, 9.4), (0.45, 6), (0.65, 4.2), (0.82, 4.2), (0.94, 5.8), (1, 9)],
            bot=[(0, 12.4), (0.2, 13.4), (0.45, 15.4), (0.65, 16.2), (0.85, 15.8), (0.96, 14.4), (1, 12.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (70, 30, 10) if mixed_edge(x, y, u, v, 0.76) else (58, 40, 15))
    V.mark(dots(cr, 0.1, 0.96, 0.05, 0.8, 3, 2, jit=1, seed=353), dk=-2)                             # spinules
    V.mark(dots(cr, 0.3, 0.95, 0.15, 0.7, 5, 4, jit=1, seed=354), fixed=C(82, 14, 20))              # pale pores
    V.apply(); finish(cr)
    xe = at(cr, 0.86); cr.eye = (xe, cr.prof[xe][0] + 2, C(48, 20, 260))
    b, fl = amp(f, md)
    fins = [fp.tail(cr, 4, 4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.12, 0.34, 3, 'rounded', lean=0.5, flut=fl * 0.6),
            fp.edge(cr, 0.1, 0.26, 2, 'rounded', up=False, lean=0.5, flut=-fl * 0.6)]
    fx(fins, *[fd(C(56, 42, 15), C(64, 38, 15))] * 3)
    st = ([0, 1, 0, -1] if md == 'move' else [0, 0, 0, 0])[f]
    arm = A(C(54, 40, 15)); dark = A(C(42, 36, 15))
    xa = at(cr, 0.56); ya = cr.prof[xa][1]                                                           # the arm-like pectoral, joined
    for k in range(0, 4):
        x = xa + (k + 1) // 2 + (st if k >= 2 else 0)
        cr.extra += [(x, ya - 1 + k, arm), (x + 1, ya - 1 + k, dark)]
    cr.extra += [(xa + 1 + st, ya + 3, dark), (xa + 3 + st, ya + 3, dark), (xa + 2 + st, ya + 3, arm)]   # the fin tip spread on the mud
    xv = at(cr, 0.74); yv = cr.prof[xv][1]                                                           # the pelvics under the head
    for k in range(0, 4): cr.extra.append((xv + (k // 2) - (st if k >= 2 else 0), yv - 1 + k, dark))
    return _floor(cr.render(paired(cr, fins, f, floor=True, pelvic=False, pect=False)))


# ------------------------------------------------------------------------------------------------ thorny skate 52x14
# photos (Amblyraja radiata; Fishes of the NE Atlantic plate, NOAA, Swedish NHM): a ROUNDED, heart-shaped disc with a SHORT blunt
# snout, seen side-on as a low lens ARCHING HIGHEST in the middle; BROWN with scattered DARK SPOTS and a few pale ones, a pale under
# rim; a single row of FEW, BIG, HOOKED THORNS down the middle of the back and on along the tail; a thick tail, shorter than the
# disc, with two small dorsals near the end.  Body still, only the disc edge undulates (rule J).
def thorny_skate(f, md='move'):
    W, H = 52, 14
    floor = H - 3
    x0, x1, xc = 20, 50, 36
    pal = dict(ol=C(26, 18, 60), lit=C(56, 22, 65), base=C(46, 22, 60), deep=C(38, 20, 58), under=C(72, 8, 70), edge=C(34, 16, 58))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); px = im.load()

    def put(x, y, c, a=255):
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c, a)
    ph = ([0, 1, 0, -1] if md == 'move' else [0, 0.5, 0, -0.5])[f] * math.pi / 2
    sway = ([0, 1, 0, -1] if md == 'move' else [0, 0, 1, 0])[f]
    tops = {}
    for x in range(x0, x1 + 1):                                                                      # a dome: rounded, highest mid-disc
        r = (x - xc) / ((x1 - xc) if x >= xc else (xc - x0))
        h = 6.4 * (1 - abs(r) ** 1.8) ** 1.6 * (1 - 0.2 * max(r, 0))
        ty = int(round(floor - 1.2 - h)); by = floor if abs(r) < 0.7 else floor - 1
        tops[x] = ty
        for y in range(ty, by + 1):
            c = pal['ol'] if y == ty else pal['lit'] if y == ty + 1 else pal['edge'] if y == by else pal['under'] if y == by - 1 else (pal['base'] if y < ty + (by - ty) * 0.55 else pal['deep'])
            put(x, y, c)
        env = min(1.0, (x - x0) / 4.0, (x1 - x) / 4.0)                                              # the undulating disc edge
        n = int(round(max(0.0, env) * (1 + math.sin(2 * math.pi * (x - x0) / 12.0 + ph))))
        if n > 0 and by - ty > 1:
            for y in range(by + 1, by + n + 1): put(x, y, pal['under'])
    put(x1 + 1, floor - 1, pal['ol']); put(x1 + 1, floor, pal['ol'])                                 # the short blunt snout
    random.seed(355)
    for _ in range(14):                                                                              # dark spots, a few pale
        x = random.randint(x0 + 3, x1 - 3); y = tops[x] + random.randint(2, max(2, floor - tops[x] - 2))
        put(x, y, C(24, 16, 55) if random.random() < 0.75 else C(70, 14, 70))
    for x in (24, 29, 34, 39):                                                                       # few BIG hooked thorns
        put(x, tops[x] - 1, C(80, 10, 80)); put(x, tops[x] - 2, C(80, 10, 80)); put(x + 1, tops[x] - 2, C(70, 10, 80))
    xe = 43; put(xe, tops[xe] + 1, EYE_K); put(xe, tops[xe], C(80, 10, 80))
    for x in range(x0 + 2, 5, -1):                                                                   # the thick thorny tail
        t = max(0.0, (x0 - x) / (x0 - 6))
        y = int(round(floor - 2 - (1 + sway) * t ** 1.5)); th = 3 if x > x0 - 4 else (2 if x > 10 else 1)
        for d in range(th): put(x, y + d, pal['base'] if d == 0 else pal['deep'])
        if x % 4 == 1: put(x, y - 1, C(80, 10, 80))
    for xx in (13, 9):                                                                               # two small dorsals near the end
        y = int(round(floor - 2 - (1 + sway) * ((x0 - xx) / (x0 - 6)) ** 1.5))
        put(xx, y - 1, pal['base'], 225); put(xx - 1, y - 1, pal['base'], 225); put(xx, y - 2, pal['base'], 205)
    y = int(round(floor - 2 - (1 + sway))); put(5, y, pal['base'], 220); put(4, y, pal['base'], 200)
    return _floor(im)


SPECIES = {
    'sp_blob_sculpin_move_48x20_4f.png': (blob_sculpin, 48, 20, 2),
    'sp_bigfin_eelpout_move_44x14_4f.png': (bigfin_eelpout, 44, 14, 2),
    'sp_seep_eelpout_move_46x14_4f.png': (seep_eelpout, 46, 14, 2),
    'sp_pink_sea_toad_move_32x20_4f.png': (pink_sea_toad, 32, 20, 2),
    'sp_thorny_skate_move_52x14_4f.png': (thorny_skate, 52, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
