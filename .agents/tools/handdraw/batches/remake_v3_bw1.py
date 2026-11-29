"""blackwater (bw) remake v3, batch 1 - the spritesig round (Khoi 27 Nov 2026: species sharing another species' build are
redrawn with their own): green neon tetra (was a copy of the cardinal), red phantom tetra (shared the diamond tetra's body),
black neon tetra and penguin tetra (both shared one generic body with ac koayu / siberian dace and pf rummy nose).  Swim sheets
32x28 like the other pf / bw / ac fish; house way (body / Vol / fx fins / paired).  Photos: Wikimedia Commons / iNaturalist."""
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
import sys, os
from PIL import Image
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import line_at, eye_at, minnow_fins, clear_fins
from remake_v3_fs2 import fx
from remake_v3_hs3 import smooth
from finkit import adipose

PALE = dict(col=C(82, 12, 80), tip=C(86, 10, 82), rays='none', rim='none', alpha=(150, 122))   # the bw fins: pale, filled, see-through


def bw_fins(fins, **kw):
    for fn in fins:
        d = dict(PALE); d.update(kw); fn['fx'] = d


# ------------------------------------------------------------------------------------------------ green neon tetra 32x28
# gneon_01 / _02 / _21 (Paracheirodon simulans): the SLIMMEST of the neons, long and low; one BROAD electric BLUE-GREEN band from
# the eye to the tail base, the red only a short faint patch low on the rear belly (much less than the cardinal); clear fins.
def green_neon(f):
    W, H = 32, 28
    cr = Creature(W, H)
    body(cr, W, H, L=26, depth=6.2, m=0.58, ped=0.3, snout=0.44, top_k=0.48, a_tail=1.7, a_head=1.7, yc=14)   # spritesig: not the pugnose
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.3)
    V.fill(lambda x, y, u, v: (50, 16, 70) if v < 0.34 else ((80, 8, 80) if v > 0.72 else (62, 12, 72)))
    V.mark(line_at(cr, 0.06, 0.88, 0.36, thick=2, minh=5), mat=(70, 40, 210))                        # the broad blue-green band
    V.mark([(x, y) for x in range(at(cr, 0.12), at(cr, 0.4)) for y in range(ypos(cr, x, 0.72), cr.prof[x][1] + 1)], mat=(54, 40, 30))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 30, 200))
    fins = minnow_fins(cr, f, tail=(7, 5.4), dors=(0.5, 0.6, 4.2), anal=(0.1, 0.38, 3))
    bw_fins(fins)
    fins.append(adipose(cr, at(cr, 0.16), at(cr, 0.22), C(70, 10, 80), h=1))                          # the tetra's adipose
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ red phantom tetra 32x28
# phantom_01 / _02 / _03 (Hyphessobrycon sweglesi): a DEEP, RHOMBOID body peaking at the dorsal, all ORANGE-RED; a big BLACK
# SHOULDER SPOT behind the gill; a TALL dorsal, black with a white tip; a long red anal fin; red pelvics and tail.
def red_phantom(f):
    W, H = 32, 28
    cr = Creature(W, H)
    body(cr, W, H, L=22, depth=11, m=0.56, ped=0.3, snout=0.32, top_k=0.6, a_tail=1.2, a_head=1.3, bot_tail=1.3, bot_head=1.5, yc=14)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (52, 46, 40) if v < 0.3 else ((66, 34, 50) if v > 0.76 else (60, 46, 42)))
    xs = at(cr, 0.68); ys = ypos(cr, xs, 0.36)
    V.mark([(xs + dx, ys + dy) for dx in range(-1, 2) for dy in range(0, 3) if (dx, dy) != (1, 2)], fixed=C(16, 6, 30))   # shoulder spot
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(56, 46, 40))
    b = BEND[f]; red = C(56, 50, 38)
    fins = [fp.tail(cr, 6, 6, 'forked', bend=b, fork=0.5), fp.edge(cr, 0.44, 0.66, 6.5, 'triangle', lean=0.6, flut=FL[f] * 0.5),
            fp.edge(cr, 0.12, 0.42, 4.2, 'falcate', up=False, lean=0.5, flut=-FL[f] * 0.5), fp.blade(cr, 0.62, 4, width=2, angle=40, flut=FL[f])]
    bw_fins(fins, col=red, tip=C(64, 40, 40), alpha=(190, 160))
    fins[1]['fx'] = dict(col=C(20, 6, 30), tip=C(90, 4, 90), tip_from=0.7, rays='none', rim='none', alpha=(236, 222))
    fins.append(adipose(cr, at(cr, 0.16), at(cr, 0.22), C(56, 40, 40), h=1))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ black neon tetra 32x28
