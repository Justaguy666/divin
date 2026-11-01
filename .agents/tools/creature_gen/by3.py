"""Bayou batch 3 - floor crawlers: alligator, turtles, crab, crawfish, grass shrimp, sirens, snake, madtom and hogchoker.
v5 Cel-Shading Redesign: Unique biological profiles, authentic anatomy, zero micro-dithering (PILOT_DITH=0.0).
"""
import math, os, numpy as np
from parts import Crawler, part, line, ell, cap
import swim
from swim import Fish, dorsal, anal, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_dash
from sp1 import bands, np_r
from sp4 import _turtle
from recol import Recolor
import pal; pal.use('by')
from pal import ramp

ALL = ['american_alligator', 'alligator_snapping_turtle', 'razorback_musk_turtle', 'blue_crab', 'red_swamp_crawfish', 'mississippi_grass_shrimp',
       'lesser_siren', 'three_toed_amphiuma', 'rainbow_snake', 'tadpole_madtom', 'hogchoker']

EYE = '#0c0e0c'; HI = '#fff0c4'; PH = [0, 1, 0, -1]

def _legs4(xf, xr, base=15.4):
    return [((xf, base), (xf + 1.8, 18.4), (xf + 2.6, 21.6), True), ((xr, base), (xr - 1.0, 18.4), (xr - 1.4, 21.6), True),
            ((xf - 1.4, base - 0.2), (xf - 0.4, 18.2), (xf + 0.2, 21.6), False), ((xr + 1.4, base - 0.2), (xr + 0.8, 18.2), (xr + 0.6, 21.6), False)]

def _crawlfish(F):
    F.crawl = True; F.tilt = 0
    for f in F.fins:
        if f['kind'] in ('pectoral', 'pelvic'):
            f['amp'] = 1.6
            f['dir'] = np.array([1.0, 0.0])
            f['floor'] = True
        if f['kind'] == 'caudal':
            f['crawl_tail'] = True
    return F

def cat_fins(B, col, adi_join=True, n_barb=4, barb=None):
    f = [caudal(B, 'round', 5.6, col=col), dorsal(B, .5, .6, 3.6, 'tri', col=col, n=6),
         (dorsal(B, .02, .4, 1.8, 'flat', col=col, n=14, lean=0) if adi_join else dorsal(B, .2, .3, 1.8, col=col)),
         anal(B, .1, .3, 2.6, 'round', col=col, n=9), pelvic(B, .46, 2.6, col=col), pectoral(B, .84, .74, 3.8, ang=-8, width=0.35, col=col)]
    ang = (-5, -30, -55, 20)
    for i in range(n_barb): f.append(barbel(B, .99 - .02 * (i % 2), .5 + .12 * i if i < 3 else .2, 3.2 - .3 * i, ang[i], barb or col))
    return f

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

class _Glass(Crawler):
    def sheet(s, safety=1):
        sh, W, H, tags = Crawler.sheet(s, safety); a = sh[..., 3] > 0
        L = (sh[..., :3].astype(float) / 255) @ np.array([.3, .59, .11]); eye = a & (L < 0.08)
        sh[a & ~eye, 3] = np.where(L[a & ~eye] < 0.45, 200, 140).astype(np.uint8)
        return sh, W, H, tags

