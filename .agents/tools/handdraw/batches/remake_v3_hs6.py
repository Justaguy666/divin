"""hillstream (hs) remake v3, batch 6: rainbow snakehead (hs31) and zig-zag spiny eel (hs32, a still arched body - only the fins
move). Swim sheets, one row. House way: body / Vol / fx fins fixed to the rest pose."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os, math, random
from PIL import Image
from volume import *
from volume import dots
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_ms5 import ripple
from remake_v3_hs3 import smooth


# ------------------------------------------------------------------------------------------------ rainbow snakehead 44x16
# channa_01 / _02 / _03 / _23: a small cylindrical snakehead, a flat snake head; grey-brown back going to a BLUE-GREEN iridescent
# lower flank, the whole side sprinkled with small ORANGE-RED spots; a LONG DORSAL and LONG ANAL, the anal edged bright BLUE, the
# rounded TAIL with an ORANGE-RED rim and red spots; a red-orange ring round the eye.
def channa_bleheri(f):
    W, H = 44, 16
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=6.4, m=0.44, ped=0.58, snout=0.46, top_k=0.52, a_tail=2.0, a_head=2.4, bot_tail=2.0, bot_head=2.2,
         head_drop=0.3, x_head=W - 3, yc=8)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    back, flank, low, belly = (46, 16, 70), (56, 14, 60), (60, 18, 200), (72, 12, 200)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (flank if v < 0.6 else (low if v < 0.82 else belly)))
    V.mark(dots(cr, 0.06, 0.84, 0.15, 0.62, 3, 2, jit=1, seed=3101), mat=(60, 46, 45))               # orange-red spots
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.32, C(60, 50, 45))
    b = BEND[f]; mem, dk = C(54, 14, 70), C(36, 12, 70)
    fins = [fp.tail(cr, 5, 4.4, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.66, 3, 'low', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.06, 0.46, 2.6, 'low', up=False, lean=0.3, flut=-FL[f]),
            fp.blade(cr, 0.64, 3, width=2, angle=40, flut=FL[f])]
    fx(fins, dict(col=mem, tip=C(60, 50, 40), tip_from=0.7, spots=(C(56, 46, 40), 2, 2, 1)),
       dict(col=mem, tip=C(62, 26, 70), spots=(dk, 3, 2, 1)),
       dict(col=C(50, 20, 200), tip=C(70, 36, 230), tip_from=0.55),                                    # blue-edged anal
       dict(col=mem, tip=C(62, 14, 70), rays='none'))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ zig-zag spiny eel 64x12
# mast_01 / _04 / _20 / _23: a long eel-like fish with a pointed fleshy SNOUT tip; brown with a dark ZIG-ZAG line along the upper
# side and a dark net of rings / blotches below it, the belly pale yellow-brown; a row of small spines then a LONG LOW dorsal and anal
# joined with the small tail (one fin round the rear). The body stays still (arched); only the fin edges ripple.
def mastacembelus(f):
    W, H = 64, 12
    cr = Creature(W, H)
    body(cr, W, H, L=58, depth=5.6, m=0.56, ped=0.3, snout=0.6, top_k=0.5, a_tail=1.8, a_head=2.4, bot_tail=1.8, bot_head=2.2,
         x_head=W - 2, yc=6, arch=0.6, arch_waves=1.0, arch_env=0.9)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (44, 18, 70), (60, 22, 76), (74, 24, 82)
    V.fill(lambda x, y, u, v: back if v < 0.2 else (belly if v > 0.78 else flank))
    tri = lambda x: abs(((x - cr.x0) % 8) - 4) / 4.0                                                  # 0..1..0 every 8 px
    zz = [(x, ypos(cr, x, 0.16 + 0.42 * tri(x))) for x in range(cr.x0 + 3, at(cr, 0.88))]
    zz += [(x, y + 1) for x, y in zz if 0.25 < tri(x) < 0.75]                                         # a 2 px stroke on the slopes
    V.mark(zz, fixed=C(26, 12, 70))                                                                  # the zig-zag
    V.mark([(x, ypos(cr, x, 0.66)) for x in range(cr.x0 + 5, at(cr, 0.8)) if (x - cr.x0) % 8 in (3, 4)], fixed=C(32, 14, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.94, 0.32, C(56, 20, 72))
    mem, tip = C(46, 18, 72), C(58, 20, 76)
    fins = [fp.tail(cr, 3, 2.4, 'rounded', bend=BEND[f] * 0.5),
            ripple(cr, f, 0.02, 0.5, 1.6, 0.8, waves=2.2),
            ripple(cr, f, 0.02, 0.44, 1.4, 0.7, waves=2.2, up=False, lag=0.8)]
    fx(fins, *[dict(col=mem, tip=tip, rays='none') for _ in range(3)])
    sp = at(cr, 0.56)
    for k in range(6):                                                                                # the dorsal spine row
        x = sp + 3 * k
        if x < cr.x1 - 6: fins.append(dict(px={(x, cr.prof[x][0]): 1.0}, col=C(34, 12, 70)))
    return cr.render(paired(cr, fins, f, pelvic=False, pect_u=0.84, pect_v=0.55))


SPECIES = {
    'hs_channa_bleheri_swim_44x16_4f.png': (channa_bleheri, 44, 16, 1),
    'hs_mastacembelus_armatus_swim_64x12_4f.png': (mastacembelus, 64, 12, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
