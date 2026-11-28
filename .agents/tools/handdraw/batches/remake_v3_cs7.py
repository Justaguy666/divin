"""Remake v3, clear spring batch 6 (bottom fish, 'move' sheets: rows move + idle, belly on the floor row): cambeva, cascarudo,
cascudo, fat sleeper, southern flounder.  Rendering: volume.py; torsos from benthic.flat_body (the pixel study of the bw / pf / ac
crawlers) or shapes.outline (flounder); checked against creature_style_standard.md.  Shape, pattern, fins, barbels from photos
(Wikimedia Commons, 25 Nov 2026).  Sizes kept.  Idle: same pose, fins / barbels breathe, tail at 60 %.
usage: python remake_v3_cs7.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature, EYE_W, EYE_K
from shapes import at, ypos, outline
import finpoly as fp
from paired import paired
from finkit import adipose, pectoral_over
from benthic import flat_body, floor_pectoral
from sp_a import BEND, FL


def amp(f, md):
    """gait amplitude: (tail bend, fin flutter) for this frame; idle keeps A-B-A-C, tail at 60 %, fins breathing"""
    k = 1.0 if md == 'move' else 0.6
    return BEND[f] * k, FL[f]


def lower_lobe(fin, extra=2):
    """pleco tail: the LOWER lobe longer than the upper (mirror of remake_cs2.long_upper_lobe)"""
    px = fin['px']; ymax = max(y for (x, y) in px); xs = [x for (x, y) in px if y == ymax]; xt = min(xs)
    v = px[(xt, ymax)]
    for k in range(1, extra + 1): px[(xt - k, ymax + (1 if k == extra else 0))] = v
    return fin


# ------------------------------------------------------------------------------------------------ cambeva 42x12
# photos (Trichomycterus spp. of the Brazilian highlands; plates and live fish): a long PENCIL catfish, L/D ~7, a broad flat head with
# tiny eyes on top, three pairs of short whisker BARBELS at the snout (nasal, maxillary, rictal); sand-tan with rows of irregular dark
# brown BLOTCHES, a darker back, a pale belly.  fins: dorsal and anal set far back, a rounded-truncate tail, small pectorals with a
# short filament, tiny pelvics.  render refs: bw farlowella / pf kuhli-type long bottom fish (flat belly on the floor), ac Biwa
# catfish (1 px pale barbels, alpha ~206, swaying).
def cambeva(f, md='move'):
    W, H = 42, 12
    cr = Creature(W, H)
    flat_body(cr, W, H, L=34, depth=6, m=0.45, ped=0.5, snout=0.62, a_tail=1.4, a_head=2.0, chin=0.14, tail_lift=0.26, x_head=W - 5)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.35)
    back, flank, belly = (54, 22, 72), (68, 24, 78), (78, 16, 82)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.05, 0.86, 0.05, 0.62, 3, 3, shape=((0, 0), (1, 0)), jit=1, seed=11), dk=-4)    # dark blotch rows
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 2, C(66, 20, 80))
    b, fl = amp(f, md); bc = C(74, 16, 80)
    t, b_ = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, t), [(2, -1), (3, -2)], bc, sway=-fl)                                     # nasal
    barbel(cr, (cr.x1 + 1, t + 1), [(2, 0), (4, 0)], bc, sway=fl)                                    # maxillary
    barbel(cr, (cr.x1, b_ - 1), [(2, 1), (3, 1)], bc, sway=0)                                        # rictal
    mem, tip = C(72, 22, 78), C(76, 18, 80)
    fins = [fp.tail(cr, 4, 3, 'truncate', bend=b * 0.6),
            fp.edge(cr, 0.18, 0.28, 3, 'rounded', lean=0.5, flut=fl),
            fp.edge(cr, 0.12, 0.22, 2, 'rounded', up=False, lean=0.5, flut=-fl),
            floor_pectoral(cr, 0.84, 3, h=1, flut=fl)]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 192),
                                    spots=(C(40, 14, 70), 3, 2, 1))
    return cr.render(paired(cr, fins, f, floor=True, anal=(0.04, 0.18, 3)))


# ------------------------------------------------------------------------------------------------ cascarudo 46x16
# photos (Callichthys callichthys; aquarium, Mitaraka): an elongate ARMOURED catfish, L/D ~4.5, a rounded flattened head, two rows of
# overlapping bony PLATES on each side meeting along a midline seam; olive grey-brown with a darker back and a tan belly; two pairs
# of LONG barbels from the snout corners; a tiny eye.  fins: a short dorsal led by a stout spine, an adipose spine, a big rounded
# dark tail, pectorals with a strong spine lying along the floor.  render refs: pf panda cory / bw sterbai cory (armoured catfish on
# the floor), ac Biwa catfish (barbels).
def cascarudo(f, md='move'):
    W, H = 46, 16
    cr = Creature(W, H)
    # silhouette traced off the side photos (not the generic flat_body, Khoi 25 Nov): an even, nearly cylindrical armoured body,
    # the back only gently convex, a DEEP peduncle (~0.6 of the depth), a rounded flattened head, the belly almost straight
    outline(cr, 8, 41, top=[(0, 9.4), (0.15, 8.4), (0.35, 7), (0.55, 6.4), (0.75, 6.8), (0.88, 8), (0.96, 9.6), (1, 11)],
            bot=[(0, 14), (0.15, 14.8), (0.3, 15), (0.8, 15), (0.92, 14.8), (1, 13.8)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (46, 14, 82), (56, 16, 84), (70, 14, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    joins = []
    for x0 in range(at(cr, 0.06), at(cr, 0.84), 3):                                                 # plate joins slanting from the seam
        t, b_ = cr.prof[x0]; m = (t + b_) // 2
        joins += [(x0 + (m - y) // 2, y) for y in range(t + 1, m)] + [(x0 - (y - m) // 2, y) for y in range(m + 1, b_ - 1)]
    V.mark(joins, dk=-2)
    V.mark([(x, (cr.prof[x][0] + cr.prof[x][1]) // 2) for x in range(at(cr, 0.04), at(cr, 0.86))], dk=-1)   # midline seam
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 2, C(66, 30, 80))
    b, fl = amp(f, md); bc = C(76, 12, 82)
    t, b_ = cr.prof[cr.x1]
    barbel(cr, (cr.x1 + 1, b_ - 2), [(2, 0), (4, 1)], bc, sway=fl)
    barbel(cr, (cr.x1 + 1, b_ - 1), [(2, 1), (3, 1)], bc, sway=-fl)
    dk, dtip = C(54, 14, 82), C(60, 12, 82)
    fins = [fp.tail(cr, 6, 5, 'rounded', bend=b * 0.6),
            fp.edge(cr, 0.52, 0.6, 3.5, 'falcate', lean=0.5, flut=fl),
            fp.edge(cr, 0.14, 0.17, 1.6, 'rounded', lean=0.3),
            floor_pectoral(cr, 0.84, 5, h=2, flut=fl)]
    fins[0]['fx'] = dict(col=dk, tip=dtip, rays='lines', every=2, ray_dl=8, rim='dark', rim_dl=8, alpha=(220, 200))
    fins[1]['fx'] = dict(col=C(58, 14, 84), tip=C(62, 12, 84), rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 194), lead=C(38, 10, 80))
    fins[2]['fx'] = dict(col=C(52, 12, 84), tip=C(56, 12, 84), rays='none', rim='none', alpha=(220, 210), lead=C(38, 10, 80))
    fins[3]['fx'] = dict(col=C(62, 14, 84), tip=C(66, 12, 84), rays='none', rim='none', alpha=(214, 194), lead=C(40, 10, 80))
    return cr.render(paired(cr, fins, f, floor=True, anal=(0.06, 0.2, 3)))


# ------------------------------------------------------------------------------------------------ cascudo 48x22
# photos (Hypostomus spp.; Raphael Covain, Bonito / Paraná fish): a PLECO - a flat belly under a high arched back, a broad flattened
# head with the eyes high, a sucker mouth under the snout; grey-tan to brown, covered in round dark SPOTS (body and fins).  fins: a
# tall SAIL dorsal with dark spots, a small adipose, a forked tail with the LOWER lobe longer, big pectorals with a thick spine and
# pelvics spread on the floor.  render refs: bw pleco-type bottom fish (flat belly, sail), ac lenok (round spots that keep the volume).
def cascudo(f, md='move'):
    W, H = 48, 22
    cr = Creature(W, H)
    # silhouette traced off the side photos: the head profile rises in a gently convex line from a low rounded snout to the
    # highest point at the dorsal origin (~0.4 of the length from the snout), the back then slopes down in a long straight line to a
    # slender peduncle; the belly is flat from the chin to the anal and lifts only toward the tail
    outline(cr, 10, 45, top=[(0, 16.4), (0.15, 15.4), (0.35, 13.2), (0.55, 10.8), (0.62, 10.3), (0.75, 11.3), (0.88, 13.2),
                             (0.96, 16), (1, 18)],
            bot=[(0, 20), (0.15, 20.6), (0.3, 21), (0.9, 21), (0.97, 20.6), (1, 20.2)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.4)
    back, flank, belly = (54, 18, 76), (64, 18, 78), (74, 14, 80)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.8 else flank))
    V.mark(dots(cr, 0.06, 0.9, 0.08, 0.74, 3, 3, seed=12), dk=-4)                                     # round dark spots
    V.apply(); finish(cr)
    xe = at(cr, 0.84); cr.eye = (xe, cr.prof[xe][0] + 1, C(64, 16, 80))
    b, fl = amp(f, md)
    mem, tip, sp = C(64, 16, 78), C(68, 14, 80), (C(36, 10, 70), 2, 2, 1)
    tail = lower_lobe(fp.tail(cr, 7, 6, 'forked', bend=b * 0.6, fork=0.4), 2)
    fins = [tail,
            fp.edge(cr, 0.42, 0.72, 8, 'rounded', lean=0.45, flut=fl),
            adipose(cr, at(cr, 0.12), at(cr, 0.15), C(58, 16, 78), h=1),
            floor_pectoral(cr, 0.8, 7, h=2, flut=fl),
            floor_pectoral(cr, 0.5, 4, h=1, flut=-fl)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(216, 196), spots=sp)
    fins[1]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 200), spots=sp, lead=C(40, 12, 76))
    fins[3]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(218, 198), spots=sp, lead=C(42, 12, 76))
    fins[4]['fx'] = dict(col=mem, tip=tip, rays='none', rim='none', alpha=(212, 192))
    return cr.render(paired(cr, fins, f, floor=True, anal=(0.06, 0.18, 3)))


# ------------------------------------------------------------------------------------------------ fat sleeper 42x22
# photos (Dormitator maculatus; aquarium, plates, field fish): a chunky sleeper goby, L/D ~3, a blunt rounded head with a small
# oblique mouth and a GOLD eye; dark olive-brown with darker mottled bars and a few pale flecks, a bright BLUE SHOULDER SPOT above
# the pectoral.  fins: a rounded spiny dorsal and a longer soft dorsal, both edged and dotted red-orange, a matching anal, a big
# rounded tail, a rounded pectoral.  render refs: bw eartheater (deep body, belly rows darkening), ac sculpins (resting bottom fish).
def fat_sleeper(f, md='move'):
    W, H = 42, 22
    cr = Creature(W, H)
    # silhouette traced off the side photos: a robust, rounded torpedo (it rests on the floor but is no flat-bellied bottom fish),
    # a blunt rounded head, a gently arched back, a ROUNDED belly touching the floor only under the middle, a deep peduncle
    outline(cr, 9, 39, top=[(0, 13.4), (0.15, 12), (0.35, 10), (0.55, 9.2), (0.72, 9.4), (0.85, 10.6), (0.94, 12.6), (1, 14.6)],
            bot=[(0, 18.6), (0.15, 19.6), (0.35, 20.6), (0.5, 21), (0.7, 21), (0.85, 20.6), (0.95, 19.2), (1, 17.4)])
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.42)
    back, flank, belly = (42, 14, 90), (52, 16, 88), (64, 14, 84)
    V.fill(lambda x, y, u, v: back if v < 0.3 else (belly if v > 0.78 else flank))
    V.mark(dots(cr, 0.08, 0.82, 0.12, 0.7, 4, 3, shape=((0, 0), (0, 1)), jit=1, seed=13), dk=-3)       # darker mottled bars
    V.mark(dots(cr, 0.14, 0.78, 0.3, 0.7, 6, 4, jit=1, seed=14), dk=2)                               # a few pale flecks
    x = at(cr, 0.74); y = ypos(cr, x, 0.38); V.mark([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)], fixed=C(56, 46, 255))
    V.apply(); finish(cr)
    xe = at(cr, 0.9); cr.eye = (xe, cr.prof[xe][0] + 3, C(72, 42, 80))
    b, fl = amp(f, md)
    mem, tip, red = C(56, 16, 84), C(60, 30, 50), (C(58, 42, 40), 3, 2, 1)
    xp = at(cr, 0.72); pectoral_over(cr, xp, cr.prof[xp][1] - 3, 5, 4, C(60, 16, 84), rim=None, a=210, flap=fl)
    fins = [fp.tail(cr, 7, 6, 'rounded', bend=b * 0.6),
            fp.spiny(cr, 0.5, 0.64, 4, every=2, valley=0.6, lean=0.3, kind='rounded'),
            fp.edge(cr, 0.2, 0.42, 5, 'rounded', lean=0.5, flut=fl),
            fp.edge(cr, 0.16, 0.3, 2.5, 'rounded', up=False, lean=0.5, flut=-fl)]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 198), spots=red)
    for i in (1, 2, 3): fins[i]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(218, 198), spots=red)
    return cr.render(paired(cr, fins, f, floor=True, pelvic_u=0.62))


# ------------------------------------------------------------------------------------------------ southern flounder 42x22
# photos (Paralichthys lethostigma; FDA specimens, field fish): a FLATFISH lying on the sand eyed side up - drawn as the flat oval
# seen at a low angle; olive-brown with diffuse darker blotches and a few pale flecks (no sharp ocelli in this species), both eyes
# close together on the head end, a fringe of low dorsal fin rays rippling along the whole top edge, a rounded tail.
# render refs: ac sculpins (flat resting bottom fish), pf ram (volume on a round body).  Body traced with shapes.outline.
def southern_flounder(f, md='move'):
    W, H = 42, 22
    cr = Creature(W, H)
    outline(cr, 8, 37, top=[(0, 14), (0.1, 12.4), (0.25, 9.8), (0.45, 8.4), (0.65, 8.6), (0.8, 9.8), (0.92, 12), (1, 14.6)],
            bot=[(0, 18.4), (0.1, 19.6), (0.25, 20.6), (0.45, 21), (0.65, 21), (0.8, 20.6), (0.92, 19.4), (1, 17.4)])
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.36)
    back, flank = (52, 20, 72), (58, 20, 74)
    V.fill(lambda x, y, u, v: back if v < 0.22 else flank)
    for u, v in ((0.2, 0.45), (0.38, 0.62), (0.55, 0.4), (0.7, 0.66), (0.3, 0.3)):                    # diffuse darker blotches
        x = at(cr, u); y = ypos(cr, x, v); V.mark([(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1), (x - 1, y)], dk=-2)
    V.mark(dots(cr, 0.1, 0.8, 0.2, 0.8, 5, 3, jit=1, seed=15), dk=1)                                 # pale flecks
    V.apply(); finish(cr)
    xe = at(cr, 0.88); te = cr.prof[xe][0]; cr.eye = (xe, te + 2, C(68, 30, 70))
    cr.extra += [(xe - 2, te + 1, EYE_W + (255,)), (xe - 2, te + 2, EYE_K + (255,))]               # the second eye close by
    b, fl = amp(f, md); ph = f if md == 'move' else (f % 2)
    fr = {}
    for x in range(at(cr, 0.06), at(cr, 0.84)):                                                    # rippling fringe dorsal
        hg = 1 + (1 if math.sin(x / 2.0 - ph * math.pi / 2) > 0 else 0)
        for k in range(1, hg + 1): fr[(x, cr.prof[x][0] - k)] = 1.0
    fringe = dict(px=fr, col=(0, 0, 0))
    mem, tip = C(64, 18, 76), C(70, 16, 78)
    fins = [fp.tail(cr, 5, 4, 'rounded', bend=b * 0.5), fringe]
    for fn in fins: fn['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(210, 190))
    return cr.render(paired(cr, fins, f, floor=True, pelvic=False, pect_u=0.74, pect_v=0.42))


NEW_SPECIES = ()
SPECIES = {
    'cs_cambeva_move_42x12_4f.png': (cambeva, 42, 12, 2),
    'cs_cascarudo_move_46x16_4f.png': (cascarudo, 46, 16, 2),
    'cs_cascudo_move_48x22_4f.png': (cascudo, 48, 22, 2),
    'cs_fat_sleeper_move_42x22_4f.png': (fat_sleeper, 42, 22, 2),
    'cs_southern_flounder_move_42x22_4f.png': (southern_flounder, 42, 22, 2),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle')], w, h).save(os.path.join(out, name)); print('built', name)