def american_alligator():
    # 1. American Alligator (Alligator mississippiensis): massive muscular body, raised cranial eyebrow ridge with bright golden eyes, broad rounded snout, white teeth
    body = pal.ramp('#323624')
    legr = pal.ramp('#2c3020')
    far = pal.ramp(pal.mix('#323624', '#000000', .25))
    xs = np.linspace(2.0, 98.0, 97)
    
    def top(x):
        if x < 34: y = 17.2 - 5.4 * ((x - 2) / 32) ** 0.85
        elif x < 70: y = 11.4 - 2.8 * math.sin((x - 34) / 36 * math.pi)
        elif x < 80: y = 11.4 - 1.0 * math.sin((x - 70) / 10 * math.pi)
        else: y = 11.8 + 2.0 * ((x - 80) / 18) ** 1.2
        return y - (1.0 if (int(x) % 3 == 0 and 8 < x < 72) else 0.0)
        
    def bot(x):
        if x < 34: return 18.6 + 1.2 * (x - 2) / 32
        if x < 70: return 20.4 + 0.8 * math.sin((x - 34) / 36 * math.pi)
        return 20.2 - 1.8 * ((x - 70) / 28) ** 1.3
        
    def frame(f, idle):
        ph = PH[f] * (0.4 if idle else 1.0)
        sw = lambda x: 0.9 * ph * max(0.0, (30 - x) / 28) ** 1.5
        poly = [(x, top(x) + sw(x)) for x in xs] + [(x, bot(x) + sw(x)) for x in xs[::-1]]
        marks = [
            (lambda X, Y: (Y > 18.2) & (X > 32) & (X < 72), '#d0c8a8'),
            (lambda X, Y: (X > 74) & (Y > 16.8), '#c4bc9c'),
            (lambda X, Y: (X > 74) & (np.abs(Y - 16.4) < 0.45), '#10120a'),
            (lambda X, Y: (X > 76) & (X < 95) & (np.abs(Y - 16.5) < 0.55) & (np.round(X) % 2 == 0), '#ffffff'),
            (lambda X, Y: (np.round(X) % 3 == 0) & (X > 8) & (X < 70) & (Y < 13.6), -1),
            (lambda X, Y: (np.round(X) % 4 == 0) & (X > 34) & (X < 70) & (np.abs(Y - 15.6) < 0.5), -1),
            (lambda X, Y: (X < 32) & ((np.round(X) // 3) % 2 == 0) & (Y < 17.6), 1)
        ]
        P = [part(poly, body, z=3, name='body', marks=marks, lightc=(0.3, 0.4, 1.5, 1.3))]
        P.append(part(ell(80.6, 10.6, 2.6, 1.8), body, z=3.3, name='eyebump', tone=4))
        P.append(part(ell(96.2, 14.0, 1.6, 1.2), body, z=3.3, name='nose', tone=4))
        for k, (hx, near) in enumerate(((64.0, True), (38.0, True), (62.0, False), (40.0, False))):
            lift = 1.0 if (not idle and PH[f] != 0 and (k % 2 == 0) == (PH[f] > 0)) else 0.0
            fw = 1.0 * PH[f] * (1 if k % 2 == 0 else -1) * (0 if idle else 1)
            hip = (hx, 18.8); knee = (hx + 2.0 + fw * .5, 20.2 - lift * .6); foot = (hx + 3.0 + fw, 21.6 - lift)
            P.append(part(cap([hip, knee, foot], [2.4, 1.8, 1.4]), legr if near else far, z=4 if near else 1, tone=3 if near else 2, name='leg%d' % k))
            for dx in (-1.0, 0.4, 1.8):
                P.append(line([foot, (foot[0] + dx + 0.6, foot[1] + 0.4)], (legr if near else far)[1], z=4.1 if near else 1.1))
        return P, [(80.6, 10.2, '#fae048'), (81.2, 10.2, '#fae048'), (80.8, 10.2, EYE), (80.8, 9.6, HI)]
    return Crawler('american_alligator', frame, 104, 26)

def alligator_snapping_turtle():
    # 2. Alligator Snapping Turtle (Macrochelys temminckii): massive carapace with three spiky keels, hooked beak, star-ringed eyes
    top = [(7.0, 15.0)]
    for x in np.linspace(7.4, 34.6, 34):
        h = 8.0 * max(0, 1 - ((x - 21.0) / 14.0) ** 2) ** 0.5; spike = 1.2 if (int(x * 0.9) % 2 == 0 and 9 < x < 33) else 0.0
        top.append((x, 15.0 - h - spike))
    top.append((35.0, 15.0))
    seams = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 10) * 0.15) < 0.5) & (Y > 8.6), -1) for x0 in (14.4, 20.6, 26.8)] + [(lambda X, Y: np.abs(Y - 13.6) < 0.5, -1)]
    algae = [(lambda X, Y, p=p: ((X - p[0]) / 1.8) ** 2 + ((Y - p[1]) / 0.9) ** 2 < 1, '#4e5a2e') for p in ((16.0, 9.0), (25.0, 9.4), (20.0, 11.4))]
    hm = [(lambda X, Y: (Y > 14.6) & (X > 39.0), '#8a8064'), (lambda X, Y: (np.abs(Y - 13.6) < 0.45) & (X > 40.6), '#1c1a12')]
    skin = ramp('#5a5444')
    def extra(f, idle):
        sw = 0.4 * PH[f] * (0.4 if idle else 1); dy = 2.6
        tail = [(8.0, 15.0 + dy), (4.0, 16.4 + dy + sw * .5), (0.6, 17.6 + dy + sw)]
        out = [part(cap(tail, [1.6, 1.1, 0.5]), skin, z=2.1, tone=2, name='tail2')]
        out += [line([(x, 15.6 + dy - 1.4 + (8.0 - x) * 0.3 + sw * (8 - x) / 8 * .5), (x - 0.4, 15.6 + dy - 2.4 + (8.0 - x) * 0.3 + sw * (8 - x) / 8 * .5)], skin[1], z=2.2) for x in (6.6, 4.6, 2.8)]
        out.append(part([(44.4, 13.0 + dy), (46.0, 14.6 + dy), (44.0, 15.6 + dy), (43.4, 14.0 + dy)], ramp('#3a3628'), z=2.8, shade='flat', tone=3, name='beak'))
        return out
    mk = _turtle('alligator_snapping_turtle', 52, 28, top, '#4a4434', '#b0a47c', '#5a5444', (40.6, 13.6, 4.6, 3.2, -4), [(33.6, 14.6), (37.0, 14.0)],
                 _legs4(30.6, 11.8), [(8.0, 15.0), (6.0, 15.6)], seams, algae, hm, (1.8, -1.2), extra)
    return mk([(7.0, 14.8), (35.0, 14.8), (34.0, 16.6), (8.0, 16.6)])

