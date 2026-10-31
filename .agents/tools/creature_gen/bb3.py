"""Billabong batch 3 - bottom crawlers: ray, file snake, prawns, crayfish, triops, snail and turtles.
v5 Cel-Shading Redesign: Unique biological silhouettes, high contrast on tea-and-teal water/ochre clay substrate,
zero dithering, and authentic biological anatomy.
"""
import math, numpy as np
from parts import Crawler, part, line, ell, cap
from sp4 import _turtle
import pal; pal.use('bb')
from pal import ramp

ALL = ['freshwater_whipray', 'arafura_file_snake', 'cherabin', 'glass_shrimp', 'redclaw_crayfish', 'tadpole_shrimp', 'notopala_river_snail',
       'northern_snake_necked_turtle', 'northern_snapping_turtle', 'pig_nosed_turtle', 'mary_river_turtle']

EYE = '#0c0e0c'
HI = '#fff0c4'
PH = [0, 1, 0, -1]

def _crayfish(name, body_c, joint_c, claw_c, tip_c, marks_fn, claw_w=1.0, rostrum=3.6, claw_marks=()):
    R = lambda c: list(c) if isinstance(c, (list, tuple)) else pal.ramp(c)
    body = R(body_c); joint = R(joint_c); clawr = R(claw_c)
    claw_dk = pal.ramp(pal.mix(claw_c, '#000000', .2)); dark = pal.mix(body_c, '#000000', 0.35)
    shape = [(1.2, 15.2), (2.0, 14.6), (5.0, 15.0), (8.0, 14.6), (12.0, 14.0), (16.0, 13.6), (19.0, 13.2), (22.0, 12.6), (26.0, 12.6), (29.0, 13.4),
             (31.0, 14.6), (31.0 + rostrum, 15.6), (31.0, 17.2), (28.0, 19.2), (22.0, 19.6), (16.0, 19.2), (11.0, 18.8), (7.0, 18.6), (4.0, 18.8), (1.6, 19.6), (0.4, 17.4)]
    seg = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 16) * 0.2) < 0.5), -1) for x0 in (4.6, 7.4, 10.0, 12.6, 15.2, 17.8)]
    groove = [(lambda X, Y: (np.abs(X - 22.6 - (Y - 16) * 0.3) < 0.5) & (Y < 17.4), -1)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.4 * ph
        P = [part(shape, body, z=3, name='body', marks=seg + groove + marks_fn(), lightc=(0.3, 0.4, 1.5, 1.3))]
        for k, x in enumerate((27.4, 25.2, 23.0, 20.8)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(line([(x, 18.6), (x + 1.2, 20.2 - up), (x + 0.8 + 0.6 * up, 21.6 - up)], joint[1], z=4))
            P.append(line([(x + 0.8, 18.4), (x + 2.0, 20.0), (x + 1.4, 21.6)], dark, z=0.4))
        for k, x in enumerate((8.6, 11.6, 14.6)):
            P.append(line([(x, 18.4), (x - 0.4 + 0.3 * ph * (1 if k % 2 else -1), 19.8)], dark, z=4))
        def arm(dx, dy, z, rp, tn):
            pts = [(28.0 + dx, 17.0 + dy), (33.0 + dx, 19.4 + dy), (39.0 + dx, 19.0 + dy), (42.0 + dx, 18.6 + dy)]
            return [part(cap(pts, 0.65), rp, z=z, shade='flat', tone=tn, outline=False, name='arm%d' % z),
                    part(ell(44.0 + dx, 18.4 + dy, 2.6 * claw_w, 1.1 * claw_w, -6), rp, z=z + 0.05, marks=list(claw_marks), name='claw%d' % z),
                    part(cap([(46.2 + dx, 18.0 + dy), (48.4 + dx, 17.6 + dy - o)], 0.5 * claw_w), rp, z=z + 0.06, shade='flat', tone=tn, outline=False, name='claw%d' % z),
                    part(cap([(46.2 + dx, 18.8 + dy), (48.0 + dx, 19.0 + dy + o)], 0.5 * claw_w), rp, z=z + 0.06, shade='flat', tone=tn - 1, outline=False, name='claw%d' % z)]
        P += arm(-1.0, -1.0, 0.6, claw_dk, 2) + arm(0, 0, 5, clawr, 3)
        P.append(line([(30.6, 14.0), (34.0, 11.4), (39.0, 10.4 + 0.5 * ph), (44.0, 10.0 + 0.5 * ph), (48.0, 11.0 + 0.5 * ph)], dark, z=6))
        P.append(line([(30.6, 14.6), (34.4, 13.8), (37.0, 13.8 - 0.4 * ph)], dark, z=6))
        return P, [(30.0, 14.6, '#0c0e0c'), (30.0, 13.6, '#fff0c4')]
    return Crawler(name, frame, 56, 26)

def _dome(x0, x1, h, base=15.0, flat=1.0):
    c = (x0 + x1) / 2; r = (x1 - x0) / 2
    return [(x0, base)] + [(x, base - h * max(0, 1 - ((x - c) / r) ** 2) ** (0.5 * flat)) for x in np.linspace(x0 + 0.2, x1 - 0.2, 23)] + [(x1, base)]

def _legs4(xf, xr, base=15.4):
    return [((xf, base), (xf + 1.8, 18.4), (xf + 2.6, 21.6), True), ((xr, base), (xr - 1.0, 18.4), (xr - 1.4, 21.6), True),
            ((xf - 1.4, base - 0.2), (xf - 0.4, 18.2), (xf + 0.2, 21.6), False), ((xr + 1.4, base - 0.2), (xr + 0.8, 18.2), (xr + 0.6, 21.6), False)]

class _Glass(Crawler):
    def sheet(s, safety=1):
        sh, W, H, tags = Crawler.sheet(s, safety); a = sh[..., 3] > 0
        rgb = sh[..., :3].astype(float) / 255; L = rgb @ np.array([.3, .59, .11])
        eye = a & (L < 0.08)
        sh[a & ~eye, 3] = np.where(L[a & ~eye] < 0.45, 190, 130).astype(np.uint8)
        return sh, W, H, tags

def freshwater_whipray():
    # 1. Freshwater Whipray (Urogymnus dalyensis): huge flat sand-ochre disc, faint mottling, bright cream rim on belly edge, raised eyes & spiracles, long thin whip tail trailing far behind
    top = ramp('#968462'); tailc = ramp('#6e5c46'); cx, cy, rx = 46.0, 17.6, 18.0
    rng = np.random.RandomState(21)
    mot = [(lambda X, Y, p=p: ((X - p[0]) / 2.2) ** 2 + ((Y - p[1]) / 0.9) ** 2 < 1, '#665438') for p in zip(rng.uniform(32, 60, 7), rng.uniform(12.6, 16.6, 7))]
    def frame(f, idle):
        ph = PH[f] * (0.5 if idle else 1.0); xs = np.linspace(cx - rx, cx + rx, 56); q = (xs - cx) / rx; s = np.sqrt(np.clip(1 - q * q, 0, 1)); s[0] = s[-1] = 0.0
        rip = 0.7 * ph * np.sin(2 * np.pi * (xs - cx) / 20.0) * (0.3 + 0.7 * np.abs(q))
        sf = np.sqrt(np.clip(1 - ((xs - cx - 4.0) / (rx + 4.0 * np.sign(xs - cx - 4.0) * -1 + 0.0)) ** 2, 0, 1)) * (s > 0)
        up = [(x, cy - 1.0 - 5.6 * si - 0.3 * r) for x, si, r in zip(xs, sf ** 1.4, rip)]; lo = [(x, cy + 0.8 + 1.8 * si + 0.6 * r) for x, si, r in zip(xs[::-1], s[::-1], rip[::-1])]
        rim = [(lambda X, Y: Y > cy + 0.9 + 0.0 * X, '#e8e0cc')]
        P = [part(up + lo, top, z=3, name='disc', marks=mot + rim, lightc=(0.25, 0.35, 1.3, 1.2))]
        sw = 0.8 * ph
        P.append(part(cap([(cx - rx + 1.0, cy + 0.4), (20.0, cy + 0.8), (10.0, cy + 1.2 + sw * 0.5), (1.4, cy + 1.0 + sw)], [1.3, 0.8, 0.55, 0.45]), tailc, z=2, shade='flat', tone=2, outline=False, name='tail'))
        P.append(part(ell(cx + 10.6, cy - 3.0, 1.4, 0.9), top, z=3.4, shade='flat', tone=4, outline=False, name='bump'))
        return P, [(cx + 11.0, cy - 3.2, EYE), (cx + 11.0, cy - 4.2, '#fff4d0'), (cx + 8.4, cy - 3.0, '#3e3224')]
    return Crawler('freshwater_whipray', frame, 70, 26)

def arafura_file_snake():
    # 2. Arafura File Snake (Acrochordus arafurae): baggy-skinned aquatic snake, warm olive-sand with dark chocolate reticulated network, small flat head, golden eye
    body = ramp('#8a7a58')
    net = [(lambda X, Y: np.sin(1.1 * X + 1.6 * np.sin(0.7 * Y + 0.3 * X)) > 0.60, '#34281a'), (lambda X, Y: (np.round(X) + 2 * np.round(Y)) % 5 == 0, '#4e3e2c')]
    def frame(f, idle):
        ph = PH[f] * (0.4 if idle else 1.0); xs = np.linspace(2.0, 62.0, 41)
        ys = [12.0 - (1.8 * math.sin(2 * math.pi * (x - 6.0 * ph * 0.3) / 26.0) + 0.6) * (0.35 + 0.65 * x / 62.0) for x in xs]
        r = [0.6 + 2.4 * math.sin(math.pi * min(1.0, (x - 2.0) / 50.0)) ** 0.5 if x < 52 else 3.0 - 0.09 * (x - 52) for x in xs]
        sh = 14.4 - max(y + rr for y, rr in zip(ys, r)); ys = [y + sh for y in ys]
        P = [part(cap(list(zip(xs, ys)), r), body, z=3, name='body', marks=net, lightc=(0.3, 0.4, 1.5, 1.3))]
        hy = ys[-1] - 0.4
        P.append(part(ell(65.0, hy - 0.2, 3.8, 2.2, -6), body, z=3.2, name='head', marks=[(lambda X, Y: Y > hy + 1.0, 1)]))
        return P, [(66.8, hy - 1.4, EYE), (66.8, hy - 2.2, '#f2d890')]
    return Crawler('arafura_file_snake', frame, 74, 18)

def cherabin():
    # 3. Cherabin (Macrobrachium spinipes): arched Caridea body with hump at somite 3,
    # enormous elongated sapphire-blue chelipeds with spiny joints, long toothed rostrum.
    body_rp  = ramp('#7e9276', step=0.085)
    glass_rp = ramp('#9cb094', step=0.08)
    blue_rp  = ramp('#2462b8', step=0.09, sig=True)
    blue_dk  = ramp('#143e80', step=0.085)
    
    def frame(f, idle):
        ph = PH[f]
        sw = (0.3 if idle else 0.7) * ph
        P = []
        
        fan_pts = [(7.2, 15.6), (2.8, 13.6 - sw * 0.5), (1.4, 16.0), (3.0, 17.8 + sw * 0.5), (7.0, 17.2)]
        P.append(part(fan_pts, glass_rp, z=2.8, name='tail_fan', tone=3, shade='flat'))
        
        P.append(part(ell(9.2, 15.8, 3.2, 2.2, -10), body_rp, z=2.9, name='somite6', tone=3))
        P.append(part(ell(13.6, 14.6, 3.6, 2.6, -14), body_rp, z=3.0, name='somite5', tone=3))
        P.append(part(ell(18.4, 13.0, 4.0, 3.2, -18), body_rp, z=3.1, name='somite4', tone=4))
        P.append(part(ell(23.6, 11.4, 4.4, 3.8, -12), body_rp, z=3.2, name='somite3_hump', tone=4, shade='dome', lightp=(0.55, 0.18)))
        P.append(part(ell(28.8, 12.0, 4.6, 4.0, -6), body_rp, z=3.3, name='somite2', tone=4))
        P.append(part(ell(34.2, 12.8, 4.8, 4.2, 0), body_rp, z=3.4, name='somite1', tone=4))
        
        carap_pts = [
            (35.0, 10.2), (40.0, 10.0), (45.4, 10.4), (49.0, 11.8),
            (48.6, 15.2), (44.0, 16.4), (37.0, 16.2), (34.0, 15.0)
        ]
        P.append(part(carap_pts, body_rp, z=3.5, name='carapace', shade='dome', tone=4, lightp=(0.58, 0.20)))
        
        rostrum_pts = [(45.0, 10.6), (51.0, 9.2), (56.4, 8.0), (51.2, 10.4), (46.0, 11.8)]
        P.append(part(rostrum_pts, ramp('#687e60'), z=3.6, shade='flat', tone=3, name='rostrum'))
        
        for k in range(3):
            lx = 38.0 - k * 3.4
            up = 1.0 if (not idle and (k + f) % 2 == 1) else 0.0
            knee = (lx - 1.2, 17.6 + up * 0.4)
            foot = (lx - 2.4, 20.2 - up)
            P.append(part(cap([(lx, 15.6), knee], 0.5), glass_rp, z=2.2 + k * 0.05, shade='flat', tone=3, name=f'leg_{k}'))
            P.append(part(cap([knee, foot], 0.52), glass_rp, z=2.2 + k * 0.05, shade='flat', tone=4, name=f'leg_shin_{k}'))
        
        c_merus = [(45.0, 15.0), (52.0, 16.2), (56.8, 17.0)]
        P.append(part(cap(c_merus, 1.2), blue_rp, z=4.0, name='cheliped_merus', tone=4))
        c_carpus = [(56.8, 17.0), (61.4, 17.6)]
        P.append(part(cap(c_carpus, 1.0), blue_dk, z=4.1, name='cheliped_carpus', tone=3))
        P.append(part(cap([(61.4, 17.6), (62.8, 17.2)], 0.5), blue_rp, z=4.2, shade='flat', tone=4, name='dactyl'))
        P.append(part(cap([(61.4, 17.6), (62.8, 18.2)], 0.5), blue_rp, z=4.2, shade='flat', tone=3, name='propodus_finger'))
        
        c2_merus = [(44.0, 14.2), (50.0, 15.0), (54.4, 15.6)]
        P.append(part(cap(c2_merus, 1.0), blue_dk, z=1.5, name='cheliped2_merus', tone=3))
        P.append(part(cap([(54.4, 15.6), (58.4, 16.0)], 0.8), blue_dk, z=1.5, name='cheliped2_carpus', tone=2))
        
        P.append(part(cap([(47.0, 11.2), (53.0, 7.2 - sw), (61.0, 3.2 - sw)], 0.45), glass_rp, z=4.4, shade='flat', tone=4, name='antenna1', alpha=210))
        P.append(part(cap([(47.2, 12.0), (56.0, 11.4 + sw), (62.2, 12.2 + sw)], 0.45), glass_rp, z=1.2, shade='flat', tone=3, name='antenna2', alpha=190))
        
        eyes = [(46.4, 11.2, '#101410'), (46.4, 10.6, '#dcf4d0')]
        return P, eyes
    return Crawler('cherabin', frame, 66, 24)

def glass_shrimp():
    # 4. Glass Shrimp (Paratya australiensis): delicate see-through shrimp, warm amber gut line,
    # arched caridean abdomen, jet-black eye, sweeping antennae.
    glass_rp = ramp('#d0dec8', step=0.075)
    amber_gut= '#b86028'
    
    def frame(f, idle):
        ph = PH[f]
        sw = (0.25 if idle else 0.6) * ph
        P = []
        
        fan_pts = [(4.6, 7.2), (2.0, 6.0 - sw * 0.4), (1.6, 7.4), (2.2, 8.6 + sw * 0.4), (4.4, 8.2)]
        P.append(part(cap(fan_pts, 0.4), glass_rp, z=2.8, name='fan', tone=3, alpha=160))
        
        P.append(part(ell(5.8, 7.4, 1.8, 1.3, -10), glass_rp, z=3.0, name='s6', tone=3, alpha=160))
        P.append(part(ell(8.4, 6.4, 2.0, 1.5, -16), glass_rp, z=3.1, name='s5', tone=3, alpha=170))
        P.append(part(ell(11.4, 4.6, 2.4, 1.8, -12), glass_rp, z=3.2, name='s3_hump', tone=4, alpha=180))
        P.append(part(ell(14.8, 5.0, 2.4, 1.8, -4), glass_rp, z=3.3, name='s2', tone=4, alpha=180))
        
        gut_pts = [(5.8, 7.2), (8.8, 6.2), (11.6, 4.8), (14.8, 5.2), (17.4, 5.8)]
        P.append(part(cap(gut_pts, 0.45), [amber_gut]*6, z=3.25, shade='flat', tone=3, outline=False, sep=False, name='gut', alpha=210))
        
        carap_pts = [(16.0, 4.4), (20.0, 4.4), (22.8, 5.4), (22.2, 7.4), (18.6, 7.6), (16.0, 7.2)]
        P.append(part(carap_pts, glass_rp, z=3.4, name='carapace', tone=4, alpha=180))
        P.append(part(cap([(21.6, 4.8), (25.0, 4.2)], 0.4), glass_rp, z=3.5, shade='flat', tone=4, name='rostrum', alpha=200))
        
        for k in range(3):
            lx = 18.0 - k * 2.2
            up = 0.8 if (not idle and (k + f) % 2 == 1) else 0.0
            P.append(part(cap([(lx, 7.2), (lx - 0.8, 9.8 - up)], 0.5), glass_rp, z=2.2, shade='flat', tone=3, name=f'leg_{k}', alpha=190))
        
        P.append(part(cap([(22.2, 4.8), (25.0, 2.4 - sw), (27.4, 1.6 - sw)], 0.35), glass_rp, z=3.8, shade='flat', tone=4, name='ant1', alpha=210))
        P.append(part(cap([(22.2, 5.6), (27.2, 6.2 + sw)], 0.35), glass_rp, z=1.2, shade='flat', tone=3, name='ant2', alpha=180))
        
        eyes = [(21.4, 4.8, '#101410'), (21.4, 4.4, '#eaf8e0')]
        return P, eyes
    return Crawler('glass_shrimp', frame, 32, 14)

def redclaw_crayfish():
    # 5. Redclaw Crayfish (Cherax quadricarinatus): smooth deep teal-blue body, 4 head carinae,
    # brilliant scarlet-red patch on outer claw margin, sleek low antenna sweep (52x14)
    body = ramp('#2a525a', step=0.085)
    clawr = ramp('#326068', step=0.085)
    clawf = [pal.mix(c, '#000000', 0.22) for c in clawr]
    red_patch = '#dc2824'
    red_light = '#f44c44'
    teal_light = '#5898a4'
    leg_c = '#386a74'
    ant_c = '#4a7e88'
    top = [(2.0, 15.0), (4.0, 14.0), (8.0, 13.2), (13.0, 12.6), (18.0, 12.0), (23.0, 11.6), (27.0, 11.6), (30.0, 12.4), (33.0, 13.4)]
    bot = [(31.4, 14.8), (30.6, 17.2), (27.0, 18.2), (22.0, 18.2), (17.0, 17.8), (12.0, 17.4), (8.0, 17.2), (5.0, 17.4), (3.0, 18.2), (1.2, 17.6)]
    carinae = [(lambda X, Y, y0=y0: (X > 24.0) & (X < 31.6) & (np.abs(Y - y0) < 0.45), teal_light) for y0 in (12.4, 13.2)]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 14.0) * 0.22) < 0.5) & (Y > 12.0), -1) for x0 in (5.4, 8.6, 11.8, 15.0, 18.2)]
    cerv = [(lambda X, Y: (np.abs(X - 22.4 - (Y - 14.0) * 0.3) < 0.5), -1)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.40 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + cerv + carinae, lightp=(0.62, 0.18))]
        P.append(part([(1.0, 15.6), (3.8, 15.2), (3.6, 19.2), (0.8, 18.8)], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.6, 23.2, 20.8)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(part(cap([(x, 17.4), (x + 0.8 + 0.5 * up, 21.6 - up)], 0.42), ramp(leg_c), z=4, shade='flat', tone=3, name='leg%d' % k))
            P.append(part(cap([(x + 1.2, 17.2), (x + 1.8, 21.4)], 0.42), ramp(leg_c), z=0.4, shade='flat', tone=1, name='legb%d' % k))
        def claws(dx, dy, z, rp, far):
            patch = [(lambda X, Y: (X > (39.0 + dx)) & (X < (43.2 + dx)) & (Y < (14.6 + dy)), red_patch if far else red_light)]
            return [
                part(cap([(29.4 + dx, 15.4 + dy), (33.0 + dx, 16.6 + dy), (35.6 + dx, 16.0 + dy)], [1.1, 1.0, 1.0]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                part(ell(39.4 + dx, 15.4 + dy, 4.0, 2.4, -4), rp, z=z + 0.05, name='palm%d' % far, marks=patch, lightp=(0.5, 0.2)),
                part([(42.8 + dx, 14.2 + dy), (47.0 + dx, 14.6 + dy - o), (43.0 + dx, 15.4 + dy)], rp, z=z + 0.06, shade='flat', tone=4 - far, outline=False, name='tip%d' % far),
                part([(42.8 + dx, 16.4 + dy), (46.4 + dx, 16.0 + dy + o), (42.8 + dx, 15.6 + dy)], rp, z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far)
            ]
        P += claws(1.2, -1.4, 0.6, clawf, 1) + claws(0, 0, 5, clawr, 0)
        sw = (0.5 if not idle else 0.25) * ph
        P.append(part(cap([(31.6, 12.8), (35.6, 10.6), (40.6, 9.6 + sw), (45.8, 9.6 + sw), (49.6, 10.4 + sw)], 0.44), ramp(ant_c), z=6, shade='flat', tone=3, name='ant'))
        P.append(part(cap([(31.4, 13.2), (35.0, 12.0), (39.0, 11.8 - sw)], 0.44), ramp(ant_c), z=6, shade='flat', tone=2, name='ant2'))
        eyes = [(30.4, 12.6, '#0e1c20'), (30.4, 11.6, '#d8eef4'), (29.4, 12.6, '#286874')]
        return P, eyes
    return Crawler('redclaw_crayfish', frame, 54, 24)

def tadpole_shrimp():
    # 6. Tadpole Shrimp (Triops australiensis): horseshoe shield with median carina,
    # segmented abdomen, twin long caudal cercopods (furca), beating phyllopods.
    shield_rp = ramp('#988246', step=0.085)
    abd_rp    = ramp('#aa9658', step=0.08)
    cx = 21.0
    
    def frame(f, idle):
        ph = PH[f]
        sw = (0.25 if idle else 0.6) * ph
        P = []
        
        sh_mask = lambda X, Y: (((X - cx) / 9.2) ** 2 + ((Y - 4.4) / 3.0) ** 2 < 1.0) & (Y < 6.8)
        keel = [(lambda X, Y: (np.abs(Y - 4.4) < 0.4) & (X > cx - 6.0) & (X < cx + 4.0), -1)]
        P.append(part(sh_mask, shield_rp, z=3.0, name='shield', shade='dome', tone=4, marks=keel, lightp=(0.55, 0.20)))
        
        P.append(part(cap([(cx - 7.0, 4.4), (cx - 10.4, 4.4), (cx - 13.4, 4.4)], [1.5, 1.1, 0.7]), abd_rp, z=2.6, name='abdomen',
                      marks=[(lambda X, Y: np.abs((X % 1.4) - 0.7) < 0.25, -1)]))
        
        P.append(part(cap([(cx - 13.4, 4.4), (cx - 20.0, 3.6 - sw * 0.5)], 0.35), abd_rp, z=2.5, shade='flat', tone=3, name='furca1', alpha=220))
        P.append(part(cap([(cx - 13.4, 4.4), (cx - 20.0, 5.2 + sw * 0.5)], 0.35), abd_rp, z=2.5, shade='flat', tone=2, name='furca2', alpha=200))
        
        for k in range(4):
            lx = cx - 4.0 + k * 2.4
            P.append(part(cap([(lx, 5.6), (lx - 0.8, 6.8)], 0.35), abd_rp, z=2.0, shade='flat', tone=4, name=f'phyllopod_{k}', alpha=180))
        
        eyes = [
            (cx + 4.0, 3.8, '#141008'), (cx + 4.0, 3.4, '#f0e6b8'),
            (cx + 4.0, 5.0, '#141008'), (cx + 4.0, 4.6, '#f0e6b8')
        ]
        return P, eyes
    return Crawler('tadpole_shrimp', frame, 34, 12)

def notopala_river_snail():
    # 7. Notopala River Snail (Notopala sublineata): solid globular-turbinate shell with deep sutures,
    # olive-gold with 3 bold dark mahogany bands, round aperture with concentric operculum, grey foot with yellow-gold dust flecks.
    shell_rp = ramp('#847c46', step=0.085)
    shell_dk = ramp('#5e562c', step=0.085)
    foot_rp = ramp('#8c8470', step=0.08)
    ap_rp = ramp('#3a2414', step=0.08)
    band_col = '#30180a'
    gold_dust = '#d8c870'
    
    def frame(f, idle):
        ext = 0.8 if idle else [0.8, 1.6, 0.8, 0.0][f]
        sw = 0.5 * PH[f]
        P = []
        
        # Globular turbinate shell: 3 rounded whorls reaching up to y=4.4 for 16px height
        # Apex whorl
        P.append(part(ell(7.6, 6.0, 2.2, 1.8, -25), shell_dk, z=2.6, name='w2', shade='dome', tone=2))
        # Penultimate whorl with upper band
        P.append(part(ell(10.0, 8.4, 3.4, 2.8, -20), shell_rp, z=2.8, name='w1', shade='dome', tone=3,
                      marks=[(lambda X, Y: np.abs(Y - 8.2 - 0.20 * (X - 10.0)) < 0.45, band_col)]))
        # Solid globular body whorl with 3 bold dark mahogany bands
        bands = [
            (lambda X, Y: np.abs(Y - 10.2 - 0.22 * (X - 13.4)) < 0.46, band_col),
            (lambda X, Y: np.abs(Y - 12.2 - 0.22 * (X - 13.4)) < 0.46, band_col),
            (lambda X, Y: np.abs(Y - 14.2 - 0.22 * (X - 13.4)) < 0.46, band_col)
        ]
        P.append(part(ell(13.4, 11.8, 5.4, 4.6, -12), shell_rp, z=3.0, name='body_whorl', shade='dome', tone=4,
                      marks=bands, lightp=(0.58, 0.22)))
        
        # Round aperture with dark interior and lighter rim
        P.append(part(ell(17.2, 13.2, 1.8, 2.6, 10), ap_rp, z=3.3, shade='flat', tone=3, outline=False, name='ap'))
        P.append(part(ell(17.8, 13.0, 0.8, 2.2, 10), ramp('#9c9060'), z=3.35, shade='flat', tone=4, outline=False, name='lip'))
        
        # Gliding foot with gold-dust speckles
        rng = np.random.RandomState(37)
        specks = [(lambda X, Y, sx=sx, sy=sy: (X - sx)**2 + (Y - sy)**2 < 0.35, gold_dust)
                  for sx, sy in zip(rng.uniform(5.0, 18.0, 5), rng.uniform(16.0, 17.6, 5))]
        foot_pts = [(4.8, 16.8), (11.4, 16.6 - 0.25 * abs(sw)), (16.8 + ext * 0.5, 16.6), (20.6 + ext, 17.0)]
        P.append(part(cap(foot_pts, [1.5, 1.7, 1.5, 1.0]), foot_rp, z=1.8, name='foot', tone=3, marks=specks))
        
        # Concentric horny operculum on posterior foot
        P.append(part(ell(6.8, 15.6, 1.2, 0.7, -10), ramp('#442614'), z=2.0, shade='flat', tone=2, name='operculum'))
        
        # Tapered tentacles
        P.append(part(cap([(19.6 + ext, 15.8), (22.8 + ext, 13.8 - sw)], 0.42), ['#a09880']*6, z=3.8, shade='flat', tone=3, outline=False, sep=False, name='tent', alpha=210))
        P.append(part(cap([(20.0 + ext, 16.2), (23.4 + ext, 15.4 + sw)], 0.42), ['#88806c']*6, z=0.5, shade='flat', tone=3, outline=False, sep=False, name='tent2', alpha=180))
        
        eyes = [(19.8 + ext, 15.8, '#14100c')]
        return P, eyes
    return Crawler('notopala_river_snail', frame, 28, 22, prefix='crawl_')

def northern_snake_necked_turtle():
    # 8. Northern Snake-necked Turtle (Chelodina rugosa): broad flat dark brown carapace with concentric growth rings, pale margin, VERY LONG wrinkled snake-like neck with pale underside
    sc = ((11.6, 12.0), (16.9, 10.9), (22.5, 10.9), (28.0, 12.0))
    seams = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 12) * 0.12) < 0.5) & (Y > 9.6), '#2c1e10') for x0 in (14.2, 19.7, 25.3)] + [(lambda X, Y: np.abs(Y - 13.6) < 0.5, '#2c1e10')]
    rings = [(lambda X, Y, c=c: np.abs(np.sqrt(((X - c[0]) / 2.3) ** 2 + ((Y - c[1]) / 1.3) ** 2) - 0.72) < 0.25, '#9e845c') for c in sc]
    rim = [(lambda X, Y: (Y > 13.9) & (np.abs((X % 2.6) - 1.3) < 0.4), '#cca874')]
    nx = np.array([30.4, 35.4, 40.4, 45.0]); ny = np.array([14.2, 12.6, 11.8, 11.8]); yc = lambda X: np.interp(X, nx, ny)
    nm = [(lambda X, Y: Y > yc(X) + 0.6, '#d8d0b2'), (lambda X, Y: Y < yc(X) - 0.8, '#3a3424')]
    hm = [(lambda X, Y: Y >= 12.5, '#e4dcb8'), (lambda X, Y: Y <= 10.5, '#3a3424')]
    mk = _turtle('northern_snake_necked_turtle', 60, 24, _dome(8.0, 32.0, 6.0), '#6e583c', '#dcd09e', '#6e6c54', (48.8, 11.6, 4.2, 2.4, -4),
                 [(x, y) for x, y in zip(nx, ny)], _legs4(27.6, 12.6), [(8.4, 15.2), (5.6, 16.2)], seams, rings + rim, hm, (1.8, -0.8),
                 neck_r=[2.5, 2.3, 2.1, 2.0], neck_marks=nm)
    return mk([(8.0, 14.8), (32.0, 14.8), (31.0, 16.4), (9.0, 16.4)])

