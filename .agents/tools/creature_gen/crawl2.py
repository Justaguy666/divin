"""PILOT (Oct 2026): non-fish crawlers redrawn in the reference crawlers' proportions (ac / bw / pf snails, shrimps, crab).

What the refs do and the v3 drawings did not (measured on 12 ref crawlers vs 18 cs / fs / ms ones):
- one solid, rounded body mass per animal (snail shell a big ball or a broad cone, shrimp body deep and arched, crab carapace a
  broad dome), lit as a volume from the upper front, darker toward the rim - not a thin stick or a cone with a flat-coloured slab;
- natural colour with real chroma (amber, brown, orange, red) instead of grey-olive water tones;
- segments, seams and spiral lines as soft grooves half a step darker, never a light / dark barcode;
- pale soft parts: a snail's foot and head are cream / pale grey with thin translucent tentacles; legs and antennae are thin,
  lighter and partly translucent;
- dark coloured outlines (no near-black).
Rendered with parts.py and PILOT_PARTV2=1 (round shading, half-step grooves, ref colour) + PILOT_PARTFLOOR=0.16.
Species keep their names so the pilot renders sit next to the installed sheets."""
import math, numpy as np
import pal
from parts import Crawler, part, line, ell, cap
def ramp(base, step=0.085, sig=None):
    """natural ramp (no water cast / chroma cap of the v3 ramps): 6 tones dark->light around `base` (index 3), darks a little
    redder and less saturated, lights a little yellower - the hue drift the ref crawlers show"""
    B = pal.lab(base); C = math.hypot(B[1], B[2]); h = math.atan2(B[2], B[1]); out = []
    for i in range(6):
        d = i - 3; L = float(np.clip(B[0] + d * step, 0.12, 0.95)); hh = h + math.radians(-6 * d if d < 0 else 5 * d)
        cc = C * (1 - 0.08 * abs(d)) if d < 0 else C * (1 - 0.12 * d)
        out.append(pal.hexl(np.array([L, cc * math.cos(hh), cc * math.sin(hh)])))
    return out
def _translucent(pts, w, col, alpha, z, name):
    return part(cap(pts, w), [col] * 6, z=z, shade='flat', tone=3, outline=False, sep=False, name=name, alpha=alpha)
# ------------------------------------------------------------------ snail
def great_pond_snail():
    # set: Lymnaea stagnalis - huge rounded BODY WHORL with a tall SHARP SPIRE pointing up and back, thin amber-horn shell with faint
    # spiral lines, pale grey-olive foot and head with flat triangular tentacles; shell fixed, the foot glides
    shell = ramp('#946032', step=0.095); spire = ramp('#8a5a30', step=0.095); foot = ramp('#bcb49c'); ap = ramp('#4a3220')
    def frame(f, idle):
        ext = 0 if idle else [0, 0.8, 1.6, 0.8][f]; sw = 0.5 * [0, 1, 0, -1][f]
        P = [part([(3.0, 21.6), (5.0, 18.6), (14.0, 17.6), (24.0 + ext, 17.8), (29.0 + ext, 19.0), (29.6 + ext, 21.6)], foot, z=1, name='foot',
                  tone=4, lightp=(0.6, 0.0))]
        P.append(part(ell(26.4 + ext, 18.4, 2.8, 2.1, -10), foot, z=1.2, name='head', tone=4, lightp=(0.5, 0.1)))
        # body whorl: a big ball, light from the upper front; two faint spiral lines follow its curve
        cx, cy, rx, ry = 15.0, 12.6, 7.0, 6.2
        spir = [(lambda X, Y, r=r: (np.abs(np.hypot((X - cx) / rx, (Y - cy) / ry) - r) < 0.07) & (Y < cy + 3.5), -2) for r in (0.5, 0.78)]
        P.append(part(ell(cx, cy, rx, ry, -12), shell, z=3, name='whorl0', marks=spir, lightp=(0.62, 0.22)))
        for i, (wx, wy, wr) in enumerate(((11.2, 7.6, 4.3), (8.2, 4.0, 2.9), (6.0, 1.6, 1.7))):   # the spire: three smaller whorls up and back
            P.append(part(ell(wx, wy, wr * 1.15, wr * 0.85, -35), spire, z=2.9 - 0.1 * i, name='whorl%d' % (i + 1), lightp=(0.6, 0.25)))
        P.append(part(ell(20.2, 15.0, 1.6, 2.6, 15), ap, z=3.4, shade='flat', tone=2, outline=False, name='ap'))
        P.append(part(ell(20.8, 14.8, 0.6, 2.2, 15), shell, z=3.45, shade='flat', tone=4, outline=False, sep=False, name='lip'))
        P.append(_translucent([(27.0 + ext, 17.6), (30.0 + ext, 15.2 + sw)], 0.55, '#d4ccb4', 200, 4, 'tent'))
        P.append(_translucent([(27.4 + ext, 18.2), (31.4 + ext, 17.2 - sw)], 0.55, '#c8c0a6', 180, 0.5, 'tent2'))
        return P, [(27.2 + ext, 18.0, '#2a2018')]
    return Crawler('great_pond_snail', frame, 36, 26, prefix='crawl_')
