"""Remake v3, clear spring batch 2 (small silver / gold swimmers): buenos aires tetra, moenkhausia bonita, yellowtail lambari,
coastal shiner, ironcolor shiner, tidewater silverside.  Rendering: volume.py (base tone = lightest broad region, belly
darkening one step per row, no highlight streak).  Shape, pattern, fins from photos (Wikimedia Commons, 25 Nov 2026); pf / bw /
ac refs only for how to render: silver fish read on bw diamond tetra, ac ohrid spirlin, pf white cloud - a back 1-2 steps
darker, the base tone broad, the belly still darkening to L ~0.25.  Sizes trimmed a little (moderate, Khoi).
usage: python remake_v3_cs2.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rr_common import hd
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL


def streak(im, x0, x1, y, col, a=220):
    """a dark streak through the middle rays of the tail (only on fin pixels, alpha 1-249)"""
    px = im.load()
    for x in range(x0, x1 + 1):
        for yy in (y,):
            if 0 <= x < im.width and 0 <= yy < im.height and 0 < px[x, yy][3] < 250: px[x, yy] = col + (a,)
    return im


def eye_top(im, cr, col):
    """iris colour above the eye highlight (red-topped tetra eyes): one pixel, only on the body"""
    ex, ey, _ = cr.eye
    if (ex, ey - 2) in cr.body: im.load()[ex, ey - 2] = col + (255,)
    return im


def tail_row(cr):
    t, b = cr.prof[cr.x0]; return (t + b) // 2


# ------------------------------------------------------------------------------------------------ buenos aires tetra 36x26
# photos (Psalidodon anisitsi): classic tetra, L/D ~2.8; silver flank with a faint blue-silver line above the midline, olive-grey
# back, pale belly; a black WEDGE on the peduncle running on as a streak through the middle rays of the tail (a dark cross with
# the red lobes); caudal lobes, anal, pelvics and adipose RED, dorsal red at the base with a pale tip; red top of the eye.
def buenos_aires_tetra(f):
    W, H = 36, 26
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=10, m=0.5, ped=0.34, snout=0.3, top_k=0.55, a_tail=1.5, a_head=1.6, bot_tail=1.5, bot_head=1.7, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-2, -1), belly=(-4, -3, -2, -1), frac=0.45)
    back, silver, belly = (66, 10, 110), (80, 5, 215), (82, 4, 100)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (belly if v > 0.72 else silver))
    V.mark([(x, ypos(cr, x, 0.4)) for x in range(at(cr, 0.16), at(cr, 0.72))], mat=(79, 11, 232))     # blue-silver line (hue, not a lighter streak)
    xh = at(cr, 0.74); V.mark([(xh, ypos(cr, xh, 0.32)), (xh, ypos(cr, xh, 0.32) + 1)], dk=-3)          # faint humeral mark
    wedge = [(x, y) for x in range(cr.x0, at(cr, 0.13) + 1) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)
             if abs(y - (cr.prof[x][0] + cr.prof[x][1]) / 2) <= 0.6 + (at(cr, 0.13) - x) * 0.2]
    V.mark(wedge, fixed=C(18, 4, 90))
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(46, 50, 32))
    red, rtip = C(50, 52, 30), C(56, 48, 34)
    b = BEND[f]
    fins = [fp.tail(cr, 7, 6, 'forked', bend=b * 0.8),
            fp.edge(cr, 0.44, 0.58, 5, 'triangle', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.4, 4, 'falcate', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.56, 4, width=2, angle=40, flut=FL[f]),
            fp.edge(cr, 0.12, 0.17, 1.6, 'rounded', lean=0.2)]
    fins[0]['fx'] = dict(col=red, tip=rtip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(216, 196))
    fins[1]['fx'] = dict(col=red, tip=C(84, 6, 90), tip_from=0.55, rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 190))
    fins[2]['fx'] = dict(col=red, tip=rtip, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(212, 192))
    fins[3]['fx'] = dict(col=red, tip=rtip, rays='none', rim='none', alpha=(216, 196))
    fins[4]['fx'] = dict(col=red, tip=red, rays='none', rim='none', alpha=(220, 210))
    im = cr.render(paired(cr, fins, f))
    streak(im, cr.x0 - 7, cr.x0, tail_row(cr), C(20, 4, 90))
    return eye_top(im, cr, C(46, 50, 32))


# ------------------------------------------------------------------------------------------------ moenkhausia bonita 36x26
# photos (Moenkhausia bonita, live): small tetra, L/D ~3.1; translucent olive-gold with a fine scale net (the pale midline shine is
# left out: a light streak reads glossy, Khoi 25 Nov), a big eye with a RED top, a black WEDGE on the peduncle into the tail base; tail with yellow-orange lobes and
# BLACK tips, dorsal and anal yellow with an orange tip, small pale pelvics, adipose.
def moenkhausia_bonita(f):
    W, H = 36, 26
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=9, m=0.48, ped=0.32, snout=0.3, top_k=0.56, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7, yc=12)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-2, -1), belly=(-4, -3, -2, -1), frac=0.45)
    back, gold, belly = (62, 20, 100), (72, 24, 88), (76, 18, 80)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (belly if v > 0.7 else gold))
    V.mark(dots(cr, 0.12, 0.7, 0.18, 0.4, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                        # fine scale net (upper)
    wedge = [(x, y) for x in range(cr.x0, at(cr, 0.15) + 1) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)
             if abs(y - (cr.prof[x][0] + cr.prof[x][1]) / 2) <= 0.5 + (at(cr, 0.15) - x) * 0.22]
    V.mark(wedge, fixed=C(18, 4, 90))
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(70, 40, 80))
    b = BEND[f]; yel, org, blk = C(72, 52, 78), C(62, 56, 55), C(22, 4, 90)
    fins = [fp.tail(cr, 7, 6, 'forked', bend=b * 0.8),
            fp.edge(cr, 0.44, 0.58, 5, 'triangle', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.14, 0.38, 4, 'falcate', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.56, 3, width=2, angle=42, flut=FL[f]),
            fp.edge(cr, 0.12, 0.17, 1.6, 'rounded', lean=0.2)]
    fins[0]['fx'] = dict(col=yel, tip=blk, tip_from=0.68, rays='none', rim='none', alpha=(214, 200))
    fins[1]['fx'] = dict(col=C(76, 36, 84), tip=org, tip_from=0.6, rays='lines', every=2, ray_dl=8, rim='none', alpha=(210, 190))
    fins[2]['fx'] = dict(col=C(76, 34, 84), tip=org, tip_from=0.7, rays='sparse', every=2, ray_dl=8, rim='none', alpha=(206, 188))
    fins[3]['fx'] = dict(col=C(80, 14, 88), tip=C(84, 10, 88), rays='none', rim='none', alpha=(196, 180))
    fins[4]['fx'] = dict(col=C(72, 30, 82), tip=C(72, 30, 82), rays='none', rim='none', alpha=(214, 206))
    im = cr.render(paired(cr, fins, f))
    return eye_top(im, cr, C(48, 54, 30))


# ------------------------------------------------------------------------------------------------ yellowtail lambari 38x28
# photos (Astyanax lacustris): deep silver characin, L/D ~2.6, BIG mirror scales in rows, a faint dark humeral oval behind the
# gill, a black caudal spot running as a streak through the middle of the tail; tail lobes, anal, pelvics and adipose bright
# YELLOW, dorsal yellow-washed.
def yellowtail_lambari(f):
    W, H = 38, 28
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=11, m=0.46, ped=0.28, snout=0.28, top_k=0.55, a_tail=1.5, a_head=1.5, bot_tail=1.5, bot_head=1.7, yc=13)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-2, -1), belly=(-4, -3, -2, -1), frac=0.45)
    back, silver, belly = (68, 8, 112), (82, 4, 100), (84, 3, 90)
    V.fill(lambda x, y, u, v: back if v < 0.22 else (belly if v > 0.74 else silver))
    V.mark(dots(cr, 0.1, 0.76, 0.22, 0.72, 3, 2, shape=((0, 0), (1, 0))), dk=-1)                       # scale rows (mirror scales)
    xh = at(cr, 0.73); yh = ypos(cr, xh, 0.36)
    V.mark([(xh - 1, yh), (xh, yh), (xh + 1, yh), (xh, yh + 1)], dk=-4)                                 # humeral oval
    xs = cr.x0; ys = tail_row(cr)
    V.mark([(x, y) for x in range(xs, xs + 3) for y in (ys - 1, ys, ys + 1)], fixed=C(18, 4, 90))       # caudal spot
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(60, 30, 80))
    b = BEND[f]; yel, ytip = C(80, 66, 96), C(84, 56, 98)
    fins = [fp.tail(cr, 8, 7, 'forked', bend=b * 0.8),
            fp.edge(cr, 0.42, 0.56, 5.5, 'triangle', lean=0.5, flut=FL[f]),
            fp.edge(cr, 0.12, 0.38, 4, 'falcate', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.56, 4, width=2, angle=40, flut=FL[f]),
            fp.edge(cr, 0.1, 0.16, 1.6, 'rounded', lean=0.2)]
    fins[0]['fx'] = dict(col=yel, tip=ytip, rays='lines', every=2, ray_dl=6, rim='none', alpha=(222, 204))
    fins[1]['fx'] = dict(col=C(82, 30, 96), tip=C(86, 20, 96), rays='lines', every=2, ray_dl=7, rim='none', alpha=(206, 186))
    fins[2]['fx'] = dict(col=yel, tip=ytip, rays='sparse', every=2, ray_dl=6, rim='none', alpha=(214, 196))
    fins[3]['fx'] = dict(col=yel, tip=ytip, rays='none', rim='none', alpha=(216, 198))
    fins[4]['fx'] = dict(col=yel, tip=yel, rays='none', rim='none', alpha=(222, 212))
    im = cr.render(paired(cr, fins, f))
    return streak(im, cr.x0 - 8, cr.x0, ys, C(20, 4, 90))


# ------------------------------------------------------------------------------------------------ coastal shiner 36x22
# photos (Notropis petersoni): slim minnow, L/D ~4.6; olive back with dark-edged scales, a BROAD dusky steel-blue lateral band
# from the snout through the eye to the tail base, silver below it, pale belly, clear fins with a forked tail.
def coastal_shiner(f):
    W, H = 36, 22
    cr = Creature(W, H)
    body(cr, W, H, L=28, depth=6.5, m=0.48, ped=0.38, snout=0.32, top_k=0.52, a_tail=1.4, a_head=1.6, bot_tail=1.4, bot_head=1.7, yc=10)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, silver = (64, 14, 102), (80, 5, 200)
    V.fill(lambda x, y, u, v: back if v < 0.38 else silver)
    V.mark(dots(cr, 0.12, 0.8, 0.0, 0.3, 3, 2), dk=-1)                                                  # dark-edged back scales
    band = []
    for x in range(cr.x0, cr.x1 + 1):
        t, b_ = cr.prof[x]; y0 = int(round(t + (b_ - t) * 0.45))
        band += [(x, y0), (x, y0 + 1)] if b_ - t >= 5 else [(x, y0)]
    V.mark(band, mat=(38, 16, 250))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 2, C(70, 10, 100))
    b = BEND[f]; clr, ctip = C(78, 10, 98), C(84, 8, 98)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=b),
            fp.edge(cr, 0.48, 0.6, 4.5, 'triangle', lean=0.5),
            fp.edge(cr, 0.2, 0.34, 3.5, 'triangle', up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.56, 3, width=2, angle=45)]
    for i, fn in enumerate(fins):
        fn['fx'] = dict(col=clr, tip=ctip, rays='lines' if i < 3 else 'none', every=2, ray_dl=8, rim='none', alpha=(188, 168))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ ironcolor shiner 34x22
# photos (Notropis chalybaeus, FWS): slim minnow, L/D ~4.7, golden amber; olive back with dark-edged scales, a BLACK band from the
# lips through the eye to the tail base with a pale gold stripe riding on top of it, pale gold belly; clear amber fins with a
# tangerine blush on the lower fins (breeding).
def ironcolor_shiner(f):
    W, H = 34, 22
    cr = Creature(W, H)
    body(cr, W, H, L=27, depth=5.8, m=0.54, ped=0.4, snout=0.36, top_k=0.46, a_tail=1.7, a_head=1.5, bot_tail=1.7, bot_head=1.6, yc=10)   # spritesig 27 Nov
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, gold, belly = (58, 24, 92), (70, 30, 80), (76, 22, 78)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.72 else gold))
    V.mark(dots(cr, 0.12, 0.8, 0.0, 0.25, 3, 2), dk=-1)
    band, pale = [], []
    for x in range(cr.x0, cr.x1 + 1):
        t, b_ = cr.prof[x]; y0 = int(round(t + (b_ - t) * 0.5))
        band += [(x, y0), (x, y0 + 1)] if b_ - t >= 5 else [(x, y0)]
        if b_ - t >= 4 and x < cr.x1 - 2: pale.append((x, y0 - 1))
    V.mark(pale, fixed=C(84, 26, 88)); V.mark(band, fixed=C(20, 6, 80))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 2, C(64, 30, 70))
    b = BEND[f]; amb, atip, blush = C(76, 22, 82), C(82, 18, 84), C(68, 40, 56)
    fins = [fp.tail(cr, 7, 5.4, 'forked', bend=b, fork=0.62),
            fp.edge(cr, 0.5, 0.6, 4.8, 'falcate', lean=0.6),
            fp.edge(cr, 0.22, 0.32, 3.2, 'falcate', up=False, lean=0.6, flut=-FL[f] * 0.5),
            fp.blade(cr, 0.56, 3, width=2, angle=45)]
    fins[0]['fx'] = dict(col=amb, tip=atip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(196, 176))
    fins[1]['fx'] = dict(col=amb, tip=atip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(196, 176))
    for i in (2, 3): fins[i]['fx'] = dict(col=blush, tip=C(74, 32, 60), rays='none', rim='none', alpha=(204, 186))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ tidewater silverside 36x20
# photos (Menidia beryllina): slender glassy pencil, L/D ~6; translucent straw-green with a net of dark-edged scales on the back,
# a bright SILVER lateral stripe with a dark upper edge from the pectoral to the tail, a big eye, two small dorsals (spiny first),
# a long sickle anal, a deeply forked tail; fins nearly clear.
def tidewater_silverside(f):
    W, H = 36, 20
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=5.5, m=0.56, ped=0.3, snout=0.32, top_k=0.48, a_tail=1.4, a_head=1.4, bot_tail=1.4, bot_head=1.6, yc=9)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.35)
    straw, belly = (76, 14, 100), (80, 8, 95)
    V.fill(lambda x, y, u, v: straw if v < 0.6 + hd(u) else belly)   # hd(): back colour over the head (Khoi 28 Nov)
    V.mark(dots(cr, 0.2, 0.8, 0.0, 0.3, 3, 2), dk=-1)
    edge, stripe = [], []
    for x in range(at(cr, 0.04), at(cr, 0.8)):
        t, b_ = cr.prof[x]; y0 = int(round(t + (b_ - t) * 0.52))
        edge.append((x, y0 - 1)); stripe.append((x, y0))
    V.mark(edge, fixed=C(42, 10, 110)); V.mark(stripe, fixed=C(90, 4, 200))
    V.apply(); finish(cr); cr.ol_bottom = 24                     # pale slim body: the belly edge needs a firmer outline
    set_eye(cr, 0.9, 2, C(78, 8, 100))
    b = BEND[f]; clr, ctip = C(80, 10, 100), C(86, 8, 100)
    fins = [fp.tail(cr, 7, 5, 'forked', bend=b, fork=0.6),
            fp.edge(cr, 0.5, 0.56, 2.5, 'triangle', lean=0.4),
            fp.edge(cr, 0.3, 0.4, 3.5, 'falcate', lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, 0.14, 0.44, 3.5, 'falcate', up=False, lean=0.6, flut=-FL[f] * 0.5)]
    for fn in fins: fn['fx'] = dict(col=clr, tip=ctip, rays='lines', every=2, ray_dl=7, rim='none', alpha=(176, 156))
    return cr.render(paired(cr, fins, f))


NEW_SPECIES = ('cs_buenos_aires_tetra_swim_36x26_4f.png', 'cs_moenkhausia_bonita_swim_36x26_4f.png',
               'cs_yellowtail_lambari_swim_38x28_4f.png', 'cs_coastal_shiner_swim_36x22_4f.png',
               'cs_ironcolor_shiner_swim_34x22_4f.png', 'cs_tidewater_silverside_swim_36x20_4f.png')
SPECIES = {
    'cs_buenos_aires_tetra_swim_36x26_4f.png': (buenos_aires_tetra, 36, 26, 1),
    'cs_moenkhausia_bonita_swim_36x26_4f.png': (moenkhausia_bonita, 36, 26, 1),
    'cs_yellowtail_lambari_swim_38x28_4f.png': (yellowtail_lambari, 38, 28, 1),
    'cs_coastal_shiner_swim_36x22_4f.png': (coastal_shiner, 36, 22, 1),
    'cs_ironcolor_shiner_swim_34x22_4f.png': (ironcolor_shiner, 34, 22, 1),
    'cs_tidewater_silverside_swim_36x20_4f.png': (tidewater_silverside, 36, 20, 1),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