def northern_snapping_turtle():
    # 9. Northern Snapping Turtle (Elseya dentata): big olive-brown turtle, SERRATED rear carapace margin with prominent triangular saw spikes, heavy head with hooked jaw and bright cream-yellow lower jaw/throat
    top_raw = _dome(8.0, 33.0, 7.4)
    # Distinct, sharp triangular saw teeth on the rear margin
    teeth_pts = [
        (8.0, 15.0),
        (6.6, 14.2), (8.2, 13.2),  # Spike 1
        (7.4, 12.0), (9.2, 11.2),  # Spike 2
        (8.8, 10.2), (11.0, 9.6),  # Spike 3
        (11.0, 8.8), (13.0, 8.6),  # Spike 4
    ]
    rest = [pt for pt in top_raw if pt[0] > 13.0]
    top = teeth_pts + rest
    seams = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 10) * 0.12) < 0.5) & (Y > 8.6), '#2c1e10') for x0 in (14.6, 20.4, 26.2)] + [(lambda X, Y: np.abs(Y - 13.4) < 0.5, '#2c1e10')]
    hm = [(lambda X, Y: (Y > 13.8) & (X > 35.6), '#ebd892'), (lambda X, Y: (np.abs(Y - 13.6) < 0.5) & (X > 37.6), '#3a3224')]
    mk = _turtle('northern_snapping_turtle', 48, 26, top, '#6e5a3c', '#dcd09e', '#7c7860', (37.2, 13.0, 4.2, 2.9), [(31.0, 14.4), (34.0, 13.6)],
                 _legs4(28.6, 12.6), [(8.4, 15.2), (5.4, 16.6)], seams, [], hm, (1.8, -1.0))
    return mk([(8.0, 14.8), (33.0, 14.8), (32.0, 16.6), (9.0, 16.6)])

