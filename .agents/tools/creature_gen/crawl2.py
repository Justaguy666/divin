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
# ------------------------------------------------------------------ snail (authentic helical whorls & opercula)
PH = [0, 1, 0, -1]

def rasp_elimia():
    # Elimia / Pleuroceridae: tall slender turreted shell adapted to swift spring currents.
    # Olive-brown with sculptured rasp-like axial ribs and subtle dark spiral band.
    # Slender pale foot, active cephalic tentacles with dark basal eyes.
    shell_rp = ramp('#7a6238', step=0.085)
    shell_dk = ramp('#544222', step=0.085)
    foot_rp = ramp('#c8c0aa', step=0.08)
    ap_rp = ramp('#d8cfb8', step=0.08)
    
    def frame(f, idle):
        ext = 0.8 if idle else [0.8, 1.8, 0.8, 0.0][f]
        sw = 0.5 * PH[f]
        P = []
        
        # Spire whorls from apex to body whorl (with sculpted axial ribs)
        P.append(part(ell(5.8, 6.6, 2.4, 1.7, -34), shell_dk, z=2.4, name='w4', shade='dome', tone=2))
        P.append(part(ell(8.8, 8.4, 3.2, 2.3, -32), shell_rp, z=2.6, name='w3', shade='dome', tone=3))
        P.append(part(ell(12.0, 10.4, 4.0, 2.9, -30), shell_rp, z=2.8, name='w2', shade='dome', tone=3,
                      marks=[(lambda X, Y: np.abs((X + 0.35 * Y) % 2.2 - 1.1) < 0.38, -1)]))
        P.append(part(ell(15.4, 12.2, 4.8, 3.6, -28), shell_rp, z=3.0, name='w1', shade='dome', tone=4,
                      marks=[(lambda X, Y: np.abs((X + 0.35 * Y) % 2.4 - 1.2) < 0.40, -1)]))
        # Body whorl with rasp-like ribs and thin dark spiral stripe
        P.append(part(ell(19.0, 14.0, 5.6, 4.4, -26), shell_rp, z=3.2, name='body_whorl', shade='dome', tone=4,
                      marks=[(lambda X, Y: np.abs((X + 0.35 * Y) % 2.5 - 1.25) < 0.42, -1),
                             (lambda X, Y: np.abs(Y - 14.2 - 0.2 * (X - 19.0)) < 0.45, '#3a2a16')]))
        # Aperture rim/lip
        P.append(part(ell(22.6, 14.8, 1.8, 2.8, 14), ap_rp, z=3.4, shade='flat', tone=4, outline=False, name='lip'))
        P.append(part(ell(22.0, 15.0, 1.2, 2.2, 14), ramp('#3c2a1a'), z=3.45, shade='flat', tone=2, outline=False, name='ap_dark'))
        
        # Gliding foot with peppered speckles
        foot_pts = [(5.6, 18.6), (13.6, 18.4 - 0.3 * abs(sw)), (21.2 + ext * 0.5, 18.4), (25.6 + ext, 18.8)]
        P.append(part(cap(foot_pts, [1.6, 1.8, 1.6, 1.1]), foot_rp, z=1.8, name='foot', tone=3))
        # Operculum on rear foot
        P.append(part(ell(7.8, 17.4, 1.2, 0.7, -12), ramp('#4a321e'), z=2.0, shade='flat', tone=2, name='operculum'))
        
        # Slender cephalic tentacles reaching forward
        P.append(_translucent([(24.4 + ext, 17.2), (28.8 + ext, 15.0 - sw)], 0.45, '#ded6c4', 210, 3.8, 'tent'))
        P.append(_translucent([(24.8 + ext, 17.6), (29.2 + ext, 16.8 + sw)], 0.45, '#c4bca6', 180, 0.5, 'tent2'))
        
        eyes = [(24.6 + ext, 17.2, '#1c1610')]
        return P, eyes
    return Crawler('rasp_elimia', frame, 34, 22, prefix='crawl_')