def _cone(name, shell_c, band_c=None, rib=False, foot_c='#c4bca6', n=6, r0=5.4, step=2.6, shrink=0.82, ang=-38.0):
    """cone snail (ref: ac baicalia; guidelines: shell compact and low, angled back over the body): whorls from the big body whorl at
    the aperture back and up to the apex, each
    lit as a ball, sutures from the part overlap, optional spiral bands / axial ribs as soft grooves; pale foot and head"""
    shell = ramp(shell_c, step=0.09); foot = ramp(foot_c)
    ax = (-math.cos(math.radians(ang)), math.sin(math.radians(ang)))   # unit vector toward the apex: back (-x) and up (-y)
    W = [(16.0 + ax[0] * step * i, 14.6 + ax[1] * step * i, r0 * shrink ** i) for i in range(n)]   # body whorl rests on the foot
    def frame(f, idle):
        ext = 0 if idle else [0, 0.8, 1.6, 0.8][f]; sw = 0.5 * [0, 1, 0, -1][f]
        P = [part([(5.0, 21.6), (7.0, 18.8), (15.0, 18.0), (23.0 + ext, 18.2), (27.4 + ext, 19.2), (28.0 + ext, 21.6)], foot, z=1, name='foot', tone=4, lightp=(0.6, 0.0))]
        P.append(part(ell(25.0 + ext, 18.6, 2.6, 2.0, -10), foot, z=1.2, name='head', tone=4, lightp=(0.5, 0.1)))
        for i, (cx, cy, r) in enumerate(W):
            mk = []
            if band_c: mk.append((lambda X, Y, cx=cx, cy=cy, r=r: np.abs((X - cx) * ax[1] - (Y - cy) * ax[0] - 0.25 * r) < 0.45, -2))
            if rib: mk += [(lambda X, Y, cx=cx, cy=cy, d=d: np.abs((X - cx) * ax[0] + (Y - cy) * ax[1] - d) < 0.4, -1) for d in (-0.5 * r, 0.3 * r)]
            P.append(part(ell(cx, cy, r * 1.1, r * 0.9, ang + 90), shell, z=3 - 0.1 * i, name='whorl%d' % i, marks=mk, lightp=(0.62, 0.22)))
        P.append(part(ell(20.0, 16.0, 1.6, 2.2, 15), ramp('#3e2c1c'), z=3.4, shade='flat', tone=2, outline=False, name='ap'))
        P.append(_translucent([(26.0 + ext, 17.8), (29.0 + ext, 15.4 + sw)], 0.5, pal.mix(foot_c, '#ffffff', 0.15), 210, 4, 'tent'))
        P.append(_translucent([(26.4 + ext, 18.4), (30.4 + ext, 17.4 - sw)], 0.5, foot_c, 180, 0.5, 'tent2'))
        return P, [(26.2 + ext, 18.0, '#2a2018')]
    return Crawler(name, frame, 34, 26, prefix='crawl_')
def silty_hornsnail():
    # set: long HORN-shaped conical shell in copper-brown / dark SPIRAL BANDS / pale foot and slender tentacles; the shell stays fixed
    # while the foot glides
    return _cone('silty_hornsnail', '#8c5634', band_c=True, n=6, r0=5.2, step=2.4, shrink=0.82)
def rasp_elimia():
    # set: Elimia - tall slender olive-brown cone with fine AXIAL RIBS (a rasp-like surface) and a darker spiral line; pale foot
    return _cone('rasp_elimia', '#7a6238', band_c=True, rib=True, n=5, r0=5.0, step=2.3, shrink=0.8, foot_c='#c8c0aa')