def pig_nosed_turtle():
    # 10. Pig-nosed Turtle (Carettochelys insculpta): smooth leathery grey-olive shell with pale margin, rows with SEA-TURTLE FLIPPERS, fleshy pig snout with nostrils at tip, white post-ocular mark
    rng = np.random.RandomState(31)
    pits = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.35, '#52544a') for p in zip(rng.uniform(10, 30, 16), rng.uniform(9.6, 13.6, 16))]
    rim = [(lambda X, Y: Y > 14.0, '#dce0d0')]
    hm = [(lambda X, Y: (X > 35.0) & (X < 36.4) & (Y < 13.4), '#eee8dc')]
    skin = ramp('#989c8c'); skd = ramp(pal.mix('#828676', '#000000', .2)); D = 4.4
    def extra(f, idle):
        a = PH[f] * (0 if idle else 1)
        fl = lambda pts, w, z, rp, tn: part(cap(pts, w), rp, z=z, tone=tn, name='fl%d' % z)
        return [fl([(28.4, 19.2), (24.6 - 0.6 * a, 20.2), (19.8 - 1.2 * a, 21.0 - 0.3 * a)], [1.0, 1.7, 0.6], 4, skin, 3),
                fl([(29.4, 18.8), (32.4 + 0.6 * a, 19.8), (35.2 + 1.0 * a, 20.6)], [0.9, 1.4, 0.5], 1, skd, 2),
                fl([(12.6, 19.4), (10.0 + 0.4 * a, 20.4), (7.8 + 0.6 * a, 20.9)], [0.9, 1.2, 0.5], 4, skin, 3),
                fl([(14.0, 19.0), (15.8 - 0.4 * a, 20.2), (17.0 - 0.6 * a, 20.8)], [0.8, 1.0, 0.45], 1, skd, 2),
                part(cap([(38.8, 14.2 + D), (41.0, 14.6 + D)], [1.4, 1.1]), skin, z=2.7, name='head')]
    mk = _turtle('pig_nosed_turtle', 50, 26, _dome(8.0, 32.0, 6.6), '#7a8072', '#ded8c2', '#8a8e80', (36.2, 13.8, 3.4, 2.3), [(30.6, 14.6), (33.6, 14.0)],
                 [], [(8.4, 15.2), (6.0, 16.2)], [], pits + rim, hm, (1.2, -0.8), extra, dy=D)
    F = mk([(8.0, 14.8), (32.0, 14.8), (31.0, 16.6), (9.0, 16.6)])
    fr = F.frame
    def frame2(f, idle):
        P, E = fr(f, idle); return P, E + [(41.6, 14.0 + D, '#221e18')]
    F.frame = frame2
    return F

