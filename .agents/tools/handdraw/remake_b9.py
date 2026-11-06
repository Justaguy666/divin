"""Remake v2, batch 9 (marsh swamp benthic non-fish, built with benthic.py): chinese mitten crab (eriocheir sinensis),
chinese rice-field crab (somanniathelphusa sinensis), noble crayfish, pila conica, european pond turtle, chinese softshell turtle.
Crabs front-on like bw amazon crab; crayfish / turtles / snail side-on.  ms water band: L33 C26 h129.  Head = high x."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pfdraw import *
from sp_a import BEND, FL
from pal import ramp, lch, Paint, outlines
from shapes import at, ypos
import finpoly as fp
import crit
from benthic import flat_body, crab_leg, antenna, shell_disc, shade_ball, snail_foot
from remake_b2 import blotches

GAIT = (-1, 0, 1, 0)


def body_set(cr, cols):
    for p, c in cols.items():
        if 0 <= p[0] < cr.w and 0 <= p[1] < cr.h: cr.body[p] = tuple(c)


def ol(R, name='body'):
    r = R[name]; return {'top': r[5], 'seam': r[5], 'side': r[5], 'bottom': r[5]}


def mottle(cols, pts, ramp_, rnd, n, k=1):
    """darker / lighter speckles inside a set (carapace granules)"""
    pts = sorted(pts)
    for _ in range(n):
        p = rnd.choice(pts)
        if p in cols: cols[p] = ramp_[min(5, max(0, ramp_.index(cols[p]) + k if cols[p] in ramp_ else 2))]


# ---------------------------------------------------------------- chinese mitten crab 42x16 (front-on)
# photos (Eriocheir sinensis): squarish olive-brown carapace a little wider than long, 4 small spines on each front-side edge,
# two dark eye stalks; the CLAWS carry dense brown "mittens" of hair on the palms, white fingertips; long hairy walking legs, 4 a
# side, dark brown.  ref: bw amazon crab (front-on, dome carapace, horizontal claws with pale tips, 1 px dark legs to the floor).
# colour: olive-brown L44 C18 h80 carapace; mittens dark umber L26; fingertips L84; legs very dark L18.
def mitten_crab(f, md='move'):
    W, H = 42, 16
    cr = Creature(W, H)
    R = {'body': ramp(58, 20, 80, hue_drift=-6, Ls=[60, 52, 44, 35, 25, 12]), 'mit': ramp(30, 14, 60, Ls=[30, 25, 20, 15, 11, 7])}
    b = R['body']; cx, cy, rx, ry = 20.5, 9.0, 8.2, 6.6; fl = H - 1; bob = 1 if (f == 3 and md == 'move') else 0
    cara = {p for p in shell_disc(cx, cy + bob, rx, ry) if p[1] <= cy + bob + 2}
    cols = shade_ball(cara, b, cx, cy + bob - 1, rx, ry, outline=False)
    for (x, y) in cara:                                                        # darker front face below the rim, near-black underside
        if y >= cy + bob + 1: cols[(x, y)] = b[3]
        if y >= cy + bob + 2: cols[(x, y)] = b[5]
    rnd = random.Random(901); mottle(cols, cara, b, rnd, 18, 1)
    for s in (-1, 1):                                                          # small front-side spine notches on the rim
        for k in range(3):
            p = (int(round(cx + s * (rx - 0.5))), int(cy + bob - 1 + k))
            if p in cols: cols[p] = b[4]
    body_set(cr, cols); cr.ol_cols = ol(R)
    leg = lch(20, 10, 70)
    for s in (-1, 1):
        for k in range(4):                                                     # 4 walking legs a side, gait alternating
            ph = GAIT[(f + k + (0 if s < 0 else 2)) % 4] if md == 'move' else 0        # idle / wave: feet planted
            root = (cx + s * (rx - 1.5), cy + bob - 1.5 + k * 0.8)
            crit.dots(cr, crab_leg(root, s, 2 + 2.4 * k, 1 if k < 2 else 0, ph * 0.8, fl), leg)
    for s in (-1, 1):                                                          # claws with hairy mittens and pale tips
        y0 = cy + bob + 2.5
        lift = (3 + (0, 2, 4, 2)[(f + (0 if s > 0 else 2)) % 4]) if md == 'wave' else 0     # wave: claws raised, alternating
        y = y0 - lift
        arm = crit.seg((cx + s * 5, y0), (cx + s * 9, y + 0.5), 2)
        crit.paint(cr, arm, b, top=1, mid=2, under=3, keep_inside=True)
        palm = {(int(round(cx + s * (9 + dx))), int(y + dy)) for dx in range(0, 4) for dy in (-1, 0, 1)}
        crit.paint(cr, palm, b, top=0, mid=1, under=3, keep_inside=True)
        hair = {(int(round(cx + s * (9 + dx))), int(y - 1 + dy)) for dx in range(0, 3) for dy in (-1, 0)}
        crit.paint(cr, hair, R['mit'], top=1, mid=2, under=3, keep_inside=True)          # the brown hairy mitten on the palm
        op = 1 if (md == 'idle' and f in (1, 2)) else 0                          # idle: the fingers open a little
        tip = {(int(round(cx + s * 13)), int(y) - op), (int(round(cx + s * 13)), int(y + 1) + op)}
        crit.dots(cr, tip, lch(86, 10, 80))
    up = 1 if (md == 'idle' and f in (1, 2)) else 0                              # idle: eye stalks lift
    for s in (-1, 1): crit.dots(cr, [(int(cx + s * 2.5), int(cy + bob - ry) - k) for k in range(2 + up)], lch(14, 6, 70))
    return cr.render([])


# ---------------------------------------------------------------- chinese rice-field crab 36x14 (front-on)
# photos / anatomy (Somanniathelphusa sinensis, potamid-like paddy crab): smooth, rounded, swollen carapace, dark purplish-brown,
# slightly unequal claws with darker fingers, short dark legs.  Plainer and rounder than the mitten crab (no hair, no spines).
# ref: bw amazon crab.  colour: purple-brown L40 C16 h40, a lighter gloss on the top of the dome.
def paddy_crab(f, md='move'):
    W, H = 36, 14
    cr = Creature(W, H)
    R = {'body': ramp(52, 18, 40, hue_drift=6, Ls=[56, 48, 40, 32, 23, 11])}
    b = R['body']; cx, cy, rx, ry = 17.5, 8.0, 7.0, 5.8; fl = H - 1; bob = 1 if (f == 1 and md == 'move') else 0
    cara = {p for p in shell_disc(cx, cy + bob, rx, ry) if p[1] <= cy + bob + 2}
    cols = shade_ball(cara, b, cx - 1, cy + bob - 1.5, rx, ry, outline=False)
    for (x, y) in cara:
        if y >= cy + bob + 1: cols[(x, y)] = b[3]
        if y >= cy + bob + 2: cols[(x, y)] = b[5]
    cols[(int(cx - 2), int(cy + bob - ry + 1))] = lch(66, 14, 40)            # gloss
    cols[(int(cx - 1), int(cy + bob - ry + 1))] = lch(60, 14, 40)
    body_set(cr, cols); cr.ol_cols = ol(R)
    leg = lch(22, 10, 40)
    for s in (-1, 1):
        for k in range(4):
            ph = GAIT[(f + k + (0 if s < 0 else 2)) % 4] if md == 'move' else 0
            crit.dots(cr, crab_leg((cx + s * (rx - 1.5), cy + bob - 1.5 + k * 0.8), s, 2 + 2 * k, 1 if k < 2 else 0, ph * 0.8, fl), leg)
    for s, big in ((-1, 0), (1, 1)):                                           # right claw a little larger
        y0 = cy + bob + 2.5
        lift = (3 + (0, 2, 4, 2)[(f + (0 if s > 0 else 2)) % 4]) if md == 'wave' else 0
        y = y0 - lift
        crit.paint(cr, crit.seg((cx + s * 3, y0), (cx + s * (7 + big), y + 0.5), 2), b, top=1, mid=2, under=4, keep_inside=True)
        crit.paint(cr, {(int(cx + s * (8 + big + dx)), int(y + dy)) for dx in range(0, 2 + big) for dy in (-1, 0, 1)}, b, top=1, mid=2,
                   under=4, keep_inside=True)
        op = 1 if (md == 'idle' and f in (1, 2)) else 0
        crit.dots(cr, [(int(cx + s * (10 + 2 * big)), int(y) - op), (int(cx + s * (10 + 2 * big)), int(y + 1) + op)], lch(22, 8, 40))
    up = 1 if (md == 'idle' and f in (1, 2)) else 0
    for s in (-1, 1): crit.dots(cr, [(int(cx + s * 2), int(cy + bob - ry) - k) for k in range(2 + up)], lch(14, 6, 40))
    return cr.render([])


# ---------------------------------------------------------------- noble crayfish 52x18 (side-on)
# photos (Astacus astacus): dark olive-brown to red-brown, smooth carapace with a pointed rostrum, a segmented abdomen ending in a
# tail fan, big claws held forward with granular tops and RED-ORANGE undersides / joints (the "noble" red), 4 thin walking legs,
# long antennae swept back over the body.  refs: pf cherry shrimp (side-on body, light back band, thin legs, 1 px antennae),
# ac giant amphipod (segment lines).  colour: olive-brown L40 C16 h70; claw underside red L46 C44 h36.
def noble_crayfish(f, md='move'):
    W, H = 52, 18
    cr = Creature(W, H)
    flat_body(cr, W, H, L=33, depth=9, m=0.66, ped=0.55, snout=0.32, a_tail=1.5, a_head=1.3, chin=0.2, tail_lift=0.25,
              floor=H - 3, x_head=W - 14)
    R = {'body': ramp(40, 14, 70, hue_drift=-6, Ls=[44, 37, 31, 25, 18, 8]), 'red': ramp(50, 46, 36, Ls=[56, 50, 44, 36, 26, 12])}
    P = Paint(cr, R)
    for u in (0.08, 0.16, 0.24, 0.32, 0.4):                                 # abdomen segment seams
        x = at(cr, u); P.mark([(x, y) for y in range(cr.prof[x][0] + 1, cr.prof[x][1])], 2)
    xc = at(cr, 0.47); P.mark([(xc, y) for y in range(cr.prof[xc][0] + 1, cr.prof[xc][1])], 3)    # cervical groove
    P.top_rim(1); P.belly((2, 1), frac=0.24)
    P.apply(); cr.ol_cols = outlines(R)
    for x in range(at(cr, 0.04), at(cr, 0.86)):                                     # light band along the back (cherry shrimp ref)
        t = cr.prof[x][0]
        if (x, t + 1) in cr.body: cr.body[(x, t + 1)] = R['body'][0]
    x = at(cr, 0.88); cr.eye = (x, cr.prof[x][0] + 1, None)
    b = R['body']; fl = H - 1
    # tail fan: three plates spreading behind the last segment
    t0, b0 = cr.prof[cr.x0]
    fan = crit.poly(cr, [(cr.x0, t0), (cr.x0 - 5, t0 - 1 + BEND[f] * 0.3), (cr.x0 - 6, (t0 + b0) / 2), (cr.x0 - 5, b0 + 1), (cr.x0, b0)])
    crit.paint(cr, fan, b, top=1, mid=2, under=4)
    for xx in (cr.x0 - 2, cr.x0 - 4): crit.dots(cr, [(xx, int((t0 + b0) / 2))], b[3])
    # walking legs (4) from the cephalothorax underside to the floor
    for k in range(4):
        x = at(cr, 0.56 + k * 0.07); y = cr.prof[x][1]; ph = GAIT[(f + k) % 4] if md == 'move' else 0
        crit.dots(cr, crit.seg((x, y), (x - 1 + ph * 0.6, y + 1), 1) | crit.seg((x - 1 + ph * 0.6, y + 1), (x - 2 + ph, fl), 1), lch(30, 12, 60))
    # big claw held forward (about a third of the body long): arm, a heavy outlined palm with a red-orange underside, fingers
    xs = at(cr, 0.84); ys = cr.prof[xs][1] - 2
    elbow = (xs + 3, ys + 2); wrist = (xs + 5, ys)
    gap = 1 if f in (1, 2) else 0
    palm = {(wrist[0] + dx, wrist[1] + dy) for dx in range(0, 8) for dy in (-3, -2, -1, 0, 1) if not (dx >= 6 and dy in (-3, 1)) and not (dx == 0 and dy == -3)}
    fixed = crit.seg((wrist[0] + 7, wrist[1] - 2), (wrist[0] + 12, wrist[1] - 2 - gap), 3)
    crit.to_body(cr, crit.chain([(xs, ys), elbow, wrist], [3, 3]) | palm | fixed, b, top=1, mid=2, under=3)
    for dx in range(0, 6): cr.body[(wrist[0] + dx, wrist[1] + 1)] = R['red'][1]
    for p in ((wrist[0] + 1, wrist[1] - 2), (wrist[0] + 3, wrist[1] - 1), (wrist[0] + 5, wrist[1] - 2)): cr.body[p] = b[3]   # granules
    mov = crit.seg((wrist[0] + 7, wrist[1] + 0), (wrist[0] + 11, wrist[1] + 1 + gap), 2)
    crit.to_body(cr, mov, R['red'], top=1, mid=1, under=3)
    # antennae: long, from the head forward-up, curving back over the body (muted, see-through)
    xa = cr.x1; ya = cr.prof[xa][0] + 1
    for k, (ang, curve, ln) in enumerate(((70, 5.2, 34), (60, 4.6, 26))):
        pts = antenna((xa, ya), ln, ang + FL[f] * 4, curve)
        for x, y in pts:
            if 0 <= x < W and 0 <= y < H: cr.extra.append((x, y, lch(52, 14, 60) + (170 if k == 0 else 140,)))
    xr = cr.x1                                                                     # rostrum point
    crit.dots(cr, [(xr + 1, cr.prof[xr][0] + 2), (xr + 2, cr.prof[xr][0] + 2)], b[3])
    return cr.render([])


# ---------------------------------------------------------------- pila conica 26x16 (side-on)
# photos (Commons, museum shells): a globose apple snail with a short conical spire, olive-brown to dark brown with darker spiral
# bands, a wide aperture; foot and head grey-brown with two long tentacles.  refs: bw apple snail (shell bands, lit top-left),
# pf mystery snail (pale foot, tentacles wiggling).  colour: shell olive-brown L52 C24 h80, bands L34; foot L58 C6 h60.
def pila_conica(f, md='move'):
    W, H = 26, 16
    cr = Creature(W, H)
    R = {'body': ramp(56, 24, 80, hue_drift=-8, Ls=[62, 54, 45, 36, 26, 12]), 'foot': ramp(62, 8, 60, Ls=[70, 64, 58, 50, 40, 20])}
    b = R['body']; fl = H - 1; cx, cy, rx, ry = 10.5, 7.6, 7.4, 6.0
    shell = shell_disc(cx, cy, rx, ry) | shell_disc(cx - 1.5, cy - ry + 0.8, 3.0, 2.2)          # short conical spire on top
    cols = shade_ball(shell, b, cx, cy, rx, ry + 1, outline=False)
    for r in (2.6, 4.6):                                                          # growth bands on the lower-right half (apple snail ref)
        for a in range(0, 200, 5):
            t = math.radians(a - 60)
            p = (int(round(cx - 1 + r * 1.15 * math.cos(t))), int(round(cy - 0.5 + r * math.sin(t))))
            if p in cols: cols[p] = b[min(5, b.index(cols[p]) + 1) if cols[p] in b else 3]
    for p in ((int(cx - 3), int(cy - 3)), (int(cx - 2), int(cy - 4)), (int(cx - 4), int(cy - 2))): cols[p] = b[0]   # highlight
    body_set(cr, cols); cr.ol_cols = ol(R)
    creep = (0, 1, 1, 0)[f] if md == 'move' else 0
    foot = snail_foot(2, 23 + creep, fl - 0, thick=3, head_up=1)
    crit.paint(cr, foot, R['foot'], top=1, mid=2, under=4)
    hx_, hy = 23 + creep, fl - 2                                                    # head + tentacles (wiggle)
    for k, (dx, dy) in enumerate(((1, -1), (2, -1))):
        w = (f + k) % 2
        crit.dots(cr, [(hx_ - k, hy - 1), (hx_ + 1 - k + w, hy - 2), (hx_ + 1 - k + w, hy - 3), (hx_ + 2 - k + w, hy - 4)], R['foot'][3])
    return cr.render([])


# ---------------------------------------------------------------- european pond turtle 36x14 (side-on, walking)
# photos (Emys orbicularis): low smooth oval carapace, black-brown with fine yellow dots and streaks radiating on each scute, head and
# legs dark with yellow speckles, short claws, small tail.  refs: bw sterbai cory (pale dots on a dark ground), ac stone sculpin.
# colour: carapace L28 C10 h80 with L76 yellow dots; skin L30.
def pond_turtle(f, md='move'):
    W, H = 36, 14
    cr = Creature(W, H)
    R = {'body': ramp(34, 12, 80, Ls=[34, 28, 23, 18, 13, 7]), 'dot': ramp(76, 46, 88)}
    b = R['body']; fl = H - 1; bob = (0, 0, 1, 0)[f] if md == 'move' else 0
    cx, cy, rx, ry = 16.5, 9.0 - bob, 11.0, 6.0
    shell = {p for p in shell_disc(cx, cy, rx, ry) if p[1] <= cy + 1}
    cols = shade_ball(shell, b, cx - 2, cy - 2, rx, ry, outline=False)
    for x in range(int(cx - rx) + 1, int(cx + rx)):                               # marginal scutes row and the plastron edge
        if (x, int(cy + 1)) in cols: cols[(x, int(cy + 1))] = b[3] if x % 3 else b[4]
    rnd = random.Random(905)
    for x0 in range(int(cx - rx) + 3, int(cx + rx) - 2, 4):                        # scute seams + radiating yellow dots
        for y in range(int(cy - ry) + 2, int(cy)):
            if (x0, y) in cols and (y + x0) % 2 == 0: cols[(x0, y)] = b[4]
        for _ in range(3):
            p = (x0 + rnd.randint(-2, 1), int(cy - rnd.uniform(0.5, ry - 1.5)))
            if p in cols: cols[p] = R['dot'][1]
    body_set(cr, cols); cr.ol_cols = ol(R)
    skin = ramp(32, 10, 80, Ls=[40, 34, 28, 22, 16, 8])
    hx0 = int(cx + rx) - 1; hy = int(cy) + ((0, 0, 1, 0)[f] if md == 'idle' else 0)      # idle: the head nods                                          # neck + head, yellow dots
    head = crit.chain([(hx0 - 1, hy), (hx0 + 3, hy - 1), (hx0 + 5, hy - 1)], [3, 3])
    crit.over(cr, head, skin, top=1, mid=2, under=4)
    crit.dots(cr, [(hx0 + 2, hy - 1), (hx0 + 4, hy)], R['dot'][1]); crit.dots(cr, [(hx0 + 5, hy - 2)], (20, 16, 10))
    for k, xl in enumerate((int(cx + rx * 0.55), int(cx - rx * 0.55))):           # front + hind legs, alternating step
        st = GAIT[(f + 2 * k) % 4] if md == 'move' else 0
        leg = crit.chain([(xl, int(cy)), (xl + st, fl - 1), (xl + st + 1, fl)], [3, 2])
        crit.over(cr, leg, skin, top=1, mid=2, under=4)
        crit.dots(cr, [(xl + st + 2, fl)], skin[4])
    crit.dots(cr, [(int(cx - rx) - 1, int(cy)), (int(cx - rx) - 2, int(cy) + 1)], skin[3])                    # tail
    return cr.render([])


# ---------------------------------------------------------------- chinese softshell turtle 50x22 (swim)
# photos / anatomy (Pelodiscus sinensis): a flat leathery pancake shell, olive-grey with small dark dots and a soft paler rim,
# a long neck with a tubular snorkel snout, webbed paddle feet (3 claws), pale cream underside.  Swim: fore paddles stroke.
# refs: bw freshwater stingray (flat oval body with a thick outline), bw sterbai cory (dots).  colour: olive-grey L50 C14 h110.
def softshell_turtle(f, md='swim'):
    W, H = 50, 22
    cr = Creature(W, H)
    R = {'body': ramp(46, 16, 112, hue_drift=-6, Ls=[50, 44, 38, 31, 23, 10]), 'rim': ramp(64, 12, 105), 'belly': ramp(80, 10, 90)}
    b = R['body']; cx, cy, rx, ry = 22.5, 11.5, 16.0, 6.4
    shell = {p for p in shell_disc(cx, cy, rx, ry) if p[1] <= cy + 3}
    cols = shade_ball(shell, b, cx - 3, cy - 2, rx, ry, outline=False)
    for (x, y) in shell:
        if y >= cy + 2: cols[(x, y)] = R['belly'][2]                           # pale underside (plastron edge)
        elif abs(x - cx) > rx - 3.5: cols[(x, y)] = R['rim'][1]                # soft, paler leathery rim
    rnd = random.Random(906)
    for _ in range(22):
        p = (int(cx + rnd.uniform(-rx + 4, rx - 4)), int(cy + rnd.uniform(-ry + 1.5, 1.5)))
        if p in cols and abs(p[0] - cx) <= rx - 3.5: cols[p] = b[4]
    body_set(cr, cols); cr.ol_cols = ol(R)
    skin = ramp(64, 10, 100, Ls=[72, 66, 60, 52, 40, 18])
    nx = int(cx + rx) - 1; ny = int(cy)
    sway = (0, 1, 0, -1)[f]
    neck = crit.chain([(nx - 1, ny + 1), (nx + 3, ny + sway * 0.4), (nx + 6, ny)], [3, 3])
    crit.over(cr, neck, skin, top=1, mid=2, under=4)
    crit.dots(cr, [(nx + 8, ny), (nx + 9, ny)], skin[3])                           # snorkel snout
    crit.dots(cr, [(nx + 6, ny - 1)], (20, 18, 12))
    s = (0.0, 0.5, 1.0, 0.5)[f]
    for (x, y, back) in ((int(cx + rx * 0.5), int(cy + 3), False), (int(cx - rx * 0.6), int(cy + 3), True)):
        tip = (x + (-3 - 4 * s if not back else -5), y + 4 - (2 * s if not back else 0))
        paddle = crit.chain([(x, y), tip], [3]) | crit.poly(cr, [tip, (tip[0] - 2, tip[1] - 1), (tip[0] - 2, tip[1] + 2)])
        crit.over(cr, paddle, skin, top=1, mid=2, under=4)
    crit.dots(cr, [(int(cx - rx) - 1, int(cy) + 1), (int(cx - rx) - 2, int(cy) + 1)], skin[3])                    # short tail
    return cr.render([])


SPECIES = {
    'ms_eriocheir_sinensis_move_42x16_4f.png': (mitten_crab, 42, 16, 3),
    'ms_somanniathelphusa_sinensis_move_36x14_4f.png': (paddy_crab, 36, 14, 3),
    'ms_noble_crayfish_move_52x18_4f.png': (noble_crayfish, 52, 18, 2),
    'ms_pila_conica_move_26x16_4f.png': (pila_conica, 26, 16, 2),
    'ms_european_pond_turtle_move_36x14_4f.png': (pond_turtle, 36, 14, 2),
    'ms_chinese_softshell_turtle_swim_50x22_4f.png': (softshell_turtle, 50, 22, 1),
}