# ------------------------------------------------------------------ crayfish
def _cray(name, body_c, claw_c, tip_c, marks=(), claw_marks=(), leg_c=None, ant_c=None, claw_w=1.0, rostrum=2.8, eyes=True, deep=1.0):
    """crayfish in the ref shrimps' proportions: an arched, deep body (carapace + segmented tail ending in a fan), soft segment
    grooves, big claws held forward, thin lighter legs (far ones translucent), long thin translucent antennae"""
    body = ramp(body_c); claw = ramp(claw_c); clawf = [pal.mix(c, '#000000', 0.18) for c in claw]; tip = ramp(tip_c)
    leg_c = leg_c or pal.mix(body_c, '#e8dcc4', 0.25); ant_c = ant_c or pal.mix(body_c, '#e8dcc4', 0.3)
    yb = lambda y: 13.4 + (y - 13.4) * deep
    top = [(2.0, yb(14.6)), (4.0, yb(13.2)), (8.0, yb(12.2)), (12.0, yb(11.4)), (16.0, yb(10.8)), (20.0, yb(10.0)), (24.0, yb(9.6)), (27.6, yb(10.0)),
           (30.4, yb(11.0)), (30.4 + rostrum, yb(12.2))]
    bot = [(30.6, yb(13.6)), (30.2, yb(16.2)), (27.0, yb(17.6)), (22.0, yb(17.6)), (17.0, yb(17.2)), (12.0, yb(16.8)), (8.0, yb(16.4)), (5.0, yb(16.6)),
           (3.0, yb(17.8)), (1.2, yb(17.2))]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 13.0) * 0.25) < 0.5) & (Y > yb(10.5)), -1) for x0 in (5.6, 8.6, 11.6, 14.6, 17.6)]
    neck = [(lambda X, Y: (np.abs(X - 21.4 - (Y - 13.0) * 0.35) < 0.5), -1)]
    lb = yb(17.6) - 0.6
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.4 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + neck + list(marks), lightp=(0.62, 0.15))]
        P.append(part([(1.0, yb(15.6)), (3.6, yb(15.2)), (3.4, yb(19.4)), (0.6, yb(19.0))], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.6, 23.2, 20.8)):   # walking legs: thin, a little lighter, the far ones translucent
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(_translucent([(x, lb), (x + 0.9 + 0.6 * up, lb + 4.0 - up)], 0.42, leg_c, 240, 4, 'leg%d' % k))
            P.append(_translucent([(x + 1.2, lb - 0.2), (x + 2.0, lb + 3.8)], 0.42, pal.mix(leg_c, '#000000', 0.2), 190, 0.4, 'legb%d' % k))
        def claws(dx, dy, z, rp, far):
            w = claw_w
            return [part(cap([(30.0 + dx, 15.0 + dy), (33.6 + dx, 16.2 + dy), (36.0 + dx, 15.6 + dy)], [1.1, 1.0, 1.0]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                    part(ell(39.0 + dx, 15.4 + dy, 3.6, 2.3 * w, -6), rp, z=z + 0.05, name='palm%d' % far, marks=list(claw_marks) if not far else [], lightp=(0.5, 0.2)),
                    part([(41.6 + dx, 14.2 + dy), (45.6 + dx, 14.6 + dy - o), (41.8 + dx, 15.6 + dy)], tip, z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far),
                    part([(41.6 + dx, 16.6 + dy), (45.0 + dx, 16.2 + dy + o), (41.6 + dx, 15.8 + dy)], tip, z=z + 0.06, shade='flat', tone=2 - far, outline=False, name='tip%d' % far)]
        P += claws(1.2, -1.6, 0.6, clawf, 1) + claws(0, 0, 5, claw, 0)
        sw = (0.6 if not idle else 0.3) * ph
        P.append(_translucent([(32.6, 11.4), (37.0, 8.2), (42.0, 6.6 + sw), (47.0, 6.4 + sw), (50.0, 7.4 + sw)], 0.45, ant_c, 190, 6, 'ant'))
        P.append(_translucent([(32.4, 11.8), (36.4, 10.4), (40.0, 10.2 - sw)], 0.45, ant_c, 160, 6, 'ant2'))
        return P, ([(31.0, 11.4, '#2a1c12'), (31.0, 10.4, '#f0e2c0')] if eyes else [])
    return Crawler(name, frame, 54, 24)
def rusty_crayfish():
    # set: Faxonius rusticus - brown crayfish, arched deep body / a RUSTY SPOT on each side of the carapace / big claws with a BLACK
    # BAND before ORANGE fingertips / thin pale legs, long thin antennae
    rust = [(lambda X, Y: ((X - 25.6) / 2.0) ** 2 + ((Y - 13.4) / 1.3) ** 2 < 1, '#a4442a')]
    band = [(lambda X, Y: (X > 39.6) & (X < 40.8), '#2a1c14')]
    return _cray('rusty_crayfish', '#845a36', '#8a6038', '#d06a2c', rust, band, leg_c='#9c7c56', ant_c='#a8865e')
def appalachian_brook_crayfish():
    # set: stream crayfish with a short broad rostrum / OLIVE-BROWN with darker MOTTLING over carapace and tail / BROAD heavy claws with
    # red-brown fingertips
    rng = np.random.RandomState(3); sp = list(zip(rng.uniform(4, 28, 9), rng.uniform(11.4, 15.8, 9)))
    mot = [(lambda X, Y, p=p: (X - p[0]) ** 2 + ((Y - p[1]) * 1.4) ** 2 < 0.9, -1) for p in sp]
    return _cray('appalachian_brook_crayfish', '#6e6438', '#746838', '#9a4026', mot, claw_w=1.25, rostrum=2.0)
def noble_crayfish():
    # set: Astacus astacus - BIG dark peat-brown crayfish, rough heavy claws whose undersides and joints are CRIMSON, red fingertips,
    # long rostrum
    under = [(lambda X, Y: (Y > 16.2) & (X > 34), '#a43a2a')]
    return _cray('noble_crayfish', '#5e4028', '#624228', '#b8402a', claw_marks=under, claw_w=1.35, rostrum=3.6, deep=1.08)
def florida_cave_crayfish():
    # set: Procambarus cave crayfish - ghost-white, translucent-looking body with a faint pink cast at the joints / NO EYES / very long
    # thin antennae / slender claws
    joints = [(lambda X, Y: (np.abs(X - 21.4 - (Y - 13.0) * 0.35) < 0.9), '#e2b4aa')]
    return _cray('florida_cave_crayfish', '#d8d0c6', '#dcd2c8', '#e0a89a', joints, leg_c='#e6dcd2', ant_c='#eadfd6', claw_w=0.8, rostrum=3.4, eyes=False, deep=0.9)
# ------------------------------------------------------------------ crab
def pantanal_crab():
    # Dilocarcinus pagei from the front, walking sideways: broad DOMED red-brown carapace, mottled, with a darker under-rim / eyes on
    # short stalks / orange-red claws with dark fingertips held low in front / four thick jointed walking legs on each side
    shell = ramp('#a2582e'); under = ramp('#7c3e22'); legr = ramp('#a86438'); clawr = ramp('#c0602e', sig=True); tip = ramp('#3a2418'); cx = 20.0
    rng = np.random.RandomState(7); sp = list(zip(rng.uniform(cx - 7.0, cx + 7.0, 9), rng.uniform(7.0, 11.6, 9)))
    mott = [(lambda X, Y, p=p: ((X - p[0]) / 1.1) ** 2 + ((Y - p[1]) / 0.8) ** 2 < 1, -1) for p in sp]
    dome = lambda X, Y: ((((X - cx) / 9.6) ** 2 + ((Y - 11.6) / 5.4) ** 2) < 1) & (Y < 12.6)
    def frame(f, idle):
        P = []
        for side in (-1, 1):
            for k in range(4):
                up = 1.4 if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip = (cx + side * (7.4 - k * 0.6), 11.4 + k * 0.6); knee = (cx + side * (11.6 + k * 0.6), 9.6 + k * 1.2 - up * 0.5)
                foot = (cx + side * (14.0 + k * 1.3), 20.6 - up)
                P.append(part(cap([hip, knee], 0.62), legr, z=1 + k * 0.01, shade='flat', tone=4 - (k % 2), name='leg%d%d' % (side, k)))
                P.append(part(cap([knee, foot], 0.5), legr, z=1 + k * 0.01, shade='flat', tone=3 - (k % 2), name='leg%d%d' % (side, k)))
                P.append(part(ell(knee[0], knee[1], 0.55, 0.55), legr, z=1.02 + k * 0.01, shade='flat', tone=5, outline=False, sep=False, name='leg%d%d' % (side, k)))
        P.append(part(ell(cx, 12.4, 8.8, 1.9), under, z=2.8, name='under', lightp=(0.5, 0.2)))
        P.append(part(dome, shell, z=3, name='shell', marks=mott, lightp=(0.5, 0.18)))
        for side in (-1, 1):
            P.append(part(cap([(cx + side * 2.2, 7.0), (cx + side * 2.6, 5.2)], 0.7), shell, z=2.5, shade='flat', tone=3, name='stalk'))
            P.append(part(cap([(cx + side * 5.6, 13.0), (cx + side * 6.4, 14.8)], 1.3), clawr, z=4, name='arm%d' % side, lightp=(0.5, 0.2)))
            P.append(part(ell(cx + side * 4.4, 16.0, 3.8, 2.6, -side * 12), clawr, z=4.1, name='claw%d' % side, lightp=(0.45, 0.2)))
            o = 0.6 * [0, 1, 0, -1][f] if not idle else 0
            P.append(part([(cx + side * 1.4, 15.4), (cx + side * -0.4, 15.8 - o), (cx + side * 1.2, 16.4)], tip, z=4.2, shade='flat', tone=3, outline=False, name='tip'))
            P.append(part([(cx + side * 1.4, 17.0), (cx + side * -0.2, 17.6 + o), (cx + side * 1.6, 17.8)], tip, z=4.2, shade='flat', tone=3, outline=False, name='tip'))
        eyes = [(cx - 2.6, 4.6, '#241812'), (cx + 2.6, 4.6, '#241812'), (cx - 2.6, 3.6, '#f0e2c0'), (cx + 2.6, 3.6, '#f0e2c0')]
        return P, eyes
    return Crawler('pantanal_crab', frame, 42, 24)
# ------------------------------------------------------------------ turtle
def eastern_musk_turtle():
    # set: Sternotherus odoratus - small HIGH-DOMED smooth olive-brown shell lit as one volume, soft scute seams / dark grey-olive
    # head with TWO PALE YELLOW STRIPES / pointed snout with chin barbels / short legs / small yellowish plastron edge
    from sp4 import _turtle
    top = [(10.0, 15.0)] + [(x, 15.0 - 8.2 * math.sqrt(max(0, 1 - ((x - 20.0) / 10.0) ** 2)) ** 0.9) for x in np.linspace(10.2, 29.8, 21)] + [(30.0, 15.0)]
    seams = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 11.0) * k) < 0.45) & (Y > 8.4), -1) for x0, k in ((15.4, -0.35), (20.0, 0.0), (24.6, 0.35))]
    seams += [(lambda X, Y: np.abs(Y - 13.8) < 0.45, -1)]
    hm = [(lambda X, Y: np.abs(Y - 12.4) < 0.5, '#d8cc86'), (lambda X, Y: (np.abs(Y - 14.4) < 0.5) & (X > 32), '#c8bc78')]
    legs = [((27.0, 15.4), (28.6, 18.4), (29.4, 21.6), True), ((13.4, 15.4), (12.4, 18.4), (12.0, 21.6), True),
            ((25.6, 15.2), (26.6, 18.2), (27.2, 21.6), False), ((14.8, 15.2), (14.2, 18.2), (14.0, 21.6), False)]
    extra = lambda f, idle: [line([(35.0, 17.0), (35.2, 18.0)], '#9a9070', z=2.8)]
    mk = _turtle('eastern_musk_turtle', 44, 26, top, ramp('#70582e'), ramp('#c8b070'), ramp('#5e5a44'), (34.0, 13.6, 3.68, 2.53), [(29.4, 14.6), (32.0, 14.0)],
                 legs, [(10.4, 15.4), (8.0, 16.6)], seams, [], hm, (1.4, -0.8), extra)
    return _ringed(mk([(10.0, 14.8), (30.0, 14.8), (29.2, 16.4), (11.0, 16.4)]), '#a89850')
