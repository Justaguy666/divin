"""Remake v3, rocky river (rr) batch 6: insect nymphs under the stones - stonefly nymph (Perla marginata) and flat-headed
mayfly nymph (Ecdyonurus venosus).  Floor sheets (move / idle), side view, on the crus1 amphipod bones: a traced body, legs that
step, antennae that twitch.  Each its own build: the stonefly nymph LONG with WING PADS on the thorax, long antennae and TWO long
tails (cerci); the mayfly nymph FLAT with a broad head, a fringe of GILL plates along the abdomen and THREE tails.  No mouths.
Photos: iNaturalist (CC, 28 Nov 2026), Claude outputs/pipeline_study/refs_rr6 (sto_01 / _02, may_00 / _05 / _07).
usage: python remake_v3_rr6.py -> sheets in hd_paths.OUT"""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, re
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
from remake_v3_cs8 import gait
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def nymph(f, md, W, H, x0, x1, top, bot, mat, pattern, legs, ant, tails, leg_c, pads=(), gills=None):
    """legs: [(u, reach)] - each from the thorax underside out to the floor; tails: [(dx, dy)] tips from the abdomen end;
    pads: [(u0, u1)] wing pads raised 1 px on the back; gills: (u0, u1, col) a fringe along the abdomen side"""
    st, tw = gait(f, md)
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44, tail_steps=0)
    V.fill(lambda x, y, u, v: mat)
    pattern(cr, V)
    V.apply(); finish(cr)
    floor = H - 1
    for i, (u, reach) in enumerate(legs):
        x = at(cr, u); b = cr.prof[x][1]; d = st if i % 2 == 0 else -st
        kx = x + reach // 2; ky = b - 1
        for p in line((x, b), (kx, ky)) + line((kx, ky), (x + reach + d, floor)):
            if p not in cr.body: cr.extra.append((p[0], p[1], A(leg_c, 235)))
    for (u0, u1) in pads:
        for x in range(at(cr, u0), at(cr, u1) + 1): cr.extra.append((x, cr.prof[x][0] - 1, A(darken_lab(C(*mat), 8, 1))))
    if gills:
        u0, u1, gc = gills
        for x in range(at(cr, u0), at(cr, u1) + 1, 2): cr.extra.append((x, cr.prof[x][0] - 1, A(gc, 200)))
    yt = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for k, (dx, dy) in enumerate(tails):
        for p in line((cr.x0 - 1, yt), (cr.x0 + dx, yt + dy + (tw if k == 0 else 0))):
            if 0 <= p[0] < W and 0 <= p[1] < H: cr.extra.append((p[0], p[1], A(leg_c, 225)))
    t = cr.prof[cr.x1][0]
    for k, (dx, dy) in enumerate(ant):
        tip = (min(W - 1, cr.x1 + dx), max(0, t + dy - (tw if k == 0 else -tw)))
        for p in line((cr.x1, t + 1), tip):
            if 0 <= p[1] < H and 0 <= p[0] < W and p not in cr.body: cr.extra.append((p[0], p[1], A(leg_c, 215)))
    xe = at(cr, 0.93); te = cr.prof[xe][0]
    cr.extra += [(xe, te + 1, A(EYE_K))]
    return cr.render([])


# stonefly nymph 32x10 - sto_02 / _01: LONG and low, the thorax with 2 pairs of WING PADS, a rounded head; pale YELLOW with a bold
# DARK BROWN pattern on head, thorax and the abdomen segments; long antennae, TWO long tails; strong sprawled legs.
def stonefly_nymph(f, md='move'):
    def pat(cr, V):
        for u in (0.08, 0.18, 0.28, 0.38):
            x = at(cr, u); V.mark([(x, y) for y in range(cr.prof[x][0], ypos(cr, x, 0.6) + 1)], fixed=C(34, 24, 70))
        for u0, u1 in ((0.5, 0.58), (0.64, 0.72), (0.84, 0.92)):
            V.mark([(x, cr.prof[x][0] + 1) for x in range(at(cr, u0), at(cr, u1) + 1)], fixed=C(30, 22, 70))
    lc = C(56, 30, 80)
    return nymph(f, md, 32, 10, 8, 26,
                 top=[(0, 5.4), (0.2, 4.6), (0.45, 4.2), (0.7, 4.0), (0.9, 4.2), (1, 5.4)],
                 bot=[(0, 6.6), (0.2, 7.0), (0.45, 7.2), (0.7, 7.2), (0.9, 7.0), (1, 6.4)],
                 mat=(70, 40, 85), pattern=pat, legs=[(0.86, 3), (0.72, 1), (0.58, -3)],
                 ant=[(5, -4), (4, -2)], tails=[(-7, -2), (-7, 1)], leg_c=lc, pads=[(0.5, 0.58), (0.64, 0.72)])


# flat-headed mayfly nymph 26x8 - may_00 / _05 / _07: FLAT, a broad rounded head, brown with darker blotches on the back; a fringe
# of pale GILL plates along the abdomen, THREE tails; short legs.
def mayfly_nymph(f, md='move'):
    def pat(cr, V):
        V.mark(dots(cr, 0.1, 0.8, 0.0, 0.5, 3, 2, seed=601), fixed=C(26, 14, 60))
    lc = C(50, 20, 65)
    return nymph(f, md, 26, 8, 7, 21,
                 top=[(0, 4.6), (0.3, 4.0), (0.6, 3.8), (0.85, 3.6), (1, 4.2)],
                 bot=[(0, 5.6), (0.3, 5.8), (0.6, 6.0), (0.85, 6.0), (1, 5.6)],
                 mat=(44, 22, 65), pattern=pat, legs=[(0.86, 2), (0.74, 1), (0.62, -2)],
                 ant=[(3, -2)], tails=[(-6, -2), (-6, 0), (-6, 2)], leg_c=lc, gills=(0.08, 0.5, C(70, 14, 70)))


SPECIES = {
    'rr_stonefly_nymph_move_32x10_4f.png': (stonefly_nymph, 2),
    'rr_mayfly_nymph_move_26x8_4f.png': (mayfly_nymph, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        mds = ('move', 'idle', 'wave')[:rows_]
        sheet([[fn(i, md) for i in range(4)] for md in mds], w, h).save(os.path.join(out, name)); print('built', name)