def razorback_musk_turtle():
    # 3. Razorback Musk Turtle (Sternotherus carinatus): steeply sloped, high-keeled triangular roof-like carapace, dark seams, pale tan spotted skin, hooked beak
    top = [(8.0, 13.5)] + [
        (x, 13.5 - 8.2 * (1.0 - abs((x - 17.5) / 9.5) ** 1.35) ** 0.85)
        for x in np.linspace(8.2, 27.0, 25)
    ] + [(27.2, 13.5)]
    seams = [
        (lambda X, Y, x0=x0: (np.abs(X - x0) < 0.5) & (Y > 7.0), '#221a10')
        for x0 in (12.8, 17.2, 21.6)
    ] + [(lambda X, Y: np.abs(Y - 11.2) < 0.5, '#221a10')]
    rng = np.random.RandomState(88)
    flecks = [
        (lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.45, '#261c12')
        for p in zip(rng.uniform(10, 25, 14), rng.uniform(7.5, 11.5, 14))
    ]
    hm = [
        (lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.35, '#262016')
        for p in zip(rng.uniform(27, 33, 10), rng.uniform(10.5, 14.5, 10))
    ]
    legs = [
        ((24.6, 13.8), (26.0, 16.6), (26.8, 19.4), True),
        ((11.0, 13.8), (10.0, 16.6), (9.6, 19.4), True),
        ((23.2, 13.6), (24.2, 16.4), (24.8, 19.4), False),
        ((12.4, 13.6), (11.8, 16.4), (11.6, 19.4), False)
    ]
    extra = lambda f, idle: [
        line([(33.0, 14.6), (33.6, 15.6)], '#4a3e2a', z=2.8)
    ]
    mk = _turtle('razorback_musk_turtle', 38, 20, top,
                 '#5c4a30', '#c8ae7c', '#7c6644',
                 (31.8, 12.2, 3.2, 2.2, -4),
                 [(27.0, 13.2), (29.6, 12.6)],
                 legs,
                 [(8.4, 13.8), (6.6, 14.6)],
                 seams, flecks, hm, (1.2, -0.6), extra)
    return mk([(8.0, 13.4), (27.2, 13.4), (26.4, 15.0), (9.0, 15.0)])