def _ringed(c, ring, head_k=None):
    """wrap a Crawler / PartSwimmer: an iris ring hugging the pupil at the bottom-left (behind / below), so the eye reads at 1x"""
    orig = c.frame
    def frame(f, idle):
        P, eyes = orig(f, idle)
        if eyes:
            x, y, _ = eyes[0]; eyes = [(x - 1.0, y, ring), (x, y + 1.0, ring), (x - 1.0, y + 1.0, pal.mix(ring, '#000000', 0.25))] + list(eyes)
        return P, eyes
    c.frame = frame; return c
def loggerhead_musk_turtle():
    # Sternotherus minor minor: small turtle with a high keeled carapace, brown-orange shell with dark streaks and soft scute seams,
    # oversized pinkish-grey head with dark spots, small yellowish plastron, short tail
    from sp4 import _turtle
    top = [(9.0, 15.0)] + [(x, 15.0 - 8.2 * math.sqrt(max(0, 1 - ((x - 20.0) / 11.0) ** 2)) - (0.8 if abs(x - 19.5) < 2.5 else 0)) for x in np.linspace(9.2, 30.8, 23)] + [(31.0, 15.0)]
    seams = [(lambda X, Y, x0=x0, k=k: (np.abs(X - x0 - (Y - 10) * k) < 0.45) & (Y > 8.4), -1) for x0, k in ((15.0, -0.3), (20.0, 0.0), (25.0, 0.3))] + [(lambda X, Y: np.abs(Y - 13.4) < 0.45, -1)]
    streak = [(lambda X, Y, x0=x0: (np.abs((X - x0) - (Y - 10.5) * 0.5) < 0.45) & (Y > 8.6) & (Y < 13), -2) for x0 in (12.6, 17.4, 22.6, 27.4)]
    hm = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.4, '#5a4038') for p in ((33.6, 12.4), (35.2, 14.2), (36.6, 12.8), (34.4, 15.0))]
    legs = [((28.0, 15.4), (29.8, 18.4), (30.6, 21.6), True), ((12.6, 15.4), (11.6, 18.4), (11.2, 21.6), True),
            ((26.4, 15.2), (27.6, 18.2), (28.2, 21.6), False), ((14.4, 15.2), (13.8, 18.2), (13.6, 21.6), False)]
    mk = _turtle('loggerhead_musk_turtle', 44, 26, top, ramp('#8e5a30'), ramp('#cbb27a'), ramp('#a08c80'), (35.4, 13.4, 4.37, 3.22), [(30.0, 14.6), (33.0, 14.0)],
                 legs, [(9.4, 15.4), (6.6, 16.8)], seams, streak, hm, (1.6, -0.8))
    return _ringed(mk([(9.0, 14.8), (31.0, 14.8), (30.2, 16.6), (10.0, 16.6)]), '#8a7050')
