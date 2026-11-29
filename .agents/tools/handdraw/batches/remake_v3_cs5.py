"""Remake v3, clear spring batch 5 (long and big characins, mullet, knifefish): three spot piau, striped mullet, banded
knifefish, curimbata, piraputanga.  Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern, fins from
photos (Wikimedia Commons / iNaturalist, 25 Nov 2026); pf / bw / ac refs only for how to render.  Sizes trimmed (moderate, rule B):
piau / mullet 50x24 -> 46x22, curimbata 58x34 -> 52x30, piraputanga 56x28 -> 50x26; knifefish kept 50x20 (thin eel shape).
usage: python remake_v3_cs5.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from finkit import adipose
from sp_a import BEND, FL
from remake_v3_cs2 import streak, tail_row
from remake_v3_cs3 import rows


def spot(x, y):
    """a round 3 x 3 spot (corners trimmed on the right side)"""
    return [(x - 1, y - 1), (x, y - 1), (x - 1, y), (x, y), (x + 1, y), (x - 1, y + 1), (x, y + 1)]


# ------------------------------------------------------------------------------------------------ three spot piau 46x22
# photos (Leporinus friderici adults; aquarium, Xingu, fresh fish): a fusiform headstander, L/D ~3.8, a small pointed head with a
# tiny terminal mouth; pale tan-silver flank with faint scale rows under an olive back, THREE round BLACK SPOTS on the midline
# (below the dorsal, above the anal, on the tail base).  fins: grey dorsal, a forked grey-yellow tail, YELLOW anal, pelvics and
# pectorals, a small adipose.  render refs: ac omul (silvery cylinder), bw dwarf pike cichlid (marks on a long body).
def three_spot_piau(f):
    W, H = 46, 22
    cr = Creature(W, H)
    body(cr, W, H, L=36, depth=9.5, m=0.5, ped=0.36, snout=0.3, top_k=0.52, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.6, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, belly = (60, 16, 100), (74, 14, 90), (80, 12, 90)
    V.fill(lambda x, y, u, v: back if v < 0.28 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.1, 0.84, 0.2, 0.7, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                       # faint scale rows
    for u in (0.08, 0.34, 0.6):
        x = at(cr, u); V.mark(spot(x, ypos(cr, x, 0.46)), fixed=C(18, 4, 80))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(58, 36, 42))
    b = BEND[f]; yel, ytip = C(76, 40, 86), C(80, 34, 88)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=b * 0.8, fork=0.5),
            fp.edge(cr, 0.44, 0.62, 5, 'falcate', lean=0.45, flut=FL[f]),
            fp.edge(cr, 0.14, 0.26, 4, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.48, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.8, 3, width=2, angle=58, flut=-FL[f]),
            adipose(cr, at(cr, 0.13), at(cr, 0.16), C(70, 14, 96), h=1)]
    fins[0]['fx'] = dict(col=C(72, 16, 96), tip=C(76, 26, 90), rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 190))
    fins[1]['fx'] = dict(col=C(72, 10, 100), tip=C(76, 8, 100), rays='lines', every=2, ray_dl=8, rim='none', alpha=(204, 184))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=yel, tip=ytip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(218, 196))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ striped mullet 46x22
# photos (Mugil cephalus; Minorca, Mexico, aquarium): a torpedo, L/D ~4.5, with a broad BLUNT flat head, a small mouth and a big
# eye under a fatty lid; blue-grey back, silver flank crossed lengthwise by thin dark grey STRIPES along the scale rows, a white
# belly, a dark blue spot at the base of the pectoral, which sits high.  fins: TWO small dorsals far apart (the first of four
# spines), a small anal under the second, a forked grey tail with a darker edge, pale pelvics.  render refs: ac omul / ohrid
# spirlin (silver torpedo: a darker back material, a pale belly that shades only in its last rows).
def striped_mullet(f):
    W, H = 46, 22
    cr = Creature(W, H)
    body(cr, W, H, L=37, depth=9, m=0.56, ped=0.32, snout=0.5, top_k=0.5, a_tail=1.5, a_head=1.9, bot_tail=1.5, bot_head=1.8, yc=11)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.36, tail_steps=0)
    back, flank, belly = (58, 10, 235), (72, 5, 220), (76, 3, 210)                                    # 28 Nov recheck: dark stripes on silver,
    V.fill(lambda x, y, u, v: back if v < 0.3 + hd(u) else (belly if v > 0.76 else flank))                     # not pale lines between them
    V.mark(rows(cr, 0.06, 0.82, (0.25, 0.47, 0.69), step=1, gap=7, seed=2), dk=-5)                  # lengthwise stripes
    xp = at(cr, 0.76); yp = ypos(cr, xp, 0.36); V.mark([(xp, yp), (xp + 1, yp)], fixed=C(30, 12, 245))   # pectoral-base spot
    V.apply(); finish(cr)
    set_eye(cr, 0.92, 3, C(80, 6, 90))
    b = BEND[f]; mem, tip = C(68, 6, 225), C(72, 6, 225)
    fins = [fp.tail(cr, 8, 6, 'forked', bend=b * 0.8, fork=0.55),
            fp.spiny(cr, 0.52, 0.6, 3.5, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.24, 0.32, 3.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.2, 0.3, 3.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.52, 3, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.76, 4, width=2, angle=30, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='dark', rim_dl=10, alpha=(208, 186))
    for fn in fins[1:]: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(198, 178))
    fins[4]['fx'] = dict(col=C(80, 4, 220), tip=C(84, 4, 220), rays='none', rim='none', alpha=(190, 172))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ banded knifefish 50x20
# photos (Gymnotus carapo; aquarium, river fish, plates): an eel-like knifefish, L/D ~8, a blunt head with the lower jaw a little
# longer, a tiny eye; no dorsal, no pelvics, no tail fin - the body tapers to a point; ONE long anal fin from the throat to near
# the tip, which it ripples to swim.  tan with ~20 OBLIQUE dark brown bands slanting down and back, pale cream between them.
# render refs: bw black ghost knifefish (long anal ribbon, pointed tail), bw banded leporinus (band rhythm on a long body).
def banded_knifefish(f):
    W, H = 50, 20
    cr = Creature(W, H)
    body(cr, W, H, L=46, depth=7, m=0.6, ped=0.06, snout=0.4, top_k=0.5, a_tail=1.7, a_head=1.6, bot_tail=1.7, bot_head=1.7,
         x_head=W - 2, yc=8)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4, tail_steps=0)
    back, flank = (62, 22, 72), (70, 22, 76)
    V.fill(lambda x, y, u, v: back if v < 0.24 else flank)
    band = []
    for x in range(at(cr, 0.02), at(cr, 0.88), 4):                                                  # oblique bands, 2 px wide
        for j in range(0, 10):
            xx = x - j // 2
            if xx in cr.prof:
                t, b_ = cr.prof[xx]; y = t + j
                if t <= y <= b_: band += [(xx, y), (xx + 1, y)]
    V.mark(band, dk=-4)
    V.apply(); finish(cr)
    set_eye(cr, 0.95, 2, C(56, 18, 70))
    fins = [fp.edge(cr, 0.04, 0.82, 4, 'low', up=False, lean=0.25, flut=-FL[f]),
            fp.blade(cr, 0.86, 3, width=2, angle=55, flut=FL[f])]
    fins[0]['fx'] = dict(col=C(74, 16, 74), tip=C(80, 12, 76), rays='lines', every=2, ray_dl=10, rim='none', alpha=(206, 184))
    fins[1]['fx'] = dict(col=C(74, 14, 72), tip=C(78, 12, 74), rays='none', rim='none', alpha=(196, 178))
    return cr.render(paired(cr, fins, f, pelvic=False))


# ------------------------------------------------------------------------------------------------ curimbata 52x30
# photos (Prochilodus lineatus; Bonito river fish, market fish): a deep, HIGH-BACKED detritivore, L/D ~2.8, a small head with a
# fleshy sucker mouth; bright silver with large scales and 8-9 faint dark LINES along the scale rows, a blue-grey back, a white
# belly.  fins: a tall dorsal at mid-body with dark spots, a small adipose, a deeply forked tail and a short anal crossed by
# DARK zigzag BANDS, pinkish pelvics, pale pectorals.  render refs: bw silver dollar (deep silver body), ac omul (silver,
# countershaded, scale rows).
def curimbata(f):
    W, H = 52, 30
    cr = Creature(W, H)
    body(cr, W, H, L=41, depth=15, m=0.56, ped=0.3, snout=0.3, top_k=0.58, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.38)
    back, flank, belly = (60, 10, 230), (78, 5, 210), (84, 4, 200)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.78 else flank))
    V.mark(rows(cr, 0.08, 0.8, (0.3, 0.43, 0.56, 0.69), step=1, gap=4, seed=1), dk=-2)               # lines along the scale rows
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(74, 18, 90))
    b = BEND[f]; mem, tip, dk = C(70, 8, 105), C(74, 8, 105), C(34, 8, 240)
    fins = [fp.tail(cr, 9, 8, 'forked', bend=b * 0.8, fork=0.55),
            fp.edge(cr, 0.42, 0.64, 7, 'falcate', lean=0.4, flut=FL[f]),
            fp.edge(cr, 0.16, 0.3, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.5, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.78, 4, width=2, angle=60, flut=-FL[f]),
            adipose(cr, at(cr, 0.14), at(cr, 0.17), C(72, 8, 105), h=1)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 194), bands=(dk, 3))
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 190), spots=(dk, 3, 2, 1))
    fins[2]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 192), bands=(dk, 3))
    fins[3]['fx'] = dict(col=C(72, 26, 46), tip=C(76, 22, 50), rays='none', rim='none', alpha=(208, 188))
    fins[4]['fx'] = dict(col=C(80, 6, 100), tip=C(84, 6, 100), rays='none', rim='none', alpha=(190, 172))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ piraputanga 50x26
# photos (Brycon hilarii; Bonito / Rio da Prata clear springs): a sleek Brycon, L/D ~3.6, pointed head; slate blue-grey back,
# silver-blue upper flank, GOLDEN lower flank and cheek, a dark midline STRIPE from below the dorsal to the tail base running on
# as a BLACK STREAK through the middle of the tail, a small dark humeral spot.  fins: RED-ORANGE tail lobes, a grey anal with a
# red-orange front edge, yellow-orange pelvics, a grey dorsal with an orange tip, an orange-red adipose.  render refs: ac taimen
# (sleek predator with a red tail), pf congo tetra (silver body, orange fins).
def piraputanga(f):
    W, H = 50, 26
    cr = Creature(W, H)
    body(cr, W, H, L=40, depth=11, m=0.5, ped=0.32, snout=0.3, top_k=0.54, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.36)
    back, silver, gold = (56, 12, 220), (76, 8, 215), (78, 34, 92)

    def golden(x, y, u, v):                                    # golden lower flank, a gently waving top edge (no ruler line)
        return v > 0.57 + 0.05 * math.sin(x * 0.7)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (gold if golden(x, y, u, v) else silver))
    st = []
    for x in range(cr.x0, at(cr, 0.46)):                                                            # midline stripe
        st.append((x, ypos(cr, x, 0.5)))
    V.mark(st, dk=-5)
    xh = at(cr, 0.76); yh = ypos(cr, xh, 0.32); V.mark([(xh, yh), (xh + 1, yh), (xh, yh + 1)], dk=-4)   # humeral spot
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 3, C(74, 30, 85))
    b = BEND[f]; red, rtip = C(62, 50, 46), C(66, 46, 50)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b * 0.8, fork=0.55),
            fp.edge(cr, 0.46, 0.58, 5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.12, 0.36, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.52, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=58, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.15), red, h=1)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(224, 204))
    fins[1]['fx'] = dict(col=C(66, 10, 215), tip=C(66, 40, 56), tip_from=0.6, rays='lines', every=2, ray_dl=8, rim='none', alpha=(206, 186))
    fins[2]['fx'] = dict(col=C(70, 10, 205), tip=C(64, 44, 48), tip_from=0.45, rays='lines', every=2, ray_dl=8, rim='none', alpha=(210, 190))
    fins[3]['fx'] = dict(col=C(72, 40, 66), tip=C(76, 34, 70), rays='none', rim='none', alpha=(212, 192))
    fins[4]['fx'] = dict(col=C(76, 22, 82), tip=C(80, 18, 84), rays='none', rim='none', alpha=(200, 180))
    im = cr.render(paired(cr, fins, f))
    return streak(im, cr.x0 - 8, cr.x0, tail_row(cr), C(20, 4, 90))


NEW_SPECIES = ('cs_three_spot_piau_swim_46x22_4f.png', 'cs_striped_mullet_swim_46x22_4f.png',
               'cs_curimbata_swim_52x30_4f.png', 'cs_piraputanga_swim_50x26_4f.png')
SPECIES = {
    'cs_three_spot_piau_swim_46x22_4f.png': (three_spot_piau, 46, 22, 1),
    'cs_striped_mullet_swim_46x22_4f.png': (striped_mullet, 46, 22, 1),
    'cs_banded_knifefish_swim_50x20_4f.png': (banded_knifefish, 50, 20, 1),
    'cs_curimbata_swim_52x30_4f.png': (curimbata, 52, 30, 1),
    'cs_piraputanga_swim_50x26_4f.png': (piraputanga, 50, 26, 1),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
