"""Remake v3, asian peat swamp (ap) batch 8: the reptiles - Amboina box turtle (Cuora amboinensis) and false gharial (Tomistoma
schlegelii, showpiece).  Floor sheets (move + idle).  The turtle on the approved crawl_turtle (cs8: a traced shell dome, a
hand-placed head / neck, short near legs, the tail), the gharial on the approved by alligator bones (one traced silhouette,
salamander-style walking legs).  Each its own build: the box turtle with a HIGH, smooth, glossy near-black DOME (taller than the
ms pond turtle, no spots) and a black head with two bright YELLOW stripes; the false gharial with a very LONG SLENDER snout
(nothing like the by alligator's broad U-snout), a reddish-brown body with dark CROSSBANDS on the back and tail.  No mouths
(rule G: the gharial's jaws are drawn closed, no teeth).  Photos: iNaturalist (CC, 28 Nov 2026), refs in
Claude outputs/pipeline_study/refs_ap8.
usage: python remake_v3_ap8.py -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
from remake_v3_cs8 import turtle_shell, crawl_turtle, down
from remake_v3_fs2 import vbar
from remake_v3_by6 import leg, mvp, FRONT4, HIND4, OFF4

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# ------------------------------------------------------------------------------------------------ Amboina box turtle 36x17
# cuo_01 / _07 / _08 (Cuora amboinensis): a HIGH, smooth, rounded DOME, glossy near-black to dark olive, the scute seams faint; a
# yellowish plastron edge; the HEAD black on top with two bright YELLOW stripes, one over the eye and one along the jaw; grey legs.
AMB = {'K': C(18, 8, 90), 'D': C(28, 10, 90), 'M': C(38, 10, 90), 'L': C(48, 10, 90), 'Y': C(80, 56, 95), 'J': C(70, 44, 90),
       'E': EYE_W, 'B': EYE_K, 'C': C(16, 6, 90), 'S': C(30, 8, 90)}
AMB_HEAD = ["......KKKK..",
            "....KKKKKKK.",
            "KKKKYYYYEYYK",
            "MMMMKKKKBKKK",
            "DDDDJJJJJJK."]


def amboina_box_turtle(f, md='move'):
    W, H = 36, 17

    def shell():
        return turtle_shell(W, H, (5, 27, down([(0, 10.2), (0.1, 7.0), (0.25, 4.2), (0.45, 2.6), (0.6, 2.4), (0.75, 3.4), (0.87, 5.4),
                                               (0.96, 8.0), (1, 9.6)], 2),
                                   down([(0, 10), (0.12, 10.5), (0.3, 11.2), (0.5, 11.5), (0.7, 11.4), (0.88, 10.8), (1, 10)], 2)),
                            ((24, 8, 95), (62, 34, 88)), seams=((0.32, -1), (0.54, 0), (0.76, 1)), plastron_band=True)
    tail = [(4, 13, 'M'), (3, 14, 'D')]
    return crawl_turtle(f, md, W, H, AMB, AMB_HEAD, (24, 9), (20, 14), (6, 14), tail, shell)


# ------------------------------------------------------------------------------------------------ false gharial 72x14 (showpiece)
# tom_09 / _06 / _01 (Tomistoma schlegelii): a long crocodilian, HIGH over the shoulders and hips, the tail nearly half the length;
# the head with raised eyes and a very LONG, SLENDER, straight SNOUT (about two thirds of the head); REDDISH-BROWN above with dark
# brown CROSSBANDS on the back and tail and spots on the head, a pale cream belly; bony scutes, a double crest on the tail.
def false_gharial(f, md='move'):
    W, H = 72, 14
    st, fl = mvp(f, md)
    cr = Creature(W, H)
    outline(cr, 1, 70, top=[(0, 9.0), (0.12, 7.6), (0.25, 6.2), (0.38, 4.8), (0.5, 4.0), (0.6, 4.0), (0.7, 4.6), (0.78, 5.2),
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