def blue_crab():
    # 4. Blue Crab (Callinectes sapidus): broad rhomboid carapace with long sharp lateral spines,
    # brilliant sapphire-blue chelipeds with scarlet finger tips, paddle swimming legs.
    shell_rp = ramp('#546842', step=0.085)
    shell_dk = ramp('#344426', step=0.085)
    blue_rp  = ramp('#2c6cb4', step=0.09, sig=True)
    scarlet  = ramp('#dc3c24', step=0.085, sig=True)
    paddle_rp= ramp('#3e78a6', step=0.08)
    cx = 17.0
    
    def frame(f, idle):
        P = []
        for side in (-1, 1):
            for k in range(3):
                up = 1.0 if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip = (cx + side * (6.6 - k * 0.5), 11.2 + k * 0.6)
                knee = (cx + side * (10.6 + k * 0.6), 9.2 + k * 1.0 - up * 0.5)
                foot = (cx + side * (12.8 + k * 0.9), 18.2 - up)
                P.append(part(cap([hip, knee], 0.6), blue_rp, z=1.2 + k * 0.02, shade='flat', tone=3, name=f'walk_{side}_{k}'))
                P.append(part(cap([knee, foot], 0.45), blue_rp, z=1.2 + k * 0.02, shade='flat', tone=4, name=f'walk_shin_{side}_{k}'))
            
            p_up = 0.8 * PH[f] if not idle else 0.0
            p_hip = (cx + side * 4.8, 13.0)
            p_knee = (cx + side * 8.4, 14.6 + p_up)
            p_pad = (cx + side * 11.6, 16.6 + p_up)
            P.append(part(cap([p_hip, p_knee], 0.7), blue_rp, z=1.1, shade='flat', tone=3, name='pad_arm'))
            P.append(part(ell(p_pad[0], p_pad[1], 1.8, 1.1, -side * 25), paddle_rp, z=1.15, shade='flat', tone=4, name='paddle_fin'))
        
        carap_pts = [
            (cx - 18.0, 10.0),
            (cx - 10.4, 8.4), (cx - 7.0, 7.6), (cx - 3.2, 7.0), (cx, 6.8),
            (cx + 3.2, 7.0), (cx + 7.0, 7.6), (cx + 10.4, 8.4),
            (cx + 18.0, 10.0),
            (cx + 10.0, 11.8), (cx + 6.4, 13.4), (cx, 14.0), (cx - 6.4, 13.4), (cx - 10.0, 11.8)
        ]
        P.append(part(carap_pts, shell_rp, z=3.0, name='carapace', shade='dome', tone=4, lightp=(0.50, 0.18)))
        P.append(part(ell(cx, 10.4, 5.0, 1.8), shell_dk, z=3.05, shade='flat', tone=2, outline=False, name='groove'))
        
        for side in (-1, 1):
            P.append(part(cap([(cx + side * 2.2, 6.4), (cx + side * 2.8, 3.2)], 0.6), shell_rp, z=3.1, shade='flat', tone=3, name='stalk'))
            
            arm = [(cx + side * 5.0, 12.0), (cx + side * 6.8, 14.0)]
            P.append(part(cap(arm, 1.2), blue_rp, z=3.8, name='cheliped_arm', tone=4))
            
            claw_cx = cx + side * 4.2
            claw_cy = 15.2
            P.append(part(ell(claw_cx, claw_cy, 3.4, 2.0, -side * 12), blue_rp, z=4.0, name='palm', tone=4, shade='dome'))
            
            pinch_o = 0.5 * PH[f] if not idle else 0.0
            P.append(part(cap([(claw_cx - side * 1.8, claw_cy - 0.3), (claw_cx - side * 3.4, claw_cy - 0.2 - pinch_o)], 0.45), scarlet, z=4.2, shade='flat', tone=4, outline=False, name='scarlet_dactyl'))
            P.append(part(cap([(claw_cx - side * 1.6, claw_cy + 0.6), (claw_cx - side * 3.2, claw_cy + 0.9 + pinch_o)], 0.45), scarlet, z=4.2, shade='flat', tone=4, outline=False, name='scarlet_pollex'))
        
        eyes = [
            (cx - 2.8, 2.6, '#141410'), (cx - 2.8, 2.0, '#eef4d8'),
            (cx + 2.8, 2.6, '#141410'), (cx + 2.8, 2.0, '#eef4d8')
        ]
        return P, eyes
    return Crawler('blue_crab', frame, 38, 22)

