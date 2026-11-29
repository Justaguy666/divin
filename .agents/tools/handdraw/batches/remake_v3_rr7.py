"""Remake v3, rocky river (rr) batch 7 - replacements (Khoi, 29 Nov 2026): the pearl mussel (no mussels in the game), the mayfly
and stonefly nymphs (no insects) and gammarus (too small a crustacean) leave the roster; in come the freshwater blenny (Salaria
fluviatilis), the round goby (Neogobius melanostomus), the zander (Sander lucioperca) and the Balkan terrapin (Mauremys rivulata).
Same house build as rr1-rr5 (Vol shading, finpoly fins, paired fins, no mouths - rule G, no back highlight).  Each its own BUILD:
the blenny long and low with a blunt steep forehead, a brow cirrus and ONE long dorsal; the goby a big deep-cheeked head, TWO
dorsals - the first with the black rear spot - and the pelvic disc; the zander long and pointed with a spiny first dorsal dotted
black, faint dark saddles and a forked tail; the terrapin a low smooth dark-olive shell and a yellow-striped neck.
Photos: Wikimedia Commons (CC, 29 Nov 2026), Claude outputs/pipeline_study/refs_patch.
usage: python remake_v3_rr7.py  -> sheets in hd_paths.OUT"""
import sys, os, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_cs8 import turtle_shell, crawl_turtle, down
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)
inside = lambda cr, p: p[0] in cr.prof and cr.prof[p[0]][0] < p[1] < cr.prof[p[0]][1]          # a mark stays off the outline


# freshwater blenny 40x14 - blenny_0 / _2: LONG and LOW (L/D ~5), a blunt rounded head with a steep forehead and the eye set high,
# a small cirrus over the eye; olive-grey with irregular DARK BLOTCH BARS on the upper flank, a paler belly; ONE long dorsal from
# the nape to the tail, a long anal, a rounded tail, a big round pectoral.
def blenny(f):
    W, H = 40, 14
    cr = Creature(W, H)
    outline(cr, 6, 37, top=[(0, 6.2), (0.2, 5.4), (0.5, 4.8), (0.78, 4.6), (0.9, 4.9), (0.96, 5.8), (1, 7.0)],
            bot=[(0, 8.0), (0.2, 9.0), (0.5, 9.8), (0.78, 9.8), (0.92, 9.2), (1, 8.2)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (58, 14, 105) if v < 0.66 else (74, 8, 90))
    rnd = random.Random(701); bl = []
    for k, u in enumerate((0.1, 0.24, 0.38, 0.52, 0.66, 0.8)):
        x = at(cr, u); w = 2 if k % 2 else 3
        for dx in range(w):
            for v in (0.12, 0.25, 0.38, 0.5):
                if rnd.random() < 0.85: bl.append((x + dx, ypos(cr, x + dx, v)))
    V.mark([p for p in bl if inside(cr, p)], fixed=C(34, 12, 100))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.28, C(54, 14, 100))
    ex, ey, _ = cr.eye; cr.extra += [(ex, ey - 2, A(C(46, 14, 100))), (ex + 1, ey - 3, A(C(46, 14, 100)))]   # the brow cirrus
    b = BEND[f]; m = C(60, 12, 100)
    fins = [fp.tail(cr, 4, 3, 'rounded', bend=b), fp.edge(cr, 0.06, 0.86, 2.5, 'rounded', lean=0.3, flut=FL[f] * 0.5),
            fp.edge(cr, 0.06, 0.48, 2, 'rounded', up=False, lean=0.3, flut=-FL[f] * 0.5), fp.blade(cr, 0.8, 4, width=3, angle=60, flut=FL[f])]
    fx(fins, *[dict(col=m, tip=C(66, 10, 100), spots=(C(38, 12, 100), 2, 2, 1), alpha=(222, 204))] * 4)
    return cr.render(paired(cr, fins, f, pelvic_u=0.84))