def toad_headed_turtle():
    # Mesoclemmys (side-necked): low, flat oval carapace dark olive-brown lit as one volume, broad flat toad-like head in grey-olive,
    # pale yellow jaw and throat with two small chin barbels, yellow plastron edge
    from sp4 import _turtle
    from parts import line as _line
    top = [(8.0, 14.6)] + [(x, 14.6 - 6.0 * math.sqrt(max(0, 1 - ((x - 20.0) / 12.4) ** 2))) for x in np.linspace(8.2, 32.0, 23)] + [(32.2, 14.6)]
    seams = [(lambda X, Y, x0=x0, k=k: (np.abs(X - x0 - (Y - 11) * k) < 0.45) & (Y > 9.6), -1) for x0, k in ((14.6, -0.3), (20.0, 0.0), (25.4, 0.3))] + [(lambda X, Y: np.abs(Y - 13.2) < 0.45, -1)]
    hm = [(lambda X, Y: Y > 14.4, '#d8c890')]   # pale jaw and throat; no dark mouth line (pixel_art_guidelines: mouths)
    legs = [((29.0, 15.0), (31.0, 18.2), (31.8, 21.6), True), ((11.6, 15.0), (10.6, 18.2), (10.2, 21.6), True),
            ((27.4, 14.8), (28.6, 18.0), (29.2, 21.6), False), ((13.4, 14.8), (12.8, 18.0), (12.6, 21.6), False)]
    def extra(f, idle):
        return [_line([(39.4, 18.6), (39.6, 19.8)], '#c8b880', z=2.8), _line([(38.2, 18.6), (38.3, 19.6)], '#c8b880', z=2.8)]
    mk = _turtle('toad_headed_turtle', 50, 24, top, ramp('#5e4c30'), ramp('#d0b860'), ramp('#86846a'), (38.6, 14.2, 5.29, 2.53, 4), [(31.0, 14.4), (35.2, 14.2)],
                 legs, [(8.4, 14.8), (5.6, 15.8)], seams, [], hm, (1.8, -0.8), extra)
    return _ringed(mk([(8.0, 14.4), (32.2, 14.4), (31.2, 16.2), (9.0, 16.2)]), '#a89040')
def european_pond_turtle():
    # Emys orbicularis: low-domed dark brown carapace sprinkled with yellow dots and short radiating streaks, dark skin with yellow
    # speckles, yellowish plastron edge
    from sp4 import _turtle
    top = [(9.0, 15.0)] + [(x, 15.0 - 6.8 * math.sqrt(max(0, 1 - ((x - 20.0) / 11.0) ** 2))) for x in np.linspace(9.2, 30.8, 23)] + [(31.0, 15.0)]
    seams = [(lambda X, Y, x0=x0, k=k: (np.abs(X - x0 - (Y - 11) * k) < 0.45) & (Y > 9.4), -1) for x0, k in ((15.0, -0.3), (20.0, 0.0), (25.0, 0.3))] + [(lambda X, Y: np.abs(Y - 13.6) < 0.45, -1)]
    rng = np.random.RandomState(61)
    dots = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.35, '#d8c050') for p in zip(rng.uniform(11, 29, 16), rng.uniform(9.4, 13.4, 16))]
    hm = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.35, '#d8c050') for p in ((32.6, 12.8), (33.4, 14.6), (31.8, 14.0))]   # head speckles kept behind the eye (guidelines: calm cells round the eye)
    legs = [((27.0, 15.4), (28.8, 18.4), (29.6, 21.6), True), ((13.0, 15.4), (12.0, 18.4), (11.4, 21.6), True),
            ((25.6, 15.2), (26.6, 18.2), (27.2, 21.6), False), ((14.4, 15.2), (13.8, 18.2), (13.6, 21.6), False)]
    mk = _turtle('european_pond_turtle', 44, 26, top, ramp('#4a3e26'), ramp('#ccb262'), ramp('#4e4836'), (34.6, 13.4, 3.68, 2.53), [(29.4, 14.6), (32.0, 14.0)],
                 legs, [(9.4, 15.4), (6.6, 16.6)], seams, dots, hm, (1.4, -0.8))
    return _ringed(mk([(9.0, 14.8), (31.0, 14.8), (30.2, 16.4), (10.0, 16.4)]), '#c8a040')