# bneon_01 / _02 / _03 (Hyphessobrycon herbertaxelrodi): a fairly DEEP body with a high back; the lower half BLACK from the gill to
# the tail base, a bright GREEN-WHITE line along the top of the black, olive-gold back; the top of the eye RED; clear fins.
def black_neon(f):
    W, H = 32, 28
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=8.4, m=0.46, ped=0.36, snout=0.36, top_k=0.58, a_tail=1.5, a_head=1.4, yc=14)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.3)
    V.fill(lambda x, y, u, v: (62, 22, 85) if v < 0.42 else ((70, 8, 90) if (v > 0.84 and u > 0.66) else (20, 6, 80)))
    V.mark([(x, ypos(cr, x, 0.42)) for x in range(at(cr, 0.04), at(cr, 0.84))], mat=(86, 26, 150))   # the green-white line
    V.mark([(x, y) for x in range(at(cr, 0.66), cr.x1 + 1) for y in range(ypos(cr, x, 0.45), cr.prof[x][1] + 1)
            if (x - cr.x0) / (cr.x1 - cr.x0) > 0.84 - 0.3 * ((y - cr.prof[x][0]) / max(1, cr.prof[x][1] - cr.prof[x][0]) - 0.45)], mat=(66, 10, 90))   # Khoi 28 Nov: the zone tapers out, no vertical cut
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(50, 50, 32))                                                              # the red-topped eye
    fins = minnow_fins(cr, f, tail=(6, 5.5), dors=(0.46, 0.58, 4.6), anal=(0.12, 0.38, 3.6))
    bw_fins(fins)
    fins.append(adipose(cr, at(cr, 0.16), at(cr, 0.22), C(60, 14, 85), h=1))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ penguin tetra 32x28
# penguin_01 / _02 / _21 (Thayeria boehlkei): a slim olive-gold tetra with a BLACK STRIPE from the gill along the lower flank that
# runs ON INTO THE LOWER LOBE of the tail - a hockey stick; the lower lobe LONGER than the upper; it rests head-up.
def penguin(f):
    W, H = 32, 28
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=7.6, m=0.5, ped=0.4, snout=0.34, top_k=0.54, a_tail=1.5, a_head=1.5, yc=13, x_head=W - 2)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.32)
    V.fill(lambda x, y, u, v: (60, 28, 88) if v < 0.3 else ((84, 10, 90) if v > 0.76 else (74, 22, 90)))
    V.mark(line_at(cr, 0.0, 0.78, 0.56, thick=2, minh=4), fixed=C(16, 6, 80))                         # the black stripe
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(72, 30, 90))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.46, 0.58, 4.4), anal=(0.12, 0.34, 3.4))
    bw_fins(fins)
    x0 = cr.x0; ya = ypos(cr, x0, 0.5); s_ = [0, 1, 0, -1][f]
    tail = fins[0]; low = {p: 1.0 for p in tail['px'] if p[1] >= ya}                                 # the lower lobe, black
    tail['px'] = {p: v for p, v in tail['px'].items() if p[1] < ya}
    tip = min((p for p in low), key=lambda p: (p[0], -p[1]), default=None)
    if tip: low.update({(tip[0] - k, tip[1] + (k + 1) // 2 + (s_ if k else 0)): 1.0 for k in range(1, 3)})   # 2 px longer
    fins.append(dict(px=low, col=(0, 0, 0), fx=dict(col=C(18, 6, 80), tip=C(22, 6, 80), rays='none', rim='none', alpha=(236, 224))))
    fins.append(adipose(cr, at(cr, 0.16), at(cr, 0.22), C(70, 20, 88), h=1))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'bw_green_neon_tetra_swim_32x28_4f.png': (green_neon, 32, 28, 1),
    'bw_red_phantom_tetra_swim_32x28_4f.png': (red_phantom, 32, 28, 1),
    'bw_black_neon_tetra_swim_32x28_4f.png': (black_neon, 32, 28, 1),
    'bw_penguin_tetra_swim_32x28_4f.png': (penguin, 32, 28, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