# round goby 40x16 - roundgoby_1 / _2: a BIG HEAD with full rounded cheeks, the body tapering to the tail (L/D ~4); sandy olive-brown
# MOTTLED with darker blotches, a pale belly; TWO dorsals - the first rounded with a BLACK SPOT at its rear - the second long; the
# pelvics fused into a disc under the chest; a rounded tail.
def round_goby(f):
    W, H = 40, 16
    cr = Creature(W, H)
    outline(cr, 6, 37, top=[(0, 7.2), (0.2, 6.4), (0.45, 5.4), (0.68, 4.6), (0.84, 4.5), (0.94, 5.4), (1, 7.0)],
            bot=[(0, 9.0), (0.2, 10.0), (0.45, 11.0), (0.68, 11.8), (0.84, 11.8), (0.95, 10.6), (1, 8.6)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (60, 18, 80) if v < 0.7 else (80, 10, 85))
    rnd = random.Random(702); mo = []
    for k in range(11):
        x = at(cr, 0.06 + 0.075 * k); v = rnd.choice((0.2, 0.35, 0.5)); w = rnd.choice((2, 2, 3))
        mo += [(x + dx, ypos(cr, x + dx, v) + dy) for dx in range(w) for dy in range(2)]
    V.mark([p for p in mo if inside(cr, p) and p[0] <= cr.x1 - 3], fixed=C(40, 18, 75))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.26, C(56, 16, 80))
    b = BEND[f]; m = C(62, 18, 80)
    d1 = fp.edge(cr, 0.58, 0.72, 3.5, 'rounded', lean=0.4, flut=FL[f] * 0.5)
    fins = [fp.tail(cr, 4, 3.5, 'rounded', bend=b), d1, fp.edge(cr, 0.2, 0.54, 3, 'rounded', lean=0.4, flut=FL[f] * 0.5),
            fp.edge(cr, 0.2, 0.46, 2.5, 'rounded', up=False, lean=0.4, flut=-FL[f] * 0.5), fp.blade(cr, 0.8, 4, width=3, angle=55, flut=FL[f])]
    fx(fins, dict(col=m, tip=C(68, 16, 80), alpha=(222, 204)), dict(col=m, tip=C(22, 6, 80), alpha=(226, 214)),   # the black rear spot
       dict(col=m, tip=C(68, 16, 80), spots=(C(42, 16, 75), 2, 2, 1), alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)),
       dict(col=m, tip=C(68, 16, 80), alpha=(222, 204)))
    sx = at(cr, 0.59); st = cr.prof[sx][0]                                                     # the black spot at the rear of dorsal 1
    cr.extra += [(sx + dx, st - 1 - dy, A(C(16, 6, 80))) for dx in range(2) for dy in range(2)]
    ex = at(cr, 0.74); eb = cr.prof[ex][1]                                                      # the pelvic disc under the chest
    cr.extra += [(ex + dx, eb + 1, A(C(70, 12, 80), 220)) for dx in range(-2, 2)] + [(ex + dx, eb + 2, A(C(64, 12, 80), 200)) for dx in range(-1, 1)]
    return cr.render(paired(cr, fins, f, pelvic=False))


