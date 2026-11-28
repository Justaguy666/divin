"""hillstream (hs) remake v3, batch 9: Vietnamese warty newt (hs39) and big-headed turtle (hs40) - move sheets (move + idle).
Built on the approved bones: fs6 salamander() (outline + volume body over hand-placed near legs, a keeled paddle tail) and cs8
crawl_turtle() (head, near legs and tail as pixel clusters under a traced shell), each with its own build: the newt stocky with a
WARTY ridged back and an orange tail; the turtle a very FLAT shell, a HUGE head that cannot pull in, a hooked beak and a TAIL as
long as the shell.  Photos: Wikimedia Commons / iNaturalist (27 Nov 2026)."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os
from PIL import Image
from volume import *
from volume import dots
from pfdraw import EYE_W, EYE_K
from shapes import at, ypos
from remake_v3_fs6 import salamander
from remake_v3_cs8 import crawl_turtle, turtle_shell, down


# ------------------------------------------------------------------------------------------------ vietnamese warty newt 40x14
# newt_02 / _20 / _21 / _23: a stocky stream newt, a flat broad head, a raised RIDGE down the back, the skin rough with WARTS;
# dark rust-brown above with pale warts, the lower flank and belly ORANGE-RED, the tail flattened like a paddle, orange below.
NW = {'K': C(22, 14, 40), 'D': C(32, 22, 42), 'M': C(40, 28, 44), 'L': C(48, 30, 46), 'T': C(62, 50, 55)}
NW_FRONT = ["..MLLM.", "..KMLMK", "...KMLK", "..KDMMMK", "..TDTDT"]
NW_HIND = [".MLLLM..", "KMLLMK..", "KDMLK...", "KDMMMK..", "TDTDTDT."]


def nw_marks(cr, V):
    V.mark([(x, y) for x in range(cr.x0, cr.x1 - 2) for y in range(ypos(cr, x, 0.7), cr.prof[x][1])], mat=(56, 54, 52))   # orange low flank
    V.mark([(x, y) for x in range(cr.x0, at(cr, 0.4)) for y in range(ypos(cr, x, 0.5), cr.prof[x][1])], mat=(60, 58, 54))  # orange tail
    V.mark(dots(cr, 0.3, 0.92, 0.1, 0.5, 2, 2, shape=((0, 0),), jit=1, seed=39), dk=5)                 # pale warts
    V.mark([(x, cr.prof[x][0] + 1) for x in range(at(cr, 0.4), at(cr, 0.86))], dk=-3)                   # the dark dorsal ridge


def warty_newt(f, md='move'):
    return salamander(f, md, 40, 14, (2, 38), top=[(0, 9.0), (0.2, 7.0), (0.4, 6.2), (0.6, 5.8), (0.8, 6.0), (0.92, 6.6), (1, 8.6)],
                      bot=[(0, 9.8), (0.2, 10.4), (0.4, 10.8), (0.75, 10.8), (0.92, 10.4), (1, 9.6)],
                      mats=((24, 14, 40), (32, 18, 42), (56, 54, 52)), pal=NW, front=NW_FRONT, hind=NW_HIND,
                      fxy=(26, 9), hxy=(12, 9), marks=nw_marks, keel=0.4,
                      eye=lambda cr: (at(cr, 0.92), cr.prof[at(cr, 0.92)][0] + 1, C(50, 40, 50)))


# ------------------------------------------------------------------------------------------------ big-headed turtle 46x14
# plat_01 / _20 / _23: a very FLAT, oval brown carapace; a HUGE head - nearly half the shell long - armoured with one big plate,
# yellow-olive with a dark stripe behind the eye, a strongly HOOKED upper beak over a short pale lower jaw; it cannot pull the head
# in; a LONG thick TAIL as long as the shell, with scales; strong legs with claws (a rock climber).
PLAT = {'K': C(28, 12, 85), 'D': C(40, 16, 85), 'M': C(52, 22, 88), 'L': C(62, 26, 90), 'S': C(36, 14, 80), 'Y': C(72, 30, 92),
        'y': C(62, 26, 88), 'E': EYE_W, 'B': EYE_K, 'C': C(22, 8, 80), 'N': C(48, 18, 85)}
PLAT_HEAD = ["......KKKKKK...",
             "....KKMLLLLLKK.",
             "..KKMLLLLLELLLK",
             "NNNMMSSSSSBLLLLK",
             "NNNMMMMMMMMMLLKK",
             "DDDDDYYYYYYDLKK.",
             "....DyyyyyK..K..",
             ".....DDDD......."]


def big_headed_turtle(f, md='move'):
    W, H = 46, 14
    tail = []
    for i, x in enumerate(range(13, 1, -1)):                                                            # a tail as long as the shell
        y = 10 + (i // 5); tail.append((x, y, 'M' if i % 2 else 'D'))
        if i < 7: tail.append((x, y + 1, 'D'))
    tail.append((1, 12, 'K'))
    return crawl_turtle(f, md, W, H, PLAT, PLAT_HEAD, (30, 4), (26, 11), (13, 11), tail,
                        lambda: turtle_shell(W, H, (12, 33, down([(0, 8.4), (0.1, 6.6), (0.28, 5.4), (0.5, 5.0), (0.72, 5.2), (0.88, 6.2),
                                                                 (1, 7.8)], 1),
                                                       down([(0, 9.0), (0.2, 9.6), (0.5, 10.0), (0.85, 9.6), (1, 9.0)], 1)),
                                             ((44, 20, 80), (60, 26, 85)), seams=((0.3, -1), (0.52, 0), (0.74, 1))))


SPECIES = {
    'hs_paramesotriton_deloustali_move_40x14_4f.png': (warty_newt, 40, 14, 2),
    'hs_platysternon_megacephalum_move_46x14_4f.png': (big_headed_turtle, 46, 14, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