def silty_hornsnail():
    # Pleurocera / Hornsnail: solid horn-shaped conical shell, dark copper-brown with 2 distinct chocolate spiral bands.
    # Brown operculum on foot. Active gliding sole.
    shell_rp = ramp('#8c5230', step=0.085)
    shell_dk = ramp('#5e341c', step=0.085)
    foot_rp = ramp('#c4b49c', step=0.08)
    ap_rp = ramp('#d8c2aa', step=0.08)
    band_col = '#30180c'
    
    def frame(f, idle):
        ext = 0.8 if idle else [0.8, 1.8, 0.8, 0.0][f]
        sw = 0.5 * PH[f]
        P = []
        
        # Spire whorls (tapering up to y=3.8 for 18px height)
        P.append(part(ell(5.2, 4.4, 2.2, 1.6, -38), shell_dk, z=2.4, name='w4', shade='dome', tone=2))
        P.append(part(ell(7.8, 6.8, 3.0, 2.2, -36), shell_rp, z=2.6, name='w3', shade='dome', tone=3))
        P.append(part(ell(11.0, 9.6, 3.8, 2.8, -34), shell_rp, z=2.8, name='w2', shade='dome', tone=3,
                      marks=[(lambda X, Y: np.abs(Y - 9.6 - 0.22 * (X - 11.0)) < 0.45, band_col)]))
        P.append(part(ell(14.6, 12.0, 4.8, 3.6, -32), shell_rp, z=3.0, name='w1', shade='dome', tone=4,
                      marks=[(lambda X, Y: np.abs(Y - 11.4 - 0.22 * (X - 14.6)) < 0.45, band_col),
                             (lambda X, Y: np.abs(Y - 13.0 - 0.22 * (X - 14.6)) < 0.45, band_col)]))
        # Body whorl with 2 prominent spiral bands
        P.append(part(ell(18.4, 14.0, 5.8, 4.6, -30), shell_rp, z=3.2, name='body_whorl', shade='dome', tone=4,
                      marks=[(lambda X, Y: np.abs(Y - 12.8 - 0.24 * (X - 18.4)) < 0.48, band_col),
                             (lambda X, Y: np.abs(Y - 15.0 - 0.24 * (X - 18.4)) < 0.48, band_col)]))
        # Recurved aperture rim
        P.append(part(ell(22.4, 15.0, 2.0, 3.0, 15), ap_rp, z=3.4, shade='flat', tone=4, outline=False, name='lip'))
        P.append(part(ell(21.8, 15.2, 1.3, 2.3, 15), ramp('#34180c'), z=3.45, shade='flat', tone=2, outline=False, name='ap_dark'))
        
        # Foot
        foot_pts = [(5.2, 18.6), (13.2, 18.4 - 0.3 * abs(sw)), (20.8 + ext * 0.5, 18.4), (25.4 + ext, 18.8)]
        P.append(part(cap(foot_pts, [1.6, 1.9, 1.7, 1.1]), foot_rp, z=1.8, name='foot', tone=3))
        # Tear-drop operculum
        P.append(part(ell(7.6, 17.4, 1.3, 0.8, -14), ramp('#442212'), z=2.0, shade='flat', tone=2, name='operculum'))
        
        # Cephalic tentacles
        P.append(_translucent([(24.0 + ext, 17.2), (28.4 + ext, 14.8 - sw)], 0.45, '#dcd0bc', 210, 3.8, 'tent'))
        P.append(_translucent([(24.4 + ext, 17.8), (28.8 + ext, 16.8 + sw)], 0.45, '#c0b29a', 180, 0.5, 'tent2'))
        
        eyes = [(24.2 + ext, 17.2, '#180e08')]
        return P, eyes
    return Crawler('silty_hornsnail', frame, 34, 24, prefix='crawl_')