# zander 56x16 - zander_0 / _1: LONG and slim (L/D ~5), a POINTED head with a big glassy eye; grey-green back, silvery flank, white
# belly, 8 faint DARK SADDLES on the back; a SPINY first dorsal with rows of black dots, a soft second dorsal; a forked tail.
def zander(f):
    W, H = 56, 16
    cr = Creature(W, H)
    outline(cr, 7, 52, top=[(0, 7.2), (0.15, 6.4), (0.4, 4.8), (0.6, 4.3), (0.8, 4.6), (0.93, 5.8), (1, 7.2)],
            bot=[(0, 8.8), (0.15, 9.6), (0.4, 11.0), (0.6, 11.3), (0.8, 10.9), (0.93, 9.6), (1, 8.4)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (58, 12, 140) if v < 0.3 else ((88, 2, 90) if v > 0.8 else (76, 5, 140)))
    sd = []
    for u in (0.08, 0.18, 0.28, 0.38, 0.48, 0.58, 0.68, 0.78):
        x = at(cr, u); sd += [(x + dx, y) for dx in range(2) for y in range(cr.prof[x + dx][0], ypos(cr, x + dx, 0.48) + 1)]
    V.mark([p for p in sd if inside(cr, p)], fixed=C(44, 12, 140))
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.3, C(66, 10, 140))
    b = BEND[f]; m = C(64, 8, 140)
    fins = [fp.tail(cr, 7, 4.5, 'forked', bend=b), fp.spiny(cr, 0.52, 0.74, 4, every=2, valley=0.6, lean=0.3),
            fp.edge(cr, 0.28, 0.48, 3.5, 'rounded', lean=0.5, flut=FL[f] * 0.5), fp.edge(cr, 0.22, 0.36, 3, 'rounded', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.8, 4, width=2, angle=55, flut=FL[f])]
    fx(fins, dict(col=m, tip=C(70, 6, 140), alpha=(222, 204)), dict(col=m, tip=C(70, 6, 140), spots=(C(26, 8, 140), 2, 2, 1), alpha=(222, 204)),
       dict(col=m, tip=C(70, 6, 140), spots=(C(40, 8, 140), 2, 2, 1), alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)), dict(col=m, tip=m, alpha=(222, 204)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.74))


TR = {'K': C(18, 8, 100), 'D': C(28, 12, 100), 'M': C(38, 14, 105), 'L': C(48, 14, 105), 'Y': C(80, 46, 95), 'J': C(44, 14, 105),
      'E': EYE_W, 'B': EYE_K, 'C': C(16, 6, 100), 'S': C(30, 12, 100), 'R': C(54, 16, 105)}
TR_HEAD = ["....KKKK..",                 # Balkan terrapin - terrapin_0 / _2: a dark olive head and neck with fine YELLOW stripes
           "..KKMMMMK.",
           "KKYYMMEMMK",
           "MMMMYYBYYK",
           "DYYYDDDDK."]
TR_HEAD_UP = ["......KKKK..",              # its own pose (29 Nov): the striped neck stretched up and forward, head raised - the
              ".....KMMMMK.",              # alert basking posture of the photos; the other turtles of the game hold the head low
              "....KYMMEMMK",
              "...KMYYYBYYK",
              "..KMMYDDDDK.",
              ".KMYMK......",
              "KMYMK.......",
              "MYMK........"]


# Balkan terrapin 40x16 - terrapin_1 / _2: a LOW, smooth, evenly oval DARK OLIVE shell (L/H ~2.5), no keel, faint paler seams; the
# head and neck dark with thin yellow stripes.
def balkan_terrapin(f, md='move'):
    W, H = 40, 16

    def shell():
        return turtle_shell(W, H, (7, 28, down([(0, 10.0), (0.1, 8.0), (0.28, 6.0), (0.5, 5.4), (0.72, 5.6), (0.9, 7.6), (1, 9.8)], 2),
                                   down([(0, 10), (0.15, 10.6), (0.5, 11.0), (0.85, 10.6), (1, 10)], 2)),
                            ((30, 12, 105), (44, 14, 105)), seams=((0.34, -1), (0.6, 0)))
    # its own build (spritesig 29 Nov: too close to kp_japanese_pond_turtle): a SHORTER, lower, evenly domed shell set back,
    # the striped neck stretched forward and the head held low
    return crawl_turtle(f, md, W, H, TR, TR_HEAD_UP, (26, 3), (23, 13), (9, 13), [(6, 12, 'M'), (5, 13, 'D')], shell)


SPECIES = {
    'rr_freshwater_blenny_swim_40x14_4f.png': (blenny, 1),
    'rr_round_goby_swim_40x16_4f.png': (round_goby, 1),
    'rr_zander_swim_56x16_4f.png': (zander, 1),
    'rr_balkan_terrapin_move_40x16_4f.png': (balkan_terrapin, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        if rows_ == 1: sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name))
        else: sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')[:rows_]], w, h).save(os.path.join(out, name))
        print('built', name)
