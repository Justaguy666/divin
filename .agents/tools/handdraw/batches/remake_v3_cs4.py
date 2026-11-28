"""Remake v3, clear spring batch 4 (cichlids, sunfish, bass, sucker): pearl cichlid, chanchito, spotted sunfish, suwannee bass,
lake chubsucker.  Rendering: volume.py, checked against creature_style_standard.md.  Shape, pattern, fins from photos (Wikimedia
Commons / iNaturalist, 25 Nov 2026); pf / bw / ac refs only for how to render.  Sizes kept (moderate).
usage: python remake_v3_cs4.py  -> sheets in hd_paths.OUT"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_b4 import rear_fin
from remake_v3_cs3 import rows


def bar(cr, u, v0, v1, w=2):
    """a vertical bar w px wide between v0 and v1 (cichlid bars, eye bars)"""
    x0 = at(cr, u); return [(x, y) for x in range(x0, x0 + w) for y in range(cr.prof[x][0], cr.prof[x][1] + 1)
                            if v0 <= (y - cr.prof[x][0]) / max(1, cr.prof[x][1] - cr.prof[x][0]) <= v1]


# ------------------------------------------------------------------------------------------------ pearl cichlid 40x28
# photos (Geophagus brasiliensis; white-background studio fish, aquarium fish): deep oval eartheater (L/D ~2.3) with a long
# sloping forehead, the eye set high and well back, a terminal mouth; golden olive flank under an olive back, a pearly blue-white
# SPANGLE on nearly every scale (flank and cheek), one bold black BLOTCH at mid-side above the midline, a dark bar from the nape
# through the eye to the cheek.  fins: long spiny dorsal with red-orange tips, pointed soft dorsal and anal with spangle dots, a
# truncate tail with spangles and a red-orange edge, yellow pelvics with a pale leading edge.  render refs: pf german blue ram
# (spangles + one blotch on a cichlid), bw eartheater (deep body, belly rows darkening).
def pearl_cichlid(f):
    W, H = 40, 28
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=13, m=0.54, ped=0.36, snout=0.34, top_k=0.58, a_tail=1.6, a_head=1.4, bot_tail=1.6, bot_head=1.8, yc=14)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, belly = (56, 28, 90), (66, 32, 86), (72, 32, 84)
    V.fill(lambda x, y, u, v: back if v < 0.24 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.1, 0.84, 0.3, 0.8, 3, 2, seed=3), mat=(76, 12, 215))                          # pearl spangles
    x = at(cr, 0.5); y = ypos(cr, x, 0.36)                                                          # black mid-side blotch
    V.mark([(x - 1, y), (x, y), (x + 1, y), (x, y + 1), (x - 1, y + 1)], fixed=C(18, 6, 80))
    V.mark(bar(cr, 0.86, 0.0, 0.8, w=1), dk=-5)                                                     # nape - eye - cheek bar
    V.apply(); finish(cr)
    set_eye(cr, 0.86, 3, C(64, 36, 70))
    b = BEND[f]; sp = (C(82, 10, 215), 3, 2, 1)
    fins = [fp.tail(cr, 7, 6, 'truncate', bend=b * 0.6),
            fp.spiny(cr, 0.42, 0.74, 4, every=2, valley=0.6, lean=0.3),
            rear_fin(cr, 0.12, 0.42, 6, up=True, reach=6, flut=FL[f]),
            rear_fin(cr, 0.12, 0.34, 5, up=False, reach=5, flut=-FL[f]),
            fp.blade(cr, 0.6, 5, width=2, angle=52, flut=FL[f])]
    fins[0]['fx'] = dict(col=C(72, 40, 74), tip=C(62, 44, 44), tip_from=0.75, rays='lines', every=2, ray_dl=8, rim='none',
                         alpha=(218, 196), spots=sp)
    fins[1]['fx'] = dict(col=C(72, 18, 80), tip=C(60, 44, 38), tip_from=0.6, rays='lines', every=2, ray_dl=12, rim='none', alpha=(214, 194))
    fins[2]['fx'] = dict(col=C(72, 40, 74), tip=C(62, 44, 46), rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 198), spots=sp)
    fins[3]['fx'] = dict(col=C(72, 42, 80), tip=C(74, 38, 76), rays='none', rim='none', alpha=(218, 196), spots=sp)
    fins[4]['fx'] = dict(col=C(68, 40, 72), tip=C(72, 36, 76), rays='none', rim='none', alpha=(218, 198), lead=C(86, 8, 215))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ chanchito 42x32
# photos (Australoheros facetus; aquarium, Uruguay, Pampas streams): compact cichlid, L/D ~2.3, olive-yellow to bronze with six
# broad dark VERTICAL BARS from the dorsal base to the lower flank, blue-green iridescent scale dots between them, a black BLOTCH
# on a bar at mid-side, a RED eye.  fins: long spiny dorsal, dusky with a yellow-orange edge, pointed soft dorsal and anal with
# dark spots, a rounded YELLOW tail, dark pelvics.  render refs: pf german blue ram (bars + spiny dorsal), bw severum (deep
# barred body).
def chanchito(f):
    W, H = 42, 32
    cr = Creature(W, H)
    body(cr, W, H, L=31, depth=14, m=0.52, ped=0.38, snout=0.36, top_k=0.55, a_tail=1.5, a_head=1.7, bot_tail=1.4, bot_head=1.7, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, belly = (57, 26, 96), (67, 32, 94), (72, 30, 90)
    V.fill(lambda x, y, u, v: back if v < 0.22 else (belly if v > 0.76 else flank))
    for u in (0.12, 0.24, 0.36, 0.48, 0.6, 0.72): V.mark(bar(cr, u, 0.06, 0.78), dk=-4)              # vertical bars
    V.mark(dots(cr, 0.1, 0.8, 0.28, 0.7, 3, 3, seed=6), mat=(64, 22, 190))                           # blue-green scale dots
    x = at(cr, 0.42); y = ypos(cr, x, 0.44)                                                         # blotch on the 4th bar
    V.mark([(x + dx, y + dy) for dx in (-1, 0, 1, 2) for dy in (0, 1)], fixed=C(18, 6, 90))
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(46, 52, 30))
    b = BEND[f]; dk = (C(40, 16, 96), 3, 2, 1)
    fins = [fp.tail(cr, 6, 6, 'rounded', bend=b * 0.7),
            fp.spiny(cr, 0.36, 0.76, 5, every=2, valley=0.66, lean=0.3),
            rear_fin(cr, 0.12, 0.36, 6, reach=4, flut=FL[f]),
            rear_fin(cr, 0.12, 0.34, 5, up=False, reach=3, flut=-FL[f]),
            fp.blade(cr, 0.6, 5, width=2, angle=46, flut=FL[f])]
    fins[0]['fx'] = dict(col=C(76, 46, 94), tip=C(80, 42, 92), rays='lines', every=2, ray_dl=8, rim='none', alpha=(222, 200))
    fins[1]['fx'] = dict(col=C(60, 22, 96), tip=C(74, 44, 80), tip_from=0.55, rays='lines', every=2, ray_dl=10, rim='none', alpha=(218, 196))
    fins[2]['fx'] = dict(col=C(62, 26, 94), tip=C(72, 40, 84), rays='lines', every=2, ray_dl=8, rim='none', alpha=(220, 198), spots=dk)
    fins[3]['fx'] = dict(col=C(58, 22, 96), tip=C(64, 22, 94), rays='none', rim='none', alpha=(218, 196), spots=dk)
    fins[4]['fx'] = dict(col=C(46, 14, 100), tip=C(52, 12, 100), rays='none', rim='none', alpha=(222, 200))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ spotted sunfish 40x30
# photos (Lepomis punctatus; Florida springs and rivers): deep round sunfish, L/D ~2; olive-bronze back and upper flank, a small
# black SPECK on every scale (rows of specks over flank and head), spring males with a rust-orange breast and lower flank, a RED
# eye, a short black ear flap with a thin pale rim.  fins: spiny + soft dorsal joined, dusky olive; rounded soft dorsal and anal;
# an emarginate tail with a darker edge; dusky orange pelvics.  render refs: bw eartheater (deep body, darker coloured belly),
# ac lenok (spots that keep the volume).
def spotted_sunfish(f):
    W, H = 40, 30
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=15, m=0.5, ped=0.3, snout=0.3, top_k=0.56, a_tail=1.6, a_head=1.7, bot_tail=1.6, bot_head=1.8, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45)
    back, flank, rust = (54, 22, 100), (61, 24, 94), (64, 34, 60)

    def breast(x, y, u, v):                                    # rust breast of spring males, its top edge mixed in 2 px clusters
        t = 0.7 - 0.1 * max(0.0, u - 0.4)
        return u > 0.34 and (v > t or (v > t - 0.08 and ((x // 2) + y) % 2 == 0))
    V.fill(lambda x, y, u, v: rust if breast(x, y, u, v) else (back if v < 0.22 else flank))
    V.mark(dots(cr, 0.08, 0.84, 0.14, 0.84, 3, 3, seed=5), dk=-5)                                    # a black speck per scale
    xe = at(cr, 0.8); ye = ypos(cr, xe, 0.4)                                                        # short black ear flap, pale rim
    V.mark([(xe - k, ye) for k in range(3)] + [(xe - k, ye + 1) for k in range(2)], fixed=C(14, 4, 250))
    V.mark([(xe - k, ye + 2) for k in range(2)], fixed=C(74, 10, 95))
    V.apply(); finish(cr)
    set_eye(cr, 0.9, 4, C(46, 52, 30))
    b = BEND[f]; dusk, dtip = C(58, 18, 96), C(62, 16, 96)
    fins = [fp.tail(cr, 6, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.44, 0.74, 4.5, every=2, valley=0.6, lean=0.3, kind='low'),
            fp.edge(cr, 0.2, 0.46, 5.5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.16, 0.36, 5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.64, 5, width=3, angle=38, flut=FL[f])]
    fins[0]['fx'] = dict(col=dusk, tip=dtip, rays='lines', every=2, ray_dl=8, rim='dark', rim_dl=8, alpha=(214, 190))
    for i in (1, 2): fins[i]['fx'] = dict(col=dusk, tip=dtip, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 190))
    fins[3]['fx'] = dict(col=C(56, 28, 66), tip=C(60, 26, 70), rays='sparse', every=2, ray_dl=8, rim='dark', rim_dl=8, alpha=(216, 192))
    fins[4]['fx'] = dict(col=C(54, 36, 54), tip=C(60, 32, 58), rays='none', rim='none', alpha=(222, 200))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ suwannee bass 48x28
# photos (Micropterus notius; field guide plate, Florida fish): chunky small bass, L/D ~3.3, a big head; golden olive-brown with
# dark mottled saddles, a row of dark vertical-diamond BLOTCHES along the midline joined into a jagged band, dark lines slanting
# back from the eye over the cheek, a RED eye, turquoise-blue cheek, chin and breast (males).  fins: spiny dorsal joined to a
# higher rounded soft dorsal by a notch, an emarginate tail, yellow-olive anal and pelvics, clear pectorals.  render refs: bw
# dwarf pike cichlid (a blotch row on a long body), ac lenok (bronze predator).
def suwannee_bass(f):
    W, H = 48, 28
    cr = Creature(W, H)
    body(cr, W, H, L=38, depth=12, m=0.52, ped=0.32, snout=0.36, top_k=0.54, a_tail=1.6, a_head=1.4, bot_tail=1.6, bot_head=1.7, yc=14)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, belly, turq = (54, 24, 92), (64, 26, 88), (72, 24, 90), (70, 16, 200)

    def chin(x, y, u, v):                                      # turquoise chin and lower cheek of males, edge mixed
        return v > 0.68 and (u > 0.8 or (u > 0.72 and ((x // 2) + y) % 2 == 0))
    V.fill(lambda x, y, u, v: turq if chin(x, y, u, v) else (back if v < 0.28 else (belly if v > 0.74 else flank)))
    for u in (0.3, 0.48, 0.64):                                                                     # mottled saddles
        x = at(cr, u); V.mark([(x, ypos(cr, x, 0.06)), (x + 1, ypos(cr, x + 1, 0.06)), (x, ypos(cr, x, 0.16))], dk=-2)
    for u in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7):                                                    # midline diamond blotches
        x = at(cr, u); y = ypos(cr, x, 0.46)
        V.mark([(x, y - 1), (x - 1, y), (x, y), (x + 1, y), (x, y + 1)], dk=-5)
        V.mark([(x + 2, y), (x + 3, y)], dk=-3)                                                     # joined into a band
    xe = at(cr, 0.88); ye = cr.prof[xe][0] + 3                                                      # cheek lines
    V.mark([(xe - 2, ye), (xe - 3, ye + 1), (xe - 2, ye + 2), (xe - 3, ye + 3)], dk=-4)
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(46, 50, 30))
    b = BEND[f]; mem, tip, yel = C(64, 20, 92), C(68, 18, 92), C(70, 30, 90)
    fins = [fp.tail(cr, 7, 6, 'emarginate', bend=b * 0.7),
            fp.spiny(cr, 0.46, 0.7, 4, every=2, valley=0.5, lean=0.3),
            fp.edge(cr, 0.2, 0.44, 5, 'rounded', lean=0.6, flut=FL[f]),
            fp.edge(cr, 0.18, 0.32, 4.5, 'rounded', up=False, lean=0.6, flut=-FL[f]),
            fp.blade(cr, 0.62, 4, width=2, angle=46, flut=FL[f]),
            fp.blade(cr, 0.76, 3, width=2, angle=60, flut=-FL[f])]
    fins[0]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=8, rim='dark', rim_dl=8, alpha=(214, 190))
    for i in (1, 2): fins[i]['fx'] = dict(col=mem, tip=tip, rays='lines', every=2, ray_dl=10, rim='none', alpha=(212, 188))
    for i in (3, 4): fins[i]['fx'] = dict(col=yel, tip=C(74, 26, 90), rays='none', rim='none', alpha=(214, 192))
    fins[5]['fx'] = dict(col=C(76, 10, 92), tip=C(80, 8, 92), rays='none', rim='none', alpha=(176, 158))
    return cr.render(paired(cr, fins, f))


# ------------------------------------------------------------------------------------------------ lake chubsucker 44x30
# photos (Erimyzon sucetta adults; field guide plate, Florida / New York fish): stout oval sucker, L/D ~3, a small mouth under the
# snout; golden bronze with LARGE dark-edged scales in a net, an olive back, a pale cream belly, a golden-orange eye.  fins: a
# HIGH rounded dorsal at mid-body, a moderately forked tail, amber fins with orange lower fins.  (Young fish carry a black
# lateral band; the adult is drawn.)  render refs: ac omul (scaled back), pf white cloud / bw diamond tetra (scale rows that
# keep the volume).
def lake_chubsucker(f):
    W, H = 44, 30
    cr = Creature(W, H)
    body(cr, W, H, L=33, depth=12, m=0.48, ped=0.34, snout=0.32, top_k=0.54, a_tail=1.6, a_head=1.6, bot_tail=1.6, bot_head=1.8,
         head_drop=0.3, yc=15)
    narrow_mouth(cr, 3)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.45)
    back, flank, belly = (58, 24, 92), (70, 30, 86), (78, 26, 86)
    V.fill(lambda x, y, u, v: back if v < 0.26 else (belly if v > 0.76 else flank))
    V.mark(dots(cr, 0.08, 0.82, 0.06, 0.66, 3, 2, shape=((0, 0), (1, 0))), dk=-2)                    # dark-edged scale net
    V.apply(); finish(cr)
    set_eye(cr, 0.88, 3, C(64, 44, 62))
    b = BEND[f]; amb, atip, org = C(72, 34, 78), C(68, 40, 62), C(68, 42, 60)
    fins = [fp.tail(cr, 7, 6, 'forked', bend=b * 0.7, fork=0.35),
            fp.edge(cr, 0.4, 0.66, 7, 'rounded', lean=0.3, flut=FL[f]),
            fp.edge(cr, 0.14, 0.28, 4.5, 'rounded', up=False, lean=0.5, flut=-FL[f]),
            fp.blade(cr, 0.44, 4, width=2, angle=48, flut=FL[f]),
            fp.blade(cr, 0.78, 4, width=2, angle=58, flut=-FL[f])]
    fins[0]['fx'] = dict(col=amb, tip=atip, tip_from=0.7, rays='lines', every=2, ray_dl=8, rim='none', alpha=(214, 192))
    fins[1]['fx'] = dict(col=amb, tip=C(76, 30, 80), rays='lines', every=2, ray_dl=8, rim='none', alpha=(212, 190))
    for i in (2, 3, 4): fins[i]['fx'] = dict(col=org, tip=C(72, 38, 62), rays='sparse', every=2, ray_dl=8, rim='none', alpha=(216, 194))
    return cr.render(paired(cr, fins, f))


NEW_SPECIES = ()
SPECIES = {
    'cs_pearl_cichlid_swim_40x28_4f.png': (pearl_cichlid, 40, 28, 1),
    'cs_chanchito_swim_42x32_4f.png': (chanchito, 42, 32, 1),
    'cs_spotted_sunfish_swim_40x30_4f.png': (spotted_sunfish, 40, 30, 1),
    'cs_suwannee_bass_swim_48x28_4f.png': (suwannee_bass, 48, 28, 1),
    'cs_lake_chubsucker_swim_44x30_4f.png': (lake_chubsucker, 44, 30, 1),
}

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