def great_pond_snail():
    # Lymnaea stagnalis: massive bulbous body whorl, sharp acute tall spire,
    # thin amber-horn translucent shell, broad triangular flat tentacles (flaps), no operculum.
    shell_rp = ramp('#966434', step=0.09)
    spire_rp = ramp('#825228', step=0.09)
    foot_rp = ramp('#b8b098', step=0.08)
    ap_rp = ramp('#503622', step=0.08)
    lip_rp = ramp('#c8b89c', step=0.08)
    
    def frame(f, idle):
        ext = 0.8 if idle else [0.8, 1.6, 0.8, 0.0][f]
        sw = 0.5 * PH[f]
        P = []
        
        # Sharp acute spire pointing back-upwards (-42 degrees)
        P.append(part(ell(5.2, 2.8, 1.8, 1.3, -45), spire_rp, z=2.4, name='w4', shade='dome', tone=2))
        P.append(part(ell(7.6, 5.2, 2.6, 2.0, -42), spire_rp, z=2.6, name='w3', shade='dome', tone=2))
        P.append(part(ell(10.6, 8.2, 3.6, 2.8, -40), spire_rp, z=2.8, name='w2', shade='dome', tone=3))
        P.append(part(ell(13.8, 11.4, 5.0, 4.0, -36), shell_rp, z=3.0, name='w1', shade='dome', tone=3))
        
        # Enormous, swollen, bulbous body whorl with subtle growth lines
        cx, cy, rx, ry = 17.6, 14.8, 7.8, 6.6
        growth = [(lambda X, Y, r=r: (np.abs(np.hypot((X - cx) / rx, (Y - cy) / ry) - r) < 0.06) & (Y < cy + 3.8), -1) for r in (0.45, 0.75)]
        P.append(part(ell(cx, cy, rx, ry, -15), shell_rp, z=3.2, name='body_whorl', shade='dome', tone=4, marks=growth, lightp=(0.60, 0.20)))
        
        # Wide ear-shaped aperture and pale recurved lip
        P.append(part(ell(23.6, 16.6, 2.4, 3.8, 18), ap_rp, z=3.4, shade='flat', tone=2, outline=False, name='ap'))
        P.append(part(ell(24.4, 16.4, 1.0, 3.2, 18), lip_rp, z=3.45, shade='flat', tone=4, outline=False, name='lip'))
        
        # Gliding foot (broad, pale grey-olive)
        foot_pts = [(4.2, 21.6), (13.0, 21.4 - 0.4 * abs(sw)), (22.2 + ext * 0.5, 21.4), (27.8 + ext, 21.8)]
        P.append(part(cap(foot_pts, [2.0, 2.2, 2.0, 1.3]), foot_rp, z=1.8, name='foot', tone=3))
        
        # Broad triangular cephalic tentacles (flaps) - Lymnaeidae hallmark!
        tent1 = [(25.4 + ext, 20.4), (29.6 + ext, 17.6 + sw), (27.2 + ext, 19.6)]
        P.append(part(tent1, ramp('#d2caba'), z=3.8, shade='flat', tone=4, outline=False, name='tent1'))
        tent2 = [(26.0 + ext, 20.8), (30.2 + ext, 19.4 - sw), (27.8 + ext, 20.6)]
        P.append(part(tent2, ramp('#bab2a0'), z=0.5, shade='flat', tone=3, outline=False, name='tent2'))
        
        eyes = [(25.8 + ext, 20.6, '#201812')]
        return P, eyes
    return Crawler('great_pond_snail', frame, 36, 28, prefix='crawl_')
