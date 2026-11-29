"""Remake v3, rift lake (rl) batch 7: the catfish and the spiny eel - cuckoo catfish (Synodontis multipunctatus), Synodontis
petricola, African spiny eel (Mastacembelus ellipsifer).  Traced from side-view photos (Khoi 28 Nov: measure, keep level).  The
two squeakers differ in BUILD: multipunctatus LONGER with a tall spined dorsal and a deeply forked tail, cream with LARGE black
spots; petricola STUBBY and deeper-headed with SMALL dense spots.  Both: a big adipose fin, three pairs of barbels, white-edged
black fins.  The spiny eel (a fish, not a snake): long, tan with a dark NET of blotches, a pointed proboscis, the body still and
the folds rippling (house eel rule) - unlike the ap peacock eel (eye-spots, plain flank).  No mouths (rule G).
Photos: iNaturalist (CC, 28 Nov 2026), refs_rl7.
usage: python remake_v3_rl7.py  -> sheets in hd_paths.OUT"""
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
from remake_v3_fs1 import eye_at, line_at
from remake_v3_fs2 import fx
from remake_v3_ms5 import ripple

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def squeaker(f, W, H, x0, x1, top, bot, spot, dors_h, tail, seed):
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (74, 22, 85) if v < 0.75 else (82, 14, 88))
    rnd = random.Random(seed); sp = []
    for x in range(cr.x0 + 1, cr.x1 - 1, spot[0]):
        t, b = cr.prof[x]
        for y in range(t + 1, b - 1, spot[0]):
            if rnd.random() < 0.8:
                xx, yy = x + rnd.randint(0, 1), y + rnd.randint(0, 1)
                sp += [(xx + dx, yy + dy) for dx in range(spot[1]) for dy in range(spot[1])]
    V.mark(sp, fixed=C(16, 6, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(70, 16, 85))
    t, bb = cr.prof[cr.x1]
    for (r, pts) in (((cr.x1 + 1, t + 2), [(2, 1), (3, 2)]), ((cr.x1 - 1, bb), [(1, 2), (2, 3)]), ((cr.x1 - 3, bb), [(0, 2), (0, 3)])):
        barbel(cr, r, pts, C(78, 10, 85), sway=FL[f] * 0.5)
    b = BEND[f]; bk, wh = C(18, 6, 70), C(90, 6, 85)
    fins = [fp.tail(cr, tail[0], tail[1], 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.58, 0.72, dors_h, 'triangle', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.3, 2.5, 'rounded', lean=0.3, flut=FL[f] * 0.3),                       # adipose
            fp.edge(cr, 0.12, 0.28, 3, 'rounded', up=False, lean=0.4, flut=-FL[f])]
    fx(fins, dict(col=bk, tip=wh, tip_from=0.8, alpha=(236, 222)), dict(col=bk, tip=wh, tip_from=0.8, alpha=(236, 222)),
       dict(col=C(74, 20, 85), tip=C(74, 20, 85), rays='none', alpha=(232, 216)), dict(col=bk, tip=wh, tip_from=0.8, alpha=(236, 222)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


# cuckoo catfish 42x22 - smu_00 / _01 / _02: LONGER, L/D ~3.6, a high back sloping to a pointed snout, a TALL spined dorsal, a deeply
# FORKED tail; cream-yellow with LARGE black spots, a pale belly; black fins edged white.
def cuckoo_catfish(f):
    return squeaker(f, 42, 22, 8, 36, top=[(0, 10.2), (0.15, 9.2), (0.4, 7.8), (0.6, 7.0), (0.74, 7.0), (0.86, 7.8), (0.95, 9.4), (1, 10.8)],
                    bot=[(0, 12.0), (0.15, 13.0), (0.4, 14.4), (0.6, 14.6), (0.8, 14.2), (0.93, 13.2), (1, 12.2)],
                    spot=(3, 2), dors_h=6, tail=(7, 6), seed=71)


# Synodontis petricola 34x20 - spe_00 / _01: STUBBY, L/D ~2.9, a deeper, blunter head; cream with SMALL dense black spots; black fins
# edged white, a forked tail.
def petricola(f):
    return squeaker(f, 34, 20, 7, 28, top=[(0, 9.4), (0.15, 8.2), (0.4, 6.8), (0.6, 6.2), (0.76, 6.2), (0.88, 6.8), (0.96, 8.2), (1, 9.8)],
                    bot=[(0, 11.2), (0.15, 12.4), (0.4, 13.8), (0.6, 14.2), (0.8, 14.0), (0.93, 13.0), (1, 11.8)],
                    spot=(2, 1), dors_h=5, tail=(6, 5), seed=72)


# African spiny eel 56x14 - mas_00 / _02 / _04: LONG, L/D ~10, the body even and tapering at both ends; TAN-yellow with a dark brown
# NET of blotches and saddles; a pointed fleshy PROBOSCIS; a row of tiny dorsal spines, then soft dorsal and anal folds joined to the
# small tail.
def spiny_eel(f):
    W, H = 56, 16
    cr = Creature(W, H)
    outline(cr, 5, 52, top=[(0, 7.4), (0.15, 6.4), (0.4, 5.6), (0.6, 5.6), (0.8, 6.0), (0.92, 6.8), (1, 7.6)],
            bot=[(0, 8.8), (0.15, 9.8), (0.4, 10.6), (0.6, 10.6), (0.8, 10.0), (0.92, 9.0), (1, 8.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (68, 34, 85))
    rnd = random.Random(73); net = []
    for k in range(16):
        x = at(cr, 0.04 + 0.058 * k); v0 = (0.0, 0.4)[k % 2]
        net += [(x + dx, ypos(cr, x + dx, v0) + dy) for dx in range(2) for dy in range(rnd.choice((2, 3)))]
    V.mark(net, fixed=C(32, 16, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.93, 0.4, C(60, 24, 80))
    for u in (0.5, 0.56, 0.62, 0.68, 0.74, 0.8):
        x = at(cr, u); cr.extra.append((x, cr.prof[x][0] - 1, A(C(34, 16, 70), 230)))
    b = BEND[f]; fin = C(58, 26, 80)
    fins = [fp.tail(cr, 3, 2.5, 'rounded', bend=b * 0.4),
            ripple(cr, f, 0.02, 0.45, 2.5, 0.8, waves=1.5, up=True),
            ripple(cr, f, 0.02, 0.42, 2.5, 0.8, waves=1.5, up=False, lag=0.6)]
    fx(fins, *[dict(col=fin, tip=C(62, 24, 80), alpha=(216, 198))] * 3)
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.86, pect_v=0.6))


SPECIES = {
    'rl_synodontis_multipunctatus_swim_42x22_4f.png': (cuckoo_catfish, 42, 22, 1),
    'rl_synodontis_petricola_swim_34x20_4f.png': (petricola, 34, 20, 1),
    'rl_spiny_eel_swim_56x16_4f.png': (spiny_eel, 56, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
