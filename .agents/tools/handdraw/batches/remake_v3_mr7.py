"""Remake v3, muddy river (mr) batch 7 - replacements (Khoi, 29 Nov 2026): the Chinese pond mussel (no mussels in the game) gives
way to the Chinese mitten crab (Eriocheir sinensis) and the silver arowana (already in blackwater) to the payara (Hydrolycus
scomberoides).  Same house build as mr1-mr6 (Vol shading, finpoly fins, paired fins, no mouths, no back highlight).  Own builds:
the mitten crab on the approved front-on crab layout (rr5 river crab) but a ROUNDER olive-brown carapace, long thin legs and the
claws wrapped in dense dark HAIR 'mittens' with pale tips; the payara long and silver with a deep KEELED chest, a small dorsal
set far back, very LONG pectorals, a big FAN-shaped anal fin (Khoi 29 Nov), the characin's adipose fin and red-washed fins.
Photos: Wikimedia Commons (CC, 29 Nov 2026), Claude outputs/pipeline_study/refs_patch.
usage: python remake_v3_mr7.py  -> sheets in hd_paths.OUT"""
import sys, os, re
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
from remake_v3_ap7 import crab_legs
from finkit import adipose
A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


# Chinese mitten crab 38x18 - mitten_0 / _1: a ROUNDED, slightly squarish olive-brown carapace, LONG thin legs; the claws pale-
# tipped and wrapped in dense dark brown HAIR (the 'mittens'); front-on like the other crabs (Khoi's layout).
def mitten_crab(f, md='move'):
    W, H = 38, 18; floor = H - 1; mir = lambda x: W - 1 - x
    cr = Creature(W, H)
    outline(cr, 12, 25, top=[(0, 10.0), (0.1, 7.4), (0.3, 6.2), (0.5, 6.0), (0.7, 6.2), (0.9, 7.4), (1, 10.0)],
            bot=[(0, 11.6), (0.15, 12.8), (0.5, 13.2), (0.85, 12.8), (1, 11.6)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.45, tail_steps=0)
    V.fill(lambda x, y, u, v: (40, 16, 100))
    V.mark([(x, 9) for x in range(15, 23) if x % 3 == 0], dk=-2)                                    # the carapace grooves
    V.apply(); finish(cr)
    crab_legs(cr, W, floor, md, f, roots=[(12, 10), (12, 10), (12, 11), (12, 11)], knees=[(8, 6), (5, 7), (3, 9), (1, 11)],
              light=C(52, 14, 95), dark=C(40, 14, 95))
    lift = [0, 1, 3, 1][f] if md == 'wave' else 0
    o = 1 if (md == 'idle' and f == 2) else 0
    hair, hair2, claw, tip = C(22, 10, 70), C(32, 14, 70), C(48, 12, 95), C(84, 10, 80)
    for side in (-1, 1):
        w_, h_ = 5, 4
        x0 = 9 if side < 0 else mir(9) - (w_ - 1)
        pts = []
        for dx in range(w_):
            for dy in range(h_):
                if dy == 0 and dx in (0, w_ - 1): continue                                  # a rounded palm
                c = claw if dy == 0 else (hair if (dx + dy) % 2 else hair2)                  # the hairy mitten wraps the palm
                pts.append((x0 + dx, 12 + dy - lift, c))
        fx_ = x0 + w_ if side < 0 else x0 - 1
        pts += [(fx_, 12 - lift - o, tip), (fx_, 13 - lift - o, tip), (fx_, 12 + h_ - 1 - lift, tip)]          # the pale pincer
        out_x = x0 - 1 if side < 0 else x0 + w_
        pts += [(out_x, 13 + dy - lift, hair) for dy in range(3)]                           # a fringe of hair on the outer side
        pts += [(x0 + dx, 12 + h_ - lift, hair) for dx in range(1, w_ - 1) if dx % 2]        # and under the palm
        cr.extra += [(x, y, A(c)) for (x, y, c) in pts if 0 <= y < H and 0 <= x < W]
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for ex in (16, mir(16)):
        cr.extra += [(ex, 6, A(C(40, 16, 100))), (ex, 5 - up, A(EYE_K)), (ex, 4 - up, A(EYE_W))]
    return cr.render([])


# payara 62x22 - payara_0 / _1: LONG (L/D ~4), the chest a deep KEEL that falls away to the tail, a big eye; dark grey-blue back,
# bright silver flank, white belly; a small dorsal set far back, very LONG pectorals, a big FAN-shaped anal fin with a long
# base under the rear body, a forked tail - the fins washed red.
def payara(f):
    W, H = 62, 22
    cr = Creature(W, H)
    outline(cr, 8, 57, top=[(0, 9.4), (0.2, 8.6), (0.5, 7.0), (0.72, 6.4), (0.86, 6.6), (0.95, 7.8), (1, 9.4)],
            bot=[(0, 12.0), (0.2, 13.0), (0.45, 14.8), (0.65, 16.8), (0.78, 17.2), (0.9, 15.4), (0.97, 12.6), (1, 11.0)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (48, 8, 245) if v < 0.24 else ((90, 2, 90) if v > 0.8 else (80, 3, 245)))
    V.apply(); finish(cr)
    eye_at(cr, 0.92, 0.36, C(70, 6, 245))
    b = BEND[f]; rd = C(52, 34, 25); m = C(70, 6, 245)
    fins = [fp.tail(cr, 8, 6, 'forked', bend=b), fp.edge(cr, 0.44, 0.54, 4.5, 'rounded', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.13, 0.38, 6, 'sail', up=False, lean=0.7, flut=-FL[f] * 0.5),          # the big fan-shaped anal (Khoi)
            fp.blade(cr, 0.8, 9, width=2, angle=22, flut=FL[f])]
    fx(fins, dict(col=rd, tip=C(60, 30, 25), alpha=(222, 204)), dict(col=m, tip=C(74, 4, 245), alpha=(222, 204)),
       dict(col=rd, tip=C(62, 26, 25), alpha=(222, 204)), dict(col=rd, tip=C(64, 24, 25), alpha=(222, 204)))
    fins.append(adipose(cr, at(cr, 0.15), at(cr, 0.2), C(60, 8, 245), h=1))                  # the adipose (characin)
    return cr.render(paired(cr, fins, f, pelvic_u=0.6))


SPECIES = {
    'mr_chinese_mitten_crab_move_38x18_4f.png': (mitten_crab, 3),
    'mr_payara_swim_62x22_4f.png': (payara, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, rows_) in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        if rows_ == 1: sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name))
        else: sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]], w, h).save(os.path.join(out, name))
        print('built', name)