def chinese_softshell_turtle():
    # Pelodiscus sinensis, swimming: broad, round, leathery shell without scutes, olive-grey with small dark spots and a soft paler
    # rim, pale underside / thick neck and a head ending in a tubular snout / broad webbed front flippers that row, small hind feet
    from parts import PartSwimmer
    shell = ramp('#727052'); rim = ramp('#8c8a68'); skin = ramp('#80806a'); belly = ramp('#d2caa8')
    rng = np.random.RandomState(51); sp = list(zip(rng.uniform(11, 33, 14), rng.uniform(9.6, 15.4, 14)))
    spots = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.5, -2) for p in sp]
    top = [(6.0, 17.0)] + [(x, 17.0 - 8.4 * math.sqrt(max(0, 1 - ((x - 21.0) / 15.0) ** 2)) ** 0.75) for x in np.linspace(6.2, 35.8, 29)] + [(36.0, 17.0)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; P = []
        P.append(part(top + [(35.0, 18.4), (7.0, 18.4)], shell, z=3, name='shell', marks=spots, lightp=(0.55, 0.08)))
        P.append(part([(6.0, 16.6), (36.0, 16.6), (35.0, 18.4), (7.0, 18.4)], rim, z=3.05, name='shell', lightp=(0.5, 0.2)))
        P.append(part([(8.0, 18.0), (34.0, 18.0), (32.0, 20.0), (10.0, 20.0)], belly, z=3.1, name='belly', lightp=(0.5, 0.0)))
        P.append(part(cap([(33.0, 16.4), (37.4, 15.8), (40.0, 15.6)], [2.4, 2.1, 1.9]), skin, z=2.6, name='neck', lightp=(0.5, 0.2)))
        P.append(part(ell(41.6, 15.4, 3.2, 2.4, -4), skin, z=2.7, name='head', lightp=(0.5, 0.15)))
        P.append(part(cap([(44.2, 15.6), (46.8, 15.2)], [0.9, 0.7]), skin, z=2.75, name='snout', tone=2))
        a = 24.0 * ph   # front flippers row fore-aft (far one darker, behind the shell); hind feet paddle less
        def flip(cx, cy, ln, wd, ang, z, tone):
            r = math.radians(ang); ux, uy = -math.cos(r), math.sin(r) * 0.85; nx, ny = -uy, ux
            tip = (cx + ux * ln, cy + uy * ln)
            return part([(cx + nx * wd * 0.5, cy + ny * wd * 0.5), (tip[0] + nx * wd, tip[1] + ny * wd), (tip[0] - nx * wd * 0.6, tip[1] - ny * wd * 0.6),
                         (cx - nx * wd * 0.5, cy - ny * wd * 0.5)], skin, z=z, tone=tone, name='flip%d' % int(z * 10), lightp=(0.5, 0.3))
        P.append(flip(30.0, 18.6, 9.0, 2.2, 28 + a, 3.6, 3)); P.append(flip(32.0, 17.4, 7.6, 1.8, 42 - a, 1.0, 2))
        P.append(flip(11.0, 18.6, 5.4, 1.8, 18 - a * 0.5, 3.5, 3)); P.append(flip(12.4, 17.6, 4.6, 1.5, 30 + a * 0.5, 0.9, 2))
        P.append(part(cap([(7.0, 17.6), (4.0, 18.2)], [0.9, 0.4]), skin, z=2.5, name='tail'))
        return P, [(42.4, 14.4, '#241e14'), (42.4, 13.4, '#f0e2c0')]
    return _ringed(PartSwimmer('chinese_softshell_turtle', frame, 56, 34, tilt=10.0), '#a8a060')
# ------------------------------------------------------------------ salamanders
from matplotlib.path import Path as _Path
from scipy.interpolate import PchipInterpolator as _Pchip
# salamander side-view silhouette (u: 0 tail tip -> 1 snout), in units of the trunk height above / below the mid line: a long tail
# tapering to a point, an arched trunk, a slight neck, a flat-topped head a little wider than the neck, a rounded snout
_TOP = _Pchip([0.0, 0.12, 0.3, 0.46, 0.6, 0.72, 0.79, 0.85, 0.92, 0.975, 1.0], [0.04, 0.16, 0.42, 0.78, 1.0, 0.96, 0.8, 0.9, 0.86, 0.6, 0.12])
_BOT = _Pchip([0.0, 0.12, 0.3, 0.46, 0.6, 0.72, 0.79, 0.85, 0.92, 0.975, 1.0], [0.04, 0.12, 0.3, 0.66, 0.9, 0.86, 0.66, 0.7, 0.62, 0.38, 0.1])
# cute proportions (Khoi, 31 Oct 2026: "dễ thương hơn"): a shorter tail, a plump trunk, a BIG round head (as tall as the trunk) with a
# short rounded snout, the eye high and forward on it
_TOPC = _Pchip([0.0, 0.1, 0.26, 0.4, 0.52, 0.64, 0.71, 0.78, 0.86, 0.93, 0.98, 1.0], [0.06, 0.2, 0.5, 0.86, 1.0, 0.96, 0.84, 1.04, 1.1, 0.96, 0.64, 0.2])
_BOTC = _Pchip([0.0, 0.1, 0.26, 0.4, 0.52, 0.64, 0.71, 0.78, 0.86, 0.93, 0.98, 1.0], [0.06, 0.16, 0.4, 0.8, 1.0, 0.96, 0.8, 0.86, 0.9, 0.8, 0.56, 0.2])
# flat giant-salamander / mudpuppy proportions (photos): a long low trunk, a broad FLAT head no taller than the neck with a wide
# rounded snout, a paddle tail that stays tall to near its rounded tip
_TOPF = _Pchip([0.0, 0.1, 0.22, 0.36, 0.5, 0.64, 0.74, 0.79, 0.86, 0.93, 0.98, 1.0], [0.06, 0.24, 0.46, 0.8, 1.0, 1.0, 0.86, 0.7, 0.86, 0.84, 0.56, 0.16])
_BOTF = _Pchip([0.0, 0.1, 0.22, 0.36, 0.5, 0.64, 0.74, 0.79, 0.86, 0.93, 0.98, 1.0], [0.06, 0.2, 0.4, 0.76, 1.0, 1.04, 0.9, 0.68, 0.8, 0.76, 0.5, 0.16])
# axolotl (photos): a slender cylindrical trunk about 1/7 of the length deep, a long tail, and a BROAD head clearly taller than the neck
_TOPA = _Pchip([0.0, 0.1, 0.25, 0.42, 0.55, 0.68, 0.76, 0.83, 0.9, 0.96, 0.99, 1.0], [0.05, 0.2, 0.45, 0.85, 1.0, 0.95, 0.84, 1.15, 1.2, 1.0, 0.6, 0.2])
_BOTA = _Pchip([0.0, 0.1, 0.25, 0.42, 0.55, 0.68, 0.76, 0.83, 0.9, 0.96, 0.99, 1.0], [0.05, 0.16, 0.38, 0.8, 1.0, 0.95, 0.8, 0.95, 1.0, 0.86, 0.55, 0.2])
def _gills(x0, y0, col, n=3, ln=3.6, spread=1.4, fr=4):
    gr = ramp(col)
    def g(f, idle):
        s = 0.5 * [0, 1, 0, -1][f]; out = []
        for k in range(n):   # three stalks fanning out up, up-back and back from behind the head
            ang = math.radians(-100 - 38 * k); a = (x0 - 0.4 * k, y0 + k * spread * 0.8)
            b = (a[0] + ln * math.cos(ang), a[1] + ln * math.sin(ang) + s)
            out.append(part(cap([a, b], [0.55, 0.45]), gr, z=3.5, name='gill', shade='flat', tone=2, outline=False))   # a thin stalk
            ln_ = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uy = (b[0] - a[0]) / ln_, (b[1] - a[1]) / ln_
            for j_, q in enumerate(np.linspace(0.35, 1.0, fr)):   # feathery side branches, alternating, a lighter tone
                px, py = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q; sd = 1 if j_ % 2 == 0 else -1
                out.append(_translucent([(px, py), (px - uy * 1.4 * sd + ux * 0.6, py + ux * 1.4 * sd + uy * 0.6)], 0.4, gr[4], 230, 3.6, 'gf'))
        return out
    return g
def _salamander(name, L, ht, hb, body_c, belly_c, marks=(), belly_marks=(), gills=None, fin=None, fin_c=None, crest=None, iris='#c89040',
                eye_size=2, leg_r=(1.0, 0.85, 0.7), base=12.0, CH=24, wav_k=0.0, toes=None, bot_wave=0.0, cute=True, blush=None, prof=None, eye_dy=None,
                head_marks=(), legs_u=None, fin_alpha=225):
    """side-view salamander / newt in the ref crawler style: one body mass lit from the upper front with a paler belly band of its
    own colour, a long tail tapering to a point (optional translucent tail fin, jagged crest), four splayed legs that bend at the
    elbow / knee with three toes on the ground, and a readable eye (catchlight over the pupil, iris behind)"""
    body = ramp(body_c); bel = ramp(belly_c); finr = ramp(fin_c or pal.mix(body_c, '#e8dcc4', 0.3))
    xs = np.linspace(0.0, L, 60)
    prof = prof or ('cute' if cute else 'normal')
    TP, BT = {'cute': (_TOPC, _BOTC), 'flat': (_TOPF, _BOTF), 'normal': (_TOP, _BOT), 'axo': (_TOPA, _BOTA)}[prof]
    top = lambda x: base - ht * float(TP(min(1.0, max(0.0, x / L))))
    bot = lambda x: base + hb * float(BT(min(1.0, max(0.0, x / L)))) + (bot_wave * math.sin(x * 1.4) if 0.3 * L < x < 0.7 * L else 0.0)   # loose skin frill
    ground = base + hb * 0.95 + (1.8 if cute else 2.4)   # cute: short stubby legs
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; P = []; wav = (0 if idle else wav_k) * ph
        dy = lambda x: wav * math.sin((L - x) / L * math.pi * 1.5) * max(0.0, 1 - x / (0.6 * L))   # the tail swings, the head stays
        poly = [(x, top(x) + dy(x)) for x in xs] + [(x, bot(x) + dy(x)) for x in xs[::-1]]
        path = _Path(np.array(poly)); inside = lambda X, Y: path.contains_points(np.stack([X.ravel(), Y.ravel()], 1)).reshape(X.shape)
        botl = np.array([bot(x) + dy(x) for x in xs])
        P.append(part(poly, body, z=3, name='body', marks=list(marks) + list(head_marks), lightp=(0.66, 0.1)))
        P.append(part(lambda X, Y: inside(X, Y) & (Y > np.interp(X, xs, botl) - 0.3 * hb - 0.5) & (X > 0.22 * L) & (X < 0.97 * L), bel, z=3.05, name='body',
                      marks=list(belly_marks), sep=False, lightp=(0.5, 0.0)))
        if fin:   # translucent tail fin: (end u, height above, height below)
            u1, fa, fb = fin; fx = np.linspace(0.0, u1 * L, 24)
            sh = lambda x: math.sin(min(1.0, x / (u1 * L)) * math.pi) ** 0.7
            fp = [(x, top(x) + dy(x) - fa * sh(x)) for x in fx] + [(x, bot(x) + dy(x) + fb * sh(x)) for x in fx[::-1]]
            P.append(part(fp, finr, z=2.9, name='body', lightp=(0.5, 0.2), alpha=fin_alpha))
        if crest:   # jagged crest along the back: (start u, end u, height)
            c0, c1, chh = crest; cx = np.arange(c0 * L, c1 * L, 1.0)
            cp = [(x, top(x) + dy(x) + 0.6) for x in cx[::-1]] + [(x, top(x) + dy(x) - chh * (0.5 + 0.5 * math.sin((x - c0 * L) / ((c1 - c0) * L) * math.pi)) * (1.0 if k % 2 == 0 else 0.45))
                                                               for k, x in enumerate(cx)]
            P.append(part(cp, finr, z=2.95, name='body', lightp=(0.5, 0.2)))
        # legs: near ones in front (lit), far ones behind (darker, feet a little higher); front legs reach forward, hind legs back
        fu, hu = legs_u or ((0.66, 0.4) if prof == 'cute' else (0.73, 0.47))
        LG = ((fu, 1, True), (hu, -1, True), (fu - 0.02, 1, False), (hu + 0.02, -1, False))
        for k, (u, sgn, near) in enumerate(LG):
            x = u * L + (0 if near else 1.0 * sgn); yb = bot(x) + dy(x)
            step = (1 if (k % 2 == 0) == (ph > 0) else -1) if ph else 0; lift = 0.8 if step > 0 else 0.0; fw = 0.6 * step * sgn
            gy = ground - (0.5 if not near else 0.0)
            kx = 1.2 if cute else 1.7; hip = (x, yb - 0.9); knee = (x + sgn * kx + fw * 0.5, yb + 0.7 - lift * 0.5); foot = (x + sgn * (kx + 0.5) + fw, gy - lift)
            P.append(part(cap([hip, knee, foot], list(leg_r)), body, z=4 if near else 1, tone=3 if near else 2, name='leg%d' % k, lightp=(0.5, 0.2)))
            tc = (ramp(toes)[3] if near else ramp(toes)[2]) if toes else (body[2] if near else body[1])
            for dx in (-1.1, 0.0, 1.1):
                P.append(line([foot, (foot[0] + dx + sgn * 0.6, foot[1] + 0.5)], tc, z=4.1 if near else 1.1, w=0.45))
        if blush:   # a soft warm cheek under and behind the eye (2-3 px), part of the head colour, not a second eye
            bx = 0.9 * L - 1.6; by = top(0.9 * L) + 4.0
            P.append(part(ell(bx, by, 1.3, 0.8), ramp(blush), z=3.2, shade='flat', tone=3, outline=False, sep=False, name='body', alpha=200))
        if gills: P += gills(f, idle)
        ex = (0.9 if prof == 'cute' else 0.925) * L; ey = top(ex) + (eye_dy if eye_dy is not None else (2.2 if prof == 'cute' else 1.6))   # guidelines eye: off-white catchlight directly over a near-black pupil,
        eyes = [(ex - 1.0, ey, iris), (ex, ey + 1.0, iris), (ex - 1.0, ey + 1.0, pal.mix(iris, '#000000', 0.25))] if eye_size >= 2 else [(ex - 1.0, ey, iris)]
        eyes += [(ex, ey, '#1a120c'), (ex, ey - 1.0, '#f0ead6')]   # ring pixels hugging the pupil at the bottom-left (behind / below)
        return P, eyes
    return Crawler(name, frame, int(L + 10), CH)
def hellbender():
    # set (photos): Cryptobranchus - very FLAT, a broad flat head with TINY eyes on top, thick wrinkled SKIN FOLDS bulging along the
    # lower flank, olive-brown mottled with dark blotches, short stout legs with pale toes, a tall keeled PADDLE tail with a rounded tip
    L = 46; base = 11.0
    rng = np.random.RandomState(13)
    blot = [(lambda X, Y, p=p: ((X - p[0]) / 1.8) ** 2 + ((Y - p[1]) / 1.0) ** 2 < 1, -2) for p in zip(rng.uniform(6, 40, 10), rng.uniform(8.2, 11.2, 10))]
    fold = [(lambda X, Y: (X > 0.22 * L) & (X < 0.8 * L) & (np.abs(Y - (base + 1.0 + 0.6 * np.sin(X * 1.05))) < 0.5), 2),    # wrinkled skin fold:
            (lambda X, Y: (X > 0.22 * L) & (X < 0.8 * L) & (np.abs(Y - (base + 2.0 + 0.6 * np.sin(X * 1.05))) < 0.5), -1)]   # a lit ridge over a groove
    return _salamander('hellbender', L, 3.4, 3.4, '#6e5a38', '#8c7652', blot + fold, fin=(0.36, 3.2, 2.4), fin_c='#6a5636', iris='#a88a48', eye_size=1,
                       leg_r=(1.4, 1.2, 1.0), base=base, CH=22, bot_wave=0.9, prof='flat', eye_dy=1.0, toes='#b49a72', legs_u=(0.69, 0.4))
def mudpuppy():
    # set (photos): Necturus - rusty grey-brown with scattered BLUE-BLACK SPOTS, a dark stripe from the snout through the eye, flat
    # head, bushy MAROON feathery gills behind the head, short legs with four toes, flat finned tail with a darker tip
    L = 38; base = 12.0
    rng = np.random.RandomState(23)
    sp = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.5, '#3a3640') for p in zip(rng.uniform(6, 30, 14), rng.uniform(9.6, 12.6, 14))]
    stripe = [(lambda X, Y: (X > 0.86 * L) & (X < 0.98 * L) & (np.abs(Y - (base - 1.0)) < 0.5) & (np.abs(X - 0.925 * L) > 1.2), -2)]
    return _salamander('mudpuppy', L, 4.0, 3.4, '#7c6648', '#a8947a', sp + stripe, gills=_gills(0.83 * L, base - 2.6, '#8a2e36', ln=3.8), fin=(0.36, 2.6, 1.8),
                       fin_c='#6e5a40', iris='#9a8858', eye_size=1, base=base, CH=24, prof='flat', eye_dy=1.6, legs_u=(0.69, 0.41))
