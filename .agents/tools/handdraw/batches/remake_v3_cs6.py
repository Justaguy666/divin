"""Remake v3, clear spring batch 6 (the big fish): piracanjuba, golden dorado, common snook, florida gar, pacu, gulf sturgeon.
Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern, fins, barbels from photos (Wikimedia Commons /
iNaturalist, 25 Nov 2026); pf / bw / ac refs only for how to render.  Sizes trimmed (moderate, rule B; frames <= 64):
piracanjuba 62x30 -> 54x28, dorado 64x30 -> 58x26, snook 64x30 -> 56x26, gar 62x26 -> 58x22, pacu 58x42 -> 48x38,
sturgeon 78x26 -> 64x22.
usage: python remake_v3_cs6.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth, outline
import finpoly as fp
from paired import paired
from finkit import adipose
from sp_a import BEND, FL
from remake_b1 import fin_px
from remake_cs2 import long_upper_lobe
from remake_v3_cs2 import streak, tail_row
from remake_v3_cs3 import rows


def jaw(cr, col):
    """projecting lower jaw - disabled: Khoi 26 Nov, no mouths drawn on any creature"""
    return


# ------------------------------------------------------------------------------------------------ piracanjuba 54x28
# photos (Brycon orbignyanus; river fish, museum fish): a big deep-bodied Brycon, L/D ~3, the back rising in a hump behind the
# head; bronze-silver with an olive-grey back, every scale row edged dark so the flank shows fine lengthwise dotted LINES.  fins:
# a red-orange tail with a dark central streak, a long-based red anal, red pelvics, a grey dorsal over the hump, a small adipose,
# orange-tinged pectorals.  render refs: ac taimen (big predator, red tail), pf congo tetra (silver body, red fins).
def piracanjuba(f):
    W, H = 54, 28
    cr = Creature(W, H)
    body(cr, W, H, L=42, depth=14, m=0.56, ped=0.28, snout=0.32, top_k=0.6, a_tail=1.6, a_head=1.9, bot_tail=1.5, bot_head=1.8, yc=14)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (56, 18, 100), (74, 24, 80), (80, 18, 80)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.76 else flank))
    V.mark(rows(cr, 0.08, 0.8, (0.34, 0.48, 0.62), step=2, seed=1), dk=-3)                            # dotted scale lines
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(74, 24, 80))
    b = BEND[f]; red, rtip = C(58, 48, 38), C(62, 44, 42)
    fins = [fp.tail(cr, 9, 8, 'forked', bend=b * 0.8, fork=0.42),
            fp.edge(cr, 0.5, 0.62, 6, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.08, 0.42, 4.5, 'low', up=False, lean=0.4, flut=-FL[f]),
            fp.blade(cr, 0.56, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.8, 4, width=2, angle=58, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.15), C(62, 12, 95), h=1)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(224, 204))
    fins[1]['fx'] = dict(col=C(64, 10, 100), tip=C(68, 8, 100), rays='lines', every=2, ray_dl=8, rim='none', alpha=(206, 184))
    for i in (2, 3): fins[i]['fx'] = dict(col=red, tip=rtip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(220, 198))
    fins[4]['fx'] = dict(col=C(68, 26, 60), tip=C(72, 22, 64), rays='none', rim='none', alpha=(204, 184))
    im = cr.render(paired(cr, fins, f))
    return streak(im, cr.x0 - 8, cr.x0, tail_row(cr), C(22, 6, 60))


# ------------------------------------------------------------------------------------------------ golden dorado 58x26
# photos (Salminus brasiliensis; Bonito clear springs): a powerful golden predator, L/D ~4, a big head with strong jaws, the lower
# jaw projecting; bright GOLD with an olive back, a small dark dot on every scale so the flank shows lengthwise dotted lines.
# fins: a gold-orange forked tail crossed by a BLACK band through its middle, a gold dorsal, orange anal and pelvics, gold
# pectorals and adipose.  render refs: ac taimen (big predator, warm fins), bw diamond tetra (dot rows that keep the volume).
def golden_dorado(f):
    W, H = 58, 26
    cr = Creature(W, H)
    body(cr, W, H, L=45, depth=12, m=0.44, ped=0.36, snout=0.3, top_k=0.5, a_tail=1.5, a_head=1.15, bot_tail=1.5, bot_head=1.3,
         x_head=W - 3, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (58, 40, 80), (74, 52, 84), (80, 40, 88)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (belly if v > 0.76 else flank))
    V.mark(rows(cr, 0.06, 0.82, (0.3, 0.44, 0.58, 0.72), step=3, seed=1), dk=-4)                       # dark dot per scale
    V.apply(); finish(cr)
    jaw(cr, C(52, 34, 78))
    set_eye(cr, 0.9, 3, C(80, 30, 85))
    b = BEND[f]; gold, orange = C(72, 48, 78), C(70, 50, 62)
    fins = [fp.tail(cr, 9, 8, 'forked', bend=b * 0.8, fork=0.6),
            fp.edge(cr, 0.42, 0.52, 6, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.14, 0.26, 4, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.44, 4, width=2, angle=46, flut=FL[f]),
            fp.blade(cr, 0.76, 4, width=2, angle=56, flut=-FL[f]),
            adipose(cr, at(cr, 0.12), at(cr, 0.15), gold, h=1)]
    fins[0]['fx'] = dict(col=C(70, 54, 70), tip=C(66, 54, 56), rays='lines', every=2, ray_dl=8, rim='none', alpha=(226, 206))
    fins[1]['fx'] = dict(col=gold, tip=C(76, 44, 80), rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 196))
    for i in (2, 3): fins[i]['fx'] = dict(col=orange, tip=C(72, 46, 64), rays='sparse', every=2, ray_dl=8, rim='none', alpha=(220, 198))
    fins[4]['fx'] = dict(col=gold, tip=C(76, 44, 80), rays='none', rim='none', alpha=(212, 192))
    im = cr.render(paired(cr, fins, f))
    y = tail_row(cr); streak(im, cr.x0 - 9, cr.x0, y, C(18, 4, 60)); return streak(im, cr.x0 - 6, cr.x0, y - 1, C(18, 4, 60))


# ------------------------------------------------------------------------------------------------ common snook 56x26
# photos (Centropomus undecimalis; aquarium, Mexico, plates): long and streamlined, L/D ~4.5, a CONCAVE sloping forehead and a
# projecting lower jaw; silver with an olive-grey back and a white belly, a jet-black LATERAL LINE from the gill cover to the end of
# the tail fork.  fins: TWO separate dorsals (spiny, then soft), a forked grey tail washed yellow, yellow pelvics and anal, pale
# pectorals.  render refs: ac taimen (long streamlined body), ac omul (silver, countershaded).
def common_snook(f):
    W, H = 56, 26
    cr = Creature(W, H)
    body(cr, W, H, L=45, depth=10.5, m=0.5, ped=0.3, snout=0.24, top_k=0.52, a_tail=1.4, a_head=0.8, bot_tail=1.4, bot_head=1.6,
         head_drop=-0.6, x_head=W - 3, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.38)
    back, flank, belly = (60, 14, 100), (78, 6, 100), (84, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.3 + hd(u) else (belly if v > 0.76 else flank))   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark([(x, ypos(cr, x, 0.42)) for x in range(cr.x0, at(cr, 0.86))], fixed=C(16, 4, 90))         # black lateral line
    V.apply(); finish(cr)
    jaw(cr, C(58, 10, 100))
    set_eye(cr, 0.84, 3, C(80, 18, 95))
    b = BEND[f]; grey, gtip, yel = C(66, 10, 100), C(72, 22, 96), C(74, 32, 94)
    fins = [fp.tail(cr, 7, 6, 'forked', bend=b * 0.8, fork=0.5),
            fp.spiny(cr, 0.52, 0.66, 5, every=2, valley=0.5, lean=0.4),
            fp.edge(cr, 0.3, 0.44, 4.5, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.2, 0.32, 4.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.82, 4, width=2, angle=62, flut=-FL[f])]
    fins[0]['fx'] = dict(col=grey, tip=gtip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 192))
    for i in (1, 2): fins[i]['fx'] = dict(col=grey, tip=C(70, 8, 100), rays='lines', every=2, ray_dl=8, rim='none', alpha=(208, 186))
    for i in (3, 4): fins[i]['fx'] = dict(col=yel, tip=C(78, 28, 96), rays='sparse', every=2, ray_dl=8, rim='none', alpha=(218, 196))
    fins[5]['fx'] = dict(col=C(78, 8, 100), tip=C(82, 6, 100), rays='none', rim='none', alpha=(196, 176))
    im = cr.render(paired(cr, fins, f))
    m = ypos(cr, cr.x0, 0.42); fin_px(im, [(cr.x0 - k, m) for k in range(1, 6)], C(18, 4, 90))     # line runs to the fork
    return im


# ------------------------------------------------------------------------------------------------ florida gar 58x22
# photos (Lepisosteus platyrhincus; Florida grass, aquarium, plates): a long cylindrical gar, L/D ~8, a SHORT BROAD BEAK (shorter
# than a longnose gar's); olive-brown back, olive-tan flank, a pale yellowish belly, dark round SPOTS all over the body, head and
# fins.  fins: dorsal and anal set far back, opposite each other, a rounded tail, pelvics at mid-body, small pectorals.
# render refs: bw silver arowana (long body, rear fins), ac burbot (spotted long body).
def florida_gar(f):
    W, H = 58, 22
    cr = Creature(W, H)
    xh = W - 10
    body(cr, W, H, L=42, depth=7.5, m=0.46, ped=0.5, snout=0.5, top_k=0.5, a_tail=2.2, a_head=2.4, bot_tail=2.2, bot_head=2.4,
         x_head=xh, yc=11)
    t, b_ = cr.prof[cr.x1]; mid = (t + b_) // 2
    for k in range(1, 9):                                                      # the beak: 3 px, narrowing to 2 px at the tip
        cr.prof[cr.x1 + 1] = (mid - 1, mid + 1) if k < 5 else (mid - 1, mid); cr.x1 += 1
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (50, 20, 95), (64, 22, 90), (76, 16, 90)
    V.fill(lambda x, y, u, v: back if v < 0.36 else (belly if v > 0.74 else flank))
    V.mark(dots(cr, 0.03, 0.78, 0.1, 0.85, 4, 3, shape=((0, 0), (1, 0)), jit=1, seed=7), dk=-5)       # round dark spots
    V.apply(); finish(cr)
    ex = xh - 2; cr.eye = (ex, cr.prof[ex][0] + 2, C(76, 20, 90))
    b = BEND[f]; mem, tip, dk = C(64, 24, 85), C(70, 20, 88), (C(28, 8, 80), 2, 2, 1)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.06, 0.16, 4, 'rounded', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.06, 0.18, 4, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.4, 3, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.68, 3, width=2, angle=58, flut=-FL[f])]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 192), spots=dk)
    return cr.render(paired(cr, fins, f, pect_u=0.7))


# ------------------------------------------------------------------------------------------------ pacu 48x38
# photos (Piaractus mesopotamicus; Bonito, aquarium, anglers' fish): a deep, compressed DISC, L/D ~1.8, a small blunt head; matte
# silver-grey with an olive sheen and fine dark speckles, a slate back, a yellow-orange wash on the chest and throat.  fins: a tall
# pointed dorsal, a small adipose, a long anal led by a darker ray, a forked dark-grey tail with a darker margin, small orange
# pelvics.  (Kept matte, as before.)  render refs: bw silver dollar (deep disc), ac baikal sturgeon (dark grey fins).
def pacu(f):
    W, H = 48, 38
    cr = Creature(W, H)
    # silhouette from side photos (Khoi, 25 Nov: rounder and fuller, natural curves, a blunter head, a small lower jaw, a peduncle
    # that narrows into the tail): a near-round disc (L/D ~1.55), the back arching evenly to the dorsal, the belly a matching
    # curve, a steep blunt forehead, a short snout with the mouth in front, the peduncle tapering to ~5 px before the tail flares.
    outline(cr, 13, 44, top=[(0, 17.4), (0.06, 16.9), (0.14, 15.4), (0.24, 12.3), (0.35, 9.8), (0.5, 8.3), (0.62, 8.4), (0.75, 10), (0.86, 13),
                             (0.94, 16.4), (0.98, 18.4), (1, 19.8)],
            bot=[(0, 22.6), (0.06, 23.1), (0.14, 24.6), (0.24, 27.4), (0.35, 29.5), (0.5, 31), (0.62, 31), (0.75, 30), (0.86, 27.8), (0.94, 25),
                 (0.98, 23), (1, 21.4)])                    # snout tip 3 px from the curve itself: no stepped nub
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45, tail_steps=0)

    def mat(x, y, u, v):
        # one matte silver-grey material; the slate back and the orange chest change HUE / CHROMA only (value stays on the flank
        # ramp, so the volume shading runs through them and nothing reads as a separate patch); edges mixed in 2 px clusters
        mix = ((x // 2) + y) % 2
        if v < 0.16 or (v < 0.26 and mix): return (60, 8, 225)
        w = max(0.0, 1 - math.hypot((u - 0.92) / 0.32, (v - 1.0) / 0.5))
        w = round(w * 3) / 3
        return (66, 6 + 22 * w, 110 - 46 * w)
    V.fill(mat)
    V.mark(dots(cr, 0.14, 0.74, 0.26, 0.66, 3, 3, seed=8), dk=-2)                                     # fine speckles
    V.apply(); finish(cr)
    xe = at(cr, 0.86); t, b_ = cr.prof[xe]; cr.eye = (xe, t + int(round((b_ - t) * 0.24)), C(70, 30, 80))
    b = BEND[f]; dk, dtip = C(56, 6, 230), C(62, 5, 230)
    xa = at(cr, 0.1)
    # fins (Khoi 25 Nov: a clear dorsal, an anal that balances it, a soft body-peduncle joint): the dorsal a tall pointed sail
    # on the crest of the back, its leading ray darkest; the anal a long-based fin mirroring it below - highest at the front,
    # tapering back to the peduncle; both dense enough at the base to read against the water
    fins = [fp.tail(cr, 9, 9, 'forked', bend=b * 0.7, fork=0.34),
            fp.edge(cr, 0.4, 0.6, 7.5, 'falcate', lean=0.55, flut=FL[f]),
            fp.edge(cr, 0.08, 0.44, 5, 'falcate', up=False, lean=0.45, flut=-FL[f]),
            fp.blade(cr, 0.58, 4, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.8, 3, width=2, angle=60, flut=-FL[f]),
            adipose(cr, xa, xa + 2, C(50, 6, 230), h=1)]
    fins[0]['fx'] = dict(col=dk, tip=dtip, rays='lines', every=2, ray_dl=8, rim='dark', rim_dl=10, alpha=(218, 198))
    for i in (1, 2): fins[i]['fx'] = dict(col=C(54, 6, 230), tip=C(60, 5, 230), rays='lines', every=2, ray_dl=8, rim='dark', rim_dl=12,
                                          alpha=(232, 212), lead=C(38, 6, 230))
    fins[3]['fx'] = dict(col=C(60, 28, 58), tip=C(66, 24, 60), rays='none', rim='none', alpha=(214, 192))
    fins[4]['fx'] = dict(col=C(66, 8, 220), tip=C(70, 6, 220), rays='none', rim='none', alpha=(190, 172))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ gulf sturgeon 64x22
# photos (Acipenser oxyrinchus desotoi; Suwannee River fish, USFWS plates): a long shark-like sturgeon, L/D ~7, a long POINTED
# snout, FOUR barbels in a row under the snout in front of the mouth, FIVE rows of bony SCUTES (a pale row along the back ridge,
# a row along each mid-flank, faint rows low on the belly), an olive-brown back over a grey-brown flank and a cream belly.  fins:
# the dorsal set far back, a HETEROCERCAL tail with a long upper lobe, big low pectorals, small pelvics and anal far back.
# render refs: ac baikal sturgeon (same family, in-style scutes), ac Biwa catfish (pale 1 px barbels, alpha ~206, swaying).
def gulf_sturgeon(f):
    W, H = 64, 22
    cr = Creature(W, H)
    body(cr, W, H, L=50, depth=8.5, m=0.56, ped=0.24, snout=0.2, top_k=0.52, a_tail=1.6, a_head=1.1, bot_tail=1.6, bot_head=1.3,
         x_head=W - 3, yc=10)
    narrow_mouth(cr, 2)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.36)
    back, flank, belly = (50, 14, 80), (62, 12, 82), (82, 10, 85)
    V.fill(lambda x, y, u, v: back if v < 0.34 else (belly if v > 0.72 else flank))
    for x in range(at(cr, 0.12), at(cr, 0.82), 4):                                                  # scute rows
        t = cr.prof[x][0]; V.mark([(x, t)], fixed=C(80, 10, 80)); V.mark([(x, t + 1)], dk=-2)
        ym = ypos(cr, x + 2, 0.46); V.mark([(x + 2, ym)], mat=(76, 8, 80)); V.mark([(x + 2, ym + 1)], dk=-3)
        V.mark([(x + 1, ypos(cr, x + 1, 0.78))], dk=-1)
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(72, 10, 80))
    bc = C(86, 10, 80)
    for k, dx in enumerate((5, 3)):                                                                 # barbels under the snout
        x = cr.x1 - dx; barbel(cr, (x, cr.prof[x][1] + 1), [(0, 1), (-1, 3)], bc, alpha=206, sway=FL[f] * (1 if k else -1))
    b = BEND[f]; mem, tip = C(60, 12, 82), C(66, 10, 82)
    tail = long_upper_lobe(fp.tail(cr, 7, 5, 'forked', bend=b * 0.6, fork=0.4), 3)
    fins = [tail,
            fp.edge(cr, 0.1, 0.19, 4, 'falcate', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.1, 0.17, 3.5, 'falcate', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.3, 3, width=2, angle=50, flut=FL[f]),
            fp.blade(cr, 0.76, 5, width=2, angle=46, flut=-FL[f])]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 190))
    return cr.render(paired(cr, fins, f))


NEW_SPECIES = ('cs_piracanjuba_swim_54x28_4f.png', 'cs_golden_dorado_swim_58x26_4f.png', 'cs_common_snook_swim_56x26_4f.png',
               'cs_florida_gar_swim_58x22_4f.png', 'cs_pacu_swim_48x38_4f.png', 'cs_gulf_sturgeon_swim_64x22_4f.png')
SPECIES = {
    'cs_piracanjuba_swim_54x28_4f.png': (piracanjuba, 54, 28, 1),
    'cs_golden_dorado_swim_58x26_4f.png': (golden_dorado, 58, 26, 1),
    'cs_common_snook_swim_56x26_4f.png': (common_snook, 56, 26, 1),
    'cs_florida_gar_swim_58x22_4f.png': (florida_gar, 58, 22, 1),
    'cs_pacu_swim_48x38_4f.png': (pacu, 48, 38, 1),
    'cs_gulf_sturgeon_swim_64x22_4f.png': (gulf_sturgeon, 64, 22, 1),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