def red_swamp_crawfish():
    # 5. Red Swamp Crawfish (Procambarus clarkii): saturated deep blood-red body, dark dorsal wedge,
    # bright red & ivory raised tubercles, narrow elongated bumpy chelae (52x14)
    body = ramp('#801816', step=0.085)
    clawr = ramp('#8c1c18', step=0.085)
    clawf = [pal.mix(c, '#000000', 0.25) for c in clawr]
    red_tub = '#f03830'
    ivory_tub = '#fed4c8'
    black_wedge = '#240608'
    leg_c = '#942420'
    ant_c = '#a82c28'
    top = [(2.0, 15.0), (4.0, 14.0), (8.0, 13.0), (13.0, 12.4), (18.0, 11.8), (23.0, 11.4), (27.0, 11.4), (30.0, 12.2), (33.4, 13.2)]
    bot = [(31.6, 14.6), (30.8, 17.2), (27.0, 18.2), (22.0, 18.2), (17.0, 17.8), (12.0, 17.4), (8.0, 17.2), (5.0, 17.4), (3.0, 18.2), (1.2, 17.6)]
    wedge = [(lambda X, Y: (X > 4.0) & (X < 20.0) & (np.abs(Y - 14.6) < 0.6), black_wedge)]
    rng = np.random.RandomState(83)
    tubs = [(lambda X, Y, p=p: (X - p[0]) ** 2 + (Y - p[1]) ** 2 < 0.35, red_tub) for p in zip(rng.uniform(22, 29, 6), rng.uniform(12.4, 16.4, 6))]
    segs = [(lambda X, Y, x0=x0: (np.abs(X - x0 - (Y - 14.0) * 0.22) < 0.5) & (Y > 11.8), -1) for x0 in (5.4, 8.6, 11.8, 15.0, 18.2)]
    cerv = [(lambda X, Y: (np.abs(X - 22.2 - (Y - 14.0) * 0.3) < 0.5), -1)]
    def frame(f, idle):
        ph = [0, 1, 0, -1][f]; o = 0.40 * ph
        P = [part(top + bot, body, z=3, name='body', marks=segs + cerv + wedge + tubs, lightp=(0.62, 0.18))]
        P.append(part([(1.0, 15.6), (3.8, 15.2), (3.6, 19.2), (0.8, 18.8)], body, z=2.9, name='fan', lightp=(0.5, 0.3)))
        for k, x in enumerate((28.0, 25.6, 23.2, 20.8)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            P.append(part(cap([(x, 17.4), (x + 0.8 + 0.5 * up, 21.6 - up)], 0.42), ramp(leg_c), z=4, shade='flat', tone=3, name='leg%d' % k))
            P.append(part(cap([(x + 1.2, 17.2), (x + 1.8, 21.4)], 0.42), ramp(leg_c), z=0.4, shade='flat', tone=1, name='legb%d' % k))
        def claws(dx, dy, z, rp, far):
            claw_studs = [
                (lambda X, Y: (X - (38.0 + dx)) ** 2 + (Y - (14.6 + dy)) ** 2 < 0.35, ivory_tub),
                (lambda X, Y: (X - (40.4 + dx)) ** 2 + (Y - (14.4 + dy)) ** 2 < 0.35, red_tub),
                (lambda X, Y: (X - (39.2 + dx)) ** 2 + (Y - (15.6 + dy)) ** 2 < 0.35, red_tub)
            ] if not far else []
            return [
                part(cap([(29.4 + dx, 15.4 + dy), (33.0 + dx, 16.6 + dy), (35.6 + dx, 16.0 + dy)], [1.0, 0.9, 0.9]), rp, z=z, name='arm%d' % far, lightp=(0.5, 0.2)),
                part(ell(39.6 + dx, 15.4 + dy, 4.2, 1.8, -4), rp, z=z + 0.05, name='palm%d' % far, marks=claw_studs, lightp=(0.5, 0.2)),
                part([(43.2 + dx, 14.2 + dy), (47.8 + dx, 14.4 + dy - o), (43.4 + dx, 15.2 + dy)], rp, z=z + 0.06, shade='flat', tone=4 - far, outline=False, name='tip%d' % far),
                part([(43.2 + dx, 16.2 + dy), (47.2 + dx, 15.8 + dy + o), (43.2 + dx, 15.4 + dy)], rp, z=z + 0.06, shade='flat', tone=3 - far, outline=False, name='tip%d' % far)
            ]
        P += claws(1.2, -1.4, 0.6, clawf, 1) + claws(0, 0, 5, clawr, 0)
        sw = (0.5 if not idle else 0.25) * ph
        P.append(part(cap([(32.0, 12.6), (36.0, 10.6), (41.0, 9.6 + sw), (46.0, 9.6 + sw), (49.6, 10.4 + sw)], 0.44), ramp(ant_c), z=6, shade='flat', tone=3, name='ant'))
        P.append(part(cap([(31.8, 13.0), (35.4, 12.0), (39.4, 11.8 - sw)], 0.44), ramp(ant_c), z=6, shade='flat', tone=2, name='ant2'))
        eyes = [(30.8, 12.4, '#1c0608'), (30.8, 11.4, '#fed8d0'), (29.8, 12.4, '#801816')]
        return P, eyes
    return Crawler('red_swamp_crawfish', frame, 54, 24)

def mississippi_grass_shrimp():
    # 6. Mississippi Grass Shrimp (Palaemonetes kadiakensis): clear swamp glass shrimp with upturned toothed rostrum,
    # arched caridean abdomen, tiny chelae, long whip antennae, and internal visceral line.
    body_rp  = ramp('#bac4ae', step=0.08)
    glass_rp = ramp('#cad4be', step=0.075)
    gut_col  = '#846848'
    
    def frame(f, idle):
        ph = PH[f]
        sw = (0.3 if idle else 0.7) * ph
        P = []
        
        fan_pts = [(5.6, 9.4), (2.2, 7.8 - sw * 0.5), (1.4, 9.8), (2.4, 11.4 + sw * 0.5), (5.4, 10.8)]
        P.append(part(cap(fan_pts, 0.45), glass_rp, z=2.8, name='fan', tone=3, alpha=170))
        
        P.append(part(ell(7.6, 9.6, 2.4, 1.8, -10), glass_rp, z=3.0, name='s6', tone=3, alpha=170))
        P.append(part(ell(11.0, 8.6, 2.6, 2.0, -16), glass_rp, z=3.1, name='s5', tone=3, alpha=175))
        P.append(part(ell(14.8, 7.6, 3.0, 2.4, -14), glass_rp, z=3.2, name='s4', tone=4, alpha=180))
        P.append(part(ell(19.0, 6.6, 3.4, 2.8, -10), glass_rp, z=3.3, name='s3_hump', tone=4, shade='dome', alpha=185))
        P.append(part(ell(23.2, 7.0, 3.4, 2.8, -4), glass_rp, z=3.4, name='s2', tone=4, alpha=185))
        
        gut_pts = [(7.6, 9.4), (11.4, 8.4), (15.0, 7.4), (19.0, 6.8), (23.2, 7.2), (26.6, 7.8)]
        P.append(part(cap(gut_pts, 0.5), [gut_col]*6, z=3.25, shade='flat', tone=3, outline=False, sep=False, name='gut', alpha=200))
        
        carap_pts = [
            (24.4, 6.0), (29.4, 5.8), (32.8, 6.8), (32.2, 9.2),
            (28.4, 9.6), (24.4, 9.2)
        ]
        P.append(part(carap_pts, glass_rp, z=3.5, name='carapace', tone=4, alpha=190))
        
        rostrum_pts = [(30.8, 6.4), (33.8, 5.2), (36.0, 4.2), (33.4, 6.0), (30.8, 7.2)]
        P.append(part(rostrum_pts, ramp('#90a082'), z=3.6, shade='flat', tone=3, name='rostrum'))
        
        for k in range(3):
            lx = 27.4 - k * 3.0
            up = 1.0 if (not idle and (k + f) % 2 == 1) else 0.0
            P.append(part(cap([(lx, 9.0), (lx - 1.0, 13.8 - up)], 0.4), glass_rp, z=2.2, shade='flat', tone=3, name=f'leg_{k}', alpha=190))
        
        P.append(part(cap([(30.0, 8.8), (33.2, 10.6)], 0.4), glass_rp, z=3.8, shade='flat', tone=4, name='chela', alpha=210))
        
        P.append(part(cap([(31.8, 6.8), (34.8, 3.2 - sw), (36.4, 1.8 - sw)], 0.4), glass_rp, z=3.8, shade='flat', tone=4, name='ant1', alpha=210))
        P.append(part(cap([(31.8, 7.4), (36.2, 7.6 + sw)], 0.4), glass_rp, z=1.2, shade='flat', tone=3, name='ant2', alpha=180))
        
        eyes = [(31.0, 6.8, '#101410'), (31.0, 6.2, '#e2f0d4')]
        return P, eyes
    return Crawler('mississippi_grass_shrimp', frame, 40, 18)

def lesser_siren():
    # 7. Lesser Siren (Siren intermedia): bản chuẩn theo lựa chọn của Khôi
    src = os.path.abspath('assets/creatures/freshwater/bayou/by_lesser_siren_crawl_50x14_4f.png')
    return Recolor(src, '#3e4232', sig=[(320, 40, 0.04, '#e64a40')])

def three_toed_amphiuma():
    # 8. Three-Toed Amphiuma (Amphiuma tridactylum): bản chuẩn theo lựa chọn của Khôi
    src = os.path.abspath('assets/creatures/freshwater/bayou/by_three_toed_amphiuma_crawl_58x12_4f.png')
    return Recolor(src, '#4a4030')

def rainbow_snake():
    # 9. Rainbow Snake (Farancia erytrogramma): glossy iridescent blue-black snake, 3 narrow red stripes along back/sides, red & yellow belly
    body = ramp('#1e2430'); red = '#c8382a'
    def frame(f, idle):
        ph = PH[f] * (0.4 if idle else 1.0); xs = np.linspace(2.0, 60.0, 39)
        ys = [12.0 - (1.6 * math.sin(2 * math.pi * (x - 6.0 * ph * 0.3) / 24.0) + 0.4) * (0.35 + 0.65 * x / 60.0) for x in xs]
        r = [0.5 + 2.1 * math.sin(math.pi * min(1.0, (x - 2.0) / 52.0)) ** 0.5 if x < 54 else 2.5 - 0.08 * (x - 54) for x in xs]
        sh = 14.4 - max(y + rr for y, rr in zip(ys, r)); ys = [y + sh for y in ys]
        yc = lambda X: np.interp(X, xs, ys)
        mk = [(lambda X, Y: np.abs(Y - yc(X) + 0.5) < 0.45, red), (lambda X, Y: (Y > yc(X) + 1.5) & (X < 56), '#c8502a'), (lambda X, Y: (Y > yc(X) + 1.5) & (np.round(X) % 3 == 0), '#141414')]
        P = [part(cap(list(zip(xs, ys)), r), body, z=3, name='body', marks=mk, lightc=(0.25, 0.5, 1.4, 1.2))]
        hy = ys[-1] - 0.2
        P.append(part(ell(62.4, hy, 3.0, 1.8, -4), body, z=3.2, name='head', marks=[(lambda X, Y: Y > hy + 0.9, '#d8a04a')]))
        return P, [(63.6, hy - 1.0, EYE), (63.6, hy - 1.8, '#8a9ab8')]
    return Crawler('rainbow_snake', frame, 70, 18)

def tadpole_madtom():
    # 10. Tadpole Madtom (Noturus gyrinus): plump head, tapering body, continuous adipose-caudal fold, pale barbels
    P = [(0, .3, -.3), (.1, .44, -.44), (.3, .7, -.74), (.55, .92, -.96), (.75, 1, -1), (.88, .88, -.92), (.96, .58, -.68), (1, .24, -.44)]
    F = Fish('tadpole_madtom', 22, 8.4, P, bands('#5e5034', '#a4925e', '#ccbe94'), eye=(0.87, 0.32, 1, '#a08860'))
    B = F.B
    F.marks += [m_stripe(B, .06, .82, .5, .7, '#3a3020')]
    F.fins += cat_fins(B, '#8c7c52', barb='#c8b890'); F.mouth = (.62, 1.0); return _crawlfish(F)

def hogchoker():
    # 11. Hogchoker (Trinectes maculatus): almost round sole, mud-brown with 7-8 thin dark bars, rippling fringe
    P = [(0, .3, -.3), (.08, .56, -.56), (.25, .9, -.9), (.5, 1, -1), (.72, .94, -.94), (.86, .76, -.7), (.95, .48, -.38), (1, .18, -.06)]
    F = Fish('hogchoker', 24, 15, P, bands('#5a4a30', '#7e6c48', '#86744e', b1=(0.3, 0.3), b2=(0.7, 0.7)), eye=(0.86, 0.2, 1, '#c8b070'))
    F.lightc = (0.5, 0.1, 0.35, 1.6); F.tspan = 2.2
    B = F.B; rng = np.random.RandomState(91)
    F.marks += [m_bar(B, u, .7, .04, .96, '#3a2e1c') for u in np_r(.1, .82, 8)] + [m_spot(B, u, t, .9, -1) for u, t in zip(rng.uniform(.1, .8, 10), rng.uniform(.2, .8, 10))] + [m_spot(B, .9, .12, .6, '#2a2014'), m_spot(B, .91, .1, .4, '#f0e8c8')]
    spots = [(lambda X, Y: (np.round(X * .7) + np.round(Y * .7)) % 4 == 0, '#2a2014')]
    df = dorsal(B, .04, .92, 2.6, 'flat', col='#9a8660', lean=0.0, n=30, amp=0.9); df['wave'] = 3.0; df['band'] = spots
    af = anal(B, .04, .8, 2.6, 'flat', col='#9a8660', lean=0.0, n=26, amp=0.9); af['wave'] = 2.5; af['band'] = spots
    F.fins += [caudal(B, 'round', 4.4, col='#5e5034'), df, af]
    F.mouth = (.5, 1.0); F = _crawlfish(F)
    def sheet(F=F):
        from scipy import ndimage
        sh, W, H, tags = swim.sheet(F)
        for r in range(sh.shape[0] // H):
            for c in range(4):
                fr = sh[r * H:(r + 1) * H, c * W:(c + 1) * W]; lab, n = ndimage.label(fr[..., 3] > 0, structure=np.ones((3, 3)))
                for k in range(1, n + 1):
                    if (lab == k).sum() < 6: fr[lab == k] = 0
        return sh, W, H, tags
    F.sheet = sheet; return F

SCENE = {
    'american_alligator': dict(speed=6, fps=5, bob_amount=0.0, move_time=(2, 5), idle_time=(4, 10), crowd_radius=(130, 8)),
    'alligator_snapping_turtle': dict(speed=4, fps=5, bob_amount=0.5, move_time=(2, 4), idle_time=(4, 10), crowd_radius=(70, 8)),
    'razorback_musk_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(45, 8)),
    'blue_crab': dict(speed=12, fps=9, bob_amount=0.5, move_time=(1, 3), idle_time=(1, 4), crowd_radius=(50, 8)),
    'red_swamp_crawfish': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(1, 3), crowd_radius=(50, 8)),
    'mississippi_grass_shrimp': dict(speed=8, fps=9, bob_amount=0.5, move_time=(1, 3), idle_time=(1, 3), crowd_radius=(30, 8)),
    'lesser_siren': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 6), crowd_radius=(70, 8)),
    'three_toed_amphiuma': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(85, 8)),
    'rainbow_snake': dict(speed=7, fps=6, bob_amount=0.0, move_time=(3, 6), idle_time=(2, 6), crowd_radius=(80, 8)),
    'tadpole_madtom': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 5), crowd_radius=(35, 8)),
    'hogchoker': dict(speed=6, fps=6, bob_amount=0.0, move_time=(1, 3), idle_time=(4, 10), crowd_radius=(45, 8)),
}
