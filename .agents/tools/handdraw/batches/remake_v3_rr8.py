"""Remake v3, rocky river (rr) batch 8 - patch #60 (29 Nov 2026): the six silver cyprinids (asp, chub, dace, danube roach, nase,
bleak) read as one fish - same two-tone silver body, same triangle fins, same orange lower fins.  Bodies stay the photo
tracings of rr2/rr3/rr4; each now carries the marks that tell the species apart in life:
  asp           steel-BLUE back, a long deeply forked tail, falcate (concave) dorsal and anal, lower fins only faintly reddish
  chub          bronze-olive back, the dark-edged scale net, a CONVEX (rounded) red-orange anal, dark grey dorsal and tail
  dace          olive back, a warm YELLOWISH flank, pale yellow fins, a concave (falcate) anal
  danube roach  deeper body, greenish-blue back, rows of dark spots along the scale rows (no net), RED eye, red lower fins and a
                reddish tint on dorsal and tail
  nase          dark grey back, a BLUNT overhanging snout (the belly line stops short of the nose), bright orange-red lower fins,
                grey falcate dorsal
  bleak         small and thin, the brightest silver, a narrow blue-green back line, clear grey-green fins, long anal
Fin colours chosen dark enough for the light rr water (L 0.72), so the batch-1 x0.70 fin patch is no longer needed for dace / bleak.
No back highlight, no mouths.  usage: python remake_v3_rr8.py -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import at
import finpoly as fp
from paired import paired
from sp_a import BEND, FL
from remake_v3_fs1 import eye_at
from remake_v3_fs2 import fx
from remake_v3_rr2 import scale_net
from rr_common import traced, hd


def fins_of(cr, f, tail, dors, anal, pect, cols, dkind='triangle', akind='triangle', alpha=(222, 204)):
    b = BEND[f]
    fins = [fp.tail(cr, tail[0], tail[1], 'forked', bend=b, fork=tail[2]),
            fp.edge(cr, dors[0], dors[1], dors[2], dkind, lean=0.5, flut=FL[f] * 0.5),
            fp.edge(cr, anal[0], anal[1], anal[2], akind, up=False, lean=0.5, flut=-FL[f] * 0.5),
            fp.blade(cr, pect[0], pect[1], width=2, angle=45, flut=FL[f])]
    fx(fins, *[dict(col=c, tip=t, alpha=alpha) for c, t in cols])
    return fins


def asp(f):
    cr = Creature(60, 24)
    traced(cr, 8, 56, tail=110, snout=515, mid=211, yc=12, tilt=26,
           top=[(110, 192), (160, 180), (240, 167), (320, 164), (400, 172), (440, 182), (480, 202), (515, 240)],
           bot=[(110, 230), (160, 242), (240, 254), (320, 260), (400, 260), (440, 257), (480, 252), (515, 250)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 16, 250) if v < 0.3 + hd(u) else (84, 4, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.34, C(72, 10, 90))
    g = C(42, 10, 245); r = C(58, 22, 40)
    fins = fins_of(cr, f, (9, 7, 0.68), (0.5, 0.62, 5.5), (0.1, 0.27, 4.5), (0.82, 5), ((g, C(34, 12, 245)), (g, C(36, 10, 245)), (r, g), (r, r)),
                   dkind='falcate', akind='falcate')
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def chub(f):
    cr = Creature(50, 22)
    traced(cr, 7, 47, tail=160, snout=550, mid=262, yc=11,
           top=[(160, 239), (200, 224), (280, 209), (360, 204), (440, 206), (500, 216), (540, 234), (550, 246)],
           bot=[(160, 284), (200, 292), (280, 299), (360, 296), (440, 289), (500, 279), (540, 264), (550, 254)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (38, 14, 85) if v < 0.26 + hd(u) else ((86, 3, 85) if v > 0.78 else (72, 6, 85)))
    scale_net(cr, V, 0.04, 0.78, 0.3, 0.76)
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(70, 10, 90))
    dk = C(28, 6, 250); rd = C(52, 52, 38)
    fins = fins_of(cr, f, (7, 5.5, 0.35), (0.5, 0.62, 4.5), (0.12, 0.25, 4.5), (0.86, 4), ((dk, C(20, 6, 250)), (dk, C(22, 6, 250)), (rd, C(44, 50, 35)), (C(56, 36, 50), C(56, 36, 50))),
                   akind='rounded')
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def dace(f):
    cr = Creature(42, 18)
    traced(cr, 6, 40, tail=120, snout=595, mid=200, yc=9,
           top=[(120, 185), (160, 170), (240, 155), (320, 145), (400, 140), (480, 142), (540, 155), (595, 186)],
           bot=[(120, 225), (160, 238), (240, 250), (320, 255), (400, 255), (480, 245), (540, 228), (595, 194)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 12, 115) if v < 0.28 + hd(u) else (82, 9, 92))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.38, C(76, 24, 90))
    y = C(62, 26, 90)
    fins = fins_of(cr, f, (6, 4.5, 0.5), (0.5, 0.62, 4), (0.14, 0.26, 3), (0.86, 3.5), ((C(54, 14, 100), C(46, 12, 100)), (C(54, 14, 100), C(46, 12, 100)), (y, C(54, 24, 90)), (y, y)),
                   akind='falcate')
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def danube_roach(f):
    cr = Creature(48, 22)
    traced(cr, 7, 45, tail=525, snout=22, mid=228, yc=11,
           top=[(525, 210), (480, 198), (400, 174), (320, 160), (240, 157), (160, 164), (100, 176), (60, 196), (22, 228)],
           bot=[(525, 245), (480, 258), (400, 276), (320, 288), (240, 290), (160, 281), (100, 268), (60, 251), (22, 236)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (40, 14, 175) if v < 0.26 + hd(u) else ((88, 2, 150) if v > 0.78 else (78, 5, 160)))
    pts = []                                             # dark spots along the scale rows (Rutilus virgo), not a net
    for k, vr in enumerate((0.36, 0.5, 0.64)):          # staggered so the rows never line up into vertical bars
        for x in range(at(cr, 0.06) + k, at(cr, 0.8) + 1, 3):
            t, b = cr.prof[x]; pts.append((x, int(round(t + (b - t) * vr))))
    V.mark(pts, dk=-1)
    V.apply(); finish(cr)
    eye_at(cr, 0.9, 0.38, C(48, 58, 32))
    g = C(42, 18, 30); rd = C(50, 58, 32)
    fins = fins_of(cr, f, (7, 5.5, 0.45), (0.48, 0.6, 5), (0.14, 0.24, 4), (0.86, 4), ((g, C(36, 14, 30)), (g, C(36, 16, 30)), (rd, C(42, 56, 30)), (rd, rd)))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def nase(f):
    cr = Creature(50, 20)
    traced(cr, 7, 47, tail=480, snout=70, mid=173, yc=10, tilt=-18,
           top=[(480, 157), (460, 150), (400, 132), (320, 119), (240, 117), (160, 124), (110, 136), (80, 150), (70, 160)],
           bot=[(480, 189), (460, 197), (400, 207), (320, 205), (240, 202), (160, 192), (110, 180), (88, 170), (78, 166), (70, 163)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (34, 6, 250) if v < 0.3 + hd(u) else (80, 3, 240))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 6, 240))
    g = C(40, 6, 245); o = C(58, 50, 50)
    fins = fins_of(cr, f, (7, 5.5, 0.55), (0.48, 0.62, 5), (0.14, 0.26, 3.5), (0.84, 4), ((g, o), (g, C(32, 6, 245)), (o, o), (o, o)), dkind='falcate')
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


def bleak(f):
    cr = Creature(42, 14)
    traced(cr, 7, 38, tail=250, snout=565, mid=264, yc=7, tilt=-12,
           top=[(250, 254), (300, 250), (380, 242), (460, 236), (520, 236), (565, 254)],
           bot=[(250, 277), (300, 287), (380, 295), (460, 293), (520, 280), (565, 260)])
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (46, 14, 185) if v < 0.16 + hd(u) else (90, 2, 220))
    V.apply(); finish(cr)
    eye_at(cr, 0.88, 0.36, C(76, 8, 230))
    g = C(56, 8, 180)
    fins = fins_of(cr, f, (6, 4, 0.6), (0.38, 0.47, 3), (0.1, 0.36, 3), (0.84, 3.5), ((g, C(48, 8, 180)),) * 4, alpha=(200, 180))
    return cr.render(paired(cr, fins, f, pelvic_u=0.5))


SPECIES = {'rr_asp_swim_60x24_4f.png': asp, 'rr_chub_swim_50x22_4f.png': chub, 'rr_dace_swim_42x18_4f.png': dace,
           'rr_danube_roach_swim_48x22_4f.png': danube_roach, 'rr_nase_swim_50x20_4f.png': nase, 'rr_bleak_swim_42x14_4f.png': bleak}

if __name__ == '__main__':
    import re
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, fn in SPECIES.items():
        w, h = map(int, re.search(r'_(\d+)x(\d+)_4f', name).groups())
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
