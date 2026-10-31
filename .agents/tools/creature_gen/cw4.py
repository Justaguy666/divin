"""Cold Water batch 4 - invertebrates on the floor: hermit crab, whelk, edible crab, lobster, northern shrimp, squat lobster, sea cucumber.
v5 Cel-Shading Redesign: Unique biological silhouettes, eliminated shared _crayfish template, authentic morphology
(asymmetric crusher/cutter claws, caridean shrimp hump, pie-crust crab carapace, spiral gastropod whorls with operculum),
and high contrast on the deep steel-blue North Atlantic seafloor.
"""
import math, numpy as np
from parts import Crawler, part, line, ell, cap
import pal; pal.use('cw')
from pal import ramp

ALL = ['common_hermit_crab', 'common_whelk', 'edible_crab', 'european_lobster', 'northern_shrimp', 'squat_lobster', 'orange_footed_sea_cucumber']
PH = [0, 1, 0, -1]
EYE = '#0c0e0c'
HI = '#fff0c4'

# ==============================================================================
# 1. COMMON HERMIT CRAB (Pagurus bernhardus) -> 30x18
# ==============================================================================
def common_hermit_crab():
    # Pagurus bernhardus: a red-orange hermit crab living in a borrowed whelk shell;
    # massive shield-like granulated right claw acting as an operculum, banded walking legs,
    # prominent eyes on stalks emerging from a deep helical shell aperture.
    shell_rp = ramp('#c8bca2')
    shell_dk = ramp('#8c7e66')
    crab_rp = ramp('#dc4e26', sig=True)
    band = '#fbf4ea'
    dark_ap = ramp('#2a1e16')

    def frame(f, idle):
        ph = PH[f] * (0 if idle else 1)
        o = 0.5 * ph
        P = []
        # Shell: Spire whorls (back to front)
        P.append(part(ell(6.5, 8.5, 3.2, 2.4, -36), shell_dk, z=2.6, name='spire2', shade='dome', tone=2))
        P.append(part(ell(9.5, 10.5, 4.4, 3.2, -34), shell_rp, z=2.8, name='spire1', shade='dome', tone=3))
        # Main body whorl (large, bulbous)
        P.append(part(ell(14.0, 13.5, 6.2, 5.0, -28), shell_rp, z=3.0, name='body_whorl', shade='dome', tone=4,
                      marks=[(lambda X, Y: np.abs((Y + 0.5*X) % 3.0 - 1.5) < 0.45, -1)]))
        # Aperture (dark opening inside shell lip)
        P.append(part(ell(18.5, 14.8, 2.2, 3.4, 18), dark_ap, z=3.2, shade='flat', tone=1, outline=False, name='aperture'))
        # Smooth pearly aperture lip
        P.append(part(cap([(17.5, 11.6), (19.8, 14.5), (18.6, 17.8)], [0.7, 0.8, 0.7]), shell_rp, z=3.3, shade='flat', tone=5, name='lip'))
        
        # Walking legs: 2 pairs of long banded legs
        for k, (lx, ly) in enumerate([(19.5, 15.6), (21.5, 16.2)]):
            up = 1.0 if (ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            p1 = (lx, ly)
            p2 = (lx + 2.6, ly + 1.2 - up * 0.6)
            p3 = (lx + 3.2 + up * 0.4, 21.6 - up)
            P.append(part(cap([p1, p2, p3], [0.85, 0.7, 0.5]), crab_rp, z=4.0 + k*0.1, tone=3, name='leg%d' % k,
                          marks=[(lambda X, Y, yb=ly+2.6: np.abs(Y - yb) < 0.6, band),
                                 (lambda X, Y, yb=ly+4.4: np.abs(Y - yb) < 0.5, band)]))
            P.append(line([p3, (p3[0] + 0.4, p3[1] + 0.3)], '#2a1a14', z=4.2 + k*0.1, w=0.4))
            
        # Left (smaller) claw
        P.append(part(cap([(19.2, 17.0), (22.5, 18.2)], 0.7), crab_rp, z=3.8, shade='flat', tone=2, name='arm_l'))
        P.append(part(ell(24.0, 18.2, 2.0, 1.2, -6), crab_rp, z=3.9, tone=3, name='claw_l'))
        
        # Right (MASSIVE shield) claw: thick, rounded, granulated
        P.append(part(cap([(19.6, 14.4), (23.2, 14.8)], 1.2), crab_rp, z=4.4, shade='flat', tone=3, name='arm_r'))
        granules = [(lambda X, Y: ((np.round(X*2) + np.round(Y*2)) % 3 == 0) & (X > 24) & (X < 28), band)]
        P.append(part(ell(26.2, 15.0, 3.2, 2.2, -8), crab_rp, z=4.5, name='claw_r', shade='dome', tone=3, marks=granules))
        P.append(part(cap([(27.8, 14.2), (30.0, 14.5 - o), (28.4, 15.2)], [0.7, 0.5, 0.6]), crab_rp, z=4.6, shade='flat', tone=4, name='dactyl'))
        
        # Eye stalks
        P.append(line([(19.8, 13.0), (21.4, 10.4)], crab_rp[3], z=4.7, w=0.6))
        P.append(line([(19.0, 13.2), (20.0, 10.8)], crab_rp[2], z=4.6, w=0.5))
        
        # Long sweeping antenna
        P.append(line([(20.8, 13.2), (25.5, 9.4), (29.2, 9.0 + o)], '#e4623a', z=4.8, w=0.4))
        
        eyes = [(21.6, 10.2, EYE), (20.2, 10.6, EYE)]
        return P, eyes

    return Crawler('common_hermit_crab', frame, 34, 26)

# ==============================================================================
# 2. COMMON WHELK (Buccinum undatum) -> 28x18
# ==============================================================================
def common_whelk():
    # Buccinum undatum: high-spired conical shell with sculpted axial ribs and whorls,
    # wide body whorl with recurved aperture, broad undulating pale foot with speckles,
    # brown operculum on the dorsal foot, and an upcurved respiratory siphon tube.
    shell_rp = ramp('#b4a078')
    shell_dk = ramp('#7a6644')
    foot_rp = ramp('#d8d4c6')
    ap_rp = ramp('#ebdcc0')

    def frame(f, idle):
        ext = 0.8 if idle else [0.8, 1.8, 0.8, 0.0][f]
        sw = 0.6 * PH[f]
        P = []
        # Shell: Spire whorls (back to front)
        P.append(part(ell(5.5, 6.5, 2.6, 2.0, -38), shell_dk, z=2.4, name='whorl3', shade='dome', tone=2))
        P.append(part(ell(8.2, 8.8, 3.8, 2.8, -36), shell_rp, z=2.6, name='whorl2', shade='dome', tone=3))
        P.append(part(ell(11.4, 11.4, 5.0, 3.8, -34), shell_rp, z=2.8, name='whorl1', shade='dome', tone=3,
                      marks=[(lambda X, Y: np.abs((X + 0.4*Y) % 2.6 - 1.3) < 0.4, -1)]))
        P.append(part(ell(15.2, 13.8, 6.2, 4.8, -30), shell_rp, z=3.0, name='body_whorl', shade='dome', tone=4,
                      marks=[(lambda X, Y: np.abs((X + 0.4*Y) % 2.8 - 1.4) < 0.42, -1)]))
        P.append(part(ell(19.2, 14.8, 2.2, 3.4, 18), ap_rp, z=3.2, shade='flat', tone=4, outline=False, name='lip'))
        
        # Snail Foot (undulating muscular sole)
        foot_pts = [(5.0, 18.6), (12.0, 18.4 - 0.4*abs(sw)), (19.0 + ext*0.5, 18.4), (23.4 + ext, 18.8)]
        rng = np.random.RandomState(18)
        foot_specks = [(lambda X, Y, sx=sx, sy=sy: (X - sx)**2 + (Y - sy)**2 < 0.4, '#44403a')
                       for sx, sy in zip(rng.uniform(6.0, 22.0, 6), rng.uniform(17.6, 19.4, 6))]
        P.append(part(cap(foot_pts, [1.8, 2.0, 1.8, 1.2]), foot_rp, z=1.8, name='foot', tone=3, marks=foot_specks))
        P.append(part(ell(7.2, 17.2, 1.4, 0.8, -10), ramp('#5a3a24'), z=2.0, shade='flat', tone=2, name='operculum'))
        
        # Upcurved Siphon tube
        siph_pts = [(19.0, 13.5), (21.8, 10.0 + sw), (23.8, 8.4 + sw)]
        P.append(part(cap(siph_pts, [0.95, 0.8, 0.65]), foot_rp, z=3.6, tone=4, name='siphon'))
        
        # Cephalic Tentacles
        P.append(line([(22.0 + ext, 17.2), (24.8 + ext, 14.8 - sw)], '#dedad0', z=3.8, w=0.45))
        P.append(line([(22.4 + ext, 17.6), (25.6 + ext, 16.8 + sw)], '#dedad0', z=3.8, w=0.45))
        
        eyes = [(22.4 + ext, 17.0, '#12100e')]
        return P, eyes

    return Crawler('common_whelk', frame, 32, 26, prefix='crawl_')

# ==============================================================================
# 3. EDIBLE CRAB (Cancer pagurus) -> 36x16
# ==============================================================================
def edible_crab():
    # Cancer pagurus: heavy domed oval russet-brown carapace with crimped "pie-crust" scalloped margin;
    # massive chelipeds folded across front with jet-black fingertips and crushing teeth,
    # jointed walking legs with pale knee highlights and sharp dactyl tips.
    shell_rp = ramp('#a64c2e')
    under_rp = ramp('#82381e')
    legr = ramp('#b45836')
    clawr = ramp('#b85c3a')
    black_tip = ramp('#121212')
    cx = 22.0

    carap_pts = [
        (cx - 11.2, 12.0), (cx - 10.5, 10.4), (cx - 9.0, 9.2), (cx - 6.8, 8.4), (cx - 4.2, 7.8),
        (cx - 1.8, 7.5), (cx, 7.4), (cx + 1.8, 7.5), (cx + 4.2, 7.8), (cx + 6.8, 8.4),
        (cx + 9.0, 9.2), (cx + 10.5, 10.4), (cx + 11.2, 12.0),
        (cx + 10.0, 13.8), (cx + 7.5, 14.6), (cx + 4.0, 15.0),
        (cx - 4.0, 15.0), (cx - 7.5, 14.6), (cx - 10.0, 13.8)
    ]
    crust_notches = [(lambda X, Y: (Y < 10.6) & ((np.round(X) % 2) == 0) & (np.abs(X - cx) > 3.0), -1)]
    
    def frame(f, idle):
        ph = PH[f]
        P = []
        for side in (-1, 1):
            for k in range(4):
                up = 1.3 if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip = (cx + side * (7.6 - k * 0.4), 11.8 + k * 0.8)
                knee = (cx + side * (12.2 + k * 0.7), 10.2 + k * 1.3 - up * 0.5)
                foot = (cx + side * (13.6 + k * 1.0), 21.6 - up)
                P.append(part(cap([hip, knee], 0.75), legr, z=1 + k * 0.01, shade='flat', tone=3 + (k % 2), outline=False, name='merus%d%d' % (side, k)))
                P.append(part(cap([knee, foot], 0.55), legr, z=1 + k * 0.01, shade='flat', tone=2 + (k % 2), outline=False, name='tibia%d%d' % (side, k)))
                P.append(line([knee, (knee[0] + side * 0.4, knee[1] + 0.3)], '#f0c6aa', z=1.05 + k * 0.01, w=0.4))
                P.append(line([(foot[0] - side*0.3, foot[1] - 0.6), foot], '#1c1410', z=1.06 + k * 0.01, w=0.35))
        
        P.append(part(ell(cx, 13.0, 10.2, 3.2), under_rp, z=2.8, name='under', shade='flat', tone=2))
        P.append(part(carap_pts, shell_rp, z=3.0, name='carapace', marks=crust_notches, lightc=(0.35, 0.4, 1.4, 1.2)))
        
        for side in (-1, 1):
            o = 0.6 * ph if not idle else 0
            P.append(part(cap([(cx + side * 5.8, 14.6), (cx + side * 7.2, 16.2)], 1.5), clawr, z=4.0, name='arm%d' % side))
            P.append(part(ell(cx + side * 5.0, 17.6, 4.2, 2.7, -side * 10), clawr, z=4.1, name='palm%d' % side, shade='dome', tone=3))
            P.append(part([(cx + side * 1.8, 16.8), (cx + side * -0.5, 17.3 - o), (cx + side * 1.5, 17.8)], black_tip, z=4.3, shade='flat', tone=2, outline=False, name='tip1'))
            P.append(part([(cx + side * 1.8, 18.4), (cx + side * -0.1, 19.0 + o), (cx + side * 1.9, 19.3)], black_tip, z=4.3, shade='flat', tone=1, outline=False, name='tip2'))
            P.append(part(ell(cx + side * 0.8, 17.8, 0.4, 0.4), ramp('#dedcd4'), z=4.4, shade='flat', tone=4, outline=False, name='tooth'))
            
        eyes = [(cx - 2.0, 8.4, EYE), (cx + 2.0, 8.4, EYE),
                (cx - 2.0, 7.7, HI), (cx + 2.0, 7.7, HI)]
        return P, eyes

    return Crawler('edible_crab', frame, 44, 26)

# ==============================================================================
# 4. EUROPEAN LOBSTER (Homarus gammarus) -> 68x20
# ==============================================================================
def european_lobster():
    # Homarus gammarus: massive, heavily-armoured midnight-blue lobster;
    # distinct asymmetric claws (giant bulbous crusher claw with molar teeth vs sharp slender cutter claw),
    # 6 arched abdominal segments with cream flecks, wide tail fan, and long sweeping vermilion-orange antennae.
    body_rp = ramp('#2a426a')
    dark_body = ramp('#142236')
    claw_rp = ramp('#2e4874')
    claw_dk = ramp('#16243a')
    joint_rp = ramp('#4e72a4')
    fleck_col = '#f6eab0'
    ant_col = '#dc4e2c'

    carap = [
        (25.0, 10.5), (32.0, 9.6), (38.0, 9.6), (43.0, 10.5), (46.0, 11.8),
        (47.0 + 4.2, 13.0),
        (46.0, 15.6), (43.0, 18.2), (37.0, 18.6), (30.0, 18.6), (25.0, 18.0)
    ]
    rng = np.random.RandomState(41)
    sp = list(zip(rng.uniform(6, 42, 18), rng.uniform(11.0, 17.5, 18)))
    flecks = [(lambda X, Y, px=px, py=py: (X - px)**2 + (Y - py)**2 < 0.45, fleck_col) for px, py in sp]
    
    def frame(f, idle):
        ph = PH[f]
        o = 0.5 * ph
        P = []
        fan_pts = [(6.5, 14.8), (1.5, 12.8), (0.8, 15.0), (1.6, 17.2), (6.5, 16.6)]
        P.append(part(fan_pts, body_rp, z=2.4, name='telson', shade='flat', tone=3,
                      marks=[(lambda X, Y: (X < 2.5), fleck_col)]))
        P.append(part(ell(3.2, 13.2, 2.6, 1.4, -20), body_rp, z=2.3, name='uropod_t', shade='flat', tone=2))
        P.append(part(ell(3.2, 16.8, 2.6, 1.4, 20), body_rp, z=2.3, name='uropod_b', shade='flat', tone=2))
        
        ab_pts = [(5.0, 13.8), (8.5, 12.2), (12.5, 11.2), (16.5, 10.6), (21.0, 10.5), (25.5, 10.8),
                  (25.5, 18.2), (21.0, 18.2), (16.5, 18.0), (12.5, 17.6), (8.5, 17.2), (5.0, 16.4)]
        seg_lines = [(lambda X, Y, sx=sx: np.abs(X - sx - (Y - 14)*0.2) < 0.45, -1) for sx in (8.5, 12.0, 15.5, 19.0, 22.5)]
        P.append(part(ab_pts, body_rp, z=2.8, name='abdomen', shade='dome', tone=3, marks=seg_lines + flecks))
        
        groove = [(lambda X, Y: (np.abs(X - 35.0 - (Y - 14)*0.3) < 0.45) & (Y < 17.0), -1)]
        P.append(part(carap, body_rp, z=3.0, name='carapace', shade='dome', tone=4, marks=groove + flecks))
        
        for k, x in enumerate((38.0, 34.5, 31.0, 27.5)):
            up = 0.9 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            p1 = (x, 17.6)
            p2 = (x + 1.8, 19.2 - up*0.5)
            p3 = (x + 1.2 + 0.6*up, 21.6 - up)
            P.append(line([p1, p2], joint_rp[2], z=4.0, w=0.6))
            P.append(line([p2, p3], body_rp[2], z=4.0, w=0.5))
            P.append(line([p2, (p2[0] + 0.3, p2[1] + 0.2)], '#faeab4', z=4.1, w=0.4))
            P.append(line([(p3[0] - 0.2, p3[1] - 0.4), p3], '#101824', z=4.1, w=0.35))
            P.append(line([(x + 0.8, 17.4), (x + 2.4, 19.0), (x + 1.8, 21.6)], dark_body[1], z=0.5, w=0.45))
            
        for px in (9.0, 13.0, 17.0, 21.0):
            P.append(line([(px, 17.5), (px - 0.8 + 0.4*ph, 19.4)], dark_body[2], z=2.6, w=0.45))
            
        # Asymmetric claws
        # Cutter claw (slender, sharp)
        c_arm = [(39.0, 15.5), (46.0, 17.5), (53.0, 17.0)]
        P.append(part(cap(c_arm, 0.75), claw_dk, z=0.8, shade='flat', tone=2, outline=False, name='cutter_arm'))
        P.append(part(ell(57.0, 16.6, 3.6, 1.3, -6), claw_dk, z=0.9, name='cutter_palm', shade='flat', tone=2))
        P.append(part(cap([(59.5, 16.0), (64.5, 15.4 - o*0.8)], 0.5), claw_dk, z=0.9, shade='flat', tone=2, outline=False, name='cutter_finger1'))
        P.append(part(cap([(59.5, 17.2), (63.8, 17.2 + o*0.8)], 0.45), claw_dk, z=0.9, shade='flat', tone=1, outline=False, name='cutter_finger2'))
        
        # Crusher claw (heavy, bulbous!)
        cr_arm = [(40.0, 16.0), (47.0, 18.2), (53.5, 17.4)]
        P.append(part(cap(cr_arm, 1.2), claw_rp, z=4.5, shade='flat', tone=3, name='crusher_arm'))
        P.append(part(ell(58.0, 16.8, 4.8, 2.7, -8), claw_rp, z=4.6, name='crusher_palm', shade='dome', tone=4,
                      marks=[(lambda X, Y: ((np.round(X) + np.round(Y)) % 3 == 0) & (X > 55) & (X < 61), fleck_col)]))
        P.append(part(cap([(61.2, 15.8), (66.5, 15.0 - o)], 0.85), claw_rp, z=4.7, shade='flat', tone=3, name='crusher_dactyl'))
        P.append(part(cap([(61.2, 17.8), (65.8, 17.8 + o)], 0.8), claw_rp, z=4.7, shade='flat', tone=2, name='crusher_pollex'))
        P.append(part(ell(63.0, 16.6, 0.8, 0.5), ramp('#faeed0'), z=4.8, shade='flat', tone=5, outline=False, name='molar'))
        
        # Sweeping vermilion antennae
        ant_pts = [(45.0, 12.0), (48.0, 7.5), (53.0, 4.2 + o*0.4), (60.0, 3.8 + o*0.4), (66.5, 5.0 + o*0.4)]
        P.append(line(ant_pts, ant_col, z=5.5, w=0.5))
        P.append(line([(45.0, 12.8), (49.5, 11.2), (54.0, 11.6 - o*0.5)], ant_col, z=5.5, w=0.4))
        
        eyes = [(44.2, 12.2, EYE), (44.2, 11.4, HI)]
        return P, eyes

    return Crawler('european_lobster', frame, 72, 28)

# ==============================================================================
# 5. NORTHERN SHRIMP (Pandalus borealis) -> 48x16
# ==============================================================================
def northern_shrimp():
    # Pandalus borealis: slender, humped pink-red shrimp; classic caridean arch at 3rd segment,
    # long upcurved serrated saber rostrum, crimson segment borders, delicate walking legs and pleopods.
    body_rp = ramp('#e26e58', sig=True)
    dark_red = ramp('#962c20')
    ant_col = '#d44634'

    shape = [
        (4.0, 13.8),
        (7.0, 12.2), (10.5, 10.4), (14.5, 9.2), (17.5, 9.2),
        (21.0, 9.8), (25.0, 9.8), (29.0, 10.5),
        (33.5, 9.0), (37.5, 7.5),
        (30.0, 12.0), (26.0, 13.5), (21.5, 13.8),
        (17.5, 13.4), (14.0, 13.6), (10.5, 14.0), (7.0, 14.5), (4.0, 15.0)
    ]
    bandm = [(lambda X, Y, sx=sx: np.abs(X - sx + (Y - 11)*0.25) < 0.45, dark_red[2]) for sx in (7.5, 11.0, 14.5, 18.0)]
    teeth = [(lambda X, Y: (Y < 8.8) & (X > 31) & ((np.round(X) % 2) == 0), -2)]
    
    def frame(f, idle):
        ph = PH[f]
        sw = (0.3 if idle else 0.6) * ph
        P = []
        fan_pts = [(4.5, 14.2), (1.5, 13.0), (0.6, 14.4), (1.6, 15.8), (4.5, 15.0)]
        P.append(part(fan_pts, body_rp, z=2.8, name='fan', shade='flat', tone=3))
        P.append(part(shape, body_rp, z=3.0, name='body', marks=bandm + teeth, lightc=(0.35, 0.4, 1.4, 1.2), tone=3))
        
        for k, x in enumerate((28.5, 26.0, 23.5, 21.0, 18.5)):
            up = 0.7 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            p1 = (x, 13.2)
            p2 = (x + 1.2, 15.4 - up*0.5)
            p3 = (x + 0.8 + 0.6*up, 19.6 - up)
            P.append(line([p1, p2, p3], body_rp[2], z=4.0, w=0.45))
            
        for px in (7.5, 11.0, 14.5):
            P.append(line([(px, 14.0), (px - 0.7 + 0.3*sw, 16.2)], body_rp[4], z=3.8, w=0.4))
            
        ant1 = [(29.5, 10.4), (33.0, 7.2 + sw*0.4), (39.5, 6.2 + sw*0.4), (46.5, 7.0 + sw*0.4)]
        P.append(line(ant1, ant_col, z=4.5, w=0.45))
        ant2 = [(29.8, 11.0), (33.6, 9.6), (36.5, 10.0 - sw*0.3)]
        P.append(line(ant2, ant_col, z=4.5, w=0.4))
        
        eyes = [(28.8, 10.5, EYE), (28.8, 9.8, HI)]
        return P, eyes

    return Crawler('northern_shrimp', frame, 50, 24)

# ==============================================================================
# 6. SQUAT LOBSTER (Galathea strigosa) -> 38x14
# ==============================================================================
def squat_lobster():
    # Galathea strigosa: dorsoventrally flattened squat lobster with curled tail;
    # fiery scarlet-red carapace crossed by brilliant glowing neon-blue transverse strigae,
    # long spiny chelipeds held straight forward, spidery lateral legs.
    body_rp = ramp('#dc3c1c', sig=True)
    dark_red = ramp('#8e200c')
    blue_col = '#24b4ff'

    carap_pts = [
        (5.0, 18.0), (6.8, 14.8), (9.5, 12.8), (14.0, 12.0), (18.5, 12.2),
        (22.5, 13.6), (24.8, 14.6), (25.5, 15.6), (24.0, 16.8), (22.0, 18.4), (13.0, 18.8)
    ]
    stripes = [(lambda X, Y, sx=sx: (np.abs(X - sx) < 0.45) & (Y > 12.4), blue_col) for sx in (9.5, 12.5, 15.5, 18.5, 21.5)]
    
    def frame(f, idle):
        ph = PH[f]
        o = 0.4 * ph * (0 if idle else 1)
        P = []
        P.append(part(ell(7.2, 18.4, 2.6, 1.4, 0), body_rp, z=2.8, tone=2, name='tail'))
        P.append(part(carap_pts, body_rp, z=3.0, name='carapace', marks=stripes, lightc=(0.35, 0.35, 1.4, 1.2)))
        
        for k, x in enumerate((20.0, 17.2, 14.4, 11.6)):
            up = 0.8 if (not idle and ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0
            p1 = (x, 18.0)
            p2 = (x + 1.4, 19.4 - up*0.5)
            p3 = (x + 2.0 + 0.6*up, 21.6 - up)
            P.append(line([p1, p2, p3], body_rp[2], z=4.0, w=0.5))
            P.append(line([p2, (p2[0] + 0.3, p2[1] + 0.2)], blue_col, z=4.1, w=0.4))
            
        bg_arm = [(22.0, 15.5), (26.5, 16.8), (31.5, 16.2), (35.5, 15.6)]
        P.append(part(cap(bg_arm, 0.7), dark_red, z=0.8, shade='flat', tone=3, outline=False, name='arm_bg'))
        P.append(part(cap([(35.5, 15.6), (39.0, 15.0 - o*0.6)], 0.45), dark_red, z=0.9, shade='flat', tone=2, outline=False, name='claw_bg'))
        
        fg_arm = [(22.5, 16.2), (27.2, 17.6), (32.2, 17.0), (36.2, 16.4)]
        arm_marks = [(lambda X, Y: np.round(X) % 3 == 0, blue_col)]
        P.append(part(cap(fg_arm, 0.75), body_rp, z=4.5, shade='flat', tone=3, outline=False, name='arm_fg', marks=arm_marks))
        P.append(line([(27.2, 17.6), (28.2, 16.4)], '#d83a1e', z=4.6, w=0.4))
        P.append(line([(32.2, 17.0), (33.2, 15.8)], '#d83a1e', z=4.6, w=0.4))
        P.append(part(cap([(36.2, 16.4), (39.6, 15.8 - o)], 0.5), body_rp, z=4.6, shade='flat', tone=2, outline=False, name='claw_fg1'))
        P.append(part(cap([(36.2, 16.8), (39.2, 17.0 + o)], 0.45), body_rp, z=4.6, shade='flat', tone=1, outline=False, name='claw_fg2'))
        
        P.append(line([(24.0, 14.6), (27.5, 11.6), (31.5, 11.0 + o*0.5)], '#b43216', z=5.0, w=0.4))
        eyes = [(22.8, 14.4, EYE), (22.8, 13.6, HI)]
        return P, eyes

    return Crawler('squat_lobster', frame, 42, 26)

# ==============================================================================
# 7. ORANGE FOOTED SEA CUCUMBER (Cucumaria frondosa) -> 36x12
# ==============================================================================
def orange_footed_sea_cucumber():
    # Cucumaria frondosa: fat warty spindle-shaped dark brown-purple body,
    # dual-depth glowing carrot-orange tube feet gripping substrate,
    # bushy arborescent orange feeding tentacles swaying at front.
    body_rp = ramp('#50322c')
    orange_rp = ramp('#f07224', sig=True)

    body_shape = [
        (2.0, 18.0), (6.5, 15.6), (13.0, 14.2), (20.0, 14.0), (25.5, 15.0), (28.5, 16.4),
        (28.5, 18.2), (24.5, 19.4), (18.0, 19.8), (11.5, 19.8), (6.0, 19.2), (2.0, 18.0)
    ]
    rng = np.random.RandomState(55)
    wx = rng.uniform(4.5, 26.5, 12)
    wy = rng.uniform(15.2, 18.8, 12)
    warts = [(lambda X, Y, x0=x0, y0=y0: (X - x0)**2 + (Y - y0)**2 < 0.5, 1) for x0, y0 in zip(wx, wy)]
    
    def frame(f, idle):
        ext = 0.6 if idle else [0.6, 1.4, 0.6, 0.0][f]
        sw = 0.6 * PH[f]
        P = []
        P.append(part(body_shape, body_rp, z=3.0, name='body', marks=warts, lightc=(0.35, 0.4, 1.4, 1.2)))
        
        for x in np.arange(4.0, 26.5, 2.2):
            fx = x + ext * (x - 2) / 24.0
            P.append(line([(fx, 19.4), (fx + 0.3, 21.6)], orange_rp[3], z=2.8, w=0.55))
            P.append(line([(fx + 0.6, 19.2), (fx + 0.8, 21.4)], orange_rp[2], z=2.7, w=0.45))
            
        base = (28.5 + ext, 17.2)
        for a in (-65, -40, -15, 10, 35):
            r = math.radians(a + 8 * sw)
            tip = (base[0] + 5.2 * math.cos(r), base[1] + 5.2 * math.sin(r) - 0.8)
            P.append(part(cap([base, tip], [0.75, 0.5]), orange_rp, z=3.5, shade='flat', tone=4, outline=False, name='tent'))
            for q in (0.5, 0.85):
                m = (base[0] + (tip[0] - base[0]) * q, base[1] + (tip[1] - base[1]) * q)
                b1 = (m[0] + 1.2 * math.cos(r - 1.0), m[1] + 1.2 * math.sin(r - 1.0))
                b2 = (m[0] + 1.2 * math.cos(r + 1.0), m[1] + 1.2 * math.sin(r + 1.0))
                P.append(line([m, b1], orange_rp[5], z=3.6, w=0.35))
                P.append(line([m, b2], orange_rp[3], z=3.6, w=0.35))
        return P, []

    return Crawler('orange_footed_sea_cucumber', frame, 40, 26, prefix='crawl_')

SCENE = {
    'common_hermit_crab': dict(speed=6, fps=7, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 5), crowd_radius=(35, 8)),
    'common_whelk': dict(speed=2, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(6, 10), idle_time=(2, 6), crowd_radius=(30, 8)),
    'edible_crab': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 5), crowd_radius=(50, 8)),
    'european_lobster': dict(speed=8, fps=7, bob_amount=0.5, move_time=(1, 4), idle_time=(2, 5), crowd_radius=(75, 8)),
    'northern_shrimp': dict(speed=8, fps=9, bob_amount=0.5, move_time=(1, 3), idle_time=(1, 3), crowd_radius=(40, 8)),
    'squat_lobster': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 5), crowd_radius=(40, 8)),
    'orange_footed_sea_cucumber': dict(speed=1.5, fps=4, move_prefix='crawl_', bob_amount=0.0, move_time=(6, 12), idle_time=(4, 10), crowd_radius=(40, 8)),
}