# ------------------------------------------------------------------ crayfish (authentic species anatomy)
def florida_cave_crayfish():
    # Procambarus lucifugus: eyeless troglobite, ghost-white/alabaster with soft lavender-pink blush at joints,
    # ultra-long sensory antennae, slender delicate lanceolate chelae, no retinal eyes
    body = ramp('#ded8d0', step=0.075)
    clawr = ramp('#e2dcd4', step=0.075)
    clawf = [pal.mix(c, '#000000', 0.15) for c in clawr]
    ant_c = '#f0e6e0'
    leg_c = '#eee6de'
    top = [(2.0, 14.8), (4.0, 13.8), (8.0, 12.8), (13.0, 12.0), (18.0, 11.4), (23.0, 10.8), (27.0, 10.6), (30.0, 11.2), (34.0, 11.8)]
    bot = [(33.0, 13.2), (32.0, 15.6), (28.0, 16.8), (23.0, 16.8), (18.0, 16.4), (13.0, 16.0), (8.0, 15.8), (5.0, 16.2), (3.0, 17.2), (1.4, 16.6)]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 13.0) * 0.22) < 0.45) & (Y > 11.0), -1) for x0 in (5.4, 8.6, 11.8, 15.0, 18.2)]
    cerv = [(lambda X, Y: (np.abs(X - 22.8 - (Y - 13.0) * 0.3) < 0.45), -1)]
    pink_blush = [(lambda X, Y: (np.abs(X - 23.0) < 1.4) & (Y > 12.0) & (Y < 16.0), '#e6bab0')]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.35 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + cerv + pink_blush, lightp=(0.60, 0.18))]
        P.append(part([(1.0, 15.4), (3.8, 14.8), (3.6, 18.6), (0.8, 18.2)], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.4, 22.8, 20.2)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(_translucent([(x, 16.4), (x + 0.8 + 0.5 * up, 21.6 - up)], 0.38, leg_c, 210, 4, 'leg%d' % k))
            P.append(_translucent([(x + 1.2, 16.2), (x + 1.8, 21.4)], 0.38, pal.mix(leg_c, '#000000', 0.15), 160, 0.4, 'legb%d' % k))
        def claws(dx, dy, z, rp, far):
            return [
                part(cap([(31.0 + dx, 14.6 + dy), (35.0 + dx, 15.4 + dy), (38.0 + dx, 14.8 + dy)], [0.85, 0.8, 0.8]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                part(ell(41.4 + dx, 14.6 + dy, 3.8, 1.4, -4), rp, z=z + 0.05, name='palm%d' % far, lightp=(0.5, 0.2)),
                part([(44.6 + dx, 13.8 + dy), (49.4 + dx, 14.0 + dy - o), (44.8 + dx, 14.8 + dy)], rp, z=z + 0.06, shade='flat', tone=4 - far, outline=False, name='tip%d' % far),
                part([(44.6 + dx, 15.4 + dy), (48.8 + dx, 15.2 + dy + o), (44.6 + dx, 14.9 + dy)], rp, z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far)
            ]
        P += claws(1.2, -1.4, 0.6, clawf, 1) + claws(0, 0, 5, clawr, 0)
        sw = (0.6 if not idle else 0.3) * ph
        P.append(_translucent([(32.4, 11.2), (36.8, 8.2), (41.6, 6.4 + sw), (46.8, 6.2 + sw), (50.6, 7.2 + sw)], 0.42, ant_c, 210, 6, 'ant'))
        P.append(_translucent([(32.2, 11.6), (36.0, 10.2), (40.2, 9.8 - sw)], 0.42, ant_c, 170, 6, 'ant2'))
        return P, []
    return Crawler('florida_cave_crayfish', frame, 54, 24)

def appalachian_brook_crayfish():
    # Cambarus bartonii: mountain headwater stream crayfish, blunt short rostrum, massive broad crusher claws with double tubercle row,
    # bright orange-red claw tips, olive-brown mottled body
    body = ramp('#6a5e36', step=0.085)
    clawr = ramp('#726438', step=0.085)
    clawf = [pal.mix(c, '#000000', 0.22) for c in clawr]
    tip = ramp('#ba3e22', step=0.08)
    tub = '#d89c50'
    leg_c = '#7c7044'
    ant_c = '#8e8254'
    top = [(2.0, 14.8), (4.2, 13.0), (8.4, 11.8), (13.0, 11.0), (18.0, 10.4), (23.0, 9.8), (27.2, 10.0), (29.6, 11.2), (32.0, 12.6)]
    bot = [(31.2, 14.2), (30.8, 16.8), (27.4, 18.0), (22.2, 18.0), (17.0, 17.6), (12.0, 17.0), (8.0, 16.6), (5.0, 16.8), (3.0, 17.8), (1.2, 17.2)]
    rng = np.random.RandomState(47)
    mot = [(lambda X, Y, p=p: ((X - p[0]) / 1.3) ** 2 + ((Y - p[1]) / 0.9) ** 2 < 1, -1) for p in zip(rng.uniform(5, 28, 10), rng.uniform(11.2, 16.6, 10))]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 13.4) * 0.25) < 0.5) & (Y > 10.5), -1) for x0 in (5.6, 8.8, 12.0, 15.2, 18.4)]
    cerv = [(lambda X, Y: (np.abs(X - 22.2 - (Y - 13.0) * 0.35) < 0.5), -1)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.45 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + cerv + mot, lightp=(0.62, 0.16))]
        P.append(part([(1.0, 15.6), (3.8, 15.2), (3.4, 19.4), (0.6, 19.0)], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.4, 22.8, 20.4)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(part(cap([(x, 17.2), (x + 1.0 + 0.6 * up, 21.6 - up)], 0.52), ramp(leg_c), z=4, shade='flat', tone=3, name='leg%d' % k))
            P.append(part(cap([(x + 1.2, 17.0), (x + 2.0, 21.4)], 0.5), ramp(leg_c), z=0.4, shade='flat', tone=1, name='legb%d' % k))
        def claws(dx, dy, z, rp, far):
            tub_marks = [(lambda X, Y: ((X - (37.2 + dx)) ** 2 + (Y - (14.6 + dy)) ** 2 < 0.4) | ((X - (38.8 + dx)) ** 2 + (Y - (14.2 + dy)) ** 2 < 0.4), tub)] if not far else []
            return [
                part(cap([(29.4 + dx, 15.2 + dy), (33.0 + dx, 16.4 + dy), (35.4 + dx, 15.8 + dy)], [1.3, 1.2, 1.2]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                part(ell(38.6 + dx, 15.4 + dy, 4.2, 3.2, -6), rp, z=z + 0.05, name='palm%d' % far, marks=tub_marks, lightp=(0.5, 0.18)),
                part([(41.8 + dx, 13.8 + dy), (46.2 + dx, 14.4 + dy - o), (42.2 + dx, 15.6 + dy)], tip, z=z + 0.06, shade='flat', tone=4 - far, outline=False, name='tip%d' % far),
                part([(41.8 + dx, 16.8 + dy), (45.6 + dx, 16.2 + dy + o), (41.8 + dx, 15.8 + dy)], tip, z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far)
            ]
        P += claws(1.2, -1.6, 0.6, clawf, 1) + claws(0, 0, 5, clawr, 0)
        sw = (0.5 if not idle else 0.25) * ph
        P.append(_translucent([(31.6, 11.8), (35.6, 8.6), (40.8, 6.6 + sw), (46.2, 6.4 + sw), (49.8, 7.6 + sw)], 0.45, ant_c, 190, 6, 'ant'))
        P.append(_translucent([(31.4, 12.2), (35.2, 10.6), (39.4, 10.4 - sw)], 0.45, ant_c, 160, 6, 'ant2'))
        eyes = [(30.4, 12.0, '#1c160e'), (30.4, 11.0, '#e8d8a8'), (29.4, 12.0, '#624824')]
        return P, eyes
    return Crawler('appalachian_brook_crayfish', frame, 54, 24)

def rusty_crayfish():
    # Faxonius rusticus: tan-brown with pair of dark rust-red circular spots on carapace flanks, bold black bands on claws before orange tips,
    # S-curved finger gap
    body = ramp('#78664a', step=0.085)
    clawr = ramp('#806e4e', step=0.085)
    clawf = [pal.mix(c, '#000000', 0.20) for c in clawr]
    rust = '#a23c24'
    black_band = '#1e1814'
    orange_tip = ramp('#e26226', step=0.08)
    leg_c = '#8c7858'
    ant_c = '#9a8462'
    top = [(2.0, 14.6), (4.0, 13.2), (8.0, 12.2), (12.4, 11.4), (16.8, 10.8), (21.2, 10.0), (25.4, 9.6), (28.4, 10.2), (31.2, 11.2), (33.8, 12.2)]
    bot = [(31.6, 13.8), (30.8, 16.4), (27.2, 17.6), (22.2, 17.6), (17.2, 17.2), (12.2, 16.8), (8.0, 16.4), (5.0, 16.6), (3.0, 17.8), (1.2, 17.2)]
    rust_spot = [(lambda X, Y: ((X - 25.4) / 1.8) ** 2 + ((Y - 13.2) / 1.3) ** 2 < 1, rust)]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 13.0) * 0.25) < 0.5) & (Y > 10.5), -1) for x0 in (5.6, 8.6, 11.8, 15.0, 18.0)]
    cerv = [(lambda X, Y: (np.abs(X - 21.6 - (Y - 13.0) * 0.35) < 0.5), -1)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.42 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + cerv + rust_spot, lightp=(0.62, 0.16))]
        P.append(part([(1.0, 15.6), (3.6, 15.2), (3.4, 19.4), (0.6, 19.0)], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.6, 23.2, 20.8)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(_translucent([(x, 17.0), (x + 0.9 + 0.6 * up, 21.6 - up)], 0.44, leg_c, 240, 4, 'leg%d' % k))
            P.append(_translucent([(x + 1.2, 16.8), (x + 2.0, 21.4)], 0.44, pal.mix(leg_c, '#000000', 0.2), 180, 0.4, 'legb%d' % k))
        def claws(dx, dy, z, rp, far):
            claw_bands = [(lambda X, Y: (X > (42.0 + dx)) & (X < (43.4 + dx)), black_band)]
            return [
                part(cap([(30.0 + dx, 15.0 + dy), (33.6 + dx, 16.2 + dy), (36.0 + dx, 15.6 + dy)], [1.1, 1.0, 1.0]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                part(ell(39.2 + dx, 15.4 + dy, 3.8, 2.4, -6), rp, z=z + 0.05, name='palm%d' % far, marks=claw_bands, lightp=(0.5, 0.2)),
                part([(42.2 + dx, 14.2 + dy), (46.2 + dx, 14.6 + dy - o), (42.4 + dx, 15.6 + dy)], orange_tip, z=z + 0.06, shade='flat', tone=4 - far, outline=False, name='tip%d' % far),
                part([(42.2 + dx, 16.6 + dy), (45.6 + dx, 16.2 + dy + o), (42.2 + dx, 15.8 + dy)], orange_tip, z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far)
            ]
        P += claws(1.2, -1.6, 0.6, clawf, 1) + claws(0, 0, 5, clawr, 0)
        sw = (0.6 if not idle else 0.3) * ph
        P.append(_translucent([(32.4, 11.4), (36.8, 8.2), (41.8, 6.6 + sw), (46.8, 6.4 + sw), (50.2, 7.4 + sw)], 0.45, ant_c, 190, 6, 'ant'))
        P.append(_translucent([(32.2, 11.8), (36.2, 10.4), (40.2, 10.2 - sw)], 0.45, ant_c, 160, 6, 'ant2'))
        eyes = [(31.0, 11.4, '#1c140e'), (31.0, 10.4, '#f0e0b8'), (30.0, 11.4, '#7c5830')]
        return P, eyes
    return Crawler('rusty_crayfish', frame, 54, 24)

def noble_crayfish():
    # Astacus astacus: dark peat-brown, toothed rostrum with strong central carina, rough chelipeds with vivid crimson underside and hinges,
    # spinelets on lateral abdominal pleura
    body = ramp('#4c3a26', step=0.085)
    clawr = ramp('#543e28', step=0.085)
    clawf = [pal.mix(c, '#000000', 0.22) for c in clawr]
    crimson = '#c4281c'
    crimson_light = '#e23c2c'
    leg_c = '#624e38'
    ant_c = '#765e44'
    top = [(2.0, 14.8), (4.0, 13.0), (8.0, 11.8), (12.4, 11.0), (17.0, 10.2), (21.8, 9.6), (26.2, 9.4), (29.2, 10.2), (32.0, 11.4), (35.0, 12.0)]
    bot = [(32.2, 13.8), (31.4, 16.6), (27.6, 17.8), (22.4, 17.8), (17.4, 17.4), (12.4, 17.0), (8.0, 16.6), (5.0, 16.8), (3.0, 17.8), (1.2, 17.2)]
    spinelets = [(lambda X, Y, x=x: (np.abs(X - x) < 0.6) & (Y > 16.4) & (Y < 17.4), '#70563a') for x in (7.4, 11.2, 15.4)]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 13.2) * 0.25) < 0.5) & (Y > 10.4), -1) for x0 in (5.6, 8.8, 12.0, 15.2, 18.2)]
    cerv = [(lambda X, Y: (np.abs(X - 22.4 - (Y - 13.0) * 0.35) < 0.5), -1)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.44 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + cerv + spinelets, lightp=(0.60, 0.16))]
        P.append(part([(1.0, 15.6), (3.8, 15.0), (3.4, 19.4), (0.6, 19.0)], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.6, 23.2, 20.8)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(part(cap([(x, 17.0), (x + 1.0 + 0.6 * up, 21.6 - up)], 0.48), ramp(leg_c), z=4, shade='flat', tone=3, name='leg%d' % k))
            P.append(part(ell(x + 0.5, 17.2, 0.55, 0.55), ramp(crimson), z=4.1, shade='flat', tone=4, outline=False, sep=False, name='joint%d' % k))
            P.append(part(cap([(x + 1.2, 16.8), (x + 2.0, 21.4)], 0.46), ramp(leg_c), z=0.4, shade='flat', tone=1, name='legb%d' % k))
        def claws(dx, dy, z, rp, far):
            red_underside = [(lambda X, Y: (Y > (16.0 + dy)) & (X > (36.0 + dx)), crimson if far else crimson_light)]
            return [
                part(cap([(30.2 + dx, 15.2 + dy), (34.0 + dx, 16.4 + dy), (36.6 + dx, 15.8 + dy)], [1.3, 1.2, 1.2]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                part(ell(36.4 + dx, 16.2 + dy, 0.8, 0.8), ramp(crimson), z=z + 0.02, shade='flat', tone=4, outline=False, sep=False, name='hinge%d' % far),
                part(ell(40.0 + dx, 15.6 + dy, 4.4, 3.0, -6), rp, z=z + 0.05, name='palm%d' % far, marks=red_underside, lightp=(0.5, 0.18)),
                part([(43.4 + dx, 14.2 + dy), (47.6 + dx, 14.6 + dy - o), (43.6 + dx, 15.6 + dy)], ramp(crimson), z=z + 0.06, shade='flat', tone=4 - far, outline=False, name='tip%d' % far),
                part([(43.4 + dx, 16.8 + dy), (47.0 + dx, 16.4 + dy + o), (43.4 + dx, 15.8 + dy)], ramp(crimson), z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far)
            ]
        P += claws(1.2, -1.6, 0.6, clawf, 1) + claws(0, 0, 5, clawr, 0)
        sw = (0.6 if not idle else 0.3) * ph
        P.append(_translucent([(33.0, 11.6), (37.4, 8.4), (42.4, 6.6 + sw), (47.2, 6.4 + sw), (50.6, 7.4 + sw)], 0.45, ant_c, 190, 6, 'ant'))
        P.append(_translucent([(32.8, 12.0), (36.8, 10.4), (40.8, 10.2 - sw)], 0.45, ant_c, 160, 6, 'ant2'))
        eyes = [(31.6, 11.4, '#140e0a'), (31.6, 10.4, '#e8d4a0'), (30.6, 11.4, '#52381e')]
        return P, eyes
    return Crawler('noble_crayfish', frame, 54, 24)
# ------------------------------------------------------------------ crab
def pantanal_crab():
    # Dilocarcinus pagei: broad domed red-brown carapace, mottled spots, lateral teeth.
    # Powerful chelipeds folded in front with dark tips, 4 jointed walking legs per side.
    shell_rp = ramp('#9c4a24', step=0.085)
    shell_dk = ramp('#622a12', step=0.085)
    belly_rp = ramp('#c8b690', step=0.08)
    claw_rp  = ramp('#ba5626', step=0.09)
    leg_rp   = ramp('#a4522a', step=0.085)
    cx = 19.0
    
    rng = np.random.RandomState(42)
    mottles = [(lambda X, Y, sx=sx, sy=sy: (X - sx)**2 + 1.4*(Y - sy)**2 < 0.65, '#783214')
               for sx, sy in zip(rng.uniform(cx - 7.5, cx + 7.5, 7), rng.uniform(8.4, 13.0, 7))]
    
    def frame(f, idle):
        P = []
        for side in (-1, 1):
            for k in range(4):
                up = 1.2 if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip = (cx + side * (7.2 - k * 0.5), 12.0 + k * 0.7)
                knee = (cx + side * (12.2 + k * 0.7), 10.4 + k * 1.1 - up * 0.6)
                foot = (cx + side * (14.6 + k * 1.0), 20.2 - up)
                P.append(part(cap([hip, knee], 0.75), leg_rp, z=1.2 + k * 0.02, shade='flat', tone=3 + (k % 2), name=f'thigh_{side}_{k}'))
                P.append(part(cap([knee, foot], 0.55), leg_rp, z=1.2 + k * 0.02, shade='flat', tone=2 + (k % 2), name=f'shin_{side}_{k}'))
                P.append(part(ell(foot[0], foot[1], 0.45, 0.45), ramp('#4a2210'), z=1.25, shade='flat', tone=2, outline=False, name='dactyl'))
        
        P.append(part(ell(cx, 13.8, 9.6, 2.2), belly_rp, z=2.6, name='belly', tone=3, lightp=(0.5, 0.2)))
        carap_mask = lambda X, Y: (((X - cx) / 10.2) ** 2 + ((Y - 11.2) / 5.2) ** 2 < 1.0) & (Y < 14.8)
        P.append(part(carap_mask, shell_rp, z=3.0, name='carapace', shade='dome', tone=4, marks=mottles, lightp=(0.50, 0.16)))
        
        for side in (-1, 1):
            P.append(part(cap([(cx + side * 2.8, 6.8), (cx + side * 3.4, 3.4)], 0.7), shell_rp, z=3.1, shade='flat', tone=3, name=f'stalk_{side}'))
            
            arm = [(cx + side * 5.6, 13.6), (cx + side * 7.2, 15.6)]
            P.append(part(cap(arm, 1.4), claw_rp, z=3.8, name=f'arm_{side}', tone=4))
            
            claw_cx = cx + side * 4.6
            claw_cy = 16.6
            P.append(part(ell(claw_cx, claw_cy, 4.0, 2.6, -side * 14), claw_rp, z=4.0, name=f'palm_{side}', tone=4, shade='dome'))
            
            pinch_o = 0.5 * PH[f] if not idle else 0.0
            P.append(part(cap([(claw_cx - side * 2.2, claw_cy - 0.4), (claw_cx - side * 4.0, claw_cy - 0.2 - pinch_o)], 0.55), ramp('#341408'), z=4.2, shade='flat', tone=2, outline=False, name='finger1'))
            P.append(part(cap([(claw_cx - side * 2.0, claw_cy + 0.8), (claw_cx - side * 3.8, claw_cy + 1.2 + pinch_o)], 0.55), ramp('#341408'), z=4.2, shade='flat', tone=2, outline=False, name='finger2'))
        
        eyes = [
            (cx - 3.4, 2.8, '#1c100a'), (cx - 3.4, 2.2, '#f5ecd8'),
            (cx + 3.4, 2.8, '#1c100a'), (cx + 3.4, 2.2, '#f5ecd8')
        ]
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
    hm = [(lambda X, Y: np.abs(Y - 12.9) < 0.65, '#e4d882'), (lambda X, Y: (np.abs(Y - 14.9) < 0.65) & (X > 32.0), '#d8cc78')]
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
    # oversized pinkish-grey head with dark spots, small yellowish plastron, short tail, dual chin barbels
    from sp4 import _turtle
    top = [(9.0, 15.0)] + [(x, 15.0 - 8.2 * math.sqrt(max(0, 1 - ((x - 20.0) / 11.0) ** 2)) - (0.8 if abs(x - 19.5) < 2.5 else 0)) for x in np.linspace(9.2, 30.8, 23)] + [(31.0, 15.0)]
    seams = [(lambda X, Y, x0=x0, k=k: (np.abs(X - x0 - (Y - 10) * k) < 0.45) & (Y > 8.4), -1) for x0, k in ((15.0, -0.3), (20.0, 0.0), (25.0, 0.3))] + [(lambda X, Y: np.abs(Y - 13.4) < 0.45, -1)]
    streak = [(lambda X, Y, x0=x0: (np.abs((X - x0) - (Y - 10.5) * 0.5) < 0.45) & (Y > 8.6) & (Y < 13), -2) for x0 in (12.6, 17.4, 22.6, 27.4)]
    hm = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.45, '#4e3428') for p in ((33.6, 12.4), (35.2, 14.2), (36.6, 12.8), (34.4, 15.0))]
    legs = [((28.0, 15.4), (29.8, 18.4), (30.6, 21.6), True), ((12.6, 15.4), (11.6, 18.4), (11.2, 21.6), True),
            ((26.4, 15.2), (27.6, 18.2), (28.2, 21.6), False), ((14.4, 15.2), (13.8, 18.2), (13.6, 21.6), False)]
    def extra(f, idle):
        dy = 2.6
        return [line([(36.4, 16.6 + dy), (36.6, 17.8 + dy)], '#8a7468', z=2.8), line([(35.4, 16.6 + dy), (35.5, 17.6 + dy)], '#8a7468', z=2.8)]
    mk = _turtle('loggerhead_musk_turtle', 44, 26, top, ramp('#8e5a30'), ramp('#cbb27a'), ramp('#a08c80'), (35.4, 13.4, 4.37, 3.22), [(30.0, 14.6), (33.0, 14.0)],
                 legs, [(9.4, 15.4), (6.6, 16.8)], seams, streak, hm, (1.6, -0.8), extra)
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