def axolotl():
    # set (photos): Ambystoma mexicanum, leucistic - creamy white body with a faint pink cast, a very BROAD round head with small black
    # eyes, a crown of three pairs of hot-pink FEATHERY GILLS fanning out behind the head, a fin from behind the gills along the back
    # and round the tail, slender legs with long pink-tipped fingers
    L = 36; base = 13.0
    return _salamander('axolotl', L, 2.7, 2.4, '#ecd6cc', '#f2e2da', [], gills=_gills(0.82 * L, base - 2.8, '#e0507a', ln=4.6, spread=1.4, fr=5),
                       fin=(0.8, 2.6, 2.0), fin_c='#f6e4e2', fin_alpha=170, iris='#3a2a2c', eye_size=1, base=base, CH=24, toes='#e4a0a8', blush='#f0b0b4',
                       prof='axo', eye_dy=1.4, legs_u=(0.72, 0.45), leg_r=(0.8, 0.7, 0.55))
def chinese_fire_bellied_newt():
    # set (photos): Cynops orientalis - small and slim, smooth dark charcoal back, bright ORANGE-RED belly with BLACK BLOTCHES showing
    # along the lower edge, small rounded head with a gold eye, flattened tail with a low dark fin, orange-tinted toes
    L = 30; base = 11.0
    bb = [(lambda X, Y, p=p: (X - p[0]) ** 2 + ((Y - p[1]) * 1.5) ** 2 < 0.9, '#2a2226') for p in zip(np.linspace(9, 24, 5) + np.array([0, 0.6, -0.4, 0.8, 0]), [base + 2.6] * 5)]
    return _salamander('chinese_fire_bellied_newt', L, 3.8, 3.4, '#3a3a40', '#e2602c', [], belly_marks=bb, fin=(0.42, 1.6, 1.2), fin_c='#3e3e44', iris='#d09a40',
                       leg_r=(0.9, 0.75, 0.6), base=base, CH=20, prof='normal', toes='#d4703a', legs_u=(0.74, 0.46))
