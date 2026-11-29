"""Patch #61, wide frames outside mr (29 Nov 2026): style standard 64 px, 72 only for ONE declared showpiece per biome.
ap keeps the asian arowana as its showpiece (72x32): the false gharial 72x14 -> 64x14 (same build, body 61 px instead of 69).
rl keeps the nile perch as its showpiece (72x30): the emperor cichlid 72x28 -> 64x25 (outline and fins x 0.89).
rr has one wide sheet only, the huchen (72x22): declared the rr showpiece, unchanged.
usage: python remake_v3_wide1.py -> sheets in hd_paths.OUT"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from remake_v3_ap8 import *
from remake_v3_rl5 import *


def false_gharial(f, md='move'):
    W, H = 64, 14
    st, fl = mvp(f, md)
    cr = Creature(W, H)
    outline(cr, 1, 62, top=[(0, 9.0), (0.12, 7.6), (0.25, 6.2), (0.38, 4.8), (0.5, 4.0), (0.6, 4.0), (0.7, 4.6), (0.78, 5.2),
                            (0.81, 5.0), (0.84, 6.4), (0.9, 7.2), (1, 7.6)],
            bot=[(0, 9.4), (0.2, 9.9), (0.3, 10.5), (0.4, 10.9), (0.65, 10.9), (0.74, 10.3), (0.8, 9.6), (0.84, 9.0), (0.92, 8.8),
                 (1, 8.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4, tail_steps=0)
    back, flank = (40, 26, 50), (46, 24, 55)                                                       # no pale belly band (Khoi: no gloss band)
    V.fill(lambda x, y, u, v: back if v < 0.45 else flank)
    for i, u in enumerate((0.04, 0.11, 0.18, 0.25, 0.32, 0.4, 0.48, 0.56, 0.64, 0.72)):              # dark crossbands, broken below
        x = at(cr, u); V.mark([(x + dx, y) for dx in (0, 1) for y in range(cr.prof[x + dx][0] + 1, ypos(cr, x + dx, 0.5 + 0.1 * (i % 2)))
                               if (dx + y) % 3], fixed=C(26, 14, 50))
    for u in (0.86, 0.9): x = at(cr, u); V.mark([(x, ypos(cr, x, 0.3))], fixed=C(24, 12, 50))                 # head spots
    V.apply(); finish(cr)
    dk = A(C(22, 10, 50))
    for x in range(at(cr, 0.4), at(cr, 0.76), 2): cr.extra.append((x, cr.prof[x][0] - 1, dk))       # back scutes
    for x in range(at(cr, 0.02), at(cr, 0.4), 2): cr.extra.append((x, cr.prof[x][0] - 1, dk))       # tail crest
    xe = at(cr, 0.8); te = cr.prof[xe][0]
    cr.extra += [(xe, te - 1, A(C(36, 20, 50))), (xe + 1, te - 1, A(C(36, 20, 50)))]                  # raised eye bump
    cr.eye = (xe, te, C(70, 50, 90))
    cr.extra.append((cr.x1, cr.prof[cr.x1][0] - 1, A(C(36, 20, 50))))                                  # nostril bump at the tip
    im = cr.render([])
    key = 'ABAC'[f] if md == 'move' else 'A'
    lp = {'n': C(26, 12, 50), 'l': C(46, 22, 55), 'u': C(36, 18, 52), 'k': C(32, 16, 50), 'B': C(18, 8, 50)}
    legs = leg(HIND4, at(cr, 0.38), 10, lp, OFF4['hind'][key]) + leg(FRONT4, at(cr, 0.68), 10, lp, OFF4['front'][key])
    px = im.load()
    for x, y, c in legs:
        if 0 <= x < W and 0 <= y < H: px[x, y] = A(c)
    if md != 'move' and fl:                                                                          # idle: the tail tip flicks up
        col = {}
        for x in range(0, at(cr, 0.06)):
            for y in range(H): col[(x, y)] = px[x, y]; px[x, y] = (0, 0, 0, 0)
        for (x, y), c in col.items():
            if c[3] and 0 <= y - fl < H: px[x, y - fl] = c
    return im


SPECIES = {
    'ap_amboina_box_turtle_move_36x17_4f.png': (amboina_box_turtle, 36, 17, 2),
    'ap_false_gharial_move_72x14_4f.png': (false_gharial, 72, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)


def emperor_cichlid(f):
    W, H = 64, 25
    cr = Creature(W, H)
    outline(cr, 10, 61, top=[(0, 10.32), (0.09, 8.01), (0.26, 6.76), (0.43, 7.12), (0.61, 8.37), (0.78, 10.32), (0.9, 12.28), (0.97, 14.24), (1, 15.31)],
            bot=[(0, 14.77), (0.09, 16.73), (0.26, 18.51), (0.43, 18.87), (0.61, 18.87), (0.78, 18.69), (0.9, 18.16), (0.97, 17.27), (1, 16.55)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 40, 100))
    for u in (0.1, 0.24, 0.38, 0.52): V.mark(slant(cr, u, 1.2, 0.8, 0.0, 0.45), dk=-3)                # faint saddles
    for u in (0.18, 0.34, 0.5): x = at(cr, u); V.mark([(x + dx, ypos(cr, x + dx, 0.5) + dy) for dx in range(2) for dy in range(2)], fixed=C(30, 12, 90))
    V.mark(dots(cr, 0.68, 0.96, 0.3, 0.9, 3, 2, jit=1, seed=55), fixed=C(64, 16, 240))               # blue-grey speckles on the head
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.34, C(64, 30, 95))
    fins = mbuna_fins(cr, f, spiny=(0.34, 0.78), soft=(0.04, 0.36), h=(3.5, 5.5), anal=(0.06, 0.3, 4.5), tail=(7, 6, 'truncate'), valley=0.9)
    yl = C(70, 44, 95)
    fx(fins, *[dict(col=yl, tip=C(74, 40, 95), alpha=(230, 214))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.62))


# Nile perch 72x30 - lat_06 / _02 / _05: a huge perch, L/D ~3, DEEPEST behind the head (0.55) and the forehead CONCAVE down to a
# pointed snout; big eyes; silver with a blue-grey back; a spiny first dorsal joined low to a rounded soft dorsal, a ROUNDED tail.


SPECIES = {'ap_false_gharial_move_64x14_4f.png': (false_gharial, 2), 'rl_emperor_cichlid_swim_64x25_4f.png': (emperor_cichlid, 1)}
RENAMED = {'ap_false_gharial_move_72x14_4f.png': 'ap_false_gharial_move_64x14_4f.png', 'rl_emperor_cichlid_swim_72x28_4f.png': 'rl_emperor_cichlid_swim_64x25_4f.png'}

if __name__ == '__main__':
    import re
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        if rows_ == 1: sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name))
        else: sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name))
        print('built', name)