def mary_river_turtle():
    # 11. Mary River Turtle (Elusor macrurus): streamlined elongated brown carapace with VIBRANT GREEN ALGAE TUFTS (punk mohawk), long thick tail, 2 chin barbels, pinkish throat
    seams = [(lambda X, Y, x0=x0: (np.abs(X - x0) < 0.5) & (Y > 9.8), '#2c1e10') for x0 in (15.0, 20.4, 25.8)] + [(lambda X, Y: np.abs(Y - 13.6) < 0.5, '#2c1e10')]
    algae = [(lambda X, Y, p=p: ((X - p[0]) / 2.0) ** 2 + ((Y - p[1]) / 1.1) ** 2 < 1.0, '#4ea826') for p in ((16.0, 10.8), (23.4, 10.4), (19.6, 11.2))]
    algae += [(lambda X, Y, p=p: ((X - p[0]) / 1.4) ** 2 + ((Y - p[1]) / 0.7) ** 2 < 1.0, '#76dc36') for p in ((16.0, 10.4), (23.4, 10.0))]
    hm = [(lambda X, Y: (Y >= 14.5) & (X > 33.6), '#d8ac9c'),
          (lambda X, Y: (Y <= 12.5) & (X > 34.6) & (X < 38.0), '#4ea826')]
    skin = ramp('#7c7664')
    def extra(f, idle):
        sw = 0.5 * PH[f] * (0.3 if idle else 1); dy = 2.6
        out = [
            part(cap([(10.0, 14.6 + dy), (5.0, 15.8 + dy + sw * 0.5), (0.8, 16.8 + dy + sw)], [1.7, 1.2, 0.5]), skin, z=2.1, tone=2, name='tail2'),
            line([(37.6, 15.6 + dy), (38.0, 17.6 + dy)], '#ded0b8', z=2.8),
            line([(36.4, 15.6 + dy), (36.6, 17.4 + dy)], '#ded0b8', z=2.8),
            part(cap([(35.4, 11.8 + dy), (36.8, 10.4 + dy), (38.0, 11.2 + dy)], [0.9, 0.7, 0.5]), pal.ramp('#58c828'), z=3.0, tone=4, name='algae_crest')
        ]
        return out
    mk = _turtle('mary_river_turtle', 48, 26, _dome(9.0, 32.0, 6.0, flat=1.3), '#6e5638', '#ded2b0', '#7c7664', (36.2, 13.6, 3.4, 2.3), [(30.8, 14.6), (33.4, 14.0)],
                 _legs4(27.8, 13.4), [(9.6, 15.2), (7.0, 16.0)], seams, algae, hm, (1.4, -0.8), extra)
    return mk([(9.0, 14.8), (32.0, 14.8), (31.0, 16.4), (10.0, 16.4)])

SCENE = {
    'freshwater_whipray': dict(speed=6, fps=5, bob_amount=0.0, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(90, 8)),
    'arafura_file_snake': dict(speed=6, fps=5, bob_amount=0.0, move_time=(3, 6), idle_time=(3, 8), crowd_radius=(90, 8)),
    'cherabin': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(2, 5), crowd_radius=(70, 8)),
    'glass_shrimp': dict(speed=8, fps=9, bob_amount=0.5, move_time=(1, 3), idle_time=(1, 3), crowd_radius=(25, 8)),
    'redclaw_crayfish': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(1, 3), crowd_radius=(50, 8)),
    'tadpole_shrimp': dict(speed=10, fps=10, bob_amount=0.0, move_time=(2, 5), idle_time=(1, 2), crowd_radius=(30, 8)),
    'notopala_river_snail': dict(speed=2, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(6, 10), idle_time=(2, 6), crowd_radius=(25, 8)),
    'northern_snake_necked_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(65, 8)),
    'northern_snapping_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(60, 8)),
    'pig_nosed_turtle': dict(speed=7, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(60, 8)),
    'mary_river_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(60, 8)),
}