def great_crested_newt():
    # set (photos): Triturus cristatus, breeding male - dark brown warty skin with darker spots and fine WHITE STIPPLING on the lower
    # flanks and head, ORANGE-YELLOW belly with black blotches, a tall JAGGED CREST along the back that breaks at the hips, a separate
    # tail crest and a silvery-white tail stripe, gold eye, orange toes
    L = 34; base = 12.0
    rng = np.random.RandomState(41)
    warts = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.55, -2) for p in zip(rng.uniform(6, 28, 12), rng.uniform(8.8, 11.6, 12))]
    stip = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.3, 3) for p in zip(rng.uniform(8, 31, 12), rng.uniform(12.4, 13.6, 12))]
    bblot = [(lambda X, Y, p=p: (X - p[0]) ** 2 + ((Y - p[1]) * 1.6) ** 2 < 0.8, '#2a2018') for p in zip(np.linspace(12, 28, 5) + np.array([0, 0.7, -0.5, 0.4, 0]), [base + 2.8] * 5)]
    stripe = [(lambda X, Y: (X < 0.34 * L) & (np.abs(Y - (base - 0.2)) < 0.5), '#dcdcd2')]
    return _salamander('great_crested_newt', L, 4.0, 3.4, '#46392a', '#e8a030', warts + stip + stripe, belly_marks=bblot, fin=(0.36, 2.0, 1.2), fin_c='#3e3226',
                       crest=(0.44, 0.76, 3.2), iris='#d09a40', leg_r=(1.0, 0.85, 0.7), base=base, CH=22, prof='normal', toes='#d08a3a', legs_u=(0.74, 0.47))
ALL = ['great_pond_snail', 'silty_hornsnail', 'rasp_elimia', 'rusty_crayfish', 'appalachian_brook_crayfish', 'noble_crayfish', 'florida_cave_crayfish',
       'pantanal_crab', 'eastern_musk_turtle', 'loggerhead_musk_turtle', 'toad_headed_turtle', 'european_pond_turtle', 'chinese_softshell_turtle',
       'hellbender', 'mudpuppy', 'axolotl', 'chinese_fire_bellied_newt', 'great_crested_newt']
SCENE = {}
