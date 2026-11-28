"""Remake v3, bayou batch 7 (floor crustaceans): blue crab (move / idle / wave), red swamp crawfish (Procambarus clarkii), white
river crawfish (Procambarus zonangulus), ohio shrimp (Macrobrachium ohione), mississippi grass shrimp (Palaemonetes kadiakensis).
Built on the approved non-fish code (ms7 front-on crab(), fs7 crayfish(), bb7 prawn()) but each with its OWN build, not a copy of
an approved species (rule A, Khoi 26 Nov): the blue crab (on the shared front-on crab layout, Khoi's choice) with long LATERAL SPINES and long blue claws; the
red swamp crawfish slender, dark red, claws studded with red tubercles, a black wedge along the tail; the white river crawfish
pale and stouter with broad smooth claws; the ohio shrimp a tubular tan prawn with a short rostrum and slender tan claws (not the
humped blue-clawed cherabin); the grass shrimp a long straight see-through shrimp with a long toothed rostrum and dark specks (not
the short arched bb glass shrimp).  Photos: Wikimedia Commons / iNaturalist / LDWF guides (26 Nov 2026).
Sizes: blue crab 34x18 -> 40x16, red swamp 52x14 -> 50x18 (leg rows), zonangulus 46x18, ohio shrimp 42x16 -> 44x16, grass shrimp
38x14 -> 36x12.
usage: python remake_v3_by7.py  -> sheets in hd_paths.OUT"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image
from volume import *
from pfdraw import Creature, EYE_W, EYE_K, darken_lab
from shapes import at, ypos, outline
from sp_c import line
import remake_v3_fs7 as fs7
from remake_v3_ms7 import crab, ring_claw
from remake_v3_bb7 import prawn

A = lambda c, a=255: tuple(int(v) for v in c[:3]) + (a,)


def crawfish(f, md, W, H, x0, x1, top, bot, body_c, leg, ant, claw, claw_d, tip, rows, pose, rostrum=(), marks=None, tub=None,
             band=None, seg=(0.1, 0.19, 0.28, 0.37, 0.46), seg_col=None, legs_u=(0.56, 0.64, 0.72, 0.8), fan_n=6, leg_dx=-1):
    """by7: a crawfish on fs7's rendering (outline + volume, a rimmed chela pixel map, a tail fan) but with its own POSE, so the bayou
    crawfish do not share the fs / bb skeleton: pose 'raised' = the claw arms rise from under the head and the long chelae are held
    UP and forward above the head line (red swamp); 'tucked' = short fat chelae held close in FRONT of the head at mid height on a
    stub arm (white river)."""
    cr = Creature(W, H)
    outline(cr, x0, x1, top=top, bot=bot)
    V = Vol(cr, top=(-1,), belly=(-3, -2, -1), frac=0.42, tail_steps=0)
    V.fill(lambda x, y, u, v: body_c)
    for u in seg:
        x = at(cr, u)
        V.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], **({'fixed': seg_col} if seg_col else {'dk': -2}))
    xg = at(cr, 0.6); V.mark([(xg, y) for y in range(cr.prof[xg][0], cr.prof[xg][1] - 1)], dk=-2)
    if marks: marks(cr, V)
    V.apply(); finish(cr); cr.ol_top = cr.ol_side = 28
    st, tw = ([0, 1, 0, -1][f] if md == 'move' else 0), ([0, 1, 0, -1][f] if md != 'move' else [0, 0, 1, 0][f])
    t, b = cr.prof[cr.x1]
    rc = darken_lab(C(*body_c), 4, 1)
    for (dx, dy) in rostrum: cr.extra.append((cr.x1 + dx, t + dy, A(rc)))
    xe = at(cr, 0.92); cr.extra += [(xe, cr.prof[xe][0] - 1, A(EYE_K)), (xe - 1, cr.prof[xe][0], A(C(*body_c)))]
    pal = {'P': claw, 'L': darken_lab(claw, -8, 1), 'D': claw_d, 'F': claw, 'B': band or claw_d, 'T': tip, 'M': claw_d,
           'W': tub or darken_lab(claw, -16, 1)}
    gape = tw if md != 'move' else 0
    if pose == 'raised':
        cx, cy = cr.x1 - 1, t - len(rows) - 1 - (1 if md == 'idle' and f == 2 else 0)
        arm = line((at(cr, 0.86), t + 1), (cx + 1, cy + len(rows)))
        for p in line((cr.x1, t), (W - 2, t - 1 + tw)):                                               # antenna, forward and low
            if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(ant, 200)))
    else:
        cx, cy = cr.x1 - 1, (t + b) // 2 - len(rows) // 2 + 1
        arm = line((at(cr, 0.88), b), (cx, cy + len(rows) - 1))
        for p in line((cr.x1, t), (W - 2, t - 3 - tw)):                                              # short antennae, low
            if 0 <= p[1] < H and 0 <= p[0] < W: cr.extra.append((p[0], p[1], A(ant, 200)))
    for p in arm: cr.extra += [(p[0], p[1], A(leg)), (p[0] + 1, p[1], A(claw))]
    ch = {}
    for r, row in enumerate(rows):
        for c, k in enumerate(row):
            if k == '.': continue
            ch[(cx + c, cy + r + (gape if r >= len(rows) - 2 and c >= len(row) // 2 else 0))] = (k, pal[k])
    rim = darken_lab(claw_d, 22, 1.0)
    for (x, y), (k, c) in ch.items():
        edge = any(q not in ch and q not in cr.body for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
        if 0 <= x < W and 0 <= y < H: cr.extra.append((x, y, A(rim if (edge and k in 'PLDM') else c)))
    for i, u in enumerate(legs_u):                                                                   # walking legs, swept back
        x = at(cr, u); dx = st if i % 2 == 0 else -st
        for p in line((x, cr.prof[x][1] + 1), (x + leg_dx, H - 3)) + line((x + leg_dx, H - 3), (x + 2 * leg_dx + dx, H - 1)):
            cr.extra.append((p[0], p[1], A(leg)))
    fan = {}
    yc = (cr.prof[cr.x0][0] + cr.prof[cr.x0][1]) // 2
    for i in range(fan_n):
        for y in range(yc - 1 - i // 2, yc + 2 + i // 2):
            fan[(cr.x0 - i, y + (tw if i > 3 and md == 'move' else 0))] = 1.0
    fins = [dict(px=fan, col=(0, 0, 0))]
    fins[0]['fx'] = dict(col=C(*body_c), tip=C(body_c[0] + 4, body_c[1], body_c[2]), rays='lines', every=2, ray_dl=6, rim='none',
                         alpha=(224, 204))
    return cr.render(fins)


# ------------------------------------------------------------------------------------------------ blue crab 40x16
# photos (Callinectes sapidus; brackish bayous, the Gulf's famous crab): a WIDE, FLAT carapace, olive-green to blue-brown, its
# front-lateral edge toothed and ending at each side in a LONG SHARP LATERAL SPINE; LONG slender claws, bright BLUE with RED-ORANGE
# tips (a mature female, "she-crab"); the last legs flattened into blue swimming PADDLES.  Khoi 26 Nov: keep the front-on crab
# layout the other crabs use (ms crab()) - a wide-carapace variant with sideways claws was tried and rejected.
def blue_crab(f, md='move'):
    W, H = 40, 16

    def claw(side, lift, md, f, mir):
        x0 = 9 if side < 0 else mir(9) - 6; cy = 10 - lift
        cl, cm, cd, tip = C(62, 34, 250), C(52, 40, 252), C(40, 34, 255), C(56, 58, 32)
        pts = []
        for dx in range(7):                                                                           # long slender palm
            for dy in range(2):
                if dx in (0, 6) and dy == 1: continue
                pts.append((x0 + dx, cy + dy, cl if dy == 0 else cm))
        xi = x0 + 7 if side < 0 else x0 - 1; xt = xi + (1 if side < 0 else -1)
        o = 1 if (md == 'idle' and f == 2) else 0
        pts += [(xi, cy - o, cm), (xi, cy + 2, cd), (xt, cy - o, tip), (xt, cy + 2, tip), (xi, cy + 1, cd)]
        return ring_claw(pts, C(24, 20, 255))
    im = crab(f, md, W, H, 11, 28,
              top=[(0, 8.2), (0.1, 6.8), (0.3, 5.6), (0.5, 5.2), (0.7, 5.6), (0.9, 6.8), (1, 8.2)],
              bot=[(0, 9.2), (0.15, 10), (0.5, 10.4), (0.85, 10), (1, 9.2)],
              fillc=(50, 26, 125), mottle=93, legc=(C(54, 30, 240), C(40, 28, 245), C(50, 26, 230), C(36, 24, 235)),
              knees=[(9, 6), (7, 8), (5, 10), (3, 11)], feet=[8, 6, 4, 2], root_y=7, legw=0.5, claw=claw, eyes=(18, 4),
              teeth=[(10, 7), (11, 6)])
    px = im.load(); dk, mid = A(C(36, 22, 125)), A(C(46, 24, 125))
    for (x, y, c) in ((10, 8, mid), (9, 8, mid), (8, 7, mid), (7, 7, dk), (6, 6, dk), (5, 6, dk), (4, 5, dk)):   # lateral spines
        for xx in (x, W - 1 - x):
            if px[xx, y][3] == 0: px[xx, y] = c
    pad = A(C(54, 34, 245))
    for xx in (1, 2, W - 2, W - 3):                                                                   # swimming paddles
        if px[xx, H - 2][3] == 0: px[xx, H - 2] = pad
    return im


# ------------------------------------------------------------------------------------------------ red swamp crawfish 50x18
# photos (Procambarus clarkii; THE Louisiana crawfish): Khoi 26 Nov - the first pass reused the fs rusty / bb redclaw outline; now its
# own build: a LONG NARROW carapace tapering to a sharp head and rostrum, a SLIM tail, DARK RED, a BLACK WEDGE along the top of the
# tail, and the LONG NARROW claws studded with bright RED TUBERCLES held RAISED up and forward above the head (the defensive pose).
CLARKII = [".LLLLL......",
           "LPWPWPPFFFTT",
           "DPPPPPD.....",
           ".DPWPWPMMMT.",
           "..DDD......."]


def red_swamp_crawfish(f, md='move'):
    def marks(cr, V):
        V.mark([(x, cr.prof[x][0] + 1) for x in range(at(cr, 0.04), at(cr, 0.5))], fixed=C(16, 8, 30))    # black wedge
        V.mark([(x, cr.prof[x][0] + 2) for x in range(at(cr, 0.04), at(cr, 0.28))], fixed=C(16, 8, 30))
        V.mark(dots(cr, 0.58, 0.94, 0.1, 0.6, 2, 2, seed=121), fixed=C(48, 50, 34))                 # red tubercles on the head
    return crawfish(f, md, 50, 18, 9, 34,
                    top=[(0, 12), (0.16, 11.6), (0.46, 11.2), (0.56, 10.2), (0.64, 9.6), (0.84, 9.6), (0.94, 10.4), (1, 11.6)],
                    bot=[(0, 13.4), (0.16, 13.8), (0.46, 14.2), (0.9, 14.2), (0.97, 13.6), (1, 12.6)],
                    body_c=(36, 40, 32), leg=C(30, 34, 30), ant=C(40, 30, 32), claw=C(38, 42, 32), claw_d=C(26, 32, 30),
                    tip=C(24, 10, 40), tub=C(54, 56, 34), rows=CLARKII, pose='raised', rostrum=[(1, 0), (2, 0), (3, 1)],
                    marks=marks, seg_col=C(26, 30, 30), legs_u=(0.58, 0.66, 0.74, 0.82))


# ------------------------------------------------------------------------------------------------ white river crawfish 46x18
# photos (Procambarus zonangulus; bayou ditches, farmed with the red swamp): Khoi 26 Nov - the first pass looked like the cs florida
# cave crayfish (pale pink); now: LOW and BROAD - a wide, flat carapace and a broad tail, PALE TAN-GREY with brown speckles and dark
# seams (no pink), SHORT FAT claws held TUCKED close in front of the head, short antennae, sturdy legs.
ZONANG = ["..LLL...",
          ".LPPPPFT",
          "LPPPPPD.",
          "DPPPPPMT",
          ".DDDD..."]


def white_river_crawfish(f, md='move'):
    def marks(cr, V):
        V.mark(dots(cr, 0.06, 0.94, 0.08, 0.66, 2, 2, jit=1, seed=122), fixed=C(48, 18, 70))        # brown speckles
    return crawfish(f, md, 46, 18, 8, 36,
                    top=[(0, 11.4), (0.14, 10.8), (0.44, 10.2), (0.54, 9.6), (0.62, 9.2), (0.84, 9.2), (0.95, 10), (1, 11.4)],
                    bot=[(0, 13.6), (0.14, 14.2), (0.4, 14.6), (0.9, 14.6), (0.97, 14), (1, 12.8)],
                    body_c=(64, 8, 85), leg=C(52, 8, 80), ant=C(58, 8, 80), claw=C(66, 8, 85), claw_d=C(50, 8, 80),
                    tip=C(34, 10, 70), rows=ZONANG, pose='tucked', rostrum=[(1, 0)], marks=marks, seg_col=C(46, 10, 80),
                    legs_u=(0.56, 0.66, 0.76, 0.86), fan_n=7, leg_dx=-2)


# ------------------------------------------------------------------------------------------------ ohio shrimp 44x16
# photos (Macrobrachium ohione; big rivers into the bayous): a TUBULAR, only slightly arched prawn, TRANSLUCENT TAN to brown with
# fine dark specks, a SHORT stout rostrum, the second legs long and SLENDER but tan (not the cherabin's huge blue claws), a tail fan.
def ohio_shrimp(f, md='move'):
    """Khoi 26 Nov: built like the bb cherabin at first; now a STRAIGHT tube body, the second legs SHORT and FOLDED under the chest
    (a small pincer below the head, not a long arm along the floor), the long antennae swept BACK over the body."""
    def folded(cr, st, tw):
        t, b = cr.prof[cr.x1]; xs = at(cr, 0.88)
        c1, c2 = C(62, 20, 72), C(46, 18, 70)
        pts = [(xs, b + 1, c1), (xs + 1, b + 2, c1), (xs + 2, b + 2, c2), (xs + 3, b + 1 - (1 if md == 'idle' and f == 2 else 0), c1),
               (xs + 3, b + 2, c2), (xs - 2, b + 1, c2)]
        cr.extra += [(x, y, A(c)) for x, y, c in pts]
    return prawn(f, md, 44, 16, 7, 34,
                 top=[(0, 9.6), (0.14, 9), (0.4, 8.6), (0.7, 8.6), (0.9, 8.8), (1, 9.6)],
                 bot=[(0, 11.2), (0.16, 11.6), (0.4, 12), (0.7, 12), (0.92, 11.6), (1, 10.8)],
                 body_c=(66, 20, 75), leg=C(54, 16, 70), ant=C(54, 14, 70), rostrum=[(1, 0), (2, 0), (3, -1)],
                 alpha=225, seg=(0.1, 0.22, 0.34, 0.46), ant_back=True, legs_u=(0.58, 0.68, 0.78), extra=folded)


# ------------------------------------------------------------------------------------------------ mississippi grass shrimp 36x12
# photos (Palaemonetes kadiakensis; weedy bayou edges): a LONG, STRAIGHT, nearly CLEAR shrimp, a LONG ROSTRUM with a row of teeth
# curving slightly up, a long abdomen and tail fan, tiny DARK and ORANGE SPECKS (chromatophores) along the body, thin legs.
def grass_shrimp(f, md='move'):
    im = prawn(f, md, 36, 12, 6, 26,
               top=[(0, 6.6), (0.2, 5.8), (0.5, 5.4), (0.8, 5.4), (1, 6.4)],
               bot=[(0, 7.8), (0.3, 8.4), (0.7, 8.4), (1, 7.6)],
               body_c=(84, 6, 120), leg=C(66, 8, 110), ant=C(62, 8, 110),
               rostrum=[(1, 0), (2, 0), (3, 0), (4, -1), (5, -1), (6, -1)], teeth=[(2, -1), (4, -2)],
               alpha=170, seg=(0.12, 0.24, 0.36, 0.48), legs_u=(0.54, 0.62, 0.7, 0.78), fan_n=7)
    px = im.load()
    for i, x in enumerate(range(8, 27, 3)):                                                          # dark and orange specks
        y = 6 + (i % 2)
        if px[x, y][3]: px[x, y] = A(C(34, 10, 60) if i % 2 else C(60, 40, 55), 230)
    return im


SPECIES = {
    'by_blue_crab_move_40x16_4f.png': (blue_crab, 40, 16, 3),
    'by_red_swamp_crawfish_move_50x18_4f.png': (red_swamp_crawfish, 50, 18, 2),
    'by_procambarus_zonangulus_move_46x18_4f.png': (white_river_crawfish, 46, 18, 2),
    'by_macrobrachium_ohione_move_44x16_4f.png': (ohio_shrimp, 44, 16, 2),
    'by_mississippi_grass_shrimp_move_36x12_4f.png': (grass_shrimp, 36, 12, 2),
}
NEW_SPECIES = tuple(SPECIES)

if __name__ == '__main__':
    from pfdraw import sheet
    from hd_paths import OUT as out
    for name, (fn, w, h, rows_) in SPECIES.items():
        sheet([[fn(i, md) for i in range(4)] for md in ('move', 'idle', 'wave')[:rows_]], w, h).save(os.path.join(out, name)); print('built', name)
