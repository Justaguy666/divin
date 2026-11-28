"""Remake v3, asian peat swamp (ap) batch 1: the small rasboras - Paedocypris, spotted rasbora, clown rasbora, blue axelrodi
rasbora, eyespot rasbora, Brittan's rasbora, redline rasbora.  The house swimmer way (as hs3): shapes.body() to each species'
proportions, narrow_mouth, Vol with back / flank / belly materials, marks as value steps or flat signature colours, minnow fins
styled with fx, paired fins, the house eye.  Each its own body: the larval Paedocypris, the deep little spotted rasbora, the long
clown, the tiny blue axelrodi, the eyespot with its tall dorsal, the plain Brittan's, the slim redline.
Photos: iNaturalist (CC, 28 Nov 2026), refs in Claude outputs/pipeline_study/refs_ap1.
usage: python remake_v3_ap1.py  -> sheets in hd_paths.OUT"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from volume import *
from pfdraw import Creature
from shapes import body, at, ypos, narrow_mouth
from paired import paired
from remake_v3_fs1 import line_at, eye_at, minnow_fins, clear_fins
from remake_v3_hs3 import smooth


def blob(cr, u, v, w, h):
    x0 = at(cr, u); out = []
    for dx in range(w):
        x = x0 + dx
        if x not in cr.prof: continue
        y0 = ypos(cr, x, v)
        out += [(x, y0 + dy) for dy in range(h)]
    return out


# paedo_03 / _05 (Paedocypris progenetica): the smallest fish - a LARVAL-looking sliver, see-through amber, a dark line along the
# middle, a large head with a big eye, the fins placed far back; 22x12.
def paedocypris(f):
    W, H = 24, 14
    cr = Creature(W, H)
    body(cr, W, H, L=16, depth=3.6, m=0.58, ped=0.4, snout=0.4, top_k=0.5, a_tail=1.4, a_head=1.3, yc=7)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.4)
    V.fill(lambda x, y, u, v: (66, 34, 72) if v < 0.3 else ((84, 16, 78) if v > 0.72 else (74, 30, 74)))
    V.mark(line_at(cr, 0.06, 0.8, 0.5), fixed=C(34, 18, 55))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.4, C(70, 24, 70))
    fins = minnow_fins(cr, f, tail=(4, 2.6), dors=(0.22, 0.34, 2.2), anal=(0.18, 0.3, 2.0))
    clear_fins(fins, C(82, 14, 75), C(86, 10, 75), alpha=(196, 176))
    return cr.render(paired(cr, fins, f))


# bmac_01 / _07 (Boraras maculatus): a tiny but DEEP-bodied rasbora, RED-ORANGE all over, one large ROUND BLACK SPOT mid-flank,
# a smaller one above the anal fin and a dot at the tail base; the fins reddish, the dorsal and anal with a dark leading streak.
def spotted_rasbora(f):
    W, H = 24, 16
    cr = Creature(W, H)
    body(cr, W, H, L=17, depth=5.8, m=0.5, ped=0.38, snout=0.38, top_k=0.56, a_tail=1.5, a_head=1.6, yc=8)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (46, 40, 30) if v < 0.26 else ((70, 34, 45) if v > 0.76 else (56, 58, 36)))
    V.mark(blob(cr, 0.46, 0.34, 3, 3), fixed=C(18, 10, 30))
    V.mark(blob(cr, 0.22, 0.56, 2, 1), fixed=C(22, 12, 30))
    V.mark(blob(cr, 0.02, 0.4, 1, 2), fixed=C(22, 12, 30))
    V.apply(); finish(cr)
    eye_at(cr, 0.84, 0.36, C(62, 40, 40))
    fins = minnow_fins(cr, f, tail=(4, 3.4), dors=(0.36, 0.5, 3.2), anal=(0.18, 0.32, 2.8))
    clear_fins(fins, C(62, 46, 35), C(70, 36, 40))
    for i in (1, 2): fins[i]['fx'].update(tip=C(30, 20, 30), tip_from=0.75)
    return cr.render(paired(cr, fins, f))


# kalo_03 / _07 / _11 (Rasbora kalochroma, clown rasbora): a LONG rasbora, salmon-red, a LARGE dark blotch above the pectoral
# region and a SMALLER one above the anal fin, a gold sheen on the flank; the fins ORANGE-RED, the tail lobes tipped dark.
def clown_rasbora(f):
    W, H = 38, 18
    cr = Creature(W, H)
    body(cr, W, H, L=30, depth=7.0, m=0.5, ped=0.38, snout=0.32, top_k=0.52, a_tail=1.6, a_head=1.5, yc=9)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-4, -3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (48, 34, 40) if v < 0.26 else ((74, 28, 60) if v > 0.76 else (60, 46, 48)))
    V.mark(line_at(cr, 0.1, 0.62, 0.5), mat=(68, 42, 70))                          # the gold sheen along the side
    V.mark(blob(cr, 0.56, 0.3, 4, 4), fixed=C(22, 12, 20))
    V.mark(blob(cr, 0.3, 0.46, 3, 2), fixed=C(24, 12, 20))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(66, 30, 50))
    fins = minnow_fins(cr, f, tail=(6, 5), dors=(0.42, 0.54, 4.2), anal=(0.2, 0.34, 3.6))
    clear_fins(fins, C(62, 54, 50), C(66, 50, 52))
    fins[0]['fx'].update(tip=C(28, 14, 30), tip_from=0.8)
    return cr.render(paired(cr, fins, f))


# sund_02 / _03 (Sundadanio axelrodi): a TINY slim fish, the upper body a shining NEON-BLUE band over a dark back, the belly and
# the edges of the fins RED; 26x14.
def blue_axelrodi(f):
    W, H = 26, 14
    cr = Creature(W, H)
    body(cr, W, H, L=18, depth=4.2, m=0.5, ped=0.42, snout=0.36, top_k=0.5, a_tail=1.5, a_head=1.4, yc=7)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-2, -1), frac=0.42)
    V.fill(lambda x, y, u, v: (34, 22, 250) if v < 0.3 else ((52, 46, 30) if v > 0.66 else (60, 46, 230)))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(56, 30, 230))
    fins = minnow_fins(cr, f, tail=(4, 2.8), dors=(0.36, 0.48, 2.4), anal=(0.2, 0.34, 2.4))
    clear_fins(fins, C(70, 16, 240), C(52, 50, 30))
    for fn in fins[:3]: fn['fx'].update(tip_from=0.6)
    return cr.render(paired(cr, fins, f))


# brev_02 / _05 / _10 (Brevibora dorsiocellata, eyespot rasbora): a small SILVERY see-through rasbora with a fine scale net, a
# RED-GOLD gill cover and eye, and a black EYE-SPOT ringed white on a TALL dorsal fin; the tail clear.
def eyespot_rasbora(f):
    W, H = 30, 18
    cr = Creature(W, H)
    body(cr, W, H, L=21, depth=6.4, m=0.5, ped=0.4, snout=0.36, top_k=0.56, a_tail=1.5, a_head=1.5, yc=10)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (62, 12, 95) if v < 0.28 else ((86, 6, 90) if v > 0.76 else (78, 10, 92)))
    V.mark([(x, y) for (x, y) in blob(cr, 0.06, 0.3, 14, 5) if (x + y) % 3 == 0], dk=-1)   # the scale net
    V.mark(blob(cr, 0.78, 0.34, 2, 3), mat=(56, 40, 40))                                   # red-gold gill cover
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(60, 44, 40))
    fins = minnow_fins(cr, f, tail=(5, 3.6), dors=(0.42, 0.54, 5.2), anal=(0.2, 0.34, 3.0))
    clear_fins(fins, C(86, 6, 90), C(88, 4, 90))
    im = cr.render(paired(cr, fins, f)); px = im.load()                                   # the black eye-spot on the dorsal:
    x0, x1 = at(cr, 0.42), at(cr, 0.54)                                                    # the fin pixels above the back,
    dors = [(x, y) for x in range(x0 - 2, x1 + 3) for y in range(H) if 0 < px[x, y][3] < 255 and y < cr.prof.get(x, (H, H))[0]]
    if dors:
        cx = sorted(p_[0] for p_ in dors)[len(dors) // 2]; cy = sorted(p_[1] for p_ in dors)[len(dors) // 2]
        ring, blk = C(92, 4, 90), C(14, 6, 60)
        for (x, y) in dors:
            d = max(abs(x - cx), abs(y - cy))
            if d == 0 or (d == 1 and (x - cx, y - cy) in ((1, 0), (0, 1), (1, 1))): px[x, y] = tuple(int(v) for v in blk) + (240,)
            elif d <= 2: px[x, y] = tuple(int(v) for v in ring) + (230,)
    return im


# kott_00 (Kottelatia brittani): a small plain rasbora, GOLDEN-TAN with fine dark scale edges, a dark spot at the TAIL BASE and a
# dusky line along the rear half; the fins clear amber.
def brittans_rasbora(f):
    W, H = 30, 16
    cr = Creature(W, H)
    body(cr, W, H, L=23, depth=5.6, m=0.46, ped=0.36, snout=0.36, top_k=0.5, a_tail=1.6, a_head=1.4, yc=8)
    narrow_mouth(cr, 2); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (56, 22, 78) if v < 0.28 else ((82, 12, 82) if v > 0.76 else (70, 26, 80)))
    V.mark([(x, y) for (x, y) in blob(cr, 0.1, 0.2, 16, 5) if (x + 2 * y) % 4 == 0], dk=-2)
    V.mark(line_at(cr, 0.06, 0.5, 0.52), dk=-1)
    V.mark(blob(cr, 0.0, 0.36, 2, 3), fixed=C(20, 10, 60))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 24, 78))
    fins = minnow_fins(cr, f, tail=(5, 3.6), dors=(0.4, 0.52, 3.2), anal=(0.2, 0.34, 2.8))
    clear_fins(fins, C(78, 22, 75), C(82, 16, 75))
    return cr.render(paired(cr, fins, f))


# pauci_00 / _10 / _11 (Rasbora pauciperforata, redline rasbora): a SLIM silvery rasbora, a bright RED-ORANGE line from the snout
# to the tail along the upper flank over a thin dark line, the back olive, the belly white; the fins clear yellowish.
def redline_rasbora(f):
    W, H = 36, 16
    cr = Creature(W, H)
    body(cr, W, H, L=29, depth=5.6, m=0.48, ped=0.36, snout=0.3, top_k=0.48, a_tail=1.7, a_head=1.4, yc=8)
    narrow_mouth(cr, 3); smooth(cr)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.44)
    V.fill(lambda x, y, u, v: (58, 18, 100) if v < 0.26 else ((88, 4, 90) if v > 0.66 else (80, 8, 95)))
    V.mark(line_at(cr, 0.02, 0.9, 0.34), fixed=C(56, 58, 40))
    V.mark(line_at(cr, 0.06, 0.82, 0.46), fixed=C(38, 10, 70))
    V.apply(); finish(cr)
    eye_at(cr, 0.86, 0.36, C(70, 30, 50))
    fins = minnow_fins(cr, f, tail=(6, 4.4), dors=(0.42, 0.54, 3.6), anal=(0.2, 0.34, 3.0))
    clear_fins(fins, C(84, 20, 95), C(88, 14, 95))
    return cr.render(paired(cr, fins, f))


SPECIES = {
    'ap_paedocypris_swim_24x14_4f.png': (paedocypris, 24, 14, 1),
    'ap_spotted_rasbora_swim_24x16_4f.png': (spotted_rasbora, 24, 16, 1),
    'ap_clown_rasbora_swim_38x18_4f.png': (clown_rasbora, 38, 18, 1),
    'ap_blue_axelrodi_rasbora_swim_26x14_4f.png': (blue_axelrodi, 26, 14, 1),
    'ap_eyespot_rasbora_swim_30x18_4f.png': (eyespot_rasbora, 30, 18, 1),
    'ap_brittans_rasbora_swim_30x16_4f.png': (brittans_rasbora, 30, 16, 1),
    'ap_redline_rasbora_swim_36x16_4f.png': (redline_rasbora, 36, 16, 1),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i) for i in range(4)]], w, h).save(os.path.join(out, name)); print('built', name)
